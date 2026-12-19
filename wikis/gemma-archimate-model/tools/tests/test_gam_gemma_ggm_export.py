"""tools/gemma_ggm_export.py: id's uit het doelmodel, teksten, groepen, relaties, de twee bestanden en de generator."""
import json
import re
import subprocess
import sys
from xml.sax.saxutils import quoteattr

import pytest

import gemma_ggm as g
import gemma_ggm_export as x

PK = {
    "ROOT": {"id": "ROOT", "name": "GGM", "parent_id": None, "stereotype": "Basismodel"},
    "IV3": {"id": "EAPK_IV3", "name": "1 Veiligheid", "parent_id": "ROOT", "stereotype": "Domein"},
    "BD": {"id": "EAPK_BD", "name": "Vergunningen", "parent_id": "EAPK_IV3", "stereotype": "Domein"},
    "LEEG": {"id": "EAPK_LEEG", "name": "Leeg domein", "parent_id": "EAPK_IV3", "stereotype": "Domein"},
    "M": {"id": "M", "name": "Model Vergunningen", "parent_id": "EAPK_BD", "stereotype": ""},
    "NIETS": {"id": "NIETS", "name": "Model Techniek", "parent_id": "ROOT", "stereotype": ""},
    "TECH": {"id": "TECH", "name": "Diagrammen intern gebruik", "parent_id": "EAPK_BD", "stereotype": ""},
}
PK = {k if k in ("ROOT", "M", "NIETS", "TECH") else v["id"]: v for k, v in PK.items()}


def _e(guid, naam, pakket="M", uml="Class", doc="", **extra):
    return {"id": guid, "name": naam, "package_id": pakket, "uml_type": uml, "stereotype": "Objecttype",
            "documentation": doc, "tags": {}, **extra}


def _r(rid, bron, doel, uml="Association", naam=""):
    return {"id": rid, "name": naam, "uml_type": uml, "source_id": bron, "target_id": doel, "documentation": ""}


ENTS = [_e("EAID_A", "Vergunning", doc="Toestemming van de gemeente."), _e("EAID_B", "Aanvraag", doc="Verzoek om een besluit."),
        _e("EAID_C", "Omgevingsvergunning", doc="Vergunning voor een activiteit."),
        _e("EAID_D", "AanvraagRegel", doc="Een regel."), _e("EAID_T", "GM_Point", "NIETS", doc="")]
RELS = [_r("EAID_R1", "EAID_A", "EAID_B", naam="heeft"), _r("EAID_R2", "EAID_C", "EAID_A", "Generalization"),
        _r("EAID_R3", "EAID_D", "EAID_B", naam="onderdeel van"),
        _r("EAID_R4", "EAID_D", "EAID_A", naam="valt onder")]
DIAGRAMMEN = {
    "EAID_DG1": {"id": "EAID_DG1", "name": "Vergunningen overzicht", "package_id": "EAPK_BD", "subjects": ["EAID_A", "EAID_B", "ONBEKEND"]},
    "EAID_DG2": {"id": "EAID_DG2", "name": "AANVRAAG", "package_id": "EAPK_BD", "subjects": ["EAID_B"]},
    "EAID_DG3": {"id": "EAID_DG3", "name": "Intern", "package_id": "TECH", "subjects": ["EAID_B"]},
    "EAID_DG4": {"id": "EAID_DG4", "name": "Leeg", "package_id": "EAPK_BD", "subjects": ["ONBEKEND"]},
}
MARKERING = {"entiteiten": {
    "EAID_A": {"naam": "Vergunning", "beleidsdomein": "Vergunningen", "bo": "ja", "grond": "oordeel", "tekst_uit": "ggm"},
    "EAID_B": {"naam": "Aanvraag", "beleidsdomein": "Vergunningen", "bo": "ja", "grond": "oordeel", "tekst_uit": "ai",
               "bo_naam": "Aanvraag om vergunning", "bo_definitie": "Verzoek aan de gemeente om een vergunning."},
    "EAID_C": {"naam": "Omgevingsvergunning", "beleidsdomein": "Vergunningen", "bo": "ja", "grond": "wiki", "tekst_uit": "wiki",
               "bronnen": {"wiki": "omgevingsvergunning"}, "bo_definitie": "De vergunning voor een activiteit."},
    "EAID_D": {"naam": "AanvraagRegel", "beleidsdomein": "Vergunningen", "bo": "nee", "grond": "oordeel", "type": "Deel"},
    "EAID_T": {"naam": "GM_Point", "beleidsdomein": "", "bo": "nee", "grond": "filter", "type": "Techniek"}}}
