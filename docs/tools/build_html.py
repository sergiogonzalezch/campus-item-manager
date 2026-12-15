"""Regenerate docs/cronograma.html and docs/diagramas.html from their Markdown sources.

The Markdown files are the source of truth; the HTML files are the reading version and must
not be edited by hand. Run from the repository root after changing either .md file:

    python docs/tools/build_html.py

Diagrams are pre-rendered to inline SVG with mermaid-cli (run through npx, using the Chrome
installed on the machine), so diagramas.html works offline. Requirements: Node.js and Chrome;
set CHROME_PATH if Chrome is not in its default location.

    python docs/tools/build_html.py --cdn

skips the rendering: the browser draws the diagrams with Mermaid from a CDN (needs internet).

The script itself uses only the Python standard library. Styles and scripts live in
docs/tools/assets/. The Mermaid source of every diagram is also embedded under
"Ver código Mermaid".
"""

# ruff: noqa: E501  (the long lines are HTML templates; wrapping them hurts readability)

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent
ASSETS = Path(__file__).resolve().parent / "assets"

MERMAID_URL = "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs"
MERMAID_CLI = "@mermaid-js/mermaid-cli@11"
CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
]

# Milestone colors and short timeline labels (presentation only; not in the Markdown).
HITO_COLORS = {"H1": "#2f7d55", "H2": "#3b7ea1", "H3": "#b8862b", "H4": "#8a5fb0", "H5": "#b5533c"}
SHORT_TITLES = {
    1: "Tronco CRUD",
    2: "Endurecer y publicar",
    3: "Modelo SQL",
    4: "ORM y migraciones",
    5: "Auth y roles",
    6: "Préstamos transaccionales",
    7: "Pruebas",
    8: "Consultas y estadísticas",
    9: "Informes y panel",
    10: "Docker y CI",
    11: "Seguridad y logs",
    12: "Asistente de IA",
}
STATUS_LABELS = {"completada": "Completada", "en_curso": "En curso", "pendiente": "Pendiente"}

SUMMARY = """<li>Fase 1 = lecciones 1 a 5 de la Semana 6: <b>tronco CRUD en memoria</b> (artículos, prestatarios, préstamos y devoluciones).</li>
<li>Fase 2 cierra la Semana 6: errores, paginación, middleware, documentación y GitHub.</li>
<li>Fases 3 a 5: base de datos, persistencia con ORM y acceso por roles.</li>
<li>Fases 6 y 7: préstamos transaccionales y pruebas de concurrencia.</li>
<li>Fases 8 y 9: consultas, estadísticas e informes. Fases 10 a 12: Docker, seguridad y asistente de IA.</li>
<li><b>Cada fase incluye una pista de frontend</b> (Angular) en la misma semana: la interfaz se construye en paralelo al backend, nunca antes de que exista el endpoint.</li>"""

# Extra styles for what the original design did not have: phase status and done checkboxes.
EXTRA_CSS = """
.acc li.done::before{background:var(--green)}
.acc li.done::after{content:"";position:absolute;left:7px;top:calc(.35em + 3px);width:5px;height:9px;border:solid #fff;border-width:0 2px 2px 0;transform:rotate(45deg)}
.state{display:inline-block;font-size:12px;border-radius:999px;padding:1px 9px;border:1px solid var(--line);color:var(--muted);margin-left:6px}
.state.completada{background:var(--green);border-color:var(--green);color:#fff}
.state.en_curso{border-color:var(--green);color:var(--green);font-weight:600}
.tl a.completada{outline:3px solid var(--green);outline-offset:2px}
"""


# --------------------------------------------------------------------------- inline Markdown
def inline(text: str) -> str:
    """Escape HTML and convert `code`, **bold**, *italic* and [links](#x)."""
    # Code spans first, swapped for placeholders, so bold can wrap code: **No hay `X`:**
    codes: list[str] = []

    def stash(m: re.Match[str]) -> str:
        codes.append(f"<code>{html.escape(m.group(1), quote=False)}</code>")
        return f"\x00{len(codes) - 1}\x00"

    p = html.escape(re.sub(r"`([^`]+)`", stash, text), quote=False)
    p = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', p)
    p = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", p)
    p = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", p)
    return re.sub("\x00(\\d+)\x00", lambda m: codes[int(m.group(1))], p)


