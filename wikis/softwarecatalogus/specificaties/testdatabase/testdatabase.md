---
id: testdatabase
type: specificaties
bijgewerkt: 2026-12-16
---

<!-- Gegenereerd uit werkwijze/testdatabase/testdatabase.yaml met tools/testdatabase.py render; niet met de hand bewerken. -->

# Testdatabase

Eén vaste beginstand voor de tests van alle pakketten, met de namen en waarden van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md). De bouwer zet haar vóór elke testronde terug, want een test mag haar wijzigen, zoals bij samenvoegen. Er staat in wat een test nodig heeft, plus wat het GIV-Gemeenten verplicht stelt. Alle namen en adressen zijn verzonnen, behalve de GEMMA-concepten; een datum is ten opzichte van de testdag.

De bouwer laadt de beginstand uit [testdatabase.json](testdatabase.json), met dezelfde gegevens als deze pagina, in de namen van het GIV-Gemeenten. Een datum als `-P30D` is een duur ten opzichte van de testdag (ISO 8601).

## Organisatie

| Organisatienaam | Soort organisatie | Deelname | Registratiestatus | Reden van Inactief | CBS-nummer | Samenwerkingtype | Registratiebeheerder | Is deelnemer van | Is lid van | Is geregistreerd door | Heeft contactpersoon |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Leverancier Noord | Leverancier | Aanbieder | Actief | | | | Aanbieder | | | | Sanne |
| Leverancier Zuid | Leverancier | Aanbieder | Actief | | | | Aanbieder | | Community Plein | | Joost |
| Leverancier Ver | Leverancier | Aanbieder | Actief | | | | Derde | | | Gemeente Oost | |
| Leverancier Nieuw | Leverancier | Aanbieder | Ter beoordeling | | | | Aanbieder | | | | |
| Leverancier Oud | Leverancier | Aanbieder | Inactief | Gestopt met leveren aan gemeenten | | | Aanbieder | | | | Otto |
| Gemeente Oost | Gemeente | Afnemer | Actief | | 9901 | | | Samenwerking Ring | Community Plein | | Pieter |
| Gemeente West | Gemeente | Afnemer | Actief | | 9902 | | | Samenwerking Ring | | | Wim |
| Gemeente Dal | Gemeente | Aanbieder, Afnemer | Actief | | 9903 | | Aanbieder | | | | Daan |
| Samenwerking Ring | Samenwerking | Afnemer | Actief | | | ICT-samenwerking | | | | | Wim |
| Community Plein | Community | Aanbieder | Actief | | | | Aanbieder | | | | Sanne |
| VNG | Koepelorganisatie | | Actief | | | | | | | | Fatima |

Tenzij de tabel iets anders noemt: Registratiestatus: Actief; Website: `www.<kort>.example`; Algemeen e-mailadres: `info@<kort>.example`; Behoort tot: Gemeenten (elke Afnemer). `<kort>` is het laatste woord van de naam, in kleine letters.

| Sectornaam |
|---|
| Gemeenten |

- Leverancier Ver heeft geen accounts en dus geen contactpersoon.
- Nora Post (`nora@test.example`) meldde Leverancier Nieuw aan en bevestigde haar e-mailadres; zij heeft nog geen account.

## Gebruikersaccount en accountkoppeling

Elk account heeft een ingestelde tweede factor, behalve Tom: zijn uitnodiging ging 8 dagen geleden uit en is verlopen. Het e-mailadres staat in een mailbox die de tester kan openen. Een bezoeker is een venster zonder account.

| Voornaam | Achternaam | Accountstatus |
|---|---|---|
| Fatima | Vos | Actief |
| Vera | Smit | Actief |
| Sanne | Berg | Actief |
| Bas | Kramer | Actief |
| Joost | Dijk | Actief |
| Otto | Blom | Actief |
| Pieter | Bakker | Actief |
| Ria | Prins | Actief |
| Wim | Maas | Actief |
| Tom | Wit | Uitgenodigd |
| Daan | Visser | Actief |

