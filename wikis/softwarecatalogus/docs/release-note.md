# Release note specificaties

## Vrijgave 2026-12-16

Vrijgegeven met de tag `softwarecatalogus-ingedikte-criteria`, ten opzichte van de vrijgave van 2026-12-08:

- het [GIV-Gemeenten](../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) is het informatiemodel; de eisen, de data-migratie en de UX volgen het;
- de acceptatiecriteria van zeven onderwerpen zijn [ingedikt](../werkwijze/indikken/notitie-ingedikte-criteria.md), met testregels en een [testdatabase](../specificaties/testdatabase/testdatabase.md).

De wijzigingen per eis staan in de sectie *Wijzigingen* van elke pagina.

## Vrijgave 2026-12-08

De besluiten van 2026-12-08 die de specificaties wijzigen, met hun belangrijkste gevolgen, ten opzichte van de stand van 2026-12-03. Vrijgegeven met de tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`. De details staan bij de PvE-eisen.

## Aanbod

| Besluit | Eisen |
|---|---|
| De aanbieder neemt een registratie van een ander *in beheer*; dat vervangt *overnemen*. Zolang dat niet is gebeurd, is een derde of VNG registratiebeheerder. | [6](../specificaties/eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen), [9](../specificaties/eisen/aanbod.md#9-overzicht-van-door-derden-geregistreerde-applicaties-en-aanbieders) |
| Ook een aanbieder kan een ontbrekende applicatie of aanbieder registreren. | [10](../specificaties/eisen/aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder), [67](../specificaties/eisen/organisatie.md#67-een-ontbrekende-aanbieder-registreren) |

## Gebruik

| Besluit | Eisen |
|---|---|
| Een samenwerking bepaalt zelf haar deelnemers; een gemeente kan haar deelname beëindigen. | [39](../specificaties/eisen/gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten) |

## Organisatie

| Besluit | Eisen |
|---|---|
| Een aanmelding telt pas na bevestiging van het e-mailadres, en de functioneel beheerder kan haar afwijzen. | [63](../specificaties/eisen/organisatie.md#63-zelf-een-organisatie-aanmelden), [64](../specificaties/eisen/organisatie.md#64-aanmeldingen-beoordelen-en-activeren) |
| Een organisatie waarvan het aanbod nog wordt gebruikt, wordt niet verwijderd. | [64](../specificaties/eisen/organisatie.md#64-aanmeldingen-beoordelen-en-activeren) |
| Bij samenvoegen gaan alle relaties over en verdwijnt de oude organisatie. | [65](../specificaties/eisen/organisatie.md#65-organisaties-samenvoegen) |
| Gemeenten en samenwerkingen worden met de hand bijgehouden; een overheidsregister geeft alleen een signaal. | [66](../specificaties/eisen/organisatie.md#66-organisaties-opvoeren) |

## Toegangsbeveiliging

| Besluit | Eisen |
|---|---|
| Ingelogde aanbieders zien ook aanbod dat een derde of VNG bijhoudt, maar niet wie het registreerde. | [79](../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) |
| Een account hoort altijd bij een organisatie; vervalt de laatste koppeling, dan wordt het account verwijderd. | [81](../specificaties/eisen/toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie) |
| Toegang tot een bestaande organisatie is aan te vragen met een formulier. | [82](../specificaties/eisen/toegangsbeveiliging.md#82-toegang-vragen-bij-een-bestaande-organisatie) |

## API en informatiemodel

| Besluit | Eisen |
|---|---|
| De publieke API levert geen aanbod dat een derde of VNG bijhoudt. | [104](../specificaties/eisen/api.md#104-het-aanbod-lezen-via-een-publieke-api) |
| In het informatiemodel vervangt Registratiebeheerder de Overnamestatus (nu ook bij dienst en aanbieder) en heeft een account minstens één accountkoppeling. | [Informatiemodel](../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) |

## Data-migratie

| Besluit | Eisen |
|---|---|
| Gemigreerde gebruikers activeren hun account via een uitnodiging bij de livegang. | [30](../specificaties/data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

## Niet-functionele eisen

| Besluit | Eisen |
|---|---|
| Logging heeft vaste bewaartermijnen. | [90](../specificaties/eisen/niet-functioneel.md#90-logging-van-activiteiten) |
| Elk publiek formulier is beschermd tegen spam. | [92](../specificaties/eisen/niet-functioneel.md#92-inloggen-met-twee-factoren) |
