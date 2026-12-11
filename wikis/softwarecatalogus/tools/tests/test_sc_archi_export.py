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
    eindpunten = set(sleutels)
    assert all(r["source"] in eindpunten and r["target"] in eindpunten for r in invoer["relations"])
