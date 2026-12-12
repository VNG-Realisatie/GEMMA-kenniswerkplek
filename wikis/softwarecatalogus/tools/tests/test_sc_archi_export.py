"""tools/archi_export.py: de invoer van de skill archimate-export uit het GIV-Gemeenten, zonder Archi-model."""
import importlib.util
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location("sc_archi_export", Path(__file__).resolve().parents[1] / "archi_export.py")
archi_export = importlib.util.module_from_spec(_spec)
sys.modules["sc_archi_export"] = archi_export
_spec.loader.exec_module(archi_export)


def test_tekst_zonder_links():
    assert archi_export.tekst_zonder_links("zie [Organisatie](a/b.md#x), **vet** en `code`") == "zie Organisatie, vet en code"


def test_invoer_zonder_doel_is_nieuw_en_heeft_per_domein_een_grouping():
    model = archi_export.informatiemodel.laad()
    invoer = archi_export.bouw(model, {})
    sleutels = [e["key"] for e in invoer["elements"]]
    assert len(sleutels) == len(set(sleutels))
    assert all("id" not in e for e in invoer["elements"])
    groepen = [e for e in invoer["elements"] if e["type"] == "Grouping"]
    assert {g["name"] for g in groepen} >= {"GIV-Gemeenten: Aanbod", "GIV-Gemeenten: Organisatie"}
    eindpunten = set(sleutels) | {r["key"] for r in invoer["relations"]}  # een relatieklasse wijst naar een relatie
    assert all(r["source"] in eindpunten and r["target"] in eindpunten for r in invoer["relations"])
    klasse = next(r for r in invoer["relations"] if r["key"] == "relatieklasse-interne-koppeling")
    assert (klasse["type"], klasse["source"], klasse["target"]) == ("Association", "koppeling", "interne-koppeling")


def test_relatieklasse_wordt_gekoppeld_aan_de_bestaande_association_naar_de_relatie():
    def begrip(i, soort="entiteit", **x):
        return {"id": i, "naam": i.capitalize(), "soort": soort, "definitie": "d", "bron": "b", **x}
    model = archi_export.informatiemodel.Model({}, [({"kop": "Aanbod", "bestand": "aanbod"}, {"begrippen": [
        begrip("applicatie", archi="id-app"), begrip("koppeling", archi="id-kop"),
        begrip("intern", "relatie", van="applicatie", naar="applicatie", kardinaliteit_van="0..*", kardinaliteit_naar="0..*", relatieklasse="koppeling", archi=["id-rel", "id-klasse"]),
    ]})])
    def el(i, soort, **x):
        return archi_export.ET.Element("element", {"id": i, archi_export.XSI: f"archimate:{soort}", **x})
    doel = {e.get("id"): e for e in (el("id-app", "DataObject"), el("id-kop", "DataObject"), el("id-rel", "AssociationRelationship", source="id-app", target="id-app"),
                                      el("id-klasse", "AssociationRelationship", source="id-rel", target="id-kop"))}
    relaties = {r["key"]: r for r in archi_export.bouw(model, doel)["relations"]}
    assert relaties["intern"]["id"] == "id-rel"
    assert relaties["relatieklasse-intern"] == {"key": "relatieklasse-intern", "type": "Association", "source": "intern", "target": "koppeling", "id": "id-klasse"}


def test_export_bevat_dezelfde_objecten_als_de_platen():
    model = archi_export.informatiemodel.laad()
    invoer = archi_export.bouw(model, {})
    soorten = {e["properties"]["soort"] for e in invoer["elements"] if e["type"] == "DataObject"}
    assert soorten == archi_export.informatiemodel.OBJECTEN
