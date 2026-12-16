"""Nummer de acceptatiecriteria van de eisen in een pakket, per eis: `- **O1** <tekst>`.

Een bestaand nummer blijft staan; een criterium zonder nummer krijgt het volgende nummer van zijn eis. Een link naar een criterium in een cluster (`[C1 Naam](#c1-naam)`) houdt zijn eigen code. Ook een genest lijstitem is een criterium (zoals `dekking.py` telt).

Gebruik: uv run python wikis/softwarecatalogus/tools/nummeren.py [--controleer]
`--controleer` wijzigt niets en geeft exitcode 1 als er een criterium zonder nummer is of een nummer dubbel voorkomt.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dekking import CLUSTER_LINK_RE, EIS_KOP_RE, GEEN_EISEN, WIKI_ROOT  # noqa: E402
from pakketten import PAKKETTEN  # noqa: E402

ITEM_RE = re.compile(r"^(\s*[-*]\s+)(.*)", re.DOTALL)
NUMMER_RE = re.compile(r"^\*\*O(\d+)\*\* ")


def criteriumregels(regels: list[str]):
    """(eis-ID, regelindex, voorvoegsel, tekst) per criterium van een eis in een pakket."""
    eis, binnen = None, False
    for i, regel in enumerate(regels):
        kop = EIS_KOP_RE.match(regel.rstrip("\r\n"))
        if kop or regel.startswith("## "):
            eis, binnen = (kop.group(1) if kop else None), False
        elif regel.startswith("**Acceptatiecriteria"):
            binnen = True
        elif regel.startswith("**Conflicten"):
            binnen = False
        elif binnen and eis and any(p.bevat(eis) for p in PAKKETTEN.values()):
            item = ITEM_RE.match(regel)
            if item and not CLUSTER_LINK_RE.match(item.group(2).strip()):
                yield eis, i, item.group(1), item.group(2)


def nummer(tekst: str) -> tuple[str, list[str], list[str]]:
    """(nieuwe tekst, toegevoegde nummers, dubbele nummers) van één pagina; nummers als `65-O1`."""
    regels = tekst.splitlines(keepends=True)
    criteria = list(criteriumregels(regels))
    bestaand = Counter((eis, int(m.group(1))) for eis, _, _, t in criteria if (m := NUMMER_RE.match(t)))
    hoogste: dict[str, int] = {}
    for eis, n in bestaand:
        hoogste[eis] = max(n, hoogste.get(eis, 0))
    nieuw = []
    for eis, i, voor, rest in criteria:
        if NUMMER_RE.match(rest):
            continue
        hoogste[eis] = hoogste.get(eis, 0) + 1
        regels[i] = f"{voor}**O{hoogste[eis]}** {rest}"
        nieuw.append(f"{eis}-O{hoogste[eis]}")
    dubbel = [f"{eis}-O{n}" for (eis, n), aantal in bestaand.items() if aantal > 1]
    return "".join(regels), nieuw, dubbel


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--controleer", action="store_true", help="niets wijzigen; exitcode 1 als er iets ontbreekt")
    ap.add_argument("--wiki", type=Path, default=WIKI_ROOT)
    args = ap.parse_args(argv)
    totaal, fouten = 0, []
    for pad in sorted((args.wiki / "specificaties").rglob("*.md")):
        if pad.stem in GEEN_EISEN:
            continue
        oud = pad.read_bytes().decode("utf-8")
        tekst, nieuw, dubbel = nummer(oud)
        rel = pad.relative_to(args.wiki)
        fouten += [f"{rel}: nummer {d} komt meer dan eens voor" for d in dubbel]
        if not nieuw:
            continue
        totaal += len(nieuw)
        if args.controleer:
            fouten.append(f"{rel}: {len(nieuw)} criteria zonder nummer")
        else:
            pad.write_bytes(tekst.encode("utf-8"))
            print(f"{rel}: {len(nieuw)} criteria genummerd")
    for f in fouten:
        print(f"FOUT {f}")
    print(f"nummeren: {totaal} criteria {'zonder nummer' if args.controleer else 'genummerd'}, {len(fouten)} fout(en)")
    return 1 if fouten else 0


if __name__ == "__main__":
    sys.exit(main())
