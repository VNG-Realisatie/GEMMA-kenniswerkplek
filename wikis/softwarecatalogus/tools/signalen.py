"""Signalen per issue uit een momentopname, als werkbestand voor de beoordeling (plan, blok 2 en 3). Geen oordeel.

Per issue: PvE-nummer en projectvelden, de huidige projectstatus en wie welke status zette, wie welk label zette, wie
reageerde (met de rol op GitHub), of en door wie het issue gesloten is en met welke PR's, en de reacties met een
sleutelwoord van een akkoord, besluit of afwijzing (met citaat). Daarnaast de dekking van de eisen in het PvE.

Wie besluitnemer is, staat in de AGENTS.md van de wiki (sectie Goedkeuring), niet hier: het script noemt alleen
GitHub-namen. Het werkbestand is af te leiden uit de momentopname en staat daarom in `.work/` (niet in Git).

Gebruik: uv run python wikis/softwarecatalogus/tools/signalen.py [--datum JJJJ-MM-DD]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

WIKI_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = WIKI_ROOT.parents[1]
PROJECT = 17
PVE_KOP = "## PvE"
# Projectwaarde → ID in het PvE, waar die afwijken (besluit van de redacteur in het plan: `12.1` staat voor 12a).
PVE_ALIASSEN = {"12.1": "12a"}
AUTOMATISERING = {"github-project-automation", "github-actions"}

# Sleutelwoorden per soort. Een afwijzing gaat voor: "niet geaccepteerd" telt niet ook als akkoord.
SLEUTELWOORDEN = {
    "afwijzing": r"niet (?:akkoord|geaccepteerd|goedgekeurd)|afgekeurd|buiten scope|out of scope|vervall?\w*|vervalt"
                 r"|niet (?:meer )?nodig|dubbel|duplica\w*|wontfix|not planned|niet meer relevant",
    "akkoord": r"akkoord|goedgekeurd|goedkeur\w*|geaccepteerd|accepte(?:er|ert|ren)\w*|accepted|approved|lgtm"
               r"|(?:af)?getest|werkt (?:goed|prima)|ziet er goed uit",
    "besluit": r"besloten|besluit\w*|afgesproken|afspraak\w*",
    "automatisering": r"automation|automatisch\w*",
}
SLEUTEL_RE = {soort: re.compile(rf"\b(?:{patroon})\b", re.IGNORECASE) for soort, patroon in SLEUTELWOORDEN.items()}
CITAAT_MARGE = 160


# --- Zuivere afleidingen ---


def pve_id(waarde: object) -> str | None:
    """Het PvE-ID uit het projectveld: 30.0 → "30", 12.1 → "12a" (alias)."""
    if waarde is None:
        return None
    tekst = str(int(waarde)) if isinstance(waarde, float) and waarde.is_integer() else str(waarde)
    return PVE_ALIASSEN.get(tekst, tekst)


def pve_eisen(pve_markdown: str) -> dict[str, dict]:
    """ID → rij (kolomnaam → waarde) uit de tabel onder `## PvE` in de Markdown-omzetting van het PvE."""
    blok = pve_markdown.split(PVE_KOP, 1)[1].split("\n## ", 1)[0]
    rijen = [r for r in blok.splitlines() if r.startswith("|")]
    kolommen = [k.strip() for k in rijen[0].strip("|").split("|")]
    eisen = {}
    for rij in rijen[2:]:
        waarden = dict(zip(kolommen, (w.strip() for w in rij.strip().strip("|").split("|"))))
        if waarden.get("ID"):
            eisen[waarden["ID"]] = waarden
    return eisen


def _login(veld: dict | None) -> str:
    return (veld or {}).get("login") or "(onbekend)"


def _citaat(tekst: str, begin: int, eind: int) -> str:
    links, rechts = max(0, begin - CITAAT_MARGE), min(len(tekst), eind + CITAAT_MARGE)
    stuk = " ".join(tekst[links:rechts].split())
    return ("…" if links else "") + stuk + ("…" if rechts < len(tekst) else "")


def sleutelwoorden(tekst: str) -> list[dict]:
    """Treffers per soort met een citaat; een treffer binnen een afwijzing telt niet ook als een andere soort."""
    treffers, bezet = [], []
    for soort, regex in SLEUTEL_RE.items():
        for m in regex.finditer(tekst):
            if any(b <= m.start() < e or b < m.end() <= e for b, e in bezet):
                continue
            bezet.append((m.start(), m.end()))
            treffers.append({"soort": soort, "woord": m.group(0), "citaat": _citaat(tekst, m.start(), m.end())})
    return treffers


def _events(issue: dict, soort: str) -> list[dict]:
    return [g for g in issue["timelineItems"]["nodes"] if g["__typename"] == soort]


def statusgeschiedenis(issue: dict) -> list[dict]:
    return [{"datum": g["createdAt"], "door": _login(g.get("actor")), "van": g.get("previousStatus") or None,
             "naar": g.get("status") or None}
            for g in _events(issue, "ProjectV2ItemStatusChangedEvent") if (g.get("project") or {}).get("number") == PROJECT]


def gekoppelde_prs(issue: dict, prs: dict[tuple[str, int], dict]) -> list[dict]:
    """De PR's die het issue sluiten of ernaar verwijzen, met of ze gemerged zijn."""
    gevonden: dict[tuple[str, int], str] = {}
    for p in issue["closedByPullRequestsReferences"]["nodes"]:
        gevonden[(p["repository"]["nameWithOwner"], p["number"])] = "sluit het issue"
    for g in issue["timelineItems"]["nodes"]:
        for veld, hoe in (("closer", "sloot het issue"), ("source", "verwijst ernaar"), ("subject", "gekoppeld")):
            obj = g.get(veld)
            if obj and obj.get("__typename") == "PullRequest":
                gevonden.setdefault((obj["repository"]["nameWithOwner"], obj["number"]), hoe)
    uit = []
    for sleutel, hoe in sorted(gevonden.items()):
        pr = prs[sleutel]
        uit.append({"pr": f"{sleutel[0]}#{sleutel[1]}", "hoe": hoe, "gemerged": pr["merged"],
                    "gemerged_door": _login(pr.get("mergedBy")) if pr["merged"] else None, "titel": pr["title"]})
    return uit


