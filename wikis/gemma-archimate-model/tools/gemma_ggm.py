"""Het GEMMA-GGM-model: GGM-entiteiten markeren als bedrijfsobject, groepen koppelen en BO-relaties afleiden.

De werkwijze staat in het plan `plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md`. Drie registers in
`modellen/ggm/gemma-ggm/`, elk met een gegenereerde pagina ernaast:

- `markering.yaml`: per GGM-entiteit of zij een GEMMA-bedrijfsobject wordt (besluit 2 van het plan). Het script legt de
  drie bronnen naast elkaar (de oude markering in het GEMMA-GGM-model, de match vanuit deze wiki, de
  Bedrijfsarchitectuur-wiki), past het filter en de wiki-match toe en laat de rest open voor de validatie door de AI
  (`grond: oordeel`, met `type` bij geen BO); de oude markering en de Bedrijfsarchitectuur-wiki wegen daarin mee. Een
  besluit van de redacteur (`besluit:`) gaat voor alles. Per BO staan er ook naam en definitie (besluit 3): `tekst_uit`,
  met `bo_naam` en `bo_definitie` als ze afwijken van het GGM; de tekst van een wiki-element zet het script.
- `groepen.yaml`: per Domein-package van de release de groep in GEMMA-GGM; een oude groep met dezelfde naam wordt
  voortgezet (`oud:`), een andere koppeling legt de AI vast (`grond: oordeel`).
- `relatienamen.yaml`: per data-object dat geen BO is en een BO-buur heeft, het type uit besluit 1 dat zegt wat er met
  zijn relaties gebeurt (Overerving en Uiteinde het script; Opgaan, Schakel, Gedeeld en Twijfel de AI). `Afleiding`
  maakt daaruit alle BO-relaties, voor de pagina en de export.

Gebruik (vanuit de wikimap):
    uv run python tools/gemma_ggm.py markeer            # markering.yaml en markering.md bijwerken
    uv run python tools/gemma_ggm.py groepen            # groepen.yaml en groepen.md bijwerken
    uv run python tools/gemma_ggm.py afleiden           # relatienamen.yaml en relatienamen.md bijwerken
    uv run python tools/gemma_ggm.py open [--beleidsdomein X] [--imbor]   # werklijst voor de AI (YAML)
    uv run python tools/gemma_ggm.py check              # registers geldig; met --export ook: niets meer open
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

import gam_gemeen  # noqa: E402
from llmwiki import modellen, paths  # noqa: E402
from llmwiki.modellen.xmi import schoon_tekst  # noqa: E402

WIKI_ROOT = gam_gemeen.WIKI_ROOT
TOOL = "tools/gemma_ggm.py"
MAP = Path("modellen/ggm/gemma-ggm")
MARKERING, GROEPEN, RELATIES = MAP / "markering.yaml", MAP / "groepen.yaml", MAP / "relatienamen.yaml"
SCHEMA = {MARKERING: "gemma-ggm-markering", GROEPEN: "gemma-ggm-groepen", RELATIES: "gemma-ggm-relatienamen"}

# --- Het filter: GGM-entiteiten die nooit bedrijfsobject worden (plan, Filter) ---

TECHNISCHE_PACKAGES = {"Groepattribuutsoort", "Referentielijsten"}
IMBOR_PACKAGE = "Model IMBOR"
# De abstracte bovenlaag van IMBOR, met Constructie: diens subtypen zijn de hoofdgroepen.
IMBOR_BOVENLAAG = {"Object", "FysiekObject", "Geo-object", "ReëelObject", "Virtuele ruimte", "Constructie"}
ARCHIEF_PACKAGE = "archief"
FILTERTYPEN = {  # besluit 2, stap 2
    "Waardelijst": "enumeratie, geen object",
    "Techniek": "class zonder stereotype Objecttype, attribuutgroep, codetabel of extern",
    "Archiefkopie": "verouderde kopie in een package archief",
    "IMBOR-bovenlaag": "abstracte indeling van IMBOR, geen beheerobject",
    "IMBOR-subtype": "IMBOR onder het hoofdgroepniveau: staat in GGM-specialisaties van zijn hoofdgroep",
}
# Besluit 2: de typen voor geen BO, met het relatietype dat ze in besluit 1 als startpunt krijgen.
GEEN_BO_TYPEN = {
    "Variant": ("specialisatie, duplicaat, archiefkopie of kopie van één BO (`variant_van`)", "Variant"),
    "Deel": ("onderdeel, fase of regel van één BO", "Opgaan"),
    "Eigenschap": ("eigenschap, status of gegevensgroep", "Opgaan"),
    "Koppeling": ("relatieklasse of rol", "Schakel"),
    "Gebeurtenis": ("gebeurtenis", "Opgaan of Schakel"),
    "Indeling": ("classificatie of typering", "Gedeeld"),
    "Referentie": ("referentiegegeven, statistiek, geen gebruik", "Gedeeld of Uiteinde"),
    "Verzamelbegrip": ("modelleursbegrip, IMBOR-detail", "Overerving of Gedeeld"),
    "Hulpmiddel": ("drager, hulpmiddel, bedrijfsmiddel, technisch, modelleursnaam", "Gedeeld of Uiteinde"),
}

# --- Gelezen bronnen ---

OUD_MARKERING = {"Business object": "bo", "Data object": "do", "te bepalen": "te-bepalen",
                 "beleidsdomein niet af": "beleidsdomein-niet-af"}
ASSOCIATIEF = {"Association", "Aggregation", "Usage", "Abstraction"}  # Generalization telt niet als buurrelatie


def config(wiki_root: Path = WIKI_ROOT) -> dict:
    """`gemma_ggm` uit wiki.yaml: het bron-id van het huidige GEMMA-GGM-model en van de Bedrijfsarchitectuur-wiki."""
    c = gam_gemeen.wiki_yaml(wiki_root).get("gemma_ggm") or {}
    ontbreekt = [k for k in ("model", "bedrijfsobjecten", "entiteitendekking") if not c.get(k)]
    if ontbreekt:
        raise SystemExit(f"wiki.yaml gemma_ggm mist: {', '.join(ontbreekt)}")
    return c


def guid_uit_archi(waarde: str) -> str:
    """`{81EFBDCE-E500-…}` (GEMMA-GGM) → `EAID_81EFBDCE_E500_…` (XMI); hoofdletters, want de XMI wisselt ze."""
    return "EAID_" + waarde.strip().strip("{}").replace("-", "_").upper()


def guid_naar_archi(guid: str) -> str:
    """`EAID_…` → `{…}`, het formaat van `GGM-guid` in het GEMMA-GGM-model."""
    return "{" + guid.removeprefix("EAID_").replace("_", "-") + "}"


class Ggm:
    """Het GGM van de release, met de package-hiërarchie en de generalisaties."""

    def __init__(self, data: dict):
        self.entities, self.relations = data["entities"], data["relations"]
        self.packages, self.diagrams = data["packages"], data["diagrams"]
        self.ouders, self.kinderen = defaultdict(list), defaultdict(list)
        for r in self.relations.values():
            if r["uml_type"] == "Generalization":
                self.ouders[r["source_id"]].append(r["target_id"])
                self.kinderen[r["target_id"]].append(r["source_id"])

    def keten(self, pid: str) -> list[dict]:
        """De packages van de wortel tot en met `pid`."""
        uit, gezien = [], set()
        while pid in self.packages and pid not in gezien:
            gezien.add(pid)
            uit.insert(0, self.packages[pid])
            pid = self.packages[pid].get("parent_id")
        return uit

    def domeinen(self, pid: str) -> list[dict]:
        """De Domein-packages boven `pid`: [Iv3, beleidsdomein, eventueel genest beleidsdomein]."""
        return [p for p in self.keten(pid) if p.get("stereotype") == "Domein"]

    def beleidsdomein(self, e: dict) -> str:
        d = self.domeinen(e.get("package_id"))
        return d[-1]["name"] if d else ""

    def in_imbor(self, e: dict) -> bool:
        return any(p["name"] == IMBOR_PACKAGE for p in self.keten(e.get("package_id")))

    def imbor_hoofdgroep(self, guid: str) -> bool:
        """Een IMBOR-entiteit waarvan elke ouder in de bovenlaag zit (een direct subtype van Geo-object of Constructie)."""
        e = self.entities[guid]
        ouders = [self.entities[o]["name"] for o in self.ouders[guid] if o in self.entities]
        return e["name"] not in IMBOR_BOVENLAAG and bool(ouders) and all(o in IMBOR_BOVENLAAG for o in ouders)

    def imbor_hoofdgroepen_boven(self, guid: str) -> list[str]:
        """De hoofdgroepen waaronder een IMBOR-subtype valt (via de generalisaties omhoog)."""
        uit, stapel, gezien = [], list(self.ouders[guid]), set()
        while stapel:
            o = stapel.pop()
            if o in gezien or o not in self.entities:
                continue
            gezien.add(o)
            if self.imbor_hoofdgroep(o):
                uit.append(o)
            elif self.entities[o]["name"] not in IMBOR_BOVENLAAG:
                stapel.extend(self.ouders[o])
        return sorted(uit)


def laad_ggm(wiki_root: Path = WIKI_ROOT) -> Ggm:
    return Ggm(modellen.lees_json(gam_gemeen.model_json(wiki_root, "ggm")))


def oud_model(wiki_root: Path, cfg: dict) -> dict:
    """Het huidige GEMMA-GGM-model (de omzetting van de AMEFF)."""
    return modellen.lees_json(paths.find_repo_root(wiki_root) / "sources" / "modellen" / f"{cfg['model']}.json")


def oude_markeringen(oud: dict) -> dict[str, str]:
    """GGM-guid (hoofdletters) → bo, do, te-bepalen of beleidsdomein-niet-af, uit `ArchiMate-type` van de data-objecten."""
    uit = {}
    for e in oud["elementen"].values():
        eig = e.get("eigenschappen") or {}
        if e["type"] == "data-object" and eig.get("GGM-guid-imported") and eig.get("ArchiMate-type") in OUD_MARKERING:
            uit[guid_uit_archi(eig["GGM-guid-imported"])] = OUD_MARKERING[eig["ArchiMate-type"]]
    return uit


BESTAND_RE = re.compile(r"^<!-- bestand: (?P<pad>.+?) -->$", re.M)


def _delen(tekst: str) -> list[tuple[str, str]]:
    """De samengevoegde bestanden van een snapshot: (pad, inhoud)."""
    m = list(BESTAND_RE.finditer(tekst))
    return [(x.group("pad"), tekst[x.end(): m[i + 1].start() if i + 1 < len(m) else len(tekst)]) for i, x in enumerate(m)]


def ba_bedrijfsobjecten(tekst: str) -> tuple[dict[str, str], dict[str, str]]:
    """Uit de BO-pagina's: GGM-guid (hoofdletters) → BO-naam, en duplicaat-guid → BO-naam."""
    bo, duplicaat = {}, {}
    for _pad, inhoud in _delen(tekst):
        m = re.match(r"\s*---\n(.*?)\n---", inhoud, re.S)
        if not m:
            continue
        try:
            fm = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError:
            continue
        naam = str(fm.get("naam") or "")
        if fm.get("ggm_guid"):
            bo[str(fm["ggm_guid"]).upper()] = naam
        for d in fm.get("ggm_duplicaat_entiteiten") or []:
            if isinstance(d, dict) and d.get("guid"):
                duplicaat[str(d["guid"]).upper()] = naam
    return bo, duplicaat


