"""llmwiki workspace-check: werkplekcontrole (docs/onderbouwing.md 5.17).

Controleert Python-omgeving, harness-bindingen (via harness.check()), CLAUDE.md-
uitschakeling, pywikibot-/MCP-gereedheid voor sync-wiki's, en onafgeronde runs.
"""
from __future__ import annotations

import importlib.util
import shutil
from pathlib import Path

from . import doelen, geheimen, harness, paths, runs


def _find_wiki_roots(repo_root: Path) -> list[Path]:
    wikis_dir = repo_root / "wikis"
    if not wikis_dir.exists():
        return []
    return [p for p in wikis_dir.iterdir() if (p / "wiki.yaml").exists()]


def _check_python_env() -> list[str]:
    missing = [mod for mod in ("jsonschema", "yaml") if importlib.util.find_spec(mod) is None]
    if missing:
        return [f"Python-afhankelijkheden ontbreken: {missing}. Draai 'uv sync'."]
    return []


def _split_harness_findings(findings: list[str]) -> tuple[list[str], list[str]]:
    """(claude_md_issues, overige_harness_issues) -- CLAUDE.md is een handeling
    van de gebruiker; de rest lost 'llmwiki harness sync' vanzelf op."""
    claude_md, overig = [], []
    for f in findings:
        (claude_md if "CLAUDE.md" in f else overig).append(f)
    return claude_md, overig


def _check_mediawiki_extra(repo_root: Path) -> list[str]:
    if not any(paths.load_wiki_yaml(w).get("type") == "sync" for w in _find_wiki_roots(repo_root)):
        return []
    if importlib.util.find_spec("pywikibot") is None:
        return ["Pakket 'pywikibot' ontbreekt voor sync-wiki's. Draai 'uv sync'."]
    return []


def _check_doelen(repo_root: Path) -> list[str]:
    """Een wiki met doelen heeft een hoofddoel daaruit en per doel een volledig serveradres."""
    findings = []
    for wiki_root in _find_wiki_roots(repo_root):
        wiki_yaml = paths.load_wiki_yaml(wiki_root)
        wiki_doelen = doelen.alle(wiki_yaml)
        if wiki_yaml.get("type") != "sync" and not wiki_doelen:
            continue
        if wiki_yaml.get("hoofddoel") not in wiki_doelen:
            findings.append(f"{wiki_root.name}: 'hoofddoel' in wiki.yaml moet een naam uit 'doelen' zijn.")
        for doel, target in wiki_doelen.items():
            if not str(target.get("server", "")).startswith(("https://", "http://")):
                findings.append(f"{wiki_root.name}, doel '{doel}': 'server' moet een volledig adres zijn (https://...).")
    return findings


def _inlog_notes(repo_root: Path) -> list[str]:
    """Opmerking per doel waarvoor inloggegevens ontbreken. KeePassXC wordt hier niet bevraagd: dat kan een
    venster of ontgrendelvraag geven."""
    notes = []
    if geheimen.keepass_beschikbaar() and geheimen.bron() != "omgeving":
        return notes
    for wiki_root in _find_wiki_roots(repo_root):
        wiki_yaml = paths.load_wiki_yaml(wiki_root)
        voorvoegsel = wiki_yaml.get("geheimen_voorvoegsel")
        if wiki_yaml.get("type") != "sync" or wiki_root.name.startswith("_") or not voorvoegsel:
            continue
        if geheimen.bron() == "keepass":
            notes.append(f"{wiki_root.name}: {geheimen.BRON_VARIABELE}=keepass, maar {geheimen.HELPER} is niet gevonden.")
            continue
        for doel, target in doelen.alle(wiki_yaml).items():
            mist = geheimen.ontbrekend(voorvoegsel, doel, bool(target.get("http_toegang")))
            if mist:
                notes.append(
                    f"{wiki_root.name}, doel '{doel}': omgevingsvariabele(n) {', '.join(mist)} niet gezet en "
                    f"{geheimen.HELPER} niet gevonden; alleen nodig als je met wikis/{wiki_root.name} werkt "
                    "(pull/publish/MCP naar dit doel). Zie README, 'Inloggen op GEMMA Online'."
                )
    return notes