| Gebruikersaccount | Is gekoppeld aan | Gebruikersrol | Functie |
|---|---|---|---|
| Fatima | VNG | Functioneel beheerder | |
| Vera | VNG | VNG-raadpleger | |
| Sanne | Leverancier Noord | Aanbod-beheerder | |
| Sanne | Community Plein | Aanbod-beheerder | |
| Bas | Leverancier Noord | Aanbod-beheerder | |
| Joost | Leverancier Zuid | Aanbod-beheerder | Productmanager |
| Otto | Leverancier Oud | Aanbod-beheerder | |
| Pieter | Gemeente Oost | Gebruik-beheerder | Informatiemanager |
| Ria | Gemeente Oost | Gebruik-raadpleger | |
| Wim | Gemeente West | Gebruik-beheerder | |
| Wim | Samenwerking Ring | Gebruik-beheerder | |
| Tom | Gemeente West | Gebruik-raadpleger | |
| Daan | Gemeente Dal | Aanbod-beheerder, Gebruik-beheerder | |

Tenzij de tabel iets anders noemt: E-mailadres: `<kort>@test.example`; Accountstatus: Actief. `<kort>` is het laatste woord van de naam, in kleine letters.

## Softwareproduct en softwareversie

| Productnaam | Soort softwareproduct | Cloud dienstverleningsmodel | Licentievorm | Licentienaam | Leverbaarheid | Datum niet meer leverbaar | Registratiebeheerder | Is geschikt voor | Heeft contactpersoon | Is geregistreerd door | Is van |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Zaaksysteem | Applicatie | On-premises (self managed), SaaS | Gesloten | | Leverbaar | | Aanbieder | Generiek zaakafhandelcomponent | Sanne | Leverancier Noord | Leverancier Noord |
| Archiefpakket | Applicatie | On-premises (self managed) | Gesloten | | Niet meer leverbaar | 1 jaar geleden | Aanbieder | Archiefbeheercomponent | Sanne | Leverancier Noord | Leverancier Noord |
| Belastingsysteem | Applicatie | On-premises (self managed) | Gesloten | | Leverbaar | | Aanbieder | Belastingencomponent | Joost | Leverancier Zuid | Leverancier Zuid |
| Servicebus | Applicatie | On-premises (self managed) | Open source | EUPL | Leverbaar | | Aanbieder | Gemeentelijke servicebuscomponent | Daan | Gemeente Dal | Gemeente Dal |
| Burgerloket | Applicatie | On-premises (self managed) | Gesloten | | Leverbaar | | Derde | Mijngemeentecomponent | | Gemeente Oost | Leverancier Ver |
| Afsprakenmodule | Applicatie | On-premises (self managed) | Gesloten | | Leverbaar | | Derde | Mijngemeentecomponent | | Gemeente Oost | Leverancier Ver |

| Softwareproduct | Draait op | Hostinglocatie | Jurisdictie |
|---|---|---|---|
| Zaaksysteem | Hosting Noord | Nederland | Nederlands recht |

Tenzij de tabel iets anders noemt: Omschrijving: Verzonnen product voor de tests; Licentievorm: Gesloten; Cloud dienstverleningsmodel: On-premises (self managed); Leverbaarheid: Leverbaar; Registratiebeheerder: Aanbieder.

| Softwareversie | Versienaam | Ondersteuningsstatus | Einde ondersteuning | Is versie van |
|---|---|---|---|---|
| Zaaksysteem 1.0 | 1.0 | Einde ondersteuning | 1 jaar geleden | Zaaksysteem |
| Zaaksysteem 2.0 | 2.0 | Ondersteund | | Zaaksysteem |
| Archiefpakket 1.0 | 1.0 | Einde ondersteuning | 1 jaar geleden | Archiefpakket |
| Belastingsysteem 1.0 | 1.0 | Ondersteund | | Belastingsysteem |
| Servicebus 1.0 | 1.0 | Ondersteund | | Servicebus |
| Burgerloket 1.0 | 1.0 | Ondersteund | | Burgerloket |
| Afsprakenmodule 1.0 | 1.0 | Ondersteund | | Afsprakenmodule |

| Compliancy | Is van | Betreft |
|---|---|---|
| Compliancy van Zaaksysteem met StUF ZKN 3.10 | Zaaksysteem | StUF ZKN 3.10 |
| Compliancy van Belastingsysteem met Betalen en invorderen services 1.0 | Belastingsysteem | Betalen en invorderen services 1.0 |
| Compliancy van Servicebus met Digikoppeling WUS 3.0 | Servicebus | Digikoppeling WUS 3.0 |

