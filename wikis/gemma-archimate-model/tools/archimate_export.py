"""Export naar Archi: de elementen en relaties van deze wiki als Archi-bestand (`.archimate`), met de id's van GEMMA.

Het bestand is bedoeld om in Archi te bekijken (File › Open) en om in het GEMMA-model te importeren
(File › Import › Another model into selected model): Archi voegt samen op id. Daarom:
- een element met een GEMMA-match (`gemma.id` in de beoordeling) krijgt het GEMMA-id en staat in dezelfde mappen (met
  dezelfde map-id's) als in GEMMA; naam en definitie komen uit de wiki, de GEMMA-eigenschappen gaan letterlijk mee. De
  match is de verantwoordelijkheid van de wiki en de redacteur: de export vertrouwt haar;
- een nieuw element krijgt een vast id (uuid5 van het begrip-id) in de map `wiki-gemma-model`; een volgende export
  werkt het dus bij in plaats van het te verdubbelen;
- een relatie krijgt het id van de GEMMA-relatie van hetzelfde type tussen dezelfde elementen, anders een vast id;
- per paar elementen één toegangsrelatie: de toegangsrelaties van een beoordeling naar hetzelfde doel worden één, met de
  vereniging van de toegangstypen; het rapport noemt ze;
- een element waarvan de GEMMA-match een bedrijfsobject uit de export van het GEMMA-GGM-model is (het draagt de
  eigenschap `wiki-gemma-ggm origin`) gaat alleen mee als referentie: het GEMMA-element letterlijk, zonder wiki-
  eigenschappen. Naam en definitie komen via die export (tools/gemma_ggm_export.py); relaties en indelingen van het
  wiki-element verwijzen ernaar;
- elk element en elke relatie krijgt `wiki-gemma-model exportdatum`: na de import verwijdert het jArchi-script van de
  skill wat een oudere datum heeft (volledige sync).

Indelingen (kennismodel/indelingen.md): een element krijgt de eigenschappen procesniveau, objectniveau en zijn indelingsvelden;
een aggregatie tussen processen heeft `indeling` en `procesniveau` ("levensloopproces → bedrijfsproces"), een aggregatie
tussen functies, en van een functie naar een product of dienst, `indeling`; een functie hangt alleen op domeinniveau (GEMMA
type *Bedrijfsfunctie domein*) aan de domeingroepering, daaronder aan haar bovenliggende functie; een product of dienst aan
een functie, en is die functie een GEMMA-functie zonder beoordeling, dan staat ze in het veld `gemma_functie`: de export
neemt haar letterlijk mee (id's van de knopen en relaties uit het model, zonder wiki-eigenschappen) met elke gebruikte tak
tot en met het domein, en `--volledig` de hele hiërarchie; een proces zonder GEMMA-match staat in de map `Procesindeling naar kernobject`, een bedrijfsinteractie in de
map `Ketensamenwerking` (zoals in GEMMA); een levensloopproces zonder GEMMA-match krijgt GEMMA type *Bedrijfsproces
(cluster)* en valt, net als een bedrijfsinteractie, in de Beleidsdomeinindeling onder het beleidsdomein van zijn
kernobject; `gemma_generiek` wordt een specialisatie naar het GEMMA-element (dat
letterlijk meegaat); `kwaliteitsdoelen` van een beleidskader een invloed *geeft grondslag aan* met de sterkte naar
het GEMMA-kwaliteitsdoel; beleidsdomein en domein worden een aggregatie vanuit de bestaande GEMMA-groepering, of vanuit een
nieuwe groepering in de map van de wiki; doelgroep een aggregatie vanuit een groepering van de wiki per doelgroep, in de map `Doelgroepindeling`;
een beleidskader daarnaast een aggregatie vanuit de groep Europese regelgeving, Rijksregelgeving of
Gemeentelijke regelgeving (naar de regelgever), in de map `Grondslagindeling` van de wiki; alleen gevulde groepen. De
id's van die groepen houden hun sleutel `regelgeving`, zodat ze bij het hernoemen van de indeling gelijk bleven.

Een element dat in geen enkele indeling staat, houdt de export tegen (`--check` meldt het ook).

Het kennismodel (wiki.yaml `kennismodel`): de elementen en relaties van de views van het GEMMA-kennismodel in Over GEMMA
(de ArchiMate-concepten die GEMMA gebruikt) gaan mee met de id's van Over GEMMA, in de map `Kennismodel` onder de
wiki-map van hun laag. Ze hangen met een aggregatie aan één groep `Kennismodel` (map `Other / wiki-gemma-model /
Kennismodel`); onder die groep hangen de groepen Bedrijfsarchitectuur, Applicatiearchitectuur, Technische architectuur en
Motivatie, die elk de elementen van hun laag aggregeren (een element van een andere laag hangt aan Kennismodel zelf).
Daarnaast het volledige kennismodel van de wiki (tools/kennismodel.py) in de groep `Kennismodel-wiki`: een concept per
elementtype (met het id uit Over GEMMA waar dat bestaat), een relatie per toegestaan relatietype (bij toegang één,
lezen-schrijven, of die van Over GEMMA) en een groepering per indeling, met de eigenschappen `kernrelatie` en `in Over GEMMA`. De relaties van de elementen worden gefilterd op dat
kennismodel; het rapport noemt wat wegvalt.

Een data-object (`beslist.data_objecten`, afgeleid uit de GGM-match) gaat mee met zijn element: een DataObject in de map
`Application / wiki-gemma-model / Data-objecten`, met de GGM-entiteit als eigenschap, en een realisatie naar een
bedrijfsobject of afspraak, of een associatie naar een rol, actor of gebeurtenis (ArchiMate kent daar geen realisatie).

Een capability (laag Strategie) gaat naar `Strategy / wiki-gemma-model / Capabilitykaart`, per domein. Ze hangt aan de
domeingroepering van haar `domein` (een aggregatie met de indeling Capabilitykaart); een deelcapability hangt aan haar
capability. De realisatie door de bedrijfsfuncties staat in hun beoordeling, als elke andere relatie.

Een UPL-dienst zonder landelijke wettelijke grondslag (`beslist.zonder_grondslag`, regel Wettelijke grondslag) gaat niet
mee: ze is geen wettelijke taak. Het rapport noemt haar.

Alleen begrippen met status `goedgekeurd` (akkoord van de redacteur); `--concept` neemt ook review mee,
voor het bekijken, en schrijft naar het kladblok. Het GEMMA-model moet als Archi-bestand zijn ingelezen
(tools/gemma.py release <bestand.archimate>): de AMEFF heeft geen map-id's.

Gebruik (vanuit de wikimap):
    uv run python tools/archimate_export.py [--concept] [--volledig] [--uit <pad>]
    uv run python tools/archimate_export.py --check        # alleen de voorwaarden controleren
"""
from __future__ import annotations

import argparse
import re
import sys
import uuid
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import bepaal_type  # noqa: E402
import gam_gemeen  # noqa: E402
import kennismodel as km  # noqa: E402
import relaties as relatietool  # noqa: E402
import signalen  # noqa: E402
from llmwiki import beoordeling, paths  # noqa: E402

WIKI_ROOT = gam_gemeen.WIKI_ROOT
TOOL = "tools/archimate_export.py"
PREFIX = "wiki-gemma-model"
GGM_EXPORT_HERKOMST = "wiki-gemma-ggm origin"  # eigenschap van een BO uit de export van het GEMMA-GGM-model
EXPORT = Path("export") / "gemma-archimate-model.archimate"
RAPPORT = Path("export") / "rapport.md"
CONCEPT = Path(".work") / "export" / "gemma-archimate-model-concept.archimate"
NS = uuid.uuid5(uuid.NAMESPACE_URL, "https://github.com/VNG-Realisatie/GEMMA-kenniswerkplek/wikis/gemma-archimate-model")
ARCHIMATE_NS = "http://www.archimatetool.com/archimate"
XSI_NS = "http://www.w3.org/2001/XMLSchema-instance"
XSI = f"{{{XSI_NS}}}type"
# De vaste bovenste mappen van een Archi-model, in de volgorde van Archi.
BOVENSTE = ("strategy", "business", "application", "technology", "motivation", "implementation_migration", "other",
            "relations", "diagrams")
MOTIVATIE = {"stakeholder", "driver", "assessment", "goal", "outcome", "principle", "requirement", "constraint",
             "meaning", "value"}
# ArchiMate-toegangstype in Archi; zonder attribuut leest Archi "schrijven", dus altijd expliciet.
ACCESS_TYPE = {"schrijven": "0", "lezen": "1", None: "2", "lezen-schrijven": "3"}


def eig(naam: str) -> str:
    return f"{PREFIX} {naam}"


def vast_id(*delen: str) -> str:
    return "id-" + uuid.uuid5(NS, "/".join(delen)).hex


BELEIDSDOMEINEN = gam_gemeen.BELEIDSDOMEINEN


def object_sleutels(begrippen: dict[str, dict] | None) -> dict[str, str]:
    """Begrip-id → het begrip-id waarvan het Archi-object wordt voortgezet (`object_van` in de beoordeling, na hernoemen,
    samenvoegen of splitsen), langs een keten (a → b → c). Zo houdt een element zijn id in Archi en blijven views werken."""
    direct = {bid: d["object_van"]["id"] for bid, d in (begrippen or {}).items() if d.get("object_van")}
    uit = {}
    for bid in direct:
        sleutel, gezien = bid, set()
        while sleutel in direct and sleutel not in gezien:
            gezien.add(sleutel)
            sleutel = direct[sleutel]
        uit[bid] = sleutel
    return uit


def vorige_typen(pad: Path) -> dict[str, str]:
    """Id → xsi:type van de elementen in de vorige export; Archi kan het type van een bestaand object niet wijzigen."""
    if not pad.exists():
        return {}
    return {e.get("id"): e.get(XSI) for e in ET.parse(pad).getroot().iter("element")
            if e.get(XSI) and "Relationship" not in e.get(XSI)}


def xsi_type(archimate_type: str) -> str:
    """`business-object` → `archimate:BusinessObject`; omgekeerde van gemma.archimate_type."""
    return "archimate:" + "".join(d.capitalize() for d in archimate_type.split("-"))


