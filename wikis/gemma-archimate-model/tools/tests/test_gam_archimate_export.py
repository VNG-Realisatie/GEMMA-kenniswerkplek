"""tools/archimate_export.py: id's en mappen uit GEMMA, vaste id's voor nieuw, eigenschappen, selectie, determinisme."""
import xml.etree.ElementTree as ET

import archimate_export as ae
import gemma
from llmwiki import beoordeling, hashing, logbook

GEMMA = """<?xml version="1.0" encoding="UTF-8"?>
<archimate:model xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:archimate="http://www.archimatetool.com/archimate" name="GEMMA" id="id-gemma" version="5.0.0">
  <folder name="Business" id="f-business" type="business">
    <folder name="Bedrijfsobjecten" id="f-bo">
      <documentation>Map van GEMMA</documentation>
      <element xsi:type="archimate:BusinessObject" name="Beschikking" id="id-beschikking" profiles="p-1">
        <documentation>Oude definitie.</documentation>
        <property key="Object ID" value="c481e8b8"/>
        <property key="wiki-gemma-model exportdatum" value="2026-01-01T00:00:00"/>
      </element>
    </folder>
    <element xsi:type="archimate:BusinessProcess" name="Behandelen aanvraag" id="id-proces"/>
  </folder>
  <folder name="Motivation" id="f-motivation" type="motivation"/>
  <folder name="Relations" id="f-rel" type="relations">
    <folder name="GGM" id="f-rel-ggm">
      <element xsi:type="archimate:AccessRelationship" id="r-lezen" source="id-proces" target="id-beschikking" accessType="1"/>
    </folder>
  </folder>
  <property key="Release" value="2026-07-01"/>
  <profile name="Kernobject" id="p-1" conceptType="BusinessObject"/>
</archimate:model>
"""


def _gemma(tmp_path):
    pad = tmp_path / "gemma.archimate"
    pad.write_text(GEMMA, encoding="utf-8")
    return gemma.parse(pad)


def _begrip(naam, atype, status="goedgekeurd", gemma_id=None, relaties=(), **extra):
    data = {"begrip": naam, "definitie": f"Definitie van {naam}.", "beschrijving": ["Uitleg."],
            "gemma": {"id": gemma_id, "sterkte": "sterk"} if gemma_id else {"sterkte": "geen"},
            "relaties": list(relaties), "status": status,
            "beslist": {"uitkomst": {"soort": "element", "archimate_type": atype, "paginatype": "bedrijfsobject"},
                         "bronnen": ["2026-bron"], "pad": f"x/{naam}.md"}, **extra}
    return {k: v for k, v in data.items() if v is not None}


def _log(begrippen):
    return logbook.tabelkop(False) + "".join(
        logbook.tabelrij(logbook.Logregel("2026-10-02", "promote", bid, "Redacteur",
                                          hashing.short(beoordeling.inhoud_hash(d))), False)
        for bid, d in begrippen.items() if d["status"] == "goedgekeurd")


def _begrippen():
    return {
        "beschikking": _begrip("Beschikking", "business-object", gemma_id="id-beschikking",
                               taakveld="Bestuur", beleidsdomein="Besluitvorming", relaties=[
                                   {"soort": "associatie (gericht)", "naar": "urn", "ggm_match": "geen", "bronnen": ["2026-bron"]}]),
        "behandelen-aanvraag": _begrip("Behandelen aanvraag", "business-process", gemma_id="id-proces", relaties=[
            {"soort": "toegang (raadplegen)", "naar": "beschikking", "naam": "leest", "ggm_match": "geen", "bronnen": ["2026-bron"]},
            {"soort": "toegang (registreren)", "naar": "beschikking", "ggm_match": "geen", "bronnen": ["2026-bron"]},
            {"soort": "triggering", "naar": "graf", "ggm_match": "geen", "bronnen": ["2026-bron"]}]),
        "urn": _begrip("Urn", "business-object", taakveld="Lijkbezorging", beleidsdomein="Begraven",
                       synoniemen=[{"naam": "Asbus", "context": "wet"}]),
        "graf": _begrip("Graf", "business-object", status="review"),
    }


WIKI_YAML = {"page_types": {"bedrijfsobject": {"dir": "elementpaginas/bedrijfsarchitectuur/bedrijfsobjecten"},
                            "capability": {"dir": "elementpaginas/strategie/capabilities", "submappen": ["domein"]}}}


def _export(tmp_path, concept=False, tijd="2026-10-02T12:00:00", begrippen=None):
    begrippen = begrippen or _begrippen()
    uit = ae.bouw(_gemma(tmp_path), begrippen, "2026-vng-gemma", tijd, concept, _log(begrippen), WIKI_YAML)
    return uit, ET.fromstring(uit.xml)


def _el(root, eid):
    return next(e for e in root.iter("element") if e.get("id") == eid)


def _props(el):
    return {p.get("key"): p.get("value") for p in el.findall("property")}


def _pad(root, eid):
    """Namen en id's van de mappen boven het object."""
    ouders = {kind: ouder for ouder in root.iter() for kind in ouder}
    keten, huidig = [], ouders[_el(root, eid)]
    while huidig.tag == "folder":
        keten.insert(0, (huidig.get("name"), huidig.get("id")))
        huidig = ouders[huidig]
    return keten


def test_parse_archimate_levert_mappen_profielen_en_toegang(tmp_path):
    data = _gemma(tmp_path)
    assert data["mappen"]["f-bo"]["ouder"] == "f-business"
    assert data["elementen"]["id-beschikking"]["map_id"] == "f-bo"
    assert data["elementen"]["id-beschikking"]["profiel"] == "p-1"
    assert data["model"]["profielen"]["p-1"]["concept"] == "BusinessObject"
    assert data["model"]["eigenschappen"]["Release"] == "2026-07-01"
    assert data["relaties"]["r-lezen"]["toegang"] == 1


def test_gekoppeld_element_houdt_gemma_id_map_en_eigenschappen(tmp_path):
    uit, root = _export(tmp_path)
    assert not uit.fouten
    el = _el(root, "id-beschikking")
    assert el.get("name") == "Beschikking" and el.findtext("documentation") == "Definitie van Beschikking."
    assert el.get("profiles") == "p-1" and root.find("profile").get("id") == "p-1"
    assert _pad(root, "id-beschikking") == [("Business", "f-business"), ("Bedrijfsobjecten", "f-bo")]
    props = _props(el)
    assert props["Object ID"] == "c481e8b8"
    assert props["wiki-gemma-model exportdatum"] == "2026-10-02T12:00:00"
    assert props["wiki-gemma-model herkomst"] == "gekoppeld"
    assert props["wiki-gemma-model vorige definitie"] == "Oude definitie."
    assert "wiki-gemma-model vorige naam" not in props
    assert [p.get("key") for p in el.findall("property")].count("wiki-gemma-model exportdatum") == 1
    bo = next(f for f in root.iter("folder") if f.get("id") == "f-bo")
    assert bo.findtext("documentation") == "Map van GEMMA"


def test_bo_uit_de_export_van_het_gemma_ggm_model_gaat_alleen_mee_als_verwijzing(tmp_path):
    ggm_gemma = GEMMA.replace('<property key="wiki-gemma-model exportdatum" value="2026-01-01T00:00:00"/>',
                              '<property key="wiki-gemma-ggm origin" value="new"/>\n        '
                              '<property key="wiki-gemma-ggm GGM-release" value="3.0.0"/>'
                              '<property key="wiki-gemma-model exportdatum" value="2026-01-01T00:00:00"/>')
    pad = tmp_path / "gemma.archimate"
    pad.write_text(ggm_gemma, encoding="utf-8")
    begrippen = _begrippen()
    uit = ae.bouw(gemma.parse(pad), begrippen, "2026-vng-gemma", "2026-10-02T12:00:00", False, _log(begrippen), WIKI_YAML)
    root = ET.fromstring(uit.xml)
    assert not uit.fouten
    el = _el(root, "id-beschikking")
    assert el.findtext("documentation") == "Oude definitie."  # de tekst van GEMMA, niet van de wiki
    assert el.get("name") == "Beschikking"
    props = _props(el)
    assert props["Object ID"] == "c481e8b8" and props["wiki-gemma-ggm origin"] == "new"
    assert not any(k.startswith("wiki-gemma-model") for k in props)  # geen sync-eigenschappen: de sync raakt het niet
    assert [e["naam"] for e in uit.referenties] == ["Beschikking"] and not any(e["id"] == "beschikking" for e in uit.gekoppeld)
    relaties = [e for e in root.iter("element") if e.get("target") == "id-beschikking"]
    assert relaties  # de relaties van de wiki verwijzen ernaar
    assert "## Alleen een verwijzing" in ae.rapport_md(uit, "2026-10-02T12:00:00", "2026-vng-gemma", False)


