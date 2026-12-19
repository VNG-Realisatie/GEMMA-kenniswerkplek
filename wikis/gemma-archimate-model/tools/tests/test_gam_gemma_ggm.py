"""tools/gemma_ggm.py: filter, markeervolgorde, guids, Bedrijfsarchitectuur-wiki, vervangende relaties en de registers."""
import jsonschema
import pytest
from gam_hulp import WIKI

import gemma_ggm as g

PK = {
    "ROOT": {"id": "ROOT", "name": "GGM", "parent_id": None, "stereotype": "Basismodel"},
    "IV3": {"id": "IV3", "name": "1 Veiligheid", "parent_id": "ROOT", "stereotype": "Domein"},
    "BD": {"id": "BD", "name": "Vergunningen", "parent_id": "IV3", "stereotype": "Domein"},
    "M": {"id": "M", "name": "Model Vergunningen", "parent_id": "BD", "stereotype": ""},
    "GA": {"id": "GA", "name": "Groepattribuutsoort", "parent_id": "M", "stereotype": ""},
    "AR": {"id": "AR", "name": "archief", "parent_id": "M", "stereotype": ""},
    "BOR": {"id": "BOR", "name": "Beheer Openbare Ruimte", "parent_id": "IV3", "stereotype": "Domein"},
    "IMB": {"id": "IMB", "name": "Model IMBOR", "parent_id": "BOR", "stereotype": ""},
}


def _e(guid, naam, pakket="M", uml="Class", stereotype="Objecttype"):
    return {"id": guid, "name": naam, "package_id": pakket, "uml_type": uml, "stereotype": stereotype}


def _r(rid, bron, doel, uml="Association", naam=""):
    return {"id": rid, "name": naam, "uml_type": uml, "source_id": bron, "target_id": doel}


def _ggm(entiteiten, relaties=()):
    return g.Ggm({"entities": {e["id"]: e for e in entiteiten}, "relations": {r["id"]: r for r in relaties},
                  "packages": PK, "diagrams": {}})


IMBOR = [_e("EAID_OBJ", "Object", "IMB"), _e("EAID_GEO", "Geo-object", "IMB"), _e("EAID_CON", "Constructie", "IMB"),
         _e("EAID_KW", "Kunstwerk", "IMB"), _e("EAID_BRUG", "Brug", "IMB"), _e("EAID_GROEN", "Groenobject", "IMB")]
IMBOR_REL = [_r("G1", "EAID_GEO", "EAID_OBJ", "Generalization"), _r("G2", "EAID_CON", "EAID_GEO", "Generalization"),
             _r("G3", "EAID_KW", "EAID_CON", "Generalization"), _r("G4", "EAID_BRUG", "EAID_KW", "Generalization"),
             _r("G5", "EAID_GROEN", "EAID_GEO", "Generalization")]


def test_guid_heen_en_terug():
    assert g.guid_uit_archi("{81efbdce-E500-4a1b-9c2d-0123456789AB}") == "EAID_81EFBDCE_E500_4A1B_9C2D_0123456789AB"
    assert g.guid_naar_archi("EAID_81EFBDCE_E500_4A1B") == "{81EFBDCE-E500-4A1B}"


@pytest.mark.parametrize("entiteit, soort", [
    (_e("EAID_1", "Soort besluit", uml="Enumeration", stereotype=""), "Waardelijst"),
    (_e("EAID_1", "GM_Point", stereotype="Interface"), "Techniek"),
    (_e("EAID_1", "Adresgegevens", "GA"), "Techniek"),
    (_e("EAID_1", "Pand", "AR"), "Archiefkopie"),
    (_e("EAID_1", "Vergunningtype"), None),  # een typering valideert de AI
    (_e("EAID_1", "Vergunning"), None),
])
def test_filtertype(entiteit, soort):
    assert g.filtertype(_ggm([entiteit]), "EAID_1") == soort


