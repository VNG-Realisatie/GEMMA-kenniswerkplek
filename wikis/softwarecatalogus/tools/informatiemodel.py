"""Informatiemodel van de wiki softwarecatalogus: de YAML in `werkwijze/informatiemodel/` is de bron, `specificaties/informatiemodel en begrippen/informatiemodel.md` wordt eruit gegenereerd.

Opdrachten:
  render   schrijf specificaties/informatiemodel en begrippen/informatiemodel.md (met --controleer: alleen vergelijken, exitcode 1 bij verschil)
  dekking  vergelijk de YAML met het Archi-model (nieuwste momentopname in bronnen/modellen/)
  skelet   toon een lege begrip-regel (YAML) voor elk data-object van de informatiemodelviews dat nog geen begrip heeft

Gebruik: uv run python wikis/softwarecatalogus/tools/informatiemodel.py <opdracht>
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from pathlib import Path

import yaml

WIKI_ROOT = Path(__file__).resolve().parents[1]
YAML_DIR = "werkwijze/informatiemodel"
PAGINA = "specificaties/informatiemodel en begrippen/informatiemodel.md"
SOORTEN = {"entiteit", "specialisatie", "relatie", "gegeven", "waardenlijst", "waarde"}
VIEWS = {
    "Informatiemodel Softwarecatalogus gemeenten",
    "Informatiedomein aanbod en gebruik",
    "Informatiedomein organisatie",
    "Informatiedomein referentiearchitectuur",
}
XSI = "{http://www.w3.org/2001/XMLSchema-instance}type"
MARKERING = "<!-- Gegenereerd uit werkwijze/informatiemodel/*.yaml met tools/informatiemodel.py render; niet met de hand bewerken. -->"
# Soorten die een eigen kop met attributentabel krijgen; relaties en waardenlijsten staan per sectie in een eigen tabel.
OBJECTSOORTEN = ("entiteit", "specialisatie", "gegeven")
ATTRIBUUTKOLOMMEN = ("Attribuut", "Definitie en regels", "Type en kardinaliteit", "Bron")
RELATIEKOLOMMEN = ("Relatie", "Definitie", "Bron")
WAARDENLIJSTKOLOMMEN = ("Waardenlijst en waarden", "Definitie", "Beheer", "Bron")
# Wie een waardenlijst beheert: vast (werking in de eisen; wijzigen is een nieuwe stand van het model), de functioneel beheerder in de catalogus, of de GEMMA.
BEHEER = {"vast", "functioneel beheerder", "GEMMA"}
TYPEN = {"tekst", "getal", "bedrag", "datum", "ja/nee", "URL", "e-mailadres", "telefoonnummer", "document", "waardenlijst", "open"}
# `?` is de kant die nog niet beslist is; `open`: beide kanten.
KARDINALITEIT = re.compile(r"^(1|open|[01?]\.\.[1*?])$")


@dataclass
class Model:
    pagina: dict
    secties: list[tuple[dict, dict | None]]  # (kop uit pagina.yaml, inhoud van het bestand)

    def begrippen(self):
        for _, inhoud in self.secties:
            if inhoud:
                yield from inhoud.get("begrippen", [])

    def attribuutgroepen(self):
        """(eigenaar, attributen): per begrip met attributen, en per sectie met attributen voor alle objecten (eigenaar None)."""
        for _, inhoud in self.secties:
            if not inhoud:
                continue
            if inhoud.get("attributen"):
                yield None, inhoud["attributen"]
            for b in inhoud.get("begrippen", []):
                if b.get("attributen"):
                    yield b, b["attributen"]


def laad(root: Path = WIKI_ROOT) -> Model:
    def lees(naam: str) -> dict:
        return yaml.safe_load((root / YAML_DIR / f"{naam}.yaml").read_text(encoding="utf-8"))

    pagina = lees("pagina")
    return Model(pagina, [(s, lees(s["bestand"]) if s["bestand"] else None) for s in pagina["secties"]])


def controleer_model(model: Model) -> list[str]:
    """Structuur van de YAML: unieke id's, bekende soorten, `van` verwijst naar een waardenlijst, lege cellen verboden."""
    fouten: list[str] = []
    ids: dict[str, str] = {}
    for b in model.begrippen():
        naam = b.get("naam", "?")
        for veld in ("id", "naam", "soort", "definitie", "bron"):
            if not b.get(veld):
                fouten.append(f"{naam}: veld {veld} ontbreekt of is leeg")
        if b.get("soort") not in SOORTEN:
            fouten.append(f"{naam}: onbekende soort {b.get('soort')!r}")
        if b.get("id") in ids:
            fouten.append(f"{naam}: id {b['id']} komt twee keer voor")
        ids[b.get("id")] = b.get("soort")
        if (b.get("soort") == "waardenlijst") != ("beheer" in b):
            fouten.append(f"{naam}: veld beheer hoort precies bij een waardenlijst")
        elif "beheer" in b and b["beheer"] not in BEHEER:
            fouten.append(f"{naam}: onbekend beheer {b['beheer']!r}")
    for b in model.begrippen():
        if "van" in b and ids.get(b["van"]) != "waardenlijst":
            fouten.append(f"{b['naam']}: 'van' ({b['van']}) is geen waardenlijst")
        if "van" in b and b.get("soort") != "waarde":
            fouten.append(f"{b['naam']}: 'van' hoort alleen bij een waarde")
    for eigenaar, attributen in model.attribuutgroepen():
        gezien: set[str] = set()
        for a in attributen:
            naam = f"{eigenaar['naam'] if eigenaar else 'alle objecten'}.{a.get('naam', '?')}"
            for veld in ("id", "naam", "definitie", "type", "kardinaliteit", "bron"):
                if not a.get(veld):
                    fouten.append(f"{naam}: veld {veld} ontbreekt of is leeg")
            if a.get("id") in gezien:
                fouten.append(f"{naam}: id {a['id']} komt twee keer voor")
            gezien.add(a.get("id"))
            if a.get("type") not in TYPEN:
                fouten.append(f"{naam}: onbekend type {a.get('type')!r}")
            if not KARDINALITEIT.match(str(a.get("kardinaliteit", ""))):
                fouten.append(f"{naam}: onbekende kardinaliteit {a.get('kardinaliteit')!r}")
            if (a.get("type") == "waardenlijst") != ("waardenlijst" in a):
                fouten.append(f"{naam}: veld waardenlijst hoort precies bij type waardenlijst")
            elif "waardenlijst" in a and ids.get(a["waardenlijst"]) != "waardenlijst":
                fouten.append(f"{naam}: {a['waardenlijst']} is geen waardenlijst")
    return fouten