def test_nieuw_element_krijgt_vast_id_in_eigen_map(tmp_path):
    _, root = _export(tmp_path)
    eid = ae.vast_id("element", "urn")
    el = _el(root, eid)
    assert _props(el)["wiki-gemma-model herkomst"] == "nieuw"
    assert _props(el)["wiki-gemma-model synoniemen"] == "Asbus (wet)"
    assert "Object ID" not in _props(el)
    assert [n for n, _ in _pad(root, eid)] == ["Business", "wiki-gemma-model", "Bedrijfsobjecten", "Lijkbezorging", "Begraven"]


def test_relaties_hergebruiken_gemma_id_en_hebben_expliciet_toegangstype(tmp_path):
    begrippen = _begrippen()
    del begrippen["behandelen-aanvraag"]["relaties"][1]  # alleen raadplegen: hetzelfde toegangstype als r-lezen
    uit, root = _export(tmp_path, begrippen=begrippen)
    lezen = _el(root, "r-lezen")
    assert lezen.get("accessType") == "1" and lezen.get("name") == "leest"
    assert _pad(root, "r-lezen") == [("Relations", "f-rel"), ("GGM", "f-rel-ggm")]
    assert _props(lezen)["wiki-gemma-model toegang"] == "raadplegen"
    gericht = _el(root, ae.vast_id("relatie", "beschikking", "associatie (gericht)", "urn", ""))
    assert gericht.get("directed") == "true"
    # de twee bedrijfsobjecten met een beleidsdomein krijgen elk een aggregatie vanuit een nieuwe groepering
    assert uit.relaties_gekoppeld == 1 and uit.relaties_nieuw == 3 and not uit.samengevoegd
    assert any("graf" in o for o in uit.overgeslagen)


def test_toegangsrelaties_naar_hetzelfde_doel_worden_een_met_de_vereniging_van_de_toegangstypen(tmp_path):
    uit, root = _export(tmp_path)
    toegang = [e for e in root.iter("element") if e.get(ae.XSI) == "archimate:AccessRelationship"]
    assert [e.get("id") for e in toegang] == ["r-lezen"]  # één relatie, met het id van de GEMMA-relatie van het paar
    (el,) = toegang
    assert el.get("accessType") == "3" and el.get("name") == "leest"
    props = _props(el)
    assert props["wiki-gemma-model toegang"] == "raadplegen, registreren"
    assert props["wiki-gemma-model id"] == "behandelen-aanvraag#1+2"
    assert uit.samengevoegd == ["Behandelen aanvraag → Beschikking: raadplegen, registreren → lezen-schrijven"]
    assert uit.relaties_gekoppeld == 1 and uit.relaties_nieuw == 3


def test_toegang_per_paar_houdt_een_enkel_type_en_voegt_namen_en_bronnen_samen():
    import kennismodel as km

    rel = [(0, {"soort": "toegang (registreren)", "naar": "a", "naam": "maakt", "bronnen": ["b1"], "vindplaats": "art. 1"}),
           (1, {"soort": "triggering", "naar": "a"}),
           (2, {"soort": "toegang (beëindigen)", "naar": "a", "naam": "trekt in", "bronnen": ["b1", "b2"]}),
           (3, {"soort": "toegang (raadplegen)", "naar": "c"})]
    (n1, r1, h1, t1), (n2, _, h2, t2), (n3, _, h3, t3) = km.toegang_per_paar(rel)
    assert (n1, h1, t1) == ([0, 2], ["registreren", "beëindigen"], "schrijven")
    assert (r1["soort"], r1["naam"], r1["bronnen"], r1["vindplaats"]) == ("toegang (registreren)", "maakt; trekt in", ["b1", "b2"], "art. 1")
    assert (n2, h2, t2) == ([1], [], None)
    assert (n3, h3, t3) == ([3], ["raadplegen"], "lezen")


def test_alleen_goedgekeurd_tenzij_concept(tmp_path):
    _, root = _export(tmp_path)
    assert ae.vast_id("element", "graf") not in {e.get("id") for e in root.iter("element")}
    uit, root = _export(tmp_path, concept=True)
    assert ae.vast_id("element", "graf") in {e.get("id") for e in root.iter("element")}
    assert root.get("name").startswith("CONCEPT")
    assert _props(_el(root, "id-beschikking"))["wiki-gemma-model soort export"] == "concept"


def test_goedgekeurd_zonder_logregel_is_fout(tmp_path):
    begrippen = _begrippen()
    uit = ae.bouw(_gemma(tmp_path), begrippen, "b", "t", False, "", WIKI_YAML)
    assert any("log.md" in f for f in uit.fouten)


def test_afwijkend_type_is_fout(tmp_path):
    begrippen = _begrippen()
    begrippen["beschikking"]["beslist"]["uitkomst"]["archimate_type"] = "contract"
    uit, _ = _export(tmp_path, begrippen=begrippen)
    assert any("wijkt af van GEMMA" in f for f in uit.fouten)


def test_verwijzingen_kloppen_en_export_is_deterministisch(tmp_path):
    uit1, root = _export(tmp_path)
    ids = {e.get("id") for e in root.iter("element")}
    for r in root.iter("element"):
        if r.get("source"):
            assert r.get("source") in ids and r.get("target") in ids
    mappen = [f.get("type") for f in root.findall("folder")]
    assert mappen == list(ae.BOVENSTE)
    uit2, _ = _export(tmp_path)
    assert uit1.xml == uit2.xml
    uit3, _ = _export(tmp_path, tijd="2026-10-03T08:00:00")
    assert uit3.xml.replace(b"2026-10-03T08:00:00", b"2026-10-02T12:00:00") == uit1.xml


GEMMA_INDELING = """<?xml version="1.0" encoding="UTF-8"?>
<archimate:model xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:archimate="http://www.archimatetool.com/archimate" name="GEMMA" id="id-gemma" version="5.0.0">
  <folder name="Business" id="f-business" type="business">
    <folder name="Bedrijfsprocessen" id="f-proc">
      <element xsi:type="archimate:BusinessProcess" name="Behandelen aanvraag vergunning of ontheffing" id="id-generiek"/>
      <element xsi:type="archimate:BusinessEvent" name="Aanvraag ontvangen" id="id-gebeurtenis"/>
    </folder>
    <folder name="Bedrijfsrollen" id="f-rol">
      <element xsi:type="archimate:BusinessRole" name="Inwoners en ondernemers" id="id-doelgroep-inwoners">
        <property key="GEMMA type" value="Groep"/>
      </element>
    </folder>
    <folder name="Actoren en rollen" id="f-ar">
      <element xsi:type="archimate:BusinessRole" name="Inwoners en ondernemers" id="id-aaa-rol-zonder-groep"/>
    </folder>
    <folder name="Bedrijfsobjecten" id="f-bo">
      <element xsi:type="archimate:BusinessObject" name="Beschikking" id="id-beschikking"/>
    </folder>
    <folder name="Bedrijfsfuncties" id="f-bf">
      <element xsi:type="archimate:BusinessFunction" name="Uitvoering fysieke leefomgeving" id="id-uitvoering-fl">
        <property key="GEMMA type" value="Bedrijfsfunctie domein"/>
      </element>
    </folder>
  </folder>
  <folder name="Motivation" id="f-motivation" type="motivation">
    <element xsi:type="archimate:Goal" name="Privacy" id="id-kd-privacy">
      <property key="GEMMA type" value="Kwaliteitsdoel"/>
    </element>
  </folder>
  <folder name="Other" id="f-other" type="other">
    <folder name="Domein en doelgroep" id="f-dd">
      <folder name="Domeinen" id="f-domeinen">
        <element xsi:type="archimate:Grouping" name="Fysieke leefomgeving" id="id-domein-fl"/>
      </folder>
    </folder>
    <folder name="Beleidsdomeinen" id="f-bd">
      <element xsi:type="archimate:Grouping" name="Besluitvorming" id="id-bd-besluitvorming">
        <property key="GEMMA type" value="Beleidsdomein"/>
      </element>
      <element xsi:type="archimate:Grouping" name="Bestuur" id="id-taakveld-bestuur">
        <property key="GEMMA type" value="Taakveld Iv3"/>
      </element>
    </folder>
  </folder>
  <folder name="Relations" id="f-rel" type="relations">
    <element xsi:type="archimate:AggregationRelationship" id="r-agg-bd" source="id-bd-besluitvorming" target="id-beschikking"/>
    <element xsi:type="archimate:AggregationRelationship" id="r-agg-fl" source="id-domein-fl" target="id-uitvoering-fl"/>
  </folder>
</archimate:model>
"""