DEKKING_RIJ = re.compile(r"^\| \[\[Wiki/GGM/[^\]]*?\\\|(?P<naam>[^\]]+)\]\] \| (?P<dekking>[^|]*(?:\\\|[^|]*)*) \|")


def ba_dekking_soort(dekking: str) -> str:
    """De kolom *BO / Dekking* → bo (eigen BO), ondersteunend, nvt of geen (zegt niets)."""
    d = dekking.strip()
    if d.startswith("n.v.t."):
        return "nvt"
    if "geen BO bereikbaar" in d or "ter discussie" in d:
        return "geen"
    if re.match(r"(beschrijft|via |onderdeel van|typering|referentietabel|generieke bouwsteen|specialisatie van)", d):
        return "ondersteunend"
    if d.startswith("[[") and "✅" in d:
        return "bo"
    return "geen"


def ba_dekking(tekst: str) -> dict[tuple[str, str], str]:
    """Uit de entiteitendekking: (naam, beleidsdomein) → bo, ondersteunend, nvt of geen."""
    uit, domein = {}, ""
    for regel in tekst.splitlines():
        if regel.startswith("## "):
            domein = regel[3:].strip()
            continue
        m = DEKKING_RIJ.match(regel)
        if m:
            uit[(m.group("naam").strip(), domein)] = ba_dekking_soort(m.group("dekking"))
    return uit


def wiki_matches(wiki_root: Path = WIKI_ROOT) -> dict[str, list[dict]]:
    """GGM-guid (hoofdletters) → de goedgekeurde wiki-elementen met een match daarop: {id, type, sterkte, naam, definitie}."""
    uit = defaultdict(list)
    for beslist_pad in wiki_root.glob("onderwerpen/*/beslist.yaml"):
        beslist = yaml.safe_load(beslist_pad.read_text(encoding="utf-8")) or {}
        for pad in beslist_pad.parent.glob("beoordelingen/*.yaml"):
            b = yaml.safe_load(pad.read_text(encoding="utf-8")) or {}
            ggm = b.get("ggm") or {}
            if b.get("status") != "goedgekeurd" or not ggm.get("guid"):
                continue
            soort = ((beslist.get(pad.stem) or {}).get("uitkomst") or {}).get("archimate_type", "")
            uit[str(ggm["guid"]).upper()].append({"id": pad.stem, "type": soort, "sterkte": ggm.get("sterkte", ""),
                                                  "naam": b.get("begrip", ""), "definitie": b.get("definitie", "")})
    return uit


# --- Markeren ---


def filtertype(ggm: Ggm, guid: str) -> str | None:
    """Het type uit het filter (besluit 2, stap 2), of None. Een typering valt niet onder het filter: die valideert de AI."""
    e = ggm.entities[guid]
    if e["uml_type"] == "Enumeration":
        return "Waardelijst"
    if e.get("stereotype") != "Objecttype":
        return "Techniek"
    keten = ggm.keten(e.get("package_id"))
    if any(p["name"] == ARCHIEF_PACKAGE for p in keten):
        return "Archiefkopie"
    if any(p["name"] in TECHNISCHE_PACKAGES or p.get("stereotype") == "Extern" for p in keten):
        return "Techniek"
    if ggm.in_imbor(e):
        if e["name"] in IMBOR_BOVENLAAG:
            return "IMBOR-bovenlaag"
        if not ggm.imbor_hoofdgroep(guid):
            return "IMBOR-subtype"
    return None


def bronnen_van(ggm: Ggm, guid: str, oud: dict, wiki: dict, ba_bo: dict, ba_dup: dict, dekking: dict,
                dekking_namen: dict) -> dict:
    """Wat elk van de drie bronnen over een entiteit zegt; een bron zonder uitspraak ontbreekt."""
    e, sleutel = ggm.entities[guid], guid.upper()
    uit = {}
    if sleutel in oud:
        uit["oud"] = oud[sleutel]
    sterk = [w for w in wiki.get(sleutel, []) if w["type"] in ("business-object", "contract") and w["sterkte"] in ("exact", "sterk")]
    if sterk:
        uit["wiki"] = sterk[0]["id"]
    if sleutel in ba_bo:
        uit["ba"] = "bo"
    elif sleutel in ba_dup:
        uit["ba"] = "duplicaat"
    else:
        soort = dekking.get((e["name"], ggm.beleidsdomein(e)))
        if soort is None and len(dekking_namen.get(e["name"], ())) == 1 and _naam_uniek(ggm, e["name"]):
            soort = next(iter(dekking_namen[e["name"]]))
        if soort:
            uit["ba"] = soort
    return uit