def signalen_issue(issue: dict, prs: dict[tuple[str, int], dict]) -> dict:
    """Alle signalen van één issue; feiten met de GitHub-naam van wie ze veroorzaakte, zonder oordeel."""
    project = issue["project"]
    status = statusgeschiedenis(issue)
    gesloten = _events(issue, "ClosedEvent")
    reacties = [c for c in issue["comments"]["nodes"] if _login(c.get("author")) not in AUTOMATISERING]
    return {
        "nummer": issue["number"],
        "titel": issue["title"],
        "url": issue["url"],
        "pve": pve_id(project.get("PvE")),
        "prioriteit": project.get("Prioriteit"),
        "functionaliteitgroep": project.get("Functionaliteitgroep"),
        "rol": project.get("RolPvE"),
        "titel_begint_met_vngr": issue["title"].startswith("(VNGR)"),
        "ontwikkelaarsverhaal": issue["title"].lower().startswith("als ontwikkelaar"),
        "bovenliggend": issue["parent"]["number"] if issue.get("parent") else None,
        "sub_issues": [s["number"] for s in issue["subIssues"]["nodes"]],
        "projectstatus": project.get("Status"),
        "statusgeschiedenis": status,
        "accepted_door": next((s["door"] for s in reversed(status) if s["naar"] == "Accepted"), None),
        "staat": issue["state"].lower(),
        "reden": (issue.get("stateReason") or "").lower() or None,
        "gesloten_door": [{"datum": g["createdAt"], "door": _login(g.get("actor")), "reden": (g.get("stateReason") or "").lower()}
                          for g in gesloten],
        "duplicaat_van": [g["canonical"]["number"] for g in _events(issue, "MarkedAsDuplicateEvent") if (g.get("canonical") or {}).get("number")],
        "labels": [l["name"] for l in issue["labels"]["nodes"]],
        "labelgeschiedenis": [{"datum": g["createdAt"], "door": _login(g.get("actor")), "label": g["label"]["name"],
                               "actie": "toegevoegd" if g["__typename"] == "LabeledEvent" else "verwijderd"}
                              for g in issue["timelineItems"]["nodes"] if g["__typename"] in ("LabeledEvent", "UnlabeledEvent")],
        "auteur": {"login": _login(issue.get("author")), "rol": issue["authorAssociation"].lower()},
        "reageerders": [{"login": wie, "rol": rol, "aantal": n}
                        for (wie, rol), n in Counter((_login(c.get("author")), c["authorAssociation"].lower()) for c in reacties).most_common()],
        "prs": gekoppelde_prs(issue, prs),
        "sleutelreacties": [{"reactie": nr, "door": _login(c.get("author")), "rol": c["authorAssociation"].lower(),
                             "datum": c["createdAt"], "url": c["url"], "treffers": t}
                            for nr, c in enumerate(issue["comments"]["nodes"], start=1)
                            if _login(c.get("author")) not in AUTOMATISERING and (t := sleutelwoorden(c.get("body") or ""))],
    }