## Dienst

| Dienstnaam | Soort dienst | Diensttype | Hostinglocatie | Jurisdictie | Is aangeboden voor (Softwareproduct) | Is aangeboden voor (Koppeling) | Is geregistreerd door | Is van |
|---|---|---|---|---|---|---|---|---|
| Hosting Noord | Hostingdienst | | Nederland | Nederlands recht | | | Leverancier Noord | Leverancier Noord |
| Implementatie Zuid | | Implementatieondersteuning | | | Zaaksysteem | | Leverancier Zuid | Leverancier Zuid |
| Koppelbeheer Dal | | Technisch beheer | | | | Koppeling 2 | Gemeente Dal | Gemeente Dal |

Tenzij de tabel iets anders noemt: Omschrijving: Verzonnen dienst voor de tests; Leverbaarheid: Leverbaar; Registratiebeheerder: Aanbieder.

## Koppeling en ondersteuningsniveau

| Koppeling | Links | Rechts | Richting | Koppelingstatus | Registratiebeheerder | Loopt via | Is geregistreerd door |
|---|---|---|---|---|---|---|---|
| Koppeling 1 | Zaaksysteem | Belastingsysteem | Rechts | Aangeboden, In gebruik | Aanbieder | | Leverancier Noord |
| Koppeling 2 | Zaaksysteem | Belastingsysteem | Rechts | Aangeboden | Aanbieder | Servicebus | Leverancier Noord |
| Koppeling 3 | Zaaksysteem | LV-BAG - Basisregistratie Adressen en Gebouwen | Links | In gebruik | Afnemer | | Gemeente Oost |

| Koppeling | Heeft ondersteuning van | Ondersteuningsniveau | Datum bevestiging |
|---|---|---|---|
| Koppeling 1 | Leverancier Noord | Onderdeel van het product | |
| Koppeling 1 | Leverancier Zuid | Onderdeel van het product | |
| Koppeling 2 | Leverancier Noord | Onderdeel van het product | |
| Koppeling 2 | Leverancier Zuid | Werkt nu | 30 dagen geleden |

| Aansluiting | Kant | Protocol | Maatwerk | Is aansluiting van | Ondersteunt |
|---|---|---|---|---|---|
| Aansluiting van Koppeling 1 | Beide | API | Nee | Koppeling 1 | StUF ZKN 3.10 |
| Linker aansluiting van Koppeling 2 | Links | Webservice | Nee | Koppeling 2 | StUF ZKN 3.10 |
| Rechter aansluiting van Koppeling 2 | Rechts | Webservice | Nee | Koppeling 2 | Betalen en invorderen services 1.0 |

## Gebruik

| Gebruik | Gebruiksstatus | Hostingoptie | Risico | Maatregel | Interne notitie | Betreft (Softwareproduct) | Betreft (Koppeling) | Wordt gebruikt voor | Is voor deelnemer | Heeft contactpersoon | Is geregistreerd door | Is van |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Gebruik Oost Zaaksysteem | In gebruik | SaaS | Uitval van de koppeling met het belastingsysteem. | Dagelijkse controle op de berichtenwachtrij. | Contract loopt tot eind volgend jaar. | Zaaksysteem | | Generiek zaakafhandelcomponent | | Pieter | Gemeente Oost | Gemeente Oost |
| Gebruik Oost Belastingsysteem | Gepland | | | | | Belastingsysteem | | Belastingencomponent | | Pieter | Gemeente Oost | Gemeente Oost |
| Gebruik Oost Koppeling 1 | Gepland | | | | | | Koppeling 1 | | | | Gemeente Oost | Gemeente Oost |
| Gebruik Oost Koppeling 3 | In gebruik | | | | | | Koppeling 3 | | | | Gemeente Oost | Gemeente Oost |
| Gebruik West Zaaksysteem | In gebruik | SaaS | | | | Zaaksysteem | | Generiek zaakafhandelcomponent | | Wim | Gemeente West | Gemeente West |
| Gebruik West Burgerloket | In gebruik | | | | | Burgerloket | | Mijngemeentecomponent | | Wim | Gemeente West | Gemeente West |
| Gebruik Ring Belastingsysteem | In gebruik | | | | | Belastingsysteem | | Belastingencomponent | Gemeente West | Wim | Samenwerking Ring | Samenwerking Ring |