def bovenste_map(archimate_type: str) -> str:
    return "motivation" if archimate_type in MOTIVATIE else "strategy" if archimate_type == "capability" else "business"


def relatie_archimate(soort: str) -> tuple[str, str | None]:
    """'toegang (registreren)' → ('access-relationship', 'schrijven'); 'associatie (gericht)' → ('association-relationship', 'gericht')."""
    naam, _, toevoeging = soort.partition(" (")
    toevoeging = toevoeging.rstrip(")") or None
    if naam == "toegang":
        return "access-relationship", relatietool.toegangstype(toevoeging)
    return relatietool.RELATIES[naam] + "-relationship", toevoeging


@dataclass
class Map:
    id: str
    naam: str
    type: str = ""
    documentatie: str = ""
    eigenschappen: dict = field(default_factory=dict)
    mappen: dict = field(default_factory=dict)       # id → Map
    objecten: list = field(default_factory=list)     # ET.Element


@dataclass
class Uitkomst:
    xml: bytes = b""
    fouten: list[str] = field(default_factory=list)
    gekoppeld: list[dict] = field(default_factory=list)
    referenties: list[dict] = field(default_factory=list)  # BO's uit de export van het GEMMA-GGM-model: alleen een verwijzing
    nieuw: list[dict] = field(default_factory=list)
    relaties_gekoppeld: int = 0
    relaties_nieuw: int = 0
    overgeslagen: list[str] = field(default_factory=list)
    groeperingen_nieuw: list[str] = field(default_factory=list)
    specialisaties: list[str] = field(default_factory=list)
    kwaliteitsdoelen: list[str] = field(default_factory=list)
    data_objecten: list[str] = field(default_factory=list)
    indelingen: int = 0
    kennismodel_elementen: int = 0
    kennismodel_relaties: int = 0
    kennismodel_wiki: list[str] = field(default_factory=list)  # concepten en relaties van de wiki die Over GEMMA niet kent
    kennismodel_wiki_aantal: tuple = (0, 0, 0)  # concepten, relaties, indelingen
    weggelaten: list[str] = field(default_factory=list)  # relaties van elementen buiten het kennismodel
    samengevoegd: list[str] = field(default_factory=list)  # toegangsrelaties van één paar elementen, samen één
    niet_in_over_gemma: dict = field(default_factory=dict)  # (bron, relatie, doel) → aantal in de elementen
    zonder_plaats: list[str] = field(default_factory=list)
    zonder_grondslag: list[str] = field(default_factory=list)  # UPL-diensten zonder landelijke grondslag: niet geëxporteerd
    functiehierarchie: tuple = (0, 0, 0)  # functies in GEMMA, met inhoud van de wiki (zelf of eronder), in de export
    volledig: bool = False


# --- Voorwaarden ---


def controleer(wiki_root: Path, gemma_data: dict) -> list[str]:
    """Fouten die een export tegenhouden: beslissen met fouten of verouderd, render niet actueel, GEMMA zonder mappen."""
    import beslissen
    import render

    res = beslissen.beslissen(wiki_root, schrijven=False)
    fouten = [f"beslissen: {f}" for f in res.fouten]
    if res.gewijzigd:
        fouten.append(f"beslissen is verouderd voor {', '.join(res.gewijzigd)}: draai eerst 'uv run python tools/beslissen.py'")
    if not res.fouten:
        _, schrijven, verwijderen = render.verschillen(wiki_root)
        if schrijven or verwijderen:
            fouten.append("de pagina's wijken af van de beoordelingen: draai eerst 'uv run python tools/beslissen.py'")
    if gemma_data.get("model", {}).get("formaat") != "archimate" or "mappen" not in gemma_data:
        fouten.append("het GEMMA-model is niet als Archi-bestand ingelezen (geen map-id's): neem een .archimate op met "
                      "'uv run python tools/gemma.py release <bestand.archimate> --id <bron-id>' (skill gemma-archimate-model-gemma-release)")
    return fouten


# --- Opbouw ---


def selectie(begrippen: dict[str, dict], log: str, concept: bool) -> tuple[dict[str, dict], list[str]]:
    """De elementen die meegaan: goedgekeurd (met promotieregel in log.md), of bij concept alles behalve afgewezen."""
    gekozen, fouten = {}, []
    for bid, data in begrippen.items():
        uitkomst = (data.get("beslist") or {}).get("uitkomst") or {}
        if uitkomst.get("soort") != "element" or data.get("status") == "afgewezen":
            continue
        if data.get("status") == "goedgekeurd":
            if not beoordeling.goedgekeurd_in_log(log, bid, data):
                fouten.append(f"{bid}: status goedgekeurd zonder overeenkomende regel in log.md")
                continue
        elif not concept:
            continue
        gekozen[bid] = data
    return gekozen, fouten


class Bouwer:
    def __init__(self, gemma_data: dict, tijdstempel: str, concept: bool):
        self.gemma = gemma_data
        self.tijdstempel = tijdstempel
        self.concept = concept
        self.wortel: dict[str, Map] = {}
        self.profielen: set[str] = set()
        bovenste = {m["type"]: m for m in gemma_data.get("mappen", {}).values() if not m["ouder"] and m["type"]}
        for soort in BOVENSTE:
            m = bovenste.get(soort)
            self.wortel[soort] = (Map(m["id"], m["naam"], soort, m["documentatie"], dict(m["eigenschappen"])) if m
                                  else Map(vast_id("map", soort), soort.capitalize(), soort))
        self._index = {m.id: m for m in self.wortel.values()}
        self.meegenomen: set[str] = set()  # GEMMA-elementen die letterlijk meegaan als doel van een relatie
        self.beschreven: set[str] = set()  # GEMMA-groeperingen met de beschrijving uit het register van beleidsdomeinen
        self.relatie_ids: set[str] = set()

    def gemma_map(self, map_id: str) -> Map:
        """De map met dit GEMMA-id, met de hele keten van ouders, zoals in GEMMA."""
        if map_id in self._index:
            return self._index[map_id]
        m = self.gemma["mappen"][map_id]
        ouder = self.gemma_map(m["ouder"])
        kind = Map(m["id"], m["naam"], "", m["documentatie"], dict(m["eigenschappen"]))
        ouder.mappen[kind.id] = kind
        self._index[kind.id] = kind
        return kind

    def eigen_map(self, soort: str, namen: list[str]) -> Map:
        """`<bovenste map> / wiki-gemma-model / <namen…>` met vaste id's."""
        huidig, sleutel = self.wortel[soort], [soort]
        for naam in [PREFIX, *namen]:
            sleutel.append(naam)
            mid = vast_id("map", *sleutel)
            if mid not in huidig.mappen:
                huidig.mappen[mid] = Map(mid, naam)
                self._index[mid] = huidig.mappen[mid]
            huidig = huidig.mappen[mid]
        return huidig

    def gemeen(self, herkomst: str) -> list[tuple[str, str]]:
        return [(eig("herkomst"), herkomst), (eig("exportdatum"), self.tijdstempel),
                (eig("soort export"), "concept" if self.concept else "definitief")]


def _eigenschappen(el: ET.Element, paren: list[tuple[str, str]]) -> None:
    for sleutel, waarde in paren:
        if waarde:
            ET.SubElement(el, "property", {"key": sleutel, "value": waarde})


def _gemma_eigen(eigenschappen: dict) -> list[tuple[str, str]]:
    """De GEMMA-eigenschappen letterlijk, zonder die van een eerdere export (die komen opnieuw)."""
    return [(k, v) for k, v in eigenschappen.items() if not k.startswith(PREFIX + " ")]


def _vind_groepering(gemma_data: dict, gemma_type: str | None, naam: str, map_eindigt: str | None = None) -> dict | None:
    """Een GEMMA-groepering op naam; `gemma_type` is de eigenschap *GEMMA type*, `map_eindigt` de naam van de map."""
    for e in sorted(gemma_data["elementen"].values(), key=lambda x: x["id"]):
        if e["type"] != "grouping" or e["naam"].strip().lower() != naam.strip().lower():
            continue
        if gemma_type and e["eigenschappen"].get("GEMMA type") != gemma_type:
            continue
        if map_eindigt and not e["map"].endswith(map_eindigt):
            continue
        return e
    return None


def _vind_taakveld(gemma_data: dict, taakveld: str) -> dict | None:
    """Het GEMMA-taakveld Iv3 op het nummer vooraan (`0 Bestuur…` → `0`): de naam in de wiki en in GEMMA mag verschillen."""
    nummer = taakveld.split()[:1]
    for e in sorted(gemma_data["elementen"].values(), key=lambda x: x["id"]):
        if (e["type"] == "grouping" and e["eigenschappen"].get("GEMMA type") == "Taakveld Iv3"
                and e["naam"].split()[:1] == nummer):
            return e
    return None


def _stub(b: Bouwer, g: dict) -> None:
    """Het GEMMA-element letterlijk meenemen, zodat een relatie ernaartoe in het bestand een doel heeft."""
    if g["id"] in b.meegenomen:
        return
    b.meegenomen.add(g["id"])
    el = ET.Element("element", {XSI: xsi_type(g["type"]), "name": g["naam"], "id": g["id"]})
    if g.get("profiel"):
        el.set("profiles", g["profiel"])
        b.profielen.update(g["profiel"].split())
    if g.get("documentatie"):
        ET.SubElement(el, "documentation").text = g["documentatie"]
    _eigenschappen(el, _gemma_eigen(g["eigenschappen"]))
    b.gemma_map(g["map_id"]).objecten.append(el)


