# Handoff

Overdracht naar de volgende Sessie (2026-12-19). Wordt bij elke overdracht overschreven. De regels staan in AGENTS.md en de skills; dit bestand verwijst naar de commits, het plan en de todo.

## GGM 3.0.0 als GEMMA-GGM-model: besluiten herzien, blok 3 gesplitst

- Plan: [plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md](plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md). De herziene besluiten 1 (BO-relaties afleiden), 2 (Markeren) en 3 (Label- en definitievoorrang) staan in *Besluiten van de redacteur*; de stand in *Stand in blok 3*; blok 3 is gesplitst in 3a, 3b en 3c (*Blokken en werkwijze*).
- Het script geeft relaties door bij een Variant (90 relaties), met een besluit dat meer relaties kan hebben; schema, tests en `check --export` zijn mee aangepast.
- De keuzes en voorleggen in `relatienamen.yaml` volgen nog de oude regels; blok 3b doet ze opnieuw.

## Volgende klus: blok 3a, de markering herzien

1. `tools/gemma_ggm.py markeer` volgens besluit 2 (herzien): typering uit het filter, stap 4 (validatie door de AI) voor alles na filter en wiki-match, het veld `type` met de typen van besluit 2 in plaats van de codes in `regel`, en `variant_van` verplicht bij een Variant (ook Gebouw → Pand; `vertegenwoordigd` leest het veld in plaats van op naam te zoeken). Schema en tests mee.
2. De AI valideert: eerst de 54 oude BO's die in blok 2 zonder tweede bron afvielen (weging: valt alleen af als een criterium duidelijk faalt), dan de 388 die zonder validatie waren overgenomen (licht), en de typeringen. De 146 waar de Bedrijfsarchitectuur-wiki ook geen BO zegt, blijven.
3. Twijfel in één bundel met meerkeuzeopties voorleggen; het antwoord in `besluit:`.
4. `check`, tests en `llmwiki lint`, AKKOORD van de redacteur, commit met prefix `add`. Daarna blok 3b en 3c, elk in een nieuwe Sessie.

## Andere open klussen

- De beoordeling van Graf herzien (GGM 3.0.0 heeft *Graf* uit IMBOR 2025, als specialisatie van *Straatmeubilair*; raakt terugmelding 3). Denkniveau hoog, skill `gemma-archimate-model-update`.
- [plannen/2026-10-18-afleidbare-indeling.md](plannen/2026-10-18-afleidbare-indeling.md), hoofdstuk 5, stap 1 tot en met 7. Denkniveau middel.

## Modeladvies

Blok 3a is oordeelswerk over ongeveer 490 objecten: denkniveau hoog. Begin een nieuwe Sessie; deze heeft de context gevuld met het herzien van de besluiten.

## Startprompt

```text
Lees wikis/gemma-archimate-model/handoff.md en het plan plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md. Voer blok 3a uit: de markering herzien volgens het herziene besluit 2, met de typen en de weging van de oude markering, en twijfel in één bundel met meerkeuzeopties voorleggen; de besluiten van de redacteur in het plan en de registers gelden en worden niet opnieuw gevraagd. Commit na AKKOORD met prefix add en commit-check.
```
