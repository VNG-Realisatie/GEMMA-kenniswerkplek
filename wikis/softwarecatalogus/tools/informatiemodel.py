"""GIV-Gemeenten van de wiki softwarecatalogus: de YAML in `werkwijze/informatiemodel/` is de bron; de pagina's `giv-gemeenten.md`, `afbeelding-op-het-giv.md`, `eisen-aan-het-logisch-model.md` en `ux-teksten.md` en de platen in `platen/` worden eruit gegenereerd.

Opdrachten:
  render   schrijf de pagina's en platen (met --controleer: alleen vergelijken, exitcode 1 bij verschil); doet hetzelfde voor de testdatabase (`tools/testdatabase.py`), die de ids van het model gebruikt
  dekking  controleer of elk `archi`-id nog bestaat in het Archi-model (nieuwste momentopname in bronnen/modellen/)

Gebruik: uv run python wikis/softwarecatalogus/tools/informatiemodel.py <opdracht>
"""

from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import textwrap
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

import yaml

_bpmn = importlib.util.spec_from_file_location("sc_bpmn_svg", Path(__file__).with_name("bpmn_svg.py"))
bpmn_svg = importlib.util.module_from_spec(_bpmn)
_bpmn.loader.exec_module(bpmn_svg)
# Functiegebied → (vulling, rand); de platen gebruiken dezelfde kleuren als de processen, plus een domein dat geen functiegebied is.
KLEUREN = {**bpmn_svg.KLEUREN, "Documentatie": ("#f3dcef", "#9b3b8a")}

WIKI_ROOT = Path(__file__).resolve().parents[1]
YAML_DIR = "werkwijze/informatiemodel"
PAGINA_DIR = "specificaties/informatiemodel en begrippen"
PAGINA = f"{PAGINA_DIR}/giv-gemeenten.md"
GIV_PAGINA = f"{PAGINA_DIR}/afbeelding-op-het-giv.md"
AANVULLINGEN = f"{PAGINA_DIR}/eisen-aan-het-logisch-model.md"
UX_TEKSTEN = "specificaties/eisen/ux-teksten.md"
PLATEN_DIR = f"{PAGINA_DIR}/platen"
OVERZICHT = "overzicht"
PRAATPLAAT = "praatplaat"
REGELBREEDTE = 40  # tekens per regel in het notitievak van een regel op een plaat
# Een sectie met `pagina: aanvullingen` in pagina.yaml bevat gegevens zonder tegenhanger in het GIV-Gemeenten; zij staat op de pagina Eisen aan het logisch model.
OP_AANVULLINGEN = "aanvullingen"
SOORTEN = {"entiteit", "specialisatie", "relatie", "gegeven", "waardenlijst", "waarde", "regel"}
# Soorten die een plek in de structuur hebben: een relatie loopt ertussen, een specialisatie hoort bij een ervan, een regel hoort bij een ervan.
OBJECTEN = {"entiteit", "specialisatie"}
MARKERING = "<!-- Gegenereerd uit werkwijze/informatiemodel/*.yaml met tools/informatiemodel.py render; niet met de hand bewerken. -->"
# Soorten die een eigen kop met attributentabel krijgen; relaties, regels en waardenlijsten staan per sectie of per object in een eigen tabel.
OBJECTSOORTEN = ("entiteit", "specialisatie", "gegeven")
ATTRIBUUTKOLOMMEN = ("Attribuut", "Definitie en regels", "Type en kardinaliteit", "Bron")
RELATIEKOLOMMEN = ("Relatie", "Definitie", "Bron")
REGELKOLOMMEN = ("Regel", "Definitie", "Bron")
WAARDENLIJSTKOLOMMEN = ("Waardenlijst en waarden", "Definitie", "Beheer", "Bron")
GIVKOLOMMEN = ("Element", "GIV")
AANVULLINGKOLOMMEN = ("Element", "Aanvulling")
WIJZIGINGKOLOMMEN = ("Datum", "Wijziging", "Reden")
UX_KOLOMMEN = ("Veld", "Invoer", "Tekst")
UX_WAARDEKOLOMMEN = ("Waarde", "Aanvullende uitleg")
# Het veld `ui` van een element: de tekst die de catalogus de gebruiker toont (UX, Formulieren en invoer: Teksten); `terug_label` en `terug_uitleg` alleen bij een relatie met uiteinden.
UI_SLEUTELS = {"label", "terug_label", "uitleg", "terug_uitleg", "toelichting", "verplicht"}
# `ui.verplicht` bij een attribuut of relatie: de voorwaarde waaronder een veld dat volgens de kardinaliteit leeg mag zijn, toch verplicht is (`bij open source`); de voorwaarde zelf staat in een regel van het model of een eis. Alleen in de richting van de relatie.
# `ui.verborgen: true` bij een relatie die de catalogus zelf invult: zij is in geen van beide richtingen een veld.
# `ui.keuzes` van een generalisatie: per naam van een keuze (soort organisatie) de teksten van het keuzeveld, zonder terug_label; met `verplicht: true` is het veld verplicht, ook als de keuze niet volledig is (de uitzondering staat in een regel van het model); met `samen_met: <attribuut-id>` is de keuze één veld met de waardenlijst van dat attribuut, dat zelf geen veld meer is.
UI_KEUZE_SLEUTELS = UI_SLEUTELS - {"terug_label", "terug_uitleg", "verplicht"}
# Wie een waardenlijst beheert: vast (werking in de eisen; wijzigen is een nieuwe stand van het model), de functioneel beheerder in de catalogus, of de GEMMA.
BEHEER = {"vast", "functioneel beheerder", "GEMMA"}
REGELNUMMER = re.compile(r"R[1-9][0-9]*")
TYPEN = {"tekst", "getal", "bedrag", "datum", "ja/nee", "URL", "e-mailadres", "telefoonnummer", "document", "waardenlijst", "open"}
# Hoe de specialisaties van één keuze zich verhouden: een instantie is van één ervan, of van meer.
INDELINGEN = {"disjunct", "overlappend"}
# Het veld `giv`: het GIV-element, `ontbreekt` in het GIV, of een bewuste `afwijking` met de reden.
GIV_SLEUTELS = {"element", "ontbreekt", "afwijking"}
EINDEN = ("van", "naar", "kardinaliteit_van", "kardinaliteit_naar")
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

    def per_id(self) -> dict[str, dict]:
        return {b["id"]: b for b in self.begrippen()}

    def soorten(self) -> dict[str, str]:
        return {b["id"]: b["soort"] for b in self.begrippen()}

    def op_aanvullingen(self, kop: dict) -> bool:
        return kop.get("pagina") == OP_AANVULLINGEN

    def domein(self) -> dict[str, dict]:
        """Per begrip-id de sectie (kop uit pagina.yaml) waarin het staat."""
        return {b["id"]: kop for kop, inhoud in self.secties if inhoud for b in inhoud.get("begrippen", [])}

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


