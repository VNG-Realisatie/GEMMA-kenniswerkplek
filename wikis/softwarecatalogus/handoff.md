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
- Account heet Gebruikersaccount (GIV, PvE). Contactpersoon is geen entiteit meer maar een rol: Softwareproduct, Dienst en Gebruik *heeft contactpersoon* Gebruikersaccount, Organisatie *heeft aanspreekpunt* Gebruikersaccount (1..\*, vervangt het ja/nee-gegeven). R8: wie aanspreekpunt of contactpersoon is, heeft voornaam en achternaam; R9: het account is gekoppeld aan de organisatie waarvoor het die rol heeft. Getoetst aan: iemand van een gemeente die gebruik-beheerder is bij een samenwerking, en aanspreekpunt en aanbod-beheerder van een community. Het platformargument voor naam en telefoon apart staat als vastlegging bij Gebruikersaccount. Functie vervalt (Toegangsbeveiliging 78); `account.yaml` heet `toegangsbeveiliging.yaml`, en de Grouping in de Archi-export daarmee `domein-toegangsbeveiliging`.
- Domein Documentatie: Document en Overeenkomst met hun relaties (ook *sluit*) en waardenlijsten, eigen kleur in `informatiemodel.py` (geen functiegebied). Rijen *Informatiemodel* in Aanbod, Gebruik, Organisatie en API verwijzen naar de nieuwe secties; Wijzigingen-rij bij Organisatie en het GIV-Gemeenten.
- Referentiearchitectuur: Referentiecomponent heeft een BIV-referentie uit de GEMMA (waarde en reden per aspect), het startpunt voor de eigen BIV-classificatie van een gebruik (dezelfde waardenlijst; de GEMMA gebruikt 1–3, vraag in [todo](todo.md)). Referentieconcept heeft Definitie (was Omschrijving), Toelichting en Architectuurstatus (de GEMMA status); Standaard heeft Beheerder, URL, Toetsing en Toetsing-URL; de status van een standaardversie heet Beheerstatus (Aanbod 1 en 4 mee). Compliancy: het testrapport is een link of een bestand.
- Platen: marge in elk vak en rond de plaat, kardinaliteiten buiten de vakken (`labeldistance`, `labelangle`).
- Dienst *maakt gebruik van* Dienst, op het GIV afgebeeld als Voorzieningaanbod *omvat* Voorzieningaanbod; gekoppeld aan de Archi-relatie *maakt gebruikt van*.
- De waardenlijsten van het GIV zijn voorbeelden; de afbeelding erop heeft wijzigingen van het GIV tot gevolg (inleiding van [Afbeelding op het GIV](specificaties/informatiemodel%20en%20begrippen/afbeelding-op-het-giv.md) en van het GIV-Gemeenten).
- Punten 2 en 5 akkoord; de pagina's om te lezen staan in [todo](todo.md#te-lezen-door-de-redacteur).
- De export bevat dezelfde objecten als de platen: entiteiten en specialisaties, geen waardenlijsten (besluit van de redacteur, 2026-12-12). Export tegen het Archi-model van 2026-12-03b in `wikis/softwarecatalogus/.work/archi-export/` (gitignored): 11 nieuwe en 24 gekoppelde elementen (waarvan 6 groupings nieuw), 65 nieuwe en 37 gekoppelde relaties; de DataObjects van de waardenlijsten in Archi blijven ongemoeid. De interne en externe koppeling worden nieuwe relaties: in Archi lopen ze tussen Software (en BGV → Software), in het GIV-Gemeenten vanaf Applicatie; de oude Archi-relaties blijven ongemoeid.

## Ter beoordeling door de redacteur

1. Gebruik 36 en 40 kregen geen Wijzigingen-rij: Gebruik is nog niet vrijgegeven en heeft geen sectie *Wijzigingen*. Voorstel: zo laten.

Verwerkt (2026-12-12): R8 (voornaam en achternaam verplicht voor aanspreekpunt en contactpersoon) akkoord. Het delen van overeenkomsten en documenten ligt bij de product owner, met als suggestie een instelling per documenttype en overeenkomsttype door de functioneel beheerder ([todo](todo.md)); het model houdt tot dan *Gedeeld* bij beide. De leeslijst in `todo.md` hoeft niet vóór de merge.

## Volgende klus op `GIV-gemeenten`

1. De redacteur exporteert tegen een actuele kopie van het Archi-model: `uv run python wikis/softwarecatalogus/tools/archi_export.py <kopie.archimate> -o wikis/softwarecatalogus/.work/archi-export/giv-gemeenten.archimate` (of de export van 2026-12-12 in die map gebruiken), leest het rapport, importeert in Archi op een kopie (skill `archimate-export`, sectie Export and import), draait `archimate_sync.ajs` en maakt de views op de groupings.
2. Daarna de branch na akkoord van de redacteur in `development` mergen.

## Volgende klus op `development` (ongewijzigd)

1. De redacteur beoordeelt [UX](specificaties/eisen/ux.md) en [Niet-functionele eisen](specificaties/eisen/niet-functioneel.md).
2. De vragen aan de product owner voorleggen, met de nieuwe over UX (wanneer een wizard, beginwaarden samenwerkingtype), en de antwoorden verwerken.
3. Organisatie 63 bijstellen met de functionele testbevindingen ([todo](todo.md#testbevindingen-verwerken)).
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

## Advies en startprompt

Wacht op het oordeel van de redacteur over de punten hierboven en op de import in Archi. Verwerken: nieuwe Sessie, denkniveau middel (Sonnet 5.5 of Opus 5.5).

> Wiki softwarecatalogus, branch GIV-gemeenten: lees wikis/softwarecatalogus/AGENTS.md en handoff.md; het oordeel over blok 5 is verwerkt (koppeling als relatieklasse, overeenkomst optioneel); verwerk de opmerkingen van de redacteur over de punten ter beoordeling en over de import in Archi. Commit met prefix update: of tools:.
