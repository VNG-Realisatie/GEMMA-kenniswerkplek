"""Testdatabase van de wiki softwarecatalogus: `werkwijze/testdatabase/testdatabase.yaml` is de bron; de pagina `specificaties/testdatabase/testdatabase.md` en de beginstand voor de bouwer `specificaties/testdatabase/testdatabase.json` worden eruit gegenereerd.

De YAML gebruikt de ids van het GIV-Gemeenten (`werkwijze/informatiemodel/*.yaml`). De controle meldt een soort, gegeven of relatie die het model niet kent, een waarde buiten de waardenlijst, een relatie tussen soorten die zij niet verbindt, te veel waarden of relaties, en in de beginstand een verplicht gegeven of verplichte relatie die ontbreekt. Ook de testregels in de voorstellen (`werkwijze/indikken/`) en in de eisen (`specificaties/eisen/`) worden gecontroleerd: elk criterium (`#### C1 Naam`) heeft een testblok, elk account, adres en e-mailadres staat in de testdatabase, en elk schuingedrukt schermlabel staat op UX-teksten.

Opdrachten:
  controleer  (standaard) alles controleren, ook of pagina en JSON nog bij de YAML en het model horen; exitcode 1 bij een fout
  render      de pagina en de JSON schrijven (met --controleer: alleen vergelijken)

`tools/informatiemodel.py render` draait deze controle en render mee, zodat een wijziging van het model de testdatabase niet ongemerkt laat afwijken.

Gebruik: uv run python wikis/softwarecatalogus/tools/testdatabase.py [controleer|render [--controleer]]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import informatiemodel  # noqa: E402

WIKI_ROOT = informatiemodel.WIKI_ROOT
YAML_PAD = "werkwijze/testdatabase/testdatabase.yaml"
PAGINA = "specificaties/testdatabase/testdatabase.md"
JSON_PAD = "specificaties/testdatabase/testdatabase.json"
TESTREGELS = ("werkwijze/indikken", "specificaties/eisen")
MARKERING = "<!-- Gegenereerd uit werkwijze/testdatabase/testdatabase.yaml met tools/testdatabase.py render; niet met de hand bewerken. -->"
# Accounts in een testregel die geen account in de testdatabase zijn: een venster zonder account, en een testrapport van de bouwer.
VASTE_TESTERS = {"Bezoeker", "Testrapport"}
TABEL_SLEUTELS = {"type", "naam", "extern", "noot", "standaard", "objecten"}
SECTIE_SLEUTELS = {"kop", "invoer", "tekst", "tabellen", "notities", "personen"}
OBJECT_SLEUTELS = {"id", "soort", "gegevens", "relaties", "verbindt", "noot"}
DUUR = re.compile(r"^(-?)P(?:(\d+)Y)?(?:(\d+)M)?(?:(\d+)D)?$")
DATUM = re.compile(r"^\d{4}-\d{2}-\d{2}$")
KOP_RE = re.compile(r"^#### (C\d+) ", re.M)
BLOK_RE = re.compile(r"<dl><dd>.*?</dd></dl>", re.S)


# Het informatiemodel, voor zover de testdatabase het nodig heeft


@dataclass
class Index:
    begrippen: dict[str, dict]
    waarden: dict[str, set[str]]  # waardenlijst-id -> toegestane waarden, in kleine letters

    @classmethod
    def van(cls, model: informatiemodel.Model) -> "Index":
        begrippen = model.per_id()
        waarden = {}
        for b in begrippen.values():
            if b["soort"] == "waardenlijst":
                # Een waarde telt ook als de definitie van de lijst haar noemt (Documenttype noemt zijn waarden alleen daar).
                waarden[b["id"]] = {w["naam"].lower() for w in begrippen.values() if w.get("van") == b["id"] and w["soort"] == "waarde"} | {
                    d.strip().lower() for d in re.split(r"[,.(]| en ", b["definitie"])}
        return cls(begrippen, waarden)

    def voorouders(self, id_: str) -> list[str]:
        """De soort zelf en de soorten waarvan zij een specialisatie is."""
        uit = [id_]
        while self.begrippen.get(uit[-1], {}).get("soort") == "specialisatie":
            uit.append(self.begrippen[uit[-1]]["van"])
        return uit

    def attributen(self, typen: list[str]) -> dict[str, dict]:
        return {a["id"]: a for t in typen for a in self.begrippen[t].get("attributen", [])}

    def naam(self, id_: str) -> str:
        return self.begrippen[id_]["naam"]


def grenzen(kardinaliteit) -> tuple[int, int | None]:
    """(minimum, maximum of None voor veel); wat nog niet beslist is (`?`), telt als 0 of veel."""
    k = str(kardinaliteit or "open")
    if k == "1":
        return 1, 1
    m = re.match(r"^([01?])\.\.([1*?])$", k)
    return (1 if m and m.group(1) == "1" else 0), (1 if m and m.group(2) == "1" else None)


# De testdatabase


@dataclass
class Object:
    id: str
    tabel: dict
    typen: list[str]  # entiteit, specialisaties en hun voorouders
    soorten: list[str]  # alleen de specialisaties uit de YAML
    gegevens: dict  # eigen gegevens
    effectief: dict  # eigen gegevens plus standaard
    invoer: bool  # een test voert het object in; niet in de beginstand
    noot: str = ""
    verbindt: dict | None = None

    @property
    def extern(self) -> bool:
        return bool(self.tabel.get("extern"))

    @property
    def beginstand(self) -> bool:
        return not self.extern and not self.invoer


@dataclass
class Relatie:
    relatie: str
    van: str
    naar: str
    gegevens: dict
    genoemd_bij: str  # het object in de YAML dat de relatie noemt
    standaard: bool = False


@dataclass
class Testdatabase:
    bron: dict
    objecten: dict[str, Object] = field(default_factory=dict)
    relaties: list[Relatie] = field(default_factory=list)
    fouten: list[str] = field(default_factory=list)

    def personen(self, invoer: bool | None = None):
        for s in self.bron["secties"]:
            if invoer is None or bool(s.get("invoer")) == invoer:
                yield from s.get("personen", [])


def kort(id_: str) -> str:
    return id_.split()[-1].lower()


def lijst(waarde) -> list:
    return waarde if isinstance(waarde, list) else [waarde]


def controleer_waarde(idx: Index, waar: str, attr: dict, waarde) -> list[str]:
    _, max_ = grenzen(attr.get("kardinaliteit"))
    if isinstance(waarde, list) and max_ == 1:
        return [f"{waar}: {attr['naam']} heeft één waarde, geen lijst"]
    fouten = []
    for w in lijst(waarde):
        soort = attr.get("type")
        if soort == "waardenlijst":
            if str(w).lower() not in idx.waarden.get(attr["waardenlijst"], set()):
                fouten.append(f"{waar}: {w!r} is geen {attr['naam']} in het GIV-Gemeenten")
        elif soort == "ja/nee":
            if not isinstance(w, bool):
                fouten.append(f"{waar}: {attr['naam']} is ja/nee (true of false), niet {w!r}")
        elif soort == "datum":
            if not (isinstance(w, str) and (DATUM.match(w) or DUUR.match(w))):
                fouten.append(f"{waar}: {attr['naam']} is een datum (2026-10-02) of een duur ten opzichte van de testdag (-P30D), niet {w!r}")
        elif soort in ("getal", "bedrag"):
            if not isinstance(w, (int, float)) or isinstance(w, bool):
                fouten.append(f"{waar}: {attr['naam']} is een getal, niet {w!r}")
        elif not isinstance(w, str) or not w.strip():
            fouten.append(f"{waar}: {attr['naam']} is tekst, niet {w!r}")
    return fouten


def controleer_gegevens(idx: Index, waar: str, toegestaan: dict[str, dict], gegevens) -> list[str]:
    if not isinstance(gegevens, dict):
        return [f"{waar}: gegevens is een tabel van attribuut-id naar waarde"]
    fouten = []
    for sleutel, waarde in gegevens.items():
        if sleutel not in toegestaan:
            fouten.append(f"{waar}: gegeven {sleutel!r} bestaat niet bij deze soort in het GIV-Gemeenten")
        else:
            fouten += controleer_waarde(idx, waar, toegestaan[sleutel], waarde)
    return fouten


def vul_in(waarde, id_: str):
    if isinstance(waarde, list):
        return [vul_in(w, id_) for w in waarde]
    return waarde.replace("{kort}", kort(id_)) if isinstance(waarde, str) else waarde


def kant(idx: Index, relatie: dict, typen: list[str]) -> str | None:
    """`van` of `naar`: aan welke kant van de relatie een object met deze typen staat; bij een relatie naar de eigen soort de van-kant."""
    if relatie["van"] in typen:
        return "van"
    if relatie["naar"] in typen:
        return "naar"
    return None


def lees(idx: Index, bron: dict) -> Testdatabase:
    """Lees de YAML in en controleer haar tegen het informatiemodel."""
    db = Testdatabase(bron)
    fouten = db.fouten
    genoemd: list[tuple[Object, str, object, bool]] = []  # (object, relatie-id, verwijzing, standaard)
    for sectie in bron["secties"]:
        if set(sectie) - SECTIE_SLEUTELS:
            fouten.append(f"sectie {sectie.get('kop')}: onbekende sleutels {sorted(set(sectie) - SECTIE_SLEUTELS)}")
        for tabel in sectie.get("tabellen", []):
            type_ = tabel.get("type")
            if set(tabel) - TABEL_SLEUTELS:
                fouten.append(f"tabel {type_}: onbekende sleutels {sorted(set(tabel) - TABEL_SLEUTELS)}")
            if idx.begrippen.get(type_, {}).get("soort") != "entiteit":
                fouten.append(f"tabel {type_!r}: geen entiteit in het GIV-Gemeenten")
                continue
            if tabel.get("naam") and tabel["naam"] not in idx.attributen([type_]):
                fouten.append(f"tabel {type_}: naam {tabel['naam']!r} is geen attribuut van {idx.naam(type_)}")
            standaard = tabel.get("standaard", {})
            for o in tabel.get("objecten", []):
                id_ = o.get("id")
                waar = f"{idx.naam(type_)} {id_}"
                if not isinstance(id_, str) or not id_.strip():
                    fouten.append(f"{idx.naam(type_)}: object zonder id")
                    continue
                if id_ in db.objecten:
                    fouten.append(f"{waar}: id komt twee keer voor")
                    continue
                if set(o) - OBJECT_SLEUTELS:
                    fouten.append(f"{waar}: onbekende sleutels {sorted(set(o) - OBJECT_SLEUTELS)}")
                soorten = o.get("soort", [])
                typen = [type_]
                for s in soorten:
                    b = idx.begrippen.get(s, {})
                    if b.get("soort") != "specialisatie" or type_ not in idx.voorouders(s):
                        fouten.append(f"{waar}: {s!r} is geen specialisatie van {idx.naam(type_)}")
                        continue
                    typen += [t for t in idx.voorouders(s) if t not in typen]
                fouten += controleer_keuzes(idx, waar, type_, [s for s in soorten if s in typen])
                attributen = idx.attributen(typen)
                eigen = dict(o.get("gegevens") or {})
                if tabel.get("naam"):
                    if tabel["naam"] in eigen:
                        fouten.append(f"{waar}: {attributen[tabel['naam']]['naam']} is de id; noem haar niet ook bij gegevens")
                    eigen[tabel["naam"]] = id_
                fouten += controleer_gegevens(idx, waar, attributen, eigen)
                effectief = dict(eigen)
                for sleutel, waarde in (standaard.get("gegevens") or {}).items():
                    if sleutel in attributen and sleutel not in effectief:
                        effectief[sleutel] = vul_in(waarde, id_)
                obj = Object(id_, tabel, typen, [s for s in soorten if s in typen], eigen, effectief, bool(sectie.get("invoer")), o.get("noot", ""), o.get("verbindt"))
                db.objecten[id_] = obj
                for rel_id, verwijzingen in (o.get("relaties") or {}).items():
                    for v in lijst(verwijzingen):
                        genoemd.append((obj, rel_id, v, False))
                for rel_id, verwijzingen in (standaard.get("relaties") or {}).items():
                    r = idx.begrippen.get(rel_id, {})
                    if r.get("soort") == "relatie" and kant(idx, r, typen) and rel_id not in (o.get("relaties") or {}):
                        for v in lijst(verwijzingen):
                            genoemd.append((obj, rel_id, v, True))
            fouten += controleer_standaard(idx, type_, standaard)
    for obj, rel_id, v, uit_standaard in genoemd:
        fouten += lees_relatie(idx, db, obj, rel_id, v, uit_standaard)
    for obj in db.objecten.values():
        if obj.verbindt is not None:
            fouten += controleer_verbindt(idx, db, obj)
    fouten += controleer_dubbel(db) + controleer_kardinaliteit(idx, db) + controleer_personen(db)
    return db


def controleer_keuzes(idx: Index, waar: str, type_: str, soorten: list[str]) -> list[str]:
    """Bij een disjuncte keuze ten hoogste één specialisatie, bij een volledige keuze minstens één."""
    fouten, keuzes = [], {}
    for b in idx.begrippen.values():
        if b["soort"] == "specialisatie" and b["van"] == type_:
            keuzes.setdefault(b["keuze"], b)
    for keuze, b in keuzes.items():
        gekozen = [s for s in soorten if idx.begrippen[s]["van"] == type_ and idx.begrippen[s]["keuze"] == keuze]
        if b.get("indeling") == "disjunct" and len(gekozen) > 1:
            fouten.append(f"{waar}: {keuze} is disjunct; kies één van {', '.join(idx.naam(s) for s in gekozen)}")
        if b.get("volledig") and not gekozen:
            fouten.append(f"{waar}: {keuze} is volledig; kies een soort")
    return fouten


def controleer_standaard(idx: Index, type_: str, standaard: dict) -> list[str]:
    onder = [type_] + [b["id"] for b in idx.begrippen.values() if b["soort"] == "specialisatie" and type_ in idx.voorouders(b["id"])]
    fouten = [f"tabel {type_}: standaard gegeven {s!r} bestaat niet bij {idx.naam(type_)} of haar specialisaties" for s in (standaard.get("gegevens") or {}) if s not in idx.attributen(onder)]
    for s in standaard.get("relaties") or {}:
        r = idx.begrippen.get(s, {})
        if r.get("soort") != "relatie" or not kant(idx, r, onder):
            fouten.append(f"tabel {type_}: standaard relatie {s!r} bestaat niet bij {idx.naam(type_)} of haar specialisaties")
    return fouten


def lees_relatie(idx: Index, db: Testdatabase, obj: Object, rel_id: str, v, uit_standaard: bool) -> list[str]:
    waar = f"{idx.naam(obj.typen[0])} {obj.id}"
    r = idx.begrippen.get(rel_id, {})
    if r.get("soort") != "relatie":
        return [f"{waar}: relatie {rel_id!r} bestaat niet in het GIV-Gemeenten"]
    deze = kant(idx, r, obj.typen)
    if not deze:
        return [f"{waar}: relatie {rel_id} verbindt {idx.naam(r['van'])} en {idx.naam(r['naar'])}, niet {idx.naam(obj.typen[0])}"]
    andere = "naar" if deze == "van" else "van"
    gegevens = {}
    if isinstance(v, dict):
        gegevens = {k: w for k, w in v.items() if k != "met"}
        v = v.get("met")
    doel = db.objecten.get(v)
    if not doel:
        return [f"{waar}: {rel_id} verwijst naar {v!r}, dat niet in de testdatabase staat"]
    fouten = []
    if r[andere] not in doel.typen:
        fouten.append(f"{waar}: {rel_id} verwijst naar {v}, dat geen {idx.naam(r[andere])} is")
    if not obj.invoer and doel.invoer:
        fouten.append(f"{waar}: {rel_id} verwijst naar {v}, dat pas een test invoert")
    attributen = {a["id"]: a for a in r.get("attributen", [])}
    fouten += controleer_gegevens(idx, f"{waar}, {rel_id} {v}", attributen, gegevens)
    if obj.beginstand and not uit_standaard:
        fouten += [f"{waar}, {rel_id} {v}: {a['naam']} is verplicht" for a in attributen.values() if grenzen(a.get("kardinaliteit"))[0] and a["id"] not in gegevens]
    van, naar = (obj.id, v) if deze == "van" else (v, obj.id)
    db.relaties.append(Relatie(rel_id, van, naar, gegevens, obj.id, uit_standaard))
    return fouten


def controleer_verbindt(idx: Index, db: Testdatabase, obj: Object) -> list[str]:
    waar = f"{idx.naam(obj.typen[0])} {obj.id}"
    v = obj.verbindt
    r = idx.begrippen.get(v.get("relatie") if isinstance(v, dict) else None, {})
    if r.get("soort") != "relatie" or r.get("relatieklasse") != obj.typen[0]:
        return [f"{waar}: verbindt noemt geen relatie met relatieklasse {idx.naam(obj.typen[0])}"]
    fouten = []
    for eind, kant_ in (("links", "van"), ("rechts", "naar")):
        doel = db.objecten.get(v.get(eind))
        if not doel:
            fouten.append(f"{waar}: {eind} {v.get(eind)!r} staat niet in de testdatabase")
        elif r[kant_] not in doel.typen:
            fouten.append(f"{waar}: {eind} {doel.id} is geen {idx.naam(r[kant_])}")
    return fouten


def controleer_dubbel(db: Testdatabase) -> list[str]:
    gezien, fouten = set(), []
    for r in db.relaties:
        sleutel = (r.relatie, r.van, r.naar)
        if sleutel in gezien:
            fouten.append(f"{r.genoemd_bij}: relatie {r.relatie} van {r.van} naar {r.naar} staat er twee keer in")
        gezien.add(sleutel)
    return fouten


def controleer_kardinaliteit(idx: Index, db: Testdatabase) -> list[str]:
    """Verplichte gegevens en relaties in de beginstand, en niet meer relaties dan het model toestaat."""
    fouten = []
    for obj in db.objecten.values():
        waar = f"{idx.naam(obj.typen[0])} {obj.id}"
        if obj.beginstand:
            for a in idx.attributen(obj.typen).values():
                if grenzen(a.get("kardinaliteit"))[0] and a["id"] not in obj.effectief:
                    fouten.append(f"{waar}: {a['naam']} is verplicht")
        for r in idx.begrippen.values():
            if r["soort"] != "relatie":
                continue
            for deze, andere in (("van", "naar"), ("naar", "van")):
                if r[deze] not in obj.typen:
                    continue
                min_, max_ = grenzen(r[f"kardinaliteit_{andere}"])
                aantal = sum(1 for x in db.relaties if x.relatie == r["id"] and getattr(x, deze) == obj.id)
                if obj.beginstand and aantal < min_:
                    fouten.append(f"{waar}: relatie {r['id']} is verplicht")
                if max_ is not None and aantal > max_:
                    fouten.append(f"{waar}: relatie {r['id']} ten hoogste {max_} keer, niet {aantal}")
    return fouten


def controleer_personen(db: Testdatabase) -> list[str]:
    accounts = {o.id for o in db.objecten.values() if o.typen[0] == "account"}
    fouten, gezien = [], set()
    for p in db.personen():
        if p["voornaam"] in accounts | gezien:
            fouten.append(f"persoon {p['voornaam']}: de voornaam is al in gebruik; kies een nieuwe")
        gezien.add(p["voornaam"])
    return fouten


# Renderen


def toon(attr: dict | None, waarde) -> str:
    if isinstance(waarde, list):
        return ", ".join(toon(attr, w) for w in waarde)
    if isinstance(waarde, bool):
        return "Ja" if waarde else "Nee"
    soort = (attr or {}).get("type")
    if soort == "datum" and isinstance(waarde, str) and DUUR.match(waarde):
        teken, j, m, d = DUUR.match(waarde).groups()
        delen = [f"{n} {enk if n == '1' else mv}" for n, enk, mv in ((j, "jaar", "jaar"), (m, "maand", "maanden"), (d, "dag", "dagen")) if n]
        return "de testdag" if not delen else " en ".join(delen) + (" geleden" if teken else " na de testdag")
    if soort in ("URL", "e-mailadres"):
        return f"`{waarde}`"
    return str(waarde)


def relatiekop(idx: Index, r: dict, deze: str) -> str:
    return r["naam"] if deze == "van" else (r.get("terugnaam") or r["naam"])


def kolommen_van(idx: Index, db: Testdatabase, tabel: dict, objecten: list[Object]):
    """De kolommen van een tabel: (kop, functie object -> cel). Gegevens en relaties die alleen uit `standaard` komen, staan in de zin eronder."""
    type_ = tabel["type"]
    kolommen = [(idx.attributen([type_])[tabel["naam"]]["naam"] if tabel.get("naam") else idx.naam(type_), lambda o: o.id)]
    keuzes = []
    for b in idx.begrippen.values():
        if b["soort"] == "specialisatie" and b["van"] == type_ and b["keuze"] not in keuzes and any(b["id"] in o.soorten for o in objecten):
            keuzes.append(b["keuze"])
    for keuze in keuzes:
        kolommen.append((keuze[0].upper() + keuze[1:], lambda o, k=keuze: ", ".join(idx.naam(s) for s in o.soorten if idx.begrippen[s]["keuze"] == k)))
    if any(o.verbindt for o in objecten):
        kolommen += [("Links", lambda o: (o.verbindt or {}).get("links", "")), ("Rechts", lambda o: (o.verbindt or {}).get("rechts", ""))]
    gebruikt = {s for o in objecten for s in o.gegevens} - {tabel.get("naam")}
    volgorde = [type_] + [b["id"] for b in idx.begrippen.values() if b["soort"] == "specialisatie" and type_ in idx.voorouders(b["id"])]
    for a in idx.attributen(volgorde).values():
        if a["id"] in gebruikt:
            kolommen.append((a["naam"], lambda o, a=a: toon(a, o.effectief[a["id"]]) if a["id"] in o.effectief else ""))
    ids = {o.id for o in objecten}
    genoemd = {(x.relatie, "van" if x.van == x.genoemd_bij else "naar") for x in db.relaties
               if x.genoemd_bij in ids and not x.standaard and not idx.begrippen[x.relatie].get("attributen")}
    relaties = [(r["id"], d) for r in idx.begrippen.values() for d in ("van", "naar") if (r["id"], d) in genoemd]  # in de volgorde van het model
    koppen: dict[str, list[tuple[str, str]]] = {}  # kop -> (relatie-id, kant van het object); dezelfde kop naar dezelfde soort is één kolom
    for rel_id, deze in relaties:
        r = idx.begrippen[rel_id]
        kop = relatiekop(idx, r, deze)
        if any(relatiekop(idx, idx.begrippen[q], e) == kop and idx.begrippen[q]["naar" if e == "van" else "van"] != r["naar" if deze == "van" else "van"] for q, e in relaties):
            kop = f"{kop} ({idx.naam(r['naar' if deze == 'van' else 'van'])})"
        koppen.setdefault(kop, []).append((rel_id, deze))
    for kop, groep in koppen.items():
        kolommen.append((kop, lambda o, groep=groep: ", ".join(
            x.van if d == "naar" else x.naar for rel_id, d in groep for x in db.relaties if x.relatie == rel_id and getattr(x, d) == o.id and x.genoemd_bij == o.id)))
    if tabel.get("noot"):
        kolommen.append((tabel["noot"], lambda o: o.noot))
    return kolommen


def relatietabellen(idx: Index, db: Testdatabase, tabel: dict, objecten: list[Object]) -> list[str]:
    """Een relatie met attributen (een relatieklasse) krijgt een eigen tabel, één rij per relatie."""
    ids, regels, gezien = {o.id for o in objecten}, [], []
    for x in db.relaties:
        if x.genoemd_bij in ids and idx.begrippen[x.relatie].get("attributen") and x.relatie not in gezien:
            gezien.append(x.relatie)
    for rel_id in gezien:
        r = idx.begrippen[rel_id]
        rijen = [x for x in db.relaties if x.relatie == rel_id and x.genoemd_bij in ids]
        deze = "van" if rijen[0].van == rijen[0].genoemd_bij else "naar"
        andere = "naar" if deze == "van" else "van"
        attributen = [a for a in r["attributen"] if any(a["id"] in x.gegevens for x in rijen)]
        koppen = (idx.naam(tabel["type"]), relatiekop(idx, r, deze), *(a["naam"] for a in attributen))
        regels += informatiemodel.tabel(koppen, [(getattr(x, deze), getattr(x, andere), *(toon(a, x.gegevens[a["id"]]) if a["id"] in x.gegevens else "" for a in attributen)) for x in rijen])
    return regels


def standaardzin(idx: Index, tabel: dict) -> list[str]:
    standaard = tabel.get("standaard") or {}
    if not standaard:
        return []
    type_ = tabel["type"]
    onder = [type_] + [b["id"] for b in idx.begrippen.values() if b["soort"] == "specialisatie" and type_ in idx.voorouders(b["id"])]
    attributen = idx.attributen(onder)
    delen = [f"{attributen[s]['naam']}: {toon(attributen[s], w).replace('{kort}', '<kort>')}" for s, w in (standaard.get("gegevens") or {}).items()]
    for rel_id, doelen in (standaard.get("relaties") or {}).items():
        r = idx.begrippen[rel_id]
        deze = kant(idx, r, onder)
        delen.append(f"{relatiekop(idx, r, deze)}: {', '.join(lijst(doelen))} (elke {idx.naam(r[deze])})")
    zin = f"Tenzij de tabel iets anders noemt: {'; '.join(delen)}."
    if any("{kort}" in str(w) for w in (standaard.get("gegevens") or {}).values()):
        zin += " `<kort>` is het laatste woord van de naam, in kleine letters."
    return [zin, ""]


def persoonregel(p: dict) -> str:
    naam = " ".join(filter(None, (p["voornaam"], p.get("achternaam"))))
    return f"- {naam} (`{p['voornaam'].lower()}@test.example`) {p['wat']}"


def render(idx: Index, db: Testdatabase) -> str:
    b = db.bron
    regels = ["---", "id: testdatabase", "type: specificaties", f"bijgewerkt: {b['bijgewerkt']}", "---", "", MARKERING, "", f"# {b['titel']}", ""]
    for alinea in b["inleiding"]:
        regels += [alinea, ""]
    for sectie in b["secties"]:
        regels += [f"## {sectie['kop']}", ""]
        for alinea in sectie.get("tekst", []):
            regels += [alinea, ""]
        for tabel in sectie.get("tabellen", []):
            objecten = [db.objecten[o["id"]] for o in tabel.get("objecten", []) if o.get("id") in db.objecten]
            kolommen = kolommen_van(idx, db, tabel, objecten)
            regels += informatiemodel.tabel(tuple(k for k, _ in kolommen), [tuple(f(o) for _, f in kolommen) for o in objecten])
            regels += relatietabellen(idx, db, tabel, objecten)
            regels += standaardzin(idx, tabel)
        lijstregels = [f"- {n}" for n in sectie.get("notities", [])] + [persoonregel(p) for p in sectie.get("personen", [])]
        if lijstregels:
            regels += lijstregels + [""]
    return "\n".join(regels).rstrip("\n") + "\n"


def als_json(idx: Index, db: Testdatabase) -> str:
    """De beginstand voor de bouwer, in de namen van het GIV-Gemeenten."""
    def gegevens(attributen: dict[str, dict], waarden: dict) -> dict:
        return {a["naam"]: waarden[s] for s, a in attributen.items() if s in waarden}  # in de volgorde van het model

    def object_(o: Object) -> dict:
        uit = {"id": o.id, "type": idx.naam(o.typen[0])}
        if o.soorten:
            uit["soorten"] = [idx.naam(s) for s in o.soorten]
        uit["gegevens"] = gegevens(idx.attributen(o.typen), o.effectief)
        if o.verbindt:
            uit["verbindt"] = {"relatie": relatienaam(idx, o.verbindt["relatie"]), "links": o.verbindt["links"], "rechts": o.verbindt["rechts"]}
        if o.noot:
            uit["noot"] = o.noot
        return uit

    def relatie(x: Relatie) -> dict:
        r = idx.begrippen[x.relatie]
        uit = {"relatie": relatienaam(idx, x.relatie), "van": x.van, "naar": x.naar}
        if x.gegevens:
            uit["gegevens"] = gegevens({a["id"]: a for a in r.get("attributen", [])}, x.gegevens)
        return uit

    def persoon(p: dict) -> dict:
        return {k: v for k, v in (("voornaam", p["voornaam"]), ("achternaam", p.get("achternaam")), ("e-mailadres", f"{p['voornaam'].lower()}@test.example"), ("wat", p["wat"])) if v}

    data = {
        "titel": db.bron["titel"],
        "bijgewerkt": str(db.bron["bijgewerkt"]),
        "bron": YAML_PAD,
        "uitleg": "Beginstand van de testdatabase in de namen van het GIV-Gemeenten. objecten: wat de bouwer aanmaakt; extern: wat de catalogus inleest (GEMMA) en hier alleen wordt genoemd; relaties: tussen objecten uit beide, met 'relatie' als zin van van-soort naar naar-soort; invoer: wat een test invoert. Een datum als -P30D is een duur ten opzichte van de testdag (ISO 8601).",
        "objecten": [object_(o) for o in db.objecten.values() if o.beginstand],
        "extern": [object_(o) for o in db.objecten.values() if o.extern],
        "relaties": [relatie(x) for x in db.relaties if not db.objecten[x.genoemd_bij].invoer],
        "personen": [persoon(p) for p in db.personen(invoer=False)],
        "invoer": {"objecten": [object_(o) for o in db.objecten.values() if o.invoer], "personen": [persoon(p) for p in db.personen(invoer=True)]},
    }
    return json.dumps(data, ensure_ascii=False, indent=2, default=str) + "\n"


def relatienaam(idx: Index, rel_id: str) -> str:
    r = idx.begrippen[rel_id]
    return f"{idx.naam(r['van'])} {r['naam'].lower()} {idx.naam(r['naar'])}"


def uitvoer(model: informatiemodel.Model, root: Path = WIKI_ROOT) -> tuple[dict[str, str], list[str]]:
    """(pad -> inhoud, fouten): wat `render` schrijft, en wat de controle tegen het model vond."""
    idx = Index.van(model)
    db = lees(idx, yaml.safe_load((root / YAML_PAD).read_text(encoding="utf-8")))
    if db.fouten:
        return {}, [f"testdatabase: {f}" for f in db.fouten]
    return {PAGINA: render(idx, db), JSON_PAD: als_json(idx, db)}, controleer_voorstellen(db, root)


# Testregels in de voorstellen en de eisen


def controleer_voorstel(naam: str, tekst: str, accounts: set[str], domeinen: set[str], adressen: set[str], ux: str) -> list[str]:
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
            fouten += [f"{naam} {kop.group(1)}: e-mailadres van {a!r} staat niet in de testdatabase" for a in re.findall(r"`(\w+)@test\.example", regel) if a not in adressen]
    return fouten


def controleer_voorstellen(db: Testdatabase, root: Path = WIKI_ROOT) -> list[str]:
    accounts = {o.id for o in db.objecten.values() if o.typen[0] == "account" and o.beginstand} | VASTE_TESTERS
    domeinen = {kort(o.id) for o in db.objecten.values() if o.typen[0] == "organisatie"}
    adressen = {o.id.lower() for o in db.objecten.values() if o.typen[0] == "account"} | {p["voornaam"].lower() for p in db.personen()}
    ux = (root / informatiemodel.UX_TEKSTEN).read_text(encoding="utf-8")
    fouten = []
    for p in (p for map_ in TESTREGELS for p in sorted((root / map_).glob("*.md"))):
        tekst = p.read_text(encoding="utf-8")
        if KOP_RE.search(tekst):
            fouten += controleer_voorstel(str(p.relative_to(root)), tekst, accounts, domeinen, adressen, ux)
    return fouten


def verschillen(root: Path, bestanden: dict[str, str]) -> list[str]:
    return [f"{pad} wijkt af van de YAML of het model; draai tools/testdatabase.py render." for pad, inhoud in bestanden.items() if not (root / pad).exists() or (root / pad).read_text(encoding="utf-8") != inhoud]


def schrijf(root: Path, bestanden: dict[str, str]) -> None:
    for pad, inhoud in bestanden.items():
        (root / pad).parent.mkdir(parents=True, exist_ok=True)
        (root / pad).write_text(inhoud, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("opdracht", nargs="?", default="controleer", choices=["controleer", "render"])
    ap.add_argument("--controleer", action="store_true", help="render: alleen vergelijken met wat er staat")
    args = ap.parse_args(argv)
    model = informatiemodel.laad()
    fouten = [f"informatiemodel: {f}" for f in informatiemodel.controleer_model(model)]
    if not fouten:
        bestanden, fouten = uitvoer(model)
        if args.opdracht == "render" and not args.controleer:
            schrijf(WIKI_ROOT, bestanden)
        else:
            fouten += verschillen(WIKI_ROOT, bestanden)
    print("\n".join(f"FOUT {f}" for f in fouten) or "testdatabase en voorstellen: geen fouten")
    return 1 if fouten else 0


if __name__ == "__main__":
    sys.exit(main())