def _npx_notes(repo_root: Path) -> list[str]:
    """Opmerking als npx ontbreekt: alleen de sync-wiki's gebruiken de MediaWiki-MCP-server, dus het blokkeert niets."""
    sync_wikis = [w.name for w in _find_wiki_roots(repo_root) if paths.load_wiki_yaml(w).get("type") == "sync" and not w.name.startswith("_")]
    if sync_wikis and shutil.which("npx") is None:
        return [
            f"'npx' (Node.js) niet gevonden; alleen nodig voor de MediaWiki-MCP-server als je met "
            f"{', '.join(f'wikis/{n}' for n in sync_wikis)} werkt."
        ]
    return []


def _mcp_registration_notes(repo_root: Path) -> list[str]:
    notes = []
    for wiki_root in _find_wiki_roots(repo_root):
        wiki_yaml = paths.load_wiki_yaml(wiki_root)
        if wiki_yaml.get("type") != "sync" or wiki_root.name.startswith("_"):
            continue
        notes.append(
            f"{wiki_root.name}: als je met wikis/{wiki_root.name} werkt, keur de MCP-server uit .mcp.json goed of "
            "registreer hem eenmalig per machine (indien nog niet gedaan): "
            "claude mcp add mediawiki -- uv run python -m llmwiki mcp"
        )
    return notes


def _check_unfinished_runs(repo_root: Path) -> list[str]:
    findings = []
    for wiki_root in _find_wiki_roots(repo_root):
        wiki_yaml = paths.load_wiki_yaml(wiki_root)
        if wiki_yaml.get("type") == "knowledge-base":
            continue
        for run_id in runs.list_runs(wiki_root):
            try:
                if not runs.is_finished(wiki_root, wiki_yaml, run_id):
                    findings.append(f"Onafgeronde run '{run_id}' in {wiki_root.name}; hervat met 'llmwiki run resume {run_id}'")
            except runs.RunError:
                continue
    return findings


def check(repo_root: Path, fix: bool = False) -> dict:
    if fix:
        harness.sync(repo_root)

    claude_md, harness_bindingen = _split_harness_findings(harness.check(repo_root))

    result = {
        "status": "ok",
        "python_omgeving": _check_python_env(),
        "harness_bindingen": harness_bindingen,
        "claude_md": claude_md,
        "mediawiki_extra": _check_mediawiki_extra(repo_root),
        "wiki_doelen": _check_doelen(repo_root),
        "onafgeronde_runs": _check_unfinished_runs(repo_root),
        "opgeschoond": [],
        "opmerkingen": _inlog_notes(repo_root) + _npx_notes(repo_root) + _mcp_registration_notes(repo_root),
    }

    if fix:
        for wiki_root in _find_wiki_roots(repo_root):
            wiki_yaml = paths.load_wiki_yaml(wiki_root)
            if wiki_yaml.get("type") == "knowledge-base":
                continue
            retention = wiki_yaml.get("work", {}).get("retention_days", 30)
            removed = runs.prune(wiki_root, wiki_yaml, retention)
            result["opgeschoond"].extend(f"{wiki_root.name}/{r}" for r in removed)

    herstelbaar = bool(result["python_omgeving"] or result["harness_bindingen"])
    actie_gebruiker = bool(
        result["claude_md"] or result["mediawiki_extra"] or result["wiki_doelen"]
    )
    if actie_gebruiker:
        result["status"] = "actie gebruiker"
    elif herstelbaar:
        result["status"] = "herstelbaar"
    else:
        result["status"] = "ok"
    return result


def format_text(result: dict) -> str:
    lines = [f"Status: {result['status']}"]
    for key, label in (
        ("python_omgeving", "Python-omgeving"),
        ("harness_bindingen", "Harness-bindingen"),
        ("claude_md", "CLAUDE.md"),
        ("mediawiki_extra", "pywikibot"),
        ("wiki_doelen", "wiki.yaml"),
        ("onafgeronde_runs", "Onafgeronde runs"),
        ("opgeschoond", "Opgeschoond"),
    ):
        for item in result[key]:
            lines.append(f"- [{label}] {item}")
    for opmerking in result["opmerkingen"]:
        lines.append(f"(opmerking) {opmerking}")
    return "\n".join(lines)
