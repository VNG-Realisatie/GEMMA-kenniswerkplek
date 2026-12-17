# softwarecatalogus-wiki (knowledge-base)

Deze wiki valt onder de repository-Rules in `../../AGENTS.md`. Als die niet al in de Context staan: lees dat bestand voordat je iets wijzigt. Het lopende werk staat in [werkwijze/plannen/2026-11-25-requirements-softwarecatalogus.md](werkwijze/plannen/2026-11-25-requirements-softwarecatalogus.md) en, voor het informatiemodel, in [werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md](werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md) (op branch `GIV-gemeenten`), de overdracht in [handoff.md](handoff.md).

## Domein

- De vernieuwing van de Softwarecatalogus van VNG. De wiki werkt het programma van eisen (PvE, Bijlage 1.2 van de aanbesteding) uit tot een volledige, bouwbare set requirements, op basis van bronnen die de redacteur verzamelt: uitwerkingen, aanvullingen en de GitHub-omgeving `VNG-Realisatie/Softwarecatalogus`. Er volgen meer bronnen (besluit van de redacteur, 2026-12-01).
- De wiki maakt zichtbaar waar bronnen elkaar tegenspreken en wat nog ontbreekt.
- Doelgroep: de opdrachtgever, de inkopers en de bouwers van de vernieuwing. Een specificatie moet zonder de bronnen te begrijpen en objectief toetsbaar zijn.
- Taal: Nederlands; namen uit het PvE (rollen, functionaliteitgroepen) letterlijk.

- Deze repository is openbaar: projectdocumentatie (planning, partijen, notities van en aan de bouwer) hoort hier niet; vraag bij twijfel eerst de redacteur.

## Waar staat wat

| Onderwerp | Bestand |
|---|---|
| Bronnen: status, voorrang, issues lezen, verwijzen (ook voor collega's), opslag | [docs/bronnen.md](docs/bronnen.md) |
| Issues beoordelen | [werkwijze/regels/issues-beoordelen.md](werkwijze/regels/issues-beoordelen.md) |
| Bronduiding | [werkwijze/regels/bronduiding.md](werkwijze/regels/bronduiding.md) |
| Specificaties | [werkwijze/regels/specificaties.md](werkwijze/regels/specificaties.md) |
| Informatiemodel: bron is `werkwijze/informatiemodel/*.yaml`, de pagina is gegenereerd | [werkwijze/regels/specificaties.md](werkwijze/regels/specificaties.md#informatiemodel) |
| Testdatabase: bron is `werkwijze/testdatabase/testdatabase.yaml`, pagina en JSON zijn gegenereerd | [werkwijze/regels/specificaties.md](werkwijze/regels/specificaties.md#acceptatiecriteria) |

Lees het bestand dat bij je taak hoort voordat je begint.

## Skills

- `softwarecatalogus-bron-toevoegen` — een document, model of momentopname toevoegen.
- `softwarecatalogus-criteria-indikken` — de acceptatiecriteria van een pakket PvE-eisen indikken tot één voorstel in `werkwijze/indikken/`.

## Standaard Workflow

Voor de overige stappen is er nog geen skill. Werk volgens het plan, met skill `wiki-kennis-ingest` als basis. Een pagina wordt gecontroleerd met `uv run python -m llmwiki validate --schema page <bestand>`. De redacteur beoordeelt de pagina's zelf, niet via `git diff` (2026-12-01).