def rij(*cellen: str) -> str:
    """Een tabelrij; een lege cel zonder dubbele spatie."""
    return "|" + "|".join(f" {c} " if c else " " for c in cellen) + "|"


def tabel(kolommen: tuple[str, ...], rijen: list[tuple[str, ...]]) -> list[str]:
    return [rij(*kolommen), "|" + "---|" * len(kolommen)] + [rij(*r) for r in rijen] + [""]


def alfabetisch(items: list[dict], naam=lambda x: x["naam"]) -> list[dict]:
    return sorted(items, key=lambda x: naam(x).casefold())


def met_andere_termen(tekst: str, b: dict) -> str:
    return f"{tekst} *Andere termen:* {b['andere_termen']}" if b.get("andere_termen") else tekst


def attribuutnaam(a: dict) -> str:
    return f"{a['groep']}: {a['naam']}" if a.get("groep") else a["naam"]


def attribuuttabel(model: Model, attributen: list[dict]) -> list[str]:
    """Attributen alfabetisch op hun getoonde naam, zodat een groep bij elkaar blijft."""
    namen = {b["id"]: b["naam"] for b in model.begrippen()}
    rijen = []
    for a in alfabetisch(attributen, attribuutnaam):
        definitie = [a["definitie"]]
        if a.get("afgeleid"):
            definitie.append(f"Afgeleid: {a['afgeleid']}")
        if a.get("regel"):
            definitie.append(a["regel"])
        soort = f"waardenlijst {namen[a['waardenlijst']]}" if a["type"] == "waardenlijst" else a["type"]
        rijen.append((attribuutnaam(a), met_andere_termen(" ".join(definitie), a), f"{soort}, {a['kardinaliteit']}", a["bron"]))
    return tabel(ATTRIBUUTKOLOMMEN, rijen)


