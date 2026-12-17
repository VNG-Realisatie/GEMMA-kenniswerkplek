# Handoff

Overdracht van 2026-12-17; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de release note en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). Vrijgaven op `main`: 2026-12-08 (tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`) en 2026-12-16 (tag `softwarecatalogus-ingedikte-criteria`).

## Stand

- Op `development`: het GIV-Gemeenten is het informatiemodel; alle eisen, de data-migratie, de UX-pagina's en de UX-teksten volgen het. De [leeswijzer](specificaties/leeswijzer.md) legt de opbouw uit. De sectie *Wijzigingen* geeft de wijzigingen ten opzichte van de vrijgave van 2026-12-08, zonder tussenstappen.
- Acceptatiecriteria indikken ([plan](werkwijze/plannen/2026-12-16-acceptatiecriteria-indikken.md)): alle zeven pakketten staan als criteria met testregels in de specificatie. Waar elk oud criterium bleef, staat in de verantwoording in `werkwijze/indikken/`. Aanbod 18 en Gebruik 46 (beoordelingen, wensen) houden hun oude criteria tot na de eerste oplevering.
- Pakket 3 en 5 zijn als laatste overgenomen, in Aanbod en Gebruik, met wijzigingen in het GIV-Gemeenten, de UX-teksten, de testdatabase, Toegangsbeveiliging 79, Begrippen en Data-migratie 30.
- De vorm (criteria in clusters onder de eisen, bronnen per cluster) is een aanname, tot de redacteur anders beslist.
- [Eisen aan het logisch model](specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md) noemt de codes van het GIV (Softwaretype, Koppelingtype, Organisatierol); dat is bedoeld, de eisen gebruiken de termen van het GIV-Gemeenten.

De controles (`dekking.py`, `llmwiki lint`, de tests) zijn schoon. Het testgereedschap bewaart zijn gegevens in `testbevindingen/data/`; een nieuwe export hoort in een map per testronde ([Bronnen](docs/bronnen.md)).

## Volgende stappen

1. De antwoorden van de product owner van 2026-12-17 zijn verwerkt. De gebruiksstatus (drie waarden) en de versiestatus (vier waarden, met datum) staan los van elkaar. De redacteur heeft de aannames daarbij bevestigd (2026-12-17). De rest staat in [todo](todo.md): widgets, wizard, uitstel van de contracten, kerntaken en de vragen aan ArchiXL.
2. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

Archi-export: loopt achter op het GIV-Gemeenten. Sinds de laatste export kwamen erbij: Buitengemeentelijke voorziening *realiseert* Standaard, Organisatie *heeft contactpersoon* (was *heeft aanspreekpunt*), de Leverbaarheid van een dienst met haar datum, en de Toelichting van een gebruik. Opnieuw exporteren als de redacteur Archi wil bijwerken; importeren is zijn stap.

## Advies en startprompt

Werkwijze van de redacteur (2026-12-13, 2026-12-16): hij leest de pagina's niet zelf; leg de vragen per drie voor in de chat, zo dat ze zonder de pagina te beantwoorden zijn. De product owner leest alleen de vragen in [todo](todo.md), niet de pakketten.

Volgende stap: punt 1. Denkniveau hoog (Opus 5.5), in een nieuwe Sessie.

> Wiki softwarecatalogus, branch development: lees wikis/softwarecatalogus/AGENTS.md en handoff.md. Leg de vragen aan de product owner uit todo.md aan mij voor, per drie, met advies en zo dat ik ze zonder de pagina's kan beantwoorden. Verwerk elk antwoord in de specificatie (criteria, testregels, en zo nodig het GIV-Gemeenten en de testdatabase) en haal de vraag weg uit todo.md en bij de eis. Draai de controles en werk handoff.md bij. Commit niet; vragen volgens AGENTS.md, Vragen.
