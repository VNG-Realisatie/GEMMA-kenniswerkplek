"""tools/informatiemodel.py: YAML controleren, renderen en vergelijken met het Archi-model, op een kleine wiki in een tijdelijke map."""
import importlib.util
import json
import sys
import zipfile
from pathlib import Path

import yaml

_spec = importlib.util.spec_from_file_location("sc_informatiemodel", Path(__file__).resolve().parents[1] / "informatiemodel.py")
im = importlib.util.module_from_spec(_spec)
sys.modules["sc_informatiemodel"] = im  # een dataclass zoekt zijn module op
_spec.loader.exec_module(im)

PAGINA = {
    "titel": "Informatiemodel", "bijgewerkt": "2026-01-01", "inleiding": ["Inleiding."],
    "secties": [{"kop": "Organisatie", "bestand": "organisatie"}, {"kop": "Waardenlijsten", "bestand": None}],
    "waardenlijsten_tekst": ["Slot."],
}
ORGANISATIE = {"tekst": ["Uitleg."], "begrippen": [
    {"id": "organisatie", "naam": "Organisatie", "soort": "entiteit", "archi": "id-a", "definitie": "Een d.", "bron": "[m](../x.md)", "andere_termen": "GIV: x"},
    {"id": "type", "naam": "Type", "soort": "waardenlijst", "archi": ["id-b"], "definitie": "d", "bron": "b"},
    {"id": "gemeente", "naam": "Gemeente", "soort": "waarde", "van": "type", "definitie": "d", "bron": "b"},
]}
XML = """<model xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<element xsi:type="archimate:ArchimateDiagramModel" name="Informatiedomein organisatie">
<child xsi:type="archimate:DiagramObject" archimateElement="id-a"/>
<child xsi:type="archimate:DiagramObject" archimateElement="id-b"/>
<child xsi:type="archimate:DiagramObject" archimateElement="id-c"/>
</element>
<element xsi:type="archimate:ArchimateDiagramModel" name="Andere view"><child archimateElement="id-d"/></element>
</model>"""


def wiki(tmp_path, organisatie=ORGANISATIE):
    (tmp_path / "informatiemodel").mkdir()
    (tmp_path / "informatiemodel" / "pagina.yaml").write_text(yaml.safe_dump(PAGINA))
    (tmp_path / "informatiemodel" / "organisatie.yaml").write_text(yaml.safe_dump(organisatie))
    m = tmp_path / "bronnen" / "modellen" / "softwarecatalogus-archi-2026-01-01"
    m.mkdir(parents=True)
    namen = {"id-a": "Organisatie", "id-b": "Type", "id-c": "Sector", "id-d": "Buiten view"}
    elementen = {i: {"naam": n, "type": "data-object"} for i, n in namen.items()}
    (m / "softwarecatalogus.json").write_text(json.dumps({"data": {"elementen": elementen}}))
    with zipfile.ZipFile(m / "softwarecatalogus.archimate", "w") as z:
        z.writestr("model.xml", XML)
    return tmp_path


def test_render_geeft_tabel_met_lege_cel_zonder_dubbele_spatie(tmp_path):
    uit = im.render(im.laad(wiki(tmp_path)))
    assert "| Organisatie | entiteit | Een d. | [m](../x.md) | GIV: x |" in uit
    assert "| Gemeente | waarde | d | b | |\n" in uit
    assert "## Waardenlijsten\n\nSlot.\n" in uit and uit.endswith("\n") and not uit.endswith("\n\n")
    assert im.MARKERING in uit


def test_structuurfouten(tmp_path):
    slecht = {"begrippen": [
        {"id": "a", "naam": "A", "soort": "ding", "definitie": "d", "bron": "b"},
        {"id": "a", "naam": "A2", "soort": "waarde", "van": "bestaat-niet", "definitie": "d", "bron": ""},
    ]}
    fouten = "\n".join(im.controleer_model(im.laad(wiki(tmp_path, slecht))))
    assert "onbekende soort" in fouten and "twee keer" in fouten and "bron ontbreekt" in fouten and "'van'" in fouten


def test_dekking_meldt_object_op_view_zonder_begrip_maar_niet_buiten_de_views(tmp_path):
    root = wiki(tmp_path)
    alle, in_views = im.data_objecten(im.nieuwste_archi(root))
    assert in_views == {"id-a", "id-b", "id-c"}
    d = im.dekking(im.laad(root), alle, in_views)
    assert d.fouten == ["Data-object Sector (id-c) staat op een informatiemodelview maar heeft geen begrip"]
    assert "id-c" in im.skelet(im.laad(root), alle, in_views)


def test_dekking_meldt_onbekend_archi_id_en_entiteit_zonder_archi(tmp_path):
    org = {"begrippen": [
        {"id": "x", "naam": "X", "soort": "entiteit", "archi": "id-zz", "definitie": "d", "bron": "b"},
        {"id": "y", "naam": "Y", "soort": "entiteit", "definitie": "d", "bron": "b"},
    ]}
    root = wiki(tmp_path, org)
    alle, in_views = im.data_objecten(im.nieuwste_archi(root))
    d = im.dekking(im.laad(root), alle, in_views)
    assert any("id-zz" in f for f in d.fouten)
    assert d.meldingen == ["Y (entiteit) staat niet in het Archi-model"]