def test_filter_imbor_alleen_hoofdgroep():
    ggm = _ggm(IMBOR, IMBOR_REL)
    assert g.filtertype(ggm, "EAID_GEO") == "IMBOR-bovenlaag"
    assert g.filtertype(ggm, "EAID_CON") == "IMBOR-bovenlaag"
    assert g.filtertype(ggm, "EAID_KW") is None  # subtype van Constructie: hoofdgroep
    assert g.filtertype(ggm, "EAID_GROEN") is None  # subtype van Geo-object: hoofdgroep
    assert g.filtertype(ggm, "EAID_BRUG") == "IMBOR-subtype"
    assert ggm.imbor_hoofdgroepen_boven("EAID_BRUG") == ["EAID_KW"]


def test_beleidsdomein_is_het_diepste_domein():
    ggm = _ggm([_e("EAID_1", "Vergunning"), _e("EAID_2", "Brug", "IMB")])
    assert ggm.beleidsdomein(ggm.entities["EAID_1"]) == "Vergunningen"
    assert ggm.beleidsdomein(ggm.entities["EAID_2"]) == "Beheer Openbare Ruimte"
    assert [p["name"] for p in ggm.domeinen("M")] == ["1 Veiligheid", "Vergunningen"]


@pytest.mark.parametrize("filter_, bronnen, vorig, verwacht", [
    (None, {}, {"besluit": {"datum": "2026-12-19", "bo": "nee"}, "bo": "nee", "grond": "besluit"}, ("nee", "besluit")),
    ("Techniek", {"oud": "bo", "ba": "bo"}, {"besluit": {"datum": "2026-12-19", "bo": "ja"}}, ("ja", "besluit")),
    ("Waardelijst", {}, {}, ("nee", "filter")),
    ("Archiefkopie", {"oud": "bo"}, {}, ("open", "open")),
    ("Techniek", {"wiki": "vergunning"}, {}, ("open", "open")),
    (None, {"wiki": "vergunning", "oud": "do"}, {}, ("ja", "wiki")),
    # Besluit 2: de oude markering en de Bedrijfsarchitectuur-wiki beslissen niet meer; de AI valideert.
    (None, {"oud": "bo", "ba": "bo"}, {}, ("open", "open")),
    (None, {"oud": "do", "ba": "ondersteunend"}, {}, ("open", "open")),
    (None, {"ba": "bo"}, {}, ("open", "open")),
    (None, {"oud": "bo"}, {"bo": "nee", "grond": "oordeel", "type": "Indeling", "reden": "x"}, ("nee", "oordeel")),
    (None, {}, {}, ("open", "open")),
])
def test_markeervolgorde(filter_, bronnen, vorig, verwacht):
    u = g.uitkomst(filter_, bronnen, vorig)
    assert (u["bo"], u["grond"]) == verwacht


def test_filter_geeft_type():
    assert g.uitkomst("Waardelijst", {}, {}) == {"bo": "nee", "grond": "filter", "type": "Waardelijst"}


def test_besluit_houdt_type_en_laat_de_vraag_vallen():
    vorig = {"bo": "open", "grond": "open", "type": "Variant", "variant_van": "EAID_P", "voorleggen": {"vraag": "?", "opties": ["a", "b"]},
             "besluit": {"datum": "2026-12-19", "bo": "nee"}}
    assert g.uitkomst(None, {}, vorig) == {"bo": "nee", "grond": "besluit", "type": "Variant", "variant_van": "EAID_P"}


def test_oordeel_houdt_zijn_velden():
    vorig = {"bo": "nee", "grond": "oordeel", "type": "Variant", "variant_van": "EAID_X", "reden": "soort Factuur"}
    assert g.uitkomst(None, {}, vorig) == vorig
    hernoemd = {"bo": "ja", "grond": "oordeel", "reden": "eigen definitie", "bo_naam": "Invorderingsdebiteur"}
    assert g.uitkomst(None, {"ba": "duplicaat"}, hernoemd) == hernoemd