def gegevenselementen(model: Model):
    """(naam voor de lezer, element): elk begrip en elk attribuut, voor de velden `giv` en `vastlegging`. Een relatie met uiteinden heet naar haar zin (`Aanbieder is eigenaar van Software`), omdat dezelfde naam bij meer relaties kan horen."""
    namen = model.per_id()
    for b in model.begrippen():
        if b["soort"] == "relatie" and b.get("van") in namen and b.get("naar") in namen:  # een onjuist uiteinde meldt controleer_begrippen
            yield f"{namen[b['van']]['naam']} {b['naam'].lower()} {namen[b['naar']]['naam']}", b
        else:
            yield b["naam"], b
    for eigenaar, attributen in model.attribuutgroepen():
        for a in attributen:
            yield f"{eigenaar['naam'] if eigenaar else 'Alle objecten'}: {attribuutnaam(a)}", a


def controleer_giv(naam: str, giv) -> list[str]:
    if not isinstance(giv, dict) or not giv or set(giv) - GIV_SLEUTELS:
        return [f"{naam}: giv is een tabel met element, ontbreekt en/of afwijking"]
    fouten = []
    for sleutel in ("element", "afwijking"):
        if sleutel in giv and not (isinstance(giv[sleutel], str) and giv[sleutel].strip()):
            fouten.append(f"{naam}: giv.{sleutel} is leeg")
    if "ontbreekt" in giv and (giv["ontbreekt"] is not True or len(giv) > 1):
        fouten.append(f"{naam}: giv.ontbreekt is true en staat alleen")
    return fouten


def relatieklasse_object(r: dict, ids: dict[str, str]) -> str | None:
    """De entiteit die de relatieklasse van een relatie is (UML: een associatieklasse die zelf relaties heeft, zoals Koppeling), of None. Een relatieklasse die alleen een naam is, hoort bij de attributen van de relatie zelf."""
    k = r.get("relatieklasse")
    return k if isinstance(k, str) and ids.get(k) == "entiteit" else None


def controleer_begrippen(model: Model, ids: dict[str, str]) -> list[str]:
    """Specialisatie met generalisatie, relatie met uiteinden, regel bij een object, ArchiMate- en GEMMA-type."""
    fouten: list[str] = []
    groepen: dict[tuple[str, str], tuple] = {}
    nummers: set[str] = set()
    for b in model.begrippen():
        naam, soort = b["naam"], b.get("soort")
        if "van" in b:
            if soort == "waarde":
                if ids.get(b["van"]) != "waardenlijst":
                    fouten.append(f"{naam}: 'van' ({b['van']}) is geen waardenlijst")
            elif soort in ("specialisatie", "relatie"):
                if ids.get(b["van"]) not in OBJECTEN:
                    fouten.append(f"{naam}: 'van' ({b['van']}) is geen entiteit of specialisatie")
            else:
                fouten.append(f"{naam}: 'van' hoort alleen bij een waarde, specialisatie of relatie")
        if soort == "specialisatie" and "van" in b:
            if not b.get("keuze"):
                fouten.append(f"{naam}: veld keuze ontbreekt (de naam van de generalisatie)")
            if b.get("indeling") not in INDELINGEN:
                fouten.append(f"{naam}: indeling is {' of '.join(sorted(INDELINGEN))}, niet {b.get('indeling')!r}")
            if not isinstance(b.get("volledig", False), bool):
                fouten.append(f"{naam}: volledig is true of false")
            eigenschappen = (b.get("indeling"), b.get("volledig", False))
            if groepen.setdefault((b["van"], b.get("keuze")), eigenschappen) != eigenschappen:
                fouten.append(f"{naam}: indeling of volledig wijkt af van de andere specialisaties van keuze {b.get('keuze')!r}")
        else:
            for veld in ("keuze", "indeling", "volledig"):
                if veld in b:
                    fouten.append(f"{naam}: veld {veld} hoort bij een specialisatie met 'van'")
        if soort == "relatie":
            aanwezig = [v for v in EINDEN if v in b]
            if aanwezig:
                fouten += [f"{naam}: veld {v} ontbreekt (een relatie heeft twee uiteinden)" for v in EINDEN if v not in b]
                if "naar" in b and ids.get(b["naar"]) not in OBJECTEN:
                    fouten.append(f"{naam}: 'naar' ({b['naar']}) is geen entiteit of specialisatie")
                fouten += [f"{naam}: onbekende {v} {b[v]!r}" for v in EINDEN[2:] if v in b and not KARDINALITEIT.match(str(b[v]))]
            elif "terugnaam" in b:
                fouten.append(f"{naam}: terugnaam hoort bij een relatie met uiteinden")
            if "relatieklasse" in b and not relatieklasse_object(b, ids) and not (b.get("attributen") and isinstance(b["relatieklasse"], str) and b["relatieklasse"].strip()):
                fouten.append(f"{naam}: relatieklasse is de id van een entiteit (zonder attributen bij de relatie), of een naam bij een relatie met attributen")
            if relatieklasse_object(b, ids) and ("van" not in b or b.get("attributen")):
                fouten.append(f"{naam}: een entiteit als relatieklasse hoort bij een relatie met uiteinden en zonder eigen attributen")
        else:
            fouten += [f"{naam}: veld {v} hoort bij een relatie" for v in (*EINDEN[1:], "terugnaam", "relatieklasse") if v in b]
        if soort == "regel":
            if not b.get("nummer"):
                fouten.append(f"{naam}: veld nummer ontbreekt")
            elif not REGELNUMMER.fullmatch(str(b["nummer"])):
                fouten.append(f"{naam}: nummer is R met een getal, niet {b['nummer']!r}")
            elif b["nummer"] in nummers:
                fouten.append(f"{naam}: nummer {b['nummer']} komt twee keer voor")
            nummers.add(b.get("nummer"))
            if ids.get(b.get("bij")) not in OBJECTEN:
                fouten.append(f"{naam}: 'bij' ({b.get('bij')}) is geen entiteit of specialisatie")
        else:
            fouten += [f"{naam}: veld {v} hoort bij een regel" for v in ("nummer", "bij") if v in b]
        soorten = [v for v in ("archimate_type", "gemma_type") if v in b]
        if soorten and (soort not in OBJECTEN or len(soorten) < 2):
            fouten.append(f"{naam}: archimate_type en gemma_type horen samen bij een entiteit of specialisatie")
    return fouten