def _naam_uniek(ggm: Ggm, naam: str) -> bool:
    return sum(1 for x in ggm.entities.values() if x["name"] == naam and x["uml_type"] == "Class") == 1


AI_VELDEN = ("type", "variant_van", "reden", "bo_naam", "neemt_over_van", "voorleggen")
TEKST_VELDEN = ("tekst_uit", "bo_naam", "bo_definitie", "tekst_reden", "tekst_voorleggen", "tekst_besluit")


def _behoud(vorig: dict, *extra: str) -> dict:
    return {k: vorig[k] for k in (*extra, *AI_VELDEN) if k in vorig}


def tekst(item: dict, ggm_naam: str, wiki: dict | None, vorig: dict) -> dict:
    """Naam en definitie van een BO volgens besluit 3: een goedgekeurd wiki-element (het script zet zijn tekst), anders
    wat de AI of de redacteur vastlegde (de GEMMA-tekst, een verbetering van de GGM-tekst, of de GGM-tekst). Een object
    dat geen BO is, heeft geen tekst; `bo_naam` blijft alleen bij een BO."""
    uit = {k: v for k, v in item.items() if k not in TEKST_VELDEN}
    if item["bo"] != "ja":
        return uit
    if wiki and not vorig.get("tekst_besluit"):
        naam = wiki.get("naam") or ggm_naam
        return {**uit, "tekst_uit": "wiki", **({"bo_naam": naam} if naam != ggm_naam else {}),
                "bo_definitie": " ".join(str(wiki.get("definitie", "")).split())}
    return {**uit, **{k: vorig[k] for k in TEKST_VELDEN if k in vorig}}


def uitkomst(filter_: str | None, bronnen: dict, vorig: dict) -> dict:
    """bo, grond en type van één entiteit volgens besluit 2: besluit, filter, wiki-match, anders het oordeel van de AI
    (de oude markering en de Bedrijfsarchitectuur-wiki wegen daarin mee), anders open."""
    if vorig.get("besluit"):
        return {"bo": vorig["besluit"]["bo"], "grond": "besluit",
                **{k: v for k, v in _behoud(vorig).items() if k != "voorleggen"}}
    if filter_:
        # Een gefilterde entiteit die een bron BO noemt, gaat naar de AI: vaak een archiefkopie (RSGB archief) waarvan
        # de levende kopie elders in de release staat en het oude BO (id, Object ID) overneemt.
        noemer = "wiki" if bronnen.get("wiki") else "oud" if bronnen.get("oud") == "bo" else None
        if noemer and vorig.get("grond") == "oordeel":
            return _behoud(vorig, "bo", "grond")
        if noemer:
            return {"bo": "open", "grond": "open", "reden": f"gefilterd ({filter_}), maar BO volgens {noemer}"}
        return {"bo": "nee", "grond": "filter", "type": filter_}
    if bronnen.get("wiki"):
        return {"bo": "ja", "grond": "wiki"}
    if vorig.get("grond") == "oordeel":
        return _behoud(vorig, "bo", "grond")
    return {"bo": "open", "grond": "open"}


def markeer(wiki_root: Path = WIKI_ROOT) -> dict:
    """Werk markering.yaml bij; geef de aantallen per grond en uitkomst."""
    cfg, ggm = config(wiki_root), laad_ggm(wiki_root)
    raw = paths.find_repo_root(wiki_root) / "sources" / "raw"
    oud = oude_markeringen(oud_model(wiki_root, cfg))
    ba_bo, ba_dup = ba_bedrijfsobjecten((raw / f"{cfg['bedrijfsobjecten']}.md").read_text(encoding="utf-8"))
    dekking = ba_dekking((raw / f"{cfg['entiteitendekking']}.md").read_text(encoding="utf-8"))
    dekking_namen = defaultdict(set)
    for (naam, _d), soort in dekking.items():
        dekking_namen[naam].add(soort)
    wiki = wiki_matches(wiki_root)
    vorige = lees(wiki_root / MARKERING).get("entiteiten") or {}

    entiteiten = {}
    for guid in sorted(ggm.entities, key=lambda g: (ggm.beleidsdomein(ggm.entities[g]), ggm.entities[g]["name"], g)):
        e = ggm.entities[guid]
        bronnen = bronnen_van(ggm, guid, oud, wiki, ba_bo, ba_dup, dekking, dekking_namen)
        vorig = vorige.get(guid) or {}
        item = {"naam": e["name"], "beleidsdomein": ggm.beleidsdomein(e)}
        if bronnen:
            item["bronnen"] = bronnen
        item.update(uitkomst(filtertype(ggm, guid), bronnen, vorig))
        if item["grond"] == "open":  # een twijfelvraag van de AI blijft staan tot het besluit
            item.update(_behoud(vorig))
        if vorig.get("besluit"):
            item["besluit"] = vorig["besluit"]
        w = next((x for x in wiki.get(guid.upper(), []) if x["id"] == bronnen.get("wiki")), None)
        entiteiten[guid] = tekst(item, e["name"], w, vorig)

    data = {"release": gam_gemeen.wiki_yaml(wiki_root)["ggm"]["bron"], "entiteiten": entiteiten}
    schrijf(wiki_root / MARKERING, data, KOP_MARKERING)
    schrijf_pagina(wiki_root / MARKERING.with_suffix(".md"), markering_md(data))
    vervallen = sorted(set(vorige) - set(entiteiten))
    tel = defaultdict(int)
    for x in entiteiten.values():
        tel[f"{x['grond']}/{x['bo']}"] += 1
    return {"per_grond": dict(sorted(tel.items())), "vervallen_uit_register": len(vervallen)}


# --- Groepen ---


def groepen(wiki_root: Path = WIKI_ROOT) -> dict:
    """Werk groepen.yaml bij: per Domein-package de oude groep met dezelfde naam (hoofdletters tellen niet)."""
    cfg, ggm = config(wiki_root), laad_ggm(wiki_root)
    oud = oud_model(wiki_root, cfg)
    oude = {k: v for k, v in oud["elementen"].items() if v["type"] == "grouping"
            and any(s in v.get("map", "") for s in ("Beleidsdomeinen", "Taakvelden Iv3"))}
    op_naam = defaultdict(list)
    for k, v in oude.items():
        op_naam[v["naam"].casefold()].append(k)
    vorig = lees(wiki_root / GROEPEN)
    vorige_packages, vorige_oud = vorig.get("packages") or {}, vorig.get("oude_groepen") or {}

    packages = {}
    for pid, p in sorted(ggm.packages.items(), key=lambda kv: [x["name"] for x in ggm.keten(kv[0])]):
        if p.get("stereotype") != "Domein":
            continue
        domeinen = ggm.domeinen(pid)
        item = {"naam": p["name"], "niveau": "iv3" if len(domeinen) == 1 else "beleidsdomein"}
        if len(domeinen) > 1:
            item["ouder"] = domeinen[-2]["id"]
        v = vorige_packages.get(pid) or {}
        kandidaten = op_naam.get(p["name"].casefold(), [])
        if v.get("grond") in ("oordeel", "besluit"):
            item.update({k: v[k] for k in ("oud", "grond", "reden") if k in v})
        elif len(kandidaten) == 1:
            item.update({"oud": kandidaten[0], "grond": "naam"})
        else:
            item["grond"] = "nieuw"
        if v.get("beschrijving"):
            item["beschrijving"] = v["beschrijving"]
        packages[pid] = item

    gekoppeld = {x["oud"] for x in packages.values() if x.get("oud")}
    oude_groepen = {}
    for k, v in sorted(oude.items(), key=lambda kv: kv[1]["naam"]):
        if k in gekoppeld:
            continue
        w = vorige_oud.get(k) or {}
        item = {"naam": v["naam"], "map": v["map"]}
        item.update({x: w[x] for x in ("uitkomst", "reden") if x in w} or {"uitkomst": "open"})
        oude_groepen[k] = item

    data = {"release": gam_gemeen.wiki_yaml(wiki_root)["ggm"]["bron"], "packages": packages, "oude_groepen": oude_groepen}
    schrijf(wiki_root / GROEPEN, data, KOP_GROEPEN)
    schrijf_pagina(wiki_root / GROEPEN.with_suffix(".md"), groepen_md(data, oud))
    tel = defaultdict(int)
    for x in packages.values():
        tel[x["grond"]] += 1
    return {"packages": dict(tel), "oude_groepen_open": sum(1 for x in oude_groepen.values() if x["uitkomst"] == "open")}


