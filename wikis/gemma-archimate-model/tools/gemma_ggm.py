"""Het GEMMA-GGM-model: GGM-entiteiten markeren als bedrijfsobject, groepen koppelen en BO-relaties afleiden.

De werkwijze staat in het plan `plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md`. Drie registers in
`modellen/ggm/gemma-ggm/`, elk met een gegenereerde pagina ernaast:

- `markering.yaml`: per GGM-entiteit of zij een GEMMA-bedrijfsobject wordt (besluit 2 van het plan). Het script legt de
  drie bronnen naast elkaar (de oude markering in het GEMMA-GGM-model, de match vanuit deze wiki, de
  Bedrijfsarchitectuur-wiki), past het filter en de wiki-match toe en laat de rest open voor de validatie door de AI
  (`grond: oordeel`, met `type` bij geen BO); de oude markering en de Bedrijfsarchitectuur-wiki wegen daarin mee. Een
  besluit van de redacteur (`besluit:`) gaat voor alles.
- `groepen.yaml`: per Domein-package van de release de groep in GEMMA-GGM; een oude groep met dezelfde naam wordt
  voortgezet (`oud:`), een andere koppeling legt de AI vast (`grond: oordeel`).
- `relatienamen.yaml`: per ongemarkeerd data-object tussen bedrijfsobjecten de vervangende relatie die de AI kiest, of een
  melding als er niets of meer dan één vervanger is.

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
    """GGM-guid (hoofdletters) → de goedgekeurde wiki-elementen met een match daarop: {id, type, sterkte}."""
    uit = defaultdict(list)
    for beslist_pad in wiki_root.glob("onderwerpen/*/beslist.yaml"):
        beslist = yaml.safe_load(beslist_pad.read_text(encoding="utf-8")) or {}
        for pad in beslist_pad.parent.glob("beoordelingen/*.yaml"):
            b = yaml.safe_load(pad.read_text(encoding="utf-8")) or {}
            ggm = b.get("ggm") or {}
            if b.get("status") != "goedgekeurd" or not ggm.get("guid"):
                continue
            soort = ((beslist.get(pad.stem) or {}).get("uitkomst") or {}).get("archimate_type", "")
            uit[str(ggm["guid"]).upper()].append({"id": pad.stem, "type": soort, "sterkte": ggm.get("sterkte", "")})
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


def _behoud(vorig: dict, *extra: str) -> dict:
    return {k: vorig[k] for k in (*extra, *AI_VELDEN) if k in vorig}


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
        entiteiten[guid] = item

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


# --- Relaties ---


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
    """Per data-object dat geen BO is maar voor een BO staat, dat BO: een Variant (`variant_van`, zo nodig via een keten
    van Varianten), of een IMBOR-subtype onder precies één hoofdgroep die (of wier vertegenwoordiger) BO is."""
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


def _eff(x: str, bos: set[str], rep: dict[str, str]) -> str | None:
    """Het BO waarvoor een entiteit in de afleiding staat: zichzelf als BO, het vertegenwoordigde BO, anders niets."""
    return x if x in bos else rep.get(x)


def verbonden_paren(ggm: Ggm, bos: set[str], rep: dict[str, str]) -> set[frozenset]:
    """De paren BO's die al een relatie hebben, rechtstreeks of doorgegeven (elk type relatie)."""
    uit = set()
    for r in ggm.relations.values():
        a, b = _eff(r["source_id"], bos, rep), _eff(r["target_id"], bos, rep)
        if a and b and a != b:
            uit.add(frozenset((a, b)))
    return uit


def doorgegeven(ggm: Ggm, bos: set[str], rep: dict[str, str]) -> list[dict]:
    """De relaties van een vertegenwoordigd data-object, doorgegeven aan het BO waarvoor het staat: {relatie, bron, doel}
    met de GGM-guid van de relatie. Een relatie met het BO zelf, of tussen BO's die al rechtstreeks verbonden zijn, vervalt;
    van meer relaties tussen hetzelfde paar blijft de eerste."""
    direct = {frozenset((r["source_id"], r["target_id"])) for r in ggm.relations.values()
              if r["source_id"] in bos and r["target_id"] in bos}
    uit, gezien = [], set(direct)
    for r in sorted(ggm.relations.values(), key=lambda r: r["id"]):
        if r["uml_type"] not in ASSOCIATIEF or not ({r["source_id"], r["target_id"]} & rep.keys()):
            continue
        a, b = _eff(r["source_id"], bos, rep), _eff(r["target_id"], bos, rep)
        if not a or not b or a == b or frozenset((a, b)) in gezien:
            continue
        gezien.add(frozenset((a, b)))
        uit.append({"relatie": r["id"], "bron": a, "doel": b})
    return uit


