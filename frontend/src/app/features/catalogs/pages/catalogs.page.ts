/**
 * Read-only screen of the four catalogs: one tab per catalog, one table for the selected one.
 * Creating and editing entries arrives with the administration screens; here they are only read.
 *
 * The data is a resource that reloads when the tab or the "show inactive" switch changes. A
 * failed load shows an inline error with its correlation ID and a toast.
 */
import { Component, computed, effect, inject, signal } from '@angular/core';
import { rxResource } from '@angular/core/rxjs-interop';
import { FormsModule } from '@angular/forms';
import { MessageModule } from 'primeng/message';
import { TableModule } from 'primeng/table';
import { TabsModule } from 'primeng/tabs';
import { TagModule } from 'primeng/tag';
import { ToggleSwitchModule } from 'primeng/toggleswitch';

import { AppError } from '../../../core/errors/app-error';
import { NotifierService } from '../../../core/errors/notifier.service';
import { PageHeaderComponent } from '../../../shared/ui/page-header.component';
import { CatalogsApi } from '../catalogs.api';
import { CatalogEntry, CatalogType } from '../catalogs.models';

interface Column {
  field: string;
  header: string;
}

interface CatalogTab {
  type: CatalogType;
  label: string;
  columns: readonly Column[];
}

const TABS: readonly CatalogTab[] = [
  {
    type: 'item-types',
    label: 'Tipos de artículo',
    columns: [{ field: 'name', header: 'Nombre' }],
  },
  {
    type: 'shelves',
    label: 'Anaqueles',
    columns: [
      { field: 'code', header: 'Código' },
      { field: 'description', header: 'Descripción' },
    ],
  },
  {
    type: 'locations',
    label: 'Ubicaciones de uso',
    columns: [
      { field: 'building', header: 'Edificio' },
      { field: 'area_type', header: 'Tipo de área' },
      { field: 'description', header: 'Descripción' },
    ],
  },
  {
    type: 'programs',
    label: 'Programas educativos',
    columns: [
      { field: 'code', header: 'Clave' },
      { field: 'name', header: 'Nombre' },
    ],
  },
];

// Catalogs are short lists: one page with the backend's maximum is enough for now.
const PAGE_LIMIT = 100;

@Component({
  selector: 'app-catalogs-page',
  imports: [
    FormsModule,
    MessageModule,
    PageHeaderComponent,
    TableModule,
    TabsModule,
    TagModule,
    ToggleSwitchModule,
  ],
  templateUrl: './catalogs.page.html',
})
export class CatalogsPage {
  private readonly api = inject(CatalogsApi);
  private readonly notifier = inject(NotifierService);

  protected readonly tabs = TABS;
  protected readonly type = signal<CatalogType>('item-types');
  protected readonly showInactive = signal(false);
  protected readonly tab = computed(() => TABS.find((t) => t.type === this.type()) ?? TABS[0]);

  protected readonly page = rxResource({
    params: () => ({ type: this.type(), onlyActive: !this.showInactive() }),
    stream: ({ params }) =>
      this.api.list(params.type, { only_active: params.onlyActive, limit: PAGE_LIMIT }),
  });

  protected readonly rows = computed(() => (this.page.hasValue() ? this.page.value().items : []));
  protected readonly total = computed(() => (this.page.hasValue() ? this.page.value().total : 0));
  protected readonly error = computed<AppError | null>(() => {
    const error = this.page.error();
    return error instanceof AppError ? error : null;
  });

  constructor() {
    // The interceptor already notified network and 5xx errors; this screen notifies the rest.
    effect(() => {
      const error = this.error();
      if (error && error.status !== 0 && error.status < 500) this.notifier.error(error);
    });
  }

  protected selectTab(value: string | number | undefined): void {
    const tab = TABS.find((t) => t.type === value);
    if (tab) this.type.set(tab.type);
  }

  protected cell(row: CatalogEntry, field: string): string {
    const value = (row as unknown as Record<string, unknown>)[field];
    return value === null || value === undefined || value === '' ? '—' : String(value);
  }
}
