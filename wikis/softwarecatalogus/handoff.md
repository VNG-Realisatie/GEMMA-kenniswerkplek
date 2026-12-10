# Handoff

Overdracht van 2026-12-10; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de vrijgegeven specificaties in de [release note](docs/release-note.md) en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08, met de tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`.

## Gedaan op 2026-12-10, branch `GIV-gemeenten`

- Blok 1 van het [plan GIV-Gemeenten](werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md): de regels voor het informatiemodel ([specificaties.md](werkwijze/regels/specificaties.md#informatiemodel)) maken van het model het GIV-Gemeenten, een zuiver conceptueel model (MIM niveau 2) met een afbeelding op het GIV, een pagina *Vastlegging*, de YAML leidend en het Archi-model als bron. De regel *Branches* in `../../AGENTS.md` staat een feature branch toe.
- Nog niet omgezet: de YAML, het script en de pagina's volgen in blok 2–5; tot dan beschrijven de regels de eindtoestand.

## Volgende klus op `GIV-gemeenten`

Blok 2 van het plan: `tools/informatiemodel.py` uitbreiden (specialisatie met generalisatie, relatie met uiteinden, `soort: regel`, velden `vastlegging` en `giv`, pagina *Vastlegging*, platen via Graphviz, `dekking` naar id-controle), met tests. Denkniveau middel.

## Volgende klus op `development` (ongewijzigd)

1. De redacteur beoordeelt [UX](specificaties/eisen/ux.md) en [Niet-functionele eisen](specificaties/eisen/niet-functioneel.md).
2. De vragen aan de product owner voorleggen, met de nieuwe over UX (wanneer een wizard, beginwaarden samenwerkingtype), en de antwoorden verwerken.
3. Organisatie 63 bijstellen met de functionele testbevindingen ([todo](todo.md#testbevindingen-verwerken)).
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

De Archi-todo (*Archi-model aanpassen*) vervalt met dit plan; ze wordt in blok 5 opgeschoond.

## Advies en startprompt

Nieuwe Sessie voor blok 2, denkniveau middel: Sonnet 5.5.

> Wiki softwarecatalogus, branch GIV-gemeenten: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en het plan werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md; voer blok 2 uit (tools/informatiemodel.py met tests), zonder de YAML-inhoud om te zetten. Commit met prefix tools:.