| Gebruik | Betreft versie | Versiestatus |
|---|---|---|
| Gebruik Oost Zaaksysteem | Zaaksysteem 2.0 | In productie |
| Gebruik Oost Belastingsysteem | Belastingsysteem 1.0 | Gepland |
| Gebruik West Zaaksysteem | Zaaksysteem 1.0 | Uit te faseren |
| Gebruik West Burgerloket | Burgerloket 1.0 | In productie |
| Gebruik Ring Belastingsysteem | Belastingsysteem 1.0 | In productie |

| Gebruik | Draait op | Hostinglocatie | Jurisdictie |
|---|---|---|---|
| Gebruik Oost Zaaksysteem | Hosting Noord | Nederland | Nederlands recht |
| Gebruik West Zaaksysteem | Hosting Noord | Nederland | Nederlands recht |

## Document en overeenkomst

| Documentnaam | Documenttype | Documentdatum | Link | Gedeeld | Gaat over (Compliancy) | Gaat over (Gebruik) | Gaat over (Organisatie) |
|---|---|---|---|---|---|---|---|
| Certificaat Zuid | ISO-certificering | | | | | | Leverancier Zuid |
| Testrapport Zaaksysteem | Testrapport | 2 maanden geleden | `www.noord.example/testrapport` | | Compliancy van Zaaksysteem met StUF ZKN 3.10 | | |
| DPIA Oost | DPIA | | | Nee | | Gebruik Oost Zaaksysteem | |

| Overeenkomstnaam | Overeenkomsttype | Ingangsdatum | Kenmerk | Overeenkomststatus | Datum ondertekening | Gedeeld | Betreft | Is gesloten door (Aanbieder) | Is gesloten door (Afnemer) |
|---|---|---|---|---|---|---|---|---|---|
| Verwerkersovereenkomst Zaaksysteem | Verwerkersovereenkomst | 1 jaar geleden | VWO-001 | Van kracht | 1 jaar geleden | Nee | Gebruik Oost Zaaksysteem | Leverancier Noord | Gemeente Oost |

## Referentiearchitectuur

De GEMMA-release van 2026-10-02 is ingelezen. De testdatabase noemt alleen de concepten die zij gebruikt; de catalogus maakt ze niet aan, maar leest ze in met de release.

| Referentiearchitectuurnaam | Datum | Behoort tot |
|---|---|---|
| GEMMA | 2026-10-02 | Gemeenten |

| Conceptnaam | Soort referentieconcept | Architectuurstatus |
|---|---|---|
| Generiek zaakafhandelcomponent | Referentiecomponent | |
| Archiefbeheercomponent | Referentiecomponent | |
| Belastingencomponent | Referentiecomponent | |
| Gemeentelijke servicebuscomponent | Referentiecomponent | |
| Mijngemeentecomponent | Referentiecomponent | |
| Subsidiecomponent | Referentiecomponent | |
| Baliecomponent | Referentiecomponent | |
| Notificatierouteringcomponent | Referentiecomponent | In ontwikkeling |
| LV-BAG - Basisregistratie Adressen en Gebouwen | Buitengemeentelijke voorziening | |
| StUF ZKN 3.10 | Standaardversie | |
| StUF ZKN 2.01 | Standaardversie | |
| StUF BG 3.10 | Standaardversie | |
| RGBZ 1.0 | Standaardversie | |
| Betalen en invorderen services 1.0 | Standaardversie | |
| Digikoppeling WUS 3.0 | Standaardversie | |
| BAG Extract 2.1 | Standaardversie | |

## Invoer van de tests

Niet in de beginstand: deze organisaties, software, diensten, toepassingen en personen voert een test in.

| Organisatienaam | Soort organisatie | Ingevoerd door |
|---|---|---|
| Community Bron | Community | Bram Kok, met het aanmeldformulier |
| Gemeente Meer | Gemeente | Fatima, bij het opvoeren |
| Leverancier Kust | Leverancier | Pieter, als ontbrekende aanbieder |
| Community Haven | Community | Ria, met het aanmeldformulier |

