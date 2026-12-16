"""tools/testdatabase.py: de testdatabase tegen het informatiemodel controleren, renderen, en de testregels in een voorstel controleren."""
import copy
import importlib.util
import json
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("sc_testdatabase", TOOLS / "testdatabase.py")
td = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = td
_spec.loader.exec_module(td)
im = td.informatiemodel


def attr(id_, naam, kardinaliteit="0..1", type_="tekst", **meer):
    return {"id": id_, "naam": naam, "type": type_, "kardinaliteit": kardinaliteit, **meer}


MODEL = im.Model({}, [({}, {"begrippen": [
    {"id": "organisatie", "naam": "Organisatie", "soort": "entiteit", "attributen": [
        attr("naam", "Organisatienaam", "1"), attr("registratiestatus", "Registratiestatus", "1", "waardenlijst", waardenlijst="registratiestatus"),
        attr("website", "Website", "1", "URL")]},
    {"id": "gemeente", "naam": "Gemeente", "soort": "specialisatie", "van": "organisatie", "keuze": "soort organisatie", "indeling": "disjunct", "volledig": True},
    {"id": "leverancier", "naam": "Leverancier", "soort": "specialisatie", "van": "organisatie", "keuze": "soort organisatie", "indeling": "disjunct", "volledig": True},
    {"id": "account", "naam": "Gebruikersaccount", "soort": "entiteit", "attributen": [attr("voornaam", "Voornaam")]},
    {"id": "is-gekoppeld-aan", "naam": "Is gekoppeld aan", "soort": "relatie", "van": "account", "naar": "organisatie", "kardinaliteit_van": "0..*", "kardinaliteit_naar": "1..*",
     "terugnaam": "Heeft account", "attributen": [attr("rol", "Gebruikersrol", "1..*", "waardenlijst", waardenlijst="gebruikersrol")]},
    {"id": "contactpersoon", "naam": "Heeft contactpersoon", "soort": "relatie", "van": "organisatie", "naar": "account", "kardinaliteit_van": "0..*", "kardinaliteit_naar": "0..1"},
    {"id": "registratiestatus", "naam": "Registratiestatus", "soort": "waardenlijst", "definitie": "Actief, inactief."},
    {"id": "gebruikersrol", "naam": "Gebruikersrol", "soort": "waardenlijst", "definitie": "Rollen."},
    {"id": "beheerder", "naam": "Beheerder", "soort": "waarde", "van": "gebruikersrol"},
]})])

BRON = {"titel": "Testdatabase", "bijgewerkt": "2026-12-16", "inleiding": ["Inleiding."], "secties": [
    {"kop": "Organisatie", "tabellen": [{"type": "organisatie", "naam": "naam", "standaard": {"gegevens": {"registratiestatus": "Actief", "website": "www.{kort}.example"}},
                                         "objecten": [{"id": "Gemeente Oost", "soort": ["gemeente"], "relaties": {"contactpersoon": ["Nadia"]}}]}]},
    {"kop": "Account", "tabellen": [{"type": "account", "naam": "voornaam", "objecten": [{"id": "Nadia", "relaties": {"is-gekoppeld-aan": [{"met": "Gemeente Oost", "rol": ["Beheerder"]}]}}]}]},
    {"kop": "Invoer", "invoer": True, "tabellen": [{"type": "organisatie", "naam": "naam", "objecten": [{"id": "Leverancier Kust", "soort": ["leverancier"]}]}],
     "personen": [{"voornaam": "Bram", "wat": "meldt aan."}]},
]}


def fouten(wijzig):
    bron = copy.deepcopy(BRON)
    wijzig(bron)
    return td.lees(td.Index.van(MODEL), bron).fouten


def obj(bron, sectie=0):
    return bron["secties"][sectie]["tabellen"][0]["objecten"][0]


def test_een_goede_testdatabase_heeft_geen_fouten_en_vult_de_standaard_in():
    db = td.lees(td.Index.van(MODEL), copy.deepcopy(BRON))
    assert db.fouten == []
    assert db.objecten["Gemeente Oost"].effectief == {"naam": "Gemeente Oost", "registratiestatus": "Actief", "website": "www.oost.example"}


