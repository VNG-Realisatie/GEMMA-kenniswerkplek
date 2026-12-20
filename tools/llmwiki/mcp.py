"""`llmwiki mcp`: start de MediaWiki-MCP-server voor de wiki in de huidige map.

De configuratie voor de server wordt bij elke start uit `wiki.yaml` gemaakt in `.work/mcp/` (niet in git) en bevat
alleen `${VAR}`-verwijzingen; de waarden gaan uitsluitend mee in de omgeving van het serverproces.
Uitvoer op stdout is van het MCP-protocol: meldingen gaan naar stderr.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

from . import doelen, geheimen, paths
from .harness import MCP_PACKAGE

REPO_ROOT = Path(__file__).resolve().parents[2]
# Korter dan bij pull/publish: de AI-tool wacht niet lang op het starten van een MCP-server.
WACHTEN = "6,3000"
STANDEN = ("uit", "lezen", "schrijven")


class McpError(RuntimeError):
    pass


def bouw(wiki_yaml: dict) -> tuple[dict, dict[str, str], list[str]]:
    """(configuratie, extra omgevingsvariabelen, meldingen)."""
    key = wiki_yaml["key"]
    voorvoegsel = wiki_yaml.get("geheimen_voorvoegsel")
    wikis: dict[str, dict] = {}
    omgeving: dict[str, str] = {}
    meldingen: list[str] = []
    for doel, target in doelen.alle(wiki_yaml).items():
        stand = target.get("mcp", "uit")
        if stand not in STANDEN:
            raise McpError(f"doel '{doel}': mcp moet uit, lezen of schrijven zijn, niet '{stand}'")
        if stand == "uit":
            continue
        if target.get("http_toegang"):
            meldingen.append(f"doel '{doel}' overgeslagen: de MCP-server kan de extra toegang tot de server niet aan.")
            continue
        naam = key if doel == wiki_yaml.get("hoofddoel") else f"{key}-{doel}"
        item = {
            "sitename": naam,
            "server": target["server"],
            "articlepath": target.get("articlepath", "/wiki"),
            "scriptpath": target.get("scriptpath", ""),
            "readOnly": True,
        }
        if voorvoegsel:
            try:
                inlog = geheimen.haal(voorvoegsel, doel, target["server"], wachten=WACHTEN)
            except geheimen.GeheimenError as exc:
                meldingen.append(f"doel '{doel}' zonder inloggen en alleen-lezen: {exc}")
            else:
                stam = f"LLMWIKI_MCP_{doel.upper().replace('-', '_')}"
                omgeving[f"{stam}_USER"], omgeving[f"{stam}_PASS"] = inlog.bot
                item.update(
                    username=f"${{{stam}_USER}}", password=f"${{{stam}_PASS}}",
                    private=True, readOnly=stand != "schrijven",
                )
                meldingen.append(f"doel '{doel}': {stand}, inloggegevens uit {inlog.bron} ({urlsplit(target['server']).netloc}).")
        wikis[naam] = item
    if not wikis:
        raise McpError("geen doel met mcp: lezen of schrijven in wiki.yaml")
    config = {"readOnly": all(w["readOnly"] for w in wikis.values()), "wikis": wikis}
    if key in wikis:
        config["defaultWiki"] = key
    return config, omgeving, meldingen


def start(wiki_root: Path) -> int:
    wiki_yaml = paths.load_wiki_yaml(wiki_root)
    config, omgeving, meldingen = bouw(wiki_yaml)
    for melding in meldingen:
        print(f"llmwiki mcp: {melding}", file=sys.stderr)
    npx = shutil.which("npx")
    if npx is None:
        raise McpError("'npx' (Node.js) niet gevonden")
    pad = REPO_ROOT / ".work" / "mcp" / f"{wiki_yaml['key']}.json"
    pad.parent.mkdir(parents=True, exist_ok=True)
    pad.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8", newline="\n")
    voorvoegsel = wiki_yaml.get("geheimen_voorvoegsel")
    env = {k: v for k, v in os.environ.items() if not (voorvoegsel and k.startswith(f"{voorvoegsel}_"))}
    env.update(omgeving, CONFIG=str(pad))
    return subprocess.run([npx, "-y", MCP_PACKAGE], env=env).returncode
