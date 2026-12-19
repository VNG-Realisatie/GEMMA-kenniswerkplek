# Handoff

Overdracht naar de volgende Sessie (2026-12-19). Wordt bij elke overdracht overschreven. De regels staan in AGENTS.md en de skills; dit bestand verwijst naar de commits, het plan en de todo.

## GGM 3.0.0 als GEMMA-GGM-model: blok 2 klaar

- Plan: [plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md](plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md). De stand staat in *Stand na blok 2*, het besluit over duplicaten in *Besluiten van de redacteur* (punt 8).
- `groepen.yaml` en `markering.yaml` in `modellen/ggm/gemma-ggm/` zijn af; `check --export` meldt alleen nog `relatienamen.yaml`.
- Nieuw veld `bo_naam` in het register, het schema en `tools/gemma_ggm.py`.

## Volgende klus: blok 3

1. `uv run python tools/gemma_ggm.py afleiden` (al gedraaid op de nieuwe markering: 40 vervangers te kiezen, 126 meldingen).
2. Per vervanging (`soort: kies`) de relatie kiezen die vervanger wordt (`keuze`, zo nodig `label`), volgens besluit 1 in het plan.
3. De meldingen (`soort: melden`) in één bundel voorleggen, met context en meerkeuzeopties; het antwoord in `besluit:`.
4. `check --export` zonder meldingen, AKKOORD van de redacteur, commit met prefix `add`.

## Andere open klussen

- De beoordeling van Graf herzien (GGM 3.0.0 heeft *Graf* uit IMBOR 2025, als specialisatie van *Straatmeubilair*; raakt terugmelding 3). Denkniveau hoog, skill `gemma-archimate-model-update`.
- [plannen/2026-10-18-afleidbare-indeling.md](plannen/2026-10-18-afleidbare-indeling.md), hoofdstuk 5, stap 1 tot en met 7. Denkniveau middel.

## Modeladvies

Blok 3 is oordeelswerk over relaties in samenhang: denkniveau hoog. Begin een nieuwe Sessie; deze heeft de context gevuld met de beoordeling van 526 objecten.

## Startprompt

```text
Lees wikis/gemma-archimate-model/handoff.md en het plan plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md. Voer blok 3 uit: in relatienamen.yaml per vervanging de keuze maken volgens besluit 1 in het plan, en de meldingen in één bundel met meerkeuzeopties voorleggen; de besluiten van de redacteur in het plan en de registers gelden en worden niet opnieuw gevraagd. Commit na AKKOORD met prefix add en commit-check.
```
