"""Dekking van de wiki softwarecatalogus (plan, blok 5): is de keten van bron naar specificatie compleet en heel?

Controles (fout = exitcode 1):
  1. Elk issue van de momentopname heeft precies één bronduiding met precies één geldige categorie, of valt in een
     overgeslagen functionaliteitgroep (plan: IBD wensen, Management informatie).
  2. Elk document en elk model in `bronnen/` heeft een bronduiding.
  3. Elke specificatie heeft per eis een status; elke eis van het PvE staat in een specificatie of is overgeslagen.
  4. Elk goedgekeurd issue (en elk vervallen issue) staat in een specificatie, of in `docs/issues.md`.
  5. Elke specificatie heeft een bronlink; elke eis heeft acceptatiecriteria. Staan de criteria in clusters (`## Acceptatiecriteria`, `#### C1 Naam`),
     dan noemt elke eis haar criteria met een link, en hoort elk criterium bij minstens één eis.
  6. Alle relatieve links (en ankers) in de wiki wijzen naar iets dat bestaat.

Meldingen (geen fout): criteria zonder verwijzing (een besluit van de redacteur, AGENTS.md, Specificaties) en criteria
die een issue citeren dat niet goedgekeurd of vervallen is.

Gebruik: uv run python wikis/softwarecatalogus/tools/dekking.py [--datum JJJJ-MM-DD]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote

import yaml

WIKI_ROOT = Path(__file__).resolve().parents[1]
CATEGORIEEN = {"goedgekeurd", "vervallen", "twijfel", "niet-goedgekeurd", "geen-specificatie"}
STATUSSEN = {"baseline", "voorgesteld", "vastgesteld"}
# Functionaliteitgroepen die blok 3 en 4 overslaan (plan, besluiten van de redacteur 2026-12-01 en 2026-12-02), als
# PvE-nummers. Voor issues: IBD wensen, Management informatie en de overige niet-functionele eisen (93 hoort bij
# GIV-Gemeenten). GT inkoop wensen en Commen Ground wensen hebben geen specificatie (blok 4), wel (Commen
# Ground) bronduidingen.
OVERGESLAGEN_ISSUES = set(range(49, 63))
# Pagina's zonder proces, dus zonder swimlane (besluit van de redacteur, 2026-12-03).
ZONDER_SWIMLANE = {"niet-functioneel", "ux", "giv-gemeenten"}
OVERGESLAGEN_SPEC = OVERGESLAGEN_ISSUES | {28, 29, 47, 48}
# Pagina's zonder eisen; de UX-richtlijnen en UX-teksten horen bij eis 88 op de pagina ux (besluit van de redacteur, 2026-12-14).
GEEN_EISEN = {"begrippen", "afbeelding-op-het-giv", "eisen-aan-het-logisch-model", "data-migratie-omzetting", "procesoverzicht", "ux-formulier-richtlijnen", "ux-vormgeving", "ux-teksten", "leeswijzer", "testdatabase"}
# Gegenereerde pagina met een eis tussen andere koppen `###`: alleen een kop met een nummer is een eis.
ALLEEN_GENUMMERDE_EISEN = {"giv-gemeenten"}
LINK_RE = re.compile(r"!?\[[^\]\n]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
KOP_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
EIS_KOP_RE = re.compile(r"^###\s+(\S+)\s+(.+?)\s*$")
RIJ_RE = re.compile(r"^\|\s*(.+?)\s*\|\s*(.*?)\s*\|\s*$")
# Een criterium in een cluster, en de link ernaar in de lijst van een eis.
CLUSTER_KOP_RE = re.compile(r"^#### (C\d+ .+?)\s*$")
CLUSTER_LINK_RE = re.compile(r"^\[[^\]]*\bC\d+ [^\]]+\]\(([^)#]*)#(c\d+-[^)]*)\)$")
ISSUE_LINK_RE = re.compile(r"bronduidingen/issues/(\d+)\.md")


@dataclass
class Resultaat:
    fouten: list[str] = field(default_factory=list)
    meldingen: list[str] = field(default_factory=list)
    cijfers: dict[str, int] = field(default_factory=dict)

    def fout(self, tekst: str) -> None:
        self.fouten.append(tekst)

    def melding(self, tekst: str) -> None:
        if tekst not in self.meldingen:
            self.meldingen.append(tekst)


# --- Lezen ---


def frontmatter(tekst: str) -> dict:
    """De YAML-kop van een pagina; leeg als die ontbreekt."""
    if not tekst.startswith("---\n"):
        return {}
    kop = tekst.split("\n---", 1)[0][4:]
    data = yaml.safe_load(kop)
    return data if isinstance(data, dict) else {}


def zonder_codeblokken(tekst: str) -> str:
    """De tekst met de regels binnen ``` ``` ``` vervangen door lege regels (regelnummers blijven kloppen)."""
    uit, binnen = [], False
    for regel in tekst.splitlines():
        if regel.lstrip().startswith("```"):
            binnen = not binnen
            uit.append("")
        else:
            uit.append("" if binnen else regel)
    return "\n".join(uit)