def bereikbare_bos(ggm: Ggm, nb: dict, start: str, bos: set[str], via_niet: str,
                   rep: dict[str, str] | None = None) -> set[str]:
    """De BO's die vanaf een ongemarkeerde class bereikbaar zijn via alleen ongemarkeerde classes (niet via `via_niet`)."""
    rep = rep or {}
    gevonden, stapel, gezien = set(), [start], {start, via_niet}
    while stapel:
        x = stapel.pop()
        for n in nb[x]:
            b = n["buur"]
            if b in gezien or b not in ggm.entities:
                continue
            gezien.add(b)
            if _eff(b, bos, rep):
                gevonden.add(_eff(b, bos, rep))
            elif ggm.entities[b]["uml_type"] == "Class":
                stapel.append(b)
    return gevonden


def vervangingen(ggm: Ggm, bos: set[str], rep: dict[str, str] | None = None) -> dict[str, dict]:
    """Per ongemarkeerde class tussen BO's: `kies` (precies twee BO-buren, nog niet verbonden) of `melden`
    (meer BO-buren, of één BO-buur en een pad via meer ongemarkeerde classes naar een ander BO). Een vertegenwoordigd
    data-object (`rep`) is geen tussenobject: het telt als het BO waarvoor het staat."""
    rep = rep or {}
    nb, uit = buren(ggm), {}
    verbonden = verbonden_paren(ggm, bos, rep)
    for x, e in ggm.entities.items():
        if x in bos or x in rep or e["uml_type"] != "Class":
            continue
        bo_buren = [{**n, "buur": _eff(n["buur"], bos, rep)} for n in nb[x] if _eff(n["buur"], bos, rep)]
        paren = {n["buur"] for n in bo_buren}
        if len(paren) == 2:
            if frozenset(paren) not in verbonden:
                uit[x] = {"soort": "kies", "buren": bo_buren}
        elif len(paren) > 2:
            uit[x] = {"soort": "melden", "reden": "meer dan twee BO-buren", "buren": bo_buren}
        elif len(paren) == 1:
            verder = set()
            for n in nb[x]:
                b = n["buur"]
                if not _eff(b, bos, rep) and b in ggm.entities and ggm.entities[b]["uml_type"] == "Class":
                    verder |= bereikbare_bos(ggm, nb, b, bos, x, rep)
            verder -= paren
            if verder:
                uit[x] = {"soort": "melden", "reden": "lang pad via meer ongemarkeerde data-objecten",
                          "buren": bo_buren, "verder": sorted(verder)}
    return uit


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


def afleiden(wiki_root: Path = WIKI_ROOT) -> dict:
    """Werk relatienamen.yaml bij."""
    cfg, ggm = config(wiki_root), laad_ggm(wiki_root)
    markering = lees(wiki_root / MARKERING)
    if not markering:
        raise SystemExit(f"Eerst: uv run python {TOOL} markeer")
    bos = bo_set(markering)
    rep = vertegenwoordigd(ggm, markering)
    oud = oude_afgeleide(oud_model(wiki_root, cfg))
    vorige = lees(wiki_root / RELATIES).get("vervangingen") or {}
    op_hoofd = {k.upper(): k for k in ggm.entities}
    uit = {}
    for x, v in sorted(vervangingen(ggm, bos, rep).items(), key=lambda kv: ggm.entities[kv[0]]["name"]):
        item = {"naam": ggm.entities[x]["name"], "soort": v["soort"]}
        if v.get("reden"):
            item["reden"] = v["reden"]
        item["buren"] = [{"bo": n["buur"], "naam": ggm.entities[n["buur"]]["name"], "relatie": n["relatie"],
                          "relatienaam": ggm.relations[n["relatie"]].get("name", "")} for n in v["buren"]]
        if v.get("verder"):
            item["verder"] = [{"bo": b, "naam": ggm.entities[b]["name"]} for b in v["verder"]]
        w = vorige.get(x) or {}
        bewaard = {k: w[k] for k in ("keuze", "label", "grond", "voorleggen", "besluit") if k in w}
        item.update(bewaard)
        if not bewaard.get("keuze") and not bewaard.get("besluit") and v["soort"] == "kies":
            paar = frozenset(op_hoofd.get(n["buur"].upper(), n["buur"]).upper() for n in v["buren"])
            if paar in oud:
                item.update({"keuze": v["buren"][0]["relatie"], "label": oud[paar]["naam"], "grond": "oud",
                             "oud_id": oud[paar]["id"]})
        uit[x] = item
    data = {"release": gam_gemeen.wiki_yaml(wiki_root)["ggm"]["bron"], "vervangingen": uit}
    schrijf(wiki_root / RELATIES, data, KOP_RELATIES)
    door = doorgegeven(ggm, bos, rep)
    schrijf_pagina(wiki_root / RELATIES.with_suffix(".md"), relaties_md(data, ggm, bos, door))
    tel = defaultdict(int)
    for x in uit.values():
        tel[x["soort"] + ("/gekozen" if x.get("keuze") else "/open")] += 1
    overgenomen = sum(1 for r in ggm.relations.values() if r["source_id"] in bos and r["target_id"] in bos)
    return {"overgenomen": overgenomen, "doorgegeven": len(door), "vervangingen": dict(tel)}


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
    "# Een besluit van de redacteur staat in besluit: {datum, bo, toelichting} en gaat voor alles.\n")