def controleer_ui(naam: str, e: dict) -> list[str]:
    """Het veld `ui`: bekende sleutels, niet-lege tekst op één regel, een label dat afwijkt van de naam en geen dubbele punt eindigt, een toelichting zonder link."""
    ui = dict(e["ui"]) if isinstance(e["ui"], dict) else e["ui"]
    keuzes = ui.pop("keuzes", None) if isinstance(ui, dict) else None
    if isinstance(ui, dict) and "verborgen" in ui:
        if ui != {"verborgen": True} or keuzes is not None or not (e.get("soort") == "relatie" and "van" in e):
            return [f"{naam}: ui.verborgen is true, zonder andere teksten, en hoort bij een relatie met uiteinden"]
        return []
    if not isinstance(ui, dict) or not (ui or keuzes) or set(ui) - UI_SLEUTELS:
        return [f"{naam}: ui is een tabel met {', '.join(sorted(UI_SLEUTELS | {'keuzes'}))}"]
    fouten = []
    if keuzes is not None:
        if not isinstance(keuzes, dict) or not keuzes:
            fouten.append(f"{naam}: ui.keuzes is een tabel per keuze")
        else:
            for keuze, teksten in keuzes.items():
                teksten = dict(teksten) if isinstance(teksten, dict) else teksten
                samen_met = teksten.pop("samen_met", None) if isinstance(teksten, dict) else None
                if samen_met is not None and not any(a["id"] == samen_met and a["type"] == "waardenlijst" for a in e.get("attributen", [])):
                    fouten.append(f"{naam}: ui.keuzes.{keuze}.samen_met noemt {samen_met!r}, geen attribuut met een waardenlijst")
                if isinstance(teksten, dict) and teksten.pop("verplicht", True) is not True:
                    fouten.append(f"{naam}: ui.keuzes.{keuze}.verplicht is true, of staat er niet")
                if samen_met is not None and teksten == {}:
                    continue
                if not isinstance(teksten, dict) or not teksten or set(teksten) - UI_KEUZE_SLEUTELS:
                    fouten.append(f"{naam}: ui.keuzes.{keuze} is een tabel met {', '.join(sorted(UI_KEUZE_SLEUTELS))}")
                else:
                    fouten += controleer_ui(f"{naam}, keuze {keuze}", {"ui": teksten, "naam": keuze})
    if e.get("soort") == "regel":
        fouten.append(f"{naam}: een regel heeft geen ui")
    if e.get("soort") == "waarde" and "label" in ui:
        fouten.append(f"{naam}: een waarde heeft geen ui.label; een andere naam is een andere waarde in het model")
    for s in ("terug_label", "terug_uitleg"):
        if s in ui and not (e.get("soort") == "relatie" and "van" in e):
            fouten.append(f"{naam}: ui.{s} hoort bij een relatie met uiteinden")
    if "verplicht" in ui and verplicht_tekst(e.get("kardinaliteit", e.get("kardinaliteit_naar"))) != "nee":
        fouten.append(f"{naam}: ui.verplicht hoort bij een attribuut of relatie die volgens de kardinaliteit leeg mag zijn")
    for sleutel, tekst in ui.items():
        if not (isinstance(tekst, str) and tekst.strip()) or "\n" in tekst.strip():
            fouten.append(f"{naam}: ui.{sleutel} is tekst op één regel")
    if ui.get("label") == e.get("naam"):
        fouten.append(f"{naam}: ui.label is gelijk aan de naam; laat het weg")
    if ui.get("terug_label") and ui["terug_label"] == e.get("terugnaam"):
        fouten.append(f"{naam}: ui.terug_label is gelijk aan de terugnaam; laat het weg")
    fouten += [f"{naam}: ui.{s} eindigt op een dubbele punt" for s in ("label", "terug_label") if str(ui.get(s, "")).rstrip().endswith(":")]
    if "](" in str(ui.get("toelichting", "")) or "http" in str(ui.get("toelichting", "")):
        fouten.append(f"{naam}: ui.toelichting bevat geen link (UX, Formulieren en invoer: Teksten)")
    return fouten


def controleer_keuzes(model: Model) -> list[str]:
    """Een keuze in ui.keuzes bestaat: een specialisatie van dit object heeft haar als keuze."""
    fouten = []
    keuzes = {(b["van"], b["keuze"]) for b in model.begrippen() if b["soort"] == "specialisatie" and b.get("van") and b.get("keuze")}
    for b in model.begrippen():
        k = b.get("ui", {}).get("keuzes") if isinstance(b.get("ui"), dict) else None
        if isinstance(k, dict):
            fouten += [f"{b['naam']}: ui.keuzes noemt {keuze!r}, geen keuze van zijn specialisaties" for keuze in k if (b["id"], keuze) not in keuzes]
    return fouten


def controleer_model(model: Model) -> list[str]:
    """Structuur van de YAML: unieke id's, bekende soorten, verwijzingen naar bestaande elementen, lege cellen verboden."""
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
    fouten += controleer_begrippen(model, ids)
    fouten += controleer_keuzes(model)
    fouten += [f"sectie {kop['kop']}: pagina is {OP_AANVULLINGEN!r} of ontbreekt, niet {kop['pagina']!r}" for kop, _ in model.secties if "pagina" in kop and not model.op_aanvullingen(kop)]
    fouten += controleer_praatplaat(model, ids)
    fouten += [f"sectie {kop['kop']}: onbekend functiegebied {kop['functiegebied']!r}; kies uit KLEUREN in bpmn_svg.py" for kop, _ in model.secties if "functiegebied" in kop and kop["functiegebied"] not in KLEUREN]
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
    for naam, element in gegevenselementen(model):
        if "giv" in element:
            fouten += controleer_giv(naam, element["giv"])
        if "vastlegging" in element and not (isinstance(element["vastlegging"], str) and element["vastlegging"].strip()):
            fouten.append(f"{naam}: vastlegging is leeg")
        if "ui" in element:
            fouten += controleer_ui(naam, element)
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


def regelvolgorde(r: dict) -> int:
    """Regels op volgorde van hun getal: R2 vóór R10."""
    return int(r["nummer"][1:])


