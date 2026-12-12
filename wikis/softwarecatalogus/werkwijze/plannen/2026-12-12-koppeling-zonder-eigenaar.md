# Plan: koppeling zonder eigenaar

## Context

Bij het lezen van de gewijzigde eisen (blok 3 van het [plan impact GIV-Gemeenten](2026-12-12-impact-giv-gemeenten-op-de-eisen.md)) liep de koppeling met een eigenaar vast: een concept bij een gekozen aanbieder, een vooraf ingevulde aanbieder, weigeren en opnieuw kiezen, zelfbouw als aparte soort, en bij de migratie samenvoegen naar een aanbieder, die bij een intermediair vaak de verkeerde is. De redacteur koos een ander perspectief (2026-12-12): een koppeling is gedeelde kennis zonder eigenaar; een gebruik bewijst dat zij bestaat, en elke betrokken aanbieder geeft aan hoeveel zekerheid hij erover biedt.

## Besluiten van de redacteur (2026-12-12)

- **Geen eigenaar.** Een koppeling heeft geen eigenaar; Aanbieder en Afnemer *is eigenaar van* Koppeling vervallen, net als zelfbouw als aparte soort, het concept bij een gekozen aanbieder, de vooraf ingevulde aanbieder en het weigeren met een signaal (Gebruik 40, Data-migratie 30, commits van 2026-12-12). De registrator wordt vastgelegd.
- **Identiteit.** Eén koppeling per combinatie van links, rechts en intermediair, zonder uitzondering (vervangt R10). Links is de applicatie die op het scherm altijd links staat, de eerst gekozen.
- **Bestaan en status.** Een gebruik is het bewijs dat een koppeling bestaat en geïmplementeerd is. Een aanbieder kan een koppeling opvoeren die nog niemand gebruikt. Een koppeling bestaat zolang zij minstens één gebruik of één zekerheidsniveau heeft; haar status volgt daaruit (*in gebruik*, *aangeboden*), zonder eigen aanbodstatus.
- **Zekerheidsniveau.** Relatieklasse per betrokken aanbieder (links, rechts, intermediair): Aanbieder *geeft zekerheid over* Koppeling, hoogstens één per aanbieder, met Zekerheidsniveau en een optionele Toelichting. Geen relatie is geen uitspraak. Vaste waardenlijst, niet aan te vullen door de functioneel beheerder; de catalogus toont de betekenis als aanvullende uitleg:

| Waarde | Betekenis |
|---|---|
| Niet ondersteund | De aanbieder kent de koppeling, maar werkt er niet aan mee en doet geen uitspraak over werking; vervangt Afgewezen. |
| Bevestiging | De aanbieder bevestigt dat de koppeling nu werkt, zonder toezegging over de toekomst. |
| Inspanningsverklaring | De aanbieder spant zich in om de koppeling werkend te houden. |
| Toezegging | De aanbieder houdt de koppeling werkend bij nieuwe releases en wijzigt niets eenzijdig; implementeert de koppeling een standaard, dan voert hij wijzigingen in die standaard binnen een redelijke termijn door; waar nodig maakt hij afspraken met de aanbieders aan de andere kant. |

- Geen Garantie: verantwoordelijkheid voor nakoming hoort in de overeenkomst tussen afnemer en aanbieder, niet in een openbaar register.
- **Registratiebeheerder van een koppeling.** Afnemer: zij registreerde de koppeling en geen aanbieder gaf een zekerheidsniveau; de registrator houdt de gegevens bij. Aanbieder: minstens één betrokken aanbieder gaf een zekerheidsniveau; die aanbieders houden de gegevens bij (richting, protocol, standaardversie, bedrijfsobjecten), en de afnemer verliest het schrijfrecht, zoals bij in beheer nemen (Aanbod 6). VNG: de functioneel beheerder, bij een conflict of als geen betrokken aanbieder meer deelneemt. Derde vervalt voor een koppeling.
- **Dienst.** Een dienst voor een koppeling is dienstverlening (R4, R14) en staat los van het zekerheidsniveau.
- **Zichtbaarheid.** Zekerheidsniveaus zijn aanbod en voor iedereen zichtbaar. Een aanbieder ziet de koppelingen met zijn applicaties, om een niveau te kunnen geven, maar niet welke afnemers ze gebruiken (PvE 40, 84).
- **Migratie.** Per combinatie van links, rechts en intermediair één koppeling, met een gebruik per afnemer (gebruiksstatus en interne notitie uit haar registratie); geen zekerheidsniveaus; registrator VNG, registratiebeheerder VNG tot een aanbieder een niveau geeft. De betrokken aanbieders krijgen een signaal. Verschillen tussen de registraties van afnemers worden zo goed mogelijk samengevoegd; het migratieverslag noemt ze.

