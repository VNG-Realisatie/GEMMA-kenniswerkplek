# Handoff

Overdracht naar de volgende Sessie (2026-12-19). Wordt bij elke overdracht overschreven. De regels staan in AGENTS.md en de skills; dit bestand verwijst naar de commits, het plan en de todo.

## GGM 3.0.0 als GEMMA-GGM-model: blok 1 klaar

- Plan: [plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md](plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md). De stand, de aantallen en drie bijstellingen staan in het hoofdstuk *Stand na blok 1*.
- Nieuwe bronnen met bronduiding: de twee GEMMA Online-pagina's en de specificatie ([bronduiding](modellen/ggm/bronduidingen/model/2026-vng-gemma-online-koppeling-met-ggm.md)), het huidige GEMMA-GGM-model ([bronduiding](modellen/ggm/bronduidingen/model/2026-vng-gemma-ggm-2024-12-13.md)) en de Bedrijfsarchitectuur-wiki ([bronduiding](modellen/ggm/bronduidingen/overig/2026-vng-bedrijfsobjectenwiki-bedrijfsobjecten.md)).
- De parser kent nu `abstract` en de map van een diagram (`package_id`).
- `tools/gemma_ggm.py` (`markeer`, `groepen`, `afleiden`, `open`, `check`) vult de registers in `modellen/ggm/gemma-ggm/`. Er staat nog geen oordeel van de AI in.

## Volgende klus: blok 2

1. `groepen.yaml`: de 24 open oude groepen voortzetten (op de package: `oud`, `grond: oordeel`, `reden`) of laten vervallen (`uitkomst: vervalt`, `reden`).
2. `markering.yaml`: de 526 open objecten beoordelen, per beleidsdomein, met `uv run python tools/gemma_ggm.py open --beleidsdomein "<naam>"` (IMBOR: `--imbor`). De criteria staan in het plan (*Hoe de AI oordeelt*). Schrijf `bo`, `grond: oordeel`, `reden` en bij nee `regel`. Bij twijfel: `bo: open` met `voorleggen`. Archiefkopieën: zet de levende kopie op BO met `neemt_over_van`.
3. Draai `markeer` opnieuw (het oordeel blijft staan), dan `check`. Leg de twijfelgevallen in één bundel voor, met context en meerkeuzeopties. Schrijf het antwoord van de redacteur in `besluit:`.
4. AKKOORD van de redacteur op de registers, daarna een commit met prefix `add`.

## Andere open klussen

- De beoordeling van Graf herzien (GGM 3.0.0 heeft *Graf* uit IMBOR 2025, als specialisatie van *Straatmeubilair*; raakt terugmelding 3). Denkniveau hoog, skill `gemma-archimate-model-update`.
- [plannen/2026-10-18-afleidbare-indeling.md](plannen/2026-10-18-afleidbare-indeling.md), hoofdstuk 5, stap 1 tot en met 7. Denkniveau middel.

## Modeladvies

Blok 2 is oordeelswerk over ongeveer 550 objecten en groepen: denkniveau hoog. Begin een nieuwe Sessie, want deze heeft de context gevuld met analyses die nu in het plan en de registers staan.

## Startprompt

```text
Lees wikis/gemma-archimate-model/handoff.md en het plan plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md. Voer blok 2 uit: groepen.yaml en markering.yaml invullen volgens de criteria in het plan, per beleidsdomein met tools/gemma_ggm.py open; de besluiten van de redacteur in het plan gelden en worden niet opnieuw gevraagd. Leg alleen twijfel voor, in één bundel met meerkeuzeopties. Commit na AKKOORD met prefix add en commit-check.
```
