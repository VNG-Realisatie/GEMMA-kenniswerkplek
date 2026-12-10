# Handoff

Overdracht van 2026-12-10; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de vrijgegeven specificaties in de [release note](docs/release-note.md) en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08, met de tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`.

## Gedaan op 2026-12-10, branch `GIV-gemeenten`

- Blok 1 van het [plan GIV-Gemeenten](werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md): de regels voor het informatiemodel ([specificaties.md](werkwijze/regels/specificaties.md#informatiemodel)) maken van het model het GIV-Gemeenten, een zuiver conceptueel model (MIM niveau 2). De regel *Branches* in `../../AGENTS.md` staat een feature branch toe.
- Blok 2: `tools/informatiemodel.py` met tests. Nieuw in de YAML (alle velden optioneel; de bestaande YAML is niet omgezet en rendert ongewijzigd):
  - Specialisatie: `van` (objecttype), `keuze` (naam van de generalisatie), `indeling` (`disjunct` of `overlappend`), `volledig` (`true`); gelijk binnen één keuze.
  - Relatie: `van`, `naar`, `kardinaliteit_van`, `kardinaliteit_naar` (alle vier of geen), `terugnaam`.
  - `soort: regel`: `nummer` (bijvoorbeeld R1) en `bij` (objecttype); staat als sectie *Regels* bij het objecttype en als noot op de plaat.
  - Op elk begrip en attribuut `giv` (`element`, `ontbreekt: true`, `afwijking`) en `vastlegging` (tekst); op een objecttype `archimate_type` en `gemma_type` samen.
  - `pagina.yaml` heeft een sleutel `vastlegging` (titel, bijgewerkt, inleiding) voor de nieuwe pagina [Vastlegging](specificaties/informatiemodel%20en%20begrippen/vastlegging.md): afbeelding op het GIV, vastlegging per element, soorten uit de referentiearchitectuur; nog leeg tot de YAML `giv` en `vastlegging` krijgt.
  - Platen: `platen/<sectie>.svg` per domein met structuur en `platen/overzicht.svg` zonder attributen, via Graphviz; ze verschijnen pas als de YAML structuur heeft.
  - `dekking` controleert alleen nog of elk `archi`-id (element of relatie) in het jongste Archi-model bestaat; `skelet` en de view-vergelijking zijn vervallen.

## Volgende klus op `GIV-gemeenten`

Blok 3 van het plan: het domein Organisatie omzetten in de YAML (specialisaties met generalisatie, relaties met uiteinden, regels R1 en R2, `giv` en `vastlegging`) en de plaat op leesbaarheid beoordelen. Denkniveau hoog; de redacteur beoordeelt plaat en pagina. Open beslissingen uit blok 1: het tussenbegrip *Gemeentelijke organisatie*, en Referentieconcept verbreden of Architectuurconcept.

## Volgende klus op `development` (ongewijzigd)

1. De redacteur beoordeelt [UX](specificaties/eisen/ux.md) en [Niet-functionele eisen](specificaties/eisen/niet-functioneel.md).
2. De vragen aan de product owner voorleggen, met de nieuwe over UX (wanneer een wizard, beginwaarden samenwerkingtype), en de antwoorden verwerken.
3. Organisatie 63 bijstellen met de functionele testbevindingen ([todo](todo.md#testbevindingen-verwerken)).
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

De Archi-todo (*Archi-model aanpassen*) vervalt met dit plan; ze wordt in blok 5 opgeschoond.

## Advies en startprompt

Nieuwe Sessie voor blok 3, denkniveau hoog: Fable 5.2 of Opus 5.5.

> Wiki softwarecatalogus, branch GIV-gemeenten: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en het plan werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md; voer blok 3 uit (domein Organisatie omzetten, plaat laten beoordelen). Commit met prefix update:.
