"""Write the API contract to ../contracts/openapi.json without starting the server (D-16).

    uv run python scripts/export_openapi.py          # write the file
    uv run python scripts/export_openapi.py --check  # exit 1 if the file is out of date

Keys are sorted and the JSON indented, so a change in the API is a readable git diff. After
every API change: run it, then `npm run api:types` in frontend/.
"""

import json
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent
CONTRACT = BACKEND_DIR.parent / "contracts" / "openapi.json"

sys.path.insert(0, str(BACKEND_DIR))  # so `import app` works when run as a script

from app.main import app  # noqa: E402


def render() -> str:
    return json.dumps(app.openapi(), indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def main() -> int:
    contract = render()
    if "--check" in sys.argv:
        current = CONTRACT.read_text(encoding="utf-8") if CONTRACT.exists() else ""
        if current != contract:
            print(f"{CONTRACT.name} no está al día: ejecuta scripts/export_openapi.py")
            return 1
        print(f"{CONTRACT.name} al día")
        return 0
    CONTRACT.write_text(contract, encoding="utf-8", newline="\n")
    print(f"Escrito {CONTRACT} ({len(app.openapi()['paths'])} rutas)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
