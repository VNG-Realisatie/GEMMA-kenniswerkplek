"""Tekent een BPMN-swimlane (BPMN 2.0 XML met diagramgegevens) als SVG, naast het BPMN-bestand.

Het BPMN-bestand is de bron: het is in tekst gedefinieerd en te openen in een BPMN-editor (bpmn.io, Camunda Modeler).
De SVG is daarvan afgeleid en staat in de specificatiepagina. Ondersteund: pool, banen, taken, start- en
eindgebeurtenissen, exclusieve keuze en volgstromen; meer heeft een high-level swimlane niet nodig.

Gebruik: uv run python wikis/softwarecatalogus/tools/bpmn_svg.py <bestand.bpmn> [...]
"""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

NS = {
    "bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL",
    "bpmndi": "http://www.omg.org/spec/BPMN/20100524/DI",
    "dc": "http://www.omg.org/spec/DD/20100524/DC",
    "di": "http://www.omg.org/spec/DD/20100524/DI",
}
FONT = "font-family=\"Liberation Sans, Arial, Helvetica, sans-serif\""
TEKENBREEDTE = 6.2  # geschatte breedte van een teken bij 12px, voor het afbreken van tekst
REGELHOOGTE = 14
LIJN = "#222"


def _bounds(el: ET.Element) -> tuple[float, float, float, float]:
    b = el.find("dc:Bounds", NS)
    if b is None:
        raise ValueError(f"geen Bounds bij {el.get('id')}")
    return tuple(float(b.get(k)) for k in ("x", "y", "width", "height"))  # type: ignore[return-value]


def _regels(tekst: str, breedte: float) -> list[str]:
    maxtekens = max(1, int(breedte / TEKENBREEDTE))
    regels: list[str] = []
    huidig = ""
    for woord in tekst.split():
        kandidaat = f"{huidig} {woord}".strip()
        if len(kandidaat) > maxtekens and huidig:
            regels.append(huidig)
            huidig = woord
        else:
            huidig = kandidaat
    if huidig:
        regels.append(huidig)
    return regels


def _tekst(tekst: str, cx: float, cy: float, breedte: float, grootte: int = 12, vet: bool = False) -> str:
    regels = _regels(tekst, breedte)
    y0 = cy - (len(regels) - 1) * REGELHOOGTE / 2
    gewicht = ' font-weight="bold"' if vet else ""
    spans = "".join(
        f'<tspan x="{cx:.1f}" y="{y0 + i * REGELHOOGTE:.1f}">{escape(r)}</tspan>' for i, r in enumerate(regels)
    )
    return (
        f'<text {FONT} font-size="{grootte}"{gewicht} text-anchor="middle" dominant-baseline="middle" '
        f'fill="{LIJN}">{spans}</text>'
    )


def _verticaal(tekst: str, x: float, y: float, breedte: float, hoogte: float, vet: bool) -> str:
    """Naam van een pool of baan, een kwartslag gedraaid en afgebroken op de hoogte van de baan."""
    cx, cy = x + breedte / 2, y + hoogte / 2
    regels = _regels(tekst, hoogte - 16)
    y0 = cy - (len(regels) - 1) * REGELHOOGTE / 2
    gewicht = ' font-weight="bold"' if vet else ""
    spans = "".join(
        f'<tspan x="{cx:.1f}" y="{y0 + i * REGELHOOGTE:.1f}">{escape(r)}</tspan>' for i, r in enumerate(regels)
    )
    return (
        f'<text {FONT} font-size="12"{gewicht} text-anchor="middle" dominant-baseline="middle" fill="{LIJN}" '
        f'transform="rotate(-90 {cx:.1f} {cy:.1f})">{spans}</text>'
    )


def _pijlpunt(x1: float, y1: float, x2: float, y2: float) -> str:
    lengte = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5 or 1
    ux, uy = (x2 - x1) / lengte, (y2 - y1) / lengte
    bx, by = x2 - 10 * ux, y2 - 10 * uy
    px, py = -uy * 4.5, ux * 4.5
    return f'<polygon points="{x2},{y2} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{LIJN}"/>'


