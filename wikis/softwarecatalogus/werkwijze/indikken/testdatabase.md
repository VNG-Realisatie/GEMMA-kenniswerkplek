# Testdatabase

Eén vaste beginstand voor de tests van alle pakketten, met de namen en waarden van het [GIV-Gemeenten](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md). De bouwer zet haar vóór elke testronde terug, want een test mag haar wijzigen, zoals bij samenvoegen. Er staat alleen in wat een test nodig heeft. Alle namen en adressen zijn verzonnen, behalve de GEMMA-concepten; datums zijn ten opzichte van de testdag. Controle: `uv run python tools/testdatabase.py`.

## Organisatie

De website is `www.<naam>.example` en het algemene e-mailadres `info@<naam>.example`, met het laatste woord van de organisatienaam: `www.noord.example`. Gemeenten en samenwerkingen behoren tot de sector Gemeenten; een gemeente heeft een CBS-nummer.

| Organisatienaam | Soort organisatie | Deelname | Registratiestatus | Registratiebeheerder | Is lid van | Is deelnemer van | Contactpersoon |
|---|---|---|---|---|---|---|---|
| Leverancier Noord | Leverancier | Aanbieder | Actief | Aanbieder | | | Sanne |
| Leverancier Zuid | Leverancier | Aanbieder | Actief | Aanbieder | Community Plein | | Joost |
| Leverancier Ver | Leverancier | Aanbieder | Actief | Derde | | | |
| Leverancier Nieuw | Leverancier | Aanbieder | Ter beoordeling | Aanbieder | | | |
| Leverancier Oud | Leverancier | Aanbieder | Inactief | Aanbieder | | | Otto |
| Gemeente Oost | Gemeente | Afnemer | Actief | | Community Plein | Samenwerking Ring | Pieter |
| Gemeente West | Gemeente | Afnemer | Actief | | | Samenwerking Ring | Wim |
| Gemeente Dal | Gemeente | Aanbieder, Afnemer | Actief | Aanbieder | | | Daan |
| Samenwerking Ring | Samenwerking | Afnemer | Actief | | | | Wim |
| Community Plein | Community | Aanbieder | Actief | Aanbieder | | | Sanne |
| VNG | Koepelorganisatie | | Actief | | | | Fatima |

- Samenwerking Ring heeft samenwerkingtype ICT-samenwerking.
- Leverancier Oud heeft als Reden van Inactief: Gestopt met leveren aan gemeenten.
- Gemeente Oost registreerde Leverancier Ver; die heeft geen accounts en dus geen contactpersoon.
- Nora Post (`nora@test.example`) meldde Leverancier Nieuw aan en bevestigde haar e-mailadres; zij heeft nog geen account.

## Gebruikersaccount en accountkoppeling

Elk account is Actief en heeft een ingestelde tweede factor, behalve Tom: die is Uitgenodigd, en zijn uitnodiging ging 8 dagen geleden uit en is verlopen. Het e-mailadres is `<voornaam>@test.example`, in een mailbox die de tester kan openen. Een bezoeker is een venster zonder account.

| Account | Achternaam | Is gekoppeld aan | Gebruikersrol | Functie |
|---|---|---|---|---|
| Fatima | Vos | VNG | Functioneel beheerder | |
| Vera | Smit | VNG | VNG-raadpleger | |
| Sanne | Berg | Leverancier Noord | Aanbod-beheerder | |
| Sanne | Berg | Community Plein | Aanbod-beheerder | |
| Bas | Kramer | Leverancier Noord | Aanbod-beheerder | |
| Joost | Dijk | Leverancier Zuid | Aanbod-beheerder | Productmanager |
| Otto | Blom | Leverancier Oud | Aanbod-beheerder | |
| Pieter | Bakker | Gemeente Oost | Gebruik-beheerder | Informatiemanager |
| Ria | Prins | Gemeente Oost | Gebruik-raadpleger | |
| Wim | Maas | Gemeente West | Gebruik-beheerder | |
| Wim | Maas | Samenwerking Ring | Gebruik-beheerder | |
| Tom | Wit | Gemeente West | Gebruik-raadpleger | |
| Daan | Visser | Gemeente Dal | Aanbod-beheerder, Gebruik-beheerder | |