def dekking(signalen: list[dict], eisen: dict[str, dict]) -> dict:
    """Welke eisen geen, één of meer issues hebben, en welke projectwaarden niet in het PvE staan."""
    per_eis: dict[str, list[int]] = {}
    for s in signalen:
        if s["pve"] is not None:
            per_eis.setdefault(s["pve"], []).append(s["nummer"])
    return {
        "eisen": len(eisen),
        "eisen_met_issue": sum(e in per_eis for e in eisen),
        "zonder_issue": [e for e in eisen if e not in per_eis],
        "meer_issues": {e: n for e, n in per_eis.items() if len(n) > 1},
        "onbekend_in_pve": {e: n for e, n in per_eis.items() if e not in eisen},
        "issues_zonder_pve": [s["nummer"] for s in signalen if s["pve"] is None],
    }


def actoren(signalen: list[dict]) -> list[dict]:
    """Per GitHub-naam: rol, aantal reacties, statuswijzigingen naar Accepted, sluitingen en sleutelreacties."""
    tellers: dict[str, Counter] = {}
    rollen: dict[str, set[str]] = {}

    def tel(wie: str, wat: str, n: int = 1) -> None:
        tellers.setdefault(wie, Counter())[wat] += n

    for s in signalen:
        for r in s["reageerders"]:
            tel(r["login"], "reacties", r["aantal"])
            rollen.setdefault(r["login"], set()).add(r["rol"])
        for st in s["statusgeschiedenis"]:
            tel(st["door"], f"status {st['naar']}")
        for g in s["gesloten_door"]:
            tel(g["door"], "gesloten")
        for k in s["sleutelreacties"]:
            for t in k["treffers"]:
                tel(k["door"], t["soort"])
    return [{"login": wie, "rol": sorted(rollen.get(wie, [])), **dict(t)} for wie, t in sorted(tellers.items(), key=lambda x: -sum(x[1].values()))]


# --- Leesbare weergave (zuiver) ---


def _cel(v: object) -> str:
    return str(v).replace("|", "\\|") if v not in (None, "", []) else "-"