KOP_GROEPEN = (
    "# Register: de groepen van het GEMMA-GGM-model per Domein-package van de release.\n"
    "# Het script (tools/gemma_ggm.py groepen) koppelt een oude groep met dezelfde naam (grond: naam). De AI legt een\n"
    "# andere koppeling vast met oud, grond: oordeel en reden (de oude groep wordt dan voortgezet); een oude groep die\n"
    "# nergens wordt voortgezet krijgt uitkomst: vervalt met reden.\n")
KOP_RELATIES = (
    "# Register: vervangende BO-relaties waar een ongemarkeerd data-object tussen bedrijfsobjecten staat.\n"
    "# Het script (tools/gemma_ggm.py afleiden) schrijft naam, soort, buren en verder. De AI schrijft bij soort 'kies':\n"
    "# keuze (de GGM-guid van de relatie die vervanger wordt) en zo nodig label; bij 'melden' en bij twijfel legt zij het voor.\n"
    "# Het besluit van de redacteur staat in besluit: {datum, geen} of {datum, relaties: [{keuze, naar, label}]}, waarin naar het\n"
    "# BO is dat het data-object in die relatie vervangt.\n")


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
    if export:
        meldingen += [f"{MARKERING}: {g} ({x['naam']}) is nog open" for g, x in m.items() if x["bo"] == "open"]
        r = lees(wiki_root / RELATIES).get("vervangingen") or {}
        meldingen += [f"{RELATIES}: {g} ({x['naam']}) heeft nog geen keuze" for g, x in r.items()
                      if x["soort"] == "kies" and not x.get("keuze") and not x.get("besluit")]
        meldingen += [f"{RELATIES}: {g} ({x['naam']}) is gemeld en nog niet besloten" for g, x in r.items()
                      if x["soort"] == "melden" and not x.get("besluit")]
        o = lees(wiki_root / GROEPEN).get("oude_groepen") or {}
        meldingen += [f"{GROEPEN}: oude groep {x['naam']} is nog open" for x in o.values() if x["uitkomst"] == "open"]
    return meldingen


# --- Pagina's ---

GROND_TEKST = {"besluit": "besluit van de redacteur", "filter": "filter", "wiki": "match vanuit deze wiki",
               "oordeel": "oordeel van de AI", "open": "open"}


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


def groepen_md(data: dict, oud: dict) -> str:
    namen = {k: v["naam"] for k, v in oud["elementen"].items()}
    pk = data["packages"]
    r = ["# Groepen GEMMA-GGM", "", _gegenereerd(GROEPEN), "",
         f"De Iv3-groepen en beleidsdomeinen van het GEMMA-GGM-model zijn de Domein-packages van het GGM ({data['release']}). "
         "Een groep die het huidige GEMMA-GGM-model al heeft, wordt voortgezet: zij houdt haar id en beschrijving.", "",
         "## Packages", "", "| Package | Niveau | Onder | Oude groep | Grond |", "|---|---|---|---|---|"]
    r += [f"| {_cel(x['naam'])} | {x['niveau']} | {_cel(pk.get(x.get('ouder'), {}).get('naam', ''))} | "
          f"{_cel(namen.get(x.get('oud'), ''))} | {x['grond']} |" for x in pk.values()]
    r += ["", "## Oude groepen zonder package", "", "| Groep | Map | Uitkomst | Reden |", "|---|---|---|---|"]
    r += [f"| {_cel(x['naam'])} | {_cel(x['map'])} | {x['uitkomst']} | {_cel(x.get('reden', ''))} |"
          for x in data["oude_groepen"].values()]
    return _pagina({"id": "gemma-ggm-groepen", "type": "lijst", "titel": "Groepen GEMMA-GGM"}, r)


