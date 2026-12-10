# Handoff

Overdracht van 2026-12-10; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de vrijgegeven specificaties in de [release note](docs/release-note.md) en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08, met de tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`.

## Gedaan op 2026-12-10, branch `GIV-gemeenten`

- Blok 1–3 van het [plan GIV-Gemeenten](werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md): regels, `tools/informatiemodel.py`, domein Organisatie.
- Blok 4: Aanbod, Gebruik, Account en Referentiearchitectuur omgezet zoals Organisatie. Resultaat: [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/informatiemodel.md), [Vastlegging](specificaties/informatiemodel%20en%20begrippen/vastlegging.md), platen [Aanbod](specificaties/informatiemodel%20en%20begrippen/platen/aanbod.svg), [Gebruik](specificaties/informatiemodel%20en%20begrippen/platen/gebruik.svg), [Account](specificaties/informatiemodel%20en%20begrippen/platen/account.svg), [Referentiearchitectuur](specificaties/informatiemodel%20en%20begrippen/platen/referentiearchitectuur.svg) en [overzicht](specificaties/informatiemodel%20en%20begrippen/platen/overzicht.svg).
  - Elke relatie heeft uiteinden en kardinaliteiten, met het Archi-id waar het Archi-model haar kent; elk element heeft `giv`.
  - Tool: het overzicht toont alleen relaties die een domeingrens overschrijden; een sectie met `pagina: vastlegging` staat op *Vastlegging* in plaats van in het GIV-Gemeenten.

## Ter beoordeling door de redacteur

De platen en de pagina's, en deze keuzes van de AI:

1. Specialisaties. Softwaretype wordt Applicatie en Systeemsoftware (*soort software*), Koppelingtype wordt Interne en Externe koppeling (*soort koppeling*): de gebruiker zegt "een externe koppeling", de lijst ligt vast, en de soort heeft een eigen relatie. Diensttype en Documenttype blijven waardenlijsten: de functioneel beheerder vult ze aan. Referentieconcept is verbreed, met zes specialisaties (*soort referentieconcept*, disjunct, niet volledig): Referentiecomponent, Technologiecomponent, Bedrijfsobject, Standaard, Standaardversie en Buitengemeentelijke voorziening (die verhuist van Gebruik naar Referentiearchitectuur). *Standaard, Standaardversie* is gesplitst.
2. Relaties vanaf de specifiekste soort: Applicatie *is geschikt voor* Referentiecomponent en Systeemsoftware *is geschikt voor* Technologiecomponent; Applicatie *beheert of raadpleegt* Bedrijfsobject; een koppeling *verbindt* een applicatie (links) en, als interne koppeling, *verbindt met* een applicatie of, als externe koppeling, met een buitengemeentelijke voorziening (rechts).
3. Vorm van drie begrippen. Compliancy blijft een objecttype, omdat een document (testrapport) erover gaat. Hostingoptie wordt een attribuut van Gebruik, omdat een relatie niet naar een waardenlijst wijst. *Registreert voor deelnemer* wordt Gebruik *is voor deelnemer* Gemeente, met R7.
4. Relaties die alleen in het Archi-model of een definitie stonden: *sluit*, *betreft* (gebruik en overeenkomst), *heeft contactpersoon*, *hoort bij* (contactpersoon → account), *gaat over* (document), *is afkomstig uit*, *is ingedeeld in*, *vraagt*, *heeft versie*, *omvat*, *loopt via* en *wisselt uit*. Nieuwe regels R4–R7. Niet overgenomen: Dienst *maakt gebruik van* Dienst (in het Archi-model, geen eis noemt haar).
5. Kardinaliteiten: één aanbieder en één afnemer per overeenkomst (GIV: een of meer); een account is aan een of meer organisaties gekoppeld (Toegangsbeveiliging 81), terwijl Gebruikersrol nog "een account zonder accountkoppeling" noemt; contactpersoon `0..*` aan beide kanten.
6. Namen: Softwarenaam, Dienstnaam, Documentnaam, Documentdatum, Overeenkomstnaam, Referentiearchitectuurnaam, Conceptnaam, Domeinnaam, Versieaanduiding; relaties als zin. De accountkoppeling is de relatie Account *is gekoppeld aan* Organisatie; het woord accountkoppeling blijft in tekst.
7. Naar *Technische gegevens* op de pagina Vastlegging: GEMMA type, laatste inlog, laatste activiteit en bronsysteem, naast Object ID, ArchiMate-type, Onvolledig en Mutatiedatum.
8. Afbeelding op het GIV met een aanname: Systeemsoftware → `infrastructuur`, Verbindingsrol → Grondslaglijst, Diensttype → Leveranciersroltypelijst (met afwijking), Protocol → `typeKoppeling`.
9. Archi: een *heeft waardenlijst*-relatie krijgt geen opvolger, zoals bij Organisatietype; de waardenlijsten Softwaretype en Koppelingtype vervallen, hun Archi-id's van Applicatie en Systeemsoftware staan bij de specialisaties.

## Volgende klus op `GIV-gemeenten`

Na het oordeel van de redacteur: correcties in blok 4, daarna blok 5: eisen, begrippen, migratie en processen naar de termen van het GIV-Gemeenten (onder meer *organisatietype*, *organisatierol*, *registreert voor deelnemer*, *gebruikt voor*, Standaard van referentiecomponent, Hostingoptie, Softwaretype, Koppelingtype), de rijen *Informatiemodel* naar `informatiemodel.md`, en `todo.md` opschonen.

## Volgende klus op `development` (ongewijzigd)

1. De redacteur beoordeelt [UX](specificaties/eisen/ux.md) en [Niet-functionele eisen](specificaties/eisen/niet-functioneel.md).
2. De vragen aan de product owner voorleggen, met de nieuwe over UX (wanneer een wizard, beginwaarden samenwerkingtype), en de antwoorden verwerken.
3. Organisatie 63 bijstellen met de functionele testbevindingen ([todo](todo.md#testbevindingen-verwerken)).
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

## Advies en startprompt

Correcties van de redacteur in blok 4: in dezelfde Sessie. Blok 5 in een nieuwe Sessie, denkniveau middel: Sonnet 5.5 of Opus 5.5.

> Wiki softwarecatalogus, branch GIV-gemeenten: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en het plan werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md; voer blok 5 uit (eisen, begrippen, migratie en processen naar de termen van het GIV-Gemeenten; rijen Informatiemodel naar informatiemodel.md; todo.md opschonen), en leg de pagina's voor aan de redacteur. Commit met prefix update:.
