"""tools/gemma_ggm.py: filter, markeervolgorde, guids, Bedrijfsarchitectuur-wiki, de afleiding van BO-relaties en de registers."""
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


def test_tekst_volgens_besluit_3():
    bo = {"naam": "IngeschrevenPersoon", "bo": "ja", "grond": "wiki"}
    wiki = {"id": "ingeschreven-persoon", "naam": "Ingeschreven persoon", "definitie": "Persoon  in de BRP."}
    assert g.tekst(bo, "IngeschrevenPersoon", wiki, {"tekst_uit": "ggm"}) == {
        **bo, "tekst_uit": "wiki", "bo_naam": "Ingeschreven persoon", "bo_definitie": "Persoon in de BRP."}
    assert "bo_naam" not in g.tekst(bo, "Ingeschreven persoon", {**wiki}, {})  # dezelfde naam: geen bo_naam
    vorig = {"tekst_uit": "ai", "bo_naam": "Afvalpas", "tekst_reden": "te algemeen"}
    assert g.tekst({"bo": "ja", "grond": "oordeel"}, "Pas", None, vorig) == {"bo": "ja", "grond": "oordeel", **vorig}
    besloten = {**vorig, "tekst_besluit": {"datum": "2026-12-19"}}
    assert g.tekst(bo, "Pas", wiki, besloten)["bo_naam"] == "Afvalpas"  # een besluit gaat voor het wiki-element
    assert g.tekst({"bo": "nee", "grond": "oordeel", "bo_naam": "X"}, "Pas", None, vorig) == {"bo": "nee", "grond": "oordeel"}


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


def _bos(*namen):
    return {"entiteiten": {f"EAID_{n}": {"naam": n, "bo": "ja"} for n in namen}}


def test_afleiding_volgens_besluit_1():
    """A, B, C, P, Q zijn BO's. S is een Variant van P, T een supertype met BO-subtypen A en B, D gaat op in A (via E),
    X is een Schakel tussen B en C."""
    ents = [_e(f"EAID_{n}", n) for n in "A B C P Q S T D E X".split()]
    rel = [_r("R0", "EAID_A", "EAID_B", naam="heeft"), _r("R0b", "EAID_A", "EAID_B", naam="heeft"),  # echt dubbel
           _r("G1", "EAID_S", "EAID_P", "Generalization"), _r("RS1", "EAID_S", "EAID_Q", "Aggregation", "bevat"),
           _r("RS2", "EAID_S", "EAID_S", naam="volgt op"), _r("RS3", "EAID_S", "EAID_P", naam="hoort bij"),
           _r("G2", "EAID_A", "EAID_T", "Generalization"), _r("G3", "EAID_B", "EAID_T", "Generalization"),
           _r("RT1", "EAID_Q", "EAID_T", naam="betreft"),
           _r("RD1", "EAID_E", "EAID_D", naam="bevat"), _r("RD2", "EAID_D", "EAID_Q", "Aggregation", "leidt tot"),
           _r("RD3", "EAID_E", "EAID_A", naam="hoort bij"), _r("RD4", "EAID_D", "EAID_D"),
           _r("RX1", "EAID_B", "EAID_X", naam="heeft"), _r("RX2", "EAID_X", "EAID_C", naam="betreft")]
    ggm = _ggm(ents, rel)
    markering = _bos("A", "B", "C", "P", "Q")
    markering["entiteiten"].update({"EAID_S": {"bo": "nee", "type": "Variant", "variant_van": "EAID_P"},
                                    "EAID_T": {"bo": "nee", "type": "Verzamelbegrip"}})
    register = {"dataobjecten": {
        "EAID_E": {"type": "Opgaan", "grond": "oordeel", "in": "EAID_A"},
        "EAID_D": {"type": "Opgaan", "grond": "oordeel", "in": "EAID_E"},
        "EAID_X": {"type": "Schakel", "grond": "oordeel", "relaties": [{"keuze": "RX1", "naar": "EAID_C", "label": "levert"}]}},
        "labels": {"RD2": "leidt tot"}}
    af = g.Afleiding(ggm, markering, register)
    assert af.overerving == {"EAID_T": {"EAID_A", "EAID_B"}} and af.opgaan == {"EAID_E": "EAID_A", "EAID_D": "EAID_A"}
    rels = {(d["bron"][5:], d["naam"], d["doel"][5:], d["uml_type"], d["herkomst"]) for d in af.relaties()}
    assert rels == {
        ("A", "heeft", "B", "Association", "rechtstreeks"),  # R0b is echt dubbel
        ("P", "bevat", "Q", "Aggregation", "variant"),  # het type blijft
        ("P", "volgt op", "P", "Association", "variant"),  # self loop wordt self loop op het BO; RS3 en G1 vallen weg
        ("Q", "betreft", "A", "Association", "overerving"), ("Q", "betreft", "B", "Association", "overerving"),
        ("A", "leidt tot", "Q", "Association", "opgaan"),  # Aggregation wordt associatie; RD1, RD3 en de self loop vallen weg
        ("B", "levert", "C", "Association", "schakel"),
    }