def regeltabel(model: Model, b: dict) -> list[str]:
    regels = [r for r in model.begrippen() if r["soort"] == "regel" and r["bij"] == b["id"]]
    if not regels:
        return []
    rijen = [(f"{r['nummer']}: {r['naam']}", met_andere_termen(r["definitie"], r), r["bron"]) for r in sorted(regels, key=regelvolgorde)]
    return ["#### Regels", ""] + tabel(REGELKOLOMMEN, rijen)


def indeling_tekst(b: dict) -> str:
    return f"{b['indeling']}{' en volledig' if b.get('volledig') else ''}"


def objectblok(model: Model, b: dict) -> list[str]:
    """Kop, definitie, bron en andere termen van een entiteit, specialisatie of gegeven, met de attributen in een tabel en de regels eronder."""
    regels = [f"### {b['naam']}", "", f"*{b['soort'].capitalize()}.* {b['definitie']}", ""]
    if b.get("van"):
        regels += [f"Specialisatie van {model.per_id()[b['van']]['naam']} in de keuze *{b['keuze']}* ({indeling_tekst(b)}).", ""]
    regels += [f"Bron: {b['bron']}", ""]
    if b.get("andere_termen"):
        regels += [f"Andere termen: {b['andere_termen']}", ""]
    if b.get("attributen"):
        regels += attribuuttabel(model, b["attributen"])
    return regels + regeltabel(model, b)


def relatiedefinitie(model: Model, r: dict) -> str:
    """Een relatie met uiteinden leest als zin: `Aanbieder (1) is eigenaar van Software (0..*).`"""
    if "van" not in r:
        return r["definitie"]
    namen = model.per_id()
    zin = f"{namen[r['van']]['naam']} ({r['kardinaliteit_van']}) {r['naam'].lower()} {namen[r['naar']]['naam']} ({r['kardinaliteit_naar']})."
    if r.get("terugnaam"):
        zin += f" Terug: {namen[r['naar']]['naam']} {r['terugnaam'].lower()} {namen[r['van']]['naam']}."
    if klasse := relatieklasse_object(r, model.soorten()):
        zin += f" Relatieklasse: {namen[klasse]['naam']}."
    return f"{zin} {r['definitie']}"


def relatieblok(model: Model, kop: str, relaties: list[dict]) -> list[str]:
    regels = [f"### Relaties in {kop}", ""]
    regels += tabel(RELATIEKOLOMMEN, [(r["naam"], met_andere_termen(relatiedefinitie(model, r), r), r["bron"]) for r in alfabetisch(relaties)])
    for r in alfabetisch(relaties):
        if r.get("attributen"):
            regels += [f"#### Attributen van {r.get('relatieklasse', r['naam'])}", ""] + attribuuttabel(model, r["attributen"])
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


def plaatregel(model: Model, bestand: str | None, titel: str) -> list[str]:
    """De verwijzing naar de plaat, als er een plaat is."""
    return [f"![{titel}]({PLATEN_DIR.rsplit('/', 1)[1]}/{bestand}.svg)", ""] if plaat_dot(model, bestand) else []


def render(model: Model) -> str:
    p = model.pagina
    regels = ["---", "id: giv-gemeenten", "type: specificaties", f"bijgewerkt: {p['bijgewerkt']}", "---", "", MARKERING, "", f"# {p['titel']}", ""]
    for alinea in p["inleiding"]:
        regels += [alinea, ""]
    regels += plaatregel(model, PRAATPLAAT, "Praatplaat van het GIV-Gemeenten")
    for alinea in p.get("praatplaat", {}).get("tekst", []):
        regels += [alinea, ""]
    for kop, inhoud in model.secties:
        if model.op_aanvullingen(kop):
            continue
        regels += [f"## {kop['kop']}", ""]
        if inhoud is None:
            for alinea in p["waardenlijsten_tekst"]:
                regels += [alinea, ""]
            continue
        for alinea in inhoud.get("tekst", []):
            regels += [alinea, ""]
        regels += plaatregel(model, kop["bestand"], f"Plaat van {kop['kop']}")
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
    overzicht = plaatregel(model, OVERZICHT, "Overzicht van het GIV-Gemeenten")
    if overzicht:
        regels += ["## Overzicht van alle domeinen", ""]
        for alinea in p.get("overzicht_tekst", []):
            regels += [alinea, ""]
        regels += overzicht
    if p.get("wijzigingen"):
        regels += ["## Wijzigingen", ""]
        for alinea in p["wijzigingen"].get("tekst", []):
            regels += [alinea, ""]
        regels += tabel(WIJZIGINGKOLOMMEN, [(w["datum"], w["wijziging"], w["reden"]) for w in p["wijzigingen"]["rijen"]])
    if p.get("eis"):  # de PvE-eis die het GIV-Gemeenten uitwerkt, als Markdown
        regels += [f"## {p['eis']['kop']}", "", p["eis"]["tekst"].strip("\n"), ""]
    return "\n".join(regels).rstrip("\n") + "\n"


def giv_tekst(giv: dict) -> str:
    delen = []
    if "element" in giv:
        delen.append(f"`{giv['element']}`")
    if giv.get("ontbreekt"):
        delen.append("*ontbreekt in het GIV*")
    if "afwijking" in giv:
        delen.append(f"*bewuste afwijking:* {giv['afwijking']}")
    return " — ".join(delen)


def kop_van_pagina(id_: str, p: dict) -> list[str]:
    regels = ["---", f"id: {id_}", "type: specificaties", f"bijgewerkt: {p['bijgewerkt']}", "---", "", MARKERING, "", f"# {p['titel']}", ""]
    for alinea in p["inleiding"]:
        regels += [alinea, ""]
    return regels


def render_giv(model: Model) -> str:
    """De pagina Afbeelding op het GIV: per element het GIV-element, *ontbreekt* of een *bewuste afwijking*."""
    regels = kop_van_pagina("afbeelding-op-het-giv", model.pagina["giv_pagina"])
    elementen = sorted(gegevenselementen(model), key=lambda e: e[0].casefold())
    giv = [(naam, giv_tekst(e["giv"])) for naam, e in elementen if "giv" in e]
    if giv:
        regels += tabel(GIVKOLOMMEN, giv)
    return "\n".join(regels).rstrip("\n") + "\n"


