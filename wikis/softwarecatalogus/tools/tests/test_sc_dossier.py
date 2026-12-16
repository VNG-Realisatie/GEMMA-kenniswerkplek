"""tools/dossier.py: bronverwijzingen weghalen, verwijzingen en de matrix lezen."""
import importlib.util
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("sc_dossier", TOOLS / "dossier.py")
dossier = importlib.util.module_from_spec(_spec)
sys.modules["sc_dossier"] = dossier  # een dataclass zoekt zijn module op
_spec.loader.exec_module(dossier)


def test_zonder_bronnen():
    tekst = ('"Citaat" ([document §2](../../bronduidingen/d.md#pve-78-x-(aanvullend))). Zie [66](#66-opvoeren) '
             '([PvE 65](../../bronduidingen/p.md), besluit van de redacteur). Een regel (besluit van de redacteur, 2026-12-12).')
    assert dossier.zonder_bronnen(tekst) == '"Citaat". Zie 66. Een regel.'


def test_verwezen_alleen_naar_eisen():
    regel = "[81](toegangsbeveiliging.md#81-altijd) [#3](../bronduidingen/issues/3.md#1-x) [model](giv.md#gebruik)"
    assert dossier.verwezen(regel) == {"81"}


def test_eisen_in_een_cel_van_de_matrix():
    cel = "[Gebruik](gebruik.md) 35–37, 15; [Aanbod 8](aanbod.md#8-afnemers); [Aanbod](aanbod.md) 12a"
    assert dossier.eisen_in_cel(cel) == {"35", "36", "37", "15", "8", "12a"}


def test_elk_pakket_geeft_een_dossier_met_alle_delen():
    for sleutel in dossier.PAKKETTEN:
        tekst = dossier.dossier(dossier.WIKI_ROOT, sleutel)
        for kop in ("## Criteria", "## GIV-Gemeenten", "## Verwijzingen", "## Rechten"):
            assert kop in tekst, (sleutel, kop)
        assert "bronduidingen/" not in tekst, sleutel
        assert "| Functionaliteit |" in tekst