GROEPEN = {"packages": {
    "EAPK_IV3": {"naam": "1 Veiligheid", "niveau": "iv3", "oud": "g-iv3", "grond": "naam"},
    "EAPK_BD": {"naam": "Vergunningen", "niveau": "beleidsdomein", "ouder": "EAPK_IV3", "oud": "g-bd", "grond": "naam"},
    "EAPK_LEEG": {"naam": "Leeg domein", "niveau": "beleidsdomein", "ouder": "EAPK_IV3", "grond": "nieuw",
                  "beschrijving": "Beschrijving uit het register."}}}
REGISTER = {"dataobjecten": {"EAID_D": {"naam": "AanvraagRegel", "type": "Opgaan", "grond": "oordeel", "in": "EAID_B"}}}

TARGET = """<?xml version="1.0" encoding="UTF-8"?>
<archimate:model xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:archimate="http://www.archimatetool.com/archimate" name="GEMMA GGM" id="m" version="5.0.0">
  <folder name="Business" id="f-bus" type="business"><folder name="_Sync GEMMA en project" id="f-s1"><folder name="GGM" id="f-s2">
    <folder name="Bedrijfsobjecten" id="f-bo">
      <element xsi:type="archimate:BusinessObject" name="Vergunning" id="id-bo-a">
        <documentation>Oude tekst.</documentation>
        <property key="Object ID" value="oid-a"/><property key="GGM-guid" value="{A}"/><property key="Toelichting" value="Eigen toelichting"/>
        <property key="Latest Sync Date" value="oud"/>
      </element>
      <element xsi:type="archimate:BusinessObject" name="Aanvraag" id="id-bo-b"><property key="GGM-guid" value="{B}"/>
        <property key="Object ID" value="oid-b"/></element>
    </folder></folder></folder></folder>
  <folder name="Application" id="f-app" type="application"><folder name="Data-objecten (GGM)" id="f-do">
    <element xsi:type="archimate:DataObject" name="Vergunning" id="id-do-a"><property key="GGM-guid-imported" value="{A}"/><property key="Object ID" value="oid-do-a"/></element>
    <element xsi:type="archimate:DataObject" name="Aanvraag" id="id-do-b"><property key="GGM-guid-imported" value="{B}"/></element>
  </folder></folder>
  <folder name="Other" id="f-other" type="other"><folder name="_Sync GEMMA en project" id="f-o1"><folder name="GGM" id="f-o2">
    <folder name="Beleidsdomeinen" id="f-bd">
      <element xsi:type="archimate:Grouping" name="Oude naam" id="g-bd"><documentation>Beschrijving van VNG.</documentation>
        <property key="Object ID" value="oid-g"/><property key="GEMMA type" value="Beleidsdomein"/><property key="layout direction BO" value="TB"/>
        <property key="Latest Sync Date" value="oud"/></element>
    </folder>
    <folder name="Taakvelden Iv3" id="f-iv3"><element xsi:type="archimate:Grouping" name="1 Veiligheid" id="g-iv3"/></folder>
    <element xsi:type="archimate:Grouping" name="Beleidsdomeinen ingedeeld in Iv3" id="g-wortel"><documentation>Hierarchie van de beleidsdomeinen.</documentation>
      <property key="Object ID" value="oid-w"/></element>
  </folder></folder></folder>
  <folder name="Relations" id="f-rel" type="relations"><folder name="Data-objecten (GGM)" id="f-reldo">
    <element xsi:type="archimate:AssociationRelationship" name="heeft" id="id-rel-r1" source="id-do-a" target="id-do-b">
      <property key="GGM-guid-imported" value="{R1}"/><property key="Object ID" value="oid-r1"/></element>
  </folder></folder>
</archimate:model>
"""


@pytest.fixture
def doel(tmp_path):
    pad = tmp_path / "doel.archimate"
    pad.write_text(TARGET, encoding="utf-8")
    return x.Doel(pad)