def slug(kop: str) -> str:
    """GitHub-anker van een kop: inline-opmaak weg, kleine letters, leestekens weg, spaties naar streepjes."""
    kop = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", kop)
    kop = re.sub(r"[`*_~]|<[^>]+>", lambda m: "_" if m.group() == "_" else "", kop).lower()
    uit = []
    for teken in kop:
        if teken in " -":
            uit.append("-")
        elif teken == "_" or unicodedata.category(teken)[0] in "LN":
            uit.append(teken)
    return "".join(uit)


def ankers(tekst: str) -> set[str]:
    """Alle ankers van de koppen in een Markdown-tekst, met -1, -2 bij dubbele koppen."""
    gezien: dict[str, int] = {}
    uit = set()
    for regel in zonder_codeblokken(tekst).splitlines():
        m = KOP_RE.match(regel)
        if not m:
            continue
        basis = slug(m.group(2))
        n = gezien.get(basis, 0)
        gezien[basis] = n + 1
        uit.add(basis if n == 0 else f"{basis}-{n}")
    return uit


def pve_ids(pve_markdown: str) -> list[str]:
    """De ID's (kolom ID) uit de tabel onder `## PvE` in de Markdown-omzetting van het PvE."""
    blok = pve_markdown.split("## PvE", 1)[1].split("\n## ", 1)[0]
    rijen = [r for r in blok.splitlines() if r.startswith("|")]
    kolommen = [k.strip() for k in rijen[0].strip("|").split("|")]
    kolom = kolommen.index("ID")
    return [r.strip("|").split("|")[kolom].strip() for r in rijen[2:]]


def pve_nummer(id_: str) -> int | None:
    """Het geheel getal van een PvE-ID: 12a → 12."""
    m = re.match(r"\d+", id_)
    return int(m.group()) if m else None


# --- Controles ---


def issue_pve(issues: dict[int, dict], nummer: int) -> int | None:
    """Het PvE-nummer van een issue, bij een sub-issue dat van zijn bovenliggende issue."""
    issue = issues[nummer]
    if issue.get("project") and issue["project"].get("PvE") is not None:
        return int(issue["project"]["PvE"])
    ouder = (issue.get("parent") or {}).get("number")
    return issue_pve(issues, ouder) if ouder in issues else None


def lees_bronduidingen(wiki: Path, res: Resultaat) -> dict[int, dict]:
    """Nummer → kop van elke bronduiding van een issue; meldt een kop zonder geldige categorie of met een fout nummer."""
    uit: dict[int, dict] = {}
    for pad in sorted((wiki / "bronduidingen" / "issues").glob("*.md")):
        kop = frontmatter(pad.read_text(encoding="utf-8"))
        rel = pad.relative_to(wiki)
        if str(kop.get("issue")) != pad.stem:
            res.fout(f"{rel}: veld issue ({kop.get('issue')}) klopt niet met de bestandsnaam")
            continue
        if kop.get("categorie") not in CATEGORIEEN:
            res.fout(f"{rel}: categorie {kop.get('categorie')!r} is niet één van {sorted(CATEGORIEEN)}")
        uit[int(pad.stem)] = kop
    return uit