@pytest.mark.parametrize("dekking, soort", [
    ("[[Wiki/Bedrijfsobjecten/x\\|Aanwezige Deelnemer]] ✅", "bo"),
    ("beschrijft [[Wiki/Bedrijfsobjecten/x\\|Vergadering]]", "ondersteunend"),
    ("via Zaak → [[Wiki/Bedrijfsobjecten/x\\|Zaak]]", "ondersteunend"),
    ("specialisatie van [[Wiki/Bedrijfsobjecten/x\\|Zaak]]", "ondersteunend"),
    ("n.v.t. (technisch)", "nvt"),
    ("⚠️ geen BO bereikbaar", "geen"),
    ("⚠️ ter discussie tussen A en B", "geen"),
])
def test_ba_dekking_soort(dekking, soort):
    assert g.ba_dekking_soort(dekking) == soort


def test_ba_bronnen_lezen():
    bo_tekst = (
        "<!-- bestand: Wiki/Bedrijfsobjecten/a/vergunning.md -->\n---\nnaam: Vergunning\nggm_guid: EAID_abc\n"
        "ggm_duplicaat_entiteiten:\n  - guid: EAID_def\n    naam: Vergunning\n---\n# Vergunning\n"
        "<!-- bestand: Wiki/Bedrijfsobjecten/a/index.md -->\n# Index zonder frontmatter\n")
    assert g.ba_bedrijfsobjecten(bo_tekst) == ({"EAID_ABC": "Vergunning"}, {"EAID_DEF": "Vergunning"})
    dekking_tekst = (
        "## Vergunningen\n\n| GGM-entiteit | BO / Dekking | x |\n|---|---|---|\n"
        "| [[Wiki/GGM/a\\|Vergunning]] | [[Wiki/Bedrijfsobjecten/a\\|Vergunning]] ✅ | — |\n"
        "| [[Wiki/GGM/a\\|Voorschrift]] | onderdeel van [[Wiki/Bedrijfsobjecten/a\\|Vergunning]] | detail |\n")
    assert g.ba_dekking(dekking_tekst) == {("Vergunning", "Vergunningen"): "bo", ("Voorschrift", "Vergunningen"): "ondersteunend"}


def _keten():
    """A – X – B (kies), A – Y – Z – C (lang pad), D – W (doodlopend), E – V – F, G (meer dan twee BO-buren)."""
    namen = "A B C D E F G H X Y Z W V".split()
    ents = [_e(f"EAID_{n}", n) for n in namen]
    rel = [_r("R1", "EAID_A", "EAID_X", naam="heeft"), _r("R2", "EAID_X", "EAID_B", naam="betreft"),
           _r("R3", "EAID_A", "EAID_Y"), _r("R4", "EAID_Y", "EAID_Z"), _r("R5", "EAID_Z", "EAID_C"),
           _r("R6", "EAID_D", "EAID_W"),
           _r("R7", "EAID_E", "EAID_V"), _r("R8", "EAID_V", "EAID_F"), _r("R9", "EAID_V", "EAID_G"),
           _r("R10", "EAID_H", "EAID_V", "Generalization")]
    return _ggm(ents, rel), {f"EAID_{n}" for n in "ABCDEFGH"}


def test_vervangingen():
    ggm, bos = _keten()
    v = g.vervangingen(ggm, bos)
    assert v["EAID_X"]["soort"] == "kies"
    assert {n["relatie"] for n in v["EAID_X"]["buren"]} == {"R1", "R2"}
    assert v["EAID_V"]["soort"] == "melden" and v["EAID_V"]["reden"] == "meer dan twee BO-buren"
    assert v["EAID_Y"]["soort"] == "melden" and v["EAID_Y"]["verder"] == ["EAID_C"]
    assert v["EAID_Z"]["verder"] == ["EAID_A"]
    assert "EAID_W" not in v  # doodlopende tak vervalt zonder melding