def _relatie(b: Bouwer, uit: Uitkomst, gemma_relaties: dict, rtype: str, bron: str, doel: str, herkomst: str,
             paren: list[tuple[str, str]], naam: str = "", sleutel: str | None = None,
             attributen: dict[str, str] | None = None, relatie_id: str | None = None) -> None:
    """Een relatie met het id van de GEMMA-relatie van hetzelfde type tussen dezelfde elementen, anders een vast id
    (uit `sleutel`, standaard de herkomst). `attributen`: extra XML-attributen, zoals `strength` bij een invloed;
    `relatie_id`: precies deze GEMMA-relatie, als er meer zijn."""
    bestaand = sorted(gemma_relaties.get((rtype, bron, doel), []), key=lambda x: x["id"])
    g = next((x for x in bestaand if x["id"] == relatie_id), None) if relatie_id else (bestaand[0] if bestaand else None)
    rid = g["id"] if g else vast_id("relatie", sleutel or herkomst, rtype, bron, doel)
    if rid in b.relatie_ids:
        return
    b.relatie_ids.add(rid)
    attrs = {XSI: xsi_type(rtype)}
    if naam:
        attrs["name"] = naam
    attrs.update({"id": rid, "source": bron, "target": doel, **(attributen or {})})
    el = ET.Element("element", attrs)
    if g is not None and g.get("documentatie"):
        ET.SubElement(el, "documentation").text = g["documentatie"]
    alle = (_gemma_eigen(g["eigenschappen"]) if g is not None else []) + [
        (eig("id"), herkomst), *b.gemeen("gekoppeld" if g is not None else "nieuw"), *paren]
    _eigenschappen(el, alle)
    if g is not None:
        uit.relaties_gekoppeld += 1
        b.gemma_map(g["map_id"]).objecten.append(el)
    else:
        uit.relaties_nieuw += 1
        b.eigen_map("relations", []).objecten.append(el)


EIGENSCHAPPEN_INDELING = ("afnemer", "domein", "doelgroep", "regelgever", "kernobject", "taakveld", "beleidsdomein")
PROCESINDELING = "Procesindeling naar kernobject"
CAPABILITYKAART = "Capabilitykaart"
GEMMA_TYPE_LEVENSLOOP = "Bedrijfsproces (cluster)"  # GEMMA type van de clusters in het processenlandschap


def bouw(gemma_data: dict, begrippen: dict[str, dict], gemma_bron: str, tijdstempel: str, concept: bool = False,
         log: str = "", wiki_yaml: dict | None = None,
         vorige: dict[str, str] | None = None, kennismodel: dict | None = None,
         beleidsdomeinen: dict[str, dict] | None = None, volledig: bool = False) -> Uitkomst:
    uit = Uitkomst(volledig=volledig)
    sleutels = object_sleutels(begrippen)
    sleutel = lambda bid: sleutels.get(bid, bid)  # noqa: E731
    gekozen, uit.fouten = selectie(begrippen, log, concept)
    uit.zonder_grondslag = sorted((d["begrip"] for d in gekozen.values() if d["beslist"].get("zonder_grondslag")), key=str.lower)
    gekozen = {bid: d for bid, d in gekozen.items() if not d["beslist"].get("zonder_grondslag")}
    b = Bouwer(gemma_data, tijdstempel, concept)
    page_types = (wiki_yaml or {}).get("page_types", {})
    ids: dict[str, str] = {}

    for bid, data in sorted(gekozen.items()):
        beslist = data["beslist"]
        atype = beslist["uitkomst"]["archimate_type"]
        gemma_id = (data.get("gemma") or {}).get("id")
        g = gemma_data["elementen"].get(gemma_id) if gemma_id else None
        if gemma_id and g is None:
            uit.fouten.append(f"{bid}: GEMMA-id {gemma_id} staat niet in het ingelezen GEMMA-model")
            continue
        if g is not None and g["type"] != atype:
            uit.fouten.append(f"{bid}: type {atype} wijkt af van GEMMA ({g['type']}, {gemma_id}); Archi kan het type "
                              "van een bestaand element niet wijzigen bij een import. Leg dit voor aan de redacteur.")
            continue
        if g is not None and GGM_EXPORT_HERKOMST in g["eigenschappen"]:
            ids[bid] = gemma_id
            _stub(b, g)
            uit.referenties.append({"id": bid, "naam": data["begrip"], "gemma_naam": g["naam"]})
            continue
        eid = gemma_id or vast_id("element", sleutel(bid))
        if eid in (vorige or {}) and vorige[eid] != xsi_type(atype):
            uit.fouten.append(f"{bid}: zet het Archi-object van '{sleutel(bid)}' voort, maar het type wijzigt "
                              f"({vorige[eid]} → {xsi_type(atype)}); Archi kan het type van een bestaand object niet "
                              "wijzigen bij een import. Leg dit voor aan de redacteur (veld object_van).")
            continue
        ids[bid] = eid
        el = ET.Element("element", {XSI: xsi_type(atype), "name": data["begrip"], "id": eid})
        if g is not None and g.get("profiel"):
            el.set("profiles", g["profiel"])
            b.profielen.update(g["profiel"].split())
        if data.get("definitie"):
            ET.SubElement(el, "documentation").text = data["definitie"]
        paren = _gemma_eigen(g["eigenschappen"]) if g is not None else []
        if g is None and beslist["uitkomst"].get("procesniveau") == "levensloopproces":
            paren.append(("GEMMA type", GEMMA_TYPE_LEVENSLOOP))
        paren += [(eig("id"), bid), *b.gemeen("gekoppeld" if g is not None else "nieuw"),
                  (eig("status"), data.get("status", "")),
                  (eig("GEMMA-match"), (data.get("gemma") or {}).get("sterkte", "") if g is not None else ""),
                  (eig("bronnen"), "; ".join(beslist.get("bronnen", []))),
                  (eig("beschrijving"), "\n\n".join(data.get("beschrijving", []))),
                  (eig("deelprocessen"), "\n".join(f"{i}. {x['naam']}: {x['omschrijving']}"
                                                   + (f" ({x['vindplaats']})" if x.get("vindplaats") else "")
                                                   for i, x in enumerate(data.get("deelprocessen", []), 1))),
                  (eig("synoniemen"), "; ".join(f"{s['naam']} ({s['context']})" if s.get("context") else s["naam"]
                                                for s in data.get("synoniemen", []))),
                  (eig("pagina"), beslist.get("pad", "")),
                  (eig("procesniveau"), beslist["uitkomst"].get("procesniveau") or ""),
                  (eig("objectniveau"), beslist["uitkomst"].get("objectniveau") or ""),
                  (eig("generiek"), "ja" if beslist["uitkomst"].get("generiek") else ""),
                  *[(eig(k), data.get(k, "")) for k in EIGENSCHAPPEN_INDELING]]
        if g is not None:
            vorige_naam = g["naam"] if g["naam"] != data["begrip"] else g["eigenschappen"].get(eig("vorige naam"), "")
            vorige_def = (g["documentatie"] if g["documentatie"] != (data.get("definitie") or "").strip()
                          else g["eigenschappen"].get(eig("vorige definitie"), ""))
            paren += [(eig("vorige naam"), vorige_naam), (eig("vorige definitie"), vorige_def)]
            uit.gekoppeld.append({"id": bid, "naam": data["begrip"], "gemma_naam": g["naam"],
                                  "definitie_gewijzigd": g["documentatie"] != (data.get("definitie") or "").strip()})
            doel = b.gemma_map(g["map_id"])
        else:
            uit.nieuw.append({"id": bid, "naam": data["begrip"]})
            map_naam = Path(page_types.get(beslist["uitkomst"].get("paginatype"), {}).get("dir", atype)).name.capitalize()
            if beslist["uitkomst"].get("paginatype") == "bedrijfsproces":
                map_naam = PROCESINDELING
            if beslist["uitkomst"].get("paginatype") == "bedrijfsinteractie":
                map_naam = "Ketensamenwerking"
            if beslist["uitkomst"].get("paginatype") == "capability":
                map_naam = CAPABILITYKAART
            submappen = page_types.get(beslist["uitkomst"].get("paginatype"), {}).get("submappen", ["taakveld", "beleidsdomein"])
            doel = b.eigen_map(bovenste_map(atype), [n for n in (map_naam, *(bepaal_type.submap(data, s) for s in submappen)) if n])
        _eigenschappen(el, paren)
        doel.objecten.append(el)

    gemma_relaties: dict[tuple, list[dict]] = {}
    for r in gemma_data["relaties"].values():
        gemma_relaties.setdefault((r["type"], r["bron"], r["doel"]), []).append(r)
    for bid, data in sorted(gekozen.items()):
        if bid not in ids:
            continue
        geldig: list[tuple[int, dict]] = []
        for i, r in enumerate(data.get("relaties", [])):
            if r["naar"] not in ids:
                uit.overgeslagen.append(f"{data['begrip']} → {r['naar']} ({r['soort']}): het doel gaat niet mee in deze export")
                continue
            sleutels_ = (km.sleutel_van(data["beslist"]["uitkomst"]["archimate_type"]),
                         km.sleutel_van(gekozen[r["naar"]]["beslist"]["uitkomst"]["archimate_type"]))
            toegestaan_ = km.toegestaan(sleutels_[0], r["soort"], sleutels_[1])
            if not toegestaan_:
                weg = km.weggefilterd(*sleutels_[:1], r["soort"], sleutels_[1])
                uit.weggelaten.append(f"{data['begrip']} → {gekozen[r['naar']]['begrip']} ({r['soort']}): "
                                      + (weg.reden if weg else "staat nergens in het kennismodel"))
                continue
            if not toegestaan_.over_gemma:
                sl = (sleutels_[0], km.kale_soort(r["soort"]), sleutels_[1])
                uit.niet_in_over_gemma[sl] = uit.niet_in_over_gemma.get(sl, 0) + 1
            geldig.append((i, r))
        for nummers, r, toegang, toegangstype in km.toegang_per_paar(geldig):
            rtype, toevoeging = relatie_archimate(r["soort"])
            if toegangstype:
                toevoeging = toegangstype
            if len(nummers) > 1:
                uit.samengevoegd.append(f"{data['begrip']} → {gekozen[r['naar']]['begrip']}: {', '.join(toegang)} → {toevoeging}")
            bron_id, doel_id = ids[bid], ids[r["naar"]]
            # bij toegang: één relatie per paar; een GEMMA-relatie met hetzelfde toegangstype gaat voor, anders de eerste
            bestaand = sorted(gemma_relaties.get((rtype, bron_id, doel_id), []),
                              key=lambda x: (rtype == "access-relationship" and x.get("toegang", 0) != int(ACCESS_TYPE[toevoeging]),
                                             x["id"]))
            g = bestaand[0] if bestaand else None
            rid = g["id"] if g else vast_id("relatie", sleutel(bid), r["soort"], sleutel(r["naar"]), r.get("naam", ""))
            b.relatie_ids.add(rid)
            attrs = {XSI: xsi_type(rtype)}
            if r.get("naam"):
                attrs["name"] = r["naam"]
            attrs.update({"id": rid, "source": bron_id, "target": doel_id})
            if rtype == "access-relationship":
                attrs["accessType"] = ACCESS_TYPE[toevoeging]
            if rtype == "association-relationship" and toevoeging == "gericht":
                attrs["directed"] = "true"
            el = ET.Element("element", attrs)
            if g is not None and g.get("documentatie"):
                ET.SubElement(el, "documentation").text = g["documentatie"]
            paren = _gemma_eigen(g["eigenschappen"]) if g is not None else []
            paren += [(eig("id"), f"{bid}#{'+'.join(str(n + 1) for n in nummers)}"),
                      *b.gemeen("gekoppeld" if g is not None else "nieuw"),
                      (eig("GGM-match"), r.get("ggm_match", "")), (eig("bronnen"), "; ".join(r.get("bronnen", []))),
                      (eig("vindplaats"), r.get("vindplaats", ""))]
            if toegang:
                paren.append((eig("toegang"), ", ".join(toegang)))
            bron_u, doel_u = data["beslist"]["uitkomst"], gekozen[r["naar"]]["beslist"]["uitkomst"]
            if rtype == "aggregation-relationship" and bron_u.get("paginatype") == doel_u.get("paginatype") == "bedrijfsproces":
                paren += [(eig("indeling"), PROCESINDELING),
                          (eig("procesniveau"), f"{bron_u.get('procesniveau')} → {doel_u.get('procesniveau')}")]
            if rtype == "aggregation-relationship" and bron_u.get("paginatype") == "bedrijfsproces" \
                    and doel_u.get("paginatype") == "gebeurtenis":
                paren.append((eig("indeling"), PROCESINDELING))
            if rtype == "aggregation-relationship" and bron_u.get("paginatype") == "bedrijfsfunctie" \
                    and doel_u.get("paginatype") in ("bedrijfsfunctie", "product", "dienst"):
                paren.append((eig("indeling"), "Functie-indeling naar domein"))
            if rtype == "aggregation-relationship" and bron_u.get("paginatype") == doel_u.get("paginatype") == "capability":
                paren.append((eig("indeling"), CAPABILITYKAART))
            if r.get("via"):
                paren.append((eig("specialisatie"), "; ".join((begrippen.get(v) or {}).get("begrip", v)
                                                               for v in r["via"].split("; "))))
            _eigenschappen(el, paren)
            if g is not None:
                uit.relaties_gekoppeld += 1
                b.gemma_map(g["map_id"]).objecten.append(el)
            else:
                uit.relaties_nieuw += 1
                b.eigen_map("relations", []).objecten.append(el)

    _data_objecten(b, uit, gekozen, ids, gemma_relaties)
    _gemma_specialisaties(b, uit, gemma_data, gekozen, ids, gemma_relaties, sleutels)
    _kwaliteitsdoelen(b, uit, gemma_data, gekozen, ids, gemma_relaties, sleutels)
    _indelingen(b, uit, gemma_data, gekozen, ids, gemma_relaties, sleutels, beleidsdomeinen)
    _functiehierarchie(b, uit, gemma_data, gekozen, ids, gemma_relaties, sleutels, volledig)
    if kennismodel:
        _kennismodel(b, uit, kennismodel)
    uit.zonder_plaats = _zonder_plaats(b, gekozen, ids)
    uit.xml = _serialiseer(b, gemma_bron)
    return uit