def _gegevens(markering=MARKERING, register=REGISTER, ents=ENTS, rels=RELS, groepen=GROEPEN, diagrammen=DIAGRAMMEN):
    ggm = g.Ggm({"entities": {e["id"]: e for e in ents}, "relations": {r["id"]: r for r in rels}, "packages": PK,
                 "diagrams": diagrammen})
    return x.Gegevens(ggm, json.loads(json.dumps(markering)), groepen, register, "2026-vng-ggm-3-0-0",
                      {"omgevingsvergunning": "elementpaginas/x/omgevingsvergunning.md"})


def _bouw(doel, uitgifte=None, **kw):
    uitgifte = uitgifte or x.Uitgifte(nieuw=iter(f"id-nieuw{n}" for n in range(1000)).__next__)
    b = x.Bouwer(_gegevens(**kw), doel, uitgifte)
    b.bouw()
    return b, uitgifte


def _el(b, key):
    return next(e for e in b.elementen if e["key"] == key)


def _rel(b, key):
    return next(r for r in b.relaties if r["key"] == key)


def test_doel_leest_objecten_mappen_en_guids(doel):
    assert doel.kandidaten("BusinessObject", "EAID_A") == ["id-bo-a"]
    assert doel.kandidaten("DataObject", "{A}") == ["id-do-a"]  # GGM-guid-imported, in het formaat van Archi
    assert doel.map_id("business", ("_Sync GEMMA en project", "GGM", "Bedrijfsobjecten")) == "f-bo"
    assert doel.relaties("Association", "id-do-a", "id-do-b") == ["id-rel-r1"]


def test_bestaand_object_houdt_id_en_object_id_en_nieuw_object_een_willekeurig_id(doel):
    b, u = _bouw(doel)
    bo = _el(b, "bo/EAID_A")
    assert bo["adoptId"] == "id-bo-a" and bo["plainProperties"]["Object ID"] == "oid-a"
    assert bo["plainProperties"]["GEMMA URL"] == "https://gemmaonline.nl/index.php/GEMMA/id-oid-a"
    assert bo["plainProperties"]["Toelichting"] == "Eigen toelichting"  # de eigen tekst van GEMMA blijft
    assert "Latest Sync Date" not in bo["plainProperties"]  # vervallen
    nieuw = _el(b, "bo/EAID_C")
    assert nieuw["adoptId"].startswith("id-nieuw") and "Object ID" not in nieuw["plainProperties"]
    assert "GEMMA URL" not in nieuw["plainProperties"]
    assert _el(b, "do/EAID_A")["adoptId"] == "id-do-a" and _el(b, "do/EAID_A")["plainProperties"]["Object ID"] == "oid-do-a"
    assert "bo/EAID_C" in u.willekeurig and "bo/EAID_A" not in u.willekeurig


def test_naam_en_definitie_volgen_besluit_3(doel):
    b, _ = _bouw(doel)
    ggm_bo = _el(b, "bo/EAID_A")
    assert ggm_bo["name"] == "Vergunning" and ggm_bo["documentation"] == "Toestemming van de gemeente."
    assert "GGM-naam" not in ggm_bo["plainProperties"] and "GGM-definitie" not in ggm_bo["plainProperties"]
    ai = _el(b, "bo/EAID_B")
    assert ai["name"] == "Aanvraag om vergunning" and ai["documentation"] == "Verzoek aan de gemeente om een vergunning."
    assert ai["plainProperties"]["GGM-naam"] == "Aanvraag" and ai["plainProperties"]["GGM-definitie"] == "Verzoek om een besluit."
    assert ai["properties"]["tekst uit"] == "ai"
    wiki = _el(b, "bo/EAID_C")
    assert "GGM-naam" not in wiki["plainProperties"] and wiki["plainProperties"]["GGM-definitie"] == "Vergunning voor een activiteit."
    assert wiki["properties"]["pagina"] == "elementpaginas/x/omgevingsvergunning.md"
    do = _el(b, "do/EAID_B")  # het data-object houdt de GGM-tekst
    assert do["name"] == "Aanvraag" and do["documentation"] == "Verzoek om een besluit."
    assert do["plainProperties"]["ArchiMate-type"] == "Business object" and _el(b, "do/EAID_D")["plainProperties"]["ArchiMate-type"] == "Data object"
    assert _el(b, "bo/EAID_B")["plainProperties"]["GGM-release"] == "3.0.0"