def test_geen_vervanger_als_de_bos_al_verbonden_zijn():
    ggm, bos = _keten()
    ggm.relations["R11"] = _r("R11", "EAID_B", "EAID_A")
    assert "EAID_X" not in g.vervangingen(ggm, bos)


def test_schemas_en_check_export(tmp_path):
    wiki = tmp_path / "wiki"
    (wiki / "schemas").mkdir(parents=True)
    for naam in g.SCHEMA.values():
        (wiki / "schemas" / f"{naam}.schema.json").write_text(
            (WIKI / "schemas" / f"{naam}.schema.json").read_text(encoding="utf-8"), encoding="utf-8")
    g.schrijf(wiki / g.MARKERING, {"release": "r", "entiteiten": {
        "EAID_A": {"naam": "A", "beleidsdomein": "Vergunningen", "bo": "ja", "grond": "oordeel", "reden": "x"},
        "EAID_B": {"naam": "B", "beleidsdomein": "Vergunningen", "bo": "open", "grond": "open",
                   "voorleggen": {"vraag": "BO?", "opties": ["BO", "geen BO"]}}}}, "")
    g.schrijf(wiki / g.GROEPEN, {"release": "r", "packages": {"BD": {"naam": "Vergunningen", "niveau": "beleidsdomein",
                                 "ouder": "IV3", "oud": "id-1", "grond": "naam"}}, "oude_groepen": {}}, "")
    g.schrijf(wiki / g.RELATIES, {"release": "r", "vervangingen": {"EAID_X": {"naam": "X", "soort": "kies", "buren": [
        {"bo": "EAID_A", "naam": "A", "relatie": "R1"}]}}}, "")
    assert g.check(wiki) == []
    meldingen = g.check(wiki, export=True)
    assert len(meldingen) == 2 and "EAID_B (B) is nog open" in meldingen[0] and "EAID_X (X)" in meldingen[1]


@pytest.mark.parametrize("item", [
    {"bo": "nee", "grond": "oordeel", "type": "Deel"},  # zonder reden
    {"bo": "nee", "grond": "oordeel", "reden": "x"},  # geen BO zonder type
    {"bo": "nee", "grond": "oordeel", "reden": "x", "type": "Variant"},  # Variant zonder variant_van
    {"bo": "nee", "grond": "oordeel", "reden": "x", "type": "Deel", "variant_van": "EAID_B"},  # variant_van zonder Variant
    {"bo": "ja", "grond": "oordeel", "reden": "x", "type": "Deel"},  # BO met een type
    {"bo": "nee", "grond": "filter", "type": "Deel"},  # het filter geeft alleen filtertypen
])
def test_schema_markering_weigert(item):
    s = g.schema("gemma-ggm-markering", WIKI)
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate({"release": "r", "entiteiten": {"EAID_A": {"naam": "A", "beleidsdomein": "", **item}}}, s)


def test_variant_moet_naar_een_bo_leiden(tmp_path):
    wiki = tmp_path / "wiki"
    (wiki / "schemas").mkdir(parents=True)
    for naam in g.SCHEMA.values():
        (wiki / "schemas" / f"{naam}.schema.json").write_text(
            (WIKI / "schemas" / f"{naam}.schema.json").read_text(encoding="utf-8"), encoding="utf-8")
    g.schrijf(wiki / g.MARKERING, {"release": "r", "entiteiten": {
        "EAID_A": {"naam": "A", "beleidsdomein": "", "bo": "nee", "grond": "oordeel", "type": "Variant", "variant_van": "EAID_B", "reden": "x"},
        "EAID_B": {"naam": "B", "beleidsdomein": "", "bo": "nee", "grond": "oordeel", "type": "Deel", "reden": "x"}}}, "")
    meldingen = g.check(wiki)
    assert any("EAID_A (A) is een Variant van EAID_B" in m for m in meldingen)


