"""Momentopname van de GitHub-omgeving van de Softwarecatalogus in `bronnen/github/<datum>/` (laag 1 van deze wiki).

Haalt letterlijk op, zonder samenvatting: de Markdown-documentatie en het programma van eisen (PvE, xlsx met een
Markdown-omzetting) van de branch `documentation`, de issues met het label `PvE eis` (de issues die direct over een eis
gaan; besluit van de redacteur) met reacties en tijdlijn (labels met wie ze zette, sluiten, verwijzingen), en de pull
requests waarnaar die issues verwijzen. `issues.json` en `prs.json` zijn de ruwe gegevens; `issues/<nr>.md` en `prs/<nr>.md` zijn dezelfde gegevens
leesbaar. Een bestaande datummap wordt nooit overschreven: een nieuwe stand is een nieuwe map.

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
# Wat geen documentatie van de functionaliteit is: tooling, testuitvoer en sjablonen.
DOCS_UITGESLOTEN = (".claude/", ".github/", "test-results/", "website/docs/Configurations/", "website/node_modules/")
PVE_PAD = "docs/aanbesteding/Bijlage 1.2 - Programma van eisen.xlsx"
ISSUE_LABEL = "PvE eis"

WIKI_ROOT = Path(__file__).resolve().parents[1]

ISSUES_QUERY = """
query($owner: String!, $name: String!, $label: String!, $cursor: String) {
  repository(owner: $owner, name: $name) {
    issues(first: 20, after: $cursor, labels: [$label], orderBy: {field: CREATED_AT, direction: ASC}) {
      pageInfo { hasNextPage endCursor }
      nodes {
        number title url state stateReason createdAt closedAt body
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
            MILESTONED_EVENT, DEMILESTONED_EVENT, REFERENCED_EVENT]) {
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
          }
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


def haal_issues() -> list[dict]:
    issues, cursor = [], None
    while True:
        pagina = _graphql(ISSUES_QUERY, owner=EIGENAAR, name=REPO, label=ISSUE_LABEL, cursor=cursor)["repository"]["issues"]
        issues.extend(pagina["nodes"])
        print(f"  {len(issues)} issues", file=sys.stderr)
        if not pagina["pageInfo"]["hasNextPage"]:
            break
        cursor = pagina["pageInfo"]["endCursor"]
    for issue in issues:
        comments = issue["comments"]
        while comments["pageInfo"]["hasNextPage"]:
            meer = _graphql(COMMENTS_QUERY, owner=EIGENAAR, name=REPO, number=issue["number"],
                            cursor=comments["pageInfo"]["endCursor"])["repository"]["issue"]["comments"]
            comments["nodes"].extend(meer["nodes"])
            comments["pageInfo"] = meer["pageInfo"]
        if issue["timelineItems"]["pageInfo"]["hasNextPage"]:
            raise RuntimeError(f"issue #{issue['number']}: tijdlijn langer dan 100 gebeurtenissen; breid ophalen.py uit")
    return issues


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


def haal_docs(doel: Path) -> tuple[str, list[str]]:
    """De Markdown-documentatie naar `doel/docs/`, het PvE naar `doel/pve/` met een Markdown-omzetting (anydoc)."""
    import anydoc

    sha = json.loads(_gh("api", f"repos/{EIGENAAR}/{REPO}/branches/{DOCS_BRANCH}"))["commit"]["sha"]
    boom = json.loads(_gh("api", f"repos/{EIGENAAR}/{REPO}/git/trees/{sha}?recursive=1"))
    if boom.get("truncated"):
        raise RuntimeError("bestandsboom van de documentatie is afgekapt door GitHub")
    paden = sorted(e["path"] for e in boom["tree"] if e["type"] == "blob" and e["path"].endswith(".md")
                   and not e["path"].startswith(DOCS_UITGESLOTEN))
    for pad in paden:
        bestand = doel / "docs" / pad
        bestand.parent.mkdir(parents=True, exist_ok=True)
        bestand.write_bytes(_blob(boom, pad))
    pve = doel / "pve" / Path(PVE_PAD).name
    pve.parent.mkdir(parents=True)
    pve.write_bytes(_blob(boom, PVE_PAD))
    pve.with_suffix(".md").write_text(anydoc.to_markdown(pve, ocr="reject"), encoding="utf-8")
    return sha, paden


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
    }[t]()
    return f"- {wanneer} {wie}: {tekst}"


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
    ]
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

    print("documentatie", file=sys.stderr)
    sha, docs = haal_docs(tijdelijk)
    print("issues", file=sys.stderr)
    issues = haal_issues()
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
        "repository": f"{EIGENAAR}/{REPO}",
        "opgehaald": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "docs_branch": DOCS_BRANCH,
        "docs_commit": sha,
        "docs_uitgesloten": list(DOCS_UITGESLOTEN),
        "pve": PVE_PAD,
        "issue_selectie": f"label '{ISSUE_LABEL}'",
        "aantallen": {
            "docs": len(docs),
            "issues": len(issues),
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
