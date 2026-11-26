# Handoff

Overdracht naar de volgende Sessie (2026-11-26). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Blok 1 en 2 van [plannen/2026-11-25-specificaties-uit-github.md](plannen/2026-11-25-specificaties-uit-github.md) zijn af. De momentopname `bronnen/github/2026-11-26/` is opnieuw opgehaald met de statusgeschiedenis van project 17 (wie welke status zette).
- `tools/signalen.py` schrijft de signalen per issue naar `.work/softwarecatalogus/2026-11-26/signalen.json` en `signalen.md` (niet in Git; draai het script opnieuw in een nieuwe werkplek).
- De besluitnemers, de scope (alleen inhoud, geen realisatie of testbevindingen) en de rubriek met de nieuwe categorie *vervallen* staan in [AGENTS.md](AGENTS.md), sectie Goedkeuring. De proef op 13 issues en de bevindingen staan in het plan, sectie Blok 2.

## Volgende klus

Blok 3: de 128 issues beoordelen en per issue een bronduiding `bronduidingen/issues/<nr>.md` schrijven (categorie, onderbouwing met citaten, PvE-ID), in partijen per functionaliteitgroep, met een commit `add:` per partij. Begin met `uv run python wikis/softwarecatalogus/tools/signalen.py` en lees per issue `bronnen/github/2026-11-26/issues/<nr>.md`. De vorm van een bronduiding ligt nog niet vast: leg de eerste bronduiding voor aan de redacteur voordat je de partij afmaakt.

## Modeladvies

Denkniveau hoog: elk oordeel werkt door in de specificaties. Gebruik een sterk model. Begin een nieuwe Sessie.

## Startprompt

```text
Lees wikis/softwarecatalogus/handoff.md, AGENTS.md van die wiki (vooral Goedkeuring) en het plan. Voer blok 3 uit: draai tools/signalen.py, beoordeel de issues per functionaliteitgroep en schrijf per issue een bronduiding; leg eerst één bronduiding voor als voorbeeld van de vorm. Besluiten in het plan en in AGENTS.md gelden en worden niet opnieuw gevraagd. Commit per partij met prefix add: en commit-check.
```