def test_een_bo_dat_een_archiefkopie_overneemt_krijgt_het_oude_id(doel):
    markering = json.loads(json.dumps(MARKERING))
    markering["entiteiten"]["EAID_C"]["neemt_over_van"] = "EAID_A"
    markering["entiteiten"]["EAID_A"].update({"bo": "nee", "type": "Archiefkopie", "grond": "filter"})
    b, _ = _bouw(doel, markering=markering)
    assert _el(b, "bo/EAID_C")["adoptId"] == "id-bo-a"
    assert _el(b, "bo/EAID_C")["plainProperties"]["Object ID"] == "oid-a"


def test_een_oud_id_wordt_maar_een_keer_vergeven(doel):
    markering = json.loads(json.dumps(MARKERING))
    markering["entiteiten"]["EAID_C"]["neemt_over_van"] = "EAID_A"  # EAID_A is zelf BO en heeft zijn id al
    b, _ = _bouw(doel, markering=markering)
    ids = [e["adoptId"] for e in b.elementen] + [r["adoptId"] for r in b.relaties]
    assert len(ids) == len(set(ids))
    assert _el(b, "bo/EAID_A")["adoptId"] == "id-bo-a" and _el(b, "bo/EAID_C")["adoptId"] != "id-bo-a"


def test_relaties_en_aggregaties_met_hun_types_en_mappen(doel):
    b, _ = _bouw(doel)
    r1 = _rel(b, "rel-do/EAID_R1")
    assert (r1["type"], r1["adoptId"], r1["folder"], r1["plainProperties"]["GGM-uml-type"]) == ("Association", "id-rel-r1", "rel-do", "Association")
    assert r1["plainProperties"]["Object ID"] == "oid-r1" and r1["plainProperties"]["GGM-guid"] == "{R1}"
    r2 = _rel(b, "rel-do/EAID_R2")
    assert r2["type"] == "Specialization" and r2["plainProperties"]["GGM-uml-type"] == "Generalization"
    realisatie = _rel(b, "realisatie/EAID_A")
    assert (realisatie["type"], realisatie["source"], realisatie["target"]) == ("Realization", "do/EAID_A", "bo/EAID_A")
    assert realisatie["name"] == "realiseert bedrijfsobject" and realisatie["folder"] == "rel-realisatie"
    bd = _rel(b, "bd-do/EAPK_BD/EAID_A")
    assert (bd["type"], bd["source"], bd["target"], bd["folder"]) == ("Aggregation", "groep/EAPK_BD", "do/EAID_A", "rel-bd-do")
    assert _rel(b, "bd-bo/EAPK_BD/EAID_A")["folder"] == "rel-bd-bo"


@pytest.mark.parametrize("uml, extra, verwacht", [
    ("Generalization", {}, ("Specialization", False)),
    ("Aggregation", {"aggregatie": "composite", "geheel": "source"}, ("Composition", False)),
    ("Aggregation", {"aggregatie": "shared", "geheel": "target"}, ("Aggregation", True)),
    ("Aggregation", {"aggregatie": "shared"}, ("Association", False)),  # geen geheel: geen richting
    ("Usage", {}, ("Association", False)),
    ("Abstraction", {}, ("Association", False)),
])
def test_het_uml_type_gaat_naar_het_archimate_type_met_het_geheel_als_bron(uml, extra, verwacht):
    assert x.archimate_relatie(uml, {"uml_type": uml, **extra}) == verwacht


def test_een_aggregatie_met_het_geheel_als_doel_draait_om_bij_de_data_objecten_en_de_bo_s(doel):
    agg = {**_r("EAID_R5", "EAID_B", "EAID_A", "Aggregation", "bevat"), "aggregatie": "composite", "geheel": "target"}
    b, _ = _bouw(doel, rels=RELS + [agg])
    r5 = _rel(b, "rel-do/EAID_R5")
    assert (r5["type"], r5["source"], r5["target"], r5["plainProperties"]["GGM-uml-type"]) == \
        ("Composition", "do/EAID_A", "do/EAID_B", "Aggregation")
    bo = next(r for r in b.relaties if r["key"].startswith("bo-rel/EAID_B/EAID_A/Aggregation/bevat"))
    assert (bo["type"], bo["source"], bo["target"]) == ("Composition", "bo/EAID_A", "bo/EAID_B")