def controleer_issues(wiki: Path, datum: str, res: Resultaat) -> dict[int, dict]:
    """Controle 1. Geeft de koppen van de bronduidingen terug."""
    issues = {i["number"]: i for i in json.loads((wiki / "bronnen/github" / datum / "issues.json").read_text("utf-8"))}
    koppen = lees_bronduidingen(wiki, res)
    overgeslagen = 0
    for nummer in sorted(issues):
        pve = issue_pve(issues, nummer)
        if nummer in koppen:
            continue
        if pve in OVERGESLAGEN_ISSUES:
            overgeslagen += 1
        else:
            res.fout(f"issue #{nummer} (PvE {pve}) heeft geen bronduiding en valt niet in een overgeslagen groep")
    for nummer in sorted(set(koppen) - set(issues)):
        res.fout(f"bronduidingen/issues/{nummer}.md: issue komt niet voor in de momentopname {datum}")
    res.cijfers["issues in de momentopname"] = len(issues)
    res.cijfers["issues met bronduiding"] = len(set(koppen) & set(issues))
    res.cijfers["issues overgeslagen"] = overgeslagen
    for categorie in sorted(CATEGORIEEN):
        res.cijfers[f"  categorie {categorie}"] = sum(1 for k in koppen.values() if k.get("categorie") == categorie)
    return koppen


def controleer_bronnen(wiki: Path, res: Resultaat) -> None:
    """Controle 2: een bronduiding per document, model en richtlijn in `bronnen/` en per testronde in `testbevindingen/`, behalve bij een opgevolgde versie: een map
    die een nieuwere versie in het veld `vorige` van haar manifest noemt (de bronduiding ging over naar de nieuwe map)."""
    for plek, soort in (("bronnen/documenten", "documenten"), ("bronnen/modellen", "modellen"),
                        ("bronnen/richtlijnen", "richtlijnen"), ("testbevindingen", "testbevindingen")):
        if not (wiki / plek).is_dir():
            continue
        mappen = [m for m in sorted((wiki / plek).iterdir()) if m.is_dir() and m != wiki / "testbevindingen/data"]  # data/: opslag van het testgereedschap, geen testronde
        opgevolgd = {json.loads((m / "manifest.json").read_text(encoding="utf-8")).get("vorige")
                     for m in mappen if (m / "manifest.json").is_file()}
        for map_ in mappen:
            if map_.name not in opgevolgd and not (wiki / "bronduidingen" / soort / f"{map_.name}.md").is_file():
                res.fout(f"{plek}/{map_.name}: geen bronduiding in bronduidingen/{soort}/")
    # Het GEMMA-model en het GIV staan in de gedeelde bronnen; hun bronduiding hoort bij `bronnen:` en heeft geen map.
    if not (wiki / "bronduidingen/documenten/pve-bijlage-1-2.md").is_file():
        res.fout("bronduidingen/documenten/pve-bijlage-1-2.md ontbreekt (bronduiding van het PvE)")


def secties(tekst: str) -> list[tuple[str, str, list[str]]]:
    """(ID, titel, regels) per eis (kop `### <id> <titel>`) van een specificatiepagina."""
    uit: list[tuple[str, str, list[str]]] = []
    clusters = False
    for regel in zonder_codeblokken(tekst).splitlines():
        if regel.startswith("## "):
            uit.append(("", "", []))  # sluit de vorige eis af; deze groepskop is geen eis
            clusters = regel.startswith("## Acceptatiecriteria")  # de koppen `###` hieronder zijn clusters, geen eisen
        m = None if clusters else EIS_KOP_RE.match(regel)
        if m:
            uit.append((m.group(1), m.group(2), []))
        elif uit:
            uit[-1][2].append(regel)
    return [s for s in uit if s[0]]


def kenmerken(regels: list[str]) -> dict[str, str]:
    """Kenmerk → waarde uit de tabel van een eis (kolommen Kenmerk en Waarde)."""
    uit = {}
    for regel in regels:
        if regel.startswith("**Acceptatiecriteria"):
            break
        m = RIJ_RE.match(regel)
        if m and m.group(1) not in ("Kenmerk", "---") and not set(m.group(1)) <= set("-"):
            uit[m.group(1)] = m.group(2)
    return uit