def objectblok(model: Model, b: dict) -> list[str]:
    """Kop, definitie, bron en andere termen van een entiteit, specialisatie of gegeven, met de attributen in een tabel."""
    regels = [f"### {b['naam']}", "", f"*{b['soort'].capitalize()}.* {b['definitie']}", "", f"Bron: {b['bron']}", ""]
    if b.get("andere_termen"):
        regels += [f"Andere termen: {b['andere_termen']}", ""]
    if b.get("attributen"):
        regels += attribuuttabel(model, b["attributen"])
    return regels


def relatieblok(model: Model, kop: str, relaties: list[dict]) -> list[str]:
    regels = [f"### Relaties in {kop}", ""]
    regels += tabel(RELATIEKOLOMMEN, [(r["naam"], met_andere_termen(r["definitie"], r), r["bron"]) for r in alfabetisch(relaties)])
    for r in alfabetisch(relaties):
        if r.get("attributen"):
            regels += [f"#### Attributen van {r['naam']}", ""] + attribuuttabel(model, r["attributen"])
    return regels


def waardenlijstblok(model: Model, kop: str, lijsten: list[dict]) -> list[str]:
    """Lijsten alfabetisch; de waarden van een lijst (uit elke sectie) direct eronder, in de volgorde van de YAML."""
    waarden: dict[str, list[dict]] = {}
    for b in model.begrippen():
        if b["soort"] == "waarde":
            waarden.setdefault(b["van"], []).append(b)
    rijen = []
    for lijst in alfabetisch(lijsten):
        rijen.append((lijst["naam"], met_andere_termen(lijst["definitie"], lijst), lijst["beheer"], lijst["bron"]))
        for w in waarden.get(lijst["id"], []):
            rijen.append((f"{lijst['naam']}: {w['naam']}", met_andere_termen(w["definitie"], w), "", w["bron"]))
    return [f"### Waardenlijsten in {kop}", ""] + tabel(WAARDENLIJSTKOLOMMEN, rijen)


def render(model: Model) -> str:
    p = model.pagina
    regels = ["---", "id: informatiemodel", "type: specificaties", f"bijgewerkt: {p['bijgewerkt']}", "---", "", MARKERING, "", f"# {p['titel']}", ""]
    for alinea in p["inleiding"]:
        regels += [alinea, ""]
    for kop, inhoud in model.secties:
        regels += [f"## {kop['kop']}", ""]
        if inhoud is None:
            for alinea in p["waardenlijsten_tekst"]:
                regels += [alinea, ""]
            continue
        for alinea in inhoud.get("tekst", []):
            regels += [alinea, ""]
        if inhoud.get("attributen"):
            regels += attribuuttabel(model, inhoud["attributen"])
        begrippen = inhoud.get("begrippen", [])
        for b in begrippen:
            if b["soort"] in OBJECTSOORTEN:
                regels += objectblok(model, b)
        relaties = [b for b in begrippen if b["soort"] == "relatie"]
        if relaties:
            regels += relatieblok(model, kop["kop"], relaties)
        lijsten = [b for b in begrippen if b["soort"] == "waardenlijst"]
        if lijsten:
            regels += waardenlijstblok(model, kop["kop"], lijsten)
    return "\n".join(regels).rstrip("\n") + "\n"


def nieuwste_archi(root: Path = WIKI_ROOT) -> Path:
    mappen = sorted((root / "bronnen" / "modellen").glob("softwarecatalogus-archi-*"))
    if not mappen:
        raise SystemExit("Geen Archi-momentopname in bronnen/modellen/.")
    return mappen[-1]