def svg(bpmn: Path) -> str:
    root = ET.parse(bpmn).getroot()
    elementen = {el.get("id"): el for el in root.iter() if el.get("id")}
    delen: list[str] = []
    maxx = maxy = 0.0
    vormen = root.findall(".//bpmndi:BPMNShape", NS)
    # Pool en banen eerst, zodat ze onder de rest liggen.
    vormen.sort(key=lambda v: 0 if elementen[v.get("bpmnElement")].tag.endswith(("participant", "lane")) else 1)
    for vorm in vormen:
        el = elementen[vorm.get("bpmnElement")]
        soort = el.tag.split("}")[1]
        naam = el.get("name", "")
        x, y, b, h = _bounds(vorm)
        maxx, maxy = max(maxx, x + b), max(maxy, y + h)
        if soort in ("participant", "lane"):
            delen.append(f'<rect x="{x}" y="{y}" width="{b}" height="{h}" fill="none" stroke="{LIJN}"/>')
            delen.append(f'<line x1="{x + 30}" y1="{y}" x2="{x + 30}" y2="{y + h}" stroke="{LIJN}"/>')
            delen.append(_verticaal(naam, x, y, 30, h, vet=soort == "participant"))
        elif soort == "task":
            delen.append(f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="10" fill="#fff" stroke="{LIJN}" stroke-width="1.5"/>')
            delen.append(_tekst(naam, x + b / 2, y + h / 2, b - 12))
        elif soort in ("startEvent", "endEvent"):
            dikte = 1.5 if soort == "startEvent" else 4
            delen.append(f'<circle cx="{x + b / 2}" cy="{y + h / 2}" r="{b / 2 - dikte / 2}" fill="#fff" stroke="{LIJN}" stroke-width="{dikte}"/>')
        elif soort == "exclusiveGateway":
            cx, cy = x + b / 2, y + h / 2
            delen.append(f'<polygon points="{cx},{y} {x + b},{cy} {cx},{y + h} {x},{cy}" fill="#fff" stroke="{LIJN}" stroke-width="1.5"/>')
            delen.append(f'<path d="M{cx - 8},{cy - 8} L{cx + 8},{cy + 8} M{cx + 8},{cy - 8} L{cx - 8},{cy + 8}" stroke="{LIJN}" stroke-width="3"/>')
        else:
            raise ValueError(f"{bpmn}: vorm {soort} wordt niet ondersteund")
        label = vorm.find("bpmndi:BPMNLabel", NS)
        if label is not None and naam:
            lx, ly, lb, lh = _bounds(label)
            delen.append(_tekst(naam, lx + lb / 2, ly + lh / 2, lb, grootte=11))
    for rand in root.findall(".//bpmndi:BPMNEdge", NS):
        el = elementen[rand.get("bpmnElement")]
        punten = [(float(p.get("x")), float(p.get("y"))) for p in rand.findall("di:waypoint", NS)]
        lijn = " ".join(f"{px},{py}" for px, py in punten)
        delen.append(f'<polyline points="{lijn}" fill="none" stroke="{LIJN}" stroke-width="1.5"/>')
        delen.append(_pijlpunt(*punten[-2], *punten[-1]))
        label = rand.find("bpmndi:BPMNLabel", NS)
        if label is not None and el.get("name"):
            lx, ly, lb, lh = _bounds(label)
            delen.append(_tekst(el.get("name", ""), lx + lb / 2, ly + lh / 2, lb + 20, grootte=11))
    breedte, hoogte = maxx + 2, maxy + 2
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{breedte:.0f}" height="{hoogte:.0f}" '
        f'viewBox="-1 -1 {breedte:.0f} {hoogte:.0f}">'
        f'<rect x="-1" y="-1" width="{breedte:.0f}" height="{hoogte:.0f}" fill="#fff"/>' + "".join(delen) + "</svg>\n"
    )


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    for pad in map(Path, argv):
        doel = pad.with_suffix(".svg")
        doel.write_text(svg(pad), encoding="utf-8")
        print(f"{doel}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