# --- Relaties (besluit 1) ---

RELATIETYPEN = {  # besluit 1: het type van een data-object dat geen BO is, in deze volgorde
    "Variant": "specialisatie, duplicaat of archiefkopie van één BO: de relaties gaan naar dat BO",
    "Overerving": "supertype met BO's als subtype: de relaties gaan naar de dichtstbijzijnde BO-subtypen (`naar`)",
    "Opgaan": "regel, onderdeel, fase, eigenschap of verzoek van één BO (`in`): dat BO neemt de relaties over",
    "Schakel": "per paar BO-buren dat de toets doorstaat één relatie (`relaties`)",
    "Gedeeld": "meer BO-buren, geen paar doorstaat de toets: vervalt met zijn relaties",
    "Uiteinde": "één BO-buur: vervalt met zijn relaties",
    "Twijfel": "naar de redacteur",
}
AI_TYPEN = ("Opgaan", "Schakel", "Gedeeld", "Twijfel")  # Variant, Overerving en Uiteinde beslist het script
HERKOMST = ("rechtstreeks", "variant", "overerving", "opgaan", "schakel")


def bo_set(markering: dict) -> set[str]:
    return {g for g, x in (markering.get("entiteiten") or {}).items() if x.get("bo") == "ja"}


def buren(ggm: Ggm) -> dict[str, list[dict]]:
    """Per entiteit de associatieve relaties: {relatie, buur}."""
    uit = defaultdict(list)
    for r in ggm.relations.values():
        if r["uml_type"] in ASSOCIATIEF and r["source_id"] != r["target_id"]:
            uit[r["source_id"]].append({"relatie": r["id"], "buur": r["target_id"]})
            uit[r["target_id"]].append({"relatie": r["id"], "buur": r["source_id"]})
    return uit


def variant_doel(ent: dict, guid: str, bos: set[str]) -> str | None:
    """Het BO waarvan een Variant een variant is: `variant_van`, zo nodig via een keten van Varianten."""
    gezien, x = set(), ent.get(guid, {}).get("variant_van")
    while x and x not in bos and x not in gezien:
        gezien.add(x)
        x = ent.get(x, {}).get("variant_van") if ent.get(x, {}).get("type") == "Variant" else None
    return x if x in bos else None


def vertegenwoordigd(ggm: Ggm, markering: dict) -> dict[str, str]:
    """Per Variant het BO waarvoor hij staat: `variant_van`, zo nodig via een keten van Varianten, of voor een
    IMBOR-subtype de enige hoofdgroep erboven die (of wier Variant) BO is."""
    ent = markering.get("entiteiten") or {}
    bos = bo_set(markering)
    uit = {}
    for g, x in ent.items():
        if x.get("bo") == "nee" and x.get("type") == "Variant" and variant_doel(ent, g, bos):
            uit[g] = variant_doel(ent, g, bos)
    for g, x in ent.items():
        if x.get("bo") == "nee" and x.get("type") == "IMBOR-subtype" and g in ggm.entities:
            doel = {uit.get(h, h) for h in ggm.imbor_hoofdgroepen_boven(g)} & bos
            if len(doel) == 1:
                uit[g] = doel.pop()
    return uit


def overerving(ggm: Ggm, bos: set[str], variant: dict[str, str]) -> dict[str, set[str]]:
    """Per supertype dat geen BO of Variant is: de dichtstbijzijnde BO-subtypen (een Variant telt als zijn BO)."""
    uit = {}
    for x in ggm.entities:
        if x in bos or x in variant or not ggm.kinderen[x]:
            continue
        gevonden, stapel, gezien = set(), list(ggm.kinderen[x]), {x}
        while stapel:
            k = stapel.pop()
            if k in gezien:
                continue
            gezien.add(k)
            b = k if k in bos else variant.get(k)
            if b:
                gevonden.add(b)
            else:
                stapel.extend(ggm.kinderen[k])
        if gevonden:
            uit[x] = gevonden
    return uit


def beslissing(item: dict) -> dict:
    """Wat geldt voor een data-object in het register: het besluit van de redacteur, anders het oordeel van de AI."""
    if (item.get("besluit") or {}).get("type"):
        return item["besluit"]
    return item if item.get("grond") == "oordeel" else {}


class Afleiding:
    """De BO-relaties volgens besluit 1, uit de markering en het register (relatienamen.yaml)."""

    def __init__(self, ggm: Ggm, markering: dict, register: dict):
        self.ggm, self.nb = ggm, buren(ggm)
        self.bos = bo_set(markering)
        self.variant = vertegenwoordigd(ggm, markering)
        self.beslist = {g: beslissing(x) for g, x in (register.get("dataobjecten") or {}).items()}
        # Een supertype met BO-subtypen is Overerving, tenzij de AI of de redacteur een ander type gaf (besluit 2: een
        # Verzamelbegrip is Overerving of Gedeeld).
        self.supertypen = overerving(ggm, self.bos, self.variant)
        self.overerving = {x: s for x, s in self.supertypen.items() if not self.beslist.get(x, {}).get("type")}
        self.labels = register.get("labels") or {}
        vast = self.bos | self.variant.keys() | self.overerving.keys()
        self.opgaan, self.onopgelost = {}, []
        for g, d in self.beslist.items():
            if d.get("type") == "Opgaan" and g not in vast:
                doel = self._opgaan_doel(g)
                if doel:
                    self.opgaan[g] = doel
                else:
                    self.onopgelost.append(g)

    def _opgaan_doel(self, g: str) -> str | None:
        """Het BO waarin een data-object opgaat: `in`, zo nodig via een keten van data-objecten die opgaan."""
        x, gezien = self.beslist[g].get("in"), {g}
        while x and x not in gezien:
            if x in self.bos:
                return x
            if x in self.variant:
                return self.variant[x]
            if self.beslist.get(x, {}).get("type") != "Opgaan":
                return None
            gezien.add(x)
            x = self.beslist[x].get("in")
        return None

    def eff(self, x: str) -> tuple[str | None, set[str]]:
        """Waarvoor een entiteit in de afleiding staat: (herkomst, BO's); een data-object zonder BO geeft (None, ∅)."""
        if x in self.bos:
            return "rechtstreeks", {x}
        if x in self.variant:
            return "variant", {self.variant[x]}
        if x in self.overerving:
            return "overerving", self.overerving[x]
        if x in self.opgaan:
            return "opgaan", {self.opgaan[x]}
        return None, set()

    def bo_buren(self, x: str) -> list[dict]:
        """De BO-buren van een data-object, na Variant, Overerving en Opgaan: per relatie en BO {bo, relatie}."""
        return [{"bo": b, "relatie": n["relatie"]} for n in self.nb[x] for b in sorted(self.eff(n["buur"])[1])]

    def verder(self, x: str) -> set[str]:
        """De BO's die via data-objecten zonder BO verder bereikbaar zijn (niet de eigen BO-buren)."""
        gevonden, stapel, gezien = set(), [x], {x}
        while stapel:
            y = stapel.pop()
            for n in self.nb[y]:
                b = n["buur"]
                if b in gezien or b not in self.ggm.entities:
                    continue
                gezien.add(b)
                e = self.eff(b)[1]
                if y != x:
                    gevonden |= e
                if not e and self.ggm.entities[b]["uml_type"] == "Class":
                    stapel.append(b)
        return gevonden - {n["bo"] for n in self.bo_buren(x)}

    def relaties(self) -> list[dict]:
        """Alle BO-relaties: {bron, doel, uml_type, naam, relatie (de GGM-guid), herkomst, via}. Van echt dubbele relaties
        (hetzelfde paar, dezelfde richting, hetzelfde type en dezelfde naam) blijft de eerste in de volgorde van HERKOMST."""
        uit = []
        for r in sorted(self.ggm.relations.values(), key=lambda r: r["id"]):
            s, t = r["source_id"], r["target_id"]
            (hs, es), (ht, et) = self.eff(s), self.eff(t)
            if not es or not et:
                continue
            soorten = {hs, ht}
            if r["uml_type"] == "Generalization" and (t in self.overerving or "opgaan" in soorten):
                continue  # de overerving zelf, of een generalisatie van een deel
            if s == t and hs == "opgaan":
                continue  # een self loop van een deel vervalt
            herkomst = max(soorten, key=HERKOMST.index)
            uml = "Association" if "opgaan" in soorten else r["uml_type"]
            via = [x for x in dict.fromkeys((s, t)) if x not in self.bos]
            for a in sorted(es):
                for b in sorted(et):
                    if a == b and s != t:
                        continue  # een relatie met het eigen BO
                    uit.append({"bron": a, "doel": b, "uml_type": uml, "naam": self.labels.get(r["id"]) or r.get("name") or "",
                                "relatie": r["id"], "herkomst": herkomst, **({"via": via} if via else {})})
        for x, d in sorted(self.beslist.items()):
            if d.get("type") != "Schakel" or self.eff(x)[1]:
                continue
            for k in d.get("relaties") or []:
                r = self.ggm.relations.get(k["keuze"])
                if not r or x not in (r["source_id"], r["target_id"]):
                    continue
                ander = r["target_id"] if r["source_id"] == x else r["source_id"]
                for b in sorted(self.eff(ander)[1]):
                    bron, doel = (k["naar"], b) if r["source_id"] == x else (b, k["naar"])
                    uit.append({"bron": bron, "doel": doel, "uml_type": "Association",
                                "naam": k.get("label") or r.get("name") or "", "relatie": r["id"], "herkomst": "schakel",
                                "via": [x]})
        uit.sort(key=lambda d: HERKOMST.index(d["herkomst"]))
        gezien, schoon = set(), []
        for d in uit:
            sleutel = (d["bron"], d["doel"], d["uml_type"], d["naam"])
            if sleutel not in gezien:
                gezien.add(sleutel)
                schoon.append(d)
        return schoon