def test_vertegenwoordigd_en_doorgegeven():
    """S is een specialisatie van BO P, K een archiefkopie van BO Q: hun relaties gaan naar P en Q."""
    ents = [_e(f"EAID_{n}", n) for n in "P S A B".split()] + [_e("EAID_Q", "Gemeente"), _e("EAID_K", "Gemeente", "GA")]
    rel = [_r("G1", "EAID_S", "EAID_P", "Generalization"), _r("R1", "EAID_A", "EAID_S", naam="heeft"),
           _r("R2", "EAID_S", "EAID_P"), _r("R3", "EAID_B", "EAID_K", naam="valt onder"), _r("R4", "EAID_A", "EAID_K")]
    ggm = _ggm(ents, rel)
    markering = {"entiteiten": {
        "EAID_P": {"naam": "P", "bo": "ja"}, "EAID_A": {"naam": "A", "bo": "ja"}, "EAID_B": {"naam": "B", "bo": "ja"},
        "EAID_Q": {"naam": "Gemeente", "bo": "ja"},
        "EAID_S": {"naam": "S", "bo": "nee", "type": "Variant", "variant_van": "EAID_P"},
        "EAID_K": {"naam": "Gemeente", "bo": "nee", "type": "Variant", "variant_van": "EAID_Q"}}}
    bos = g.bo_set(markering)
    rep = g.vertegenwoordigd(ggm, markering)
    assert rep == {"EAID_S": "EAID_P", "EAID_K": "EAID_Q"}
    door = {(d["bron"], d["doel"]): d["relatie"] for d in g.doorgegeven(ggm, bos, rep)}
    assert door == {("EAID_A", "EAID_P"): "R1", ("EAID_B", "EAID_Q"): "R3", ("EAID_A", "EAID_Q"): "R4"}  # R2 is met P zelf
    assert g.vervangingen(ggm, bos, rep) == {}  # zonder rep was K een tussenobject tussen A en B


def test_check_export_vervanging_met_besluit(tmp_path):
    wiki = tmp_path / "wiki"
    (wiki / "schemas").mkdir(parents=True)
    for naam in g.SCHEMA.values():
        (wiki / "schemas" / f"{naam}.schema.json").write_text(
            (WIKI / "schemas" / f"{naam}.schema.json").read_text(encoding="utf-8"), encoding="utf-8")
    g.schrijf(wiki / g.MARKERING, {"release": "r", "entiteiten": {}}, "")
    g.schrijf(wiki / g.GROEPEN, {"release": "r", "packages": {}, "oude_groepen": {}}, "")
    buren = [{"bo": "EAID_A", "naam": "A", "relatie": "R1"}, {"bo": "EAID_B", "naam": "B", "relatie": "R2"}]
    g.schrijf(wiki / g.RELATIES, {"release": "r", "vervangingen": {
        "EAID_X": {"naam": "X", "soort": "kies", "buren": buren, "besluit": {"datum": "2026-12-19", "geen": True}},
        "EAID_Y": {"naam": "Y", "soort": "melden", "buren": buren, "besluit": {"datum": "2026-12-19", "relaties": [
            {"keuze": "EAID_R1", "naar": "EAID_B", "label": "heeft"}]}}}}, "")
    assert g.check(wiki, export=True) == []


def test_variant_via_een_keten():
    ent = {"EAID_P": {"bo": "ja"}, "EAID_S": {"bo": "nee", "type": "Variant", "variant_van": "EAID_P"},
           "EAID_T": {"bo": "nee", "type": "Variant", "variant_van": "EAID_S"},
           "EAID_D": {"bo": "nee", "type": "Deel"}, "EAID_U": {"bo": "nee", "type": "Variant", "variant_van": "EAID_D"}}
    assert g.variant_doel(ent, "EAID_T", {"EAID_P"}) == "EAID_P"
    assert g.variant_doel(ent, "EAID_U", {"EAID_P"}) is None