## Gevolgen

| Plek | Wat |
|---|---|
| Model (`werkwijze/informatiemodel/aanbod.yaml`, `organisatie.yaml`, `gebruik.yaml`, `pagina.yaml`) | Koppeling: eigenaarrelaties, Afgewezen en Aanbodstatus vervallen; Registratiebeheerder met regel (afnemer, aanbieder, VNG); relatieklasse met Zekerheidsniveau en Toelichting; waardenlijst Zekerheidsniveau; R3 en R10 herschreven, regel voor bestaan en status; Wijzigingen-rij |
| `tools/informatiemodel.py`, `tools/archi_export.py` en tests | Relatieklasse tussen Aanbieder en Koppeling; vervallen elementen uit de export |
| Eisen | Gebruik 40 (registreren, terug naar eenvoudig), 41, 42 (maatwerk tegenover standaard); Aanbod 6, 8, 9, 16; Toegangsbeveiliging 79 (tabel, zichtbaarheid); Organisatie (eigenaar van koppelingen); API 106, 107; Referentiearchitectuur 72; Niet-functioneel en Beheren content en configuratie waar ze eigenaar of afwijzen noemen |
| Data-migratie | Data-migratie 30 en de omzettingstabel |
| Overig | Begrippen, procesplaat Gebruik (`specificaties/processen/gebruik-proces.bpmn`), `docs/issues.md` waar een issue naar de eigenaar verwijst |

## Werkwijze

| Blok | Wat | Denkniveau | Model |
|---|---|---|---|
| 1 | Model volgens de besluiten; `informatiemodel.py render`, `render --controleer`, pytest; Archi-export bijwerken. Namen van nieuwe relaties en de regel voor bestaan voorleggen in de chat. | Hoog | Opus 5.5 |
| 2 | Eisen, data-migratie en overige plekken volgens de tabel *Gevolgen*; wat op 2026-12-12 over concept, weigeren en eigenaar is toegevoegd, vervalt; `llmwiki lint`, `validate --schema page`. | Middel | Sonnet 5.5 of Opus 5.5 |
| 3 | Redacteur leest Gebruik 40 en Data-migratie 30; handoff en commit. | Middel | Sonnet 5.5 |

Blok 1 en 2 in één nieuwe Sessie als de context het toelaat. De redacteur beslist over namen (blok 1) en leest (blok 3).

## Handoff

Gedaan (2026-12-12): besluiten hierboven; blok 1 en 2. Besluiten van de redacteur in blok 1: de relatieklasse heet Zekerheidsniveau; de richting hoort bij de identiteit (links en rechts omwisselen met de richting omgekeerd geeft dezelfde koppeling); een koppeling loopt via hoogstens één intermediair; Niet ondersteund is een zichtbare uitspraak zonder werking op bestaan, status en registratiebeheerder, en kan door de aanbieders van beide kanten gegeven zijn.

Blok 3 af (2026-12-12): de redacteur las Gebruik 40 en Data-migratie 30 en keurde de afgeleide punten goed, met twee besluiten: een betrokken aanbieder kan een afnemer het gebruik van een koppeling voorstellen, één gebruik per afnemer, dus niet als de afnemer haar al gebruikt of er een voorstel openstaat (Aanbod 8); na het samenvoegen van aanbieders bepaalt de resulterende aanbieder welk zekerheidsniveau blijft, niet de functioneel beheerder (Organisatie 65). Het plan is afgerond.