def split_row(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def table(lines: list[str], first_bold: bool = False) -> str:
    rows = [split_row(line) for line in lines if not re.match(r"^\|\s*-", line)]
    head, body = rows[0], rows[1:]
    th = "".join(f"<th>{inline(c)}</th>" for c in head)
    trs = []
    for row in body:
        cells = []
        for i, c in enumerate(row):
            content = inline(c)
            if first_bold and i == 0:
                content = f"<b>{content}</b>"
            cells.append(f"<td>{content}</td>")
        trs.append("<tr>" + "".join(cells) + "</tr>")
    return (
        f'<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>\n'
        + "\n".join(trs)
        + "\n</tbody></table></div>"
    )


def bullets(lines: list[str]) -> list[str]:
    return [re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", line) for line in lines if line.strip()]


def checklist(items: list[str]) -> str:
    lis = []
    for item in items:
        done = item.startswith("[x]") or item.startswith("[X]")
        text = item[3:].strip()
        cls = ' class="done"' if done else ""
        lis.append(f"<li{cls}>{inline(text)}</li>")
    return '<ul class="acc">' + "".join(lis) + "</ul>"


def plain_list(items: list[str], cls: str = "", as_code: bool = False) -> str:
    def render(i: str) -> str:
        return f"<code>{html.escape(i, quote=False)}</code>" if as_code else inline(i)

    return f'<ul class="{cls}">' + "".join(f"<li>{render(i)}</li>" for i in items) + "</ul>"


# --------------------------------------------------------------------------- cronograma
def parse_blocks(lines: list[str]) -> dict[str, list[str]]:
    """Split a phase body into {'meta': [...], '<bold heading>': [...]}."""
    blocks: dict[str, list[str]] = {"meta": []}
    current = "meta"
    for line in lines:
        m = re.match(r"^\*\*([^*]+)\*\*(?:\s*\(.*\))?\s*$", line)
        e = re.match(r"^\*\*Entregable:\*\*\s*(.*)$", line)
        if e:
            blocks["Entregable"] = [e.group(1)]
            current = "_"
            continue
        if m:
            # "Pista frontend (Angular, en paralelo)" -> "Pista frontend"
            current = re.sub(r"\s*\(.*\)$", "", m.group(1).strip())
            blocks[current] = []
            continue
        blocks.setdefault(current, []).append(line)
    return blocks


def build_phase(num: int, title: str, body: list[str], status: str, is_open: bool) -> str:
    b = parse_blocks(body)
    meta: dict[str, str] = {}
    for line in b["meta"]:
        m = re.match(r"^- \*\*([^:*]+):\*\*\s*(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2)
    hito = meta.get("Hito", "H1").split(" ")[0]
    color = HITO_COLORS.get(hito, "#2f7d55")
    state = f'<span class="state {status}">{STATUS_LABELS.get(status, status)}</span>'
    out = [
        f'<details class="phase" id="f{num}"{" open" if is_open else ""}><summary>'
        f'<span class="num" style="background:{color}">{num}</span><div><h3>{inline(title)}</h3>'
        f'<div class="sub">{inline(meta.get("Workbook", ""))} · '
        f'<span class="pill" style="background:{color}">{hito}</span>{state}</div></div>'
        '<span class="caret" aria-hidden="true">▸</span></summary><div class="body">'
    ]
    if "Objetivo" in meta:
        out.append(f"<p><b>Objetivo.</b> {inline(meta['Objetivo'])}</p>")
    if "Nota" in meta:
        out.append(f'<div class="note"><b>Nota.</b> {inline(meta["Nota"])}</div>')
    lessons = [line for line in b.get("Lecciones y cómo se aplican", []) if line.startswith("|")]
    if lessons:
        out.append("<h4>Lecciones y cómo se aplican</h4>" + table(lessons))
    impl = bullets(b.get("Implementa", []))
    excl = bullets(b.get("No incluye", []))
    if impl or excl:
        out.append(
            '<div class="cols"><div><h4>Implementa</h4>' + plain_list(impl) + "</div>"
            "<div><h4>No incluye</h4>" + plain_list(excl, "out") + "</div></div>"
        )
    seq = bullets(b.get("Secuencia de trabajo", []))
    if seq:
        out.append(
            "<h4>Secuencia de trabajo</h4><ol>"
            + "".join(f"<li>{inline(s)}</li>" for s in seq)
            + "</ol>"
        )
    files = bullets(b.get("Archivos que se tocan", []))
    endpoints = bullets(b.get("Endpoints", []))
    if files or endpoints:
        out.append(
            '<div class="cols"><div><h4>Archivos que se tocan</h4>'
            + plain_list(files, as_code=True)
            + "</div><div><h4>Endpoints</h4>"
            + plain_list(endpoints, as_code=True)
            + "</div></div>"
        )
    crit = bullets(b.get("Criterios de aceptación", []))
    if crit:
        out.append("<h4>Criterios de aceptación</h4>" + checklist(crit))
    if "Entregable" in b:
        out.append(f"<p><b>Entregable.</b> {inline(b['Entregable'][0])}</p>")
    fe = bullets(b.get("Pista frontend", []))
    if fe:
        tasks = [i for i in fe if not re.match(r"^\[[ xX]\]", i)]
        checks = [i for i in fe if re.match(r"^\[[ xX]\]", i)]
        out.append(
            '<div class="fe"><h4>Pista frontend (Angular, en paralelo)</h4>'
            + plain_list(tasks)
            + (checklist(checks) if checks else "")
            + "</div>"
        )
    if "Referencias" in meta:
        out.append(f'<p class="sub">Referencias: {inline(meta["Referencias"])}</p>')
    out.append("</div></details>")
    return "\n".join(out)


def section_lines(md: str, heading: str) -> list[str]:
    start = md.index(heading)
    rest = md[start + len(heading) :]
    end = re.search(r"^## ", rest, flags=re.M)
    return (rest[: end.start()] if end else rest).splitlines()


def build_cronograma() -> None:
    md = (DOCS / "cronograma.md").read_text(encoding="utf-8")
    version, date = re.search(r"Versión ([\d.]+) · ([^·]+?) ·", md).groups()  # type: ignore[union-attr]
    statuses = {int(n): st for n, st in re.findall(r"\{n: (\d+),.*?estado: (\w+)\}", md)}
    current = int(re.search(r"fase_actual: (\d+)", md).group(1))  # type: ignore[union-attr]
    done = sum(1 for s in statuses.values() if s == "completada")

    phases_md = md[md.index("## 3. Fases") : md.index("## 4. ")]
    chunks = re.split(r"^### Fase (\d+) · (.+)$", phases_md, flags=re.M)
    phase_html, timeline = [], []
    for i in range(1, len(chunks), 3):
        num, title, body = int(chunks[i]), chunks[i + 1].strip(), chunks[i + 2].splitlines()
        hito = re.search(r"\*\*Hito:\*\* (H\d)", chunks[i + 2]).group(1)  # type: ignore[union-attr]
        color, status = HITO_COLORS[hito], statuses.get(num, "pendiente")
        phase_html.append(build_phase(num, title, body, status, is_open=num == current))
        timeline.append(
            f'<a role="listitem" href="#f{num}" class="{status}" style="background:{color}" '
            f'title="{STATUS_LABELS.get(status, status)}"><span>Sem.</span><b>{num}</b>'
            f"<span>{SHORT_TITLES.get(num, title)}</span></a>"
        )

    hitos = re.findall(r"^- \*\*(H\d)\*\* · (.+?) \(fases", md, flags=re.M)
    legend = "".join(
        f'<span><i style="background:{HITO_COLORS[h]}"></i><b>{h}</b> {inline(t)}</span>'
        for h, t in hitos
    )
    workbook = [
        x for x in section_lines(md, "## 4. Semanas del workbook y su uso") if x.startswith("|")
    ]
    decisions = [x for x in section_lines(md, "## 5. Decisiones") if x.startswith("|")]
    extensions = bullets([x for x in section_lines(md, "## 6. Extensiones") if x.startswith("- ")])
    css = (ASSETS / "cronograma.css").read_text(encoding="utf-8") + EXTRA_CSS

    page = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Cronograma por fases · Campus Item Manager</title><style>
{css}</style></head>
<body>
<header class="top"><div class="wrap">
<div class="eyebrow">Planeación del proyecto · v{version}</div>
<h1>Cronograma por fases<br><span style="color:var(--green)">Campus Item Manager</span></h1>
<p class="lead">12 fases de una semana, basadas en las semanas del workbook de Backend Python de NIEVA. La Fase 1 construye el tronco CRUD de préstamos en el backend (el frontend solo se inicializa); consultas, estadísticas, reportes y agente vienen después. Proyecto: <code>campus-item-manager</code> (monorepo con backend FastAPI y frontend Angular).</p>
<div class="meta"><span class="chip">{html.escape(date)}</span><span class="chip">12 semanas</span><span class="chip">5 hitos</span><span class="chip">Fase actual: {current}</span><span class="chip">{done} de 12 completadas</span></div>
</div></header>
<nav class="jump" aria-label="Secciones"><div class="wrap"><a href="#resumen">Resumen</a><a href="#linea">Línea de tiempo</a><a href="#fases">Fases</a><a href="#workbook">Workbook</a><a href="#decisiones">Decisiones</a><a href="#extensiones">Extensiones</a></div></nav>
<main class="wrap">
<section id="resumen" class="quick"><h2>En 30 segundos</h2><ul>
{SUMMARY}
</ul></section>
<section id="linea"><h2>Línea de tiempo</h2><div class="tl" role="list">
{chr(10).join(timeline)}
</div><div class="legend">
{legend}
</div></section>
<section id="fases"><h2>Fases</h2><p class="lead">Cada tarjeta se abre para ver lecciones, alcance, secuencia de trabajo, endpoints y criterios de aceptación. <code>PT</code> es la propuesta técnica; <code>RN-xx</code> son sus reglas de negocio. Las rutas de archivos son relativas a <code>backend/</code> (las que empiezan con <code>../</code> están en la raíz del monorepo); la pista frontend, a <code>frontend/</code>.</p>
{chr(10).join(phase_html)}
</section>
<section id="workbook"><h2>Semanas del workbook y su uso</h2>{table(workbook)}</section>
<section id="decisiones"><h2>Decisiones tomadas por defecto</h2><p class="lead">Son supuestos para poder avanzar. Si alguno no te sirve, dime y se ajusta la fase afectada.</p>{table(decisions, first_bold=True)}</section>
<section id="extensiones"><h2>Extensiones fuera de las 12 semanas</h2>{plain_list(extensions)}</section>
<footer>Campus Item Manager · Cronograma v{version} · {html.escape(date)}. Generado desde <code>cronograma.md</code> con <code>docs/tools/build_html.py</code>: no lo edites a mano. Fuente: workbook «Backend Python Developer Bootcamp» (NIEVA) y propuesta técnica del sistema.</footer>
</main></body></html>
"""
    (DOCS / "cronograma.html").write_text(page, encoding="utf-8", newline="\n")


# --------------------------------------------------------------------------- diagramas
GROUP_IDS = {
    "Diagramas de flujo": "g-flujo",
    "Diagramas de clases": "g-clases",
    "Diagramas de secuencia": "g-secuencia",
    "Diagrama de estados": "g-estados",
}


def find_chrome() -> str:
    for candidate in [os.environ.get("CHROME_PATH", ""), *CHROME_CANDIDATES]:
        if candidate and Path(candidate).exists():
            return candidate
    raise SystemExit("No encuentro Chrome: define CHROME_PATH o usa --cdn")


def render_svgs(diagrams: list[tuple[str, str]]) -> dict[str, str]:
    """Render every diagram to SVG in ONE mermaid-cli run (one browser launch).

    mermaid-cli, given a Markdown file, writes out-1.svg, out-2.svg… in block order.
    """
    npx = shutil.which("npx")
    if npx is None:
        raise SystemExit("No encuentro npx (Node.js): instálalo o usa --cdn")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        (work / "in.md").write_text(
            "\n\n".join(f"```mermaid\n{src}\n```" for _, src in diagrams), encoding="utf-8"
        )
        (work / "puppeteer.json").write_text(
            json.dumps({"executablePath": find_chrome()}), encoding="utf-8"
        )
        env = {**os.environ, "PUPPETEER_SKIP_DOWNLOAD": "1"}
        cmd = [npx, "-y", MERMAID_CLI, "-i", "in.md", "-o", "out.md"]
        cmd += ["-p", "puppeteer.json", "-b", "white", "-q"]
        subprocess.run(cmd, cwd=work, env=env, check=True)
        svgs: dict[str, str] = {}
        for index, (did, _) in enumerate(diagrams, start=1):
            svg = (work / f"out-{index}.svg").read_text(encoding="utf-8")
            # Every SVG comes out with the same root id, and its <style> is scoped to it:
            # give each one its own id so the styles of one diagram do not leak into another.
            root_id = re.search(r'<svg[^>]*\bid="([^"]+)"', svg)
            if root_id:
                svg = svg.replace(root_id.group(1), f"svg-{did}")
            svgs[did] = svg
        return svgs


def build_diagramas(use_cdn: bool) -> None:
    md = (DOCS / "diagramas.md").read_text(encoding="utf-8")
    version, date = re.search(r"Versión ([\d.]+) · ([^.]+?)\.", md).groups()  # type: ignore[union-attr]
    tip = re.search(r"^\*\*Mapa rápido:\*\*\s*(.+)$", md, flags=re.M).group(1)  # type: ignore[union-attr]
    body_md = md[md.index("## Diagramas de flujo") :]
    sources = re.findall(r"^### (\S+) · .*?```mermaid\n(.*?)```", body_md, flags=re.M | re.S)
    svgs = {} if use_cdn else render_svgs([(d, s.rstrip()) for d, s in sources])

    nav: list[str] = []
    main: list[str] = []
    counts: dict[str, int] = {}
    group = ""
    for block in re.split(r"^(?=## |### )", body_md, flags=re.M):
        if block.startswith("## "):
            group = block.splitlines()[0][3:].strip()
            gid = GROUP_IDS.get(group, "g-" + re.sub(r"\W+", "-", group.lower()))
            main.append(f'<h2 id="{gid}">{inline(group)}</h2>')
            continue
        if not block.startswith("### "):
            continue
        header, *rest = block.splitlines()
        did, title = [x.strip() for x in header[4:].split("·", 1)]
        anchor = did.lower()
        counts[group] = counts.get(group, 0) + 1
        text = "\n".join(rest)
        when = re.search(r"^\*\*Úsalo cuando:\*\*\s*(.+)$", text, flags=re.M)
        code = re.search(r"```mermaid\n(.*?)```", text, flags=re.S)
        notes = re.search(r"^\*\*Qué mirar:\*\*\n((?:- .+\n?)+)", text, flags=re.M)
        src = code.group(1).rstrip() if code else ""
        nav.append(f'<li><a href="#{anchor}"><b>{did}</b> {inline(title)}</a></li>')
        card = [
            f'<section class="card" id="{anchor}">',
            f'<header><span class="id">{did}</span><h3>{inline(title)}</h3>',
            f'<button class="zoom" data-z="{did}" aria-label="Ampliar {did}">Ampliar</button></header>',
        ]
        if when:
            card.append(f'<p class="cuando"><b>Úsalo cuando:</b> {inline(when.group(1))}</p>')
        card.append(
            f'<div class="fig" id="fig-{did}">'
            + (svgs[did] if did in svgs else f'<pre class="mermaid">{html.escape(src)}</pre>')
            + "</div>"
        )
        if notes:
            items = bullets(notes.group(1).splitlines())
            card.append(
                '<ul class="notas">' + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>"
            )
        card.append(
            "<details><summary>Ver código Mermaid</summary>"
            f"<pre><code>{html.escape(src)}</code></pre></details>"
        )
        card.append("</section>")
        main.append("\n".join(card))

    total = sum(counts.values())
    by_kind = ", ".join(f"{n} de {g.split(' de ')[-1]}" for g, n in counts.items())
    css = (ASSETS / "diagramas.css").read_text(encoding="utf-8")
    js = (ASSETS / "diagramas.js").read_text(encoding="utf-8")
    note = (
        "; los dibuja Mermaid en el navegador (requiere conexión)"
        if use_cdn
        else "; dibujados con mermaid-cli, funciona sin conexión"
    )
    cdn_script = (
        f"""<script type="module">
import mermaid from "{MERMAID_URL}";
const dark = matchMedia("(prefers-color-scheme: dark)").matches;
mermaid.initialize({{ startOnLoad: false, theme: dark ? "dark" : "default", securityLevel: "strict" }});
await mermaid.run({{ querySelector: "pre.mermaid" }});
</script>
"""
        if use_cdn
        else ""
    )
    page = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Diagramas · Campus Item Manager</title>
<style>
{css}.fig pre.mermaid{{margin:0;background:none;border:0;text-align:center}}
</style></head><body><div class="wrap">
<nav aria-label="Índice"><h1>Diagramas</h1><p>Campus Item Manager · v{version}</p><ul>{"".join(nav)}</ul></nav>
<main>
<h1 class="t">Diagramas para consultar mientras programas</h1>
<p class="sub">{html.escape(date)} · {total} diagramas: {by_kind}. Generado desde <code>diagramas.md</code> con <code>docs/tools/build_html.py</code>{note}</p>
<div class="tip"><b>Mapa rápido.</b> {inline(tip)}</div>
{chr(10).join(main)}
</main></div>
<div id="modal" role="dialog" aria-modal="true"><div class="box"><button class="x" id="cl">Cerrar</button><div id="mc"></div></div></div>
{cdn_script}<script>
{js}</script></body></html>
"""
    (DOCS / "diagramas.html").write_text(page, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--cdn", action="store_true", help="no pre-render: Mermaid draws in the browser"
    )
    args = parser.parse_args()
    build_cronograma()
    build_diagramas(use_cdn=args.cdn)
    print("OK: docs/cronograma.html y docs/diagramas.html regenerados")