def test_overerving_kan_door_een_oordeel_wijken():
    ents = [_e(f"EAID_{n}", n) for n in "A B T Q".split()]
    rel = [_r("G1", "EAID_A", "EAID_T", "Generalization"), _r("G2", "EAID_B", "EAID_T", "Generalization"),
           _r("R1", "EAID_Q", "EAID_T", naam="betreft")]
    register = {"dataobjecten": {"EAID_T": {"type": "Gedeeld", "grond": "oordeel", "reden": "abstract"}}}
    af = g.Afleiding(_ggm(ents, rel), _bos("A", "B", "Q"), register)
    assert af.overerving == {} and af.supertypen == {"EAID_T": {"EAID_A", "EAID_B"}}
    assert af.relaties() == []


def test_register_item_uiteinde_open_en_oordeel():
    ents = [_e(f"EAID_{n}", n) for n in "A B X Y W".split()]
    rel = [_r("R1", "EAID_A", "EAID_X"), _r("R2", "EAID_X", "EAID_B"), _r("R3", "EAID_A", "EAID_Y"),
           _r("R4", "EAID_Y", "EAID_W"), _r("R5", "EAID_W", "EAID_B")]
    ggm, markering = _ggm(ents, rel), _bos("A", "B")
    af = g.Afleiding(ggm, markering, {})
    assert g.register_item(af, "EAID_X", markering, {}, {})["type"] == "open"
    y = g.register_item(af, "EAID_Y", markering, {}, {})
    assert (y["type"], y["grond"], [v["bo"] for v in y["verder"]]) == ("Uiteinde", "script", ["EAID_B"])
    oordeel = {"type": "Gedeeld", "grond": "oordeel", "reden": "x"}
    assert g.register_item(af, "EAID_X", markering, oordeel, {})["type"] == "Gedeeld"
    besluit = {**oordeel, "besluit": {"datum": "2026-12-19", "type": "Opgaan", "in": "EAID_A"}}
    x = g.register_item(af, "EAID_X", markering, besluit, {})
    assert (x["type"], x["grond"]) == ("Opgaan", "besluit")
    assert g.Afleiding(ggm, markering, {"dataobjecten": {"EAID_X": x}}).opgaan == {"EAID_X": "EAID_A"}


def _wiki(tmp_path):
    wiki = tmp_path / "wiki"
    (wiki / "schemas").mkdir(parents=True)
    for naam in g.SCHEMA.values():
        (wiki / "schemas" / f"{naam}.schema.json").write_text(
            (WIKI / "schemas" / f"{naam}.schema.json").read_text(encoding="utf-8"), encoding="utf-8")
    return wiki


BUREN = [{"bo": "EAID_A", "naam": "A", "relatie": "EAID_R1"}, {"bo": "EAID_B", "naam": "B", "relatie": "EAID_R2"}]