def oude_afgeleide(oud: dict) -> dict[frozenset, dict]:
    """De met de hand afgeleide BO-BO-relaties uit het GEMMA-GGM-model: {GGM-guid van bron en doel} → {id, naam}."""
    els = oud["elementen"]
    uit = {}
    for rid, r in oud["relaties"].items():
        if "Bedrijfsobjecten afgeleid" not in r.get("map", ""):
            continue
        guids = [guid_uit_archi((els.get(x, {}).get("eigenschappen") or {}).get("GGM-guid", "")) for x in (r["bron"], r["doel"])]
        uit[frozenset(guids)] = {"id": rid, "naam": r.get("naam", "")}
    return uit


REGISTER_VELDEN = ("type", "grond", "in", "relaties", "reden", "voorleggen")


def register_item(af: Afleiding, x: str, markering: dict, vorig: dict, oud: dict) -> dict | None:
    """Het item van één data-object in relatienamen.yaml, of None als het geen BO-buur heeft en niet beoordeeld is."""
    ggm, e = af.ggm, af.ggm.entities[x]
    naam = lambda g: ggm.entities[g]["name"]  # noqa: E731
    m = (markering.get("entiteiten") or {}).get(x, {})
    item = {"naam": e["name"], "beleidsdomein": ggm.beleidsdomein(e)}
    if m.get("type"):
        item["markering"] = m["type"]
    if x in af.overerving:
        return {**item, "type": "Overerving", "grond": "script",
                "naar": [{"bo": b, "naam": naam(b)} for b in sorted(af.overerving[x], key=naam)]}
    if x in af.supertypen:
        item["naar"] = [{"bo": b, "naam": naam(b)} for b in sorted(af.supertypen[x], key=naam)]
    bb = af.bo_buren(x)
    beoordeeld = vorig.get("grond") == "oordeel" or vorig.get("besluit")
    if not bb and not beoordeeld:
        return None
    item["buren"] = [{"bo": n["bo"], "naam": naam(n["bo"]), "relatie": n["relatie"],
                      "relatienaam": ggm.relations[n["relatie"]].get("name", "")} for n in bb]
    verder = af.verder(x)
    if verder:
        item["verder"] = [{"bo": b, "naam": naam(b)} for b in sorted(verder, key=naam)]
    paren = {frozenset((a["bo"].upper(), b["bo"].upper())) for i, a in enumerate(bb) for b in bb[i + 1:]}
    gevonden = [oud[p]["naam"] or "(zonder naam)" for p in paren if p in oud]
    if gevonden:
        item["oud_afgeleid"] = sorted(gevonden)
    if vorig.get("besluit"):
        item.update({k: v for k, v in vorig.items() if k in REGISTER_VELDEN and k not in ("grond", "voorleggen")})
        item.update({"type": vorig["besluit"]["type"], "grond": "besluit", "besluit": vorig["besluit"]})
    elif beoordeeld:
        item.update({k: vorig[k] for k in REGISTER_VELDEN if k in vorig})
    elif len(bb) == 1:
        item.update({"type": "Uiteinde", "grond": "script"})
    else:
        item.update({"type": "open", "grond": "open"})
    return item


def afleiden(wiki_root: Path = WIKI_ROOT) -> dict:
    """Werk relatienamen.yaml bij; geef de aantallen per type en per herkomst."""
    cfg, ggm = config(wiki_root), laad_ggm(wiki_root)
    markering = lees(wiki_root / MARKERING)
    if not markering:
        raise SystemExit(f"Eerst: uv run python {TOOL} markeer")
    register = lees(wiki_root / RELATIES)
    vorige = register.get("dataobjecten") or {}
    af = Afleiding(ggm, markering, register)
    oud = oude_afgeleide(oud_model(wiki_root, cfg))
    uit = {}
    for x in sorted(ggm.entities, key=lambda g: (ggm.entities[g]["name"], g)):
        if x in af.bos or x in af.variant or ggm.entities[x]["uml_type"] != "Class":
            continue
        item = register_item(af, x, markering, vorige.get(x) or {}, oud)
        if item:
            uit[x] = item
    data = {"release": gam_gemeen.wiki_yaml(wiki_root)["ggm"]["bron"], "dataobjecten": uit}
    if register.get("labels"):
        data["labels"] = register["labels"]
    schrijf(wiki_root / RELATIES, data, KOP_RELATIES)
    rels = Afleiding(ggm, markering, data).relaties()
    schrijf_pagina(wiki_root / RELATIES.with_suffix(".md"), relaties_md(data, ggm, rels))
    per_type, per_herkomst = defaultdict(int), defaultdict(int)
    for x in uit.values():
        per_type[x["type"]] += 1
    for r in rels:
        per_herkomst[r["herkomst"]] += 1
    return {"dataobjecten": dict(sorted(per_type.items())), "relaties": dict(per_herkomst),
            "opgaan_onopgelost": [ggm.entities[g]["name"] for g in af.onopgelost]}


# --- Werklijst voor de AI ---


