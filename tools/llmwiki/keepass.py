"""`llmwiki keepass-instellen`: vraagt of iemand KeePassXC gebruikt en installeert dan git-credential-keepassxc.

Vaste versie met controlegetallen in de code: wijkt de download af, dan wordt er niets geïnstalleerd. Een nieuwe
versie vraagt nieuwe controlegetallen. Geen beheerdersrechten nodig.
"""
from __future__ import annotations

import hashlib
import io
import platform
import subprocess
import sys
import urllib.request
import zipfile

from . import geheimen

VERSIE = "v0.14.4"
ADRES = "https://github.com/Frederick888/git-credential-keepassxc/releases/download/{versie}/{bestand}"
# (besturingssysteem, processor) -> (bestand, SHA-256)
BESTANDEN = {
    ("Linux", "x86_64"): ("ubuntu-latest-minimal.zip",
                          "d4e566aa92c501dc99d48bddb9da6c929ba5be2f941e585331652f7ea6b4b741"),
    ("Windows", "amd64"): ("windows-latest-minimal.zip",
                           "0fe16a429f05b78c6d50ab023122d269221fa62c2b01151ee1cf3789402d3a1c"),
}
GEEN_KEEPASS = 3  # exitcode: het setup-script gaat verder met omgevingsvariabelen


class InstallatieError(RuntimeError):
    pass


def _download(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=60) as antwoord:  # noqa: S310 (vast https-adres)
        return antwoord.read()


def installeer() -> str:
    """Zet de vaste versie in de map van de gebruiker en geeft het pad terug."""
    sleutel = (platform.system(), platform.machine().lower())
    if sleutel not in BESTANDEN:
        raise InstallatieError(
            f"voor {sleutel[0]} ({sleutel[1]}) is er geen vaste download; installeer met "
            "'cargo install --locked git-credential-keepassxc'"
        )
    bestand, verwacht = BESTANDEN[sleutel]
    try:
        inhoud = _download(ADRES.format(versie=VERSIE, bestand=bestand))
    except OSError as exc:
        raise InstallatieError(f"downloaden mislukt ({exc}); controleer je internetverbinding") from exc
    if hashlib.sha256(inhoud).hexdigest() != verwacht:
        raise InstallatieError("het gedownloade bestand wijkt af van de verwachte versie; er is niets geïnstalleerd")
    doel = geheimen.installatiepad()
    with zipfile.ZipFile(io.BytesIO(inhoud)) as archief:
        programma = archief.read(doel.name)
    doel.parent.mkdir(parents=True, exist_ok=True)
    doel.write_bytes(programma)
    doel.chmod(0o755)
    return str(doel)


def _ja(vraag: str) -> bool:
    return input(f"{vraag} [j/N] ").strip().lower().startswith("j")


def instellen() -> int:
    """0 = inloggegevens komen uit KeePassXC; GEEN_KEEPASS = verder met omgevingsvariabelen."""
    pad = geheimen.helper_pad()
    if pad:
        print(f"Het hulpprogramma voor KeePassXC staat al op deze computer ({pad}).")
        print("Je inloggegevens komen uit KeePassXC. Zie README.md, 'Inloggen op GEMMA Online'.")
        return 0
    if not sys.stdin.isatty():
        return GEEN_KEEPASS
    print("KeePassXC is een programma dat je wachtwoorden in een beveiligde kluis bewaart.")
    print("Gebruik je het niet of weet je niet wat het is, antwoord dan n.")
    if not _ja("Bewaar je je wachtwoorden in KeePassXC?"):
        return GEEN_KEEPASS
    print()
    print("Om je GEMMA-wachtwoorden uit KeePassXC te halen is een klein hulpprogramma nodig:")
    print(f"git-credential-keepassxc {VERSIE}, gemaakt door een onafhankelijke ontwikkelaar (github.com/Frederick888).")
    print("Het krijgt de wachtwoorden te zien die je ervoor in KeePassXC toestaat.")
    if not _ja("Zal ik het nu downloaden en installeren?"):
        return GEEN_KEEPASS
    try:
        pad = installeer()
        subprocess.run([pad, "--version"], check=True, capture_output=True, timeout=30)
    except (InstallatieError, OSError, subprocess.SubprocessError) as exc:
        print(f"Installeren is niet gelukt: {exc}")
        return GEEN_KEEPASS
    print(f"Geïnstalleerd: {pad}")
    print()
    print("Laatste stap: KeePassXC en dit programma eenmalig aan elkaar koppelen.")
    print("Open en ontgrendel KeePassXC en zet aan: Settings → Browser Integration → Enable browser integration.")
    if _ja("Nu koppelen? KeePassXC vraagt dan om een naam; typ bijvoorbeeld llmwiki") \
            and subprocess.run([pad, "configure"]).returncode == 0:
        print("Gekoppeld. Zet daarna je wachtwoorden in KeePassXC: README.md, 'Inloggen op GEMMA Online'.")
    else:
        print(f"Koppelen kan later met: {pad} configure")
    return 0
