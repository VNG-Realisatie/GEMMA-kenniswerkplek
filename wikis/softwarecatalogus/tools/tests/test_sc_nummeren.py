"""tools/nummeren.py en tools/pakketten.py: criteria per eis nummeren."""
import importlib.util
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("sc_nummeren", TOOLS / "nummeren.py")
nummeren = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(nummeren)

PAGINA = """## Groep

### 63 Titel

**Acceptatiecriteria**

*Kopje*

- Eerste.
- Tweede:
  - genest.

**Conflicten**

- Geen criterium.

### 30 Buiten de pakketten

**Acceptatiecriteria**

- Niet nummeren.

### 12a Exporteren

**Acceptatiecriteria**

- **O1** Had al een nummer.
- Nieuw.
"""


def test_nummert_per_eis_alleen_criteria_in_een_pakket():
    tekst, nieuw, dubbel = nummeren.nummer(PAGINA)
    assert nieuw == ["63-O1", "63-O2", "63-O3", "12a-O2"]
    assert dubbel == []
    assert "  - **O3** genest." in tekst
    assert "- Niet nummeren." in tekst and "- Geen criterium." in tekst


def test_opnieuw_nummeren_verandert_niets_en_een_nieuw_criterium_krijgt_het_volgende_nummer():
    tekst, _, _ = nummeren.nummer(PAGINA)
    assert nummeren.nummer(tekst)[:2] == (tekst, [])
    meer = tekst.replace("- **O1** Eerste.", "- Ertussen.\n- **O1** Eerste.")
    assert nummeren.nummer(meer)[1] == ["63-O4"]


def test_dubbel_nummer_en_regeleinden_blijven():
    crlf = PAGINA.replace("- Nieuw.", "- **O1** Dubbel.").replace("\n", "\r\n")
    tekst, _, dubbel = nummeren.nummer(crlf)
    assert dubbel == ["12a-O1"]
    assert "\r\n" in tekst and "\n\n" not in tekst


def test_een_link_naar_een_criterium_in_een_cluster_krijgt_geen_nummer():
    pagina = PAGINA.replace("- Eerste.", "- [C1 Iets doen](#c1-iets-doen)")
    tekst, nieuw, _ = nummeren.nummer(pagina)
    assert nieuw == ["63-O1", "63-O2", "12a-O2"] and "- [C1 Iets doen](#c1-iets-doen)\n" in tekst


def test_pakketten_overlappen_niet():
    pakketten = sys.modules["pakketten"].PAKKETTEN.values()
    alle = [n for p in pakketten for n in p.pve]
    assert len(alle) == len(set(alle))