def test_schemas_en_check_export(tmp_path):
    wiki = _wiki(tmp_path)
    g.schrijf(wiki / g.MARKERING, {"release": "r", "entiteiten": {
        "EAID_A": {"naam": "A", "beleidsdomein": "Vergunningen", "bo": "ja", "grond": "oordeel", "reden": "x"},
        "EAID_B": {"naam": "B", "beleidsdomein": "Vergunningen", "bo": "open", "grond": "open",
                   "voorleggen": {"vraag": "BO?", "opties": ["BO", "geen BO"]}},
        "EAID_C": {"naam": "C", "beleidsdomein": "Vergunningen", "bo": "ja", "grond": "oordeel", "reden": "x",
                   "tekst_uit": "ai", "bo_definitie": "D", "tekst_reden": "x",
                   "tekst_voorleggen": {"vraag": "?", "opties": ["a", "b"]}}}}, "")
    g.schrijf(wiki / g.GROEPEN, {"release": "r", "packages": {"BD": {"naam": "Vergunningen", "niveau": "beleidsdomein",
                                 "ouder": "IV3", "oud": "id-1", "grond": "naam"}}, "oude_groepen": {}}, "")
    g.schrijf(wiki / g.RELATIES, {"release": "r", "dataobjecten": {
        "EAID_X": {"naam": "X", "beleidsdomein": "", "buren": BUREN, "type": "open", "grond": "open"},
        "EAID_Y": {"naam": "Y", "beleidsdomein": "", "buren": BUREN, "type": "Twijfel", "grond": "oordeel", "reden": "x",
                   "voorleggen": {"vraag": "?", "opties": ["a", "b"]}},
        "EAID_Z": {"naam": "Z", "beleidsdomein": "", "buren": BUREN, "type": "Gedeeld", "grond": "besluit", "reden": "x",
                   "besluit": {"datum": "2026-12-19", "type": "Gedeeld"}}}}, "")
    assert g.check(wiki) == []
    meldingen = g.check(wiki, export=True)
    assert len(meldingen) == 5 and "EAID_B (B) is nog open" in meldingen[0]
    assert "EAID_A (A): naam en definitie zijn nog niet beoordeeld" in meldingen[1]
    assert "EAID_C (C): de tekst is voorgelegd" in meldingen[2]
    assert "EAID_X (X) is nog open" in meldingen[3] and "EAID_Y (Y) is voorgelegd" in meldingen[4]


@pytest.mark.parametrize("item, fout", [
    ({"type": "Schakel", "relaties": [{"keuze": "EAID_R9", "naar": "EAID_A"}]}, "keuze EAID_R9"),
    ({"type": "Schakel", "relaties": [{"keuze": "EAID_R1", "naar": "EAID_C"}]}, "naar EAID_C"),
    ({"type": "Opgaan", "in": "EAID_C"}, "in EAID_C"),
])
def test_check_keuzes_passen_bij_de_buren(tmp_path, item, fout):
    wiki = _wiki(tmp_path)
    g.schrijf(wiki / g.MARKERING, {"release": "r", "entiteiten": {
        n: {"naam": n[5:], "beleidsdomein": "", "bo": "ja", "grond": "oordeel", "reden": "x"} for n in ("EAID_A", "EAID_B")}}, "")
    g.schrijf(wiki / g.GROEPEN, {"release": "r", "packages": {}, "oude_groepen": {}}, "")
    g.schrijf(wiki / g.RELATIES, {"release": "r", "dataobjecten": {
        "EAID_X": {"naam": "X", "beleidsdomein": "", "buren": BUREN, "grond": "oordeel", "reden": "x", **item}}}, "")
    assert any(fout in m for m in g.check(wiki))


@pytest.mark.parametrize("item", [
    {"type": "Uiteinde", "grond": "oordeel", "reden": "x"},  # Uiteinde beslist het script
    {"type": "Gedeeld", "grond": "script"},  # het script geeft alleen Overerving en Uiteinde
    {"type": "Opgaan", "grond": "oordeel", "reden": "x"},  # Opgaan zonder in
    {"type": "Schakel", "grond": "oordeel", "reden": "x"},  # Schakel zonder relaties
    {"type": "Twijfel", "grond": "oordeel", "reden": "x"},  # Twijfel zonder voorleggen
    {"type": "Gedeeld", "grond": "oordeel"},  # zonder reden
])
def test_schema_relaties_weigert(item):
    s = g.schema("gemma-ggm-relatienamen", WIKI)
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate({"release": "r", "dataobjecten": {"EAID_X": {"naam": "X", "beleidsdomein": "", **item}}}, s)


