"""Checkout and return: the heart of the system (PT §9.2, §9.3; diagrams FL-2 and FL-3).

Both operations follow the same shape: FIRST every check, THEN every write. With in-memory
storage there is no transaction to roll back, so a check that failed halfway through the
writes would leave a half-made loan (RN-17). F6 wraps the writes in a real transaction.

The operator arrives as a parameter (RN-18): this service does not know it comes from a
demo setting in F1 and from the session in F5.
"""

from collections.abc import Sequence
from datetime import datetime

from app.core.clock import utc_now
from app.core.exceptions import BusinessRuleError, ConflictError, NotFoundError
from app.core.pagination import PageSlice
from app.enums.catalogs import CatalogType
from app.enums.items import OperationalStatus
from app.enums.loans import LoanEventType
from app.filters.loan_filters import LoanQuery
from app.models.item import Item
from app.models.loan import Loan, LoanEvent, LoanItem
from app.repositories.loan_repository import LoanRepository
from app.schemas.loan_schemas import LoanCreate, ReturnCreate
from app.services.borrower_service import BorrowerService
from app.services.catalog_service import CatalogService
from app.services.item_service import ItemService


class LoanService:
    def __init__(
        self,
        repository: LoanRepository,
        borrower_service: BorrowerService,
        item_service: ItemService,
        catalog_service: CatalogService,
    ) -> None:
        self._repository = repository
        self._borrower_service = borrower_service
        self._item_service = item_service
        self._catalog_service = catalog_service

    # ------------------------------------------------------------------------------- reads
    def get(self, loan_id: int) -> Loan:
        loan = self._repository.get_with_items(loan_id)
        if loan is None:
            raise NotFoundError("préstamo", loan_id)
        return loan

    def list(self, query: LoanQuery) -> PageSlice[Loan]:
        return self._repository.list(query, now=utc_now())

    # ---------------------------------------------------------------------------- checkout
    def create(self, data: LoanCreate, operator_id: int) -> Loan:
        """FL-2. (Body shape, at least one item and no repeats, was checked by LoanCreate.)"""
        now = utc_now()

        # 1. The borrower exists (404) and is active (RN-02). Inactive is a STATE (it can be
        #    reactivated), so it is a conflict (409), not a broken rule (422).
        borrower, _ = self._borrower_service.get(data.borrower_id)
        if not borrower.active:
            raise ConflictError(
                "El prestatario está inactivo y no puede recibir préstamos",
                details={"borrower_id": borrower.id},
            )
        # 2. The usage location exists (404) and is active (409, RN-20).
        self._catalog_service.get_active(CatalogType.LOCATIONS, data.location_id)
        # 3. The due date, if any, is in the future.
        if data.due_at is not None and data.due_at <= now:
            raise BusinessRuleError(
                "La fecha límite debe ser posterior al momento de la entrega",
                details={"due_at": data.due_at.isoformat()},
            )
        # 4. Every item exists: ONE 404 listing all the missing ids.
        items = self._item_service.get_many(line.item_id for line in data.items)
        # 5. Every item can be lent now: ONE 409 listing every problem (RN-04, RN-05, RN-28).
        self._ensure_all_available(items)

        # ---- Only now, write. Nothing above changed any data.
        loan = Loan(
            loan_number=self._repository.next_loan_number(now.year),
            borrower_id=borrower.id,
            location_id=data.location_id,
            loaned_at=now,
            due_at=data.due_at,
            items=[
                LoanItem(
                    item_id=line.item_id,
                    checked_out_at=now,
                    checkout_condition=line.checkout_condition,
                )
                for line in data.items
            ],
        )
        saved = self._repository.save(loan)
        self._record_event(saved.id, operator_id, LoanEventType.CHECKOUT, now)
        return saved

    # ------------------------------------------------------------------------------ return
    def return_items(self, loan_id: int, data: ReturnCreate, operator_id: int) -> Loan:
        """FL-3: total or partial return."""
        now = utc_now()
        loan = self.get(loan_id)  # 404
        by_id = {loan_item.id: loan_item for loan_item in loan.items}
        requested = [line.loan_item_id for line in data.items]

        # 1. Every loan item belongs to THIS loan (RN-06).
        foreign = [i for i in requested if i not in by_id]
        if foreign:
            raise BusinessRuleError(
                "Hay detalles que no pertenecen a este préstamo",
                details={"loan_item_ids": foreign},
            )
        # 2. None was already returned (RN-07). Checked for ALL lines before touching any;
        #    register_return checks it again, as a last guard.
        returned = [i for i in requested if not by_id[i].is_pending()]
        if returned:
            raise ConflictError(
                "Hay detalles que ya fueron devueltos",
                details={"loan_item_ids": returned},
            )

        # ---- Writes.
        event = self._record_event(loan.id, operator_id, LoanEventType.RETURN, now)
        for line in data.items:
            loan_item = by_id[line.loan_item_id]
            loan_item.register_return(line.return_condition, line.return_notes, now, event.id)
            # RN-11: the item takes the returned condition; damaged -> under review.
            self._item_service.apply_return_condition(loan_item.item_id, line.return_condition)
        loan.recalculate_status(now)  # RN-08 partial / RN-09 closed
        return self._repository.save(loan)

    # ----------------------------------------------------------------------------- helpers
    def _ensure_all_available(self, items: Sequence[Item]) -> None:
        on_loan = self._pending_checkouts([item.id for item in items])
        problems = [
            {"item_id": item.id, "asset_tag": item.asset_tag, "reason": reason}
            for item in items
            if (reason := self._unavailable_reason(item, item.id in on_loan)) is not None
        ]
        if problems:
            raise ConflictError("Hay artículos no disponibles", details={"items": problems})

    def _pending_checkouts(self, item_ids: Sequence[int]) -> set[int]:
        # The pending checkouts live in THIS module's repository.
        return self._repository.items_with_pending_checkout(item_ids)

    @staticmethod
    def _unavailable_reason(item: Item, on_loan: bool) -> str | None:
        # Spanish: these reasons reach the client inside the 409.
        if on_loan:
            return "Tiene una entrega pendiente"  # RN-04
        if item.operational_status is OperationalStatus.RETIRED:
            return "Está dado de baja"  # RN-05
        if item.operational_status is OperationalStatus.UNDER_REVIEW:
            return "Está en revisión"  # RN-05
        if not item.is_lendable():
            return "Su condición no permite prestarlo"  # RN-28
        return None

    def _record_event(
        self, loan_id: int, operator_id: int, event_type: LoanEventType, at: datetime
    ) -> LoanEvent:
        return self._repository.record_event(
            LoanEvent(loan_id=loan_id, user_id=operator_id, type=event_type, occurred_at=at)
        )