def test_afgeleide_bo_relatie_noemt_de_vervangen_relatie_en_een_rechtstreekse_de_guid(doel):
    b, _ = _bouw(doel)
    rechtstreeks = next(r for r in b.relaties if r["key"].startswith("bo-rel/EAID_A/EAID_B/Association/heeft"))
    assert rechtstreeks["folder"] == "rel-bo" and rechtstreeks["plainProperties"]["GGM-guid"] == "{R1}"
    assert rechtstreeks["properties"] == {"herkomst": "rechtstreeks"}
    afgeleid = next(r for r in b.relaties if r["key"].startswith("bo-rel/EAID_B/EAID_A/Association/valt onder"))
    assert afgeleid["folder"] == "rel-bo-afgeleid" and afgeleid["properties"] == {"herkomst": "opgaan", "vervangt": "{R4}"}
    assert "GGM-guid" not in afgeleid["plainProperties"]
    sp = next(r for r in b.relaties if r["type"] == "Specialization" and r["key"].startswith("bo-rel/"))
    assert (sp["source"], sp["target"]) == ("bo/EAID_C", "bo/EAID_A")


def test_groepen_zetten_de_oude_groep_voort_en_een_leeg_domein_krijgt_zijn_eigen_map(doel):
    b, _ = _bouw(doel)
    bd = _el(b, "groep/EAPK_BD")
    assert bd["adoptId"] == "g-bd" and bd["name"] == "Vergunningen" and bd["documentation"] == "Beschrijving van VNG."
    assert bd["folder"] == "bd" and bd["scope"] == ["ggm", "gemma"]
    assert bd["plainProperties"] == {"Object ID": "oid-g", "GGM-type": "Beleidsdomein", "GGM-guid": "{BD}",
                                     "GEMMA type": "Beleidsdomein", "layout direction BO": "TB"}
    assert "Latest Sync Date" not in bd["plainProperties"]
    iv3 = _el(b, "groep/EAPK_IV3")
    assert iv3["adoptId"] == "g-iv3" and iv3["folder"] == "iv3" and iv3["plainProperties"]["GEMMA sortering"] == "b"
    leeg = _el(b, "groep/EAPK_LEEG")
    assert leeg["folder"] == "bd-leeg" and leeg["scope"] == ["ggm"] and leeg["documentation"] == "Beschrijving uit het register."
    assert leeg["adoptId"].startswith("id-nieuw") and leeg["plainProperties"]["GEMMA type"] == "Beleidsdomein"
    assert _rel(b, "iv3/EAPK_IV3/EAPK_BD")["scope"] == ["gemma", "ggm"]
    assert _rel(b, "iv3/EAPK_IV3/EAPK_LEEG")["scope"] == ["ggm"]


def test_de_wortelgroep_van_het_oude_model_blijft_boven_de_iv3_groepen(doel):
    b, _ = _bouw(doel)
    wortel = _el(b, "groep/wortel")
    assert wortel["adoptId"] == "g-wortel" and wortel["folder"] == "wortel" and wortel["documentation"] == "Hierarchie van de beleidsdomeinen."
    assert wortel["plainProperties"] == {"Object ID": "oid-w"}
    r = _rel(b, "wortel/EAPK_IV3")
    assert (r["source"], r["target"], r["type"]) == ("groep/wortel", "groep/EAPK_IV3", "Aggregation")


def test_diagramgroepen_alleen_voor_gewone_diagrammen_met_objecten_en_beleidsdomein(doel):
    b, _ = _bouw(doel)
    assert set(b.diagrammen) == {"EAID_DG1"}  # DG2 is een detaildiagram (hoofdletters), DG3 technisch, DG4 zonder object
    groep = _el(b, "groep/EAID_DG1")
    assert groep["folder"] == "diagram" and groep["plainProperties"]["GGM-type"] == "Diagram"
    assert _rel(b, "diagram-do/EAID_DG1/EAID_A")["scope"] == ["ggm"]
    assert _rel(b, "diagram-bo/EAID_DG1/EAID_A")["scope"] == ["gemma", "ggm"]
    assert not any(r["key"] == "diagram-do/EAID_DG1/ONBEKEND" for r in b.relaties)