@pytest.mark.parametrize("item", [
    {"bo": "nee", "grond": "oordeel", "type": "Deel"},  # zonder reden
    {"bo": "nee", "grond": "oordeel", "reden": "x"},  # geen BO zonder type
    {"bo": "nee", "grond": "oordeel", "reden": "x", "type": "Variant"},  # Variant zonder variant_van
    {"bo": "nee", "grond": "oordeel", "reden": "x", "type": "Deel", "variant_van": "EAID_B"},  # variant_van zonder Variant
    {"bo": "ja", "grond": "oordeel", "reden": "x", "type": "Deel"},  # BO met een type
    {"bo": "nee", "grond": "filter", "type": "Deel"},  # het filter geeft alleen filtertypen
    {"bo": "nee", "grond": "filter", "type": "Techniek", "tekst_uit": "ggm"},  # tekst alleen bij een BO
    {"bo": "ja", "grond": "wiki", "tekst_uit": "ggm", "bo_definitie": "D"},  # GGM-tekst zonder afwijking
    {"bo": "ja", "grond": "wiki", "tekst_uit": "ai", "bo_definitie": "D"},  # verbetering zonder reden
    {"bo": "ja", "grond": "wiki", "tekst_uit": "ai", "tekst_reden": "x"},  # verbetering zonder tekst
    {"bo": "ja", "grond": "wiki", "tekst_uit": "wiki"},  # wiki-element zonder definitie
])
def test_schema_markering_weigert(item):
    s = g.schema("gemma-ggm-markering", WIKI)
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate({"release": "r", "entiteiten": {"EAID_A": {"naam": "A", "beleidsdomein": "", **item}}}, s)


def test_variant_moet_naar_een_bo_leiden(tmp_path):
    wiki = _wiki(tmp_path)
    g.schrijf(wiki / g.MARKERING, {"release": "r", "entiteiten": {
        "EAID_A": {"naam": "A", "beleidsdomein": "", "bo": "nee", "grond": "oordeel", "type": "Variant", "variant_van": "EAID_B", "reden": "x"},
        "EAID_B": {"naam": "B", "beleidsdomein": "", "bo": "nee", "grond": "oordeel", "type": "Deel", "reden": "x"}}}, "")
    meldingen = g.check(wiki)
    assert any("EAID_A (A) is een Variant van EAID_B" in m for m in meldingen)


def test_vertegenwoordigd():
    """S is een specialisatie van BO P, K een archiefkopie van BO Q."""
    ents = [_e(f"EAID_{n}", n) for n in "P S".split()] + [_e("EAID_Q", "Gemeente"), _e("EAID_K", "Gemeente", "GA")]
    markering = {"entiteiten": {
        "EAID_P": {"naam": "P", "bo": "ja"}, "EAID_Q": {"naam": "Gemeente", "bo": "ja"},
        "EAID_S": {"naam": "S", "bo": "nee", "type": "Variant", "variant_van": "EAID_P"},
        "EAID_K": {"naam": "Gemeente", "bo": "nee", "type": "Variant", "variant_van": "EAID_Q"}}}
    assert g.vertegenwoordigd(_ggm(ents), markering) == {"EAID_S": "EAID_P", "EAID_K": "EAID_Q"}


def test_variant_via_een_keten():
    ent = {"EAID_P": {"bo": "ja"}, "EAID_S": {"bo": "nee", "type": "Variant", "variant_van": "EAID_P"},
           "EAID_T": {"bo": "nee", "type": "Variant", "variant_van": "EAID_S"},
           "EAID_D": {"bo": "nee", "type": "Deel"}, "EAID_U": {"bo": "nee", "type": "Variant", "variant_van": "EAID_D"}}
    assert g.variant_doel(ent, "EAID_T", {"EAID_P"}) == "EAID_P"
    assert g.variant_doel(ent, "EAID_U", {"EAID_P"}) is None
