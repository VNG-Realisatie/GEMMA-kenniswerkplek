"""tools/bpmn_svg.py: de swimlane van Organisatie wordt een SVG met alle banen, taken en stromen."""
import importlib.util
import xml.etree.ElementTree as ET
from pathlib import Path

_spec = importlib.util.spec_from_file_location("sc_bpmn_svg", Path(__file__).resolve().parents[1] / "bpmn_svg.py")
bpmn_svg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bpmn_svg)

BPMN = Path(__file__).resolve().parents[2] / "specificaties" / "processen" / "organisatie-proces.bpmn"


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


PLATEN = sorted(BPMN.parent.glob("*.bpmn"))


def test_alle_platen_actueel_en_in_de_kleuren_van_een_functiegebied():
    for plaat in PLATEN:
        assert plaat.with_suffix(".svg").read_text(encoding="utf-8") == bpmn_svg.svg(plaat), plaat.name
        for vorm in ET.parse(plaat).getroot().iter(f"{{{bpmn_svg.NS['bpmndi']}}}BPMNShape"):
            if not vorm.get("bpmnElement").startswith(("Pool_", "Baan_")):
                kleur = (vorm.get(f"{{{bpmn_svg.KLEUR_NS}}}background-color"), vorm.get(f"{{{bpmn_svg.KLEUR_NS}}}border-color"))
                assert kleur in bpmn_svg.KLEUREN.values(), f"{plaat.name}: {vorm.get('bpmnElement')}"


def test_overzicht_heeft_elk_functiegebied_en_een_legenda():
    plaat = BPMN.parent / "procesoverzicht.bpmn"
    uitvoer = bpmn_svg.svg(plaat)
    for gebied in bpmn_svg.KLEUREN:
        assert f">{gebied}</text>" in uitvoer.replace("&amp;", "&")
    assert "<bpmn:subProcess" in plaat.read_text(encoding="utf-8")


def test_kleur_buiten_het_palet_is_een_fout(tmp_path):
    plaat = tmp_path / "x.bpmn"
    plaat.write_text(BPMN.read_text(encoding="utf-8").replace(bpmn_svg.KLEUREN["Organisatie"][0], "#123456", 1), encoding="utf-8")
    import pytest
    with pytest.raises(ValueError, match="KLEUREN"):
        bpmn_svg.svg(plaat)
