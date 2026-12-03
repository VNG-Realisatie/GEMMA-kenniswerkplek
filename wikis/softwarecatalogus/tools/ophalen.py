"""Momentopname van de GitHub-omgeving van de Softwarecatalogus in `bronnen/github/<datum>/` (laag 1 van deze wiki).

Haalt letterlijk op, zonder samenvatting: het programma van eisen (PvE, xlsx met een Markdown-omzetting) van de branch
`documentation`; de issues die in project 17 (*Realisatie softwarecatalogus*) een PvE-nummer hebben, met hun sub-issues
(besluit van de redacteur), plus de contextissues die de redacteur aanwijst (`CONTEXT_ISSUES`), elk met de projectvelden, reacties en tijdlijn (labels met wie ze zette, sluiten,
verwijzingen, statuswijzigingen in het project met wie ze deed); en de pull requests waarnaar die issues verwijzen. Andere repository-inhoud wordt niet opgehaald: de
redacteur wijst later losse bestanden aan. `issues.json` en `prs.json` zijn de ruwe gegevens; `issues/<nr>.md` en
`prs/<nr>.md` zijn dezelfde gegevens leesbaar. Een bestaande datummap wordt nooit overschreven; de nieuwe map noemt de vorige
in het veld `vorige` van haar manifest.

Gebruik: uv run python wikis/softwarecatalogus/tools/ophalen.py [--datum JJJJ-MM-DD]
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

EIGENAAR = "VNG-Realisatie"
REPO = "Softwarecatalogus"
DOCS_BRANCH = "documentation"
PVE_PAD = "docs/aanbesteding/Bijlage 1.2 - Programma van eisen.xlsx"
PROJECT = 17
PVE_VELD = "PvE"
# Issues zonder PvE-nummer waarnaar een geselecteerd issue verwijst en die de redacteur als context aanwijst: nummer → reden.
CONTEXT_ISSUES = {
    160: "performance van views; #154 (PvE 77) ging erin op (besluit van de redacteur, 2026-12-02)",
    284: "standaard en standaardversie in de GEMMA en hun status, bij PvE 1 en 4 (besluit van de redacteur, 2026-12-03)",
}

WIKI_ROOT = Path(__file__).resolve().parents[1]

PROJECT_QUERY = """
query($org: String!, $nummer: Int!, $cursor: String) {
  organization(login: $org) {
    projectV2(number: $nummer) {
      title
      items(first: 100, after: $cursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          content { __typename ... on Issue { number repository { nameWithOwner } } }
          fieldValues(first: 30) {
            nodes {
              ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2FieldCommon { name } } }
              ... on ProjectV2ItemFieldTextValue { text field { ... on ProjectV2FieldCommon { name } } }
              ... on ProjectV2ItemFieldNumberValue { number field { ... on ProjectV2FieldCommon { name } } }
              ... on ProjectV2ItemFieldDateValue { date field { ... on ProjectV2FieldCommon { name } } }
            }
          }
        }
      }
    }
  }
}
"""

ISSUE_QUERY = """
query($owner: String!, $name: String!, $number: Int!) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
        number title url state stateReason createdAt closedAt body
        parent { number }
        subIssues(first: 50) { pageInfo { hasNextPage } nodes { number } }
        author { login } authorAssociation
        labels(first: 30) { nodes { name } }
        milestone { title }
        assignees(first: 10) { nodes { login } }
        closedByPullRequestsReferences(first: 10, includeClosedPrs: true) { nodes { number repository { nameWithOwner } } }
        comments(first: 100) {
          pageInfo { hasNextPage endCursor }
          nodes { author { login } authorAssociation createdAt body url }
        }
        timelineItems(first: 100, itemTypes: [LABELED_EVENT, UNLABELED_EVENT, CLOSED_EVENT, REOPENED_EVENT,
            CROSS_REFERENCED_EVENT, CONNECTED_EVENT, DISCONNECTED_EVENT, MARKED_AS_DUPLICATE_EVENT,
            MILESTONED_EVENT, DEMILESTONED_EVENT, REFERENCED_EVENT, ADDED_TO_PROJECT_V2_EVENT,
            PROJECT_V2_ITEM_STATUS_CHANGED_EVENT]) {
          pageInfo { hasNextPage }
          nodes {
            __typename
            ... on LabeledEvent { createdAt actor { login } label { name } }
            ... on UnlabeledEvent { createdAt actor { login } label { name } }
            ... on ClosedEvent { createdAt actor { login } stateReason
              closer { __typename ... on PullRequest { number repository { nameWithOwner } } ... on Commit { oid url } } }
            ... on ReopenedEvent { createdAt actor { login } }
            ... on CrossReferencedEvent { createdAt actor { login } willCloseTarget
              source { __typename ... on PullRequest { number repository { nameWithOwner } } ... on Issue { number repository { nameWithOwner } } } }
            ... on ConnectedEvent { createdAt actor { login } subject { __typename ... on PullRequest { number repository { nameWithOwner } } ... on Issue { number repository { nameWithOwner } } } }
            ... on DisconnectedEvent { createdAt actor { login } subject { __typename ... on PullRequest { number repository { nameWithOwner } } ... on Issue { number repository { nameWithOwner } } } }
            ... on MarkedAsDuplicateEvent { createdAt actor { login } canonical { __typename ... on Issue { number repository { nameWithOwner } } } }
            ... on MilestonedEvent { createdAt actor { login } milestoneTitle }
            ... on DemilestonedEvent { createdAt actor { login } milestoneTitle }
            ... on ReferencedEvent { createdAt actor { login } commit { oid url } }
            ... on AddedToProjectV2Event { createdAt actor { login } project { number } }
            ... on ProjectV2ItemStatusChangedEvent { createdAt actor { login } previousStatus status project { number } }
          }
        }
    }
  }
}
"""

COMMENTS_QUERY = """
query($owner: String!, $name: String!, $number: Int!, $cursor: String) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      comments(first: 100, after: $cursor) {
        pageInfo { hasNextPage endCursor }
        nodes { author { login } authorAssociation createdAt body url }
      }
    }
  }
}
"""

PR_QUERY = """
query($owner: String!, $name: String!, $number: Int!) {
  repository(owner: $owner, name: $name) {
    pullRequest(number: $number) {
      number title url state merged mergedAt createdAt body baseRefName headRefName
      author { login } mergedBy { login }
      reviews(first: 50) { nodes { author { login } state submittedAt body } }
    }
  }
}
"""


# --- GitHub (bijwerkingen) ---


def _gh(*args: str) -> str:
    result = subprocess.run(["gh", *args], capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"gh {' '.join(args[:3])} mislukt: {result.stderr.strip()}")
    return result.stdout


def _graphql(query: str, **variabelen: str | int | None) -> dict:
    args = ["api", "graphql", "-f", f"query={query}"]
    for naam, waarde in variabelen.items():
        if waarde is None:
            continue
        args += ["-F" if isinstance(waarde, int) else "-f", f"{naam}={waarde}"]
    data = json.loads(_gh(*args))
    if data.get("errors"):
        raise RuntimeError(f"GraphQL-fout: {data['errors']}")
    return data["data"]


def haal_project() -> tuple[str, dict[int, dict]]:
    """Titel van het project en per issue uit deze repository de ingevulde projectvelden (veldnaam → waarde)."""
    velden, cursor = {}, None
    while True:
        project = _graphql(PROJECT_QUERY, org=EIGENAAR, nummer=PROJECT, cursor=cursor)["organization"]["projectV2"]
        for item in project["items"]["nodes"]:
            inhoud = item["content"] or {}
            if inhoud.get("__typename") != "Issue" or inhoud["repository"]["nameWithOwner"] != f"{EIGENAAR}/{REPO}":
                continue
            velden[inhoud["number"]] = {
                v["field"]["name"]: next(v[k] for k in ("name", "text", "number", "date") if k in v)
                for v in item["fieldValues"]["nodes"] if v and v.get("field")
            }
        if not project["items"]["pageInfo"]["hasNextPage"]:
            return project["title"], velden
        cursor = project["items"]["pageInfo"]["endCursor"]


def haal_issue(nummer: int) -> dict:
    issue = _graphql(ISSUE_QUERY, owner=EIGENAAR, name=REPO, number=nummer)["repository"]["issue"]
    comments = issue["comments"]
    while comments["pageInfo"]["hasNextPage"]:
        meer = _graphql(COMMENTS_QUERY, owner=EIGENAAR, name=REPO, number=nummer,
                        cursor=comments["pageInfo"]["endCursor"])["repository"]["issue"]["comments"]
        comments["nodes"].extend(meer["nodes"])
        comments["pageInfo"] = meer["pageInfo"]
    for verbinding in ("timelineItems", "subIssues"):
        if issue[verbinding]["pageInfo"]["hasNextPage"]:
            raise RuntimeError(f"issue #{nummer}: {verbinding} heeft meer dan één pagina; breid ophalen.py uit")
    return issue


def haal_issues(projectvelden: dict[int, dict]) -> list[dict]:
    """De issues met een PvE-nummer in het project, plus (recursief) hun sub-issues, plus de contextissues (ook recursief);
    elk met `project` (de velden) en een contextissue ook met `context` (de reden)."""
    issues: dict[int, dict] = {}
    te_doen = sorted(n for n, v in projectvelden.items() if PVE_VELD in v) + sorted(CONTEXT_ISSUES)
    while te_doen:
        nummer = te_doen.pop(0)
        if nummer in issues:
            continue
        issue = haal_issue(nummer)
        issue["project"] = projectvelden.get(nummer, {})
        if nummer in CONTEXT_ISSUES:
            issue["context"] = CONTEXT_ISSUES[nummer]
        issues[nummer] = issue
        te_doen += [s["number"] for s in issue["subIssues"]["nodes"]]
        print(f"  {len(issues)} issues", file=sys.stderr)
    return [issues[n] for n in sorted(issues)]


def haal_prs(nummers: list[tuple[str, int]]) -> list[dict]:
    prs = []
    for repo, nummer in nummers:
        eigenaar, naam = repo.split("/")
        pr = _graphql(PR_QUERY, owner=eigenaar, name=naam, number=nummer)["repository"]["pullRequest"]
        pr["repository"] = repo
        prs.append(pr)
    return prs


def _blob(boom: dict, pad: str) -> bytes:
    blob = next(e for e in boom["tree"] if e["path"] == pad)
    return base64.b64decode(json.loads(_gh("api", f"repos/{EIGENAAR}/{REPO}/git/blobs/{blob['sha']}"))["content"])


def haal_pve(doel: Path) -> str:
    """Het PvE naar `doel/pve/` met een Markdown-omzetting (anydoc); geeft de commit van de branch `documentation`."""
    import anydoc

    sha = json.loads(_gh("api", f"repos/{EIGENAAR}/{REPO}/branches/{DOCS_BRANCH}"))["commit"]["sha"]
    boom = json.loads(_gh("api", f"repos/{EIGENAAR}/{REPO}/git/trees/{sha}?recursive=1"))
    if boom.get("truncated"):
        raise RuntimeError("bestandsboom van de branch is afgekapt door GitHub")
    pve = doel / "pve" / Path(PVE_PAD).name
    pve.parent.mkdir(parents=True)
    pve.write_bytes(_blob(boom, PVE_PAD))
    pve.with_suffix(".md").write_text(anydoc.to_markdown(pve, ocr="reject"), encoding="utf-8")
    return sha


# --- Leesbare weergave (zuiver) ---


def _login(veld: dict | None) -> str:
    return (veld or {}).get("login") or "(onbekend)"


def _ref(obj: dict | None) -> str:
    if not obj:
        return "(onbekend)"
    if obj.get("__typename") == "Commit":
        return f"commit {obj['oid'][:10]} ({obj['url']})"
    if "number" not in obj:  # bijvoorbeeld een bron zonder leesrecht: GitHub geeft dan alleen het type
        return f"{obj.get('__typename', 'onbekend')} (niet leesbaar)"
    repo = obj.get("repository", {}).get("nameWithOwner", f"{EIGENAAR}/{REPO}")
    soort = "PR" if obj.get("__typename") == "PullRequest" else "issue"
    return f"{soort} {repo}#{obj['number']}"


def _projectnummer(g: dict) -> str:
    return str((g.get("project") or {}).get("number", "(onbekend)"))


def gebeurtenis_regel(g: dict) -> str:
    t, wie, wanneer = g["__typename"], _login(g.get("actor")), g.get("createdAt", "")
    tekst = {
        "LabeledEvent": lambda: f"label `{g['label']['name']}` toegevoegd",
        "UnlabeledEvent": lambda: f"label `{g['label']['name']}` verwijderd",
        "ClosedEvent": lambda: f"gesloten ({g.get('stateReason') or '-'})" + (f" door {_ref(g['closer'])}" if g.get("closer") else ""),
        "ReopenedEvent": lambda: "heropend",
        "CrossReferencedEvent": lambda: f"genoemd in {_ref(g.get('source'))}" + (" (sluit dit issue)" if g.get("willCloseTarget") else ""),
        "ConnectedEvent": lambda: f"gekoppeld aan {_ref(g.get('subject'))}",
        "DisconnectedEvent": lambda: f"ontkoppeld van {_ref(g.get('subject'))}",
        "MarkedAsDuplicateEvent": lambda: f"gemarkeerd als duplicaat van {_ref(g.get('canonical'))}",
        "MilestonedEvent": lambda: f"milestone `{g['milestoneTitle']}` toegevoegd",
        "DemilestonedEvent": lambda: f"milestone `{g['milestoneTitle']}` verwijderd",
        "ReferencedEvent": lambda: f"genoemd in {_ref({'__typename': 'Commit', **g['commit']}) if g.get('commit') else '(commit onbekend)'}",
        "AddedToProjectV2Event": lambda: f"toegevoegd aan project {_projectnummer(g)}",
        "ProjectV2ItemStatusChangedEvent": lambda: f"status in project {_projectnummer(g)}: `{g.get('previousStatus') or '-'}` → `{g.get('status') or '-'}`",
    }[t]()
    return f"- {wanneer} {wie}: {tekst}"


def _waarde(v: object) -> str:
    """Een getal uit een projectveld zonder overbodige decimalen (PvE 30.0 → 30, 12.1 blijft 12.1)."""
    return str(int(v)) if isinstance(v, float) and v.is_integer() else str(v)


def issue_markdown(issue: dict) -> str:
    labels = ", ".join(f"`{l['name']}`" for l in issue["labels"]["nodes"]) or "-"
    sluiters = ", ".join(_ref({"__typename": "PullRequest", **p}) for p in issue["closedByPullRequestsReferences"]["nodes"]) or "-"
    delen = [
        f"# #{issue['number']} {issue['title']}",
        "",
        f"- URL: {issue['url']}",
        f"- Status: {issue['state'].lower()}" + (f" ({issue['stateReason'].lower()})" if issue.get("stateReason") else ""),
        f"- Labels: {labels}",
        f"- Milestone: {(issue.get('milestone') or {}).get('title', '-')}",
        f"- Auteur: {_login(issue.get('author'))} ({issue['authorAssociation'].lower()})",
        f"- Toegewezen: {', '.join(a['login'] for a in issue['assignees']['nodes']) or '-'}",
        f"- Aangemaakt: {issue['createdAt']}; gesloten: {issue.get('closedAt') or '-'}",
        f"- Gesloten door PR: {sluiters}",
        f"- Bovenliggend issue: {'#' + str(issue['parent']['number']) if issue.get('parent') else '-'}",
        f"- Sub-issues: {', '.join('#' + str(s['number']) for s in issue['subIssues']['nodes']) or '-'}",
        f"- Project {PROJECT}: " + ("; ".join(f"{k}: {_waarde(v)}" for k, v in sorted(issue["project"].items())) or "(niet in het project)"),
    ]
    if issue.get("context"):
        delen.append(f"- Contextissue: {issue['context']}")
    delen += ["", "## Beschrijving", "", (issue.get("body") or "").strip() or "(leeg)", "", "## Reacties", ""]
    if not issue["comments"]["nodes"]:
        delen += ["(geen)", ""]
    for i, c in enumerate(issue["comments"]["nodes"], start=1):
        delen += [f"### Reactie {i}: {_login(c.get('author'))} ({c['authorAssociation'].lower()}), {c['createdAt']}", "",
                  f"{c['url']}", "", (c.get("body") or "").strip(), ""]
    delen += ["## Tijdlijn", ""]
    delen += [gebeurtenis_regel(g) for g in issue["timelineItems"]["nodes"]] or ["(geen)"]
    return "\n".join(delen).rstrip() + "\n"


def pr_markdown(pr: dict) -> str:
    delen = [
        f"# {pr['repository']}#{pr['number']} {pr['title']}",
        "",
        f"- URL: {pr['url']}",
        f"- Status: {pr['state'].lower()}; gemerged: {'ja' if pr['merged'] else 'nee'}" + (f" op {pr['mergedAt']} door {_login(pr.get('mergedBy'))}" if pr["merged"] else ""),
        f"- Auteur: {_login(pr.get('author'))}; aangemaakt: {pr['createdAt']}",
        f"- Branches: {pr['headRefName']} → {pr['baseRefName']}",
        "",
        "## Beschrijving",
        "",
        (pr.get("body") or "").strip() or "(leeg)",
        "",
        "## Reviews",
        "",
    ]
    reviews = pr["reviews"]["nodes"]
    delen += [f"- {r.get('submittedAt')} {_login(r.get('author'))}: {r['state'].lower()}" + (f" — {r['body'].strip()}" if r.get("body") else "") for r in reviews] or ["(geen)"]
    return "\n".join(delen).rstrip() + "\n"


def gekoppelde_prs(issues: list[dict]) -> list[tuple[str, int]]:
    nummers = set()
    for issue in issues:
        for p in issue["closedByPullRequestsReferences"]["nodes"]:
            nummers.add((p["repository"]["nameWithOwner"], p["number"]))
        for g in issue["timelineItems"]["nodes"]:
            for veld in ("closer", "source", "subject"):
                obj = g.get(veld)
                if obj and obj.get("__typename") == "PullRequest":
                    nummers.add((obj["repository"]["nameWithOwner"], obj["number"]))
    return sorted(nummers)


# --- Opdracht ---


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--datum", default=dt.date.today().isoformat())
    args = parser.parse_args()
    doel = WIKI_ROOT / "bronnen" / "github" / args.datum
    if doel.exists():
        sys.exit(f"{doel} bestaat al; een momentopname wordt nooit overschreven")
    tijdelijk = doel.with_name(f".{args.datum}.onvolledig")
    if tijdelijk.exists():
        sys.exit(f"{tijdelijk} staat er nog van een afgebroken poging; verwijder die map eerst")

    eerdere = sorted(p.name for p in doel.parent.iterdir() if p.is_dir() and not p.name.startswith("."))
    print("PvE", file=sys.stderr)
    sha = haal_pve(tijdelijk)
    print(f"project {PROJECT}", file=sys.stderr)
    projecttitel, projectvelden = haal_project()
    print("issues", file=sys.stderr)
    issues = haal_issues(projectvelden)
    paren = gekoppelde_prs(issues)
    print(f"{len(paren)} pull requests", file=sys.stderr)
    prs = haal_prs(paren)

    (tijdelijk / "issues").mkdir(parents=True)
    (tijdelijk / "prs").mkdir()
    for issue in issues:
        (tijdelijk / "issues" / f"{issue['number']}.md").write_text(issue_markdown(issue), encoding="utf-8")
    for pr in prs:
        naam = f"{pr['number']}.md" if pr["repository"] == f"{EIGENAAR}/{REPO}" else f"{pr['repository'].replace('/', '__')}__{pr['number']}.md"
        (tijdelijk / "prs" / naam).write_text(pr_markdown(pr), encoding="utf-8")
    (tijdelijk / "issues.json").write_text(json.dumps(issues, ensure_ascii=False, indent=1), encoding="utf-8")
    (tijdelijk / "prs.json").write_text(json.dumps(prs, ensure_ascii=False, indent=1), encoding="utf-8")
    manifest = {
        "vorige": eerdere[-1] if eerdere else None,
        "repository": f"{EIGENAAR}/{REPO}",
        "opgehaald": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "branch": DOCS_BRANCH,
        "commit": sha,
        "pve": PVE_PAD,
        "project": f"{EIGENAAR} project {PROJECT}: {projecttitel}",
        "issue_selectie": f"issues met veld '{PVE_VELD}' in project {PROJECT}, plus hun sub-issues, plus de contextissues",
        "context_issues": {str(n): reden for n, reden in sorted(CONTEXT_ISSUES.items())},
        "aantallen": {
            "issues": len(issues),
            "issues_met_pve": sum(PVE_VELD in i["project"] for i in issues),
            "contextissues": sum("context" in i for i in issues),
            "issues_open": sum(i["state"] == "OPEN" for i in issues),
            "issues_gesloten": sum(i["state"] == "CLOSED" for i in issues),
            "prs": len(prs),
        },
    }
    (tijdelijk / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tijdelijk.rename(doel)
    print(json.dumps(manifest["aantallen"]), file=sys.stderr)


if __name__ == "__main__":
    main()