def werklijst(wiki_root: Path, beleidsdomein: str | None = None, imbor: bool = False) -> list[dict]:
    """De open entiteiten met wat de AI nodig heeft voor een licht oordeel (plan, Hoe de AI oordeelt)."""
    ggm, markering = laad_ggm(wiki_root), lees(wiki_root / MARKERING)
    nb = buren(ggm)
    uit = []
    for guid, x in (markering.get("entiteiten") or {}).items():
        if x["bo"] != "open":
            continue
        e = ggm.entities[guid]
        if beleidsdomein and x["beleidsdomein"] != beleidsdomein:
            continue
        if imbor != ggm.in_imbor(e):
            continue
        uit.append({
            "guid": guid, "naam": e["name"], "beleidsdomein": x["beleidsdomein"], "bronnen": x.get("bronnen", {}),
            "definitie": schoon_tekst(e.get("documentation", ""))[:400],
            "attributen": e.get("attributes", [])[:15], "abstract": bool(e.get("abstract")),
            "generalisaties": [ggm.entities[o]["name"] for o in ggm.ouders[guid] if o in ggm.entities],
            "specialisaties": len(ggm.kinderen[guid]),
            "relaties": sorted({f"{ggm.relations[n['relatie']].get('name', '')} {ggm.entities[n['buur']]['name']}".strip()
                                for n in nb[guid] if n["buur"] in ggm.entities})[:12],
        })
    return uit


# --- Lezen, schrijven, controleren ---

KOP_MARKERING = (
    "# Register: markering van GGM-entiteiten als GEMMA-bedrijfsobject (plan 2026-12-18-ggm-3-als-gemma-ggm-model, besluit 2).\n"
    "# Het script (tools/gemma_ggm.py markeer) schrijft naam, beleidsdomein, bronnen, en bo/grond/type bij het filter en de\n"
    "# wiki-match. De AI schrijft bij grond 'oordeel': bo, type (bij geen BO, de typen van besluit 2), variant_van (bij een\n"
    "# Variant: het BO), reden, bo_naam (de naam van het BO als de GGM-naam elders iets anders betekent), neemt_over_van (de\n"
    "# gefilterde kopie, zoals in RSGB archief, waarvan dit BO het oude id overneemt) en voorleggen.\n"
    "# Tekst van een BO (besluit 3): tekst_uit (wiki, gemma, ai, ggm), bo_naam en bo_definitie als ze afwijken van het GGM,\n"
    "# tekst_reden en tekst_voorleggen. Bij een wiki-element zet het script de tekst; de rest schrijft de AI, en een besluit\n"
    "# van de redacteur staat in tekst_besluit: {datum, toelichting}.\n"
    "# Een besluit van de redacteur staat in besluit: {datum, bo, toelichting} en gaat voor alles.\n")
KOP_GROEPEN = (
    "# Register: de groepen van het GEMMA-GGM-model per Domein-package van de release.\n"
    "# Het script (tools/gemma_ggm.py groepen) koppelt een oude groep met dezelfde naam (grond: naam). De AI legt een\n"
    "# andere koppeling vast met oud, grond: oordeel en reden (de oude groep wordt dan voortgezet); een oude groep die\n"
    "# nergens wordt voortgezet krijgt uitkomst: vervalt met reden.\n"
    "# beschrijving is de tekst van de groep: de definitie van het package in het GGM (wijzigingenlijst van de release,\n"
    "# volledig uit de GGM-website als de lijst afkapt). Heeft het GGM er geen, dan blijft de tekst van de oude groep staan en\n"
    "# krijgt een nieuwe groep van de AI een korte zin, \"Het informatiedomein dat gegevens omvat over ...\", zonder\n"
    "# voorbeelden. Een definitie die evident bij een ander package hoort (Sport, Model Inkomen) wordt niet overgenomen.\n")
KOP_RELATIES = (
    "# Register: het type van elk data-object dat geen BO is en een BO-buur heeft, voor de BO-relaties (plan\n"
    "# 2026-12-18-ggm-3-als-gemma-ggm-model, besluit 1). Het script (tools/gemma_ggm.py afleiden) schrijft naam, beleidsdomein,\n"
    "# markering, buren (de BO-buren na Variant, Overerving en Opgaan), verder en oud_afgeleid, en het type bij Overerving en\n"
    "# Uiteinde (grond: script). De AI schrijft bij grond 'oordeel': type (Opgaan, Schakel, Gedeeld of Twijfel), reden, in (bij\n"
    "# Opgaan: het BO, of een data-object dat opgaat), relaties (bij Schakel: per paar {keuze, naar, label}, waarin keuze de\n"
    "# GGM-guid is van de relatie die blijft en naar het BO dat het data-object daarin vervangt) en voorleggen (bij Twijfel).\n"
    "# labels: {GGM-guid van een relatie: label} geeft een afgeleide relatie een andere naam. Het besluit van de redacteur\n"
    "# staat in besluit: {datum, type, in, relaties, toelichting} en gaat voor alles.\n")


def lees(pad: Path) -> dict:
    return (yaml.safe_load(pad.read_text(encoding="utf-8")) or {}) if pad.exists() else {}


def schrijf(pad: Path, data: dict, kop: str) -> None:
    pad.parent.mkdir(parents=True, exist_ok=True)
    tekst = yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=10**9)
    pad.write_text(kop + tekst, encoding="utf-8", newline="\n")


def schema(naam: str, wiki_root: Path = WIKI_ROOT) -> dict:
    return json.loads((wiki_root / "schemas" / f"{naam}.schema.json").read_text(encoding="utf-8"))


def check(wiki_root: Path = WIKI_ROOT, export: bool = False) -> list[str]:
    """Meldingen: elk register past in zijn schema; met `export` is niets meer open."""
    import jsonschema

    meldingen = []
    for pad, naam in SCHEMA.items():
        data = lees(wiki_root / pad)
        if not data:
            meldingen.append(f"{pad}: ontbreekt")
            continue
        for fout in jsonschema.Draft202012Validator(schema(naam, wiki_root)).iter_errors(data):
            meldingen.append(f"{pad}: {'/'.join(map(str, fout.absolute_path))}: {fout.message}")
    m = lees(wiki_root / MARKERING).get("entiteiten") or {}
    bos = {g for g, x in m.items() if x.get("bo") == "ja"}
    meldingen += [f"{MARKERING}: {g} ({x['naam']}) is een Variant van {x['variant_van']}, dat geen BO is en geen Variant van een BO"
                  for g, x in m.items() if x.get("type") == "Variant" and x.get("variant_van") and not variant_doel(m, g, bos)]
    r = lees(wiki_root / RELATIES).get("dataobjecten") or {}
    meldingen += relatiecheck(r, m, bos)
    if export:
        meldingen += [f"{MARKERING}: {g} ({x['naam']}) is nog open" for g, x in m.items() if x["bo"] == "open"]
        meldingen += [f"{MARKERING}: {g} ({x['naam']}): naam en definitie zijn nog niet beoordeeld" for g, x in m.items()
                      if x["bo"] == "ja" and not x.get("tekst_uit")]
        meldingen += [f"{MARKERING}: {g} ({x['naam']}): de tekst is voorgelegd en nog niet besloten" for g, x in m.items()
                      if x.get("tekst_voorleggen") and not x.get("tekst_besluit")]
        meldingen += [f"{RELATIES}: {g} ({x['naam']}) is nog open" for g, x in r.items() if x["type"] == "open"]
        meldingen += [f"{RELATIES}: {g} ({x['naam']}) is voorgelegd en nog niet besloten" for g, x in r.items()
                      if x["type"] == "Twijfel"]
        o = lees(wiki_root / GROEPEN).get("oude_groepen") or {}
        meldingen += [f"{GROEPEN}: oude groep {x['naam']} is nog open" for x in o.values() if x["uitkomst"] == "open"]
    return meldingen


def relatiecheck(r: dict, m: dict, bos: set[str]) -> list[str]:
    """De keuzes in relatienamen.yaml passen bij de buren: een Schakel kiest een relatie en een BO uit de buren, en Opgaan
    gaat in een BO, een Variant van een BO, of een data-object dat zelf opgaat."""
    uit = []
    for g, x in r.items():
        d = beslissing(x)
        if d.get("type") == "Schakel":
            rel = {n["relatie"] for n in x.get("buren", [])}
            bo = {n["bo"] for n in x.get("buren", [])}
            uit += [f"{RELATIES}: {g} ({x['naam']}): keuze {k['keuze']} is geen relatie met een BO-buur"
                    for k in d.get("relaties", []) if k["keuze"] not in rel]
            uit += [f"{RELATIES}: {g} ({x['naam']}): naar {k['naar']} is geen BO-buur"
                    for k in d.get("relaties", []) if k["naar"] not in bo]
        if d.get("type") == "Opgaan":
            doel = d.get("in", "")
            if doel not in bos and not variant_doel(m, doel, bos) and beslissing(r.get(doel, {})).get("type") != "Opgaan":
                uit.append(f"{RELATIES}: {g} ({x['naam']}): in {doel} is geen BO, Variant van een BO of data-object dat opgaat")
    return uit