| Productnaam | Soort softwareproduct | Ingevoerd door |
|---|---|---|
| Subsidiesysteem | Applicatie | Sanne, voor Leverancier Noord |
| Baliesysteem | Applicatie | Pieter, als ontbrekende applicatie van Leverancier Zuid |
| Zaaksysteem Online | Applicatie | Wim, als ontbrekende applicatie van Leverancier Noord |

| Dienstnaam | Ingevoerd door |
|---|---|
| Zaakadvies Dal | Daan, voor Gemeente Dal |
| Beheer Noord | Pieter, als ontbrekende dienst van Leverancier Noord |
| Implementatie Noord | Sanne, met een import, voor Leverancier Noord |

- Pieter geeft de toepassing CMDB Oost toegang tot de besloten API's, namens Gemeente Oost.
- Wim geeft de toepassing CMDB West toegang, namens Gemeente West.
- Sanne geeft de toepassing Productcatalogus Noord toegang, namens Leverancier Noord.
- Bram Kok (`bram@test.example`) meldt Community Bron en Leverancier Ver aan; hij heeft nog geen account.
- Mila Groen (`mila@test.example`) wordt contactpersoon van Gemeente Meer.
- Lotte (`lotte@test.example`) voegt Pieter toe aan Gemeente Oost, zonder naam.
- Eva Bos (`eva@test.example`) vraagt toegang bij Gemeente Oost.
- Iris Mol (`iris@test.example`) voegt Fatima toe aan Gemeente Dal.

## Testbestanden

De bouwer maakt deze bestanden uit de GEMMA-release van 2026-10-02, voor de tests van het importeren (Referentiearchitectuur 73).

| Bestand | Formaat | Inhoud |
|---|---|---|
| Release 2026-10-02 | `.archimate` | De release van de beginstand, ongewijzigd |
| Testrelease | AMEFF | Dezelfde release, met de wijzigingen hieronder |
| Ongeldig bestand | AMEFF | De Testrelease, waarin Baliecomponent een ArchiMate-type heeft dat niet bestaat |

De Testrelease wijkt op deze punten af:

| Onderdeel | Wijziging |
|---|---|
| Eigenschap *Release* van het model | Testrelease |
| Mijngemeentecomponent | Verwijderd, met haar 32 relaties en uit de 33 views waarop zij staat |
| Belastingencomponent | Heet Component gemeentelijke belastingen, met hetzelfde Object ID |
| Archiefbeheercomponent | GEMMA status Einde ondersteuning |
| Testcomponent | Nieuwe referentiecomponent, met GEMMA status In gebruik, zonder Object ID, relaties en plek op een view |
| View SD02 Bedrijfsfuncties sociaal domein met referentiecomponenten | Korte titel Bedrijfsfuncties bestuur, die ook een andere view heeft |

## Tests die overal gelden

Eén keer testen, niet per pakket. Wat de catalogus moet doen, staat bij de eis.

| Test | Eis |
|---|---|
| Maak een applicatie niet meer leverbaar, kies eerst *Annuleren* en bevestig daarna | [Meldingen en bevestigen](../eisen/ux-vormgeving.md#meldingen-en-bevestigen) |
| Sla een wijziging op | [Meldingen en bevestigen](../eisen/ux-vormgeving.md#meldingen-en-bevestigen) |
| Verstuur een formulier met een leeg verplicht veld en een ongeldig e-mailadres | [Validatie en foutmeldingen](../eisen/ux-formulier-richtlijnen.md#validatie-en-foutmeldingen) |
| Vul een website in als `vng.nl`, en kies een applicatie door een deel van de naam te typen | [Invoervelden](../eisen/ux-formulier-richtlijnen.md#invoervelden) |
| Doorloop een formulier van meer stappen, ga terug en weer vooruit | [Hergebruik van gegevens](../eisen/ux-formulier-richtlijnen.md#hergebruik-van-gegevens) |
| Zoek op een naam die niet bestaat | [Schermpatronen](../eisen/ux-vormgeving.md#schermpatronen) |
| Verstuur een publiek formulier en bevestig via de e-mail | [Niet-functioneel 92](../eisen/niet-functioneel.md#92-inloggen-met-twee-factoren) |
| Open als gebruik-raadpleger een applicatie van de eigen organisatie | [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) |

Wachttijden, logging en toegankelijkheid toont de bouwer aan met een testrapport.
