"""tools/testdatabase.py: de testdatabase en de testregels in een voorstel controleren."""
import importlib.util
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("sc_testdatabase", TOOLS / "testdatabase.py")
td = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(td)

DATABASE = """| Organisatienaam | Registratiestatus | Contactpersoon |
|---|---|---|
| Leverancier Noord | Actief | Nadia |

| Account | Is gekoppeld aan |
|---|---|
| Nadia | Leverancier Noord |
"""


def test_database_kent_alleen_bestaande_waarden_en_namen():
    toegestaan = {"Registratiestatus": {"actief"}}
    assert td.controleer_database(DATABASE, toegestaan) == []
    fout = DATABASE.replace("| Actief | Nadia |", "| Weg | Piet |")
    assert td.controleer_database(fout, toegestaan) == ["testdatabase: Leverancier Noord: 'Weg' is geen Registratiestatus in het GIV-Gemeenten", "testdatabase: Leverancier Noord: Contactpersoon 'Piet' bestaat niet"]


def test_voorstel_gebruikt_accounts_labels_en_adressen_die_bestaan():
    def voorstel(regel):
        return f"#### C1 Kiezen\n\nTekst.\n\n<dl><dd><small><em>Test</em>\n\n- {regel}\n\n</small>\n</dd></dl>\n"
    goed = voorstel("Nadia: bekijk *Website* → `www.noord.example`.")
    assert td.controleer_voorstel("p", goed, DATABASE, "| Website |") == []
    fout = voorstel("Piet: bekijk *Niveau* → `www.west.example`.")
    assert len(td.controleer_voorstel("p", fout, DATABASE, "| Website |")) == 3
    assert td.controleer_voorstel("p", voorstel("open iets → je ziet iets."), DATABASE, "") == ["p C1: testregel zonder account: open iets → je ziet iets."]
    assert td.controleer_voorstel("p", "#### C1 Kiezen\n\nTekst.\n", DATABASE, "") == ["p C1: geen testblok"]
