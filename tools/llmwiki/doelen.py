"""Doelen (omgevingen) van een sync-wiki uit `wiki.yaml` (`doelen`, `hoofddoel`).

Intern heet het hoofddoel `site` (revisies.json, content/, log.md); `--doel` accepteert ook zijn echte naam.
"""
from __future__ import annotations


def alle(wiki_yaml: dict) -> dict[str, dict]:
    return wiki_yaml.get("doelen") or {}


def normaliseer(wiki_yaml: dict, doel: str | None) -> str:
    """'site' voor het hoofddoel, anders de naam van het doel."""
    return "site" if doel in (None, "site", wiki_yaml.get("hoofddoel")) else doel


def naam_van(wiki_yaml: dict, doel: str | None) -> str:
    """De naam onder `doelen`, ook voor 'site'."""
    if normaliseer(wiki_yaml, doel) == "site":
        return wiki_yaml.get("hoofddoel") or ""
    return doel