def _keuze_tekst(x: dict, ggm: Ggm) -> str:
    """De keuze bij een vervanging of melding: het besluit van de redacteur, anders die van de AI, anders de reden."""
    naam = lambda r, label=None: label or ggm.relations.get(r, {}).get("name") or "–"  # noqa: E731
    b = x.get("besluit") or {}
    if b.get("geen"):
        return "geen relatie"
    if b.get("relaties"):
        return "; ".join(f"{naam(k['keuze'], k.get('label'))} → {ggm.entities.get(k['naar'], {}).get('name', k['naar'])}"
                         for k in b["relaties"])
    if b.get("keuze") or x.get("keuze"):
        return naam(b.get("keuze") or x["keuze"], b.get("label") or x.get("label"))
    return x.get("reden", "open")


def relaties_md(data: dict, ggm: Ggm, bos: set[str], door: list[dict] = ()) -> str:
    v = data["vervangingen"]
    overgenomen = sum(1 for r in ggm.relations.values() if r["source_id"] in bos and r["target_id"] in bos)
    naam = lambda g: ggm.entities.get(g, {}).get("name", g)  # noqa: E731
    r = ["# Vervangende BO-relaties", "", _gegenereerd(RELATIES), "",
         f"Een GGM-relatie tussen twee bedrijfsobjecten gaat ongewijzigd mee ({overgenomen} relaties). Een data-object "
         "dat een Variant (specialisatie, duplicaat, archiefkopie of kopie) van een bedrijfsobject is, geeft zijn relaties door aan dat "
         f"bedrijfsobject ({len(door)} relaties). Staat er een ander data-object tussen twee bedrijfsobjecten, dan wordt "
         "één van de twee relaties de vervanger; niets of meer dan één vervanger wordt gemeld.", ""]
    voor = [x for x in v.values() if x.get("voorleggen") and not x.get("besluit")]
    if voor:
        r += ["## Voorgelegd", "", "| Data-object | Vraag | Opties |", "|---|---|---|"]
        r += [f"| {_cel(x['naam'])} | {_cel(x['voorleggen']['vraag'])} | {_cel(' · '.join(x['voorleggen']['opties']))} |"
              for x in voor]
        r.append("")
    for soort, kop in (("kies", "Te kiezen"), ("melden", "Gemeld")):
        rijen = [x for x in v.values() if x["soort"] == soort]
        if not rijen:
            continue
        r += [f"## {kop}", "", "| Data-object | Bedrijfsobjecten | Keuze of reden |", "|---|---|---|"]
        for x in rijen:
            bos_ = " · ".join(f"{b['naam']} ({b['relatienaam'] or '–'})" for b in x["buren"])
            if x.get("verder"):
                bos_ += " → " + ", ".join(b["naam"] for b in x["verder"])
            keuze = _keuze_tekst(x, ggm)
            r.append(f"| {_cel(x['naam'])} | {_cel(bos_)} | {_cel(keuze)} |")
        r.append("")
    if door:
        r += ["## Doorgegeven", "", "| Bron | Relatie | Doel | Via data-object |", "|---|---|---|---|"]
        for d in sorted(door, key=lambda d: (naam(d["bron"]), naam(d["doel"]))):
            rel = ggm.relations[d["relatie"]]
            via = next(x for x in (rel["source_id"], rel["target_id"]) if x not in bos)
            r.append(f"| {_cel(naam(d['bron']))} | {_cel(rel.get('name') or '–')} | {_cel(naam(d['doel']))} | "
                     f"{_cel(naam(via))} ({_cel(ggm.beleidsdomein(ggm.entities[via]))}) |")
        r.append("")
    return _pagina({"id": "gemma-ggm-relatienamen", "type": "lijst", "titel": "Vervangende BO-relaties"}, r)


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