def _data_objecten(b: Bouwer, uit: Uitkomst, gekozen: dict, ids: dict, gemma_relaties: dict) -> None:
    """De data-objecten van de elementen (`beslist.data_objecten`): een DataObject met een vast id uit het id van het
    data-object, en een realisatie of associatie naar het element."""
    for bid, data in sorted(gekozen.items()):
        if bid not in ids:
            continue
        for x in data["beslist"].get("data_objecten", []):
            did = vast_id("element", "data-object", x["id"])
            el = ET.Element("element", {XSI: xsi_type("data-object"), "name": x["naam"], "id": did})
            ggm = x.get("ggm") or ({} if x.get("onderbouwing") else data["beslist"].get("ggm") or {})
            if ggm.get("ggm_definitie"):
                ET.SubElement(el, "documentation").text = ggm["ggm_definitie"]
            _eigenschappen(el, [(eig("id"), x["id"]), *b.gemeen("nieuw"), (eig("status"), data.get("status", "")),
                                (eig("element"), bid), (eig("GGM-entiteit"), ggm.get("ggm_entiteit", "")),
                                (eig("GGM-guid"), ggm.get("ggm_guid", "")), (eig("GGM-match"), x["ggm_sterkte"]),
                                (eig("pagina"), x["pad"])])
            b.eigen_map("application", ["Data-objecten"]).objecten.append(el)
            rtype = "realization-relationship" if x["relatie"] == "realisatie" else "association-relationship"
            _relatie(b, uit, gemma_relaties, rtype, did, ids[bid], f"{x['id']}#{x['relatie']}", [], sleutel=x["id"])
            uit.data_objecten.append(f"{x['naam']} → {data['begrip']} ({x['relatie']}; GGM: "
                                     f"{ggm.get('ggm_entiteit') or 'geen, hiaat'})")


def _functiehierarchie(b: Bouwer, uit: Uitkomst, gemma_data: dict, gekozen: dict, ids: dict, gemma_relaties: dict,
                       sleutels: dict[str, str] | None = None, volledig: bool = False) -> None:
    """De functiehiërarchie van GEMMA (Functie-indeling naar domein) as-is: `gemma_functie` wordt de aggregatie vanaf de
    bovenliggende GEMMA-functie, die letterlijk meegaat met elke tak tot en met het domein (id's van de knopen en de
    relaties uit het model, geen wiki-eigenschappen). Met `volledig` de hele hiërarchie, om de gaten te zien."""
    import gemma

    el = gemma_data["elementen"]
    h = gemma.functiehierarchie(gemma_data)
    inhoud: set[str] = set()   # de functies met inhoud van de wiki: zelf, of als bovenliggende functie
    zelf: set[str] = set()     # de functies die als element van de wiki meegaan
    knopen: set[str] = set()
    relaties: set[str] = set()
    for bid, data in sorted(gekozen.items()):
        if bid not in ids:
            continue
        paginatype = data["beslist"]["uitkomst"].get("paginatype")
        eigen = (data.get("gemma") or {}).get("id")
        gf = data.get("gemma_functie")
        if paginatype == "bedrijfsfunctie" and eigen in el:
            inhoud.add(eigen)
            zelf.add(eigen)
            if not gf and not signalen.is_domeinfunctie(data, gemma_data):
                k, r = gemma.functie_tak(h, eigen)
                knopen |= k
                relaties |= r
        if not gf:
            continue
        if gf["id"] not in el:
            uit.fouten.append(f"{bid}: gemma_functie {gf['id']} staat niet in het ingelezen GEMMA-model")
            continue
        inhoud.add(gf["id"])
        k, r = gemma.functie_tak(h, gf["id"])
        knopen |= k
        relaties |= r
        _relatie(b, uit, gemma_relaties, "aggregation-relationship", gf["id"], ids[bid], f"{bid}#gemma_functie",
                 [(eig("indeling"), "Functie-indeling naar domein"), (eig("bronnen"), "; ".join(gf.get("bronnen", []))),
                  (eig("vindplaats"), gf.get("vindplaats", ""))],
                 sleutel=f"{(sleutels or {}).get(bid, bid)}#gemma_functie", relatie_id=gf.get("gemma_relatie"))
        uit.indelingen += 1
    if volledig:
        knopen = set(h["onder"]) | {k for kinderen in h["onder"].values() for k, _ in kinderen}
        relaties = {rid for kinderen in h["onder"].values() for _, rid in kinderen}
    for i in sorted(knopen):
        if i not in ids.values():
            _stub(b, el[i])
    for rid in sorted(relaties):
        g = gemma_data["relaties"][rid]
        _relatie(b, uit, gemma_relaties, g["type"], g["bron"], g["doel"], f"gemma_functie#{rid}", [],
                 naam=g.get("naam", ""), relatie_id=rid)
    functies = {i for i, e in el.items() if e["type"] == "business-function"}
    met_inhoud = set()
    for i in inhoud:
        met_inhoud |= gemma.functie_tak(h, i)[0]
    uit.functiehierarchie = (len(functies), len(functies & met_inhoud), len(functies & (knopen | zelf)))


def _gemma_specialisaties(b: Bouwer, uit: Uitkomst, gemma_data: dict, gekozen: dict, ids: dict, gemma_relaties: dict,
                          sleutels: dict[str, str] | None = None) -> None:
    """`gemma_generiek`: een specialisatie naar een generiek GEMMA-element, dat letterlijk meegaat."""
    for bid, data in sorted(gekozen.items()):
        generiek = data.get("gemma_generiek")
        if not generiek or bid not in ids:
            continue
        g = gemma_data["elementen"].get(generiek["id"])
        atype = data["beslist"]["uitkomst"]["archimate_type"]
        if g is None:
            uit.fouten.append(f"{bid}: gemma_generiek {generiek['id']} staat niet in het ingelezen GEMMA-model")
            continue
        if g["type"] != atype:
            uit.fouten.append(f"{bid}: gemma_generiek {g['naam']} is een {g['type']}, het begrip een {atype}: een "
                              "specialisatie heeft hetzelfde type. Leg dit voor aan de redacteur.")
            continue
        if g["id"] not in ids.values():
            _stub(b, g)
        indeling = "Procesindeling naar soort werk" if atype == "business-process" else "Specialisatie van een generiek GEMMA-element"
        _relatie(b, uit, gemma_relaties, "specialization-relationship", ids[bid], g["id"], f"{bid}#gemma_generiek",
                 [(eig("indeling"), indeling), (eig("onderbouwing"), generiek.get("onderbouwing", ""))],
                 sleutel=f"{(sleutels or {}).get(bid, bid)}#gemma_generiek")
        uit.specialisaties.append(f"{data['begrip']} → {g['naam']}")