## Softwareproduct en softwareversie

Elk softwareproduct is een applicatie met licentievorm Gesloten en een korte omschrijving. De aanbieder registreerde het zelf, behalve Burgerloket en Afsprakenmodule: die registreerde Gemeente Oost.

| Productnaam | Is van | Cloud dienstverleningsmodel | Leverbaarheid | Versies | Is geschikt voor | Registratiebeheerder | Contactpersoon |
|---|---|---|---|---|---|---|---|
| Zaaksysteem | Leverancier Noord | SaaS | Leverbaar | 1.0 Einde ondersteuning; 2.0 Ondersteund | Generiek zaakafhandelcomponent | Aanbieder | Sanne |
| Archiefpakket | Leverancier Noord | On-premises (self managed) | Niet meer leverbaar | 1.0 Einde ondersteuning | Archiefbeheercomponent | Aanbieder | Sanne |
| Belastingsysteem | Leverancier Zuid | On-premises (self managed) | Leverbaar | 1.0 Ondersteund | Belastingencomponent | Aanbieder | Joost |
| Servicebus | Gemeente Dal | On-premises (self managed) | Leverbaar | 1.0 Ondersteund | Gemeentelijke servicebuscomponent | Aanbieder | Daan |
| Burgerloket | Leverancier Ver | On-premises (self managed) | Leverbaar | 1.0 Ondersteund | Mijngemeentecomponent | Derde | |
| Afsprakenmodule | Leverancier Ver | On-premises (self managed) | Leverbaar | 1.0 Ondersteund | Mijngemeentecomponent | Derde | |

Zaaksysteem draait op Hosting Noord (Nederland, Nederlands recht) en heeft een compliancy met de standaardversie StUF ZKN 3.10.

## Dienst

| Dienstnaam | Is van | Diensttype | Is aangeboden voor | Hostinglocatie | Jurisdictie | Registratiebeheerder |
|---|---|---|---|---|---|---|
| Hosting Noord (hostingdienst) | Leverancier Noord | | | Nederland | Nederlands recht | Aanbieder |
| Implementatie Zuid | Leverancier Zuid | Implementatieondersteuning | Zaaksysteem | | | Aanbieder |

## Koppeling en ondersteuningsniveau

| Koppeling | Links | Rechts | Loopt via | Richting | Geregistreerd door | Registratiebeheerder | Koppelingstatus |
|---|---|---|---|---|---|---|---|
| 1 | Zaaksysteem | Belastingsysteem | | Rechts | Leverancier Noord | Aanbieder | Aangeboden, In gebruik |
| 2 | Zaaksysteem | Belastingsysteem | Servicebus | Rechts | Leverancier Noord | Aanbieder | Aangeboden |
| 3 | Zaaksysteem | LV-BAG - Basisregistratie Adressen en Gebouwen | | Links | Gemeente Oost | Afnemer | In gebruik |

| Koppeling | Aanbieder | Ondersteuningsniveau | Datum bevestiging |
|---|---|---|---|
| 1 | Leverancier Noord | Onderdeel van het product | |
| 1 | Leverancier Zuid | Onderdeel van het product | |
| 2 | Leverancier Noord | Onderdeel van het product | |
| 2 | Leverancier Zuid | Werkt nu | 30 dagen geleden |

Koppeling 1 heeft één aansluiting: kant Beide, protocol API, zonder maatwerk, met StUF ZKN 3.10.

## Gebruik

De afnemer registreerde elk gebruik zelf.

| Is van | Betreft | Versie | Gebruiksstatus | Wordt gebruikt voor | Draait op | Is voor deelnemer | Contactpersoon |
|---|---|---|---|---|---|---|---|
| Gemeente Oost | Zaaksysteem | 2.0 | In productie | Generiek zaakafhandelcomponent | Hosting Noord | | Pieter |
| Gemeente Oost | Belastingsysteem | 1.0 | Gepland | Belastingencomponent | | | Pieter |
| Gemeente Oost | Koppeling 1 | | Gepland | | | | |
| Gemeente Oost | Koppeling 3 | | In productie | | | | |
| Gemeente West | Zaaksysteem | 1.0 | Uit te faseren | Generiek zaakafhandelcomponent | Hosting Noord | | Wim |
| Gemeente West | Burgerloket | 1.0 | In productie | Mijngemeentecomponent | | | Wim |
| Samenwerking Ring | Belastingsysteem | 1.0 | In productie | Belastingencomponent | | Gemeente West | Wim |