def test_object_zonder_beleidsdomein_krijgt_geen_aggregatie(doel):
    b, _ = _bouw(doel)
    assert b.zonder_domein == ["EAID_T"]
    assert not any(r["key"].endswith("/EAID_T") and r["key"].startswith("bd-") for r in b.relaties)


def test_alternate_name_alleen_bij_een_gedeelde_naam(doel):
    ents = [*ENTS, _e("EAID_V2", "Vergunning", doc="Een ander begrip.")]
    markering = json.loads(json.dumps(MARKERING))
    b, _ = _bouw(doel, ents=ents, markering=markering)
    assert _el(b, "do/EAID_A")["plainProperties"]["Alternate name"] == "Vergunning (Vergunningen)"
    assert "Alternate name" not in _el(b, "do/EAID_B")["plainProperties"]


def _json(doel, uitgifte=None):
    uitgifte = uitgifte or x.Uitgifte(nieuw=iter(f"id-nieuw{n}" for n in range(1000)).__next__)
    b = x.Bouwer(_gegevens(), doel, uitgifte)
    b.bouw()
    return b, x.export_json(b, "ggm", doel, uitgifte, "GEMMA GGM", "x"), x.export_json(b, "gemma", doel, uitgifte, "GEMMA", "y"), uitgifte


def test_het_gemma_bestand_heeft_alleen_de_bo_kant_en_dezelfde_id_s(doel):
    b, ggm, gemma, _ = _json(doel)
    assert {e["type"] for e in gemma["elements"]} == {"BusinessObject", "Grouping"}
    assert not any(e["key"].startswith("do/") for e in gemma["elements"])
    assert not any(r["key"].startswith(("rel-do/", "realisatie/", "bd-do/", "diagram-do/")) for r in gemma["relations"])
    assert "groep/EAPK_LEEG" not in {e["key"] for e in gemma["elements"]} and "groep/EAPK_LEEG" in {e["key"] for e in ggm["elements"]}
    ids = {e["key"]: e["adoptId"] for e in ggm["elements"]}
    assert all(e["adoptId"] == ids[e["key"]] for e in gemma["elements"])  # ook de willekeurige id's
    sleutels = {e["key"] for e in gemma["elements"]}
    assert all(r["source"] in sleutels and r["target"] in sleutels for r in gemma["relations"])
    assert ggm["convention"] == "2" and ggm["prefix"] == "wiki-gemma-ggm"


def test_mappen_krijgen_het_id_van_het_doelmodel_en_een_ontbrekende_een_eigen_id(doel):
    _, ggm, _, u = _json(doel)
    mappen = {m["key"]: m for m in ggm["folders"]}
    assert mappen["business/_Sync GEMMA en project/GGM/Bedrijfsobjecten"]["adoptId"] == "f-bo"
    assert mappen["business/_Sync GEMMA en project/GGM"]["parent"] == "business/_Sync GEMMA en project"
    assert mappen["business/_Sync GEMMA en project"]["parent"] == "business"
    assert mappen["other/_Sync GEMMA en project/GGM/Diagrammen"]["adoptId"].startswith("id-nieuw")
    assert next(e for e in ggm["elements"] if e["key"] == "bo/EAID_A")["folder"] == "business/_Sync GEMMA en project/GGM/Bedrijfsobjecten"
    assert all(r["folder"].startswith("relations") for r in ggm["relations"])


def test_een_tweede_export_tegen_het_bijgewerkte_doelmodel_vindt_alles_terug(doel, tmp_path):
    """Na de import staat elk object met zijn GGM-guid in het doelmodel: geen willekeurige id's meer."""
    b, ggm, _, u = _json(doel)
    assert u.willekeurig
    nieuw = tmp_path / "na-import.archimate"
    nieuw.write_text(_als_archimate(ggm), encoding="utf-8")
    b2, ggm2, _, u2 = _json(x.Doel(nieuw), x.Uitgifte(nieuw=lambda: pytest.fail("nieuw id")))
    assert not u2.willekeurig
    assert {e["key"]: e["adoptId"] for e in ggm2["elements"]} == {e["key"]: e["adoptId"] for e in ggm["elements"]}
    assert {r["key"]: r["adoptId"] for r in ggm2["relations"]} == {r["key"]: r["adoptId"] for r in ggm["relations"]}