def _indeling_begrippen():
    def element(naam, atype, paginatype, **extra):
        data = _begrip(naam, atype, status="review", **extra)
        data["beslist"]["uitkomst"]["paginatype"] = paginatype
        return data

    beschikking = element("Beschikking", "business-object", "bedrijfsobject", gemma_id="id-beschikking",
                          taakveld="Bestuur", beleidsdomein="Besluitvorming")
    beschikking["beslist"]["uitkomst"]["objectniveau"] = "generiek"
    levensloop = element("Toestaan lijkbezorging", "business-process", "bedrijfsproces", kernobject="lijk",
                         relaties=[{"soort": "aggregatie", "naar": "opgraven-lijk", "ggm_match": "geen",
                                    "bronnen": ["2026-bron"]}])
    levensloop["beslist"]["uitkomst"]["procesniveau"] = "levensloopproces"
    deel = element("Opgraven lijk", "business-process", "bedrijfsproces", taakveld="Volksgezondheid",
                   beleidsdomein="Begraafplaatsen", kernobject="lijk", afnemer="extern",
                   gemma_generiek={"id": "id-generiek", "onderbouwing": "Een vergunningaanvraag."},
                   relaties=[{"soort": "toegang (registreren)", "naar": "beschikking", "ggm_match": "geen",
                              "bronnen": ["2026-bron"], "via": "vergunning-tot-opgraving"}])
    deel["beslist"]["uitkomst"]["procesniveau"] = "bedrijfsproces"
    lijk = element("Lijk", "business-object", "bedrijfsobject", taakveld="Volksgezondheid", beleidsdomein="Begraafplaatsen")
    lijk["beslist"]["uitkomst"]["objectniveau"] = "kernobject"
    functie = element("Exploiteren van begraafplaatsen", "business-function", "bedrijfsfunctie", domein="Fysieke leefomgeving")
    domeinfunctie = element("Uitvoering fysieke leefomgeving", "business-function", "bedrijfsfunctie",
                            gemma_id="id-uitvoering-fl", domein="Fysieke leefomgeving",
                            relaties=[{"soort": "aggregatie", "naar": "exploiteren", "ggm_match": "geen", "bronnen": ["2026-bron"]}])
    nabestaande = element("Nabestaande", "business-role", "rol", doelgroep="inwoners en ondernemers")
    zonder = element("Gemeente", "business-actor", "actor", doelgroep="onbekende groep")
    specialisatie = {"begrip": "Vergunning tot opgraving", "status": "review"}
    return {"beschikking": beschikking, "toestaan-lijkbezorging": levensloop, "opgraven-lijk": deel, "lijk": lijk,
            "exploiteren": functie, "uitvoering-fl": domeinfunctie, "nabestaande": nabestaande, "gemeente": zonder,
            "vergunning-tot-opgraving": specialisatie}


def _export_indeling(tmp_path, begrippen=None):
    pad = tmp_path / "gemma-indeling.archimate"
    pad.write_text(GEMMA_INDELING, encoding="utf-8")
    begrippen = begrippen or _indeling_begrippen()
    gemma_data = gemma.parse(pad)
    uit = ae.bouw(gemma_data, begrippen, "2026-vng-gemma", "2026-10-04T12:00:00", True, "", WIKI_YAML)
    return uit, ET.fromstring(uit.xml)


def _relaties_van(root, rtype, bron=None, doel=None):
    return [e for e in root.iter("element") if e.get("{http://www.w3.org/2001/XMLSchema-instance}type") == rtype
            and (bron is None or e.get("source") == bron) and (doel is None or e.get("target") == doel)]


def test_elementen_krijgen_niveau_en_indelingsvelden_als_eigenschap(tmp_path):
    uit, root = _export_indeling(tmp_path)
    assert not uit.fouten, uit.fouten
    deel = _props(_el(root, ae.vast_id("element", "opgraven-lijk")))
    assert deel["wiki-gemma-model procesniveau"] == "bedrijfsproces" and deel["wiki-gemma-model afnemer"] == "extern"
    assert deel["wiki-gemma-model kernobject"] == "lijk"
    assert _props(_el(root, ae.vast_id("element", "lijk")))["wiki-gemma-model objectniveau"] == "kernobject"
    assert _props(_el(root, ae.vast_id("element", "exploiteren")))["wiki-gemma-model domein"] == "Fysieke leefomgeving"
    assert _props(_el(root, "id-beschikking"))["wiki-gemma-model objectniveau"] == "generiek"


def test_processen_staan_in_de_map_procesindeling_naar_kernobject(tmp_path):
    _, root = _export_indeling(tmp_path)
    namen = [n for n, _ in _pad(root, ae.vast_id("element", "opgraven-lijk"))]
    assert namen == ["Business", "wiki-gemma-model", "Procesindeling naar kernobject", "Volksgezondheid", "Begraafplaatsen"]


def test_aggregatie_tussen_processen_heeft_indeling_en_niveau(tmp_path):
    _, root = _export_indeling(tmp_path)
    (agg,) = _relaties_van(root, "archimate:AggregationRelationship", ae.vast_id("element", "toestaan-lijkbezorging"),
                           ae.vast_id("element", "opgraven-lijk"))
    props = _props(agg)
    assert props["wiki-gemma-model indeling"] == "Procesindeling naar kernobject"
    assert props["wiki-gemma-model procesniveau"] == "levensloopproces → bedrijfsproces"


def test_via_wordt_een_eigenschap_van_de_relatie(tmp_path):
    _, root = _export_indeling(tmp_path)
    (toegang,) = _relaties_van(root, "archimate:AccessRelationship", ae.vast_id("element", "opgraven-lijk"))
    assert _props(toegang)["wiki-gemma-model specialisatie"] == "Vergunning tot opgraving"


def test_gemma_generiek_wordt_een_specialisatie_naar_het_gemma_element(tmp_path):
    uit, root = _export_indeling(tmp_path)
    (spec,) = _relaties_van(root, "archimate:SpecializationRelationship", ae.vast_id("element", "opgraven-lijk"), "id-generiek")
    assert _props(spec)["wiki-gemma-model indeling"] == "Procesindeling naar soort werk"
    generiek = _el(root, "id-generiek")  # het GEMMA-element gaat letterlijk mee, zonder wiki-eigenschappen
    assert generiek.get("name") == "Behandelen aanvraag vergunning of ontheffing"
    assert not any(k.startswith("wiki-gemma-model") for k in _props(generiek))
    assert _pad(root, "id-generiek") == [("Business", "f-business"), ("Bedrijfsprocessen", "f-proc")]
    assert uit.specialisaties == ["Opgraven lijk → Behandelen aanvraag vergunning of ontheffing"]


def test_gemma_generiek_met_ander_type_is_een_fout(tmp_path):
    begrippen = _indeling_begrippen()
    begrippen["opgraven-lijk"]["gemma_generiek"] = {"id": "id-gebeurtenis", "onderbouwing": "Verkeerd type."}
    uit, _ = _export_indeling(tmp_path, begrippen)
    assert any("een specialisatie heeft hetzelfde type" in f for f in uit.fouten)