def aanvulling(e: dict) -> str:
    """Het veld `vastlegging`, en bij een soort uit de referentiearchitectuur het paar waaraan de catalogus haar herkent."""
    delen = [f"ArchiMate-type `{e['archimate_type']}`, GEMMA type *{e['gemma_type']}*."] if "archimate_type" in e else []
    return " ".join(delen + ([e["vastlegging"]] if "vastlegging" in e else []))


def render_aanvullingen(model: Model) -> str:
    """De pagina Eisen aan het logisch model: per element wat de vastlegging nodig heeft, en de secties met `pagina: aanvullingen`."""
    regels = kop_van_pagina("eisen-aan-het-logisch-model", model.pagina["aanvullingen_pagina"])
    elementen = sorted(gegevenselementen(model), key=lambda e: e[0].casefold())
    rijen = [(naam, aanvulling(e)) for naam, e in elementen if "vastlegging" in e or "archimate_type" in e]
    if rijen:
        regels += ["## Aanvullingen per element", ""] + tabel(AANVULLINGKOLOMMEN, rijen)
    for kop, inhoud in model.secties:
        if model.op_aanvullingen(kop) and inhoud:
            regels += [f"## {kop['kop']}", ""]
            for alinea in inhoud.get("tekst", []):
                regels += [alinea, ""]
            if inhoud.get("attributen"):
                regels += attribuuttabel(model, inhoud["attributen"])
    return "\n".join(regels).rstrip("\n") + "\n"


# UX-teksten


def toonnaam(b: dict) -> str:
    """Wat de gebruiker ziet: het label, anders de naam."""
    return b.get("ui", {}).get("label", b["naam"])


def verplicht_tekst(kardinaliteit) -> str:
    k = str(kardinaliteit)
    return "ja" if k in ("1", "1..*") else "nee" if k in ("0..1", "0..*") else "nog niet beslist"


VERPLICHT_MARKERING = {"ja": "", "nee": " (niet verplicht)", "nog niet beslist": " (verplicht nog niet beslist)"}


def veldnaam(label: str | None, naam: str, verplicht: str = "ja", voorwaarde: str | None = None) -> str:
    """Het label, met "(niet verplicht)" zoals op het formulier, of met de voorwaarde waaronder het wel verplicht is; wijkt het af van de naam in het model, dan staat die naam erachter."""
    return f"{label or naam}{f' (verplicht {voorwaarde})' if voorwaarde else VERPLICHT_MARKERING[verplicht]}" + (f" *(model: {naam})*" if label else "")


def uxtekst(toelichting: str, uitleg: str) -> str:
    """Toelichting en aanvullende uitleg in één cel; de uitleg na *Uitleg:*."""
    return " ".join(t for t in (toelichting, f"*Uitleg:* {uitleg}" if uitleg else "") if t)


def invoer_tekst(model: Model, e: dict, kardinaliteit, doel: str | None = None) -> str:
    """De soort invoer zoals het model hem vraagt: het type, bij een waardenlijst of relatie de keuze, en `meer dan één` bij `*`."""
    if doel:
        soort = f"keuze uit {doel}"
    elif e["type"] == "waardenlijst":
        soort = f"keuze uit {model.per_id()[e['waardenlijst']]['naam']}"
    else:
        soort = e["type"]
    return soort + (" (meer dan één)" if str(kardinaliteit).endswith("*") else "")


def waardenverwijzing(model: Model, e: dict) -> str:
    """Bij een keuze uit een waardenlijst met uitleg per waarde: een link naar die waarden in de sectie Waarden, waar elke waarde een eigen regel heeft."""
    lijst = e.get("waardenlijst") if e.get("type") == "waardenlijst" else None
    if not lijst or not any(w.get("van") == lijst and w.get("ui", {}).get("uitleg") for w in model.begrippen() if w["soort"] == "waarde"):
        return ""
    naam = model.per_id()[lijst]["naam"]
    return f"*Uitleg per waarde:* [{naam}](#{naam.lower().replace(' ', '-')})"


def uxrij(model: Model, e: dict, naam: str, label: str | None, kardinaliteit, doel: str | None = None) -> tuple[str, ...]:
    ui = e.get("ui", {})
    return (veldnaam(label, naam, verplicht_tekst(kardinaliteit), ui.get("verplicht")), invoer_tekst(model, e, kardinaliteit, doel), " ".join(t for t in (uxtekst(ui.get("toelichting", ""), ui.get("uitleg", "")), waardenverwijzing(model, e)) if t))


def uxrijen(model: Model, b: dict) -> list[tuple[str, ...]]:
    """De velden van een object in de volgorde van de YAML: zijn attributen, de relaties vanaf het object en, met de terugnaam, de relaties ernaartoe."""
    namen = model.per_id()
    rijen = []
    specialisaties: dict[str, list[dict]] = {}
    for s in model.begrippen():
        if s["soort"] == "specialisatie" and s.get("van") == b["id"] and s.get("keuze"):
            specialisaties.setdefault(s["keuze"], []).append(s)
    attributen = {a["id"]: a for a in b.get("attributen", [])}
    for keuze, soorten in specialisaties.items():
        teksten = b.get("ui", {}).get("keuzes", {}).get(keuze, {})
        meer = soorten[0].get("indeling") == "overlappend"
        naam = keuze[:1].upper() + keuze[1:]
        veld = veldnaam(teksten.get("label"), naam, "ja" if soorten[0].get("volledig") or teksten.get("verplicht") else "nee")
        opties = [toonnaam(s) for s in soorten]
        samen = attributen.pop(teksten["samen_met"], None) if teksten.get("samen_met") else None
        if samen:
            veld += f" *(model: {naam} en {attribuutnaam(samen)})*"
            opties.insert(0, namen[samen["waardenlijst"]]["naam"])
        uitleg = "<br>".join([teksten.get("uitleg", "")] * bool(teksten.get("uitleg")) + [("<br>" if i == 0 and not teksten.get("uitleg") else "") + f"*{toonnaam(s)}:* {s['ui']['uitleg']}" for i, s in enumerate(x for x in soorten if x.get("ui", {}).get("uitleg"))])  # elke keuze op een eigen regel
        tekst = " ".join(x for x in (uxtekst(teksten.get("toelichting", ""), uitleg), waardenverwijzing(model, samen) if samen else "") if x)
        rijen.append((veld, f"keuze uit {', '.join(opties)}" + (" (meer dan één)" if meer else ""), tekst))
    rijen += [uxrij(model, a, attribuutnaam(a), a.get("ui", {}).get("label"), a["kardinaliteit"]) for a in attributen.values()]
    for r in model.begrippen():
        if r["soort"] != "relatie" or "van" not in r:
            continue
        heen = r.get("ui", {})
        if heen.get("verborgen"):
            continue
        if r["van"] == b["id"]:
            rij_ = (veldnaam(heen.get("label"), r["naam"], verplicht_tekst(r["kardinaliteit_naar"]), heen.get("verplicht")), f"keuze uit {toonnaam(namen[r['naar']])}" + (" (meer dan één)" if r["kardinaliteit_naar"].endswith("*") else ""), uxtekst(heen.get("toelichting", ""), heen.get("uitleg", "")))
            rijen.append(rij_)
            rijen += [uxrij(model, a, f"{r['naam']}: {a['naam']}", f"{heen.get('label', r['naam'])}: {toonnaam(a)}" if heen.get("label") or a.get("ui", {}).get("label") else None, a["kardinaliteit"]) for a in r.get("attributen", [])]
        if r["naar"] == b["id"] and (r.get("terugnaam") or r["van"] != r["naar"]):
            terug = r.get("terugnaam") or r["naam"]
            rijen.append((veldnaam(heen.get("terug_label"), terug, verplicht_tekst(r["kardinaliteit_van"])), f"keuze uit {toonnaam(namen[r['van']])}" + (" (meer dan één)" if str(r["kardinaliteit_van"]).endswith("*") else ""), uxtekst("", heen.get("terug_uitleg", heen.get("uitleg", "")))))  # de toelichting is een invulinstructie: alleen in de richting van de relatie; zonder terug_uitleg geldt de uitleg in beide richtingen
    return rijen


