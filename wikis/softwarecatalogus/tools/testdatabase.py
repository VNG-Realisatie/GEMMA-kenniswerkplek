"""Controleer de testdatabase en de testregels in de voorstellen (`werkwijze/indikken/`).

Testdatabase: elke waarde in een kolom die een waardenlijst van het GIV-Gemeenten is, bestaat daar, en elke naam in een verwijzende kolom bestaat in de testdatabase.
Voorstel: elk criterium (`#### C1 Naam`) heeft een testblok, elk account en elk adres daarin staat in de testdatabase, en elk schuingedrukt schermlabel staat op UX-teksten.

Gebruik: uv run python wikis/softwarecatalogus/tools/testdatabase.py; exitcode 1 bij een fout.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dekking import WIKI_ROOT  # noqa: E402
import informatiemodel  # noqa: E402

KOP_RE = re.compile(r"^#### (C\d+) ", re.M)
BLOK_RE = re.compile(r"<dl><dd>.*?</dd></dl>", re.S)
# Kolommen die naar een andere tabel verwijzen: kolom -> kolom met de naam.
VERWIJZINGEN = {"Is lid van": "Organisatienaam", "Is deelnemer van": "Organisatienaam", "Is gekoppeld aan": "Organisatienaam", "Geregistreerd door": "Organisatienaam", "Aanbieder": "Organisatienaam",
                "Afnemer": "Organisatienaam", "Is voor deelnemer": "Organisatienaam", "Is van": "Organisatienaam", "Contactpersoon": "Account", "Loopt via": "Productnaam", "Links": "Productnaam", "Is aangeboden voor": "Productnaam"}


def tabellen(tekst: str) -> list[list[dict[str, str]]]:
    """Elke Markdowntabel als lijst van rijen (kolom -> cel)."""
    uit = []
    for blok in re.findall(r"(?:^\|.*\n?)+", tekst, re.M):
        rijen = [[c.strip() for c in r.strip().strip("|").split("|")] for r in blok.strip().splitlines()]
        uit.append([dict(zip(rijen[0], r)) for r in rijen[2:]])
    return uit


def waarden(model) -> dict[str, set[str]]:
    """Naam van een attribuut -> toegestane waarden; een waarde telt ook als de definitie van de lijst haar noemt (Documenttype)."""
    begrippen = list(model.begrippen())
    lijsten = {b["id"]: {w["naam"].lower() for w in begrippen if w.get("van") == b["id"] and w["soort"] == "waarde"}
               | {d.strip().lower() for d in re.split(r"[,.(]| en ", b["definitie"])} for b in begrippen if b["soort"] == "waardenlijst"}
    uit: dict[str, set[str]] = {}
    for b in begrippen:
        for a in b.get("attributen", []):
            if a.get("waardenlijst") in lijsten:
                uit.setdefault(a["naam"], set()).update(lijsten[a["waardenlijst"]])
    return uit


def controleer_database(tekst: str, toegestaan: dict[str, set[str]]) -> list[str]:
    rijen = [r for tabel in tabellen(tekst) for r in tabel]
    namen = {k: {r[k] for r in rijen if k in r} for k in set(VERWIJZINGEN.values())}
    fouten = []
    for r in rijen:
        eerste = next(iter(r.values()))
        for kolom, cel in r.items():
            for deel in filter(None, (c.strip() for c in cel.split(", "))):
                if kolom in toegestaan and deel.lower() not in toegestaan[kolom]:
                    fouten.append(f"testdatabase: {eerste}: {deel!r} is geen {kolom} in het GIV-Gemeenten")
                if kolom in VERWIJZINGEN and deel not in namen[VERWIJZINGEN[kolom]]:
                    fouten.append(f"testdatabase: {eerste}: {kolom} {deel!r} bestaat niet")
    return fouten


def controleer_voorstel(naam: str, tekst: str, database: str, ux: str) -> list[str]:
    rijen = [r for tabel in tabellen(database) for r in tabel]
    accounts = {r["Account"] for r in rijen if "Account" in r} | {"Bezoeker", "Testrapport"}
    domeinen = {r["Organisatienaam"].split()[-1].lower() for r in rijen if "Organisatienaam" in r}
    fouten, koppen = [], list(KOP_RE.finditer(tekst))
    for i, kop in enumerate(koppen):
        deel = tekst[kop.end(): koppen[i + 1].start() if i + 1 < len(koppen) else len(tekst)]
        blok = BLOK_RE.search(deel)
        if not blok:
            fouten.append(f"{naam} {kop.group(1)}: geen testblok")
            continue
        for regel in re.findall(r"^- (.+)$", blok.group(0), re.M):
            m = re.match(r"(\w+): ", regel)
            if " → " in regel and not m:
                fouten.append(f"{naam} {kop.group(1)}: testregel zonder account: {regel}")
            if m and m.group(1) not in accounts:
                fouten.append(f"{naam} {kop.group(1)}: account {m.group(1)} staat niet in de testdatabase")
            fouten += [f"{naam} {kop.group(1)}: schermlabel {l!r} staat niet op UX-teksten" for l in re.findall(r"\*([^*]+)\*", regel) if l not in ux]
            fouten += [f"{naam} {kop.group(1)}: adres van {d!r} staat niet in de testdatabase" for d in re.findall(r"`(?:www\.|info@)(\w+)\.example", regel) if d not in domeinen]
    return fouten


def main() -> int:
    map_ = WIKI_ROOT / "werkwijze" / "indikken"
    database = (map_ / "testdatabase.md").read_text(encoding="utf-8")
    ux = (WIKI_ROOT / "specificaties" / "eisen" / "ux-teksten.md").read_text(encoding="utf-8")
    fouten = controleer_database(database, waarden(informatiemodel.laad(WIKI_ROOT)))
    voorstellen = [p for p in sorted(map_.glob("*.md")) if KOP_RE.search(p.read_text(encoding="utf-8"))]
    for p in voorstellen:
        fouten += controleer_voorstel(p.name, p.read_text(encoding="utf-8"), database, ux)
    print("\n".join(f"FOUT {f}" for f in fouten) or f"testdatabase en {len(voorstellen)} voorstel(len): geen fouten")
    return 1 if fouten else 0


if __name__ == "__main__":
    sys.exit(main())