def _als_archimate(export: dict) -> str:
    """Een doelmodel zoals Archi het na de import bewaart: elk object met zijn eigenschappen, in zijn map."""
    mappen = {m["key"]: m for m in export["folders"]}

    def pad(sleutel):
        namen = []
        while sleutel in mappen:
            namen.insert(0, mappen[sleutel]["name"])
            sleutel = mappen[sleutel]["parent"]
        return sleutel, namen

    delen = []
    for kind, lijst in (("e", export["elements"]), ("r", export["relations"])):
        for o in lijst:
            top, namen = pad(o["folder"])
            props = "".join(f'<property key={quoteattr(k)} value={quoteattr(v)}/>' for k, v in o.get("plainProperties", {}).items())
            soort = o["type"] + ("Relationship" if kind == "r" else "")
            ends = f' source="{_id(export, o["source"])}" target="{_id(export, o["target"])}"' if kind == "r" else ""
            delen.append((top, namen, f'<element xsi:type="archimate:{soort}" name={quoteattr(o.get("name", ""))} id="{o["adoptId"]}"{ends}>{props}</element>'))
    uit = ['<?xml version="1.0" encoding="UTF-8"?><archimate:model xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
           'xmlns:archimate="http://www.archimatetool.com/archimate" name="n" id="m" version="5.0.0">']
    for top in sorted({d[0] for d in delen}):
        uit.append(f'<folder name="{top}" id="top-{top}" type="{top}">')
        bomen = {}
        for t, namen, xml in delen:
            if t == top:
                bomen.setdefault(tuple(namen), []).append(xml)
        for namen, xmls in bomen.items():
            uit.append("".join(f'<folder name="{n}" id="x">' for n in namen) + "".join(xmls) + "</folder>" * len(namen))
        uit.append("</folder>")
    uit.append("</archimate:model>")
    return "".join(uit)


def _id(export, sleutel):
    return next(e["adoptId"] for e in export["elements"] if e["key"] == sleutel)


def test_de_generator_accepteert_de_json_met_het_doelmodel(doel, tmp_path):
    skill = x.skill_map() / "scripts" / "archimate_export.py"
    if not skill.exists():
        pytest.skip("de skill archimate-export staat niet in ~/ai (ARCHIMATE_EXPORT_SKILL)")
    _, ggm, gemma, _ = _json(doel)
    pad = tmp_path / "doel.archimate"
    pad.write_text(TARGET, encoding="utf-8")
    for naam, data in (("ggm", ggm), ("gemma", gemma)):
        invoer = tmp_path / f"{naam}.json"
        invoer.write_text(json.dumps(data), encoding="utf-8")
        run = subprocess.run([sys.executable, str(skill), str(invoer), "--target", str(pad), "--check"], capture_output=True, text=True)
        assert run.returncode == 0, run.stderr


def test_rapport_noemt_aantallen_nieuwe_en_vervallen_objecten(doel):
    b, ggm, gemma, _ = _json(doel)
    tekst = x.rapport(b, doel, {"ggm": ggm, "gemma": gemma})
    assert "# Rapport export GEMMA-GGM (GGM 3.0.0)" in tekst
    assert "## Nieuwe BO's (1)" in tekst and "- Omgevingsvergunning (Vergunningen)" in tekst
    assert "## Eerder BO, nu geen BO (0)" in tekst
    assert re.search(r"\| Data-objecten \| 5 \| 0 \|", tekst)
    assert "Objecten zonder beleidsdomein (geen aggregatie vanuit een groep): 1." in tekst


def test_een_voortgezette_groep_houdt_haar_schrijfwijze(doel):
    groepen = {"packages": {**GROEPEN["packages"], "EAPK_IV3": {**GROEPEN["packages"]["EAPK_IV3"], "naam": "1 VEILIGHEID"}}}
    b, _ = _bouw(doel, groepen=groepen)
    assert _el(b, "groep/EAPK_IV3")["name"] == "1 Veiligheid"
