# Plan: goedgekeurde specificaties uit GitHub voor de vernieuwing van de Softwarecatalogus

## Context

VNG vernieuwt de Softwarecatalogus, en het programma van eisen (PvE) moet daarvoor worden bijgewerkt en aangevuld. De GitHub-omgeving `VNG-Realisatie/Softwarecatalogus` bevat het PvE (`docs/aanbesteding/Bijlage 1.2 - Programma van eisen.xlsx`, genummerde eisen met functionaliteitgroep, rol, prioriteit Eis of Wens en een user story) en 441 issues. Project 17 *Realisatie softwarecatalogus* koppelt issues aan eisen via het veld `PvE` en houdt per issue een status bij (Refinement, Todo, In Progress, Review, Accepted). Een label of een gesloten issue bewijst geen goedkeuring.

Doel: per functiegebied een pagina met aantoonbaar goedgekeurde specificaties, gemapt op het PvE, plus overzichten van twijfelgevallen en niet-goedgekeurde voorstellen.

## Besluiten van de redacteur

- Wiki-soort `knowledge-base`; review via `git diff` (2026-11-25).
- Eén pagina per functiegebied (2026-11-25).
- De bronnen staan in de wiki, niet in de gedeelde `sources/` (2026-11-25). Gevolgen staan in de AGENTS.md van de wiki, sectie Bronnen.
- Alleen issues die direct over een PvE-eis gaan (2026-11-26): de issues met een PvE-nummer in project 17, Eis en Wens (106 issues voor 105 eisen), plus hun sub-issues (22). Het PvE heeft 108 eisen; 47, 48 en 96 hebben geen issue, eis 57 heeft er twee, en `12.1` in het project staat voor 12a.
- De repository-inhoud (docs, website) wordt genegeerd, want veel is achterhaald; de redacteur wijst later losse bestanden aan (2026-11-26).
- Projectstatus `Accepted` is een sterk signaal, geen bewijs: goedkeuring vraagt een bevestiging in een reactie of PR (2026-11-26).
- Specificaties volgen de ID's van het PvE (2026-11-25).

## Opzet

```text
wikis/softwarecatalogus/
├── AGENTS.md · wiki.yaml · handoff.md
├── plannen/
├── tools/
│   ├── ophalen.py       momentopname via gh (blok 1, klaar)
│   ├── signalen.py      signalen per issue → werkbestand; geen oordeel (blok 2)
│   └── dekking.py       elk issue één categorie, elke goedgekeurde eis in een spec, links heel (blok 5)
├── bronnen/github/<datum>/   pve/, issues/<nr>.md, prs/, issues.json, prs.json, manifest.json
├── bronduidingen/
│   └── issues/<nr>.md   categorie, onderbouwing met citaten, PvE-ID('s)
└── specificaties/
    ├── <functiegebied>.md
    ├── twijfelgevallen.md
    └── niet-goedgekeurd.md
```

De vorm van een specificatie en de goedkeuringsrubriek staan in de AGENTS.md van de wiki.

## Werkwijze: blokken

| Blok | Wat | Denkniveau / model | Gebruiker |
|---|---|---|---|
| 1 | Wiki inrichten, `tools/ophalen.py`, momentopname `2026-11-26` (PvE, project 17), lint en tests groen, commit | middel; Sonnet | klaar |
| 2 | `signalen.py`: per issue PvE-nummer, projectstatus, wie welk label zette, wie reageerde (rol op GitHub), gesloten met PR of zonder, sleutelwoorden van besluiten; dekking van de 108 eisen. Besluitnemers afleiden en voorleggen; de rubriek toetsen op ±10 issues | hoog; Opus | bevestigt besluitnemers en rubriek; commit `rules:` |
| 3 | De 128 issues beoordelen en per issue een bronduiding schrijven, met het PvE-ID; partijen per functionaliteitgroep | hoog; Opus | navragen bij twijfel; commit `add:` per partij |
| 4 | Per functiegebied de specificaties met acceptatiecriteria, uitgaande van de PvE-tekst; twijfelgevallen en niet-goedgekeurd; bestanden die de redacteur aanwijst | hoog; Opus | beoordeelt per functiegebied via `git diff` |
| 5 | `dekking.py`, `llmwiki validate --schema page` op alle pagina's, `llmwiki lint`, `commit-check`; eindadvies | middel; Sonnet | eindreview |

Na elk blok wordt `handoff.md` bijgewerkt.

## Verificatie

- `llmwiki workspace-check`, `lint` en de tests zijn groen; `validate --schema page` is foutloos op `specificaties/` en `bronduidingen/`.
- `manifest.json` noemt de commit van `documentation`, project 17 en 128 issues; elk issue heeft een bestand.
- `dekking.py`: elk issue heeft precies één categorie. Elk goedgekeurd issue staat in een specificatie. Elke specificatie heeft een bronlink en per aspect van de omschrijving een criterium. Elk **[bron]**-criterium linkt naar een bronduiding die het citaat bevat.
- Steekproef door de redacteur: 10 goedgekeurde specificaties en 10 twijfelgevallen tegen GitHub nagelopen.
