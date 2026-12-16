# Testset

Eén set organisaties, accounts en software voor de tests van alle pakketten. De bouwer zet haar vóór elke testronde opnieuw klaar, omdat een test haar mag wijzigen, zoals bij samenvoegen. Een voorstel noemt alleen wat een testgeval extra nodig heeft. Alle namen en adressen zijn verzonnen.

## Organisaties

Elke organisatie heeft een website, een algemeen e-mailadres en een contactpersoon, en is Actief, tenzij anders vermeld.

| Organisatie | Soort en deelname | Extra |
|---|---|---|
| Leverancier Noord | Leverancier; aanbieder | |
| Leverancier Zuid | Leverancier; aanbieder | Lid van Community Plein |
| Gemeente Oost | Gemeente; afnemer | CBS-nummer; lid van Community Plein |
| Gemeente West | Gemeente; afnemer | CBS-nummer |
| Gemeente Dal | Gemeente; aanbieder en afnemer | CBS-nummer |
| Samenwerking Ring | Samenwerking (ICT-samenwerking); afnemer | Deelnemers: Oost en West |
| Community Plein | Community; aanbieder | Leden: Oost en Zuid |
| VNG | Koepelorganisatie | |
| Leverancier Ver | Leverancier; aanbieder, geregistreerd door Gemeente Oost | Heeft geen accounts |
| Leverancier Nieuw | Leverancier; aanbieder | Ter beoordeling |
| Leverancier Oud | Leverancier; aanbieder | Inactief |

## Accounts

Elk account heeft een voornaam, achternaam, e-mailadres en ingestelde tweede factor. Elke sessie draait in een eigen browserprofiel. De bezoeker is een venster zonder account.

| Sessie | Account van | Organisatie en gebruikersrol | Contactpersoon van |
|---|---|---|---|
| Functioneel beheerder | Fatima | VNG: functioneel beheerder | VNG |
| VNG-raadpleger | Vera | VNG: VNG-raadpleger | |
| Aanbod Noord | Nadia | Noord: aanbod-beheerder | Noord, Zaaksysteem |
| Aanbod Zuid | Zeno | Zuid: aanbod-beheerder | Zuid |
| Gebruik Oost | Omar | Oost: gebruik-beheerder | Oost, gebruik van Zaaksysteem |
| Raadpleger Oost | Ria | Oost: gebruik-raadpleger | |
| Twee organisaties | Wim | West: gebruik-beheerder; Ring: gebruik-beheerder | West, Ring |
| Beide deelnames | Dana | Dal: aanbod-beheerder en gebruik-beheerder | Dal |

## Aanbod

| Aanbod | Van | Kenmerken |
|---|---|---|
| Zaaksysteem (applicatie) | Noord | SaaS op Hosting Noord; twee versies, waarvan één einde ondersteuning; een testrapport bij een standaardversie |
| Belastingsysteem (applicatie) | Zuid | On-premises; één versie |
| Servicebus (applicatie) | Dal | Geschikt als intermediair |
| Burgerloket (applicatie) | Ver | Gegevens bijgehouden door derde |
| Archiefpakket (applicatie) | Noord | Niet meer leverbaar |
| Hosting Noord (hostingdienst) | Noord | Met hostinglocatie en jurisdictie |
| Implementatie Zuid (dienst) | Zuid | Voor Zaaksysteem |

## Koppelingen en gebruik

| Koppeling | Ondersteuning |
|---|---|
| 1. Zaaksysteem met Belastingsysteem | Noord en Zuid: *Onderdeel van het product* |
| 2. Zaaksysteem met Belastingsysteem, via Servicebus | Noord: *Onderdeel van het product*; Zuid: *Werkt nu* |
| 3. Zaaksysteem met de BRP (buitengemeentelijke voorziening) | Geen; alleen in gebruik bij Oost |

| Afnemer | Gebruik |
|---|---|
| Oost | Zaaksysteem (In productie, met interne notitie, IBP-risicoanalyse en een intern document); Belastingsysteem (Gepland); koppelingen 1 en 3; een overeenkomst |
| West | Zaaksysteem (Uit te faseren) |
| Ring | Belastingsysteem, voor deelnemer West |
| Dal | Geen |

Van de GEMMA is een release ingelezen. Elk gebruik van een applicatie noemt een referentiecomponent daaruit, en Zaaksysteem en koppeling 1 een standaardversie.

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
