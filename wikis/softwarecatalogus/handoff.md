# Handoff

Overdracht van 2026-12-12; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de vrijgegeven specificaties in de [release note](docs/release-note.md) en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08, met de tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`.

## Gedaan op `GIV-gemeenten`

- Blok 1–4 van het [plan GIV-Gemeenten](werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md): regels, `tools/informatiemodel.py`, alle domeinen omgezet, [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) met platen, [Afbeelding op het GIV](specificaties/informatiemodel%20en%20begrippen/afbeelding-op-het-giv.md) en [Eisen aan het logisch model](specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md).
- Blok 5 (2026-12-11): eisen, data-migratie, proces Toegangsbeveiliging, README, issues en `todo.md` gebruiken de termen van het GIV-Gemeenten (soort organisatie, deelname, soort softwareproduct, *wordt gebruikt voor*, *is geschikt voor* enzovoort); de rijen *Informatiemodel* in de eisen verwijzen naar de sectie van het GIV-Gemeenten.
  - [Begrippen](specificaties/informatiemodel%20en%20begrippen/begrippen.md) is aanvullend: twaalf dubbele definities zijn naar het model verhuisd (waarden van Gebruikersrol, relatiedefinities, andere termen); Registratiebeheerder is vervangen door *Bijhouden (vermelding)*.
  - De sectie *Archi-model aanpassen* is uit `todo.md` verwijderd (het Archi-model is een bron; blok 6 exporteert het GIV-Gemeenten).
  - Aangepast `werkwijze/regels/specificaties.md` (verwijzing naar Applicatie, termen uit het GIV-Gemeenten).
  - Wijzigingen-rij van 2026-12-11 bij [Organisatie](specificaties/eisen/organisatie.md#wijzigingen), [Toegangsbeveiliging](specificaties/eisen/toegangsbeveiliging.md#wijzigingen) en eis 93; geen wijziging van de inhoud.
  - Controles: `llmwiki lint`, `validate --schema page`, `informatiemodel.py render --controleer`, een eigen controle van links en ankers, pytest.

## Blok 6 (2026-12-11): export naar Archi

- `tools/archi_export.py` zet het GIV-Gemeenten om naar de invoer van de skill `archimate-export`; regel in `werkwijze/regels/specificaties.md`, test in `tools/tests/test_sc_archi_export.py`. Objecten en relaties zonder attributen, prefix `giv-gemeenten`, per domein een Grouping, geen views.

## Oordeel van de redacteur verwerkt (2026-12-12)

- Koppeling is de relatieklasse van twee relaties: Applicatie *heeft interne koppeling met* Applicatie (self-loop) en Applicatie *heeft externe koppeling met* Buitengemeentelijke voorziening, zoals in het Archi-model; de specialisaties Interne en Externe koppeling en *verbindt (met)* vervallen. `informatiemodel.py` kent `relatieklasse: <id van een entiteit>` (plaat: de lijn via een punt, gestippeld naar het vak van de entiteit); `archi_export.py` maakt een Association van Koppeling naar de relatie en koppelt een bestaande. Aangepast: Gebruik 40, de omzettingstabel van de migratie, de praatplaat.
- Overeenkomst is optioneel, kan gedeeld worden (attribuut Gedeeld) en betreft alleen gebruiken; *betreft* Softwareproduct en Dienst vervallen. Gebruik 36 aangepast; vragen aan de product owner: nu of later, en ziet de VNG-raadpleger een overeenkomst die niet gedeeld is ([todo](todo.md)).
- Contactpersoon heeft Naam (1) en Telefoonnummer (0..1) en hoort 1..1 bij een account.
- Dienst *maakt gebruik van* Dienst, op het GIV afgebeeld als Voorzieningaanbod *omvat* Voorzieningaanbod; gekoppeld aan de Archi-relatie *maakt gebruikt van*.
- De waardenlijsten van het GIV zijn voorbeelden; de afbeelding erop heeft wijzigingen van het GIV tot gevolg (inleiding van [Afbeelding op het GIV](specificaties/informatiemodel%20en%20begrippen/afbeelding-op-het-giv.md) en van het GIV-Gemeenten).
- Punten 2 en 5 akkoord; de pagina's om te lezen staan in [todo](todo.md#te-lezen-door-de-redacteur).
- Proefexport tegen het Archi-model van 2026-12-03b: 22 nieuwe en 37 gekoppelde elementen, 87 nieuwe en 40 gekoppelde relaties. De interne en externe koppeling worden nieuwe relaties: in Archi lopen ze tussen Software (en BGV → Software), in het GIV-Gemeenten vanaf Applicatie; de oude Archi-relaties blijven ongemoeid.

## Ter beoordeling door de redacteur

1. Contactpersoon–Account 1..1 is gelezen als: elke contactpersoon hoort bij precies één account en elk account heeft precies één contactpersoon. Bedoeld was misschien: een account heeft hoogstens één contactpersoon (0..1).
2. Telefoonnummer van de contactpersoon is optioneel (0..1), naam verplicht.
3. Een overeenkomst die niet gedeeld is, ziet alleen de afnemer zelf (tot de product owner over de VNG-raadpleger beslist).
4. Gebruik 36 en 40 kregen geen Wijzigingen-rij (de pagina heeft er geen).

## Volgende klus op `GIV-gemeenten`

1. De redacteur exporteert tegen een actuele kopie van het Archi-model: `uv run python wikis/softwarecatalogus/tools/archi_export.py <kopie.archimate> -o export.archimate`, leest het rapport, importeert in Archi op een kopie (skill `archimate-export`, sectie Export and import), draait `archimate_sync.ajs` en maakt de views op de groupings.
2. Daarna de branch na akkoord van de redacteur in `development` mergen.

## Volgende klus op `development` (ongewijzigd)

1. De redacteur beoordeelt [UX](specificaties/eisen/ux.md) en [Niet-functionele eisen](specificaties/eisen/niet-functioneel.md).
2. De vragen aan de product owner voorleggen, met de nieuwe over UX (wanneer een wizard, beginwaarden samenwerkingtype), en de antwoorden verwerken.
3. Organisatie 63 bijstellen met de functionele testbevindingen ([todo](todo.md#testbevindingen-verwerken)).
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

## Advies en startprompt

Wacht op het oordeel van de redacteur over de punten hierboven en op de import in Archi. Verwerken: nieuwe Sessie, denkniveau middel (Sonnet 5.5 of Opus 5.5).

> Wiki softwarecatalogus, branch GIV-gemeenten: lees wikis/softwarecatalogus/AGENTS.md en handoff.md; het oordeel over blok 5 is verwerkt (koppeling als relatieklasse, overeenkomst optioneel); verwerk de opmerkingen van de redacteur over de punten ter beoordeling en over de import in Archi. Commit met prefix update: of tools:.
