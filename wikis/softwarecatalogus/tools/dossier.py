"""Het dossier van een pakket: wat de controle bij het indikken van de criteria nodig heeft (plan 2026-12-16).

Vier delen: de originele criteria zonder bronverwijzingen; de elementen van het GIV-Gemeenten uit de rij Informatiemodel, met hun gegevens, relaties en regels; de verwijzingen van en naar andere eisen; en de rijen van de autorisatiematrix (Toegangsbeveiliging 79).

Het dossier wordt telkens opnieuw gemaakt, in `.work/` (niet in Git).

Gebruik: uv run python wikis/softwarecatalogus/tools/dossier.py <pakket>
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from itertools import takewhile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import informatiemodel  # noqa: E402
from dekking import GEEN_EISEN, WIKI_ROOT, criteria, kenmerken, secties  # noqa: E402
from pakketten import PAKKETTEN, Pakket  # noqa: E402

# Een link; het doel mag haakjes bevatten die in paren staan.
LINK_RE = re.compile(r"!?\[([^\]\n]*)\]\(((?:[^()\s]|\([^()\s]*\))+)\)")
EIS_ANKER_RE = re.compile(r"#(\d+a?)-")
BRON, EIND = "\x00", "\x01"
MATRIX_EIS = "79"


@dataclass
class Eis:
    nr: str
    titel: str
    regels: list[str]


def lees_eisen(wiki: Path) -> list[Eis]:
    uit = []
    for pad in sorted((wiki / "specificaties").rglob("*.md")):
        if pad.stem not in GEEN_EISEN:
            uit += [Eis(*s) for s in secties(pad.read_text(encoding="utf-8")) if s[0][:1].isdigit() and kenmerken(s[2])]
    return sorted(uit, key=lambda e: (int(re.match(r"\d+", e.nr).group()), e.nr))


def zonder_bronnen(tekst: str) -> str:
    """De tekst zonder bronverwijzingen: haakjes met een bronduiding of een besluit vervallen, andere links worden hun tekst."""
    tekst = LINK_RE.sub(lambda m: f"{BRON}{m[1]}{EIND}" if "bronduidingen/" in m[2] else m[1], tekst)
    haakjes = re.compile(rf" ?\*?\((?:[^()]*{BRON}[^()]*|besluit van [^()]*)\)\*?")
    vorige = None
    while vorige != tekst:
        vorige, tekst = tekst, haakjes.sub("", tekst)
    return tekst.replace(BRON, "").replace(EIND, "")


def deel_criteria(eisen: list[Eis]) -> list[str]:
    uit = ["## Criteria"]
    for e in eisen:
        uit += ["", f"### {e.nr} {e.titel}", ""]
        uit += [f"- {zonder_bronnen(c)}" for c in criteria(e.regels)]
    return uit


def elementen(model: informatiemodel.Model, rijen: str) -> list[dict]:
    """De entiteiten, specialisaties en gegevens van het model waarvan de naam in de rijen Informatiemodel staat."""
    return [
        b for b in model.begrippen()
        if b["soort"] in informatiemodel.OBJECTSOORTEN
        and re.search(rf"\b{re.escape(b['naam'])}(?:s|en|n)?\b", rijen, re.IGNORECASE)
    ]


def deel_model(model: informatiemodel.Model, eisen: list[Eis]) -> list[str]:
    rijen = " ".join(zonder_bronnen(kenmerken(e.regels).get("Informatiemodel", "")) for e in eisen)
    namen = model.per_id()
    gekozen = elementen(model, rijen)
    ids = {b["id"] for b in gekozen}
    uit = ["## GIV-Gemeenten", "", "Kardinaliteit die met 1 begint is verplicht."]
    for b in gekozen:
        uit += ["", f"### {b['naam']}", "", zonder_bronnen(b.get("definitie", ""))]
        for a in b.get("attributen", []):
            waarden = [w["naam"] for w in namen.values() if w["soort"] == "waarde" and w.get("van") == a.get("waardenlijst")]
            extra = f" Waarden: {', '.join(waarden)}." if waarden else ""
            uit.append(f"- {informatiemodel.attribuutnaam(a)} [{a.get('kardinaliteit', '?')}]: {zonder_bronnen(a.get('definitie', ''))}{extra}")
    uit += ["", "### Relaties", ""]
    for r in namen.values():
        if r["soort"] == "relatie" and (r.get("van") in ids or r.get("naar") in ids):
            uit.append(
                f"- {namen[r['van']]['naam']} [{r.get('kardinaliteit_van', '?')}] {r['naam'].lower()} "
                f"[{r.get('kardinaliteit_naar', '?')}] {namen[r['naar']]['naam']}: {zonder_bronnen(r.get('definitie', ''))}"
            )
    uit += ["", "### Regels", ""]
    regels = [r for r in namen.values() if r["soort"] == "regel" and r.get("bij") in ids]
    uit += [f"- {r['nummer']} {r['naam']}: {zonder_bronnen(r.get('definitie', ''))}" for r in regels]
    return uit


def verwezen(regel: str) -> set[str]:
    """De eis-ID's waarnaar een regel met een link verwijst."""
    return {a[1] for _, doel in LINK_RE.findall(regel) if "bronduidingen/" not in doel and (a := EIS_ANKER_RE.search(doel))}