def markdown(datum: str, signalen: list[dict], dek: dict, act: list[dict]) -> str:
    soorten = list(SLEUTELWOORDEN)
    delen = [f"# Signalen per issue, momentopname {datum}", "",
             "Gegenereerd door `tools/signalen.py`; geen oordeel. Wie besluitnemer is: AGENTS.md van de wiki, sectie Goedkeuring.", "",
             "## Dekking van het PvE", "",
             f"- Eisen in het PvE: {dek['eisen']}; met een issue: {dek['eisen_met_issue']}",
             f"- Zonder issue: {', '.join(dek['zonder_issue']) or '-'}",
             f"- Met meer issues: {'; '.join(f'{e}: ' + ', '.join(f'#{n}' for n in ns) for e, ns in dek['meer_issues'].items()) or '-'}",
             f"- PvE-nummer niet in het PvE: {'; '.join(f'{e}: ' + ', '.join(f'#{n}' for n in ns) for e, ns in dek['onbekend_in_pve'].items()) or '-'}",
             f"- Issues zonder PvE-nummer (sub-issues): {len(dek['issues_zonder_pve'])}", "",
             "## Actoren", "",
             "| GitHub-naam | Rol op GitHub | Reacties | Naar Accepted | Gesloten | " + " | ".join(soorten) + " |",
             "|---|---|---|---|---|" + "---|" * len(soorten)]
    delen += [f"| {a['login']} | {', '.join(a['rol']) or '-'} | {a.get('reacties', 0)} | {a.get('status Accepted', 0)} | {a.get('gesloten', 0)} | "
              + " | ".join(str(a.get(s, 0)) for s in soorten) + " |" for a in act]
    delen += ["", "## Per issue", "",
              "| Issue | PvE | Prio | Status | Accepted door | Staat | Gesloten door | PR's (gemerged) | Sleutelreacties |",
              "|---|---|---|---|---|---|---|---|---|"]
    for s in signalen:
        sleutel = Counter(k["door"] for k in s["sleutelreacties"])
        delen.append(" | ".join([
            f"| [#{s['nummer']}]({s['url']})" + (" (VNGR)" if s["titel_begint_met_vngr"] else "") + (f" ↑#{s['bovenliggend']}" if s["bovenliggend"] else ""),
            _cel(s["pve"]), _cel(s["prioriteit"]), _cel(s["projectstatus"]), _cel(s["accepted_door"]),
            s["staat"] + (f" ({s['reden']})" if s["reden"] else ""),
            _cel(", ".join(g["door"] for g in s["gesloten_door"])),
            _cel(", ".join(f"{p['pr']} ({'ja' if p['gemerged'] else 'nee'})" for p in s["prs"])),
            _cel(", ".join(f"{w} {n}" for w, n in sleutel.most_common())),
        ]) + " |")
    return "\n".join(delen) + "\n"


# --- Opdracht ---


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--datum", help="datummap in bronnen/github/ (standaard de nieuwste)")
    args = parser.parse_args()
    mappen = sorted(p for p in (WIKI_ROOT / "bronnen" / "github").iterdir() if p.is_dir() and not p.name.startswith("."))
    bron = WIKI_ROOT / "bronnen" / "github" / args.datum if args.datum else mappen[-1]
    if not bron.is_dir():
        sys.exit(f"momentopname {bron} bestaat niet")

    issues = json.loads((bron / "issues.json").read_text(encoding="utf-8"))
    prs = {(p["repository"], p["number"]): p for p in json.loads((bron / "prs.json").read_text(encoding="utf-8"))}
    pve_md = next((bron / "pve").glob("*.md")).read_text(encoding="utf-8")
    if not any(g["__typename"] == "ProjectV2ItemStatusChangedEvent" for i in issues for g in i["timelineItems"]["nodes"]):
        sys.exit(f"{bron.name} heeft geen statusgeschiedenis van het project; maak een nieuwe momentopname met tools/ophalen.py")

    signalen = [signalen_issue(i, prs) for i in issues]
    dek = dekking(signalen, pve_eisen(pve_md))
    act = actoren(signalen)

    doel = REPO_ROOT / ".work" / "softwarecatalogus" / bron.name
    doel.mkdir(parents=True, exist_ok=True)
    (doel / "signalen.json").write_text(json.dumps({"momentopname": bron.name, "dekking": dek, "actoren": act, "issues": signalen},
                                                   ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (doel / "signalen.md").write_text(markdown(bron.name, signalen, dek, act), encoding="utf-8")
    print(f"{len(signalen)} issues → {doel.relative_to(REPO_ROOT)}/signalen.json en signalen.md", file=sys.stderr)


if __name__ == "__main__":
    main()
