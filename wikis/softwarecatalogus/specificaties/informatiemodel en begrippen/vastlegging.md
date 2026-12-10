---
id: vastlegging
type: specificaties
bijgewerkt: 2026-12-10
---

<!-- Gegenereerd uit werkwijze/informatiemodel/*.yaml met tools/informatiemodel.py render; niet met de hand bewerken. -->

# Vastlegging

Wat het [GIV-Gemeenten](informatiemodel.md) bewust niet bevat, omdat het conceptueel is, maar wat eisen, de data-migratie of de API wel nodig hebben, en de afbeelding van het GIV-Gemeenten op het GIV. Geen volledig logisch model; het logisch model maakt de leverancier (besluit van de redacteur, 2026-12-10).

De afbeelding op het GIV noemt per element het GIV-element, *ontbreekt in het GIV* of een *bewuste afwijking* met de reden. Een verschil in vorm, zoals een specialisatie in het GIV-Gemeenten en een codelijst in het GIV, is een afbeelding en geen afwijking. De vastlegging noemt alleen wat het GIV niet al vastlegt: formaat, lengte, opmaak, de code van een waarde, identificatie en historie, met een link naar de eis die het vraagt.

## Afbeelding op het GIV

| Element | GIV |
|---|---|
| Aanbieder | `Leveranciersorganisatie` — *bewuste afwijking:* geen leveranciersrol (producent, leverancier, beheerder): de rol volgt uit *is eigenaar van* en uit het diensttype (besluit van de redacteur, 2026-12-03) |
| Aanbieder biedt aan voor Sector | `Organisatie behoort tot Sector` |
| Aanbieder is eigenaar van Dienst | `Leveranciersorganisatie heeft Voorzieningaanbod` |
| Aanbieder is eigenaar van Koppeling | *ontbreekt in het GIV* |
| Aanbieder is eigenaar van Software | `Leveranciersorganisatie heeft Voorzieningaanbod` |
| Aanbieder is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Aanbieder: Ondersteunende link: Link-URL | *ontbreekt in het GIV* |
| Aanbieder: Ondersteunende link: Linknaam | *ontbreekt in het GIV* |
| Aanbieder: Registratiebeheerder | *ontbreekt in het GIV* |
| Afnemer | `Gebruikersorganisatie` |
| Afnemer behoort tot Sector | `Organisatie behoort tot Sector` |
| Afnemer is eigenaar van Koppeling | *ontbreekt in het GIV* |
| Afnemer registreert Gebruik | `Gebruikersorganisatie registreert Voorzieninggebruik` |
| Community | `Organisatietype` |
| Dienst is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Gebruik is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Gemeente | `Organisatietype` |
| Gemeente is deelnemer van Samenwerking | `is onderdeel van` |
| Gemeente: CBS-nummer | *ontbreekt in het GIV* |
| Koepelorganisatie | `Organisatietype` |
| Koppeling is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Leverancier | `Organisatietype` |
| Organisatie | `Organisatie` — *bewuste afwijking:* geen `kvk-nummer` als unieke aanduiding: een community is geen rechtspersoon, en de keuze tussen holding en werkmaatschappij verdwijnt (besluit van de redacteur, 2026-12-01) |
| Organisatie is lid van Community | `is onderdeel van` |
| Organisatie: Contactgegevens: Algemeen e-mailadres | *ontbreekt in het GIV* |
| Organisatie: Contactgegevens: Telefoonnummer | *ontbreekt in het GIV* |
| Organisatie: Contactgegevens: Website | *ontbreekt in het GIV* |
| Organisatie: Korte beschrijving | *ontbreekt in het GIV* |
| Organisatie: Lange beschrijving | *ontbreekt in het GIV* |
| Organisatie: Logo | *ontbreekt in het GIV* |
| Organisatie: Organisatienaam | `organisatienaam` |
| Organisatie: Registratiestatus | *ontbreekt in het GIV* |
| Registratiestatus | *ontbreekt in het GIV* |
| Samenwerking | `Organisatietype` |
| Samenwerking: Samenwerkingtype | *ontbreekt in het GIV* |
| Samenwerkingtype | *ontbreekt in het GIV* |
| Sector | `Sector` — *bewuste afwijking:* zonder `omschrijving`: geen eis gebruikt haar (besluit van de redacteur, 2026-12-03) |
| Sector: Sectornaam | `volledigeNaam` |
| Software is geregistreerd door Organisatie | *ontbreekt in het GIV* |

## Vastlegging per element

| Element | Vastlegging |
|---|---|
| Aanbieder | Organisatierol aanbieder; een organisatie heeft een of twee organisatierollen, een koepelorganisatie ook geen. |
| Afnemer | Organisatierol afnemer. |
| Community | Organisatietype Community. |
| Gemeente | Organisatietype Gemeente; het GIV heeft de codelijst zonder waarden. |
| Koepelorganisatie | Organisatietype Koepelorganisatie. |
| Leverancier | Organisatietype Leverancier. |
| Organisatie | Een intern, uniek ID dat de catalogus toekent (Object ID); geen KvK-nummer ([document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4, §9). |
| Organisatie: Korte beschrijving | Platte tekst van ten hoogste 300 tekens ([Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie)). |
| Organisatie: Lange beschrijving | Opgemaakte tekst met koppen, vet, cursief, lijsten en links ([Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie)). |
| Samenwerking | Organisatietype Samenwerking. |