def _kwaliteitsdoelen(b: Bouwer, uit: Uitkomst, gemma_data: dict, gekozen: dict, ids: dict, gemma_relaties: dict,
                      sleutels: dict[str, str] | None = None) -> None:
    """`kwaliteitsdoelen` van een beleidskader: een invloed *geeft grondslag aan* met de sterkte naar het
    GEMMA-kwaliteitsdoel, dat letterlijk meegaat."""
    for bid, data in sorted(gekozen.items()):
        if bid not in ids:
            continue
        for k in data.get("kwaliteitsdoelen") or []:
            g = gemma_data["elementen"].get(k["id"])
            if g is None or g["type"] != "goal":
                uit.fouten.append(f"{bid}: kwaliteitsdoel {k['id']} staat niet in het ingelezen GEMMA-model")
                continue
            _stub(b, g)
            _relatie(b, uit, gemma_relaties, "influence-relationship", ids[bid], g["id"], f"{bid}#kwaliteitsdoel:{g['id']}",
                     [(eig("onderbouwing"), k["onderbouwing"])], naam="geeft grondslag aan",
                     sleutel=f"{(sleutels or {}).get(bid, bid)}#kwaliteitsdoel:{g['id']}",
                     attributen={"strength": k["sterkte"]})
            uit.kwaliteitsdoelen.append(f"{data['begrip']} → {g['naam']} ({k['sterkte']})")


# De paginatypen die altijd in een indeling vallen (kennismodel). Een levensloopproces, een generiek bedrijfsproces (met
# een generiek object als kernobject) en een bedrijfsinteractie vallen ook in de Beleidsdomeinindeling, onder het
# beleidsdomein van hun kernobject: daarboven staat in de Procesindeling naar kernobject niets.
BELEIDSDOMEIN_TYPEN = km.paginatypen_in("Beleidsdomeinindeling")
DOMEIN_TYPEN = km.paginatypen_in("Functie-indeling naar domein")
CAPABILITYKAART_TYPEN = km.paginatypen_in(CAPABILITYKAART)
DOELGROEP_TYPEN = km.paginatypen_in("Doelgroepindeling")
GRONDSLAGINDELING = "Grondslagindeling"
DOELGROEPINDELING = "Doelgroepindeling"


def _indelingen(b: Bouwer, uit: Uitkomst, gemma_data: dict, gekozen: dict, ids: dict, gemma_relaties: dict,
                sleutels: dict[str, str] | None = None, beleidsdomeinen: dict[str, dict] | None = None) -> None:
    """Aggregaties vanuit de GEMMA-groepering van de Beleidsdomeinindeling en de Functie-indeling naar domein, en vanuit
    de groeperingen van de wiki voor de Grondslagindeling en de Doelgroepindeling; een beleidsdomein dat GEMMA niet kent
    wordt een nieuwe groepering onder het taakveld. De beschrijving uit het register van beleidsdomeinen wordt de documentatie van een nieuwe groepering, en
    bij een GEMMA-groepering een wiki-eigenschap: de documentatie van GEMMA blijft."""
    nieuwe: dict[str, str] = {}
    nieuwe_regelgeving: dict[str, str] = {}
    nieuwe_doelgroepen: dict[str, str] = {}
    register = beleidsdomeinen or {}

    def aggregatie(groep_id: str, element: str, indeling: str, bid: str, gemma_groep: dict | None = None) -> None:
        if gemma_groep is not None and groep_id not in ids.values():
            _stub(b, gemma_groep)
        _relatie(b, uit, gemma_relaties, "aggregation-relationship", groep_id, element, f"{bid}#{indeling}",
                 [(eig("indeling"), indeling)], sleutel=f"{(sleutels or {}).get(bid, bid)}#{indeling}")
        uit.indelingen += 1

    for bid, data in sorted(gekozen.items()):
        if bid not in ids:
            continue
        paginatype = data["beslist"]["uitkomst"].get("paginatype")
        element = ids[bid]
        beleidsdomein = data.get("beleidsdomein")
        procesniveau = data["beslist"]["uitkomst"].get("procesniveau")
        kern = (gekozen.get(data.get("kernobject")) or {}).get("beslist", {}).get("uitkomst", {})
        bovenaan = paginatype == "bedrijfsinteractie" or (paginatype == "bedrijfsproces" and (
            procesniveau == "levensloopproces"
            or (procesniveau == "bedrijfsproces" and kern.get("objectniveau") == "generiek")))
        if (paginatype in BELEIDSDOMEIN_TYPEN or bovenaan) and beleidsdomein:
            groep = _vind_groepering(gemma_data, "Beleidsdomein", beleidsdomein)
            if groep is None:
                if beleidsdomein not in nieuwe:
                    gid = vast_id("groepering", "beleidsdomein", beleidsdomein)
                    nieuwe[beleidsdomein] = gid
                    taakveld = data.get("taakveld")
                    el = ET.Element("element", {XSI: "archimate:Grouping", "name": beleidsdomein, "id": gid})
                    bd = register.get(beleidsdomein) or {}
                    if bd.get("beschrijving"):
                        ET.SubElement(el, "documentation").text = "\n\n".join(bd["beschrijving"])
                    _eigenschappen(el, [("GEMMA type", "Beleidsdomein"), (eig("id"), f"beleidsdomein:{beleidsdomein}"),
                                        *b.gemeen("nieuw"), (eig("taakveld"), taakveld or ""),
                                        (eig("bronnen"), "; ".join(bd.get("bronnen", [])))])
                    b.eigen_map("other", ["Beleidsdomeinindeling", taakveld] if taakveld else ["Beleidsdomeinindeling"]).objecten.append(el)
                    uit.groeperingen_nieuw.append(f"{beleidsdomein} (taakveld {taakveld or '—'})")
                    ouder = _vind_taakveld(gemma_data, taakveld) if taakveld else None
                    if ouder is not None:
                        _stub(b, ouder)
                        _relatie(b, uit, gemma_relaties, "aggregation-relationship", ouder["id"], gid,
                                 f"beleidsdomein:{beleidsdomein}", [(eig("indeling"), "Beleidsdomeinindeling")])
                aggregatie(nieuwe[beleidsdomein], element, "Beleidsdomeinindeling", bid)
            else:
                aggregatie(groep["id"], element, "Beleidsdomeinindeling", bid, groep)
                bd = register.get(beleidsdomein) or {}
                if bd.get("beschrijving") and groep["id"] not in b.beschreven:
                    b.beschreven.add(groep["id"])
                    obj = next((o for m in b.wortel.values() for o in _alle_objecten(m) if o.get("id") == groep["id"]), None)
                    if obj is not None:
                        _eigenschappen(obj, [(eig("beschrijving"), "\n\n".join(bd["beschrijving"])),
                                             (eig("bronnen"), "; ".join(bd.get("bronnen", [])))])
        if paginatype in DOMEIN_TYPEN and paginatype != "product" and not signalen.is_domeinfunctie(data, gemma_data):
            # een dienst of functie onder domeinniveau: de aggregatie vanaf de (bovenliggende) functie, een relatie in
            # de beoordeling; een product en een functie op domeinniveau hangen aan de domeingroepering
            if not data.get("gemma_functie") and not any(
                    r["soort"] == "aggregatie" and r["naar"] == bid and ids.get(van)
                    and gekozen[van]["beslist"]["uitkomst"].get("paginatype") == "bedrijfsfunctie"
                    for van in gekozen for r in gekozen[van].get("relaties", [])):
                uit.overgeslagen.append(f"{data['begrip']}: geen plaats in de Functie-indeling naar domein (geen "
                                        "(bovenliggende) functie in deze export)")
        elif paginatype in DOMEIN_TYPEN and data.get("domein"):
            groep = _vind_groepering(gemma_data, None, data["domein"], "Domeinen")
            if groep is None:
                uit.overgeslagen.append(f"{data['begrip']}: domein '{data['domein']}' bestaat niet als groepering in GEMMA")
            else:
                aggregatie(groep["id"], element, "Functie-indeling naar domein", bid, groep)
        if paginatype in CAPABILITYKAART_TYPEN and data.get("domein") and not any(
                r["soort"] == "aggregatie" and r["naar"] == bid and ids.get(van)
                and gekozen[van]["beslist"]["uitkomst"].get("paginatype") == "capability"
                for van in gekozen for r in gekozen[van].get("relaties", [])):
            # een capability hangt aan de domeingroepering; een deelcapability aan haar capability (een relatie)
            groep = _vind_groepering(gemma_data, None, data["domein"], "Domeinen")
            if groep is None:
                uit.overgeslagen.append(f"{data['begrip']}: domein '{data['domein']}' bestaat niet als groepering in GEMMA")
            else:
                aggregatie(groep["id"], element, CAPABILITYKAART, bid, groep)
        naam = km.grondslaggroep(data) if paginatype == "beleidskader" else None
        if naam:
            if naam not in nieuwe_regelgeving:
                gid = vast_id("groepering", "regelgeving", naam)
                nieuwe_regelgeving[naam] = gid
                el = ET.Element("element", {XSI: "archimate:Grouping", "name": naam, "id": gid})
                brontype = km.REGELGEVER_BRONTYPE[data["regelgever"]]
                ET.SubElement(el, "documentation").text = km.BRONTYPE_OMSCHRIJVING[brontype]
                _eigenschappen(el, [(eig("id"), f"regelgeving:{naam}"), (eig("brontype"), brontype), *b.gemeen("nieuw")])
                b.eigen_map("other", [GRONDSLAGINDELING]).objecten.append(el)
                uit.groeperingen_nieuw.append(f"{naam} ({GRONDSLAGINDELING})")
            aggregatie(nieuwe_regelgeving[naam], element, GRONDSLAGINDELING, bid)
        if paginatype in DOELGROEP_TYPEN and data.get("doelgroep"):
            doelgroep = data["doelgroep"]
            if doelgroep not in km.DOELGROEPEN:
                uit.overgeslagen.append(f"{data['begrip']}: '{doelgroep}' is geen doelgroep van de {DOELGROEPINDELING}")
            else:
                naam = doelgroep.capitalize()
                if naam not in nieuwe_doelgroepen:
                    gid = vast_id("groepering", "doelgroep", naam)
                    nieuwe_doelgroepen[naam] = gid
                    el = ET.Element("element", {XSI: "archimate:Grouping", "name": naam, "id": gid})
                    ET.SubElement(el, "documentation").text = km.DOELGROEP_OMSCHRIJVING[doelgroep]
                    _eigenschappen(el, [("GEMMA type", "Doelgroep"), (eig("id"), f"doelgroep:{naam}"),
                                        *b.gemeen("nieuw")])
                    b.eigen_map("other", [DOELGROEPINDELING]).objecten.append(el)
                    uit.groeperingen_nieuw.append(f"{naam} ({DOELGROEPINDELING})")
                aggregatie(nieuwe_doelgroepen[naam], element, DOELGROEPINDELING, bid)



# --- Kennismodel ---

KENNISMODEL_LAGEN = {"Strategy": "strategy", "Business": "business", "Application": "application",
                     "Technology & Physical": "technology", "Motivation": "motivation", "Other": "other"}
AMEFF_TOEGANG = {"Write": "0", "Read": "1", "Access": "2", "ReadWrite": "3"}  # zonder attribuut: Write
KENNISMODEL_GROEP = "Kennismodel"
WIKI_GROEP = "Kennismodel-wiki"
TOEGANG_NAAM = {v: k for k, v in ACCESS_TYPE.items() if k} | {"2": "toegang"}
# Typen met meer dan één concept in het kennismodel: het concept waar de wiki-relaties aan hangen.
CONCEPT_VOORKEUR = {"driver": "Beleidskader", "grouping": "Groep", "business-role": "Rol", "requirement": "Implicatie"}
# Typen die de wiki gebruikt en die ook Over GEMMA niet kent: een eigen concept in de groep Kennismodel-wiki.
WIKI_CONCEPT = {"business-interaction": (
    "Bedrijfsinteractie", "Gezamenlijk gedrag van twee of meer partijen of rollen, zoals een ketensamenwerking waarin de "
    "bedrijfsprocessen van de partijen samenkomen (GEMMA Online, Proceshiërarchie; in het GEMMA-model het element "
    "Ketensamenwerking). Het GEMMA-kennismodel kent het type (nog) niet.")}
# Laag → groep onder de groep Kennismodel; elementen van een andere laag (strategie, overig) hangen aan Kennismodel zelf.
KENNISMODEL_DEELGROEPEN = {"business": "Bedrijfsarchitectuur", "application": "Applicatiearchitectuur",
                           "technology": "Technische architectuur", "motivation": "Motivatie"}


def laad_kennismodel(pad: Path, views: list[str]) -> dict:
    """De elementen en relaties die in de genoemde views van Over GEMMA (AMEFF) voorkomen, in het formaat van
    gemma.parse_ameff, met per relatie het toegangstype en of een associatie gericht is."""
    import gemma

    model = gemma.parse_ameff(pad)
    ns = {"a": gemma.AMEFF_NS}
    root = ET.parse(pad).getroot()
    gevonden = set()
    elementen, relaties = {}, {}
    for view in root.findall("a:views/a:diagrams/a:view", ns):
        naam = view.find("a:name", ns)
        if naam is None or (naam.text or "").strip() not in views:
            continue
        gevonden.add(naam.text.strip())
        for node in view.iter(f"{{{gemma.AMEFF_NS}}}node"):
            if node.get("elementRef") in model["elementen"]:
                elementen[node.get("elementRef")] = model["elementen"][node.get("elementRef")]
        for con in view.iter(f"{{{gemma.AMEFF_NS}}}connection"):
            if con.get("relationshipRef") in model["relaties"]:
                relaties[con.get("relationshipRef")] = dict(model["relaties"][con.get("relationshipRef")])
    for r in root.findall("a:relationships/a:relationship", ns):
        if r.get("identifier") in relaties:
            relaties[r.get("identifier")]["toegang"] = AMEFF_TOEGANG.get(r.get("accessType") or "Write", "0")
            relaties[r.get("identifier")]["gericht"] = r.get("isDirected") == "true"
    relaties = {k: r for k, r in relaties.items() if r["bron"] in elementen and r["doel"] in elementen}
    alle = model["elementen"]
    driehoeken = {(r["type"], alle[r["bron"]]["type"], alle[r["doel"]]["type"]) for r in model["relaties"].values()
                  if r["bron"] in alle and r["doel"] in alle}
    return {"elementen": elementen, "relaties": relaties, "ontbrekende_views": sorted(set(views) - gevonden),
            "model_elementen": alle, "model_relatietypen": driehoeken}


def _kennismodel(b: Bouwer, uit: Uitkomst, kennismodel: dict) -> None:
    """Het kennismodel: elementen en relaties met de id's van Over GEMMA, en een groep die ze allemaal aggregeert."""
    herkomst = (eig("herkomst"), "kennismodel")
    exportdatum = [p for p in b.gemeen("kennismodel") if p[0] != eig("herkomst")]

    def eigen(e: dict) -> list[tuple[str, str]]:
        return [(k, v) for k, v in e["eigenschappen"].items() if not k.startswith(PREFIX + " ")]

    laag_van: dict[str, str] = {}
    el_van: dict[str, ET.Element] = {}
    rel_van: dict[str, ET.Element] = {}
    for eid, e in sorted(kennismodel["elementen"].items()):
        el = ET.Element("element", {XSI: xsi_type(e["type"]), "name": e["naam"], "id": eid})
        if e["documentatie"]:
            ET.SubElement(el, "documentation").text = e["documentatie"]
        _eigenschappen(el, [*eigen(e), (eig("id"), f"kennismodel:{eid}"), herkomst, *exportdatum])
        laag = KENNISMODEL_LAGEN.get(e["map"].split(" / ")[0], bovenste_map(e["type"]))
        laag_van[eid] = laag
        el_van[eid] = el
        b.eigen_map(laag, [KENNISMODEL_GROEP]).objecten.append(el)
        uit.kennismodel_elementen += 1
    for rid, r in sorted(kennismodel["relaties"].items()):
        attrs = {XSI: xsi_type(r["type"])}
        if r["naam"]:
            attrs["name"] = r["naam"]
        attrs.update({"id": rid, "source": r["bron"], "target": r["doel"]})
        if r["type"] == "access-relationship":
            attrs["accessType"] = r["toegang"]
        if r["type"] == "association-relationship" and r["gericht"]:
            attrs["directed"] = "true"
        el = ET.Element("element", attrs)
        if r["documentatie"]:
            ET.SubElement(el, "documentation").text = r["documentatie"]
        _eigenschappen(el, [*eigen(r), (eig("id"), f"kennismodel:{rid}"), herkomst, *exportdatum])
        rel_van[rid] = el
        b.eigen_map("relations", [KENNISMODEL_GROEP]).objecten.append(el)
        uit.kennismodel_relaties += 1

    def groep(gid: str, naam: str, documentatie: str) -> None:
        el = ET.Element("element", {XSI: "archimate:Grouping", "name": naam, "id": gid})
        ET.SubElement(el, "documentation").text = documentatie
        _eigenschappen(el, [(eig("id"), f"kennismodel:{naam}"), herkomst, *exportdatum])
        b.eigen_map("other", [KENNISMODEL_GROEP]).objecten.append(el)

    def aggregeer(van: str, naar: str) -> None:
        rid = vast_id("relatie", "kennismodel", van, naar)
        rel = ET.Element("element", {XSI: "archimate:AggregationRelationship", "id": rid, "source": van, "target": naar})
        _eigenschappen(rel, [(eig("id"), f"kennismodel#{naar}"), herkomst, *exportdatum])
        b.relatie_ids.add(rid)
        b.eigen_map("relations", [KENNISMODEL_GROEP]).objecten.append(rel)

    gid = vast_id("groepering", "kennismodel")
    wiki_gid = vast_id("groepering", "kennismodel", "wiki")
    groep(gid, KENNISMODEL_GROEP,
          "Het GEMMA-kennismodel (Over GEMMA): de ArchiMate-concepten die GEMMA gebruikt, in groepen per architectuurlaag.")
    deel = {laag: vast_id("groepering", "kennismodel", laag) for laag in KENNISMODEL_DEELGROEPEN}
    for laag, naam in KENNISMODEL_DEELGROEPEN.items():
        if any(l == laag for l in laag_van.values()):
            groep(deel[laag], naam, f"Kennismodel: de concepten van de {naam.lower()}. Selecteer de groep of haar elementen.")
            aggregeer(gid, deel[laag])
    for eid in sorted(kennismodel["elementen"]):
        aggregeer(deel.get(laag_van[eid], gid), eid)
    _kennismodel_wiki(b, uit, kennismodel, wiki_gid, gid, groep, aggregeer, eigen, [herkomst, *exportdatum],
                      el_van, rel_van)


def _concept(kennismodel: dict, e: km.Elementtype) -> tuple[str, dict, bool, bool]:
    """Het concept van een elementtype: (id, concept, staat in een view, staat in Over GEMMA). Het concept met de GEMMA-naam
    van het type, anders de voorkeur (CONCEPT_VOORKEUR), anders het enige van dat ArchiMate-type; zonder: een eigen concept
    van de wiki met een vast id."""
    for bron, in_view in ((kennismodel["elementen"], True), (kennismodel["model_elementen"], False)):
        kandidaten = sorted(((i, c) for i, c in bron.items() if c["type"] == e.archimate_type), key=lambda x: x[1]["naam"])
        keuze = ([k for k in kandidaten if k[1]["naam"] == e.naam]
                 or [k for k in kandidaten if k[1]["naam"] == CONCEPT_VOORKEUR.get(e.archimate_type)]
                 or (kandidaten if len(kandidaten) == 1 else []))
        if keuze:
            return keuze[0][0], keuze[0][1], in_view, True
    naam, documentatie = WIKI_CONCEPT.get(e.archimate_type, (e.naam, e.definitie))
    return (vast_id("kennismodel-wiki", e.archimate_type, e.sleutel),
            {"naam": naam, "documentatie": documentatie, "map": "", "eigenschappen": {}, "type": e.archimate_type},
            False, False)