def render_ux(model: Model) -> str:
    """De pagina UX-teksten: per object de velden met label, toelichting en aanvullende uitleg, en de waarden met hun uitleg."""
    regels = kop_van_pagina("ux-teksten", model.pagina["ux_pagina"])
    for kop, inhoud in model.secties:
        if not inhoud or model.op_aanvullingen(kop):
            continue
        blokken = []
        for b in inhoud["begrippen"]:
            if b["soort"] in OBJECTSOORTEN and (rijen := uxrijen(model, b)):
                label = b.get("ui", {}).get("label")
                blokken += [f"### {veldnaam(label, b['naam'])}", ""]
                if (uitleg := b.get("ui", {}).get("uitleg")) and b["soort"] != "specialisatie":  # de uitleg van een specialisatie staat bij haar keuze
                    blokken += [uitleg, ""]
                blokken += tabel(UX_KOLOMMEN, rijen)
        if blokken:
            regels += [f"## {kop['kop']}", ""] + blokken
    waarden = {}
    for b in model.begrippen():
        if b["soort"] == "waarde":
            waarden.setdefault(b["van"], []).append(b)
    if waarden:
        regels += ["## Waarden", ""]
        namen = model.per_id()
        for lijst in sorted(waarden, key=lambda i: namen[i]["naam"].casefold()):
            regels += [f"### {namen[lijst]['naam']}", ""] + tabel(UX_WAARDEKOLOMMEN, [(w["naam"], w.get("ui", {}).get("uitleg", "")) for w in waarden[lijst]])
    return "\n".join(regels).rstrip("\n") + "\n"


# Platen


def getoond_eind(model: Model, eind: str, getoond: set[str]) -> str | None:
    """Het getoonde object voor een uiteinde: het uiteinde zelf, of de dichtstbijzijnde getoonde generalisatie."""
    namen = model.per_id()
    while eind and eind not in getoond:
        eind = namen[eind].get("van") if namen[eind]["soort"] == "specialisatie" else None
    return eind


def controleer_praatplaat(model: Model, ids: dict[str, str]) -> list[str]:
    """`praatplaat` in pagina.yaml: bestaande objecten, relaties met uiteinden, en elk uiteinde getoond of met een getoonde generalisatie."""
    pp = model.pagina.get("praatplaat")
    if not pp:
        return []
    fouten = [f"praatplaat: {i} is geen entiteit of specialisatie" for i in pp.get("objecten", []) if ids.get(i) not in OBJECTEN]
    namen = model.per_id()
    for i in pp.get("relaties", []):
        if ids.get(i) != "relatie" or "van" not in namen[i]:
            fouten.append(f"praatplaat: {i} is geen relatie met uiteinden")
            continue
        getoond = {o for o in pp.get("objecten", []) if ids.get(o) in OBJECTEN}
        fouten += [f"praatplaat: relatie {i} heeft uiteinde {namen[i][e]} zonder getoond object" for e in ("van", "naar") if getoond_eind(model, namen[i][e], getoond) is None]
    return fouten


def praatplaat_selectie(model: Model) -> tuple[list[dict], list[dict], list[dict]]:
    """De vaste selectie uit pagina.yaml; een relatie vanaf of naar een niet-getoonde specialisatie schuift door naar haar getoonde generalisatie, en een dubbele relatie valt weg."""
    pp, namen = model.pagina["praatplaat"], model.per_id()
    getoond = set(pp["objecten"])
    objecten = [namen[i] for i in pp["objecten"]]
    specialisaties = [b for b in objecten if b.get("van") in getoond]
    relaties, gezien = [], set()
    for i in pp["relaties"]:
        r = namen[i]
        van, naar = getoond_eind(model, r["van"], getoond), getoond_eind(model, r["naar"], getoond)
        if (van, r["naam"], naar) not in gezien:
            gezien.add((van, r["naam"], naar))
            relaties.append({**r, "van": van, "naar": naar})
    return relaties, specialisaties, objecten


def heeft_structuur(begrippen: list[dict]) -> bool:
    return any((b["soort"] in ("specialisatie", "relatie") and "van" in b) or b["soort"] == "regel" for b in begrippen)


def knoop(b: dict, met_attributen: bool, kop: dict) -> str:
    """Een objecttype als vak in de kleur van zijn domein: de naam, en onder een streep de attributen."""
    rijen = [f'<TR><TD><B>{html.escape(b["naam"])}</B></TD></TR>']
    if met_attributen and b.get("attributen"):
        rijen.append("<HR/>")
        rijen += [f'<TR><TD ALIGN="LEFT">{html.escape(attribuutnaam(a))}</TD></TR>' for a in alfabetisch(b["attributen"], attribuutnaam)]
    kleur = f', fillcolor="{KLEUREN[kop["functiegebied"]][0]}", color="{KLEUREN[kop["functiegebied"]][1]}"' if kop.get("functiegebied") else ""
    return f'"{b["id"]}" [label=<<TABLE BORDER="0" CELLBORDER="0" CELLSPACING="2">{"".join(rijen)}</TABLE>>{kleur}];'


