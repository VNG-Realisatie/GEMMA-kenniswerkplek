# Handoff

Overdracht naar de volgende Sessie (2026-11-26). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Blok 1 van [plannen/2026-11-25-specificaties-uit-github.md](plannen/2026-11-25-specificaties-uit-github.md) is af. De wiki is ingericht en de momentopname `bronnen/github/2026-11-26/` staat er: het PvE, de 106 issues met een PvE-nummer in project 17 plus 22 sub-issues (128), elk met de projectvelden, en 7 gekoppelde PR's. De repository-inhoud wordt genegeerd tot de redacteur losse bestanden aanwijst.
- De besluiten van de redacteur staan in het plan, sectie Besluiten. De rubriek staat in [AGENTS.md](AGENTS.md), sectie Goedkeuring.

## Volgende klus

Blok 2: `tools/signalen.py` schrijven en draaien op `bronnen/github/2026-11-26/issues.json` (veld `project` per issue). Daarna de besluitnemers afleiden en voorleggen, en de rubriek toetsen op ±10 issues van verschillende soorten.

## Modeladvies

Denkniveau hoog: het oordeel over besluitnemers en de rubriek werkt door in alle 128 beoordelingen. Gebruik een sterk model. Begin een nieuwe Sessie.

## Startprompt

```text
Lees wikis/softwarecatalogus/handoff.md, AGENTS.md van die wiki en het plan. Voer blok 2 uit: schrijf tools/signalen.py, leid de besluitnemers af en leg ze met de rubriek voor aan de redacteur, met ±10 proefbeoordelingen. Besluiten in het plan gelden en worden niet opnieuw gevraagd. Commit met prefix en commit-check.
```