def test_beleidsdomein_uit_gemma_wordt_hergebruikt_en_een_onbekende_wordt_nieuw(tmp_path):
    uit, root = _export_indeling(tmp_path)
    # Besluitvorming bestaat in GEMMA, met een eigen aggregatie die haar id behoudt
    assert _el(root, "r-agg-bd").get("source") == "id-bd-besluitvorming"
    assert _props(_el(root, "r-agg-bd"))["wiki-gemma-model indeling"] == "Beleidsdomeinindeling"
    assert _el(root, "id-bd-besluitvorming").get("name") == "Besluitvorming"
    # Begraafplaatsen niet: een nieuwe groepering in de map van de wiki, zonder taakveld in GEMMA
    nieuw = _el(root, ae.vast_id("groepering", "beleidsdomein", "Begraafplaatsen"))
    assert nieuw.get("name") == "Begraafplaatsen" and _props(nieuw)["GEMMA type"] == "Beleidsdomein"
    assert [n for n, _ in _pad(root, nieuw.get("id"))] == ["Other", "wiki-gemma-model", "Beleidsdomeinindeling", "Volksgezondheid"]
    assert "Begraafplaatsen (taakveld Volksgezondheid)" in uit.groeperingen_nieuw
    assert _relaties_van(root, "archimate:AggregationRelationship", nieuw.get("id"), ae.vast_id("element", "lijk"))


def test_beleidskader_hangt_naar_regelgever_in_landelijke_of_gemeentelijke_regelgeving(tmp_path):
    begrippen = _indeling_begrippen()
    for bid, naam, regelgever in (("wlb", "Wet op de lijkbezorging", "rijk"), ("avg", "AVG", "EU"),
                                  ("model-bv", "Model beheersverordening begraafplaatsen", "VNG-modelverordening")):
        data = _begrip(naam, "driver", status="review", taakveld="Volksgezondheid", beleidsdomein="Begraafplaatsen",
                       regelgever=regelgever)
        data["beslist"]["uitkomst"]["paginatype"] = "beleidskader"
        begrippen[bid] = data
    pad = tmp_path / "gemma-indeling.archimate"
    pad.write_text(GEMMA_INDELING, encoding="utf-8")
    wiki_yaml = {"page_types": {"beleidskader": {"dir": "elementpaginas/motivatie/beleidskaders", "submappen": ["grondslag"]}}}
    uit = ae.bouw(gemma.parse(pad), begrippen, "2026-vng-gemma", "2026-10-04T12:00:00", True, "", wiki_yaml)
    root = ET.fromstring(uit.xml)
    landelijk = _el(root, ae.vast_id("groepering", "regelgeving", "Rijksregelgeving"))
    gemeentelijk = _el(root, ae.vast_id("groepering", "regelgeving", "Gemeentelijke regelgeving"))
    assert [n for n, _ in _pad(root, landelijk.get("id"))] == ["Other", "wiki-gemma-model", "Grondslagindeling"]
    assert landelijk.find("documentation").text.startswith("Regelgeving van het Rijk")
    assert _props(landelijk)["wiki-gemma-model brontype"] == "rijksregelgeving"
    (agg,) = _relaties_van(root, "archimate:AggregationRelationship", landelijk.get("id"), ae.vast_id("element", "wlb"))
    assert _props(agg)["wiki-gemma-model indeling"] == "Grondslagindeling"
    assert _relaties_van(root, "archimate:AggregationRelationship", gemeentelijk.get("id"), ae.vast_id("element", "model-bv"))
    assert not _relaties_van(root, "archimate:AggregationRelationship", landelijk.get("id"), ae.vast_id("element", "model-bv"))
    assert "Gemeentelijke regelgeving (Grondslagindeling)" in uit.groeperingen_nieuw
    # de map van het beleidskader volgt dezelfde indeling
    assert [n for n, _ in _pad(root, ae.vast_id("element", "wlb"))] == [
        "Motivation", "wiki-gemma-model", "Beleidskaders", "Rijksregelgeving"]
    assert [n for n, _ in _pad(root, ae.vast_id("element", "model-bv"))][-1] == "Gemeentelijke regelgeving"
    assert [n for n, _ in _pad(root, ae.vast_id("element", "avg"))][-1] == "Europese regelgeving"
    assert _relaties_van(root, "archimate:AggregationRelationship",
                         ae.vast_id("groepering", "regelgeving", "Europese regelgeving"), ae.vast_id("element", "avg"))
    # zonder beleidskaders geen groepen van de Grondslagindeling
    _, leeg = _export_indeling(tmp_path)
    assert not any("regelgeving" in (e.get("name") or "").lower() for e in leeg.iter("element"))


def test_beleidskader_geeft_grondslag_aan_een_kwaliteitsdoel_met_sterkte(tmp_path):
    begrippen = _indeling_begrippen()
    avg = _begrip("AVG", "driver", status="review", regelgever="EU",
                  kwaliteitsdoelen=[{"id": "id-kd-privacy", "sterkte": "++", "onderbouwing": "Stelt eisen aan de verwerking.",
                                     "bronnen": ["2016-eu-avg"]}])
    avg["beslist"]["uitkomst"]["paginatype"] = "beleidskader"
    begrippen["avg"] = avg
    uit, root = _export_indeling(tmp_path, begrippen)
    (invloed,) = _relaties_van(root, "archimate:InfluenceRelationship", ae.vast_id("element", "avg"), "id-kd-privacy")
    assert invloed.get("strength") == "++" and invloed.get("name") == "geeft grondslag aan"
    assert _props(invloed)["wiki-gemma-model onderbouwing"] == "Stelt eisen aan de verwerking."
    assert _el(root, "id-kd-privacy").get("name") == "Privacy"  # het GEMMA-kwaliteitsdoel gaat letterlijk mee
    assert uit.kwaliteitsdoelen == ["AVG → Privacy (++)"]
    assert "## Kwaliteitsdoelen" in ae.rapport_md(uit, "t", "b", True)


def test_domein_en_doelgroep_aggregeren_vanuit_de_gemma_groepering(tmp_path):
    uit, root = _export_indeling(tmp_path)
    # een functie hangt alleen op domeinniveau aan de domeingroepering, daaronder aan haar bovenliggende functie
    assert _el(root, "r-agg-fl").get("source") == "id-domein-fl"
    assert not _relaties_van(root, "archimate:AggregationRelationship", "id-domein-fl", ae.vast_id("element", "exploiteren"))
    (agg,) = _relaties_van(root, "archimate:AggregationRelationship", "id-uitvoering-fl", ae.vast_id("element", "exploiteren"))
    assert _props(agg)["wiki-gemma-model indeling"] == "Functie-indeling naar domein"
    # de doelgroep is een groepering van de wiki, niet de GEMMA-rol met GEMMA type Groep
    doelgroep = ae.vast_id("groepering", "doelgroep", "Inwoners en ondernemers")
    (agg,) = _relaties_van(root, "archimate:AggregationRelationship", doelgroep, ae.vast_id("element", "nabestaande"))
    assert _props(agg)["wiki-gemma-model indeling"] == "Doelgroepindeling"
    assert _el(root, doelgroep).get("{http://www.w3.org/2001/XMLSchema-instance}type") == "archimate:Grouping"
    assert [n for n, _ in _pad(root, doelgroep)] == ["Other", "wiki-gemma-model", "Doelgroepindeling"]
    assert not _relaties_van(root, "archimate:AggregationRelationship", "id-doelgroep-inwoners")
    assert "Inwoners en ondernemers (Doelgroepindeling)" in uit.groeperingen_nieuw
    assert any("onbekende groep" in o for o in uit.overgeslagen)


def test_indelingen_geven_geen_dubbele_ids_en_geen_dangling_relaties(tmp_path):
    _, root = _export_indeling(tmp_path)
    ids = [e.get("id") for e in root.iter("element")]
    assert len(ids) == len(set(ids))
    for r in root.iter("element"):
        if r.get("source"):
            assert r.get("source") in ids and r.get("target") in ids, r.attrib