def legenda(koppen: list[dict]) -> str:
    """Een vak met per getoond domein zijn kleur, zoals de legenda van de processen."""
    rijen = "".join(f'<TR><TD WIDTH="20" BGCOLOR="{KLEUREN[k["functiegebied"]][0]}" COLOR="{KLEUREN[k["functiegebied"]][1]}" BORDER="1"> </TD><TD ALIGN="LEFT">{html.escape(k["kop"])}</TD></TR>' for k in koppen)
    return f'"legenda" [shape=plaintext, style="", label=<<TABLE BORDER="0" CELLSPACING="4">{rijen}</TABLE>>];'


def overzicht_selectie(model: Model, relaties: list[dict], specialisaties: list[dict], objecten: list[dict]) -> tuple[list[dict], list[dict], list[dict]]:
    """Het overzicht toont de samenhang tussen de domeinen: een keuze (zoals deelname) alleen als een van haar specialisaties een relatie met een ander domein heeft, en dan met al haar specialisaties; een relatie alleen tussen getoonde objecten; en geen object zonder relatie of specialisatie."""
    domein = model.domein()
    over_grens = {e for r in relaties if domein[r["van"]] is not domein[r["naar"]] for e in (r["van"], r["naar"])}
    keuzes = {(b["van"], b["keuze"]) for b in specialisaties if b["id"] in over_grens}
    specialisaties = [b for b in specialisaties if (b["van"], b["keuze"]) in keuzes]
    zichtbaar = {b["id"] for b in objecten if "van" not in b} | {b["id"] for b in specialisaties}
    relaties = [r for r in relaties if r["van"] in zichtbaar and r["naar"] in zichtbaar]
    verbonden = {e for r in relaties for e in (r["van"], r["naar"])} | {e for b in specialisaties for e in (b["id"], b["van"])}
    return relaties, specialisaties, [b for b in objecten if b["id"] in verbonden]


def plaat_dot(model: Model, bestand: str | None) -> str | None:
    """De DOT-bron van de plaat van een domein (`bestand` van de sectie), van het overzicht zonder attributen (`OVERZICHT`) of van de praatplaat met de selectie uit pagina.yaml (`PRAATPLAAT`); `None` als er niets te tekenen valt: geen specialisatie met 'van', relatie met uiteinden of regel."""
    praatplaat = bestand == PRAATPLAAT
    if praatplaat and not model.pagina.get("praatplaat"):
        return None
    overzicht = bestand in (OVERZICHT, PRAATPLAAT)  # zonder attributen, terugnamen en regels
    begrippen = [b for kop, inhoud in model.secties if inhoud and (overzicht or kop["bestand"] == bestand) for b in inhoud.get("begrippen", [])]
    if not heeft_structuur(begrippen):
        return None
    namen = model.per_id()
    objecten = [b for b in begrippen if b["soort"] in OBJECTEN]
    eigen = {b["id"] for b in objecten}
    getoond = set(eigen)
    relaties = [b for b in begrippen if b["soort"] == "relatie" and "van" in b]
    specialisaties = [b for b in objecten if "van" in b]
    if praatplaat:
        relaties, specialisaties, objecten = praatplaat_selectie(model)
    elif overzicht:
        relaties, specialisaties, objecten = overzicht_selectie(model, relaties, specialisaties, objecten)
    soorten = model.soorten()
    for b in relaties + specialisaties:  # een uiteinde of relatieklasse in een ander domein staat erbij, zonder attributen
        for eind in (b["van"], b.get("naar"), relatieklasse_object(b, soorten)):
            if eind and eind not in getoond:
                objecten.append(namen[eind])
                getoond.add(eind)
    domein = model.domein()
    # Alleen vorm en kleur; de indeling laat de plaat aan Graphviz over.
    # Marges: de browser zet Helvetica breder dan Graphviz rekent, dus ruimte in elk vak (margin) en rond de plaat (pad).
    regels = ['digraph giv_gemeenten {', '  graph [pad="0.3"];',
              '  node [shape=box, style="rounded,filled", fillcolor=white, fontname="Helvetica", fontsize=11, margin="0.25,0.06"];', '  edge [fontname="Helvetica", fontsize=9, labeldistance=2.2, labelangle=30];']
    regels += [f"  {knoop(b, not overzicht and b['id'] in eigen, domein[b['id']])}" for b in objecten]
    koppen = [kop for kop, _ in model.secties if kop.get("functiegebied") and any(domein[b["id"]] is kop for b in objecten)]
    if len(koppen) > 1:
        regels.append(f"  {legenda(koppen)}")
    groepen: dict[tuple[str, str], list[dict]] = {}
    for b in specialisaties:
        groepen.setdefault((b["van"], b["keuze"]), []).append(b)
    for n, ((van, keuze), kinderen) in enumerate(sorted(groepen.items(), key=lambda g: (namen[g[0][0]]["naam"], g[0][1]))):
        tekst = f"{keuze}\\n{{{indeling_tekst(kinderen[0])}}}"
        regels.append(f'  "g{n}" [shape=plaintext, style="", label="{tekst}"];')
        # van algemeen naar specifiek, met de open pijl bij het algemene objecttype (UML)
        regels.append(f'  "{van}" -> "g{n}" [dir=back, arrowtail=empty];')
        regels += [f'  "g{n}" -> "{k["id"]}" [arrowhead=none];' for k in alfabetisch(kinderen)]
    for r in alfabetisch(relaties):
        naam = f"{r['naam']} / {r['terugnaam']}" if r.get("terugnaam") and not overzicht else r["naam"]  # het overzicht spaart breedte
        klasse_object = relatieklasse_object(r, soorten)
        if klasse_object or (r.get("attributen") and not overzicht):
            # relatieklasse (UML): de lijn loopt via een punt, waaraan het vak van de klasse met een stippellijn hangt;
            # een entiteit als relatieklasse staat al als vak op de plaat, een relatie met attributen krijgt een eigen vak
            punt = f'{r["id"]}--punt'
            van, naar = ("", "") if praatplaat else (f', taillabel="{r["kardinaliteit_van"]}"', f'headlabel="{r["kardinaliteit_naar"]}", ')
            regels.append(f'  "{punt}" [shape=point, width=0.05, label=""];')
            regels.append(f'  "{r["van"]}" -> "{punt}" [label="{naam}"{van}, arrowhead=none];')
            regels.append(f'  "{punt}" -> "{r["naar"]}" [{naar}arrowhead=vee];')
            if not klasse_object:
                klasse = {"id": r["id"], "naam": r.get("relatieklasse", r["naam"]), "attributen": r["attributen"]}
                regels.append(f"  {knoop(klasse, True, domein[r['id']])}")
            regels.append(f'  "{klasse_object or r["id"]}" -> "{punt}" [style=dashed, arrowhead=none];')
        elif praatplaat:  # een praatplaat zonder kardinaliteiten
            regels.append(f'  "{r["van"]}" -> "{r["naar"]}" [label="{naam}", arrowhead=vee];')
        else:
            regels.append(f'  "{r["van"]}" -> "{r["naar"]}" [label="{naam}", taillabel="{r["kardinaliteit_van"]}", headlabel="{r["kardinaliteit_naar"]}", arrowhead=vee];')
    if not overzicht:
        for r in sorted((b for b in begrippen if b["soort"] == "regel"), key=regelvolgorde):
            regels.append(f'  "{r["id"]}" [shape=note, style="", label="{regeltekst(r)}"];')
            regels.append(f'  "{r["id"]}" -> "{r["bij"]}" [style=dashed, arrowhead=none];')
    return "\n".join(regels + ["}"]) + "\n"


