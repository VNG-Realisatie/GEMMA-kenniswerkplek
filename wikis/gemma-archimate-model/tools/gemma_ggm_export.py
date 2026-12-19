"""Export van het GEMMA-GGM-model: GGM 3.0.0 als Archi-bestand, via de gedeelde export-skill.

De werkwijze en de besluiten staan in het plan `plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md` (blok 4); het waarom in
ARCHITECTURE.md §6.5. Deze adapter schrijft de JSON voor `~/ai/skills/archimate/archimate-export` (conventie versie 2) en
roept de generator aan. Twee bestanden, beide met het voorvoegsel `wiki-gemma-ggm`:

- `export/gemma-ggm.archimate` voor het GEMMA-GGM-model: elke GGM-entiteit als data-object, elk BO als
  bedrijfsobject met een realisatie vanuit zijn data-object, alle GGM-relaties, de BO-relaties (`gemma_ggm.Afleiding`),
  de groepen (Iv3, beleidsdomein, diagram) en hun aggregaties;
- `export/gemma-ggm-bedrijfsobjecten.archimate` voor het GEMMA-model: de BO-kant daarvan.

Wat al in het doelmodel staat, behoudt zijn Archi-id (`adoptId`): het object is voortaan van de export, de import
vervangt dus al zijn eigenschappen en de adapter schrijft ze opnieuw: `Object ID` en de eigen tekst van GEMMA nemen we
over uit het doelmodel, de rest komt uit het GGM en de registers. Een object dat nergens bestaat krijgt een willekeurig
id (`id-` + 32 hex), dat in beide bestanden van één run gelijk is; na de import vindt de volgende export het terug via de
GGM-guid. De export maakt nooit een `Object ID` (besluit 7); dat doet de redacteur met `setObjectID.ajs`.

Gebruik (vanuit de wikimap):
    uv run python tools/gemma_ggm_export.py --target <GEMMA-GGM.archimate> [--target-gemma <GEMMA.archimate>]
                                            [--concept] [--check]
    --target        een actuele kopie van het GEMMA-GGM-model als `.archimate` (de bron van de id's en de eigenschappen)
    --target-gemma  een actuele kopie van het GEMMA-model, voor de mappen en de controle van het tweede bestand
                    (zonder: het GEMMA-GGM-model)
    --concept       exportdatum `draft`, naar `.work/export/`; de sync weigert het
    --check         alleen de JSON maken en door de generator laten controleren
De generator staat standaard in `~/ai/skills/archimate/archimate-export`; `ARCHIMATE_EXPORT_SKILL` wijst een andere map aan.
Een `.archimate` van alleen de AMEFF van het GEMMA-GGM-model maakt Archi met `--xmlexchange.import <xml> --saveModel
<archimate>`; de mappen krijgen dan eigen id's, dus dat is alleen goed voor een proef.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import uuid
import xml.etree.ElementTree as ET
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import gam_gemeen  # noqa: E402
import gemma_ggm as gg  # noqa: E402
from llmwiki.modellen.xmi import schoon_tekst  # noqa: E402

WIKI_ROOT = gam_gemeen.WIKI_ROOT
TOOL = "tools/gemma_ggm_export.py"
PREFIX = "wiki-gemma-ggm"
NAMESPACE = "https://github.com/VNG-Realisatie/GEMMA-kenniswerkplek/wikis/gemma-archimate-model/gemma-ggm"
CONVENTIE = "2"
EXPORT_GGM = Path("export") / "gemma-ggm.archimate"
EXPORT_GEMMA = Path("export") / "gemma-ggm-bedrijfsobjecten.archimate"
RAPPORT = Path("export") / "rapport-gemma-ggm.md"
WERK = Path(".work") / "export"
SKILL_STANDAARD = Path.home() / "ai" / "skills" / "archimate" / "archimate-export"
XSI = "{http://www.w3.org/2001/XMLSchema-instance}type"
GEMMA_URL = "https://gemmaonline.nl/index.php/GEMMA/id-"
LET_OP = '"GGM-" properties worden beheerd in het GGM informatiemodel'

# De mappen zoals het huidige GEMMA-GGM-model ze heeft en script 5 ze leest (besluit 6).
SYNC = ("_Sync GEMMA en project", "GGM")
WORTEL = "Beleidsdomeinen ingedeeld in Iv3"  # de groep boven de Iv3-groepen in het huidige model ("Hierarchie van de beleidsdomeinen")
MAPPEN = {
    "wortel": ("other", SYNC),
    "bo": ("business", (*SYNC, "Bedrijfsobjecten")),
    "do": ("application", ("Data-objecten (GGM)",)),
    "iv3": ("other", (*SYNC, "Taakvelden Iv3")),
    "bd": ("other", (*SYNC, "Beleidsdomeinen")),
    "bd-leeg": ("other", (*SYNC, "Beleidsdomeinen leeg")),
    "diagram": ("other", (*SYNC, "Diagrammen")),
    "rel-do": ("relations", ("Data-objecten (GGM)",)),
    "rel-realisatie": ("relations", ("Data-object realiseert bedrijfsobject",)),
    "rel-bo": ("relations", (*SYNC, "Bedrijfsobjecten")),
    "rel-bo-afgeleid": ("relations", (*SYNC, "Bedrijfsobjecten afgeleid")),
    "rel-bd-do": ("relations", ("Beleidsdomeinen (GGM)",)),
    "rel-bd-bo": ("relations", (*SYNC, "Beleidsdomeinen")),
    "rel-iv3": ("relations", (*SYNC, "GGM iv3 hierarchie")),
    "rel-diagram-do": ("relations", ("Diagrammen (GGM)",)),
    "rel-diagram-bo": ("relations", (*SYNC, "Diagrammen")),
}
# Diagrammen die geen groep worden (plan, Indeling): technisch, of een detaildiagram van één object (naam in hoofdletters).
TECHNISCHE_DIAGRAMPACKAGES = {"Diagrammen intern gebruik", "Tekenwijze", "GML3"}
TECHNISCHE_DIAGRAMMEN = {"Catalogus RSGB", "Catalogus RGBZ", "Tekenwijze"}
OUDE_EIGEN = ("Toelichting", "Synoniemen", "Bron")  # de eigen tekst van GEMMA naast de GGM-versie
OUDE_GROEP = ("GEMMA type", "GEMMA sortering", "layout direction BO", "layout direction DO", "GEMMA-GGM status")


# --- Het doelmodel (alleen lezen) ---


@dataclass
class Obj:
    id: str
    type: str          # Archi-type zonder voorvoegsel en zonder "Relationship": BusinessObject, Association, ...
    relatie: bool
    naam: str
    doc: str
    props: dict[str, str]
    top: str           # type van de bovenste map
    map: tuple         # namen van de mappen onder de bovenste
    bron: str = ""
    doel: str = ""


class Doel:
    """Een `.archimate`: objecten per id, en de mappen op naam. Zoekt objecten op GGM-guid en relaties op uiteinden."""

    def __init__(self, pad: Path | None = None, root: ET.Element | None = None):
        root = root if root is not None else ET.parse(pad).getroot()
        self.objecten: dict[str, Obj] = {}
        self.mappen: dict[tuple, str] = {}     # (bovenste map, namen) → map-id
        self.map_namen: dict[str, tuple] = {}  # map-id → (bovenste map, namen)
        for top in root.findall("folder"):
            self._loop(top, top.get("type"), ())
        self.guids: dict[tuple, list[str]] = defaultdict(list)  # (type, GUID) → ids
        self.eind: dict[tuple, list[str]] = defaultdict(list)   # (type, bron, doel) → ids
        for o in self.objecten.values():
            guid = o.props.get("GGM-guid") or o.props.get("GGM-guid-imported")
            if guid and not o.relatie:
                self.guids[(o.type, gg.guid_uit_archi(guid))].append(o.id)
            if o.relatie:
                self.eind[(o.type, o.bron, o.doel)].append(o.id)

    def _loop(self, map_: ET.Element, top: str, namen: tuple) -> None:
        for kind in map_:
            if kind.tag == "folder":
                nieuw = (*namen, kind.get("name"))
                self.mappen.setdefault((top, nieuw), kind.get("id"))
                self.map_namen[kind.get("id")] = (top, nieuw)
                self._loop(kind, top, nieuw)
            elif kind.tag == "element":
                soort = kind.get(XSI, "").removeprefix("archimate:")
                relatie = soort.endswith("Relationship")
                doc = kind.find("documentation")
                self.objecten[kind.get("id")] = Obj(
                    kind.get("id"), soort.removesuffix("Relationship"), relatie, kind.get("name", ""),
                    (doc.text or "") if doc is not None else "",
                    {p.get("key"): p.get("value") for p in kind.findall("property")}, top, namen,
                    kind.get("source", ""), kind.get("target", ""))

    def map_id(self, top: str, namen: tuple) -> str | None:
        return self.mappen.get((top, namen))

    def kandidaten(self, soort: str, guid: str) -> list[str]:
        """De objecten van dit type met deze GGM-guid, in het formaat van het GGM (`EAID_…`) of van Archi (`{…}`)."""
        sleutel = gg.guid_uit_archi(guid) if guid.startswith("{") else guid.upper()
        return self.guids.get((soort, sleutel), [])

    def relaties(self, soort: str, bron: str, doel: str) -> list[str]:
        return self.eind.get((soort, bron, doel), [])


class Uitgifte:
    """Id's voor één run: een bestaand id van het doelmodel (één keer vergeven), anders een willekeurig id dat voor
    dezelfde sleutel in beide bestanden gelijk is."""

    def __init__(self, nieuw=None):
        self.nieuw = nieuw or (lambda: "id-" + uuid.uuid4().hex)
        self.per_sleutel: dict[str, str] = {}
        self.gebruikt: set[str] = set()
        self.willekeurig: set[str] = set()  # de sleutels die een willekeurig id kregen

    def geef(self, sleutel: str, kandidaten=()) -> str:
        if sleutel in self.per_sleutel:
            return self.per_sleutel[sleutel]
        for k in kandidaten:
            if k and k not in self.gebruikt:
                self.gebruikt.add(k)
                self.per_sleutel[sleutel] = k
                return k
        self.per_sleutel[sleutel] = self.nieuw()
        self.willekeurig.add(sleutel)
        return self.per_sleutel[sleutel]

    def willekeurige_ids(self) -> set[str]:
        return {self.per_sleutel[k] for k in self.willekeurig}


# --- Gegevens uit de wiki ---


@dataclass
class Gegevens:
    ggm: gg.Ggm
    markering: dict
    groepen: dict
    register: dict
    release: str                       # bron-id van de GGM-release
    wiki_paginas: dict[str, str] = field(default_factory=dict)  # wiki-element-id → pad relatief aan de wikimap
    af: gg.Afleiding | None = None

    def __post_init__(self):
        self.af = self.af or gg.Afleiding(self.ggm, self.markering, self.register)

    @property
    def entiteiten(self) -> dict:
        return self.markering.get("entiteiten") or {}

    @property
    def versie(self) -> str:
        m = re.search(r"ggm-(\d+(?:-\d+)*)$", self.release)
        return m.group(1).replace("-", ".") if m else self.release


def laad(wiki_root: Path = WIKI_ROOT) -> Gegevens:
    ggm = gg.laad_ggm(wiki_root)
    markering, register = gg.lees(wiki_root / gg.MARKERING), gg.lees(wiki_root / gg.RELATIES)
    paginas = {}
    for pad in (wiki_root / "elementpaginas").rglob("*.md"):
        paginas.setdefault(pad.stem, pad.relative_to(wiki_root).as_posix())
    return Gegevens(ggm, markering, gg.lees(wiki_root / gg.GROEPEN), register,
                    gam_gemeen.wiki_yaml(wiki_root)["ggm"]["bron"], paginas)


# --- Opbouw ---


def archimate_relatie(uml: str, r: dict | None = None) -> tuple[str, bool]:
    """(ArchiMate-type, bron en doel omdraaien) voor een GGM-relatie: het UML-type gaat naar het ArchiMate-type.

    Generalization wordt Specialization; Aggregation composite wordt Composition en shared Aggregation, met het geheel
    (`geheel` in `r`) als bron. Een aggregatie zonder geheel, Usage en Abstraction hebben geen ArchiMate-tegenhanger
    tussen twee passieve elementen en worden Association; `GGM-uml-type` houdt het type.
    """
    if uml == "Generalization":
        return "Specialization", False
    if uml == "Aggregation" and r and r.get("geheel") in ("source", "target"):
        return ("Composition" if r.get("aggregatie") == "composite" else "Aggregation"), r["geheel"] == "target"
    return "Association", False


def guid_pakket(pid: str) -> str:
    return gg.guid_naar_archi(pid.replace("EAPK_", "EAID_"))


def technisch_diagram(ggm: gg.Ggm, d: dict) -> bool:
    namen = {p["name"] for p in ggm.keten(d.get("package_id"))}
    naam = d["name"]
    return bool(namen & TECHNISCHE_DIAGRAMPACKAGES) or naam in TECHNISCHE_DIAGRAMMEN or \
        (naam.upper() == naam and any(c.isalpha() for c in naam))


class Bouwer:
    """Maakt de elementen, relaties en mappen van beide bestanden uit de gegevens en het doelmodel."""

    def __init__(self, gegevens: Gegevens, doel: Doel, uitgifte: Uitgifte):
        self.g, self.doel, self.uitgifte = gegevens, doel, uitgifte
        self.ggm, self.af = gegevens.ggm, gegevens.af
        self.ent = gegevens.entiteiten
        self.bos = sorted(self.af.bos, key=lambda x: (self.ggm.entities[x]["name"], x))
        self.elementen: list[dict] = []
        self.relaties: list[dict] = []
        self.sleutel_id: dict[str, str] = {}   # sleutel → id in de export
        self.waarschuwingen: list[str] = []
        self.oud_bo: dict[str, Obj] = {}       # BO-guid → het BO in het doelmodel dat zijn id geeft
        self.teksten: dict[str, dict] = {}     # BO-guid → wat verandert aan naam en definitie

    # -- hulp --

    def versie(self) -> str:
        return self.g.versie

    def naam_bo(self, guid: str) -> str:
        return self.ent[guid].get("bo_naam") or self.ggm.entities[guid]["name"]

    def definitie_ggm(self, guid: str) -> str:
        return schoon_tekst(self.ggm.entities[guid].get("documentation", ""))

    def definitie_bo(self, guid: str) -> str:
        return " ".join((self.ent[guid].get("bo_definitie") or self.definitie_ggm(guid)).split())

    def eigen(self, o: Obj | None) -> dict[str, str]:
        """`Object ID` en de eigen tekst van GEMMA uit het doelmodel; de export maakt zelf nooit een Object ID."""
        if not o:
            return {}
        uit = {k: o.props[k] for k in ("Object ID", *OUDE_EIGEN) if o.props.get(k)}
        return uit

    def ggm_velden(self, e: dict, eigen: dict) -> dict[str, str]:
        """Toelichting, synoniemen en bron: de GGM-versie, en de eigen versie van GEMMA (anders gelijk aan het GGM)."""
        tags = e.get("tags") or {}
        ggm = {"Toelichting": tags.get("Toelichting", ""), "Synoniemen": tags.get("Synoniemen", ""),
               "Bron": tags.get("Herkomst", "") or tags.get("Herkomst definitie", "")}
        uit = {}
        for veld, waarde in ggm.items():
            waarde = waarde.strip()
            if waarde:
                uit[f"GGM-{veld.lower()}"] = waarde
            if eigen.get(veld) or waarde:
                uit[veld] = eigen.get(veld) or waarde
        return uit

    def alternatief(self, namen: dict[str, str]) -> dict[str, str]:
        """`Alternate name` (naam en beleidsdomein) voor wie een naam deelt met een ander object van hetzelfde type."""
        tel = defaultdict(int)
        for n in namen.values():
            tel[n] += 1
        uit = {}
        for guid, n in namen.items():
            domein = self.ggm.beleidsdomein(self.ggm.entities[guid])
            if tel[n] > 1 and domein:
                uit[guid] = f"{n} ({domein})"
        return uit

    def specialisaties(self, guid: str) -> str:
        """De namen van de klassen onder een BO die geen BO zijn (GGM-specialisaties), zoals het oude model."""
        gevonden, stapel, gezien = set(), list(self.ggm.kinderen[guid]), {guid}
        while stapel:
            k = stapel.pop()
            if k in gezien or k not in self.ggm.entities:
                continue
            gezien.add(k)
            if k in self.af.bos:
                continue
            if self.ggm.entities[k]["uml_type"] == "Class":
                gevonden.add(self.ggm.entities[k]["name"])
            stapel.extend(self.ggm.kinderen[k])
        return ", ".join(sorted(gevonden, key=str.casefold))

    def map_sleutel(self, soort: str) -> str:
        return f"map/{soort}"

    def element(self, **kw) -> dict:
        kw["properties"] = {k: v for k, v in kw.get("properties", {}).items() if v}
        kw["plainProperties"] = {k: v for k, v in kw.get("plainProperties", {}).items() if v}
        self.elementen.append(kw)
        return kw

    def relatie(self, soort: str, key: str, bron: str, doel: str, naam: str, scope: set, uml: str,
                doc: str = "", plain=None, props=None, map_: str = "rel-do", guid: str | None = None) -> None:
        bron_id, doel_id = self.sleutel_id[bron], self.sleutel_id[doel]

        def rang(i: str) -> int:  # dezelfde GGM-guid gaat voor dezelfde naam, en die voor de rest
            o = self.doel.objecten[i]
            if guid and gg.guid_uit_archi(o.props.get("GGM-guid") or o.props.get("GGM-guid-imported") or "") == guid.upper():
                return 0
            return 1 if o.naam == naam else 2

        rid = self.uitgifte.geef(key, sorted(self.doel.relaties(soort, bron_id, doel_id), key=rang))
        oud = self.doel.objecten.get(rid)
        eigen = {"Object ID": oud.props["Object ID"]} if oud and oud.props.get("Object ID") else {}
        self.relaties.append({
            "key": key, "type": soort, "source": bron, "target": doel, "name": naam, "documentation": doc,
            "adoptId": rid, "folder": map_, "scope": sorted(scope),
            "plainProperties": {k: v for k, v in {**eigen, "GGM-uml-type": uml, **(plain or {})}.items() if v},
            "properties": {k: v for k, v in (props or {}).items() if v}})

    # -- objecten --

    def maak_dataobjecten(self) -> None:
        namen = {g: e["name"] for g, e in self.ggm.entities.items()}
        alt = self.alternatief(namen)
        for guid in sorted(self.ggm.entities, key=lambda x: (self.ggm.entities[x]["name"], x)):
            e = self.ggm.entities[guid]
            m = self.ent.get(guid, {})
            sleutel = f"do/{guid}"
            oud = self.doel.objecten.get(next(iter(self.doel.kandidaten("DataObject", guid)), ""))
            eigen = self.eigen(oud)
            self.sleutel_id[sleutel] = self.uitgifte.geef(sleutel, self.doel.kandidaten("DataObject", guid))
            bo = m.get("bo") == "ja"
            plain = {
                "Object ID": eigen.get("Object ID"), "GGM-guid": gg.guid_naar_archi(guid), "GGM-uml-type": e["uml_type"],
                "GGM-stereotype": e.get("stereotype"), "GGM-release": self.versie(),
                "ArchiMate-type": "Business object" if bo else "Data object", "Alternate name": alt.get(guid),
                **self.ggm_velden(e, {k: v for k, v in eigen.items() if k in OUDE_EIGEN})}
            self.element(key=sleutel, type="DataObject", name=e["name"] or f"(zonder naam {guid})",
                         documentation=self.definitie_ggm(guid), adoptId=self.sleutel_id[sleutel], folder="do",
                         scope=["ggm"], plainProperties=plain,
                         properties={"markering grond": m.get("grond")})

    def maak_bedrijfsobjecten(self) -> None:
        bo_namen = {g: self.naam_bo(g) for g in self.bos}
        alt = self.alternatief_bo(bo_namen)
        # Eerst het eigen oude BO, dan pas het oude BO dat een BO overneemt (`neemt_over_van`): een BO dat zelf een oud
        # BO is, houdt zijn eigen id.
        for guid in self.bos:
            sleutel = f"bo/{guid}"
            self.sleutel_id[sleutel] = self.uitgifte.geef(sleutel, self.doel.kandidaten("BusinessObject", guid)) \
                if self.doel.kandidaten("BusinessObject", guid) else ""
        for guid in self.bos:
            sleutel, over = f"bo/{guid}", self.ent[guid].get("neemt_over_van")
            if not self.sleutel_id[sleutel]:
                self.sleutel_id[sleutel] = self.uitgifte.geef(sleutel, self.doel.kandidaten("BusinessObject", over) if over else [])
        for guid in self.bos:
            e, m = self.ggm.entities[guid], self.ent[guid]
            sleutel = f"bo/{guid}"
            oud = self.doel.objecten.get(self.sleutel_id[sleutel])
            if oud:
                self.oud_bo[guid] = oud
            eigen = self.eigen(oud)
            naam, definitie = self.naam_bo(guid), self.definitie_bo(guid)
            ggm_naam, ggm_def = e["name"], self.definitie_ggm(guid)
            objectid = eigen.get("Object ID")
            tekst_uit = m.get("tekst_uit", "ggm")
            wiki_id = (m.get("bronnen") or {}).get("wiki")
            plain = {
                "Object ID": objectid, "GGM-guid": gg.guid_naar_archi(guid), "GGM-uml-type": e["uml_type"],
                "GGM-stereotype": e.get("stereotype"), "GGM-release": self.versie(),
                "GGM-naam": ggm_naam if naam != ggm_naam else None,
                "GGM-definitie": ggm_def if definitie != " ".join(ggm_def.split()) else None,
                **self.ggm_velden(e, {k: v for k, v in eigen.items() if k in OUDE_EIGEN}),
                "GEMMA URL": f"{GEMMA_URL}{objectid}" if objectid else None, "Alternate name": alt.get(guid),
                "GEMMA type": "Bedrijfsobject", "GGM-specialisaties": self.specialisaties(guid), "Let op": LET_OP,
                "GGM-herkomst": self.ggm.packages.get(e.get("package_id"), {}).get("name")}
            self.element(key=sleutel, type="BusinessObject", name=naam, documentation=definitie,
                         adoptId=self.sleutel_id[sleutel], folder="bo", scope=["ggm", "gemma"], plainProperties=plain,
                         properties={"tekst uit": tekst_uit, "pagina": self.g.wiki_paginas.get(wiki_id or "")})
            if oud and (oud.naam != naam or " ".join(oud.doc.split()) != definitie):
                self.teksten[guid] = {"naam_oud": oud.naam, "naam": naam, "definitie_gewijzigd":
                                      " ".join(oud.doc.split()) != definitie}
            self.relatie("Realization", f"realisatie/{guid}", f"do/{guid}", sleutel, "realiseert bedrijfsobject",
                         {"ggm"}, "", map_="rel-realisatie")

    def alternatief_bo(self, namen: dict[str, str]) -> dict[str, str]:
        return self.alternatief(namen)

    # -- relaties --

    def maak_ggm_relaties(self) -> None:
        for rid, r in sorted(self.ggm.relations.items()):
            s, t = f"do/{r['source_id']}", f"do/{r['target_id']}"
            if s not in self.sleutel_id or t not in self.sleutel_id:
                continue
            soort, om = archimate_relatie(r["uml_type"], r)
            if om:
                s, t = t, s
            self.relatie(soort, f"rel-do/{rid}", s, t, r.get("name", ""), {"ggm"},
                         r["uml_type"], doc=schoon_tekst(r.get("documentation", "")),
                         plain={"GGM-guid": gg.guid_naar_archi(rid)}, map_="rel-do", guid=rid)

    def maak_bo_relaties(self) -> None:
        for d in self.af.relaties():
            rechtstreeks = d["herkomst"] == "rechtstreeks"
            sleutel = f"bo-rel/{d['bron']}/{d['doel']}/{d['uml_type']}/{d['naam']}/{d['relatie']}"
            soort, om = archimate_relatie(d["uml_type"], self.ggm.relations.get(d["relatie"]))
            bron, doel = (d["doel"], d["bron"]) if om else (d["bron"], d["doel"])
            self.relatie(soort, sleutel, f"bo/{bron}", f"bo/{doel}", d["naam"],
                         {"ggm", "gemma"}, d["uml_type"],
                         plain={"GGM-guid": gg.guid_naar_archi(d["relatie"]) if rechtstreeks else None,
                                "Let op": LET_OP if rechtstreeks else None},
                         props={"herkomst": d["herkomst"],
                                "vervangt": None if rechtstreeks else gg.guid_naar_archi(d["relatie"])},
                         map_="rel-bo" if rechtstreeks else "rel-bo-afgeleid", guid=d["relatie"])

    # -- groepen en aggregaties --

    def maak_groepen(self) -> None:
        pakketten = (self.g.groepen.get("packages") or {})
        self.groep_van_pakket: dict[str, str] = {}
        leden = defaultdict(set)  # pakket → BO's in dat pakket
        for guid in self.bos:
            d = self.ggm.domeinen(self.ggm.entities[guid].get("package_id"))
            if d:
                leden[d[-1]["id"]].add(guid)
        heeft_bo = {pid: bool(leden[pid]) for pid in pakketten}
        self.diagrammen = self.kies_diagrammen()
        for did, d in self.diagrammen.items():
            if any(s in self.af.bos for s in d["subjects"]):
                heeft_bo[d["domein"]] = True
        for pid in sorted(pakketten, key=lambda x: -len(self.ggm.keten(x))):  # diepste eerst: een kind vult zijn ouder
            if heeft_bo[pid] and pakketten[pid].get("ouder"):
                heeft_bo[pakketten[pid]["ouder"]] = True
        self.heeft_bo = heeft_bo
        for pid, p in pakketten.items():
            self.maak_groep(pid, p, "iv3" if p["niveau"] == "iv3" else "bd" if heeft_bo[pid] else "bd-leeg")
        for did, d in self.diagrammen.items():
            self.maak_diagramgroep(did, d)
        self.maak_wortel(pakketten)
        for pid, p in pakketten.items():
            if p.get("ouder") in pakketten:
                self.groep_relatie(f"iv3/{p['ouder']}/{pid}", f"groep/{p['ouder']}", f"groep/{pid}", "rel-iv3",
                                   {"ggm", "gemma"} if heeft_bo[pid] else {"ggm"})
        for guid, e in self.ggm.entities.items():
            d = self.ggm.domeinen(e.get("package_id"))
            if not d or d[-1]["id"] not in pakketten:
                self.zonder_domein.append(guid)
                continue
            pid = d[-1]["id"]
            self.groep_relatie(f"bd-do/{pid}/{guid}", f"groep/{pid}", f"do/{guid}", "rel-bd-do", {"ggm"})
            if guid in self.af.bos:
                self.groep_relatie(f"bd-bo/{pid}/{guid}", f"groep/{pid}", f"bo/{guid}", "rel-bd-bo", {"ggm", "gemma"})
        for did, d in self.diagrammen.items():
            self.groep_relatie(f"bd-diagram/{d['domein']}/{did}", f"groep/{d['domein']}", f"groep/{did}", "rel-iv3",
                               {"ggm", "gemma"} if self.diagram_toont_bo(d) else {"ggm"})
            for s in d["subjects"]:
                self.groep_relatie(f"diagram-do/{did}/{s}", f"groep/{did}", f"do/{s}", "rel-diagram-do", {"ggm"})
                if s in self.af.bos:
                    self.groep_relatie(f"diagram-bo/{did}/{s}", f"groep/{did}", f"bo/{s}", "rel-diagram-bo",
                                       {"ggm", "gemma"})

    def maak_wortel(self, pakketten: dict) -> None:
        """De groep *Beleidsdomeinen ingedeeld in Iv3* boven de Iv3-groepen, als het doelmodel haar heeft: ze houdt haar id en beschrijving."""
        oud = next((o for o in self.doel.objecten.values() if o.type == "Grouping" and o.naam == WORTEL
                    and (o.top, o.map) == ("other", SYNC)), None)
        if not oud:
            return
        sleutel = "groep/wortel"
        self.sleutel_id[sleutel] = self.uitgifte.geef(sleutel, [oud.id])
        self.element(key=sleutel, type="Grouping", name=oud.naam, documentation=oud.doc, adoptId=oud.id, folder="wortel",
                     scope=["ggm", "gemma"], plainProperties={k: v for k, v in oud.props.items()
                                                              if k == "Object ID" or not k.startswith(PREFIX + " ")
                                                              and k not in ("GGM-datum-tijd-export", "Latest Sync Date")},
                     properties={})
        for pid, p in pakketten.items():
            if p["niveau"] == "iv3":
                self.groep_relatie(f"wortel/{pid}", sleutel, f"groep/{pid}", "rel-iv3", {"ggm", "gemma"})

    def diagram_toont_bo(self, d: dict) -> bool:
        return any(s in self.af.bos for s in d["subjects"])

    def kies_diagrammen(self) -> dict[str, dict]:
        uit = {}
        pakketten = self.g.groepen.get("packages") or {}
        for did, d in sorted(self.ggm.diagrams.items()):
            if technisch_diagram(self.ggm, d):
                continue
            domeinen = self.ggm.domeinen(d.get("package_id"))
            subjects = [s for s in d["subjects"] if s in self.ggm.entities]
            if not domeinen or domeinen[-1]["id"] not in pakketten or not subjects:
                continue
            uit[did] = {"naam": d["name"], "domein": domeinen[-1]["id"], "subjects": subjects}
        return uit

    def groep_eigenschappen(self, oud: Obj | None, soort: str, pid: str, naam: str) -> dict:
        eigen = {k: oud.props[k] for k in OUDE_GROEP if oud and oud.props.get(k)}
        if soort == "bd" or soort == "bd-leeg":
            eigen.setdefault("GEMMA type", "Beleidsdomein")
        if soort == "iv3" and "GEMMA sortering" not in eigen:
            nummer = re.match(r"(\d+)", naam)
            if nummer:  # het huidige model sorteert met letters: 0 = a, ..., 10 = k, 99 = l
                n = int(nummer.group(1))
                eigen["GEMMA sortering"] = "l" if n == 99 else chr(ord("a") + n)
        return eigen

    def maak_groep(self, pid: str, p: dict, soort: str) -> None:
        sleutel = f"groep/{pid}"
        kandidaten = []
        if p.get("oud"):
            if p["oud"] in self.doel.objecten:
                kandidaten.append(p["oud"])
            else:
                self.waarschuwingen.append(f"groep {p['naam']}: de oude groep {p['oud']} staat niet in het doelmodel")
        kandidaten += self.doel.kandidaten("Grouping", guid_pakket(pid))
        self.sleutel_id[sleutel] = self.uitgifte.geef(sleutel, kandidaten)
        oud = self.doel.objecten.get(self.sleutel_id[sleutel])
        plain = {"Object ID": (oud.props.get("Object ID") if oud else None), "GGM-type": "Iv3" if soort == "iv3" else "Beleidsdomein",
                 "GGM-guid": guid_pakket(pid), **self.groep_eigenschappen(oud, soort, pid, p["naam"])}
        # een voortgezette groep houdt haar schrijfwijze (besluit redacteur 2026-12-19: "9 Interne organisatie")
        naam = oud.naam if oud and oud.naam.casefold() == p["naam"].casefold() else p["naam"]
        self.element(key=sleutel, type="Grouping", name=naam, documentation=(p.get("beschrijving") or (oud.doc if oud else "")),
                     adoptId=self.sleutel_id[sleutel], folder=soort, scope=["ggm", "gemma"] if self.heeft_bo.get(pid) else ["ggm"],
                     plainProperties=plain, properties={})

    def maak_diagramgroep(self, did: str, d: dict) -> None:
        sleutel = f"groep/{did}"
        self.sleutel_id[sleutel] = self.uitgifte.geef(sleutel, self.doel.kandidaten("Grouping", guid_pakket(did)))
        oud = self.doel.objecten.get(self.sleutel_id[sleutel])
        plain = {"Object ID": (oud.props.get("Object ID") if oud else None), "GGM-type": "Diagram",
                 "GGM-guid": gg.guid_naar_archi(did)}
        self.element(key=sleutel, type="Grouping", name=d["naam"], documentation="", adoptId=self.sleutel_id[sleutel],
                     folder="diagram", scope=["ggm", "gemma"] if self.diagram_toont_bo(d) else ["ggm"],
                     plainProperties=plain, properties={})

    def groep_relatie(self, key: str, bron: str, doel: str, map_: str, scope: set) -> None:
        self.relatie("Aggregation", key, bron, doel, "", scope, "", map_=map_)

    def bouw(self) -> None:
        self.zonder_domein = []
        self.maak_dataobjecten()
        self.maak_bedrijfsobjecten()
        self.maak_ggm_relaties()
        self.maak_bo_relaties()
        self.maak_groepen()


# --- JSON voor de generator ---


def mappen_json(gebruikt: set[str], doel: Doel, uitgifte: Uitgifte) -> tuple[list[dict], dict[str, str]]:
    """De eigen mappen van één bestand: bovenste map, tussenmappen en de mappen die elementen en relaties gebruiken,
    met het id van de map in het doelmodel als die daar bestaat (anders een eigen id: dan ontstaat er een dubbele map)."""
    uit, sleutels = [], {}
    for soort in sorted(gebruikt):
        top, namen = MAPPEN[soort]
        ouder = top
        for i in range(len(namen)):
            sleutel = f"{top}/" + "/".join(namen[: i + 1])
            if sleutel not in sleutels:
                bestaand = doel.map_id(top, namen[: i + 1])
                sleutels[sleutel] = bestaand or uitgifte.geef(f"map/{sleutel}")
                uit.append({"key": sleutel, "name": namen[i], "parent": ouder, "adoptId": sleutels[sleutel]})
            ouder = sleutel
        sleutels[f"soort/{soort}"] = ouder
    return uit, sleutels


def export_json(b: Bouwer, scope: str, doel: Doel, uitgifte: Uitgifte, naam: str, doel_kant: str) -> dict:
    elementen = [e for e in b.elementen if scope in e["scope"]]
    relaties = [r for r in b.relaties if scope in r["scope"]]
    sleutels = {e["key"] for e in elementen}
    relaties = [r for r in relaties if r["source"] in sleutels and r["target"] in sleutels]
    gebruikt = {e["folder"] for e in elementen} | {r["folder"] for r in relaties}
    mappen, map_sleutel = mappen_json(gebruikt, doel, uitgifte)

    def schoon(x: dict, kind: str) -> dict:
        uit = {k: v for k, v in x.items() if k not in ("scope", "folder")}
        uit["folder"] = map_sleutel[f"soort/{x['folder']}"]
        for leeg in ("documentation", "name", "plainProperties", "properties"):
            if leeg in uit and not uit[leeg]:
                del uit[leeg]
        return uit

    return {
        "convention": CONVENTIE, "prefix": PREFIX, "namespace": NAMESPACE,
        "model": {"name": naam, "purpose": f"GGM {b.versie()} als bedrijfsobjecten en data-objecten, uit de wiki "
                                           f"gemma-archimate-model ({doel_kant}).",
                  "properties": {"GGM-release": b.versie()}},
        "folders": mappen, "elements": [schoon(e, "element") for e in elementen],
        "relations": [schoon(r, "relation") for r in relaties]}


# --- Rapport ---


def rapport(b: Bouwer, doel: Doel, jsons: dict[str, dict]) -> str:
    g, ggm = b.g, b.ggm
    gebruikt = set(b.uitgifte.gebruikt)
    eigen_mappen = {i for s in jsons.values() for i in (f["adoptId"] for f in s["folders"])}
    in_mappen = [o for o in doel.objecten.values()
                 if o.type != "DiagramModel" and (o.top, o.map) != (o.top, ()) and
                 any(doel.mappen.get((o.top, o.map[: i + 1])) in eigen_mappen for i in range(len(o.map)))]
    niet = [o for o in in_mappen if o.id not in gebruikt]
    oud_bo_weg = [o for o in niet if o.type == "BusinessObject"]
    oud_do_weg = [o for o in niet if o.type == "DataObject"]
    oud_groep_weg = [o for o in niet if o.type == "Grouping"]
    oud_rel_weg = [o for o in niet if o.relatie]
    views = [o for o in doel.objecten.values() if o.type.endswith("DiagramModel")]
    nieuw_bo = [x for x in b.bos if f"bo/{x}" in b.uitgifte.willekeurig]
    tel = lambda s, kind: sum(1 for x in jsons[s][kind])  # noqa: E731
    r = [f"# Rapport export GEMMA-GGM (GGM {b.versie()})", "",
         f"Gegenereerd door `{TOOL}`. Voorvoegsel `{PREFIX}`, conventie {CONVENTIE}.", "", "## Aantallen", "",
         "| | GEMMA-GGM-model | GEMMA-model |", "|---|---|---|",
         f"| Bedrijfsobjecten | {sum(e['type'] == 'BusinessObject' for e in jsons['ggm']['elements'])} | "
         f"{sum(e['type'] == 'BusinessObject' for e in jsons['gemma']['elements'])} |",
         f"| Data-objecten | {sum(e['type'] == 'DataObject' for e in jsons['ggm']['elements'])} | 0 |",
         f"| Groepen | {sum(e['type'] == 'Grouping' for e in jsons['ggm']['elements'])} | "
         f"{sum(e['type'] == 'Grouping' for e in jsons['gemma']['elements'])} |",
         f"| Relaties | {tel('ggm', 'relations')} | {tel('gemma', 'relations')} |", "",
         f"- Id's: {len(gebruikt)} van het doelmodel behouden, {len(b.uitgifte.willekeurig)} nieuw (willekeurig).",
         f"- Objecten zonder beleidsdomein (geen aggregatie vanuit een groep): {len(b.zonder_domein)}.",
         f"- Diagramgroepen: {len(b.diagrammen)} (van {len(ggm.diagrams)} diagrammen; weggelaten: technische diagrammen, "
         "detaildiagrammen van één object (naam in hoofdletters) en diagrammen zonder object of zonder beleidsdomein).",
         "", "## BO's waarvan de tekst verandert", ""]
    if b.teksten:
        r += ["| BO | Naam eerder | Definitie verandert |", "|---|---|---|"]
        r += [f"| {b.naam_bo(x)} | {t['naam_oud'] if t['naam_oud'] != t['naam'] else '(gelijk)'} | "
              f"{'ja' if t['definitie_gewijzigd'] else 'nee'} |" for x, t in sorted(b.teksten.items(), key=lambda kv: b.naam_bo(kv[0]))]
    else:
        r.append("Geen.")
    r += ["", f"## Nieuwe BO's ({len(nieuw_bo)})", ""]
    r += [f"- {b.naam_bo(x)} ({ggm.beleidsdomein(ggm.entities[x])})" for x in nieuw_bo] or ["Geen."]
    r += ["", f"## Eerder BO, nu geen BO ({len(oud_bo_weg)})", "",
          "Deze bedrijfsobjecten blijven in het doelmodel staan; de export neemt ze niet over. De redacteur ruimt ze één keer op.", ""]
    r += [f"- {o.naam}" for o in sorted(oud_bo_weg, key=lambda o: o.naam)] or ["Geen."]
    r += ["", "## Wat de eerste export niet overneemt (eenmalige opruiming door de redacteur)", "",
          f"- {len(oud_bo_weg)} bedrijfsobjecten (hierboven), {len(oud_do_weg)} data-objecten, {len(oud_groep_weg)} groepen en "
          f"{len(oud_rel_weg)} relaties in de mappen van de export.",
          f"- {len(views)} views in het doelmodel. De export maakt geen views; ze blijven staan tot het GEMMA-team besluit.",
          "- De groepen in de map *Beleidsdomeinen leeg* van het oude model: wat leeg blijft, staat nu in die map met de "
          "groepen zonder BO."]
    if oud_groep_weg:
        r += ["", "Groepen die vervallen:", ""] + [f"- {o.naam}" for o in sorted(oud_groep_weg, key=lambda o: o.naam)]
    if b.waarschuwingen:
        r += ["", "## Waarschuwingen", ""] + [f"- {w}" for w in b.waarschuwingen]
    nieuw_mappen = sorted({f"{f['name']} ({model})" for model, s in (("GEMMA-GGM", jsons["ggm"]), ("GEMMA", jsons["gemma"]))
                           for f in s["folders"] if f["adoptId"] in b.uitgifte.willekeurige_ids()})
    if nieuw_mappen:
        r += ["", "## Mappen zonder id in het doelmodel", "",
              "Deze mappen bestaan in het doelmodel niet onder dit pad. De import maakt ze nieuw; staan ze er al "
              "onder een ander pad, dan ontstaat een dubbele map.", ""]
        r += [f"- {n}" for n in nieuw_mappen]
    return "\n".join(r) + "\n"


# --- Genereren ---


def skill_map() -> Path:
    return Path(os.environ.get("ARCHIMATE_EXPORT_SKILL") or SKILL_STANDAARD)


def maak_json(wiki_root: Path, doel: Doel, doel_gemma: Doel | None = None, uitgifte: Uitgifte | None = None) -> tuple[Bouwer, dict]:
    uitgifte = uitgifte or Uitgifte()
    g = laad(wiki_root)
    b = Bouwer(g, doel, uitgifte)
    b.bouw()
    gemma = doel_gemma or doel
    jsons = {"ggm": export_json(b, "ggm", doel, uitgifte, "GEMMA GGM", "GEMMA-GGM-model"),
             "gemma": export_json(b, "gemma", gemma, uitgifte, "GEMMA", "GEMMA-model")}
    return b, jsons


def genereer(wiki_root: Path, doel_pad: Path, gemma_pad: Path | None, concept: bool, alleen_check: bool) -> int:
    doel = Doel(doel_pad)
    doel_gemma = Doel(gemma_pad) if gemma_pad else None
    meldingen = gg.check(wiki_root, export=True)
    if meldingen:
        print("De registers zijn niet klaar voor de export:\n" + "\n".join(meldingen), file=sys.stderr)
        return 1
    b, jsons = maak_json(wiki_root, doel, doel_gemma)
    skill = skill_map() / "scripts" / "archimate_export.py"
    if not skill.exists():
        print(f"De generator ontbreekt: {skill}. Zet ARCHIMATE_EXPORT_SKILL op de map van de skill archimate-export.",
              file=sys.stderr)
        return 1
    (wiki_root / WERK).mkdir(parents=True, exist_ok=True)
    uitvoer = {"ggm": (EXPORT_GGM, doel_pad), "gemma": (EXPORT_GEMMA, gemma_pad or doel_pad)}
    for naam, data in jsons.items():
        invoer = wiki_root / WERK / f"gemma-ggm-{naam}.json"
        invoer.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        pad = wiki_root / (WERK / f"{uitvoer[naam][0].stem}-concept.archimate" if concept else uitvoer[naam][0])
        pad.parent.mkdir(parents=True, exist_ok=True)
        cmd = [sys.executable, str(skill), str(invoer), "--target", str(uitvoer[naam][1])]
        cmd += ["--check"] if alleen_check else ["-o", str(pad)] + (["--draft"] if concept else [])
        print(f"== {naam}: {len(data['elements'])} elementen, {len(data['relations'])} relaties")
        run = subprocess.run(cmd, capture_output=True, text=True)
        print(run.stdout.strip())
        if run.returncode != 0:
            print(run.stderr.strip()[:6000], file=sys.stderr)
            return run.returncode
    if not alleen_check:
        pad = wiki_root / (WERK / "rapport-gemma-ggm.md" if concept else RAPPORT)
        pad.write_text(rapport(b, doel, jsons), encoding="utf-8", newline="\n")
        print(f"Rapport: {pad}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Export van het GEMMA-GGM-model (zie docstring).")
    p.add_argument("--target", type=Path, required=True, help="kopie van het GEMMA-GGM-model (.archimate)")
    p.add_argument("--target-gemma", type=Path, help="kopie van het GEMMA-model (.archimate), voor het tweede bestand")
    p.add_argument("--concept", action="store_true", help="exportdatum draft, naar .work/export/")
    p.add_argument("--check", action="store_true", help="alleen controleren, niets schrijven in export/")
    a = p.parse_args(argv)
    return genereer(WIKI_ROOT, a.target, a.target_gemma, a.concept, a.check)


if __name__ == "__main__":
    sys.exit(main())