def test_rapport_noemt_specialisaties_en_nieuwe_groeperingen(tmp_path):
    uit, _ = _export_indeling(tmp_path)
    rapport = ae.rapport_md(uit, "2026-10-04T12:00:00", "2026-vng-gemma", True)
    assert "## Specialisaties naar een GEMMA-element" in rapport
    assert "- Opgraven lijk → Behandelen aanvraag vergunning of ontheffing" in rapport
    assert "## Nieuwe groeperingen" in rapport and "- Begraafplaatsen (taakveld Volksgezondheid)" in rapport


def test_functie_zonder_bovenliggende_functie_heeft_geen_plaats(tmp_path):
    begrippen = _indeling_begrippen()
    begrippen["uitvoering-fl"]["relaties"] = []
    uit, root = _export_indeling(tmp_path, begrippen)
    assert not _relaties_van(root, "archimate:AggregationRelationship", "id-domein-fl", ae.vast_id("element", "exploiteren"))
    assert any("Exploiteren van begraafplaatsen: geen plaats in de Functie-indeling naar domein" in o for o in uit.overgeslagen)


def test_dienst_hangt_onder_haar_functie_en_niet_onder_de_domeingroepering(tmp_path):
    begrippen = _indeling_begrippen()
    dienst = _begrip("Graf aanvragen", "business-service", status="review", domein="Fysieke leefomgeving", afnemer="extern")
    dienst["beslist"]["uitkomst"]["paginatype"] = "dienst"
    begrippen["graf-aanvragen"] = dienst
    zonder = _begrip("Losse dienst", "business-service", status="review", domein="Fysieke leefomgeving", afnemer="extern")
    zonder["beslist"]["uitkomst"]["paginatype"] = "dienst"
    begrippen["losse-dienst"] = zonder
    begrippen["exploiteren"]["relaties"] = [{"soort": "aggregatie", "naar": "graf-aanvragen", "ggm_match": "geen", "bronnen": ["2026-bron"]}]
    uit, root = _export_indeling(tmp_path, begrippen)
    (agg,) = _relaties_van(root, "archimate:AggregationRelationship", ae.vast_id("element", "exploiteren"), ae.vast_id("element", "graf-aanvragen"))
    assert _props(agg)["wiki-gemma-model indeling"] == "Functie-indeling naar domein"
    assert not _relaties_van(root, "archimate:AggregationRelationship", "id-domein-fl", ae.vast_id("element", "graf-aanvragen"))
    assert any("Losse dienst: geen plaats in de Functie-indeling naar domein" in o for o in uit.overgeslagen)



def test_product_hangt_aan_de_domeingroepering(tmp_path):
    # ArchiMate laat een functie geen product aggregeren: het product hangt via domein aan de groepering (2026-10-05)
    begrippen = _indeling_begrippen()
    product = _begrip("Grafuitgifte", "product", status="review", domein="Fysieke leefomgeving", afnemer="extern")
    product["beslist"]["uitkomst"]["paginatype"] = "product"
    begrippen["grafuitgifte"] = product
    uit, root = _export_indeling(tmp_path, begrippen)
    (agg,) = _relaties_van(root, "archimate:AggregationRelationship", "id-domein-fl", ae.vast_id("element", "grafuitgifte"))
    assert _props(agg)["wiki-gemma-model indeling"] == "Functie-indeling naar domein"
    assert not any("Grafuitgifte" in o for o in uit.overgeslagen)


def _export_met(tmp_path, begrippen, vorige=None):
    pad = tmp_path / "gemma-indeling.archimate"
    pad.write_text(GEMMA_INDELING, encoding="utf-8")
    uit = ae.bouw(gemma.parse(pad), begrippen, "2026-vng-gemma", "2026-10-05T12:00:00", True, "", WIKI_YAML, vorige)
    return uit, ET.fromstring(uit.xml)


def test_hernoemd_element_houdt_zijn_archi_object_en_relaties(tmp_path):
    # besluit 2026-10-05: hernoemen, samenvoegen en splitsen zetten een bestaand object voort, zodat views blijven werken
    _, voor = _export_met(tmp_path, _indeling_begrippen())
    oud_rel = {e.get("id") for e in voor.iter("element") if e.get("source") == ae.vast_id("element", "toestaan-lijkbezorging")}
    begrippen = _indeling_begrippen()
    deel = begrippen.pop("opgraven-lijk")
    deel["begrip"] = "Opgraven stoffelijk overschot"
    begrippen["opgraven-stoffelijk-overschot"] = deel
    begrippen["toestaan-lijkbezorging"]["relaties"][0]["naar"] = "opgraven-stoffelijk-overschot"
    deel["object_van"] = {"id": "opgraven-lijk", "wijziging": "hernoemd", "datum": "2026-10-05"}
    uit, na = _export_met(tmp_path, begrippen)
    assert not uit.fouten, uit.fouten
    el = _el(na, ae.vast_id("element", "opgraven-lijk"))
    assert el.get("name") == "Opgraven stoffelijk overschot"
    assert _props(el)["wiki-gemma-model id"] == "opgraven-stoffelijk-overschot"
    assert not [e for e in na.iter("element") if e.get("id") == ae.vast_id("element", "opgraven-stoffelijk-overschot")]
    nieuw_rel = {e.get("id") for e in na.iter("element") if e.get("source") == ae.vast_id("element", "toestaan-lijkbezorging")}
    assert nieuw_rel == oud_rel


def test_voortgezet_object_met_ander_type_is_een_fout(tmp_path):
    begrippen = _indeling_begrippen()
    begrippen["lijk"]["object_van"] = {"id": "oud-proces", "wijziging": "gesplitst", "datum": "2026-10-05"}
    vorige = {ae.vast_id("element", "oud-proces"): "archimate:BusinessProcess"}
    uit, _ = _export_met(tmp_path, begrippen, vorige)
    assert any("lijk: zet het Archi-object van 'oud-proces' voort, maar het type wijzigt" in f for f in uit.fouten)


def test_object_sleutels_volgen_een_keten():
    reg = {"c": {"object_van": {"id": "b"}}, "b": {"object_van": {"id": "a"}}, "a": {}}
    assert ae.object_sleutels(reg) == {"c": "a", "b": "a"}

def test_element_zonder_plaats_in_een_indeling_wordt_gemeld(tmp_path):
    uit, _ = _export_indeling(tmp_path)
    # alleen de actor met een onbekende doelgroep staat nergens
    assert uit.zonder_plaats == ["Gemeente", "Toestaan lijkbezorging"]


def test_gebeurtenis_hangt_onder_het_proces_in_de_procesindeling_naar_kernobject(tmp_path):
    begrippen = _indeling_begrippen()
    gebeurtenis = _begrip("Overlijden", "business-event", status="review")
    gebeurtenis["beslist"]["uitkomst"]["paginatype"] = "gebeurtenis"
    begrippen["overlijden"] = gebeurtenis
    uit, root = _export_indeling(tmp_path, begrippen)
    assert "Overlijden" in uit.zonder_plaats
    begrippen["opgraven-lijk"]["relaties"].append(
        {"soort": "aggregatie", "naar": "overlijden", "ggm_match": "geen", "bronnen": ["2026-bron"]})
    uit, root = _export_indeling(tmp_path, begrippen)
    (agg,) = _relaties_van(root, "archimate:AggregationRelationship", ae.vast_id("element", "opgraven-lijk"),
                           ae.vast_id("element", "overlijden"))
    assert _props(agg)["wiki-gemma-model indeling"] == "Procesindeling naar kernobject"
    assert "Overlijden" not in uit.zonder_plaats


def test_levensloopproces_hangt_onder_zijn_beleidsdomein_met_gemma_type_cluster(tmp_path):
    begrippen = _indeling_begrippen()
    begrippen["toestaan-lijkbezorging"].update(taakveld="Volksgezondheid", beleidsdomein="Begraafplaatsen")
    uit, root = _export_indeling(tmp_path, begrippen)
    nieuw = ae.vast_id("groepering", "beleidsdomein", "Begraafplaatsen")
    assert _relaties_van(root, "archimate:AggregationRelationship", nieuw, ae.vast_id("element", "toestaan-lijkbezorging"))
    assert "Toestaan lijkbezorging" not in uit.zonder_plaats
    assert _props(_el(root, ae.vast_id("element", "toestaan-lijkbezorging")))["GEMMA type"] == "Bedrijfsproces (cluster)"
    assert "GEMMA type" not in _props(_el(root, ae.vast_id("element", "opgraven-lijk")))  # een bedrijfsproces niet
    # een bedrijfsproces hangt niet aan het beleidsdomein, alleen onder zijn levensloopproces
    assert not _relaties_van(root, "archimate:AggregationRelationship", nieuw, ae.vast_id("element", "opgraven-lijk"))


