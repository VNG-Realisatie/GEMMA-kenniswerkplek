"""tools/overnemen.py: een ingedikt voorstel naar de specificatie verplaatsen."""
import importlib.util
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("sc_overnemen", TOOLS / "overnemen.py")
overnemen = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(overnemen)

PAGINA = """# Referentiearchitectuur

### 72 Exporteren

**Acceptatiecriteria**

*Kopje*

- **O1** Eerste ([#7](../../bronduidingen/issues/7.md) r3).
- **O2** Tweede.

*Matrix*

| Wie | Wat |
|---|---|

**Conflicten**

Geen.

### 73 Importeren

**Acceptatiecriteria**

- **O1** Derde.
- **O2** Wacht nog.

**Conflicten**

Geen.

## Wijzigingen

Tabel.
"""
VOORSTEL = """# Referentiearchitectuur (PvE 72–73)

Wie wat doet.

## Acceptatiecriteria

Een criterium is de eis, voor bouwer en product owner. Zie [UX](../../specificaties/eisen/ux.md).

### 1. Exporteren (iedereen; PvE 72, 73 (wens))

Dekt: Exporteren (PvE 72), Importeren (PvE 73, wens).

#### C1 Bestand kiezen

Zoals bij Bestand lezen (C2); zie Referentiearchitectuur 73.

<dl><dd><small><em>Test</em>

- Fatima: doe Bestand lezen (C2) → Klaar.

</small>
</dd></dl>

#### C2 Bestand lezen (wens)

Eis.

#### C3 Aangevuld

Eis.

### Nog niet ingedikt (PvE 73)

- **73-O2** Wacht nog.

## Bij dit voorstel

Tekst.

### Wacht op de product owner

Geen.

### Aangevuld uit andere eisen en het GIV-Gemeenten

Niets.

### Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Alles (72-O1 tot en met O2) | Bestand kiezen (C1) |
| Derde (73-O1) | Bestand lezen (C2) |
"""


def _wiki(root: Path, voorstel: str = VOORSTEL) -> Path:
    for pad, tekst in {"specificaties/eisen/referentiearchitectuur.md": PAGINA, "specificaties/eisen/niet-functioneel.md": "# N\n\n### 72 Exporteren\n\nUitgewerkt in [R 72](referentiearchitectuur.md).\n",
                       "werkwijze/indikken/referentiearchitectuur.md": voorstel, "bronduidingen/issues/7.md": "# Issue zeven\n"}.items():
        (root / pad).parent.mkdir(parents=True, exist_ok=True)
        (root / pad).write_text(tekst, encoding="utf-8")
    return root


def test_verplaatst_de_criteria_en_houdt_de_rest_bij_de_eis(tmp_path):
    bestanden, fouten, aandacht = overnemen.neem_over(_wiki(tmp_path), "referentiearchitectuur")
    assert fouten == []
    uit = {p.relative_to(tmp_path).as_posix(): t for p, t in bestanden.items()}
    assert set(uit) == {"specificaties/eisen/referentiearchitectuur.md", "werkwijze/indikken/referentiearchitectuur.md"}  # niet de pagina die alleen verwijst
    spec, voorstel = uit["specificaties/eisen/referentiearchitectuur.md"], uit["werkwijze/indikken/referentiearchitectuur.md"]
    assert "**Acceptatiecriteria**\n\n- [C1 Bestand kiezen](#c1-bestand-kiezen)\n- [C3 Aangevuld](#c3-aangevuld)\n\n*Matrix*\n\n| Wie | Wat |" in spec
    assert "- [C2 Bestand lezen (wens)](#c2-bestand-lezen-wens)\n\n- **O2** Wacht nog.\n" in spec and "*Kopje*" not in spec
    assert "Dekt: [Exporteren (72)](#72-exporteren), [Importeren (73, wens)](#73-importeren).\n\nBronnen: [#7](../../bronduidingen/issues/7.md) r3." in spec
    assert "Zoals bij Bestand lezen ([C2](#c2-bestand-lezen-wens)); zie [Referentiearchitectuur 73](#73-importeren)." in spec
    assert "- Fatima: doe Bestand lezen (C2) → Klaar." in spec and "[UX](ux.md)" in spec
    assert spec.index("## Acceptatiecriteria") < spec.index("## Wijzigingen")
    assert "#### C1" not in voorstel and "## Van oud naar nieuw" in voorstel and "Van 3 naar 3 criteria" in voorstel
    assert any(a.startswith("C3 Aangevuld: geen oud criterium; bij eis 72 gezet") for a in aandacht)


def test_schrijft_niets_als_een_oud_criterium_ontbreekt_of_het_al_is_overgenomen(tmp_path):
    bestanden, fouten, _ = overnemen.neem_over(_wiki(tmp_path, VOORSTEL.replace("72-O1 tot en met O2", "72-O1")), "referentiearchitectuur")
    assert bestanden == {} and fouten == ["72-O2 staat in geen rij van Van oud naar nieuw"]
    assert "al overgenomen" in overnemen.neem_over(_wiki(tmp_path, "# Klaar\n"), "referentiearchitectuur")[1][0]