def criteria(regels: list[str]) -> list[str]:
    """De criteria (lijstitems) tussen `**Acceptatiecriteria**` en `**Conflicten**`; elk als één regel."""
    uit, binnen = [], False
    for regel in regels:
        if regel.startswith("**Acceptatiecriteria"):
            binnen = True
        elif regel.startswith("**Conflicten"):
            break
        elif binnen and re.match(r"\s*[-*]\s+", regel):
            uit.append(re.sub(r"^\s*[-*]\s+", "", regel))
    return uit


def controleer_clusters(paginas: dict[Path, tuple[str, list[tuple[str, str, list[str]]]]], wiki: Path, res: Resultaat) -> int:
    """Controle 5 voor criteria in clusters: elke code één keer per sectie, en elk criterium bij minstens één eis, ook van een andere pagina. Geeft het aantal criteria."""
    genoemd = {((pad.parent / unquote(m.group(1))).resolve() if m.group(1) else pad.resolve(), m.group(2))
               for pad, (_, eisen) in paginas.items() for _, _, regels in eisen for c in criteria(regels) if (m := CLUSTER_LINK_RE.match(c))}
    aantal = 0
    for pad, (tekst, _) in paginas.items():
        rel, gezien = pad.relative_to(wiki), set()
        for regel in zonder_codeblokken(tekst).splitlines():
            if regel.startswith("## "):
                gezien = set()
            if not (m := CLUSTER_KOP_RE.match(regel)):
                continue
            aantal += 1
            code = m.group(1).split()[0]
            if code in gezien:
                res.fout(f"{rel}: criterium {code} komt meer dan eens voor")
            gezien.add(code)
            if (pad.resolve(), slug(m.group(1))) not in genoemd:
                res.fout(f"{rel}: criterium {m.group(1)} staat bij geen enkele eis")
    return aantal


