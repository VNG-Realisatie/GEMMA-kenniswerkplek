# Handoff

Overdracht van 2026-12-16; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de release note en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08 (tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`).

## Stand

- Op `development`: het GIV-Gemeenten is het informatiemodel; alle eisen, de data-migratie, de UX-pagina's en de UX-teksten volgen het. De [leeswijzer](specificaties/leeswijzer.md) legt de opbouw uit. De sectie *Wijzigingen* geeft de wijzigingen ten opzichte van de vrijgave van 2026-12-08, zonder tussenstappen.
- Controles (`llmwiki lint`, pytest, `informatiemodel.py render --controleer`, `dekking.py`) zijn schoon, op de meldingen bij pakket 1 hieronder na.
- [Eisen aan het logisch model](specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md) noemt de codes van het GIV (Softwaretype, Koppelingtype, Organisatierol); dat is bedoeld, de eisen gebruiken de termen van het GIV-Gemeenten.

## Volgende stappen

1. De vragen aan de product owner voorleggen ([todo](todo.md)) en de antwoorden verwerken.
2. De voorstellen van pakket 3 en 5 overnemen in de specificatie (sessie 2, zie hieronder).
3. Vrijgeven: na akkoord van de redacteur `development` naar `main` mergen, met een tag.
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

## Acceptatiecriteria indikken (2026-12-16)

Volgens het [plan](werkwijze/plannen/2026-12-16-acceptatiecriteria-indikken.md). Alle zeven pakketten zijn ingedikt; pakket 1, 2, 4, 6 en 7 zijn overgenomen, met de open vragen en tekstcorrecties die daarbij hoorden. De controles zijn schoon op de bekende meldingen over `testbevindingen/` en `testdatabase.md` na.

Pakket 1 (organisatie): overgenomen in [Organisatie](specificaties/eisen/organisatie.md#acceptatiecriteria).

- De vorm voor de volgende pakketten staat in [Specificaties](werkwijze/regels/specificaties.md#acceptatiecriteria), *Ingedikte pagina* en *Een voorstel overnemen*: de criteria in clusters onder de eisen, met bronnen per cluster. Die vorm is een aanname. De [verantwoording](werkwijze/indikken/organisatie.md) zegt waar elk oud criterium bleef.
- Wacht op de product owner ([todo](todo.md)), als open vraag bij 64, 65 en 66: de herindeling (65-O10 en 66-O12 staan er nog), een aanmelding samenvoegen, en de wensen die als eis behandeld moeten worden.
- Niet schoon, buiten dit werk: `dekking.py` meldt `testbevindingen/data` en drie fouten over `specificaties/testdatabase/testdatabase.md`; `llmwiki lint` de drie testexports in `testbevindingen/` (daardoor faalt ook `tests/test_lint.py`).

Testdatabase (2026-12-16): de bron is [testdatabase.yaml](werkwijze/testdatabase/testdatabase.yaml), in de ids van het GIV-Gemeenten; `tools/testdatabase.py render` maakt de [pagina](specificaties/testdatabase/testdatabase.md) en [testdatabase.json](specificaties/testdatabase/testdatabase.json) voor de bouwer, en `informatiemodel.py render` draait de controle mee. Aangevuld met wat het model verplicht stelt (verzonnen CBS-nummers 9901–9903, omschrijvingen, softwareversies, sector Gemeenten).

Overgenomen en ingedikte pakketten gaan niet apart langs de product owner: hij leest alleen de vragen in [todo](todo.md) (werkwijze van de redacteur, 2026-12-16). Open punten uit een pakket horen dus als vraag in de todo.

Pakket 3 (aanbod vastleggen): stap 4 is klaar.

- Voorstel: [aanbod-vastleggen.md](werkwijze/indikken/aanbod-vastleggen.md), 14 eisen, van 138 naar 33 criteria in 10 clusters, 138 testregels. Aanbod 18 staat onder *Nog niet ingedikt*. De testdatabase is aangevuld.
- Geen open vragen bij het voorstel; aannames staan als *aanname* onder *Aangevuld*. Besloten door de redacteur (2026-12-16): een dienst kan niet meer leverbaar worden, zoals software (C33).
- Bij het overnemen te wijzigen in het GIV-Gemeenten: een applicatie heeft minstens één referentiecomponent, R4 geldt niet bij het registreren van een hostingdienst, en Dienst krijgt een Leverbaarheid met een datum. Ook de UX-teksten, en de testregels van Toegangsbeveiliging C17 (aantal afnemers van Belastingsysteem); zie *Getoetst aan* in het voorstel.
- Voor pakket 5 (gebruik): 38-O2, O3, O5, O6 en O7, 40-O28 en 41-O12 zijn dubbel met dit voorstel.

Pakket 5 (gebruik): stap 4 is klaar.

- Voorstel: [gebruik.md](werkwijze/indikken/gebruik.md), 16 eisen, van 158 naar 33 criteria in 8 clusters, 131 testregels. Gebruik 46 staat onder *Nog niet ingedikt*. 38 is helemaal dubbel met pakket 3 (C24, C25).
- Geen open vragen bij het voorstel; aannames staan als *aanname* onder *Aangevuld*. De testdatabase is aangevuld met BAG Extract 2.1.
- Besloten door de redacteur (2026-12-16): een afnemer geeft bij elk gebruik een toelichting om te delen, los van de interne notitie (C32); uitwisselen met een CMDB kan ook op het scherm, met een bestand (C33, wens); vergelijkbare gemeenten vergelijk je op al het gebruik, of alleen op software, diensten of koppelingen (C27); de GEMMA wijst de intermediairs aan op de view *Definitie intermediaircomponenten* (C12). Die view staat nog niet in de release ([todo](todo.md), beheerder van de GEMMA).
- C32 en C33 staan niet op nummervolgorde: criteria worden na het voorleggen niet hernummerd.
- Bij het overnemen te wijzigen in het GIV-Gemeenten: Gebruik krijgt een Toelichting, en *loopt via* volgt de view met intermediairs. In de specificatie: 40-O6, 44 (omschrijving en O2), 37-O5 (107 slaat een onvolledig gebruik wel op), de open vraag bij 32 over andere sectoren (vervallen), *Filteren pakketoverzicht* in de autorisatiematrix, *Signaal* in Begrippen, en de UX-teksten. Zie *Getoetst aan* in het voorstel.
- Voor pakket 7: uitwisselen met een CMDB via de API hoort bij API 105 en 107; met een bestand staat het in pakket 5 (C33).
- Uit pakket 7: bij Gebruik C30 toevoegen dat een nieuwe hostinglocatie apart telt.

Uit pakket 7, voor sessie 2: 2-O6, 14-O4, 15-O5 en 37-O5 dwingen verplichte gegevens ook via de API af; API 106 en 107 slaan een onvolledig object wel op (besluit van de redacteur, 2026-12-13).

### Overnemen

`tools/overnemen.py <pakket>` verplaatst de criteria en meldt wat met de hand moet ([Specificaties](werkwijze/regels/specificaties.md#acceptatiecriteria), *Een voorstel overnemen*). Uitgeprobeerd op een kopie van de wiki: alle zes de pakketten gaan over zonder nieuwe fouten in `dekking.py`, `nummeren.py` en `testdatabase.py`.

Sessie 1 (pakket 2, 4, 6 en 7) is gedaan. Sessie 2: pakket 3 (aanbod-vastleggen) en 5 (gebruik), op Opus 5.5, hoog: zij wijzigen het GIV-Gemeenten (Leverbaarheid van een dienst, Toelichting bij een gebruik, *loopt via*). De vorm die pakket 1 kreeg, geldt voor alle pakketten tot de redacteur anders beslist.

## Advies en startprompt

Werkwijze van de redacteur (2026-12-13): hij leest de pagina's niet zelf; leg de vragen per drie voor in de chat, zo dat ze zonder de pagina te beantwoorden zijn.

Archi-export: sinds de laatste export kwamen Buitengemeentelijke voorziening *realiseert* Standaard en Organisatie *heeft contactpersoon* (was *heeft aanspreekpunt*) erbij. Opnieuw exporteren als de redacteur Archi wil bijwerken; importeren is zijn stap.

Volgende stap: punt 2 (sessie 2). Denkniveau hoog (Opus 5.5), in een nieuwe Sessie. Daarna punt 1, de vragen aan de product owner.

> Wiki softwarecatalogus, branch development: lees wikis/softwarecatalogus/AGENTS.md en handoff.md. Neem pakket 3 en 5 over met tools/overnemen.py en werkwijze/regels/specificaties.md, *Een voorstel overnemen*, met de wijzigingen in het GIV-Gemeenten, de UX-teksten en de testdatabase die daarbij horen. Draai de controles en werk handoff.md bij. Commit niet; vragen volgens AGENTS.md, Vragen.