# --- Pagina's ---

GROND_TEKST = {"besluit": "besluit van de redacteur", "filter": "filter", "wiki": "match vanuit deze wiki",
               "oordeel": "oordeel van de AI", "open": "open", "script": "script"}


def _cel(tekst) -> str:
    return " ".join(("" if tekst is None else str(tekst)).split()).replace("|", "\\|")


def _pagina(meta: dict, regels: list[str]) -> str:
    fm = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=10**9).strip()
    body = re.sub(r"\n{3,}", "\n\n", "\n".join(regels).strip("\n"))
    return f"---\n{fm}\n---\n\n{body}\n"


def schrijf_pagina(pad: Path, inhoud: str) -> None:
    """Een gegenereerde pagina, zoals tools/render.py ze schrijft: het commentaar in de body zegt waaruit."""
    pad.parent.mkdir(parents=True, exist_ok=True)
    pad.write_text(inhoud, encoding="utf-8", newline="\n")


def _gegenereerd(bron: Path) -> str:
    return f"<!-- Gegenereerd door {TOOL} uit {bron.name}. Wijzig het register, niet deze pagina. -->"


def markering_md(data: dict) -> str:
    ent = data["entiteiten"]
    per_grond = defaultdict(lambda: defaultdict(int))
    for x in ent.values():
        per_grond[x["grond"]][x["bo"]] += 1
    r = ["# Markering GGM-entiteiten", "", _gegenereerd(MARKERING), "",
         f"Per entiteit van het GGM ({data['release']}) of zij een GEMMA-bedrijfsobject wordt, volgens het plan "
         "[GGM 3.0.0 als GEMMA-GGM-model](../../../plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md). De bronnen: de oude "
         "markering in het [GEMMA-GGM-model](../bronduidingen/model/2026-vng-gemma-ggm-2024-12-13.md), de match vanuit deze "
         "wiki en de [Bedrijfsarchitectuur-wiki](../bronduidingen/overig/2026-vng-bedrijfsobjectenwiki-bedrijfsobjecten.md). "
         "Na het filter en de wiki-match valideert de AI elk object; de oude markering en de Bedrijfsarchitectuur-wiki wegen "
         "daarin mee.", "", "## Stand", "", "| Grond | BO | Geen BO | Open |", "|---|---|---|---|"]
    for g in GROND_TEKST:
        if g in per_grond:
            t = per_grond[g]
            r.append(f"| {GROND_TEKST[g]} | {t.get('ja', 0)} | {t.get('nee', 0)} | {t.get('open', 0)} |")
    voor = [(g, x) for g, x in ent.items() if x.get("voorleggen") and not x.get("besluit")]
    if voor:
        r += ["", "## Voor te leggen", "", "| Entiteit | Beleidsdomein | Vraag | Opties |", "|---|---|---|---|"]
        r += [f"| {_cel(x['naam'])} | {_cel(x['beleidsdomein'])} | {_cel(x['voorleggen'].get('vraag'))} | "
              f"{_cel(' · '.join(x['voorleggen'].get('opties', [])))} |" for _g, x in voor]
    r += tekst_md(ent)
    per_type = defaultdict(int)
    for x in ent.values():
        if x["bo"] == "nee" and x["grond"] != "filter":
            per_type[x.get("type", "")] += 1
    r += ["", "## Geen BO per type", "", "| Type | Wat | Relaties (besluit 1) | Aantal |", "|---|---|---|---|"]
    r += [f"| {t} | {_cel(wat)} | {rel} | {per_type[t]} |" for t, (wat, rel) in GEEN_BO_TYPEN.items() if per_type[t]]
    r += ["", "## Bedrijfsobjecten per beleidsdomein", ""]
    per_domein = defaultdict(list)
    for g, x in ent.items():
        if x["bo"] in ("ja", "open") or x["grond"] in ("oordeel", "besluit"):
            per_domein[x["beleidsdomein"] or "(geen)"].append((g, x))
    for domein in sorted(per_domein):
        r += [f"### {domein}", "", "| Entiteit | BO | Grond | Type | Reden |", "|---|---|---|---|---|"]
        for _g, x in sorted(per_domein[domein], key=lambda gx: gx[1]["naam"]):
            naam = f"{x['naam']} → {x['bo_naam']}" if x.get("bo_naam") else x["naam"]
            soort = x.get("type", "")
            if x.get("variant_van"):
                doel = ent.get(x["variant_van"], {})
                soort += f" van {doel.get('naam', x['variant_van'])} ({doel.get('beleidsdomein', '')})"
            r.append(f"| {_cel(naam)} | {x['bo']} | {GROND_TEKST[x['grond']]} | {_cel(soort)} | {_cel(x.get('reden', ''))} |")
        r.append("")
    filter_tel = defaultdict(int)
    for x in ent.values():
        if x["grond"] == "filter":
            filter_tel[x["type"]] += 1
    r += ["## Gefilterd", "", "| Type | Betekenis | Aantal |", "|---|---|---|"]
    r += [f"| {k} | {FILTERTYPEN[k]} | {filter_tel[k]} |" for k in FILTERTYPEN if filter_tel[k]]
    return _pagina({"id": "gemma-ggm-markering", "type": "lijst", "titel": "Markering GGM-entiteiten"}, r)


TEKST_UIT = {"wiki": "wiki-element", "gemma": "GEMMA-tekst", "ai": "verbetering door de AI", "ggm": "GGM-tekst"}


def tekst_md(ent: dict) -> list[str]:
    """De sectie Naam en definitie (besluit 3): de herkomst per BO, wat is voorgelegd, en elke tekst die afwijkt van het GGM."""
    bos = [x for x in ent.values() if x["bo"] == "ja"]
    tel = defaultdict(int)
    for x in bos:
        tel[x.get("tekst_uit", "open")] += 1
    r = ["", "## Naam en definitie", "",
         "Naam en definitie van elk BO komen uit een goedgekeurd wiki-element, de GEMMA-tekst, een verbetering door de AI "
         "van de GGM-tekst, of de GGM-tekst (besluit 3). Een tekst die afwijkt van het GGM staat hieronder; de GGM-tekst "
         "blijft in GGM-naam en GGM-definitie.", "", "| Tekst uit | BO's |", "|---|---|"]
    r += [f"| {TEKST_UIT.get(k, 'nog te beoordelen')} | {tel[k]} |" for k in (*TEKST_UIT, "open") if tel[k]]
    voor = [x for x in bos if x.get("tekst_voorleggen") and not x.get("tekst_besluit")]
    if voor:
        r += ["", "### Teksten voor te leggen", "", "| Entiteit | Beleidsdomein | Vraag | Opties |", "|---|---|---|---|"]
        r += [f"| {_cel(x['naam'])} | {_cel(x['beleidsdomein'])} | {_cel(x['tekst_voorleggen']['vraag'])} | "
              f"{_cel(' · '.join(x['tekst_voorleggen']['opties']))} |" for x in sorted(voor, key=lambda x: x["naam"])]
    afwijkend = sorted((x for x in bos if x.get("bo_naam") or x.get("bo_definitie")), key=lambda x: (x["beleidsdomein"], x["naam"]))
    if afwijkend:
        r += ["", "### Afwijkend van het GGM", "", "| Entiteit | Beleidsdomein | Uit | Naam | Definitie | Reden |",
              "|---|---|---|---|---|---|"]
        r += [f"| {_cel(x['naam'])} | {_cel(x['beleidsdomein'])} | {TEKST_UIT.get(x.get('tekst_uit'), 'open')} | "
              f"{_cel(x.get('bo_naam', ''))} | {_cel(x.get('bo_definitie', ''))} | "
              f"{_cel(x.get('tekst_reden', '') or ('wiki-element ' + x.get('bronnen', {}).get('wiki', '') if x.get('tekst_uit') == 'wiki' else ''))} |"
              for x in afwijkend]
    return r


