# PvE 65 Organisaties samenvoegen

Na een overname van een leverancier of een gemeentelijke herindeling voegt de functioneel beheerder organisaties samen, zodat niemand aanbod en gebruik opnieuw hoeft in te voeren. De *oude organisatie* gaat op in de *resulterende organisatie*.

## Acceptatiecriteria

### 1. Organisaties samenvoegen (functioneel beheerder)

**A1 Organisaties kiezen.** De functioneel beheerder kiest welke organisaties hij samenvoegt, twee of meer, en of zij opgaan in een bestaande of in een nieuwe organisatie.

**A2 Gegevens kiezen.** De functioneel beheerder kiest welke gegevens blijven:

- per organisatiegegeven;
- per applicatie, dienst of koppeling die meer dan een van de organisaties gebruikt: de gegevens van het gebruik.

**A3 Ingangsdatum kiezen.** De functioneel beheerder kan de samenvoeging vooraf vastleggen met een ingangsdatum. Tot die datum blijven de organisaties ongewijzigd; op die datum worden zij samengevoegd.

**A4 Samenvoegen bevestigen.** De functioneel beheerder ziet eerst de gevolgen als waarschuwing. Pas als hij bevestigt, voegt de catalogus samen of legt zij de samenvoeging vast.

**A5 Resulterende organisatie bekijken.** Na het samenvoegen heeft de resulterende organisatie:

- de gekozen gegevens;
- het aanbod: software, diensten en de ondersteuning van koppelingen;
- het gebruik, met elke applicatie, dienst en koppeling één keer;
- de samenwerkingen, communities, documenten en overeenkomsten;
- alle andere relaties: geen enkele verwijst nog naar de oude organisatie *(automatisch)*.

**A6 Oude organisatie opzoeken.** De oude organisatie is verdwenen uit de catalogus en is niet Inactief. Haar link opent de resulterende organisatie, en haar organisatie-ID verwijst ernaar *(ID: automatisch)*.

### 2. Verder werken na een overname (aanbod-beheerder van de oude organisatie)

**A7 Inloggen.** Accounts van de oude organisatie horen bij de resulterende organisatie, met dezelfde gebruikersrollen en als contactpersoon.

**A8 Ondersteuning van een koppeling bekijken.** Gaven de samengevoegde aanbieders elk een ondersteuningsniveau voor dezelfde koppeling, dan toont de koppeling er één:

- waren de niveaus gelijk, dan blijft dat niveau, zonder keuze;
- waren zij verschillend, dan geldt voorlopig het laagste en krijgt de aanbod-beheerder een signaal in zijn werkvoorraad.

**A9 Ondersteuningsniveau van een koppeling kiezen.** De aanbod-beheerder van de resulterende organisatie kiest welk van de verschillende niveaus blijft. De functioneel beheerder kan dat niet.

## Test

De bouwer zet klaar: de organisaties hieronder, de link naar Zuid, een account van een functioneel beheerder (sessie 1) en een account van Zuid als aanbod-beheerder en contactpersoon (sessie 2).

| | Overname | Herindeling |
|---|---|---|
| Samenvoeging | Leverancier Zuid gaat op in leverancier Noord | Gemeenten Oost en West worden de nieuwe gemeente Midden |
| Zuid, Oost en West hebben | Zuid: een applicatie, een dienst en een community | Oost: een samenwerking en het gebruik van een koppeling. Oost en West: dezelfde applicatie, met een andere gebruiksstatus |
| Koppelingen | Koppeling 1: Noord en Zuid geven *Onderdeel van het product*. Koppeling 2: Noord geeft *Onderdeel van het product*, Zuid *Werkt nu* | |
| Kies | De website van Zuid, het telefoonnummer van Noord | De gebruiksstatus van West, met morgen als ingangsdatum |
| Doorloop | Sessie 1: A1, A2, A4, A5, A6. Sessie 2: A7, A8 (beide koppelingen), A9 (koppeling 2) | Sessie 1: A1, A2, A3, A4. Volgende testsessie: A5, A6 |

## Bij dit voorstel

