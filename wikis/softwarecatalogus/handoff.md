# Handoff

Overdracht van 2026-12-11; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de vrijgegeven specificaties in de [release note](docs/release-note.md) en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08, met de tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`.

## Gedaan op 2026-12-10, branch `GIV-gemeenten`

- Blok 1–3 van het [plan GIV-Gemeenten](werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md): regels, `tools/informatiemodel.py`, domein Organisatie.
- Blok 4: Aanbod, Gebruik, Account en Referentiearchitectuur omgezet zoals Organisatie. Resultaat: [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md), Vastlegging (nu twee pagina's), platen [Aanbod](specificaties/informatiemodel%20en%20begrippen/platen/aanbod.svg), [Gebruik](specificaties/informatiemodel%20en%20begrippen/platen/gebruik.svg), [Account](specificaties/informatiemodel%20en%20begrippen/platen/account.svg), [Referentiearchitectuur](specificaties/informatiemodel%20en%20begrippen/platen/referentiearchitectuur.svg) en [overzicht](specificaties/informatiemodel%20en%20begrippen/platen/overzicht.svg).
  - Elke relatie heeft uiteinden en kardinaliteiten, met het Archi-id waar het Archi-model haar kent; elk element heeft `giv`.
  - Tool: het overzicht toont alleen relaties die een domeingrens overschrijden; een sectie met `pagina: vastlegging` staat op *Vastlegging* in plaats van in het GIV-Gemeenten.

## Gedaan op 2026-12-11, correcties in blok 4

- Software heet Softwareproduct (attribuut Productnaam, keuze *soort softwareproduct*); *wordt gebruikt voor*; leden van een community zijn gemeenten, leveranciers en samenwerkingen (drie relaties *is lid van*); Compliancy zonder ondersteuningsindicatie, het testrapport *gaat over* de compliancy; geen account zonder accountkoppeling.
- Secties in de volgorde van de specificaties, met een sectie Toegangsbeveiliging (was *Account, accountkoppeling en contactpersoon*; links aangepast); een sectie *Wijzigingen* met redenen en nieuwe inzichten.
- Tool: een relatie met attributen is op de plaat een relatieklasse (Accountkoppeling, Vraagt); het overzicht toont een keuze helemaal of niet, en weer alle relaties tussen getoonde objecten.
- Plan: blok 6, export naar Archi met per domein een grouping en view zoals de platen.
- Pagina Vastlegging gesplitst in [Afbeelding op het GIV](specificaties/informatiemodel%20en%20begrippen/afbeelding-op-het-giv.md) en Logische aanvullingen (nu [Eisen aan het logisch model](specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md)); het paar ArchiMate-type en GEMMA type staat bij het element in de aanvullingen, de aparte tabel vervalt.
- [Praatplaat](specificaties/informatiemodel%20en%20begrippen/platen/praatplaat.svg) bovenaan het GIV-Gemeenten, met een vaste selectie in `pagina.yaml`; het volledige overzicht staat achteraan.
- Overeenkomst op de praatplaat. Pagina's hernoemd: `informatiemodel.md` → `giv-gemeenten.md`, `logische-aanvullingen.md` → `eisen-aan-het-logisch-model.md`, *API en informatiemodel* → [API](specificaties/informatiemodel%20en%20begrippen/api.md) (86, 104–107; swimlane `api-proces`); eis 93 staat als laatste sectie in het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#93-gebaseerd-op-het-informatiemodel), met het GIV-Gemeenten in plaats van het Archi-model als basis.
- Regel: Begrippen vult het GIV-Gemeenten aan; dubbele definities gaan in blok 5 naar het model.

## Ter beoordeling door de redacteur

1. De selectie van de praatplaat: met overeenkomst, zonder softwareversie, sector en de soorten referentieconcept.
2. Eis 93 bijgewerkt: het GIV-Gemeenten is het model van de catalogus, het Archi-model een bron.
3. Open vanuit blok 4: Overeenkomst *betreft* Softwareproduct en Dienst naast Gebruik (nodig?); één aanbieder per overeenkomst; contactpersoon `0..*`; Dienst *maakt gebruik van* Dienst niet overgenomen.
4. Afbeelding op het GIV zonder definitie in het GIV: Systeemsoftware → voorzieningstype `infrastructuur`, Verbindingsrol → `Grondslaglijst` (verplicht, aanbevolen, geen). Alternatief: *ontbreekt in het GIV*.

## Volgende klus op `GIV-gemeenten`

Na het oordeel van de redacteur: blok 5: eisen, begrippen, migratie en processen naar de termen van het GIV-Gemeenten; Begrippen alleen aanvullend (dubbel nu: Applicatie, Informatiemodel, Conceptueel informatiemodel gemeenten, Registrator, Registratiebeheerder, Derde, Voorgesteld gebruik, Maatwerk, Dienstverlener, Informatiestroom, en de gebruikersrollen, waarvan de waarden in het model nog naar Begrippen verwijzen) (onder meer *organisatietype*, *organisatierol*, *registreert voor deelnemer*, *gebruikt voor*, Standaard van referentiecomponent, Hostingoptie, Softwaretype, Koppelingtype, Software als Softwareproduct, ondersteuningsindicatie in Aanbod 4, bezoeker met een account zonder accountkoppeling), de rijen *Informatiemodel* naar `giv-gemeenten.md`, en `todo.md` opschonen. Daarna blok 6: export naar Archi.

## Volgende klus op `development` (ongewijzigd)

1. De redacteur beoordeelt [UX](specificaties/eisen/ux.md) en [Niet-functionele eisen](specificaties/eisen/niet-functioneel.md).
2. De vragen aan de product owner voorleggen, met de nieuwe over UX (wanneer een wizard, beginwaarden samenwerkingtype), en de antwoorden verwerken.
3. Organisatie 63 bijstellen met de functionele testbevindingen ([todo](todo.md#testbevindingen-verwerken)).
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

## Advies en startprompt

Verdere correcties in blok 4: in dezelfde Sessie. Blok 5 in een nieuwe Sessie, denkniveau middel: Sonnet 5.5 of Opus 5.5.

> Wiki softwarecatalogus, branch GIV-gemeenten: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en het plan werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md; voer blok 5 uit (eisen, begrippen, migratie en processen naar de termen van het GIV-Gemeenten; Begrippen alleen aanvullend op het GIV-Gemeenten; rijen Informatiemodel naar giv-gemeenten.md; todo.md opschonen), en leg de pagina's voor aan de redacteur. Commit met prefix update:.