def test_generiek_bedrijfsproces_hangt_onder_het_beleidsdomein_van_zijn_generieke_kernobject(tmp_path):
    begrippen = _indeling_begrippen()
    proces = _begrip("Uitvoeren procedure", "business-process", status="review", taakveld="Bestuur",
                     beleidsdomein="Besluitvorming", kernobject="beschikking", afnemer="extern")
    proces["beslist"]["uitkomst"].update(paginatype="bedrijfsproces", procesniveau="bedrijfsproces")
    begrippen["uitvoeren-procedure"] = proces
    uit, root = _export_indeling(tmp_path, begrippen)
    assert "Uitvoeren procedure" not in uit.zonder_plaats
    eid = ae.vast_id("element", "uitvoeren-procedure")
    aggs = [r for r in root.iter("element") if r.get("{http://www.w3.org/2001/XMLSchema-instance}type")
            == "archimate:AggregationRelationship" and r.get("target") == eid]
    assert [_props(r)["wiki-gemma-model indeling"] for r in aggs] == ["Beleidsdomeinindeling"]


def test_bedrijfsinteractie_staat_in_de_map_ketensamenwerking_onder_het_beleidsdomein(tmp_path):
    begrippen = _indeling_begrippen()
    keten = _begrip("Bezorgen lijken", "business-interaction", status="review", taakveld="Volksgezondheid",
                    beleidsdomein="Begraafplaatsen", kernobject="lijk")
    keten["beslist"]["uitkomst"]["paginatype"] = "bedrijfsinteractie"
    begrippen["bezorgen-lijken"] = keten
    begrippen["opgraven-lijk"]["relaties"].append(
        {"soort": "bediening", "naar": "bezorgen-lijken", "ggm_match": "geen", "bronnen": ["2026-bron"]})
    uit, root = _export_indeling(tmp_path, begrippen)
    assert not uit.fouten, uit.fouten
    eid = ae.vast_id("element", "bezorgen-lijken")
    assert _el(root, eid).get("{http://www.w3.org/2001/XMLSchema-instance}type") == "archimate:BusinessInteraction"
    assert [n for n, _ in _pad(root, eid)][:3] == ["Business", "wiki-gemma-model", "Ketensamenwerking"]
    assert _relaties_van(root, "archimate:ServingRelationship", ae.vast_id("element", "opgraven-lijk"), eid)
    assert _relaties_van(root, "archimate:AggregationRelationship",
                         ae.vast_id("groepering", "beleidsdomein", "Begraafplaatsen"), eid)
    assert "Bezorgen lijken" not in uit.zonder_plaats


def test_taakveld_wordt_op_nummer_gevonden():
    gemma_data = {"elementen": {"a": {"id": "a", "type": "grouping", "naam": "0 Bestuur, Politiek en Ondersteuning",
                                      "eigenschappen": {"GEMMA type": "Taakveld Iv3"}}}}
    assert ae._vind_taakveld(gemma_data, "0 Bestuur en Ondersteuning")["id"] == "a"
    assert ae._vind_taakveld(gemma_data, "7 Volksgezondheid en Milieu") is None


OVER_GEMMA = """<?xml version="1.0" encoding="UTF-8"?>
<model xmlns="http://www.opengroup.org/xsd/archimate/3.0/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" identifier="id-og">
  <name xml:lang="nl">Over GEMMA</name>
  <elements>
    <element identifier="id-km-bo" xsi:type="BusinessObject"><name xml:lang="nl">Bedrijfsobject</name><documentation xml:lang="nl">Een concept.</documentation></element>
    <element identifier="id-km-rol" xsi:type="BusinessRole"><name xml:lang="nl">Rol</name></element>
    <element identifier="id-km-doel" xsi:type="Goal"><name xml:lang="nl">Kwaliteitsdoel</name></element>
    <element identifier="id-buiten" xsi:type="BusinessObject"><name xml:lang="nl">Zaakgericht werken</name></element>
  </elements>
  <relationships>
    <relationship identifier="id-km-r1" xsi:type="Access" source="id-km-rol" target="id-km-bo" accessType="Read"/>
    <relationship identifier="id-km-r2" xsi:type="Association" source="id-km-doel" target="id-km-bo" isDirected="true"/>
  </relationships>
  <organizations>
    <item><label xml:lang="nl">Business</label>
      <item><label xml:lang="nl">Kennismodel</label><item identifierRef="id-km-bo"/></item>
      <item identifierRef="id-km-rol"/></item>
    <item><label xml:lang="nl">Motivation</label><item identifierRef="id-km-doel"/></item>
  </organizations>
  <views><diagrams>
    <view identifier="v1" xsi:type="Diagram"><name xml:lang="nl">GEMMA kennismodel</name>
      <node identifier="n1" xsi:type="Element" elementRef="id-km-bo"/>
      <node identifier="n2" xsi:type="Element" elementRef="id-km-rol"><node identifier="n3" xsi:type="Element" elementRef="id-km-doel"/></node>
      <connection identifier="c1" xsi:type="Relationship" relationshipRef="id-km-r1" source="n2" target="n1"/>
      <connection identifier="c2" xsi:type="Relationship" relationshipRef="id-km-r2" source="n3" target="n1"/>
    </view>
    <view identifier="v2" xsi:type="Diagram"><name xml:lang="nl">Andere view</name>
      <node identifier="n4" xsi:type="Element" elementRef="id-buiten"/>
    </view>
  </diagrams></views>
</model>
"""


def test_kennismodel_gaat_mee_met_id_van_over_gemma_en_hangt_aan_een_groep(tmp_path):
    pad = tmp_path / "over-gemma.xml"
    pad.write_text(OVER_GEMMA, encoding="utf-8")
    km = ae.laad_kennismodel(pad, ["GEMMA kennismodel", "Bestaat niet"])
    assert sorted(km["elementen"]) == ["id-km-bo", "id-km-doel", "id-km-rol"]
    assert km["ontbrekende_views"] == ["Bestaat niet"]
    begrippen = _begrippen()
    uit = ae.bouw(_gemma(tmp_path), begrippen, "2026-vng-gemma", "2026-10-02T12:00:00", False, _log(begrippen),
                  WIKI_YAML, kennismodel=km)
    root = ET.fromstring(uit.xml)
    assert (uit.kennismodel_elementen, uit.kennismodel_relaties) == (3, 2)
    assert _el(root, "id-km-bo").get("name") == "Bedrijfsobject"
    assert [n for n, _ in _pad(root, "id-km-doel")][:2] == ["Motivation", "wiki-gemma-model"]
    assert _pad(root, "id-km-bo")[-1][0] == "Kennismodel"
    assert _el(root, "id-km-r1").get("accessType") == "1"
    assert _el(root, "id-km-r2").get("directed") == "true"
    assert _props(_el(root, "id-km-bo"))["wiki-gemma-model herkomst"] == "kennismodel"
    groep = next(e for e in root.iter("element") if e.get("name") == "Kennismodel")
    assert groep.get(ae.XSI) == "archimate:Grouping"
    def doelen(bron):
        return {e.get("target") for e in root.iter("element") if e.get("source") == bron}
    namen = {e.get("name"): e.get("id") for e in root.iter("element") if e.get(ae.XSI) == "archimate:Grouping"}
    assert doelen(groep.get("id")) == {namen["Bedrijfsarchitectuur"], namen["Motivatie"], namen["Kennismodel-wiki"]}
    assert doelen(namen["Bedrijfsarchitectuur"]) == {"id-km-bo", "id-km-rol"}
    assert doelen(namen["Motivatie"]) == {"id-km-doel"}
    assert "Applicatiearchitectuur" not in namen
    ids = [e.get("id") for e in root.iter("element")]
    assert len(ids) == len(set(ids))


