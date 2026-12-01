"""tools/bpmn_svg.py: de swimlane van Organisatie wordt een SVG met alle banen, taken en stromen."""
import importlib.util
import xml.etree.ElementTree as ET
from pathlib import Path

_spec = importlib.util.spec_from_file_location("sc_bpmn_svg", Path(__file__).resolve().parents[1] / "bpmn_svg.py")
bpmn_svg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bpmn_svg)

BPMN = Path(__file__).resolve().parents[2] / "specificaties" / "platen" / "organisatie-proces.bpmn"


def test_svg_is_geldig_en_bevat_alle_namen():
    uitvoer = bpmn_svg.svg(BPMN)
    ET.fromstring(uitvoer)  # goedgevormde XML
    tekst = " ".join(ET.fromstring(uitvoer).itertext())
    for el in ET.parse(BPMN).getroot().iter():
        if el.tag.endswith(("}lane", "}task")):
            for woord in el.get("name", "").split():
                assert woord in tekst


def test_een_pijlpunt_per_stroom():
    uitvoer = bpmn_svg.svg(BPMN)
    stromen = sum(1 for el in ET.parse(BPMN).getroot().iter() if el.tag.endswith("}sequenceFlow"))
    assert uitvoer.count("<polyline") == stromen


def test_svg_actueel():
    assert (BPMN.with_suffix(".svg")).read_text(encoding="utf-8") == bpmn_svg.svg(BPMN)


def test_regels_afbreken():
    assert bpmn_svg._regels("Organisatie aanmelden (63)", 100) == ["Organisatie", "aanmelden (63)"]