def _kennismodel_wiki(b: Bouwer, uit: Uitkomst, kennismodel: dict, wiki_gid: str, gid: str, groep, aggregeer, eigen,
                      gemeen: list[tuple[str, str]], el_van: dict, rel_van: dict) -> None:
    """Het kennismodel van de wiki (tools/kennismodel.py), in de groep Kennismodel-wiki: een concept per elementtype, een
    relatie per toegestaan relatietype (met de eigenschappen kernrelatie en in Over GEMMA) en een groepering per indeling.
    Een concept of relatie dat Over GEMMA al heeft, behoudt zijn id en krijgt de eigenschappen erbij."""
    concept: dict[str, str] = {}  # elementtype-sleutel → id van het concept
    namen: dict[str, str] = {}
    for e in km.ELEMENTTYPEN:
        i, c, _, in_og = _concept(kennismodel, e)
        concept[e.sleutel], namen[i] = i, c["naam"]
        if i in el_van:
            el = el_van[i]
        else:
            el = ET.Element("element", {XSI: xsi_type(e.archimate_type), "name": c["naam"], "id": i})
            if c["documentatie"]:
                ET.SubElement(el, "documentation").text = c["documentatie"]
            _eigenschappen(el, [*eigen(c), (eig("id"), f"kennismodel:{i}"), (eig("herkomst"), "kennismodel-wiki"), *gemeen[1:]])
            laag = KENNISMODEL_LAGEN.get(c["map"].split(" / ")[0], bovenste_map(e.archimate_type))
            b.eigen_map(laag, [KENNISMODEL_GROEP]).objecten.append(el)
            el_van[i] = el
        _eigenschappen(el, [(eig("in Over GEMMA"), "ja" if in_og else "nee")])
        if not in_og:
            uit.kennismodel_wiki.append(f"elementtype {e.naam} ({e.archimate_type})")
    aggregeer(gid, wiki_gid)
    gerealiseerd = 0
    for r in km.RELATIES:
        if r.bron not in concept or r.doel not in concept:
            continue
        rtype = relatie_archimate(r.soort)[0]
        # één relatie per paar elementtypen, ook bij toegang: het toegangstype hoort bij de relatie in het inhoudelijk
        # model; een relatie uit Over GEMMA houdt haar id en toegangstype, een nieuwe is lezen-schrijven
        toegang = ACCESS_TYPE["lezen-schrijven"] if rtype == "access-relationship" else None
        bestaand = next((i for i, x in rel_van.items()
                         if (x.get(XSI), x.get("source"), x.get("target")) == (xsi_type(rtype), concept[r.bron], concept[r.doel])),
                        None)
        rid = bestaand or vast_id("relatie", "kennismodel-wiki", r.soort, concept[r.bron], concept[r.doel], toegang or "")
        if bestaand:
            el = rel_van[rid]
            toegang = el.get("accessType", "0") if toegang is not None else None
        else:
            attrs = {XSI: xsi_type(rtype), "id": rid, "source": concept[r.bron], "target": concept[r.doel]}
            if toegang is not None:
                attrs["accessType"] = toegang
            if "(gericht)" in r.soort:
                attrs["directed"] = "true"
            el = ET.Element("element", attrs)
            namen_tekst = (f" Namen: {', '.join(f'{n} ({km.toegangstype(n)})' if toegang else n for n in r.namen)}."
                           if r.namen else "")
            ET.SubElement(el, "documentation").text = (
                f"{namen[concept[r.bron]]} → {namen[concept[r.doel]]}." + namen_tekst + (f" {r.toelichting}" if r.toelichting else ""))
            _eigenschappen(el, [(eig("id"), f"kennismodel-wiki#{r.soort}:{r.bron}>{r.doel}:{toegang or ''}"),
                                (eig("herkomst"), "kennismodel-wiki"), *gemeen[1:]])
            b.eigen_map("relations", [KENNISMODEL_GROEP, WIKI_GROEP]).objecten.append(el)
            b.relatie_ids.add(rid)
            rel_van[rid] = el
        _eigenschappen(el, [(eig("kernrelatie"), "ja" if r.kern else "nee"),
                            (eig("in Over GEMMA"), "ja" if r.over_gemma else "nee")])
        gerealiseerd += 1
        if not r.over_gemma:
            uit.kennismodel_wiki.append(f"relatie {km.kale_soort(r.soort)} {namen[concept[r.bron]]} → "
                                        f"{namen[concept[r.doel]]}{' (' + TOEGANG_NAAM[toegang] + ')' if toegang else ''}")
    for i in km.INDELINGEN:
        gid_i = vast_id("groepering", "kennismodel", "indeling", i.naam)
        el = ET.Element("element", {XSI: "archimate:Grouping", "name": i.naam, "id": gid_i})
        ET.SubElement(el, "documentation").text = (
            f"Indeling van {i.wat}, naar {i.waarnaar}. Opbouw: {i.niveaus}. Groepering: {i.groepering}; {i.in_archi}.")
        in_og = i.groepering == "GEMMA"
        _eigenschappen(el, [(eig("id"), f"kennismodel-wiki#indeling:{i.naam}"), (eig("herkomst"), "kennismodel-wiki"),
                            *gemeen[1:], (eig("in Over GEMMA"), "ja" if in_og else "nee")])
        b.eigen_map("other", [KENNISMODEL_GROEP, WIKI_GROEP]).objecten.append(el)
        aggregeer(wiki_gid, gid_i)
        for sleutel in i.typen:
            aggregeer(gid_i, concept[sleutel])
        if not in_og:
            uit.kennismodel_wiki.append(f"indeling {i.naam}")
    groep(wiki_gid, WIKI_GROEP, "Het kennismodel van de wiki (tools/kennismodel.py): een concept per elementtype, een relatie "
                                "per toegestaan relatietype en de indelingen. Eigenschap kernrelatie: de relatie die het "
                                "kenmerk van het type waarmaakt. Eigenschap in Over GEMMA: ja of nee.")
    for sleutel in concept:
        aggregeer(wiki_gid, concept[sleutel])
    uit.kennismodel_wiki_aantal = (len(concept), gerealiseerd, len(km.INDELINGEN))


def _alle_objecten(m: Map):
    yield from m.objecten
    for kind in m.mappen.values():
        yield from _alle_objecten(kind)


def _indeling_van(obj: ET.Element) -> str | None:
    return next((p.get("value") for p in obj.findall("property") if p.get("key") == eig("indeling")), None)


def _zonder_plaats(b: Bouwer, gekozen: dict, ids: dict) -> list[str]:
    """De elementen die in geen enkele indeling staan (alles wordt ingedeeld, geen wezen). Een
    element staat in een indeling als een aggregatie met een indeling naar haar wijst of als zij een specialisatie met een
    indeling heeft. Een levensloopproces, een generiek bedrijfsproces en een bedrijfsinteractie staan in de
    Beleidsdomeinindeling."""
    geplaatst = set()
    for m in b.wortel.values():
        for r in _alle_objecten(m):
            indeling, rtype = _indeling_van(r), r.get(XSI)
            if indeling is None:
                continue
            if rtype == "archimate:AggregationRelationship":
                geplaatst.add(r.get("target"))
            elif rtype == "archimate:SpecializationRelationship":
                geplaatst.add(r.get("source"))
    zonder = []
    for bid, data in sorted(gekozen.items()):
        eid = ids.get(bid)
        if eid is None or eid in geplaatst:
            continue
        zonder.append(data["begrip"])
    return zonder


def _map_xml(m: Map, ouder: ET.Element) -> None:
    attrs = {"name": m.naam, "id": m.id}
    if m.type:
        attrs["type"] = m.type
    el = ET.SubElement(ouder, "folder", attrs)
    for kind in sorted(m.mappen.values(), key=lambda x: (x.naam.lower(), x.id)):
        _map_xml(kind, el)
    for obj in sorted(m.objecten, key=lambda x: x.get("id")):
        el.append(obj)
    if m.documentatie:
        ET.SubElement(el, "documentation").text = m.documentatie
    _eigenschappen(el, list(m.eigenschappen.items()))


def _serialiseer(b: Bouwer, gemma_bron: str) -> bytes:
    ET.register_namespace("xsi", XSI_NS)
    ET.register_namespace("archimate", ARCHIMATE_NS)
    naam = f"CONCEPT – {PREFIX}" if b.concept else PREFIX
    model = ET.Element(f"{{{ARCHIMATE_NS}}}model", {"name": naam, "id": vast_id("model"), "version": "5.0.0"})
    for soort in BOVENSTE:
        _map_xml(b.wortel[soort], model)
    ET.SubElement(model, "purpose").text = ("Export van de wiki gemma-archimate-model (GEMMA-kenniswerkplek) voor import "
                                            "in het GEMMA-model; zie de skill gemma-archimate-model-archimate-export.")
    _eigenschappen(model, [(eig("exportdatum"), b.tijdstempel), (eig("soort export"), "concept" if b.concept else "definitief"),
                           (eig("GEMMA-bron"), gemma_bron)])
    profielen = b.gemma.get("model", {}).get("profielen", {})
    for pid in sorted(b.profielen):
        p = profielen[pid]
        ET.SubElement(model, "profile", {"name": p["naam"], "id": p["id"], "conceptType": p["concept"]})
    ET.indent(model, space="  ")
    return ET.tostring(model, encoding="UTF-8", xml_declaration=True) + b"\n"


# --- Rapport en CLI ---


