"""Neem een ingedikt voorstel over in de specificatie (werkwijze/regels/specificaties.md, Een voorstel overnemen).

Verplaatst de clusters met hun testregels uit `werkwijze/indikken/<pakket>.md` naar `## Acceptatiecriteria` op de pagina van de eisen die zij dekken, vervangt de oude criteria bij elke eis door links, zet de bronnen van de oude criteria bij het cluster, en kort het voorstel in tot de verantwoording. Tabellen en tekst tussen de oude criteria, zoals de autorisatiematrix, blijven bij de eis staan.

Schrijft niets als een oud criterium in geen rij van *Van oud naar nieuw* staat. Met de hand blijven: de punten *bij het overnemen*, open vragen voor de product owner, en een rij bij *Wijzigingen*.

Gebruik: uv run python wikis/softwarecatalogus/tools/overnemen.py <pakket> [--controleer]
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dekking import WIKI_ROOT, slug  # noqa: E402
from pakketten import PAKKETTEN  # noqa: E402

EISEN = "specificaties/eisen"
EIS_RE = re.compile(r"^### (\d+a?) (.+)$", re.M)
CRITERIUM_RE = re.compile(r"^\s*- \*\*(O\d+)\*\* (.*)$")
KOP_RE = re.compile(r"^#### (C\d+) (.+)$", re.M)
CODES_RE = re.compile(r"(\d+a?)-(O\d+(?:(?:, | en | tot en met )O\d+)*)")
BRON_RE = re.compile(r"\[([^\]]+)\]\((\.\./\.\./bronduidingen/[^)#]+)(?:#[^)]*)?\)((?: r\d+(?:, r\d+)*)?(?: ORG-B\d+)?)")
TUSSENKOP_RE = re.compile(r"^\*[^*]+\*$")
PAGINANAMEN = {"Toegangsbeveiliging": "toegangsbeveiliging", "Aanbod": "aanbod", "Niet-functioneel": "niet-functioneel", "Organisatie": "organisatie", "Gebruik": "gebruik",
               "Referentiearchitectuur": "referentiearchitectuur", "API": "api", "Beheren content en configuratie": "beheren-content-en-configuratie"}
EISLINK_RE = re.compile(rf"(?<!\[)\b({'|'.join(PAGINANAMEN)}) (\d+a?)\b(?!-O)")


def codes(tekst: str) -> list[tuple[str, str]]:
    """(eis, O-nummer) uit `63-O1, O2` en `78-O44 tot en met O48`."""
    uit = []
    for eis, reeks in CODES_RE.findall(tekst):
        vorige = None
        for scheiding, n in re.findall(r"(tot en met )?O(\d+)", reeks):
            uit += [(eis, f"O{i}") for i in range(vorige + 1 if scheiding else int(n), int(n) + 1)]
            vorige = int(n)
    return uit


def eisen(tekst: str) -> dict[str, str]:
    """Eis-ID -> titel, zonder een eis die alleen verwijst naar haar uitwerking op een andere pagina (86 bij Niet-functioneel)."""
    return {m[1]: m[2] for m in EIS_RE.finditer(tekst) if not re.match(r"\s*Uitgewerkt in ", tekst[m.end():])}


def natuurlijk(code: str) -> int:
    return int(re.search(r"\d+$", code)[0])


def bronnen(root: Path, teksten: list[str]) -> str:
    """De regel *Bronnen* van een cluster: de bronduidingen die de oude criteria noemden, met paragrafen en reacties; het PvE staat bij *Dekt*."""
    plekken: dict[str, set[str]] = {}
    for label, pad, rest in (b for t in teksten for b in BRON_RE.findall(t)):
        if "pve-bijlage-1-2" not in pad:
            plekken.setdefault(pad, set()).update(re.findall(r"§\d+(?:\.\d+)*", label), re.findall(r"r\d+|ORG-B\d+", rest))
    if not plekken:
        return "Bronnen: het PvE en besluiten van de redacteur en de product owner."
    uit = []
    for pad in sorted(plekken, key=lambda p: (["documenten", "issues"].index(p.split("/")[3]) if p.split("/")[3] in ("documenten", "issues") else 2, natuurlijk(Path(p).stem) if "/issues/" in p else 0, p)):
        bestand = root / pad.removeprefix("../../")
        kop = re.search(r"^# (.+)$", bestand.read_text(encoding="utf-8"), re.M)
        naam = f"#{Path(pad).stem}" if "/issues/" in pad else kop[1]
        plek = ", ".join(sorted(plekken[pad], key=lambda s: [int(n) for n in re.findall(r"\d+", s)]))
        uit.append(f"[{naam}]({pad})" + (f" {plek}" if plek else ""))
    return "Bronnen: " + "; ".join(uit) + "."


def criteriablok(blok: str, vervallen: set[str], links: list[str]) -> tuple[str, list[str]]:
    """Het nieuwe blok onder **Acceptatiecriteria** van een eis, en wat er naast de links bleef staan."""
    blijft, weg = [], False
    for regel in blok.strip("\n").splitlines():
        m = CRITERIUM_RE.match(regel)
        if m:
            weg = m[1] in vervallen
        elif regel.strip() and not regel.startswith("  "):
            weg = False
        if not weg:
            blijft.append(regel)
    # Een tussenkop zonder inhoud vervalt.
    inhoud = [i for i, r in enumerate(blijft) if r.strip()]
    leeg = {i for i, volgende in zip(inhoud, inhoud[1:] + [None]) if TUSSENKOP_RE.match(blijft[i]) and (volgende is None or TUSSENKOP_RE.match(blijft[volgende]))}
    rest = re.sub(r"\n{3,}", "\n\n", "\n".join(r for i, r in enumerate(blijft) if i not in leeg)).strip("\n")
    return "\n\n" + "\n\n".join(filter(None, ["\n".join(links), rest])) + "\n\n", [r for r in rest.splitlines() if r.strip()]


def neem_over(root: Path, sleutel: str) -> tuple[dict[Path, str], list[str], list[str]]:
    """(pad -> nieuwe inhoud, fouten, aandachtspunten)."""
    pakket, voorstelpad = PAKKETTEN[sleutel], root / f"werkwijze/indikken/{sleutel}.md"
    voorstel = voorstelpad.read_text(encoding="utf-8")
    if "\n## Acceptatiecriteria\n" not in voorstel:
        return {}, [f"{voorstelpad.name}: geen sectie Acceptatiecriteria; al overgenomen?"], []
    paginas = {p.stem: p.read_text(encoding="utf-8") for p in sorted((root / EISEN).glob("*.md"))}
    eis_pagina = {e: stem for stem, t in paginas.items() for e in eisen(t)}
    eis_titel = {e: titel for t in paginas.values() for e, titel in eisen(t).items()}
    eis_anker = {e: slug(f"{e} {titel}") for e, titel in eis_titel.items()}
    oud: dict[tuple[str, str], str] = {}
    for t in paginas.values():
        eis = None
        for regel in t.splitlines():
            if m := EIS_RE.match(regel):
                eis = m[1]
            if (m := CRITERIUM_RE.match(regel)) and eis and pakket.bevat(eis):
                oud[(eis, m[1])] = m[2]

    kop, rest = voorstel.split("\n## Acceptatiecriteria\n", 1)
    tekst, bij = rest.split("\n## Bij dit voorstel\n", 1)
    tekst, _, niet_ingedikt = tekst.partition("\n### Nog niet ingedikt")
    houden = set(codes(" ".join(re.findall(r"\*\*(\d+a?-O\d+)\*\*", niet_ingedikt))))
    inleiding, *clusters = re.split(r"(?m)^(?=### \d+\. )", tekst)
    namen = dict(KOP_RE.findall(tekst))
    kern = {c: n.removesuffix(" (wens)") for c, n in namen.items()}  # zo noemt een verwijzing het criterium

    naar: dict[tuple[str, str], list[str]] = {}
    for rij in bij.split("### Van oud naar nieuw", 1)[1].splitlines():
        if rij.startswith("| ") and not rij.startswith("| Oud |"):
            links, rechts = (c.strip() for c in rij.strip("|").split("|", 1))
            nieuw = [] if rechts.startswith("Verval") else [c for naam, c in re.findall(r"([^;:(]+?) \((C\d+)\b", rechts) if c in namen and naam.strip().endswith(kern[c])]
            for c in codes(links):
                naar.setdefault(c, []).extend(nieuw)
    bij_eis: dict[str, set[str]] = {}
    for (eis, _), nieuw in naar.items():
        bij_eis.setdefault(eis, set()).update(nieuw)
    fouten = [f"{e}-{o} staat in geen rij van Van oud naar nieuw" for e, o in oud if (e, o) not in naar and (e, o) not in houden]

    # De pagina van een cluster is die van de eerste eis die het dekt.
    plek, per_pagina, aandacht = {}, {}, []
    for cluster in clusters:
        dekt = re.search(r"^Dekt: .*?\((?:PvE|Niet-functioneel) (\d+a?)", cluster, re.M)
        if not dekt or dekt[1] not in eis_pagina:
            fouten.append(f"{cluster.splitlines()[0]}: geen regel Dekt met een bekende eis")
            continue
        per_pagina.setdefault(eis_pagina[dekt[1]], []).append(cluster)
        for c, naam in KOP_RE.findall(cluster):
            plek[c] = eis_pagina[dekt[1]]
            if not any(c in s for s in bij_eis.values()):  # aangevuld: er was geen oud criterium
                bij_eis.setdefault(dekt[1], set()).add(c)
                aandacht.append(f"{c} {naam}: geen oud criterium; bij eis {dekt[1]} gezet, de eerste die het cluster dekt. Klopt dat?")
    if fouten:
        return {}, fouten, []

    def link(stem: str, code: str) -> str:
        return f"{'' if plek[code] == stem else plek[code] + '.md'}#{slug(f'{code} {namen[code]}')}"

    def eislink(stem: str, eis: str) -> str:
        return f"{'' if eis_pagina[eis] == stem else eis_pagina[eis] + '.md'}#{eis_anker[eis]}"

    def omzetten(stem: str, t: str) -> str:
        """Links vanaf de specificatie, en buiten de testregels een link bij elke verwijzing."""
        t = t.replace("](../../specificaties/eisen/", "](").replace("](../../specificaties/", "](../")
        uit = []
        for deel in re.split(r"(<dl>.*?</dl>)", t, flags=re.S):
            if not deel.startswith("<dl>"):
                regels = deel.split("\n")
                for i, r in enumerate(regels):
                    if r.startswith(("#", "Dekt: ")):
                        continue
                    r = re.sub(r"\((C\d+)\)", lambda m: f"([{m[1]}]({link(stem, m[1])}))" if m[1] in namen and r[:m.start()].rstrip().endswith(kern[m[1]]) else m[0], r)
                    regels[i] = EISLINK_RE.sub(lambda m: f"[{m[0]}]({eislink(stem, m[2])})" if eis_pagina.get(m[2]) == PAGINANAMEN[m[1]] else m[0], r)
                deel = "\n".join(regels)
            uit.append(deel)
        return "".join(uit)

    def dekt_en_bronnen(stem: str, cluster: str) -> str:
        eigen = {c for c, _ in KOP_RE.findall(cluster)}
        regel = re.search(r"^Dekt: .*$", cluster, re.M)[0]
        nieuw = regel
        for eis, wens in re.findall(r"\((?:PvE|Niet-functioneel) (\d+a?)((?:, wens)?)\)", regel):
            nieuw = re.sub(rf"{re.escape(eis_titel[eis])} \((?:PvE|Niet-functioneel) {eis}{wens}\)", lambda m: f"[{eis_titel[eis]} ({eis}{wens})]({eislink(stem, eis)})", nieuw)
        return cluster.replace(regel, nieuw + "\n\n" + bronnen(root, [oud[c] for c in oud if eigen & set(naar.get(c, []))]))

    uit: dict[Path, str] = {}
    for stem in sorted({eis_pagina[e] for e, _ in oud} | set(per_pagina)):
        t = paginas[stem]
        for eis in [e for e in eisen(t) if pakket.bevat(e)]:
            begin = t.index("**Acceptatiecriteria**", t.index(f"\n### {eis} ")) + len("**Acceptatiecriteria**")
            eind = begin + re.search(r"^(?:\*\*(?:Conflicten|Open vragen)\*\*|#{2,3} )", t[begin:] + "\n## ", re.M).start()
            links = [f"- [{c} {namen[c]}]({link(stem, c)})" for c in sorted(bij_eis.get(eis, ()), key=natuurlijk)]
            blok, rest_ = criteriablok(t[begin:eind], {o for e, o in oud if e == eis and (e, o) not in houden}, links)
            if not links:
                aandacht.append(f"{stem} {eis}: geen nieuw criterium in dit pakket; noem met een link waar de eis nu staat")
            if rest_:
                aandacht.append(f"{stem} {eis}: {len(rest_)} regels bleven bij de eis staan, te beginnen met {rest_[0][:60]!r}")
            t = t[:begin] + blok + t[eind:]
        if stem in per_pagina:
            # Twee pakketten op één pagina (Aanbod): elk een eigen sectie, met een eigen reeks C-codes.
            gedeeld = sum(any(eis_pagina.get(e) == stem and p.bevat(e) for e in eis_pagina) for p in PAKKETTEN.values()) > 1
            titel = f"## Acceptatiecriteria: {pakket.naam.lower()}" if gedeeld else "## Acceptatiecriteria"
            intro = omzetten(stem, inleiding).strip("\n").replace("Een criterium is de eis, voor bouwer en product owner.", "De eisen hierboven noemen elk hun criteria; hoe je een criterium leest, staat in de [Leeswijzer](../leeswijzer.md#criteria-in-clusters).", 1)
            sectie = "\n\n".join([titel, intro] + [dekt_en_bronnen(stem, omzetten(stem, c)).strip("\n") for c in per_pagina[stem]]) + "\n"
            voor, scheiding, na = t.partition("\n## Wijzigingen\n")
            t = voor.rstrip("\n") + "\n\n" + sectie + (scheiding + na)
        uit[root / EISEN / f"{stem}.md"] = t

    aantal = sum(k not in houden for k in oud)
    doelen = ", ".join(f"[{s}](../../{EISEN}/{s}.md)" for s in per_pagina)
    titel, _, romp = kop.partition("\n")
    uit[voorstelpad] = (
        f"{titel}: verantwoording\n\nOvergenomen in de specificatie ({doelen}); de criteria en testregels staan alleen daar. Deze pagina zegt waar elk oud criterium bleef, wat is aangevuld, en welke wensen de criteria raken. "
        f"Van {aantal} naar {len(namen)} criteria in {len(clusters)} clusters; de oude tekst staat in Git.\n{romp.rstrip()}\n\n"
        + re.sub(r"(?m)^### ", "## ", bij[bij.index("### Aangevuld"):])
    )
    wacht = re.search(r"### Wacht op de product owner\n\n(.*?)\n\n### ", bij, re.S)
    if wacht and not wacht[1].startswith(("Geen", "Niets")):
        aandacht.append(f"open vragen bij de eisen zetten:\n{wacht[1]}")
    aandacht.append("met de hand: de punten *bij het overnemen* (handoff en Getoetst aan van alle voorstellen), en een rij bij Wijzigingen als de pagina die sectie heeft")
    return uit, [], aandacht


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("pakket", choices=sorted(PAKKETTEN))
    ap.add_argument("--controleer", action="store_true", help="niets schrijven, alleen melden")
    ap.add_argument("--wiki", type=Path, default=WIKI_ROOT)
    args = ap.parse_args(argv)
    bestanden, fouten, aandacht = neem_over(args.wiki, args.pakket)
    for f in fouten:
        print(f"FOUT {f}")
    if not fouten and not args.controleer:
        for pad, tekst in bestanden.items():
            pad.write_text(tekst, encoding="utf-8")
    for a in aandacht:
        print(f"- {a}")
    print(f"overnemen: {len(bestanden)} bestand(en) {'te schrijven' if args.controleer else 'geschreven'}, {len(fouten)} fout(en)")
    return 1 if fouten else 0


if __name__ == "__main__":
    sys.exit(main())