def deel_verwijzingen(alle: list[Eis], pakket: Pakket) -> list[str]:
    titels = {e.nr: e.titel for e in alle}
    naar_buiten: dict[str, set[str]] = {}
    van_buiten: list[str] = []
    for e in alle:
        for regel in e.regels:
            doelen = verwezen(regel) - {e.nr}
            if pakket.bevat(e.nr):
                for d in doelen:
                    if not pakket.bevat(d):
                        naar_buiten.setdefault(d, set()).add(e.nr)
            elif any(pakket.bevat(d) for d in doelen):
                van_buiten.append(f"- {e.nr} {e.titel}: {zonder_bronnen(regel.strip().removeprefix('- '))}")
    uit = ["## Verwijzingen", "", "### Naar eisen buiten het pakket", ""]
    uit += [f"- {d} {titels.get(d, '')} (vanuit {', '.join(sorted(n))})" for d, n in sorted(naar_buiten.items())]
    return uit + ["", "### Van eisen buiten het pakket", ""] + van_buiten


def eisen_in_cel(cel: str) -> set[str]:
    """De eis-ID's in de kolom Eisen van de matrix: `35–39, 15, 12a`."""
    uit: set[str] = set()
    for van, tot in re.findall(r"(\d+a?)(?:–(\d+))?", zonder_bronnen(cel)):
        uit |= {str(n) for n in range(int(van), int(tot) + 1)} if tot else {van}
    return uit


def deel_rechten(alle: list[Eis], pakket: Pakket) -> list[str]:
    regels = next(e.regels for e in alle if e.nr == MATRIX_EIS)
    start = next(i for i, r in enumerate(regels) if r.startswith("| Functionaliteit |"))
    matrix = []
    for regel in regels[start:]:
        if not regel.startswith("|"):
            break
        matrix.append(regel)
    rijen = [r for r in matrix[2:] if any(pakket.bevat(n) for n in eisen_in_cel(r.split("|")[2]))]
    begrippen = [zonder_bronnen(r) for r in regels if "*Eigen organisatie* is" in r]
    uit = ["## Rechten", "", *begrippen, "", *[zonder_bronnen(r) for r in matrix[:2] + rijen], ""]
    if "*Wie ziet welk aanbod*" in regels:
        aanbod = regels[regels.index("*Wie ziet welk aanbod*"):]
        uit += [zonder_bronnen(r) for r in takewhile(lambda r: not r.startswith("**"), aanbod)]
    return uit


def dossier(wiki: Path, sleutel: str) -> str:
    pakket = PAKKETTEN[sleutel]
    alle = lees_eisen(wiki)
    eigen = [e for e in alle if pakket.bevat(e.nr)]
    delen = [
        [f"# Dossier {pakket.naam}", "", f"{len(eigen)} eisen, {sum(len(criteria(e.regels)) for e in eigen)} criteria."],
        deel_criteria(eigen),
        deel_model(informatiemodel.laad(wiki), eigen),
        deel_verwijzingen(alle, pakket),
        deel_rechten(alle, pakket),
    ]
    return "\n\n".join("\n".join(d) for d in delen) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pakket", choices=sorted(PAKKETTEN))
    args = ap.parse_args(argv)
    uit = WIKI_ROOT.parents[1] / ".work" / f"softwarecatalogus-dossier-{args.pakket}.md"
    uit.parent.mkdir(exist_ok=True)
    tekst = dossier(WIKI_ROOT, args.pakket)
    uit.write_text(tekst, encoding="utf-8", newline="\n")
    print(tekst.split("\n## ", 1)[0].strip())
    print(f"dossier: {uit} ({len(tekst.splitlines())} regels)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