def regeltekst(r: dict) -> str:
    """Nummer en naam van een regel, links uitgelijnd en gewrapt, zodat een lange regel de plaat niet breed maakt."""
    return "".join(f"{regel}\\l" for regel in textwrap.wrap(f"{r['nummer']}: {r['naam']}", REGELBREEDTE))


def dot_naar_svg(dot: str) -> str:
    """Graphviz maakt de SVG; de commentaarregel met de versie valt weg, zodat de uitvoer op elke machine gelijk is."""
    if not shutil.which("dot"):
        raise SystemExit("Graphviz (dot) ontbreekt; installeer het om de platen te maken.")
    uit = subprocess.run(["dot", "-Tsvg"], input=dot, capture_output=True, text=True, check=True).stdout
    return re.sub(r"<!--.*?-->\n?", "", uit, flags=re.S)


def uitvoer(model: Model, svg: Callable[[str], str] = dot_naar_svg) -> dict[str, str]:
    """Alles wat `render` schrijft: pad (vanaf de wiki) → inhoud."""
    bestanden = {PAGINA: render(model), GIV_PAGINA: render_giv(model), AANVULLINGEN: render_aanvullingen(model), UX_TEKSTEN: render_ux(model)}
    for bestand in [PRAATPLAAT, OVERZICHT] + [kop["bestand"] for kop, inhoud in model.secties if inhoud]:
        dot = plaat_dot(model, bestand)
        if dot:
            bestanden[f"{PLATEN_DIR}/{bestand}.svg"] = svg(dot)
    return bestanden


def verschillen(root: Path, bestanden: dict[str, str]) -> list[str]:
    """Wat afwijkt van wat er op schijf staat, inclusief een plaat die niet meer bij de YAML hoort."""
    fouten = [f"{pad} wijkt af van de YAML; draai render." for pad, inhoud in bestanden.items() if not (root / pad).exists() or (root / pad).read_text(encoding="utf-8") != inhoud]
    oud = sorted(p.relative_to(root).as_posix() for p in (root / PLATEN_DIR).glob("*.svg")) if (root / PLATEN_DIR).is_dir() else []
    return fouten + [f"{pad} hoort niet bij de YAML; draai render." for pad in oud if pad not in bestanden]


def schrijf(root: Path, bestanden: dict[str, str]) -> None:
    for oud in (root / PLATEN_DIR).glob("*.svg") if (root / PLATEN_DIR).is_dir() else []:
        if oud.relative_to(root).as_posix() not in bestanden:
            oud.unlink()
    for pad, inhoud in bestanden.items():
        (root / pad).parent.mkdir(parents=True, exist_ok=True)
        (root / pad).write_text(inhoud, encoding="utf-8")


# Archi-id's


def nieuwste_archi(root: Path = WIKI_ROOT) -> Path:
    mappen = sorted((root / "bronnen" / "modellen").glob("softwarecatalogus-archi-*"))
    if not mappen:
        raise SystemExit("Geen Archi-momentopname in bronnen/modellen/.")
    return mappen[-1]


def archi_bekend(momentopname: Path) -> set[str]:
    """Alle id's van elementen en relaties in het Archi-model."""
    data = json.loads((momentopname / "softwarecatalogus.json").read_text(encoding="utf-8"))["data"]
    return set(data["elementen"]) | set(data["relaties"])


def archi_ids(b: dict) -> list[str]:
    a = b.get("archi")
    return [] if not a else [a] if isinstance(a, str) else list(a)


def dekking(model: Model, bekend: set[str]) -> list[str]:
    """Een `archi`-id dat niet meer in het Archi-model staat. Een element zonder `archi` is nieuw en hoort er niet in te staan."""
    return [f"{naam}: Archi-id {i} bestaat niet in het Archi-model" for naam, e in gegevenselementen(model) for i in archi_ids(e) if i not in bekend]


def _testdatabase():
    """tools/testdatabase.py; pas bij render geladen, omdat zij dit bestand zelf importeert."""
    spec = importlib.util.spec_from_file_location("sc_testdatabase", Path(__file__).with_name("testdatabase.py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses zoekt de module op
    spec.loader.exec_module(module)
    return module


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("opdracht", choices=["render", "dekking"])
    ap.add_argument("--controleer", action="store_true", help="render: alleen vergelijken met wat er staat")
    args = ap.parse_args(argv)
    model = laad()
    fouten = controleer_model(model)
    if args.opdracht == "dekking" and not fouten:
        fouten = dekking(model, archi_bekend(nieuwste_archi()))
    if args.opdracht == "render" and not fouten:
        bestanden = uitvoer(model)
        testdatabase = _testdatabase()
        td_bestanden, fouten = testdatabase.uitvoer(model)
        if args.controleer:
            fouten += verschillen(WIKI_ROOT, bestanden) + testdatabase.verschillen(WIKI_ROOT, td_bestanden)
        else:
            schrijf(WIKI_ROOT, bestanden)
            testdatabase.schrijf(WIKI_ROOT, td_bestanden)
    for f in fouten:
        print(f"FOUT {f}")
    return 1 if fouten else 0


if __name__ == "__main__":
    sys.exit(main())