Voor de product owner; vervalt na akkoord. Voorstel van 2026-12-16 bij de [specificatie](../../specificaties/eisen/organisatie.md#65-organisaties-samenvoegen): van 10 naar 9 criteria in 2 clusters, te testen met 2 gevallen en 2 sessies.

**Vragen die de bouw blokkeren**

1. **Interne gegevens bij dubbel gebruik.** De functioneel beheerder kiest welke gegevens van een gebruik blijven, maar mag volgens Gebruikersrollen en rechten (PvE 79) de interne notitie, de IBP-risicoanalyse en de interne documenten niet zien. Wat gebeurt daarmee? Advies: de catalogus bewaart die van alle organisaties, en de gebruik-beheerder van de resulterende organisatie ruimt ze op. Raakt: Gegevens kiezen (A2).
2. **Verschillende soorten organisatie.** Volgens het GIV-Gemeenten kan alleen een gemeente of samenwerking afnemer zijn (R1). Gaat een gemeente op in een leverancier, dan kan haar gebruik dus niet mee. Mag de functioneel beheerder verschillende soorten samenvoegen? Advies: nee, alleen dezelfde soort. Raakt: Organisaties kiezen (A1).
3. **Gegevens van een nieuwe organisatie.** Een nieuwe organisatie heeft een eigen naam nodig, en een nieuwe gemeente een eigen CBS-nummer; de eis noemt alleen kiezen uit bestaande gegevens. Kan de functioneel beheerder ook nieuwe gegevens invullen? Advies: ja. Raakt: Gegevens kiezen (A2).
4. **Wie iets registreerde.** Volgens het GIV-Gemeenten verandert de organisatie die software, een dienst of een koppeling registreerde nooit, maar de oude organisatie verdwijnt. Wat staat er na het samenvoegen? Advies: de resulterende organisatie, als uitzondering in het GIV-Gemeenten. Raakt: Resulterende organisatie bekijken (A5).

**Vragen waarbij de bouw met het advies verder kan**

5. **Tot de ingangsdatum.** Kunnen de beheerders gewoon blijven werken, kan de functioneel beheerder de samenvoeging nog wijzigen of annuleren, en gaat zij daarna vanzelf in? Advies: drie keer ja. Raakt: Ingangsdatum kiezen (A3).
6. **Bericht aan gebruikers.** Bij het samenvoegen van applicaties (Overzicht van door derden geregistreerde applicaties en aanbieders, PvE 9) krijgen betrokken afnemers een melding; deze eis noemt geen bericht. Krijgen de gebruikers van de oude organisatie er een? Advies: ja, per e-mail, zodat zij weten waarom zij bij een andere organisatie horen. Raakt: Inloggen (A7).
7. **Gelijk ondersteuningsniveau van een koppeling, andere datum of toelichting.** Welke bevestigingsdatum en toelichting blijven? Advies: de meest recente. Raakt: Ondersteuning van een koppeling bekijken (A8).

**Aangevuld uit andere eisen en het GIV-Gemeenten**

| Aanvulling | Bron |
|---|---|
| Waarschuwing en bevestiging: Samenvoegen bevestigen (A4) | [Vormgeving en componenten](../../specificaties/eisen/ux-vormgeving.md), *Ingrijpende handelingen*, noemt samenvoegen als voorbeeld |
| Ook een dubbel gebruikte dienst of koppeling wordt één gebruik: Gegevens kiezen (A2), Resulterende organisatie bekijken (A5) | [GIV-Gemeenten, Gebruik](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik): één gebruik per applicatie, dienst of koppeling |
| Documenten en overeenkomsten gaan mee: Resulterende organisatie bekijken (A5) | [GIV-Gemeenten, Documentatie](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie): beide zijn relaties van een organisatie of haar gebruik |

**Getoetst aan**

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: regels en relaties van Organisatie, Aanbod, Gebruik, Documentatie en Toegangsbeveiliging | Vragen 2, 3, 4 en 7; twee aanvullingen |
| Eisen die naar samenvoegen verwijzen: Aanmeldingen beoordelen en activeren (PvE 64), Organisaties opvoeren (PvE 66), Altijd gekoppeld aan een organisatie (PvE 81), PvE 9 | Vraag 6; todo over het samenvoegen van een aanmelding (PvE 64) |
| Autorisatiematrix (PvE 79) | Vraag 1 |
| Gebruikersvriendelijkheid (PvE 88), logging (PvE 90), API (PvE 104–107), data-migratie (PvE 30) | Eén aanvulling; logging en data-migratie sluiten aan; todo over een oud organisatie-ID in de API |

**Van oud naar nieuw**

| Oud | Nieuw |
|---|---|
| Samenvoegen met bestaande (O1), Samenvoegen tot nieuwe (O2) | Organisaties kiezen (A1) |
| Aanbod en gebruik mee (O3) | Resulterende organisatie bekijken (A5) |
| Ondersteuningsniveau van een koppeling (O4) | Ondersteuning van een koppeling bekijken (A8), Ondersteuningsniveau van een koppeling kiezen (A9) |
| Accounts mee (O5) | Inloggen (A7) |
| Overige relaties mee (O6) | Resulterende organisatie bekijken (A5); contactpersonen: Inloggen (A7) |
| Keuze van organisatiegegevens (O7) | Gegevens kiezen (A2) |
| Eén gebruik per applicatie (O8) | Gegevens kiezen (A2), Resulterende organisatie bekijken (A5) |
| Oude organisatie verdwijnt (O9) | Oude organisatie opzoeken (A6) |
| Ingangsdatum (O10) | Ingangsdatum kiezen (A3); het signaal van een herindeling vervalt, want dat staat al bij Organisaties opvoeren (PvE 66) |