def controleer_specificaties(wiki: Path, koppen: dict[int, dict], res: Resultaat) -> tuple[dict[str, set[int]], set[str]]:
    """Controles 3, 4 en 5. Geeft per specificatiepagina de issues terug die zij noemt (in links), en de eis-ID's."""
    genoemd: dict[str, set[int]] = {}
    in_spec: set[str] = set()
    paginas: dict[Path, tuple[str, list[tuple[str, str, list[str]]]]] = {}
    n_eisen = n_criteria = zonder_verwijzing = afgeleid = 0
    statussen: dict[str, int] = {}
    for pad in sorted((wiki / "specificaties").rglob("*.md")):
        if pad.stem in GEEN_EISEN:
            continue
        tekst = pad.read_text(encoding="utf-8")
        rel = pad.relative_to(wiki)
        kop = frontmatter(tekst)
        genoemd[pad.stem] = {int(n) for n in ISSUE_LINK_RE.findall(tekst)}
        if "bronduidingen/modellen/softwarecatalogus-archi" not in tekst and "bronduidingen/documenten/" not in tekst:
            res.fout(f"{rel}: geen enkele bronlink naar een bronduiding")
        if pad.stem not in ZONDER_SWIMLANE and not re.search(r"!\[[^\]]*\]\([^)]*-proces\.svg\)", tekst):
            res.fout(f"{rel}: geen swimlane (SVG uit processen/)")
        eisen = secties(tekst)
        if pad.stem in ALLEEN_GENUMMERDE_EISEN:
            eisen = [e for e in eisen if e[0][:1].isdigit()]
        if not eisen:
            res.fout(f"{rel}: geen eisen (koppen `### <id> <titel>`)")
        paginas[pad] = (tekst, eisen)
        for id_, titel, regels in eisen:
            if not kenmerken(regels) and any(r.startswith("Uitgewerkt in ") for r in regels):
                continue  # verwijzing naar de eis op een andere pagina
            n_eisen += 1
            in_spec.add(id_)
            waar = f"{rel} eis {id_}"
            k = kenmerken(regels)
            # Een toelichting tussen haakjes mag (bijvoorbeeld "voorgesteld (gebruikersaccounts: baseline)").
            status = k.get("Status", "").split(" (", 1)[0]
            if status not in STATUSSEN:
                res.fout(f"{waar}: status {status!r} is niet één van {sorted(STATUSSEN)}")
            statussen[status] = statussen.get(status, 0) + 1
            for sleutel in ("Prioriteit", "Herkomst", "Bronnen", "Omschrijving", "Informatiemodel"):
                if not k.get(sleutel):
                    res.fout(f"{waar}: kenmerk {sleutel} ontbreekt of is leeg")
            if not any(s.startswith("PvE ") for s in k):
                res.fout(f"{waar}: geen rij `PvE <nr>` met de PvE-tekst")
            lijst = criteria(regels)
            if not lijst:
                res.fout(f"{waar}: geen acceptatiecriteria")
            for c in lijst:
                if CLUSTER_LINK_RE.match(c):
                    continue  # geteld bij zijn cluster, met de bronnen daar
                n_criteria += 1
                heeft_link = "bronduidingen/" in c
                heeft_afgeleid = "afgeleid" in c.lower()
                afgeleid += heeft_afgeleid
                if not heeft_link and not heeft_afgeleid:
                    zonder_verwijzing += 1
                if heeft_afgeleid:  # een afgeleid criterium mag naar de Inzichten van elke bronduiding verwijzen
                    continue
                for nummer in sorted(set(ISSUE_LINK_RE.findall(c))):
                    categorie = koppen.get(int(nummer), {}).get("categorie")
                    if categorie not in ("goedgekeurd", "vervallen"):
                        res.melding(f"{waar}: criterium (niet afgeleid) citeert #{nummer} ({categorie})")
        if "pve" in kop:
            ontbreekt = {str(p) for p in kop["pve"]} - {s[0] for s in eisen}
            if ontbreekt:
                res.fout(f"{rel}: frontmatter noemt PvE {sorted(ontbreekt)} zonder eis op de pagina")
    n_criteria += controleer_clusters(paginas, wiki, res)
    res.cijfers["eisen in specificaties"] = n_eisen
    for status in sorted(statussen):
        res.cijfers[f"  status {status}"] = statussen[status]
    res.cijfers["acceptatiecriteria"] = n_criteria
    res.cijfers["  waarvan afgeleid"] = afgeleid
    res.cijfers["  waarvan zonder verwijzing (besluit van de redacteur)"] = zonder_verwijzing
    return genoemd, in_spec


def controleer_pve_dekking(wiki: Path, datum: str, in_spec: set[str], res: Resultaat) -> None:
    """Controle 3, tweede helft: elke eis van het PvE staat in een specificatie of is overgeslagen."""
    pve = next((wiki / "bronnen/github" / datum / "pve").glob("*.md"))
    ids = pve_ids(pve.read_text("utf-8"))
    overgeslagen = [i for i in ids if i not in in_spec and pve_nummer(i) in OVERGESLAGEN_SPEC]
    for id_ in ids:
        if id_ not in in_spec and pve_nummer(id_) not in OVERGESLAGEN_SPEC:
            res.fout(f"PvE {id_} staat in geen specificatie en is niet overgeslagen")
    for id_ in sorted(in_spec - set(ids)):
        res.fout(f"eis {id_} in een specificatie komt niet voor in het PvE")
    for id_ in sorted(set(ids) & in_spec & {str(n) for n in OVERGESLAGEN_SPEC}):
        res.melding(f"PvE {id_} is overgeslagen volgens het plan, maar heeft toch een specificatie")
    res.cijfers["eisen in het PvE"] = len(ids)
    res.cijfers["eisen overgeslagen"] = len(overgeslagen)


