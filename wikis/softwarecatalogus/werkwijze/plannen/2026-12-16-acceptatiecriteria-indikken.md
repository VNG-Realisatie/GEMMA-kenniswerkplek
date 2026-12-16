# Plan: acceptatiecriteria indikken

Voorstel van 2026-12-16, goedgekeurd door de redacteur op 2026-12-16. De voorbereiding is uitgevoerd: [nummeren.py](../../tools/nummeren.py), [dossier.py](../../tools/dossier.py), de [testdatabase](../../specificaties/testdatabase/testdatabase.md), met de tests die overal gelden, en de skill. De pakketindeling staat in [pakketten.py](../../tools/pakketten.py). Alle zeven pakketten zijn ingedikt en overgenomen in de specificatie (2026-12-16); er resten alleen vragen aan de product owner ([todo](../../todo.md)).

## Doel

Minder acceptatiecriteria en teststappen, zonder dat de bouwer iets verliest. De tester ziet alle functionaliteit die op schermen zichtbaar is. Het indikken controleert de eisen meteen op consistentie en compleetheid. De proef met Organisatie 65 is opgegaan in het voorstel voor [Organisatie](../indikken/organisatie.md).

## Pakketten

Een pakket is een heel onderwerp; alleen Aanbod is in tweeën gedeeld. Het resultaat is één voorstel per pakket in `werkwijze/indikken/`, met clusters die over de grenzen van de eisen heen mogen gaan. Elk cluster noemt de eisen die het dekt.

| # | Pakket | PvE | Criteria nu |
|---|---|---|---|
| 1 | Organisatie | 63–71 | 130 |
| 2 | Toegangsbeveiliging | 78–85 | 133 |
| 3 | Aanbod vastleggen | 2–10, 14–18 | 138 |
| 4 | Aanbod vinden en in bulk bijwerken | 1, 11–13, 19–21 | 68 |
| 5 | Gebruik | 31–46 | 160 |
| 6 | Referentiearchitectuur | 72–77 | 123 |
| 7 | Content en configuratie, API | 22–27, 86, 104–107 | 89 |

Data-migratie (30), UX (88) en de niet-functionele eisen vallen erbuiten: die test de tester niet met handelingen op een scherm.

## Voorbereiding, eenmalig

1. **Nummeren.** Een script nummert de originele criteria van de zeven pakketten per eis (O1, O2, …). In een voorstel heten ze 63-O1.
2. **Dossier.** Een script verzamelt per pakket wat de controle nodig heeft: de criteria zonder bronlinks, de relaties, regels en verplichte gegevens uit het GIV-Gemeenten, de verwijzingen van en naar andere eisen, en de rechten uit de autorisatiematrix (Toegangsbeveiliging 79). Het dossier wordt telkens opnieuw gemaakt en niet bewaard.
3. **Testdatabase.** Eén vaste beginstand voor alle pakketten, in tabellen volgens het GIV-Gemeenten; een pakket vult haar aan. Elk criterium krijgt testregels met een account en gegevens daaruit; [testdatabase.py](../../tools/testdatabase.py) controleert ze (besluit van de redacteur, 2026-12-16).
4. **Wat overal geldt.** Geen aparte lijst met regels: UX 88 met zijn richtlijnen, 89, 90, 92, 102 en de rechten van 79 zijn de plek; dubbelingen daartussen vervallen. De testdatabase heeft per onderwerp één test, en een criterium noemt alleen een afwijking (besluit van de redacteur, 2026-12-16).
5. **Skill.** Zij werkt per pakket, met het dossier en de testdatabase.

## Stappen per pakket

| Stap | Wie | Wat |
|---|---|---|
| 1 | AI | De testbevindingen van het pakket in `testbevindingen/` tegen de acceptatiecriteria houden: per bevinding welk criterium zij raakt, of dat er een criterium ontbreekt, en wat een besluit vraagt. |
| 2 | Redacteur en product owner | De vragen uit stap 1 beantwoorden. |
| 3 | AI | De antwoorden verwerken in de specificatie en nieuwe criteria nummeren. |
| 4 | AI | Dossier maken, controleren, clusteren en schrijven. Elk cluster gaat meteen naar het bestand. |
| 5 | Redacteur en product owner | Het voorstel beoordelen en alle vragen in één keer beantwoorden, blokkerende vragen eerst. |
| 6 | AI | Antwoorden verwerken, na akkoord overnemen in de specificatie, en committen als de redacteur dat vraagt. |

Zijn er voor een pakket geen testbevindingen, dan begint het bij stap 4 (stap 1 toegevoegd door de redacteur, 2026-12-16).

Er ligt steeds hoogstens één pakket bij de product owner, terwijl de AI aan het volgende werkt.

## Sessies

| Sessie | Wat | Denkniveau |
|---|---|---|
| 1 | Voorbereiding | Middel; hoog voor de skill en de tests |
| 2 | Testbevindingen van pakket 1 tegen de criteria houden | Hoog |
| 3 | Pakket 1 indikken, met Organisatie 65 als basis | Hoog |
| 4–9 | Per sessie één pakket; eerst de antwoorden op het vorige pakket verwerken | Hoog |

## Beslismoment na pakket 1

Meet het aantal criteria, teststappen en vragen, en noteer wat het dossier miste. Ga door met hele onderwerpen als de redacteur het voorstel in één keer kan beoordelen en steekproeven geen verloren criteria tonen. Lukt dat niet, splits dan de volgende pakketten in tweeën.

Uitkomst van pakket 1: van 130 naar 37 criteria, 124 testregels, 14 vragen; het dossier miste de UX-teksten van het pakket. Besluit: door met hele onderwerpen; de volgende pakketten worden niet gesplitst (besluit van de redacteur, 2026-12-16).
