---
id: leeswijzer
type: specificaties
bijgewerkt: 2026-12-16
---

# Leeswijzer

De specificaties werken het programma van eisen (PvE) uit tot toetsbare eisen. Het PvE blijft de baseline: wat het zegt, blijft zichtbaar; de specificatie voegt acceptatiecriteria toe. Product owner: lees *Pagina's* en *Een eis lezen*. Bouwer: lees alles.

Voor elk scherm en elke handeling gelden, naast de eis zelf: [UX 88](eisen/ux.md#88-intuïtief-en-eenvoudig-te-gebruiken) met zijn richtlijnen, [toegankelijkheid (89)](eisen/niet-functioneel.md#89-digitale-toegankelijkheid), [logging (90)](eisen/niet-functioneel.md#90-logging-van-activiteiten), [publieke formulieren (92)](eisen/niet-functioneel.md#92-inloggen-met-twee-factoren), [fouten en wachten (102)](eisen/niet-functioneel.md#102-informeren-bij-een-fout) en de [rechten (79)](eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten).

## Pagina's

| Pagina's | Wat |
|---|---|
| [Aanbod](eisen/aanbod.md), [Gebruik](eisen/gebruik.md), [Organisatie](eisen/organisatie.md), [Toegangsbeveiliging](eisen/toegangsbeveiliging.md), [Referentiearchitectuur](eisen/referentiearchitectuur.md), [Beheren content en configuratie](eisen/beheren-content-en-configuratie.md) | De eisen per functiegebied van het PvE |
| [API](eisen/api.md), [Niet-functionele eisen](eisen/niet-functioneel.md), [Data-migratie](data-migratie/data-migratie.md) | De eisen die voor de hele catalogus gelden, met de [omzettingstabellen](data-migratie/data-migratie-omzetting.md) |
| [UX](eisen/ux.md) | Eis 88, met de bindende richtlijnen [Formulieren en invoer](eisen/ux-formulier-richtlijnen.md) en [Vormgeving en componenten](eisen/ux-vormgeving.md) en de [UX-teksten](eisen/ux-teksten.md) per gegeven |
| [GIV-Gemeenten](informatiemodel%20en%20begrippen/giv-gemeenten.md) | Het informatiemodel: welke gegevens, relaties en waardenlijsten er zijn, met hun betekenis. Gebouwd wordt hierop, met [Eisen aan het logisch model](informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md) en de [afbeelding op het GIV](informatiemodel%20en%20begrippen/afbeelding-op-het-giv.md) |
| [Begrippen](informatiemodel%20en%20begrippen/begrippen.md) | Termen die niet in het informatiemodel staan: rollen als personen, handelingen, schermen |
| [Procesoverzicht](processen/procesoverzicht.md) | Alle processen in één plaat |
| [Testdatabase](testdatabase/testdatabase.md) | De beginstand voor de tests van de acceptatiecriteria, ook om te laden: [testdatabase.json](testdatabase/testdatabase.json) |

Een gegeven staat op één plek: wat voor de gegevens zelf geldt, in het GIV-Gemeenten; wat afhangt van een rol, moment, handeling of kanaal, in een eis.

## Een pagina lezen

Een pagina per functiegebied heeft vaste onderdelen:

- **Proces**: een swimlane van het proces, met per taak de PvE-eis.
- **Bronnen**: wat elke bron voor dit functiegebied levert.
- **Overzicht**: alle eisen van de pagina in één tabel.
- **De eisen**, gegroepeerd zoals het PvE.
- **Acceptatiecriteria**, als de pagina ze in clusters heeft (nu alleen [Organisatie](eisen/organisatie.md#acceptatiecriteria)): zie *Criteria in clusters*.
- **Wijzigingen**: wat er veranderde ten opzichte van de vrijgave van 2026-12-08 (de tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`), zonder tussenstappen. De besluiten van die vrijgave staan in de [release note](../docs/release-note.md).

## Een eis lezen

Een eis heeft een kenmerkentabel, acceptatiecriteria, conflicten en open vragen.

- **Prioriteit** is *Eis* of *Wens*, zoals in het PvE.
- **Herkomst** is *bestaand* (zoals in het PvE), *gewijzigd*, *aanvullend* (niet in het PvE) of *vervallen*.
- **Status** is *baseline* (alleen het PvE), *voorgesteld* (een concept-document of issue) of *vastgesteld* (een vastgesteld document).
- **Acceptatiecriteria** zijn toetsbaar; de bouwer bouwt ernaar. **Conflicten** zijn bronnen die elkaar tegenspreken; **open vragen** zijn nog niet beslist en leveren nog geen criterium. Het nummer voor een criterium (**O1**, **O2**) telt per eis en blijft bij dat criterium horen: *63-O1* is het eerste criterium van eis 63.

### Criteria in clusters

Op een ingedikte pagina staan de criteria niet bij de eis, maar eronder, in de volgorde waarin een gebruiker werkt. Elke eis noemt haar criteria met een link, en een cluster noemt de eisen die het dekt en zijn bronnen.

- Een criterium heeft een code binnen zijn onderwerp: *Organisatie C29* is criterium C29 van Organisatie. Een code verandert niet.
- *(automatisch)* is niet op een scherm te zien; de bouwer toont het aan met een testrapport. *(wens: …)* vervalt als die wens niet wordt gebouwd.
- De kleine, ingesprongen tekst is voor de tester: wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](testdatabase/testdatabase.md). Een testregel voegt geen eis toe.

## Bronnen

Een criterium eindigt met een link naar de bronduiding: wat een bron betekent voor de eis, met een link naar de bron zelf. Een letterlijk citaat staat tussen aanhalingstekens, *(PvE nr)* verwijst naar het PvE, *(afgeleid: …)* geeft de redenering en zonder verwijzing is het een besluit van de redacteur. Bij criteria in clusters staan de bronnen per cluster. Welke bron voorgaat, staat in [Bronnen](../docs/bronnen.md).