def groepen_md(data: dict, oud: dict) -> str:
    namen = {k: v["naam"] for k, v in oud["elementen"].items()}
    pk = data["packages"]
    r = ["# Groepen GEMMA-GGM", "", _gegenereerd(GROEPEN), "",
         f"De Iv3-groepen en beleidsdomeinen van het GEMMA-GGM-model zijn de Domein-packages van het GGM ({data['release']}). "
         "Een groep die het huidige GEMMA-GGM-model al heeft, wordt voortgezet: zij houdt haar id. Haar tekst is de "
         "beschrijving uit het register (de GGM-definitie van het package), anders de tekst van de oude groep.", "",
         "## Packages", "", "| Package | Niveau | Onder | Oude groep | Grond | Beschrijving |", "|---|---|---|---|---|---|"]
    r += [f"| {_cel(x['naam'])} | {x['niveau']} | {_cel(pk.get(x.get('ouder'), {}).get('naam', ''))} | "
          f"{_cel(namen.get(x.get('oud'), ''))} | {x['grond']} | {_cel(x.get('beschrijving', ''))} |" for x in pk.values()]
    r += ["", "## Oude groepen zonder package", "", "| Groep | Map | Uitkomst | Reden |", "|---|---|---|---|"]
    r += [f"| {_cel(x['naam'])} | {_cel(x['map'])} | {x['uitkomst']} | {_cel(x.get('reden', ''))} |"
          for x in data["oude_groepen"].values()]
    return _pagina({"id": "gemma-ggm-groepen", "type": "lijst", "titel": "Groepen GEMMA-GGM"}, r)


def _rel_tekst(ggm: Ggm, rid: str, label: str | None = None) -> str:
    return label or ggm.relations.get(rid, {}).get("name") or "–"


def relaties_md(data: dict, ggm: Ggm, rels: list[dict]) -> str:
    v = data["dataobjecten"]
    naam = lambda g: ggm.entities.get(g, {}).get("name", g)  # noqa: E731
    per_type = defaultdict(list)
    for g, x in v.items():
        per_type[x["type"]].append((g, x))
    per_herkomst = defaultdict(int)
    for d in rels:
        per_herkomst[d["herkomst"]] += 1
    r = ["# BO-relaties", "", _gegenereerd(RELATIES), "",
         f"De relaties tussen de bedrijfsobjecten van het GGM ({data['release']}), afgeleid volgens besluit 1 van het plan "
         "[GGM 3.0.0 als GEMMA-GGM-model](../../../plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md). Een GGM-relatie tussen "
         "twee bedrijfsobjecten gaat mee. Elk data-object dat geen bedrijfsobject is, krijgt een type dat zegt wat er met "
         "zijn relaties gebeurt. Variant, Overerving en Uiteinde beslist het script, Opgaan, Schakel en Gedeeld de AI.", "",
         "## Stand", "", "| Type | Wat | Data-objecten |", "|---|---|---|"]
    r.append(f"| Variant | {RELATIETYPEN['Variant']} | zie [markering](markering.md) |")
    r += [f"| {t} | {_cel(RELATIETYPEN.get(t, 'nog te beoordelen'))} | {len(per_type[t])} |"
          for t in (*RELATIETYPEN, "open") if t != "Variant" and per_type[t]]
    r += ["", "| Herkomst van de relatie | Aantal |", "|---|---|"]
    r += [f"| {h} | {per_herkomst[h]} |" for h in HERKOMST if per_herkomst[h]]
    voor = [x for x in v.values() if x.get("voorleggen") and not x.get("besluit")]
    if voor:
        r += ["", "## Voorgelegd", "", "| Data-object | Vraag | Opties |", "|---|---|---|"]
        r += [f"| {_cel(x['naam'])} | {_cel(x['voorleggen']['vraag'])} | {_cel(' · '.join(x['voorleggen']['opties']))} |"
              for x in voor]

    def bo_buren(x: dict) -> str:
        t = " · ".join(f"{n['naam']} ({n['relatienaam'] or '–'})" for n in x.get("buren", []))
        if x.get("verder"):
            t += " → " + ", ".join(n["naam"] for n in x["verder"])
        return t

    def wat(x: dict) -> str:
        d = beslissing(x) or x
        if d.get("type") == "Opgaan":
            return f"in {naam(d.get('in', ''))}"
        if d.get("type") == "Schakel":
            uit = []
            for k in d.get("relaties", []):
                rel = ggm.relations.get(k["keuze"], {})
                ander = rel.get("target_id") if rel.get("source_id") == x.get("_g") else rel.get("source_id")
                a, b = (naam(k["naar"]), naam(ander)) if rel.get("source_id") == x.get("_g") else (naam(ander), naam(k["naar"]))
                uit.append(f"{a} – {_rel_tekst(ggm, k['keuze'], k.get('label'))} – {b}")
            return "; ".join(uit)
        if d.get("type") == "Overerving":
            return ", ".join(n["naam"] for n in x.get("naar", []))
        return ""

    for t in ("open", "Twijfel", "Schakel", "Opgaan", "Gedeeld", "Overerving", "Uiteinde"):
        if not per_type[t]:
            continue
        r += ["", f"## {t}", "", "| Data-object | Beleidsdomein | Markering | BO-buren | Uitkomst | Grond en reden |",
              "|---|---|---|---|---|---|"]
        for g, x in per_type[t]:
            reden = GROND_TEKST.get(x["grond"], x["grond"]) + (f": {x['reden']}" if x.get("reden") else "")
            if x.get("oud_afgeleid"):
                reden += f" (oud afgeleid: {', '.join(x['oud_afgeleid'])})"
            r.append(f"| {_cel(x['naam'])} | {_cel(x['beleidsdomein'])} | {_cel(x.get('markering', ''))} | "
                     f"{_cel(bo_buren(x))} | {_cel(wat({**x, '_g': g}))} | {_cel(reden)} |")
    afgeleid = sorted((d for d in rels if d["herkomst"] != "rechtstreeks"),
                      key=lambda d: (d["herkomst"], naam(d["bron"]), naam(d["doel"])))
    if afgeleid:
        r += ["", "## Afgeleide relaties", "", "| Bron | Relatie | Doel | Type | Herkomst | Via |", "|---|---|---|---|---|---|"]
        r += [f"| {_cel(naam(d['bron']))} | {_cel(d['naam'] or '–')} | {_cel(naam(d['doel']))} | {d['uml_type']} | "
              f"{d['herkomst']} | {_cel(', '.join(naam(x) for x in d.get('via', [])))} |" for d in afgeleid]
    return _pagina({"id": "gemma-ggm-relatienamen", "type": "lijst", "titel": "BO-relaties"}, r)


# --- CLI ---


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Het GEMMA-GGM-model (zie docstring).")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("markeer")
    sub.add_parser("groepen")
    sub.add_parser("afleiden")
    o = sub.add_parser("open")
    o.add_argument("--beleidsdomein")
    o.add_argument("--imbor", action="store_true", help="Alleen de IMBOR-hoofdgroepen")
    c = sub.add_parser("check")
    c.add_argument("--export", action="store_true", help="Ook: niets meer open")
    a = p.parse_args(argv)
    if a.cmd == "open":
        sys.stdout.write(yaml.safe_dump(werklijst(WIKI_ROOT, a.beleidsdomein, a.imbor), sort_keys=False,
                                        allow_unicode=True, width=10**9))
        return 0
    if a.cmd == "check":
        meldingen = check(WIKI_ROOT, a.export)
        print("\n".join(meldingen) or "ok")
        return 1 if meldingen else 0
    uitkomst_ = {"markeer": markeer, "groepen": groepen, "afleiden": afleiden}[a.cmd](WIKI_ROOT)
    print(json.dumps(uitkomst_, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
