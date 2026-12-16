# Handoff

Overdracht van 2026-12-16; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de release note en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08 (tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`).

## Stand

- Op `development`: het GIV-Gemeenten is het informatiemodel; alle eisen, de data-migratie, de UX-pagina's en de UX-teksten volgen het. De [leeswijzer](specificaties/leeswijzer.md) legt de opbouw uit. De sectie *Wijzigingen* geeft de wijzigingen ten opzichte van de vrijgave van 2026-12-08, zonder tussenstappen.
- Controles zijn schoon: `llmwiki lint`, pytest, `informatiemodel.py render --controleer`, `dekking.py`.
- [Eisen aan het logisch model](specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md) noemt de codes van het GIV (Softwaretype, Koppelingtype, Organisatierol); dat is bedoeld, de eisen gebruiken de termen van het GIV-Gemeenten.

## Volgende stappen

1. De vragen aan de product owner voorleggen ([todo](todo.md)) en de antwoorden verwerken.
2. Pakket 1 (organisatie): beoordelen en overnemen (zie hieronder).
3. Vrijgeven: na akkoord van de redacteur `development` naar `main` mergen, met een tag.
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

## Acceptatiecriteria indikken (2026-12-16)

Volgens het [plan](werkwijze/plannen/2026-12-16-acceptatiecriteria-indikken.md). Pakket 1 (organisatie): stap 1 tot en met 4 zijn klaar.

- Voorstel: [organisatie.md](werkwijze/indikken/organisatie.md), 9 eisen, van 130 naar 37 criteria in 9 clusters, 124 testregels, met de tabel *PvE-eisen en wensen*. 65-O10 en 66-O12 staan onder *Nog niet ingedikt*. De testdatabase is aangevuld, met Nederlandse namen.
- Besloten door de redacteur (2026-12-16): de vragen bij dit voorstel, verwerkt in de criteria; door met hele onderwerpen (plan, Beslismoment). De skill markeert wensen en geeft per wens advies.
- Als vraag in [todo](todo.md) voor de product owner (niet het voorstel): de herindeling (werkwijze A of B), een aanmelding samenvoegen, en de wensen die als eis behandeld moeten worden ([todo](todo.md)).
- De 8 vragen over samenvoegen zijn beantwoord door de redacteur (2026-12-16) en verwerkt; de vastgelegde samenvoeging wacht op de keuze over de herindeling.
- Stap 6 (overnemen in de specificatie) neemt ook Aanbod 6-O10 en drie herstelpunten in de UX-teksten mee (zie *Getoetst aan*).
- Niet schoon, buiten dit werk: `dekking.py` meldt `testbevindingen/data`, `llmwiki lint` de drie testexports in `testbevindingen/` (daardoor faalt ook `tests/test_lint.py`), en `tests/test_modellen.py` heeft één falende test.

Pakket 2 (toegangsbeveiliging): stap 4 is klaar.

- Voorstel: [toegangsbeveiliging.md](werkwijze/indikken/toegangsbeveiliging.md), 8 eisen, van 133 naar 26 criteria in 7 clusters. De autorisatiematrix en de tabel *Wie ziet welk aanbod* blijven in 79. De testdatabase is aangevuld (Tom Wit, invoer van de tests).
- Geen open vragen: bij 8 punten is het advies verwerkt in de criteria, en de vragen zijn weggehaald (zie [AGENTS.md](../../AGENTS.md#vragen), Vragen).
- Bij het overnemen van pakket 1 mee te nemen: een reden voor het domein in de testregel van Aanmelding activeren (C11), de accountkoppelingen bij VNG als registratiebeheerder in Organisatie verwijderen (C28), en wie contactpersonen aanwijst één keer (zie *Getoetst aan* in het voorstel van pakket 2).

Testdatabase (2026-12-16): de bron is [testdatabase.yaml](werkwijze/testdatabase/testdatabase.yaml), in de ids van het GIV-Gemeenten; `tools/testdatabase.py render` maakt de [pagina](specificaties/testdatabase/testdatabase.md) en [testdatabase.json](specificaties/testdatabase/testdatabase.json) voor de bouwer, en `informatiemodel.py render` draait de controle mee. Aangevuld met wat het model verplicht stelt (verzonnen CBS-nummers 9901–9903, omschrijvingen, softwareversies, sector Gemeenten).

Pakket 1 en 2 gaan niet apart langs de product owner: hij leest alleen de vragen in [todo](todo.md) (werkwijze van de redacteur, 2026-12-16). Open punten uit een pakket horen dus als vraag in de todo.

Pakket 3 (aanbod vastleggen): stap 4 is klaar.

- Voorstel: [aanbod-vastleggen.md](werkwijze/indikken/aanbod-vastleggen.md), 14 eisen, van 138 naar 33 criteria in 10 clusters, 138 testregels. Aanbod 18 staat onder *Nog niet ingedikt*. De testdatabase is aangevuld.
- Geen open vragen bij het voorstel; aannames staan als *aanname* onder *Aangevuld*. Besloten door de redacteur (2026-12-16): een dienst kan niet meer leverbaar worden, zoals software (C33).
- Bij het overnemen te wijzigen in het GIV-Gemeenten: een applicatie heeft minstens één referentiecomponent, R4 geldt niet bij het registreren van een hostingdienst, en Dienst krijgt een Leverbaarheid met een datum. Ook de UX-teksten, en de testregels van Toegangsbeveiliging C17 (aantal afnemers van Belastingsysteem); zie *Getoetst aan* in het voorstel.
- Voor pakket 5 (gebruik): 38-O2, O3, O5, O6 en O7, 40-O28 en 41-O12 zijn dubbel met dit voorstel.
- Niet schoon, buiten dit werk: `dekking.py` meldt ook drie fouten over `specificaties/testdatabase/testdatabase.md` (geen bronlink, swimlane of eisen), sinds de pagina in `specificaties/` staat.

Volgende stap: pakket 4 (aanbod vinden en in bulk bijwerken, PvE 1, 11–13, 19–21). Denkniveau hoog (Opus 5.5). Nieuwe Sessie: ja.

> Wiki softwarecatalogus, branch development: lees wikis/softwarecatalogus/AGENTS.md en handoff.md. Begin pakket 4 (aanbod-vinden) met skill softwarecatalogus-criteria-indikken; de testdatabase en het voorstel van pakket 3 (aanbod-vastleggen) zijn de basis. Pakketten gaan niet apart langs de product owner; zijn vragen staan in todo.md. Commit niet; vragen volgens AGENTS.md, Vragen.

## Advies en startprompt

Werkwijze van de redacteur (2026-12-13): hij leest de pagina's niet zelf; leg de vragen per drie voor in de chat, zo dat ze zonder de pagina te beantwoorden zijn.

Archi-export: sinds de laatste export kwamen Buitengemeentelijke voorziening *realiseert* Standaard en Organisatie *heeft contactpersoon* (was *heeft aanspreekpunt*) erbij. Opnieuw exporteren als de redacteur Archi wil bijwerken; importeren is zijn stap.

Volgende stap: punt 1. Denkniveau middel (Opus 5.5 of Sonnet 5.5). Nieuwe Sessie: niet nodig, wel verstandig als de context vol is.

> Wiki softwarecatalogus, branch development: lees wikis/softwarecatalogus/AGENTS.md en handoff.md. Zet de vragen aan de product owner uit todo.md klaar, per drie in de chat, zo dat ze zonder de pagina te beantwoorden zijn; verwerk de antwoorden. Controles: informatiemodel.py render --controleer, pytest, llmwiki lint, validate --schema page. Commit met prefix update:.
