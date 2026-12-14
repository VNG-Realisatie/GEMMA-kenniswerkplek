# Softwarecatalogus — acceptatietest Organisatie · PvE-65

- Testronde: Testronde 1
- Omgeving: —
- Build/release: —
- Exportdatum: 2026-12-14T16:48:37.551Z
- Toetsbasis: 1 eisen, 13 criteria
- Afbeeldingen: meegeleverd in de map images/

## PvE-65_Beheren organisaties

Als functioneel beheerder wil ik, naar aanleiding van gemeentelijke herindeling of een leveranciersovername, organisaties en al hun relaties (aanbod en/of gebruik) kunnen samenvoegen met een bestaande of nieuwe organisatie, zodat de gemeente of leverancier het bestaande aanbod en gebruik niet opnieuw hoeft in te voeren.

Bron eis: input/20261209-organisatie-input.md:360; werklijst: input/Organisaite_Test1.md:99

| Code | Acceptatiecriterium | Automatisch | Resultaat | Tester | Datum | Versie | Toelichting | Bevindingen | Bron |
|---|---|---|---|---|---|---|---|---|---|
| 65-A1 | Vóór het samenvoegen ziet de functioneel beheerder wat er meegaat: het aantal pakketten, gebruiksregistraties, gebruikers en koppelingen. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:103 |
| 65-A2 | Na het samenvoegen hoort het aanbod van de opgegane organisatie bij de organisatie die overblijft, en bestaat de opgegane organisatie niet meer in de catalogus. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:104 |
| 65-A3 | Bij het samenvoegen gaan de koppelingen van accounts aan de opgegane organisatie, met hun rollen, mee naar de organisatie die overblijft. | — | Afwijking | Makkmetp | 2026-12-14 | — | — | ORG-B010 | input/Organisaite_Test1.md:105 |
| 65-A4 | De functioneel beheerder kan een organisatie samenvoegen met een bestaande organisatie (PvE 65). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:106 |
| 65-A5 | De functioneel beheerder kan organisaties samenvoegen tot een nieuwe organisatie (PvE 65). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:107 |
| 65-A6 | Na samenvoegen horen het aanbod en het gebruik van de samengevoegde organisaties bij de resulterende organisatie, zonder dat ze opnieuw worden ingevoerd (PvE 65). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:108 |
| 65-A7 | De accountkoppelingen gaan, met hun gebruikersrollen, mee: zie Toegangsbeveiliging 81. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:109 |
| 65-A8 | Ook alle andere relaties gaan over naar de resulterende organisatie: koppelingen, diensten, contactpersonen, deelname aan samenwerkingen en lidmaatschap van communities. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:110 |
| 65-A9 | De functioneel beheerder kiest welke organisatiegegevens blijven. | — | Akkoord | Makkmetp | 2026-12-14 | — | Getest door leveranciers  samen te voegen en twee gemeenten samen te voegen. | — | input/Organisaite_Test1.md:111 |
| 65-A10 | Gebruiken de samengevoegde organisaties dezelfde applicatie, dan wordt dat één gebruik; de functioneel beheerder kiest de blijvende gegevens. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:112 |
| 65-A11 | De oude organisatie verdwijnt uit de catalogus; haar link en organisatie-ID verwijzen naar de resulterende organisatie. Zij wordt niet Inactief. | — | Te verduidelijken | Makkmetp | 2026-12-14 | — | Hoe is dit te testen? | — | input/Organisaite_Test1.md:113 |
| 65-A12 | De functioneel beheerder bepaalt de ingangsdatum van een samenvoeging en kan haar vooraf vastleggen, zoals bij een aangekondigde herindeling; tot die datum blijven de organisaties ongewijzigd. Het signaal van een herindeling: zie 66. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | ORG-B011 | input/Organisaite_Test1.md:114 |
| 65-Z4 | Op een scherm waar je zoekt om iets te kiezen, kiest een suggestie dat pakket of die organisatie in het formulier op hetzelfde scherm: een pakket staat er daarna aangevinkt, een organisatie staat gekozen in de keuzelijst. De gebruiker verlaat het scherm niet en wat al was ingevuld of aangevinkt, blijft staan. Er wordt pas iets bewaard als de gebruiker het formulier verzendt. De suggesties zijn dezelfde namen die Zoek op dat scherm geeft. | — | Te verduidelijken | Makkmetp | 2026-12-14 | — | Wat wordt hiermee bedoelt? | — | input/Organisaite_Test1.md:115 |

## Bevindingen

### ORG-B010 — Wachtwoord werkt niet meer na samenvoeging

- Criteria: 65-A3
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: Makkmetp
- Datum: 2026-12-14T15:03:35.240Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Log in als FB
Voeg twee organisaties samen via Beheer > Organisaties
Log uit. 
Probeer in te loggen met de gebruiker van de organisatie die opgegaan is in de andere organisatie.

**Verwacht:**

Bij het samenvoegen gaan de koppelingen van accounts aan de opgegane organisatie, met hun rollen, mee naar de organisatie die overblijft.

**Werkelijk:**

Het wachtwoord wordt niet herkend. Ik gebruik bij alle aangemaakte accounts voor het testen hetzelfde wachtwoord.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B011 — Kan een beheerder er ook eerder in werken?

- Criteria: 65-A12
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: Makkmetp
- Datum: 2026-12-14T15:21:39.862Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Voeg als twee organisaties samen en geef daarbij een datum in de toekomst aan mee.
Log in als één van de beheerders...

**Verwacht:**

De functioneel beheerder bepaalt de ingangsdatum van een samenvoeging en kan haar vooraf vastleggen, zoals bij een aangekondigde herindeling; tot die datum blijven de organisaties ongewijzigd. Het signaal van een herindeling: zie 66.

**Werkelijk:**

Is het mogelijk om dan als beheerder alvast wijzigingen aan te brengen in het applicatie landschap?

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