def _kennismodel_export(tmp_path, begrippen=None):
    pad = tmp_path / "over-gemma.xml"
    pad.write_text(OVER_GEMMA, encoding="utf-8")
    kennis = ae.laad_kennismodel(pad, ["GEMMA kennismodel"])
    begrippen = begrippen or _begrippen()
    uit = ae.bouw(_gemma(tmp_path), begrippen, "2026-vng-gemma", "2026-10-02T12:00:00", False, _log(begrippen),
                  WIKI_YAML, kennismodel=kennis)
    assert not uit.fouten
    return uit, ET.fromstring(uit.xml)


def test_kennismodel_wiki_heeft_een_concept_per_elementtype_met_het_id_uit_over_gemma(tmp_path):
    import kennismodel as km

    uit, root = _kennismodel_export(tmp_path)
    groep = next(e for e in root.iter("element") if e.get("name") == "Kennismodel-wiki")
    doelen = {e.get("target") for e in root.iter("element") if e.get("source") == groep.get("id")}
    assert uit.kennismodel_wiki_aantal[0] == len(km.ELEMENTTYPEN)
    assert {"id-km-bo", "id-km-rol"} <= doelen  # het concept uit Over GEMMA behoudt zijn id
    assert _props(_el(root, "id-km-bo"))["wiki-gemma-model in Over GEMMA"] == "ja"
    interactie = next(e for e in root.iter("element") if e.get("name") == "Bedrijfsinteractie")
    assert interactie.get("id") in doelen and _props(interactie)["wiki-gemma-model in Over GEMMA"] == "nee"
    assert any("Bedrijfsinteractie" in x for x in uit.kennismodel_wiki)
    ids = [e.get("id") for e in root.iter("element")]
    assert len(ids) == len(set(ids))


def test_kennismodel_wiki_relaties_hebben_kernrelatie_en_in_over_gemma(tmp_path):
    uit, root = _kennismodel_export(tmp_path)
    # rol → toegang → bedrijfsobject staat in Over GEMMA (id-km-r1, Read): dat id blijft, zonder kernrelatie
    eigenschappen = _props(_el(root, "id-km-r1"))
    assert eigenschappen["wiki-gemma-model kernrelatie"] == "nee" and eigenschappen["wiki-gemma-model in Over GEMMA"] == "ja"
    # rol → toewijzing → proces is de kernrelatie van het proces; de fixture heeft haar niet, dus een nieuwe relatie
    toewijzing = next(e for e in root.iter("element") if e.get(ae.XSI) == "archimate:AssignmentRelationship"
                      and e.get("source") == "id-km-rol")
    assert _props(toewijzing)["wiki-gemma-model kernrelatie"] == "ja"
    # proces → stroom → proces ontbreekt in Over GEMMA: een nieuwe relatie in de groep Kennismodel-wiki, geen kernrelatie
    stroom = next(e for e in root.iter("element") if e.get(ae.XSI) == "archimate:FlowRelationship")
    assert _props(stroom)["wiki-gemma-model kernrelatie"] == "nee" and _props(stroom)["wiki-gemma-model in Over GEMMA"] == "nee"
    assert _pad(root, stroom.get("id"))[-1][0] == "Kennismodel-wiki"
    assert any("relatie stroom Bedrijfsproces → Bedrijfsproces" in x for x in uit.kennismodel_wiki)


def test_kennismodel_wiki_heeft_een_toegangsrelatie_per_paar_elementtypen(tmp_path):
    _, root = _kennismodel_export(tmp_path)
    toegang = [e for e in root.iter("element") if e.get(ae.XSI) == "archimate:AccessRelationship"]
    paren = [(e.get("source"), e.get("target")) for e in toegang]
    assert len(paren) == len(set(paren))
    # rol → bedrijfsobject uit Over GEMMA houdt id en toegangstype (Read); een nieuwe relatie is lezen-schrijven
    assert _el(root, "id-km-r1").get("accessType") == "1"
    assert all(e.get("accessType") == "3" for e in toegang if e.get("id") != "id-km-r1")


def test_kennismodel_wiki_heeft_een_groepering_per_indeling(tmp_path):
    import kennismodel as km

    uit, root = _kennismodel_export(tmp_path)
    namen = {e.get("name"): e.get("id") for e in root.iter("element") if e.get(ae.XSI) == "archimate:Grouping"}
    assert uit.kennismodel_wiki_aantal[2] == len(km.INDELINGEN)
    grondslag = namen["Grondslagindeling"]
    doelen = {e.get("target") for e in root.iter("element") if e.get("source") == grondslag}
    beleidskader = next(e for e in root.iter("element") if e.get("name") == "Beleidskader")
    assert doelen == {beleidskader.get("id")}
    assert _props(_el(root, grondslag))["wiki-gemma-model in Over GEMMA"] == "nee"


def test_relatie_buiten_het_kennismodel_gaat_niet_mee_en_komt_in_het_rapport(tmp_path):
    begrippen = _begrippen()
    begrippen["behandelen-aanvraag"]["relaties"].append(
        {"soort": "associatie (gericht)", "naar": "urn", "ggm_match": "geen", "bronnen": ["2026-bron"]})  # proces → object
    uit, root = _kennismodel_export(tmp_path, begrippen)
    assert any("Behandelen aanvraag → Urn" in x for x in uit.weggelaten)
    assert not [e for e in root.iter("element") if e.get(ae.XSI) == "archimate:AssociationRelationship"
                and e.get("source") == ae.vast_id("element", "behandelen-aanvraag")]
    assert "## Weggelaten relaties" in ae.rapport_md(uit, "t", "b", False)


GEMMA_FUNCTIES = """<?xml version="1.0" encoding="UTF-8"?>
<archimate:model xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:archimate="http://www.archimatetool.com/archimate" name="GEMMA" id="id-gemma" version="5.0.0">
  <folder name="Business" id="f-business" type="business">
    <folder name="Bedrijfsfuncties" id="f-bf">
      <element xsi:type="archimate:BusinessFunction" name="Uitvoering fysieke leefomgeving" id="id-uitvoering">
        <property key="GEMMA type" value="Bedrijfsfunctie domein"/>
      </element>
      <element xsi:type="archimate:BusinessFunction" name="Exploitatie fysieke leefomgeving" id="id-exploitatie"/>
      <element xsi:type="archimate:BusinessFunction" name="Exploiteren van begraafplaatsen" id="id-begraafplaatsen"/>
      <element xsi:type="archimate:BusinessFunction" name="Exploiteren van havens" id="id-haven"/>
      <element xsi:type="archimate:BusinessFunction" name="Realisatie fysieke leefomgeving" id="id-realisatie"/>
    </folder>
  </folder>
  <folder name="Other" id="f-other" type="other">
    <folder name="Domein en doelgroep" id="f-dd">
      <folder name="Domeinen" id="f-domeinen">
        <element xsi:type="archimate:Grouping" name="Fysieke leefomgeving" id="id-domein-fl"/>
      </folder>
    </folder>
  </folder>
  <folder name="Relations" id="f-rel" type="relations">
    <element xsi:type="archimate:AggregationRelationship" id="r-dom" source="id-domein-fl" target="id-uitvoering"/>
    <element xsi:type="archimate:AggregationRelationship" id="r-expl" source="id-uitvoering" target="id-exploitatie"/>
    <element xsi:type="archimate:AggregationRelationship" id="r-begr" source="id-exploitatie" target="id-begraafplaatsen"/>
    <element xsi:type="archimate:AggregationRelationship" id="r-haven" source="id-exploitatie" target="id-haven"/>
    <element xsi:type="archimate:AggregationRelationship" id="r-real" source="id-uitvoering" target="id-realisatie"/>
  </folder>
</archimate:model>
"""


