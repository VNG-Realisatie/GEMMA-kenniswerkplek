"""Inloggegevens per doel: uit KeePassXC (via git-credential-keepassxc) of uit omgevingsvariabelen.

`LLMWIKI_GEHEIMEN=keepass|omgeving` dwingt een bron af. Zonder die variabele: KeePassXC als
git-credential-keepassxc geïnstalleerd is en de items levert, anders de omgevingsvariabelen.
Wachtwoorden worden nergens weggeschreven en komen niet in meldingen.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

HELPER = "git-credential-keepassxc"
TITEL_TOEGANG = "toegang server"
BRON_VARIABELE = "LLMWIKI_GEHEIMEN"
# Pogingen en tussentijd in milliseconden terwijl KeePassXC op ontgrendelen wacht.
WACHTEN = "20,3000"


class GeheimenError(RuntimeError):
    pass


@dataclass
class Inlog:
    bot: tuple[str, str] = field(repr=False)
    http: tuple[str, str] | None = field(repr=False)
    bron: str = ""


def bron() -> str:
    waarde = os.environ.get(BRON_VARIABELE, "").strip().lower()
    if waarde not in ("", "keepass", "omgeving"):
        raise GeheimenError(f"{BRON_VARIABELE} moet 'keepass' of 'omgeving' zijn, niet '{waarde}'.")
    return waarde


def installatiepad() -> Path:
    """Waar `llmwiki keepass-instellen` de helper neerzet; op Windows staat die map niet op PATH."""
    if os.name == "nt":
        basis = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
        return basis / "Programs" / HELPER / f"{HELPER}.exe"
    return Path.home() / ".local" / "bin" / HELPER


def helper_pad() -> str | None:
    pad = shutil.which(HELPER)
    if pad:
        return pad
    return str(installatiepad()) if installatiepad().is_file() else None


def keepass_beschikbaar() -> bool:
    return helper_pad() is not None


def omgevingsnamen(voorvoegsel: str, doel: str, http: bool) -> list[str]:
    stam = f"{voorvoegsel}_{doel.upper().replace('-', '_')}"
    namen = [f"{stam}_BOTUSER", f"{stam}_BOTPASS"]
    if http:
        namen += [f"{stam}_HTTPAUTH_USER", f"{stam}_HTTPAUTH_PASS"]
    return namen


def ontbrekend(voorvoegsel: str, doel: str, http: bool) -> list[str]:
    return [n for n in omgevingsnamen(voorvoegsel, doel, http) if not os.environ.get(n, "").strip()]


def _uit_omgeving(voorvoegsel: str, doel: str, http: bool) -> Inlog:
    mist = ontbrekend(voorvoegsel, doel, http)
    if mist:
        raise GeheimenError(f"omgevingsvariabele(n) {', '.join(mist)} niet gezet")
    waarden = [os.environ[n].strip() for n in omgevingsnamen(voorvoegsel, doel, http)]
    return Inlog((waarden[0], waarden[1]), (waarden[2], waarden[3]) if http else None, "omgevingsvariabelen")


def _keepass_items(server: str, wachten: str) -> list[dict]:
    """Alle items voor dit adres. `get --raw`, want `get` en `get --json` geven alleen het eerste item."""
    pad = helper_pad()
    if pad is None:
        raise GeheimenError(f"{HELPER} niet gevonden")
    try:
        uit = subprocess.run(
            [pad, "--unlock", wachten, "get", "--raw"], input=f"url={server}\n\n",
            capture_output=True, text=True, encoding="utf-8", timeout=120,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise GeheimenError(f"{HELPER} gaf geen antwoord ({type(exc).__name__})") from exc
    if uit.returncode != 0:
        regels = uit.stderr.strip().splitlines()
        reden = regels[-1] if regels else f"code {uit.returncode}"
        raise GeheimenError(f"KeePassXC levert niets voor {server}: {reden}")
    try:
        items = json.loads(uit.stdout)["entries"]
    except (ValueError, KeyError, TypeError) as exc:
        raise GeheimenError(f"onverwacht antwoord van {HELPER} voor {server}") from exc
    return [i for i in items if str(i.get("expired", "")).lower() != "true"]


def _kies(items: list[dict], wat: str, server: str) -> tuple[str, str]:
    paren = {(i.get("login", ""), i.get("password", "")) for i in items}
    if len(paren) != 1:
        titels = ", ".join(sorted(f"'{i.get('name', '?')}'" for i in items)) or "geen"
        raise GeheimenError(f"precies één item verwacht voor {wat} op {server}, gevonden: {titels}")
    return paren.pop()


def _uit_keepass(server: str, http: bool, wachten: str) -> Inlog:
    items = _keepass_items(server, wachten)
    toegang = [i for i in items if TITEL_TOEGANG in i.get("name", "").lower()]
    # Botwachtwoorden hebben de vorm 'Hoofdaccount@botnaam'; een gewone browserlogin valt zo af.
    bot = [i for i in items if "@" in i.get("login", "") and i not in toegang]
    return Inlog(
        _kies(bot, "het botaccount (gebruikersnaam met '@')", server),
        _kies(toegang, f"de toegang tot de server (titel met '{TITEL_TOEGANG}')", server) if http else None,
        "KeePassXC",
    )


def haal(voorvoegsel: str, doel: str, server: str, http: bool = False, wachten: str = WACHTEN) -> Inlog:
    keuze = bron()
    if keuze == "omgeving" or (not keuze and not keepass_beschikbaar()):
        return _uit_omgeving(voorvoegsel, doel, http)
    try:
        return _uit_keepass(server, http, wachten)
    except GeheimenError as exc:
        if keuze == "keepass" or ontbrekend(voorvoegsel, doel, http):
            raise
        print(f"Let op: {exc}. Terugval op omgevingsvariabelen.", file=sys.stderr)
        return _uit_omgeving(voorvoegsel, doel, http)