def controleer_goedgekeurd(wiki: Path, koppen: dict[int, dict], genoemd: dict[str, set[int]], res: Resultaat) -> None:
    """Controle 4: elk goedgekeurd of vervallen issue staat in een specificatie, of anders in de achtergrond."""
    in_spec = set().union(*genoemd.values()) if genoemd else set()
    achtergrond = (wiki / "docs/issues.md").read_text("utf-8")
    in_achtergrond = {int(n) for n in re.findall(r"#(\d+)|issues/(\d+)\.md", achtergrond) for n in n if n}
    alleen_achtergrond = []
    for nummer, kop in sorted(koppen.items()):
        if kop.get("categorie") not in ("goedgekeurd", "vervallen") or nummer in in_spec:
            continue
        if nummer in in_achtergrond:
            alleen_achtergrond.append(nummer)
        else:
            res.fout(f"{kop['categorie']} issue #{nummer} staat in geen specificatie en niet in docs/issues.md")
    if alleen_achtergrond:
        res.melding("goedgekeurd of vervallen, wel in docs/issues.md maar niet in een specificatie (een issue "
                    f"dat ongelijk krijgt, wordt daar niet genoemd): {', '.join('#' + str(n) for n in alleen_achtergrond)}")
    res.cijfers["goedgekeurd of vervallen in een specificatie"] = sum(
        1 for n, k in koppen.items() if k.get("categorie") in ("goedgekeurd", "vervallen") and n in in_spec)
    res.cijfers["goedgekeurd of vervallen alleen in achtergrond"] = len(alleen_achtergrond)


def controleer_links(wiki: Path, res: Resultaat) -> None:
    """Controle 6: relatieve links en ankers. Externe links, `mailto:` en werkkopieën van externe sites blijven buiten."""
    paden = [p for sub in ("specificaties", "docs", "bronduidingen", "plannen") for p in (wiki / sub).rglob("*.md")]
    paden += [wiki / n for n in ("AGENTS.md", "handoff.md", "todo.md") if (wiki / n).is_file()]
    cache: dict[Path, set[str]] = {}
    n_links = 0
    for pad in sorted(paden):
        tekst = zonder_codeblokken(pad.read_text(encoding="utf-8"))
        for nr, regel in enumerate(tekst.splitlines(), 1):
            regel = re.sub(r"`[^`]*`", "", regel)
            for doel in LINK_RE.findall(regel):
                if re.match(r"[a-z][a-z0-9+.-]*:", doel, re.IGNORECASE):
                    continue
                n_links += 1
                pad_deel, _, anker = unquote(doel).partition("#")
                bestand = pad if not pad_deel else (pad.parent / pad_deel).resolve()
                waar = f"{pad.relative_to(wiki)}:{nr}"
                if not bestand.exists():
                    res.fout(f"{waar}: link naar {doel} wijst naar een bestand dat niet bestaat")
                elif anker and bestand.suffix == ".md":
                    if bestand not in cache:
                        cache[bestand] = ankers(bestand.read_text(encoding="utf-8"))
                    if anker.lower() not in cache[bestand]:
                        res.fout(f"{waar}: link naar {doel}: anker #{anker} bestaat niet")
    res.cijfers["relatieve links gecontroleerd"] = n_links


def controleer(wiki: Path, datum: str) -> Resultaat:
    res = Resultaat()
    koppen = controleer_issues(wiki, datum, res)
    controleer_bronnen(wiki, res)
    genoemd, in_spec = controleer_specificaties(wiki, koppen, res)
    controleer_pve_dekking(wiki, datum, in_spec, res)
    controleer_goedgekeurd(wiki, koppen, genoemd, res)
    controleer_links(wiki, res)
    return res


def laatste_datum(wiki: Path) -> str:
    return sorted(p.name for p in (wiki / "bronnen/github").iterdir() if p.is_dir())[-1]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--datum", help="momentopname (standaard de nieuwste)")
    ap.add_argument("--wiki", type=Path, default=WIKI_ROOT)
    args = ap.parse_args(argv)
    res = controleer(args.wiki, args.datum or laatste_datum(args.wiki))
    for sleutel, waarde in res.cijfers.items():
        print(f"{sleutel}: {waarde}")
    for m in res.meldingen:
        print(f"(melding) {m}")
    for f in res.fouten:
        print(f"FOUT {f}")
    print(f"dekking: {len(res.fouten)} fout(en), {len(res.meldingen)} melding(en)")
    return 1 if res.fouten else 0


if __name__ == "__main__":
    sys.exit(main())