def _functie_begrippen():
    def element(naam, atype, paginatype, **extra):
        data = _begrip(naam, atype, status="review", **extra)
        data["beslist"]["uitkomst"]["paginatype"] = paginatype
        return data

    functie = element("Exploiteren van begraafplaatsen", "business-function", "bedrijfsfunctie",
                      gemma_id="id-begraafplaatsen", domein="Fysieke leefomgeving",
                      gemma_functie={"id": "id-exploitatie", "gemma_relatie": "r-begr"})
    dienst = element("Grafonderhoud", "business-service", "dienst", domein="Fysieke leefomgeving",
                     gemma_functie={"id": "id-realisatie", "bronnen": ["2026-bron"], "vindplaats": "art. 23"})
    return {"exploiteren": functie, "grafonderhoud": dienst}


def _export_functies(tmp_path, volledig=False, begrippen=None):
    pad = tmp_path / "gemma-functies.archimate"
    pad.write_text(GEMMA_FUNCTIES, encoding="utf-8")
    uit = ae.bouw(gemma.parse(pad), begrippen or _functie_begrippen(), "2026-vng-gemma", "2026-10-11T12:00:00", True, "",
                  WIKI_YAML, volledig=volledig)
    return uit, ET.fromstring(uit.xml)


def test_gemma_functie_wordt_een_aggregatie_vanaf_de_gemma_functie_met_de_tak_tot_het_domein(tmp_path):
    uit, root = _export_functies(tmp_path)
    assert not uit.fouten, uit.fouten
    # de functie hangt met de GEMMA-relatie onder haar ouder: hetzelfde id, niet opnieuw gemaakt
    (agg,) = _relaties_van(root, "archimate:AggregationRelationship", "id-exploitatie", "id-begraafplaatsen")
    assert agg.get("id") == "r-begr" and _props(agg)["wiki-gemma-model herkomst"] == "gekoppeld"
    # de dienst steunt op een bron: een nieuwe relatie, met de bron en de vindplaats als eigenschap
    (nieuw,) = _relaties_van(root, "archimate:AggregationRelationship", "id-realisatie", ae.vast_id("element", "grafonderhoud"))
    assert _props(nieuw)["wiki-gemma-model bronnen"] == "2026-bron" and _props(nieuw)["wiki-gemma-model vindplaats"] == "art. 23"
    assert _props(nieuw)["wiki-gemma-model indeling"] == "Functie-indeling naar domein"
    # de gebruikte takken gaan letterlijk mee tot en met het domein, zonder wiki-eigenschappen
    for gid in ("id-exploitatie", "id-uitvoering", "id-realisatie", "id-domein-fl"):
        assert not any(k.startswith("wiki-gemma-model") for k in _props(_el(root, gid)))
    assert _pad(root, "id-domein-fl") == [("Other", "f-other"), ("Domein en doelgroep", "f-dd"), ("Domeinen", "f-domeinen")]
    for rid in ("r-dom", "r-expl", "r-real"):
        assert _el(root, rid).get("source") and not any(k.startswith("wiki-gemma-model indeling") for k in _props(_el(root, rid)))
    # een knoop die niet in een gebruikte tak ligt, gaat niet mee, tenzij --volledig
    assert not [e for e in root.iter("element") if e.get("id") == "id-haven"]
    assert uit.functiehierarchie == (5, 4, 4)


def test_volledig_neemt_de_hele_functiehierarchie_mee(tmp_path):
    uit, root = _export_functies(tmp_path, volledig=True)
    assert _el(root, "id-haven").get("name") == "Exploiteren van havens"
    assert _el(root, "r-haven").get("target") == "id-haven"
    assert uit.functiehierarchie == (5, 4, 5)
    assert "de hele hiërarchie, `--volledig`" in ae.rapport_md(uit, "2026-10-11T12:00:00", "2026-vng-gemma", True)


def test_gemma_functie_dat_niet_in_het_model_staat_is_een_fout(tmp_path):
    begrippen = _functie_begrippen()
    begrippen["grafonderhoud"]["gemma_functie"]["id"] = "id-weg"
    uit, _ = _export_functies(tmp_path, begrippen=begrippen)
    assert any("gemma_functie id-weg staat niet in het ingelezen GEMMA-model" in f for f in uit.fouten)


def test_dienst_zonder_grondslag_gaat_niet_mee_en_staat_in_het_rapport(tmp_path):
    begrippen = _begrippen()
    begrippen["legaliseren"] = _begrip("Legaliseren", "business-service")
    begrippen["legaliseren"]["beslist"]["zonder_grondslag"] = True
    uit, root = _export(tmp_path, begrippen=begrippen)
    assert not any(e.get("name") == "Legaliseren" for e in root.iter("element"))
    assert uit.zonder_grondslag == ["Legaliseren"]
    rapport = ae.rapport_md(uit, "2026-10-11T12:00:00", "2026-vng-gemma", False)
    assert "## Zonder grondslag" in rapport and "- Legaliseren" in rapport


def test_data_object_in_de_applicatielaag_met_realisatie(tmp_path):
    begrippen = _begrippen()
    begrippen["urn"]["beslist"]["data_objecten"] = [
        {"id": "urn-data", "naam": "Urn-data", "relatie": "realisatie", "ggm_sterkte": "geen", "pad": "y/urn-data.md"}]
    uit, root = _export(tmp_path, begrippen=begrippen)
    did = ae.vast_id("element", "data-object", "urn-data")
    el = _el(root, did)
    assert el.get("{http://www.w3.org/2001/XMLSchema-instance}type") == "archimate:DataObject"
    assert [n for n, _ in _pad(root, did)] == ["Application", "wiki-gemma-model", "Data-objecten"]
    assert _props(el)["wiki-gemma-model element"] == "urn"
    realisatie = next(e for e in root.iter("element") if e.get("source") == did)
    assert realisatie.get("{http://www.w3.org/2001/XMLSchema-instance}type") == "archimate:RealizationRelationship"
    assert realisatie.get("target") == ae.vast_id("element", "urn")
    assert uit.data_objecten == ["Urn-data → Urn (realisatie; GGM: geen, hiaat)"]


def test_capability_staat_in_de_capabilitykaart_onder_de_domeingroepering(tmp_path):
    """Een capability gaat naar Strategy / wiki-gemma-model / Capabilitykaart en hangt aan de groepering van haar domein;
    een deelcapability hangt aan haar capability, en de functie realiseert haar."""
    begrippen = _indeling_begrippen()

    def capability(naam, **extra):
        data = _begrip(naam, "capability", status="review", **extra)
        data["beslist"]["uitkomst"]["paginatype"] = "capability"
        return data

    begrippen["lijkbezorging-waarborgen"] = capability("Lijkbezorging waarborgen", domein="Fysieke leefomgeving", relaties=[
        {"soort": "aggregatie", "naar": "graven-beheersen", "ggm_match": "geen", "bronnen": ["2026-bron"]}])
    begrippen["graven-beheersen"] = capability("Graven beheersen", domein="Fysieke leefomgeving")
    begrippen["exploiteren"]["relaties"] = [
        {"soort": "realisatie", "naar": "lijkbezorging-waarborgen", "ggm_match": "geen", "bronnen": ["2026-bron"]}]
    uit, root = _export_indeling(tmp_path, begrippen)
    cap, deel = (ae.vast_id("element", s) for s in ("lijkbezorging-waarborgen", "graven-beheersen"))
    assert [n for n, _ in _pad(root, cap)] == ["Strategy", "wiki-gemma-model", "Capabilitykaart", "Fysieke leefomgeving"]
    assert _el(root, cap).get("{http://www.w3.org/2001/XMLSchema-instance}type") == "archimate:Capability"
    (agg,) = _relaties_van(root, "archimate:AggregationRelationship", "id-domein-fl", cap)
    assert _props(agg)["wiki-gemma-model indeling"] == "Capabilitykaart"
    # een deelcapability hangt aan haar capability, niet aan de domeingroepering
    assert not _relaties_van(root, "archimate:AggregationRelationship", "id-domein-fl", deel)
    (agg,) = _relaties_van(root, "archimate:AggregationRelationship", cap, deel)
    assert _props(agg)["wiki-gemma-model indeling"] == "Capabilitykaart"
    (real,) = _relaties_van(root, "archimate:RealizationRelationship", ae.vast_id("element", "exploiteren"), cap)
    assert real is not None
    assert not any("Capability" in z or "capability" in z for z in uit.zonder_plaats)