def data_objecten(momentopname: Path) -> tuple[dict[str, str], set[str]]:
    """(alle data-objecten id -> naam uit de json, ids op de informatiemodelviews uit het archief)."""
    elementen = json.loads((momentopname / "softwarecatalogus.json").read_text(encoding="utf-8"))["data"]["elementen"]
    alle = {i: e["naam"] for i, e in elementen.items() if e["type"] == "data-object"}
    with zipfile.ZipFile(momentopname / "softwarecatalogus.archimate") as z:
        wortel = ET.fromstring(z.read("model.xml"))
    in_views: set[str] = set()
    for view in wortel.iter("element"):
        if view.get(XSI) == "archimate:ArchimateDiagramModel" and view.get("name") in VIEWS:
            for kind in view.iter("child"):
                if kind.get("archimateElement") in alle:
                    in_views.add(kind.get("archimateElement"))
    return alle, in_views


@dataclass
class Dekking:
    fouten: list[str] = field(default_factory=list)
    meldingen: list[str] = field(default_factory=list)


def archi_ids(b: dict) -> list[str]:
    a = b.get("archi")
    return [] if not a else [a] if isinstance(a, str) else list(a)


def dragers(model: Model):
    """Alles wat een Archi-id kan dragen: begrippen en attributen."""
    yield from model.begrippen()
    for _, attributen in model.attribuutgroepen():
        yield from attributen


def dekking(model: Model, alle: dict[str, str], in_views: set[str]) -> Dekking:
    d = Dekking()
    gebruikt: set[str] = set()
    for b in dragers(model):
        for i in archi_ids(b):
            gebruikt.add(i)
            if i not in alle:
                d.fouten.append(f"{b['naam']}: Archi-id {i} is geen data-object in het model")
        if not archi_ids(b) and b.get("soort") in {"entiteit", "specialisatie", "waardenlijst"}:
            d.meldingen.append(f"{b['naam']} ({b['soort']}) staat niet in het Archi-model")
    for i in sorted(in_views - gebruikt, key=lambda x: alle[x]):
        d.fouten.append(f"Data-object {alle[i]} ({i}) staat op een informatiemodelview maar heeft geen begrip")
    return d


def skelet(model: Model, alle: dict[str, str], in_views: set[str]) -> str:
    gebruikt = {i for b in dragers(model) for i in archi_ids(b)}
    uit = []
    for i in sorted(in_views - gebruikt, key=lambda x: alle[x]):
        uit.append(f"- id: TODO\n  naam: {alle[i]}\n  soort: entiteit\n  archi: {i}\n  definitie: TODO\n  bron: TODO")
    return "\n".join(uit)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("opdracht", choices=["render", "dekking", "skelet"])
    ap.add_argument("--controleer", action="store_true", help="render: alleen vergelijken met de bestaande pagina")
    args = ap.parse_args(argv)
    model = laad()
    fouten = controleer_model(model)
    if fouten:
        print("\n".join(f"FOUT {f}" for f in fouten))
        return 1
    if args.opdracht == "render":
        uit = render(model)
        doel = WIKI_ROOT / PAGINA
        if args.controleer:
            if not doel.exists() or doel.read_text(encoding="utf-8") != uit:
                print(f"FOUT {PAGINA} wijkt af van de YAML; draai render.")
                return 1
            return 0
        doel.write_text(uit, encoding="utf-8")
        return 0
    alle, in_views = data_objecten(nieuwste_archi())
    if args.opdracht == "skelet":
        print(skelet(model, alle, in_views) or "Elk data-object van de views heeft een begrip.")
        return 0
    d = dekking(model, alle, in_views)
    for m in d.meldingen:
        print(f"melding {m}")
    for f in d.fouten:
        print(f"FOUT {f}")
    print(f"{len(d.fouten)} fouten, {len(d.meldingen)} meldingen")
    return 1 if d.fouten else 0


if __name__ == "__main__":
    sys.exit(main())
