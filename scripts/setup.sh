#!/usr/bin/env bash
# Richt de werkplek in op Linux en macOS: installeert 'uv' indien nodig, installeert
# de Python-omgeving en controleert het resultaat. Voor niet-technische redacteuren:
# open een terminal in deze map en typ: ./scripts/setup.sh
# Het script vraagt of je met de wiki GEMMA Online (wikis/gemma-online) gaat werken; alleen dan zijn
# inloggegevens nodig. Sla die vraag over met --gemma-online (wel) of --zonder-gemma-online (niet).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

met_gemma=""
for arg in "$@"; do
    case "$arg" in
        --gemma-online) met_gemma=ja ;;
        --zonder-gemma-online) met_gemma=nee ;;
    esac
done

echo "== Werkplek inrichten voor de GEMMA kenniswerkplek =="
echo

if ! command -v uv >/dev/null 2>&1; then
    echo "'uv' (de Python-toolinstaller) is nog niet aanwezig. Ik installeer 'm nu."
    echo "Dit vraagt geen wachtwoord en verandert verder niets aan je systeem."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.local/bin:$PATH"
fi

if ! command -v uv >/dev/null 2>&1; then
    echo
    echo "Kon 'uv' niet vinden, ook niet na installatie. Sluit dit terminalvenster,"
    echo "open een nieuwe, en draai dit script opnieuw: ./scripts/setup.sh"
    exit 1
fi

echo
echo "Python-omgeving installeren (dit kan de eerste keer een paar minuten duren)..."
uv sync

echo
echo "Werkplek controleren..."
uv run python -m llmwiki workspace-check

# Inloggegevens voor GEMMA Online: alleen nodig als je met de sync-wiki wikis/gemma-online werkt.
# Voor de andere wiki's (zoals gemma-archimate-model) kun je zonder.
echo
if [ -z "$met_gemma" ]; then
    if [ -t 0 ]; then
        read -r -p "Ga je werken met de wiki GEMMA Online (wikis/gemma-online)? Dan heb je inloggegevens nodig. [j/N] " antwoord
        case "$antwoord" in [jJ]*) met_gemma=ja ;; *) met_gemma=nee ;; esac
    else
        met_gemma=nee
    fi
fi

if [ "$met_gemma" = nee ]; then
    echo "Geen inloggegevens nodig. Voor gemma-archimate-model en de andere wiki's kun je zonder."
    echo "Ga je later toch met GEMMA Online werken? Draai dan: ./scripts/setup.sh --gemma-online"
    echo
    echo "Klaar. Open deze map nu in je AI-assistent (bijvoorbeeld Claude Code) en stel"
    echo "een inhoudelijke vraag, bijvoorbeeld: 'Verwerk dit document voor onderwerp X'."
    echo "De assistent legt de vervolgstappen zelf uit."
    exit 0
fi

# Vraagt naar KeePassXC en installeert zo nodig het hulpprogramma; lukt dat niet of gebruik je het niet,
# dan volgen de omgevingsvariabelen.
if uv run python -m llmwiki keepass-instellen; then
    echo
    echo "Klaar. Open deze map nu in je AI-assistent (bijvoorbeeld Claude Code) en stel"
    echo "een inhoudelijke vraag. De assistent legt de vervolgstappen zelf uit."
    exit 0
fi
echo

echo "Inloggegevens voor GEMMA Online (redactie en staging):"
ontbreekt=0
for naam in GEMMA_REDACTIE_BOTUSER GEMMA_REDACTIE_BOTPASS GEMMA_STAGING_BOTUSER GEMMA_STAGING_BOTPASS \
            GEMMA_STAGING_HTTPAUTH_USER GEMMA_STAGING_HTTPAUTH_PASS; do
    if [ -n "${!naam:-}" ]; then
        echo "  [gezet]     $naam"
    else
        echo "  [ontbreekt] $naam"
        ontbreekt=1
    fi
done
if [ "$ontbreekt" = 1 ]; then
    echo
    echo "Zet een ontbrekende variabele met een regel als export GEMMA_REDACTIE_BOTUSER='Jouwnaam@llmwiki'"
    echo "in je shellprofiel (~/.zshrc of ~/.bashrc) en open een nieuwe terminal."
    echo "Gebruik botwachtwoorden, niet je gewone wachtwoord. Uitleg: README.md, 'Inloggen op GEMMA Online'."
fi

echo
echo "Klaar. Open deze map nu in je AI-assistent (bijvoorbeeld Claude Code) en stel"
echo "een inhoudelijke vraag, bijvoorbeeld: 'Verwerk dit document voor onderwerp X'."
echo "De assistent legt de vervolgstappen zelf uit."