def test_wat_het_model_niet_kent_wordt_gemeld():
    assert fouten(lambda b: obj(b).update(gegevens={"kleur": "rood"})) == [
        "Organisatie Gemeente Oost: gegeven 'kleur' bestaat niet bij deze soort in het GIV-Gemeenten"]
    assert fouten(lambda b: obj(b).update(gegevens={"registratiestatus": "Weg"})) == ["Organisatie Gemeente Oost: 'Weg' is geen Registratiestatus in het GIV-Gemeenten"]
    assert fouten(lambda b: obj(b).update(soort=["gemeente", "leverancier"])) == ["Organisatie Gemeente Oost: soort organisatie is disjunct; kies één van Gemeente, Leverancier"]
    assert fouten(lambda b: obj(b).update(relaties={"bestaat-niet": ["Nadia"]})) == ["Organisatie Gemeente Oost: relatie 'bestaat-niet' bestaat niet in het GIV-Gemeenten"]


def test_relaties_volgen_soort_en_kardinaliteit():
    assert fouten(lambda b: obj(b).update(relaties={"contactpersoon": ["Leverancier Kust"]})) == [
        "Organisatie Gemeente Oost: contactpersoon verwijst naar Leverancier Kust, dat geen Gebruikersaccount is",
        "Organisatie Gemeente Oost: contactpersoon verwijst naar Leverancier Kust, dat pas een test invoert"]
    assert fouten(lambda b: obj(b, 1).update(relaties={})) == ["Gebruikersaccount Nadia: relatie is-gekoppeld-aan is verplicht"]
    assert fouten(lambda b: obj(b, 1)["relaties"]["is-gekoppeld-aan"][0].pop("rol")) == ["Gebruikersaccount Nadia, is-gekoppeld-aan Gemeente Oost: Gebruikersrol is verplicht"]


def test_verplichte_gegevens_alleen_in_de_beginstand():
    assert fouten(lambda b: b["secties"][0]["tabellen"][0]["standaard"]["gegevens"].pop("website")) == ["Organisatie Gemeente Oost: Website is verplicht"]


def test_render_maakt_tabellen_in_de_namen_van_het_model_en_json_voor_de_bouwer():
    idx = td.Index.van(MODEL)
    db = td.lees(idx, copy.deepcopy(BRON))
    pagina = td.render(idx, db)
    assert "| Organisatienaam | Soort organisatie | Heeft contactpersoon |" in pagina
    assert "| Gebruikersaccount | Is gekoppeld aan | Gebruikersrol |" in pagina
    assert "Tenzij de tabel iets anders noemt: Registratiestatus: Actief; Website: `www.<kort>.example`." in pagina
    data = json.loads(td.als_json(idx, db))
    assert [o["id"] for o in data["objecten"]] == ["Gemeente Oost", "Nadia"]
    assert data["relaties"][0] == {"relatie": "Organisatie heeft contactpersoon Gebruikersaccount", "van": "Gemeente Oost", "naar": "Nadia"}
    assert data["invoer"]["objecten"][0]["id"] == "Leverancier Kust" and data["invoer"]["personen"][0]["e-mailadres"] == "bram@test.example"


def test_de_echte_testdatabase_past_bij_het_model_en_is_gerenderd():
    bestanden, gevonden = td.uitvoer(im.laad())
    assert gevonden == []
    assert td.verschillen(td.WIKI_ROOT, bestanden) == []


def test_voorstel_gebruikt_accounts_labels_en_adressen_die_bestaan():
    def voorstel(regel):
        return f"#### C1 Kiezen\n\nTekst.\n\n<dl><dd><small><em>Test</em>\n\n- {regel}\n\n</small>\n</dd></dl>\n"
    args = ({"Nadia"}, {"noord"}, {"nadia", "bram"})
    assert td.controleer_voorstel("p", voorstel("Nadia: bekijk *Website* → `www.noord.example`, `bram@test.example`."), *args, "| Website |") == []
    assert len(td.controleer_voorstel("p", voorstel("Piet: bekijk *Niveau* → `www.west.example`, `piet@test.example`."), *args, "| Website |")) == 4
    assert td.controleer_voorstel("p", voorstel("open iets → je ziet iets."), *args, "") == ["p C1: testregel zonder account: open iets → je ziet iets."]
    assert td.controleer_voorstel("p", "#### C1 Kiezen\n\nTekst.\n", *args, "") == ["p C1: geen testblok"]