Het gebruik van Zaaksysteem door Gemeente Oost heeft een interne notitie, één risico en één maatregel.

## Document en overeenkomst

| Documentnaam | Documenttype | Gaat over | Gedeeld |
|---|---|---|---|
| Certificaat Zuid | ISO-certificering | Leverancier Zuid | |
| Testrapport Zaaksysteem | Testrapport | Compliancy van Zaaksysteem met StUF ZKN 3.10 | |
| DPIA Oost | DPIA | Gebruik van Zaaksysteem door Gemeente Oost | Nee |

| Overeenkomstnaam | Overeenkomsttype | Aanbieder | Afnemer | Betreft | Ingangsdatum | Gedeeld |
|---|---|---|---|---|---|---|
| Abonnement Zaaksysteem | Abonnement | Leverancier Noord | Gemeente Oost | Gebruik van Zaaksysteem | 1 jaar geleden | Nee |

## Referentiearchitectuur

De GEMMA-release van 2026-10-02 is ingelezen.

## Invoer van de tests

Niet in de beginstand: deze organisaties en personen voert een test in.

| Organisatienaam | Soort organisatie | Ingevoerd door |
|---|---|---|
| Community Bron | Community | Bram Kok, met het aanmeldformulier |
| Gemeente Meer | Gemeente | Fatima, bij het opvoeren |
| Leverancier Kust | Leverancier | Pieter, als ontbrekende aanbieder |
| Community Haven | Community | Ria, met het aanmeldformulier |

- Bram Kok (`bram@test.example`) meldt Community Bron en Leverancier Ver aan; hij heeft nog geen account.
- Mila Groen (`mila@test.example`) wordt contactpersoon van Gemeente Meer.
- Lotte (`lotte@test.example`) voegt Pieter toe aan Gemeente Oost, zonder naam.
- Eva Bos (`eva@test.example`) vraagt toegang bij Gemeente Oost.
- Iris Mol (`iris@test.example`) voegt Fatima toe aan Gemeente Dal.

## Tests die overal gelden

Eén keer testen, niet per pakket. Wat de catalogus moet doen, staat bij de eis.

| Test | Eis |
|---|---|
| Maak een applicatie niet meer leverbaar, kies eerst *Annuleren* en bevestig daarna | [Meldingen en bevestigen](../../specificaties/eisen/ux-vormgeving.md#meldingen-en-bevestigen) |
| Sla een wijziging op | [Meldingen en bevestigen](../../specificaties/eisen/ux-vormgeving.md#meldingen-en-bevestigen) |
| Verstuur een formulier met een leeg verplicht veld en een ongeldig e-mailadres | [Validatie en foutmeldingen](../../specificaties/eisen/ux-formulier-richtlijnen.md#validatie-en-foutmeldingen) |
| Vul een website in als `vng.nl`, en kies een applicatie door een deel van de naam te typen | [Invoervelden](../../specificaties/eisen/ux-formulier-richtlijnen.md#invoervelden) |
| Doorloop een formulier van meer stappen, ga terug en weer vooruit | [Hergebruik van gegevens](../../specificaties/eisen/ux-formulier-richtlijnen.md#hergebruik-van-gegevens) |
| Vervang één tekst bij een veld en bekijk haar op twee schermen | [Teksten](../../specificaties/eisen/ux-formulier-richtlijnen.md#teksten) |
| Zoek op een naam die niet bestaat | [Schermpatronen](../../specificaties/eisen/ux-vormgeving.md#schermpatronen) |
| Verstuur een publiek formulier en bevestig via de e-mail | [Niet-functioneel 92](../../specificaties/eisen/niet-functioneel.md#92-inloggen-met-twee-factoren) |
| Open als gebruik-raadpleger een applicatie van de eigen organisatie | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) |

Wachttijden, logging en toegankelijkheid toont de bouwer aan met een testrapport.
