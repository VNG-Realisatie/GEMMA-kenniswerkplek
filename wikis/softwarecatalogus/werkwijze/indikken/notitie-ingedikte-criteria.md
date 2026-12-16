# Notitie: ingedikte acceptatiecriteria

Stand van 2026-12-16.

De acceptatiecriteria van zeven onderwerpen zijn herschreven: 841 losse criteria zijn nu 203 criteria in 55 clusters. Een criterium beschrijft één handeling van een gebruiker, met wat de catalogus dan doet of toont. Daaronder staan testregels.

## Tellingen

| Onderwerp | PvE | Oude criteria | Clusters | Nieuwe criteria | Vervallen criteria |
|---|---|---|---|---|---|
| [Organisatie](organisatie.md) | 63–71 | 130 | 9 | 37 | 17 |
| [Toegangsbeveiliging](toegangsbeveiliging.md) | 78–85 | 133 | 7 | 26 | 17 |
| [Aanbod vastleggen](aanbod-vastleggen.md) | 2–10, 14–18 | 138 | 10 | 33 | 10 |
| [Aanbod vinden en in bulk bijwerken](aanbod-vinden.md) | 1, 11–13, 19–21 | 68 | 7 | 19 | 4 |
| [Gebruik](gebruik.md) | 31–46 | 160 | 8 | 33 | 25 |
| [Referentiearchitectuur](referentiearchitectuur.md) | 72–77 | 123 | 7 | 30 | 6 |
| [Content en configuratie, API](content-en-api.md) | 22–27, 86, 104–107 | 89 | 7 | 25 | 4 |
| **Totaal** | | **841** | **55** | **203** | **83** |

- **Vervallen** betekent bijna altijd dubbel: de regel staat al bij een andere eis of in het informatiemodel, of het was alleen een verwijzing.
- Van de andere oude criteria zijn er 727 opgegaan in de nieuwe en staan er 25 in een inleiding, tabel of de autorisatiematrix. Zes zijn niet ingedikt: twee wachten op een besluit over de herindeling (65, 66), vier gaan over beoordelingen, na de eerste oplevering (18, 46).
- Van de 203 nieuwe criteria horen er 30 bij een wens.
- Waar elk oud criterium bleef, staat per onderwerp in de tabel *Van oud naar nieuw* (links hierboven).

## Wat er veranderde

- **In de eisen:** de criteria staan in de volgorde waarin een gebruiker werkt, over de grenzen van de PvE-eisen heen. Elke eis verwijst naar haar criteria. Bronnen staan per cluster, niet meer in elke zin. Bij het herschrijven zijn ook gaten gevuld en tegenspraken opgelost.
- **In het informatiemodel (GIV-Gemeenten):** een applicatie heeft minstens één referentiecomponent, een dienst kan *niet meer leverbaar* zijn, een gebruik heeft een toelichting om te delen, en een hostingdienst mag bestaan voordat er software op draait.
- **In de andere specificaties:** de UX-teksten zeggen wanneer een veld verplicht is. De autorisatiematrix, de begrippen en de data-migratie zijn aangepast aan de criteria.

## Wat je eraan hebt

- **Product owner:** je leest per handeling wat een gebruiker kan, zonder de bronnen erbij. Wensen zijn gemarkeerd, zodat je ziet wat vervalt als je er een schrapt.
- **Bouwer:** alles over één handeling staat bij elkaar, met wat niet mag en de uitzonderingen. *(automatisch)* wijst aan wat je met een testrapport aantoont.
- **Tester:** elke testregel zegt wie je bent, wat je doet en wat je ziet, met accounts en gegevens uit de [testdatabase](../../specificaties/testdatabase/testdatabase.md), één beginstand voor alle tests.

## Oordeel over de kwaliteit

De specificatie is duidelijk beter bruikbaar: korter, met minder dubbeling en direct te testen. Zij is goed genoeg om mee te bouwen en te testen, met deze kanttekeningen:

