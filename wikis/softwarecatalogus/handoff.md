# Handoff

Overdracht van 2026-12-11; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de vrijgegeven specificaties in de [release note](docs/release-note.md) en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08, met de tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`.

## Gedaan op `GIV-gemeenten`

- Blok 1–4 van het [plan GIV-Gemeenten](werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md): regels, `tools/informatiemodel.py`, alle domeinen omgezet, [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) met platen, [Afbeelding op het GIV](specificaties/informatiemodel%20en%20begrippen/afbeelding-op-het-giv.md) en [Eisen aan het logisch model](specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md).
- Blok 5 (2026-12-11): eisen, data-migratie, proces Toegangsbeveiliging, README, issues en `todo.md` gebruiken de termen van het GIV-Gemeenten (soort organisatie, deelname, soort softwareproduct, *wordt gebruikt voor*, *is geschikt voor* enzovoort); de rijen *Informatiemodel* in de eisen verwijzen naar de sectie van het GIV-Gemeenten.
  - [Begrippen](specificaties/informatiemodel%20en%20begrippen/begrippen.md) is aanvullend: twaalf dubbele definities zijn naar het model verhuisd (waarden van Gebruikersrol, relatiedefinities, andere termen); Registratiebeheerder is vervangen door *Bijhouden (vermelding)*.
  - De sectie *Archi-model aanpassen* is uit `todo.md` verwijderd (het Archi-model is een bron; blok 6 exporteert het GIV-Gemeenten).
  - Aangepast `werkwijze/regels/specificaties.md` (verwijzing naar Applicatie, termen uit het GIV-Gemeenten).
  - Wijzigingen-rij van 2026-12-11 bij [Organisatie](specificaties/eisen/organisatie.md#wijzigingen), [Toegangsbeveiliging](specificaties/eisen/toegangsbeveiliging.md#wijzigingen) en eis 93; geen wijziging van de inhoud.
  - Controles: `llmwiki lint`, `validate --schema page`, `informatiemodel.py render --controleer`, een eigen controle van links en ankers, pytest.

## Ter beoordeling door de redacteur

1. De selectie van de praatplaat: met overeenkomst, zonder softwareversie, sector en de soorten referentieconcept.
2. Eis 93: het GIV-Gemeenten is het model van de catalogus, het Archi-model een bron.
3. Open vanuit blok 4: Overeenkomst *betreft* Softwareproduct en Dienst naast Gebruik (nodig?); één aanbieder per overeenkomst; contactpersoon `0..*`; Dienst *maakt gebruik van* Dienst niet overgenomen.
4. Afbeelding op het GIV zonder definitie in het GIV: Systeemsoftware → voorzieningstype `infrastructuur`, Verbindingsrol → `Grondslaglijst` (verplicht, aanbevolen, geen). Alternatief: *ontbreekt in het GIV*.
5. Blok 5, keuzes van de AI die de redacteur kan terugdraaien:
   - Besluit van de redacteur, 2026-12-11: *Informatiestroom* vervalt (de term is *gegevensuitwisseling*); het Archi-model is historisch en deze wiki is leidend. Verwerkt in [Bronnen](docs/bronnen.md), de [Voorrang-plaat](specificaties/processen/voorrang.svg), de werkregels en de skill `softwarecatalogus-bron-toevoegen`; de bronduidingen van issues en documenten noemen het Archi-model nog *leidend*, als weergave van hun tijd.
   - De eerdere punten ter beoordeling zijn als akkoord aangenomen.
   - Alleen Organisatie en Toegangsbeveiliging kregen een Wijzigingen-rij; de andere eisenpagina's alleen een nieuwe term, zonder rij.
   - De compliancy-rij `compliancy_indicated` n in de migratie geeft nu "geen Compliancy".
6. De pagina's om te lezen: [Begrippen](specificaties/informatiemodel%20en%20begrippen/begrippen.md), [Organisatie](specificaties/eisen/organisatie.md), [Toegangsbeveiliging](specificaties/eisen/toegangsbeveiliging.md), [Aanbod](specificaties/eisen/aanbod.md), [Gebruik](specificaties/eisen/gebruik.md), [Referentiearchitectuur](specificaties/eisen/referentiearchitectuur.md), [API](specificaties/eisen/api.md), [Data-migratie](specificaties/data-migratie/data-migratie.md) en het [proces Toegangsbeveiliging](specificaties/processen/toegangsbeveiliging-proces.svg).

## Volgende klus op `GIV-gemeenten`

Blok 6: export naar Archi met skill `archimate-export`, per domein een grouping en view zoals de platen (zie het plan). Daarna de branch na akkoord van de redacteur in `development` mergen.

## Volgende klus op `development` (ongewijzigd)

1. De redacteur beoordeelt [UX](specificaties/eisen/ux.md) en [Niet-functionele eisen](specificaties/eisen/niet-functioneel.md).
2. De vragen aan de product owner voorleggen, met de nieuwe over UX (wanneer een wizard, beginwaarden samenwerkingtype), en de antwoorden verwerken.
3. Organisatie 63 bijstellen met de functionele testbevindingen ([todo](todo.md#testbevindingen-verwerken)).
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

## Advies en startprompt

Eerst het oordeel van de redacteur over blok 5. Blok 6 in een nieuwe Sessie, denkniveau middel: Sonnet 5.5 of Opus 5.5.

> Wiki softwarecatalogus, branch GIV-gemeenten: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en het plan werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md; voer blok 6 uit (export van het GIV-Gemeenten naar Archi met skill archimate-export, per domein een grouping en view zoals de platen), verwerk eerst de wijzigingen die de redacteur in blok 5 vraagt. Commit met prefix tools: of update:.