def rapport_md(uit: Uitkomst, tijdstempel: str, gemma_bron: str, concept: bool) -> str:
    regels = [f"# Export naar Archi ({'concept' if concept else 'definitief'})", "",
              f"Exportdatum: {tijdstempel}. GEMMA-bron: {gemma_bron}. Elementen: {len(uit.gekoppeld)} gekoppeld aan GEMMA, "
              f"{len(uit.referenties)} alleen een verwijzing, {len(uit.nieuw)} nieuw. Relaties: {uit.relaties_gekoppeld} gekoppeld, {uit.relaties_nieuw} nieuw, "
              f"{len(uit.overgeslagen)} overgeslagen. Indelingen: {uit.indelingen} aggregaties vanuit een groepering, "
              f"{len(uit.specialisaties)} specialisaties naar een GEMMA-element.", ""]
    if uit.functiehierarchie[0]:
        totaal, inhoud, mee = uit.functiehierarchie
        regels += ["## Dekking van de overgenomen indelingen", "",
                   f"Functie-indeling naar domein (de functiehiërarchie van GEMMA): {inhoud} van {totaal} functies hebben "
                   f"inhoud van de wiki, zelf of eronder. In de export {mee} functies "
                   + ("(de hele hiërarchie, `--volledig`)." if uit.volledig else
                      "(elke gebruikte tak tot en met het domein; `--volledig` neemt de hele hiërarchie mee)."), ""]
    if uit.kennismodel_elementen:
        regels += [f"Kennismodel: {uit.kennismodel_elementen} elementen en {uit.kennismodel_relaties} relaties uit Over GEMMA, "
                   f"samengebracht in de groep {KENNISMODEL_GROEP} met een groep per laag (map Other / {PREFIX} / {KENNISMODEL_GROEP}).", ""]
    if uit.kennismodel_wiki_aantal[0]:
        c, r, i = uit.kennismodel_wiki_aantal
        regels += ["## Kennismodel-wiki", "",
                   f"Het kennismodel van de wiki: {c} elementtypen, {r} relaties en {i} indelingen, in de groep {WIKI_GROEP}. "
                   "Wat Over GEMMA niet kent, is een kandidaat voor een terugmelding over het kennismodel:", ""]
        regels += [f"- {x}" for x in uit.kennismodel_wiki] + [""]
    if uit.niet_in_over_gemma:
        regels += ["## Relaties van elementen die Over GEMMA niet kent", "",
                   "Gebruikt in de elementen, in het kennismodel van de wiki, maar niet in Over GEMMA.", ""]
        regels += [f"- {b} {r} {d}: {n}×" for (b, r, d), n in sorted(uit.niet_in_over_gemma.items())] + [""]
    if uit.weggelaten:
        regels += ["## Weggelaten relaties", "",
                   "Relaties uit de beoordelingen die niet in het kennismodel van de wiki staan; ze gaan niet mee.", ""]
        regels += [f"- {x}" for x in uit.weggelaten] + [""]
    if uit.samengevoegd:
        regels += ["## Samengevoegde toegangsrelaties", "",
                   "Per paar elementen één toegangsrelatie: de handelingen of verantwoordelijkheden uit de beoordeling, en het "
                   "toegangstype van de relatie in de export.", ""]
        regels += [f"- {x}" for x in uit.samengevoegd] + [""]
    if uit.referenties:
        regels += ["## Alleen een verwijzing: BO's uit de export van het GEMMA-GGM-model", "",
                   "De GEMMA-match van deze wiki-elementen is een bedrijfsobject uit de export van het GEMMA-GGM-model "
                   "(tools/gemma_ggm_export.py). Het GEMMA-element gaat letterlijk mee; naam en definitie van de wiki "
                   "gaan niet mee. Relaties en indelingen verwijzen ernaar.", ""]
        regels += [f"- {e['naam']} ({e['gemma_naam']})" for e in sorted(uit.referenties, key=lambda e: e["naam"].lower())] + [""]
    gewijzigd = [e for e in uit.gekoppeld if e["naam"] != e["gemma_naam"] or e["definitie_gewijzigd"]]
    if gewijzigd:
        regels += ["## Wijzigt een GEMMA-element", "", "| Begrip | Naam in GEMMA | Definitie gewijzigd |", "|---|---|---|"]
        regels += [f"| {e['naam']} | {e['gemma_naam']} | {'ja' if e['definitie_gewijzigd'] else 'nee'} |" for e in gewijzigd]
        regels.append("")
    if uit.specialisaties:
        regels += ["## Specialisaties naar een GEMMA-element", "",
                   "Het GEMMA-element gaat letterlijk mee, zonder wiki-eigenschappen; er wordt niets in gewijzigd.", ""]
        regels += [f"- {x}" for x in sorted(uit.specialisaties)] + [""]
    if uit.kwaliteitsdoelen:
        regels += ["## Kwaliteitsdoelen", "",
                   "Beleidskaders die grondslag geven aan een kwaliteitsdoel van GEMMA (invloed, met de sterkte). Het "
                   "kwaliteitsdoel gaat letterlijk mee.", ""]
        regels += [f"- {x}" for x in sorted(uit.kwaliteitsdoelen)] + [""]
    if uit.groeperingen_nieuw:
        regels += ["## Nieuwe groeperingen", "",
                   "Groeperingen die GEMMA niet kent, in de map van de wiki: beleidsdomeinen (onder het GEMMA-taakveld als "
                   "dat bestaat), de groepen van de Grondslagindeling en de doelgroepen.", ""]
        regels += [f"- {x}" for x in sorted(uit.groeperingen_nieuw)] + [""]
    if uit.data_objecten:
        regels += ["## Data-objecten", "",
                   "Afgeleid uit de GGM-match van het element, in de applicatielaag van de wiki.", ""]
        regels += [f"- {x}" for x in sorted(uit.data_objecten)] + [""]
    if uit.zonder_grondslag:
        regels += ["## Zonder grondslag", "",
                   "UPL-diensten zonder landelijke wettelijke grondslag: geen wettelijke taak, teruggemeld aan de "
                   "procesarchitectuur en niet geëxporteerd (elementpaginas/overig/zonder-grondslag.md).", ""]
        regels += [f"- {x}" for x in uit.zonder_grondslag] + [""]
    if uit.nieuw:
        regels += ["## Nieuw in GEMMA", ""] + [f"- {e['naam']}" for e in sorted(uit.nieuw, key=lambda e: e["naam"].lower())] + [""]
    if uit.overgeslagen:
        regels += ["## Overgeslagen relaties", ""] + [f"- {o}" for o in uit.overgeslagen] + [""]
    return "\n".join(regels)


def rapport_compact(rapport: str) -> str:
    """De kop van het rapport en per sectie het aantal regels; de volledige tekst staat in het rapportbestand."""
    kop, secties, huidig = [], [], None
    for regel in rapport.splitlines():
        if regel.startswith("## "):
            huidig = [regel[3:], 0]
            secties.append(huidig)
        elif huidig is None:
            kop.append(regel)
        elif regel.strip():
            huidig[1] += 1
    return "\n".join(kop).rstrip() + "\n\n" + "\n".join(f"- {naam}: {n} regel(s)" for naam, n in secties) \
        + "\n(volledig rapport: --rapport)"


def main(argv: list[str] | None = None) -> int:
    import gemma

    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--concept", action="store_true", help="Ook review, alleen om te bekijken")
    parser.add_argument("--uit", type=Path, help="Ander uitvoerbestand")
    parser.add_argument("--check", action="store_true", help="Alleen de voorwaarden controleren")
    parser.add_argument("--rapport", action="store_true", help="Het volledige rapport tonen (standaard: kop en tellingen)")
    parser.add_argument("--volledig", action="store_true",
                        help="Van een overgenomen indeling de hele indeling meenemen, niet alleen de gebruikte takken")
    parser.add_argument("--wiki", type=Path, default=WIKI_ROOT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)

    gemma_data = gemma.laad(gam_gemeen.model_json(args.wiki, "gemma"))
    fouten = controleer(args.wiki, gemma_data)
    wiki_yaml = paths.load_wiki_yaml(args.wiki)
    gemma_bron = (wiki_yaml.get("gemma") or {}).get("bron", "")
    tijdstempel = datetime.now().isoformat(timespec="seconds")
    begrippen = {bid: data for bid, (_, data) in beoordeling.alle(args.wiki, wiki_yaml).items()}
    log = (args.wiki / "log.md").read_text(encoding="utf-8") if (args.wiki / "log.md").exists() else ""
    beleidsdomeinen = {x["beleidsdomein"]: x for x in beoordeling.laad(args.wiki / BELEIDSDOMEINEN).get("beleidsdomeinen", [])} \
        if (args.wiki / BELEIDSDOMEINEN).exists() else None
    vorige = vorige_typen(args.wiki / EXPORT)
    kennismodel = None
    km_config = wiki_yaml.get("kennismodel") or {}
    if km_config:
        km_pad = paths.find_repo_root(args.wiki) / "sources" / "modellen" / f"{km_config['bron']}.xml"
        if km_pad.exists():
            kennismodel = laad_kennismodel(km_pad, km_config["views"])
            fouten += [f"kennismodel: view '{v}' staat niet in {km_pad.name}" for v in kennismodel["ontbrekende_views"]]
        else:
            fouten.append(f"kennismodel: bron {km_pad} ontbreekt (wiki.yaml kennismodel.bron)")
    uit = Uitkomst() if fouten else bouw(gemma_data, begrippen, gemma_bron, tijdstempel, args.concept, log, wiki_yaml,
                                         vorige, kennismodel, beleidsdomeinen, args.volledig)
    fouten += uit.fouten
    fouten += [f"{naam}: geen plaats in een indeling (elk element staat in minstens één indeling)" for naam in uit.zonder_plaats]
    for f in fouten:
        print(f"fout: {f}")
    if fouten:
        print(f"{len(fouten)} fout(en): er is niets geschreven.")
        return 1
    rapport = rapport_md(uit, tijdstempel, gemma_bron, args.concept)
    if args.check:
        print(rapport if args.rapport else rapport_compact(rapport))
        print("Voorwaarden in orde; er is niets geschreven.")
        return 0
    doel = args.uit or args.wiki / (CONCEPT if args.concept else EXPORT)
    doel.parent.mkdir(parents=True, exist_ok=True)
    doel.write_bytes(uit.xml)
    if not args.concept and not args.uit:
        gam_gemeen.schrijf_gegenereerd(args.wiki / RAPPORT, rapport, TOOL)
    print(rapport if args.rapport else rapport_compact(rapport))
    print(f"Geschreven: {doel}")
    return 0


if __name__ == "__main__":
    # Het rapport bevat pijltjes; de Windows-console (cp1252) kan die niet afdrukken.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
