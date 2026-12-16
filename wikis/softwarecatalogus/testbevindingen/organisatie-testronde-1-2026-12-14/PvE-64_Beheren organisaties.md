# Softwarecatalogus — acceptatietest Organisatie · PvE-64

- Testronde: Testronde 1
- Omgeving: —
- Build/release: —
- Exportdatum: 2026-12-14T14:44:40.242Z
- Toetsbasis: 1 eisen, 29 criteria
- Afbeeldingen: meegeleverd in de map images/

## PvE-64_Beheren organisaties

Als functioneel beheerder wil ik een overzicht hebben van organisaties met de status 'concept' (geregistreerd door aanbod- of gebruik-beheerders), zodat ik deze kan fiatteren, wijzigen of samenvoegen met bestaande organisaties.

Bron eis: input/20261209-organisatie-input.md:304; werklijst: input/Organisaite_Test1.md:61

| Code | Acceptatiecriterium | Automatisch | Resultaat | Tester | Datum | Versie | Toelichting | Bevindingen | Bron |
|---|---|---|---|---|---|---|---|---|---|
| 64-A1 | De functioneel beheerder ziet de registraties op één plek en kan er per organisatie uit kiezen: goedkeuren (activeren), afwijzen, wijzigen of samenvoegen. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:65 |
| 64-A2 | Hij wijzigt de naam of de soort van een concept-organisatie. | — | Akkoord | Makkmetp | 2026-12-14 | — | Een FB kan een organisatie naam wijzigen tijdens het registratie proces.<br><br>Een FB kan een organisatienaam wijzigingen wanneer deze al geregistreerd is. | — | input/Organisaite_Test1.md:66 |
| 64-A3 | "Functioneel beheer controleert vóór activering de gegevens, het organisatietype en mogelijke dubbele registraties." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | Dit is meer een procesmatige actie. | — | input/Organisaite_Test1.md:67 |
| 64-A4 | Een organisatie kan pas worden geactiveerd als zij een naam, een organisatietype, een deelnamekeuze en een aanspreekpunt met naam en e-mailadres heeft. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:68 |
| 64-A5 | Wie een registratie afwijst, geeft een reden op. De reden staat bij de afgewezen registratie. | — | Akkoord | Makkmetp | 2026-12-14 | — | Het staat er. <br>Qua UI/UX is er nog wat te verbeteren. | — | input/Organisaite_Test1.md:69 |
| 64-A6 | Het overzicht van de registraties is te filteren op status, te sorteren op de kolommen en te doorzoeken. | — | Akkoord | Makkmetp | 2026-12-14 | — | Als hiermee https://swc2.catalogusxl.nl/softwarecatalogus/beheer/fiattering wordt bedoelt, dan klopt dit. | — | input/Organisaite_Test1.md:70 |
| 64-A7 | Alleen de functioneel beheerder zet een registratie van Ter beoordeling op Actief. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:71 |
| 64-A8 | De functioneel beheerder zet een registratie van Ter beoordeling naar Actief, en van Actief naar Inactief en terug; bij Inactief zetten vraagt de catalogus om bevestiging. | — | Afwijking | Makkmetp | 2026-12-14 | — | — | ORG-B008 | input/Organisaite_Test1.md:72 |
| 64-A9 | Een organisatie met status Inactief is niet zichtbaar voor bezoekers en staat niet in overzichten en zoekresultaten; haar aanbod en gebruik blijven bewaard. | — | Akkoord | Makkmetp | 2026-12-14 | — | Als met bezoekers, niet ingelogde gebruikers wordt bedoelt, dan klopt deze. | — | input/Organisaite_Test1.md:73 |
| 64-A10 | Een gemeente die applicaties van een inactieve aanbieder gebruikt, ziet in haar eigen landschap dat de aanbieder inactief is. | — | Akkoord | Makkmetp | 2026-12-14 | — | De melding staat in het applicatielandschap | — | input/Organisaite_Test1.md:74 |
| 64-A11 | Een organisatieregistratie heeft één van de statussen Ter beoordeling, Actief en Inactief, met de betekenis uit Informatiemodel. | — | Akkoord | Makkmetp | 2026-12-14 | — | Afgewezen staat er niet bij. | — | input/Organisaite_Test1.md:75 |
| 64-A12 | "Een organisatie kan alleen ter beoordeling worden ingediend wanneer de verplichte gegevens, waaronder het aanspreekpunt, zijn ingevuld." (document §8) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:76 |
| 64-A13 | Insturen en het e-mailadres bevestigen maken een registratie Ter beoordeling. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:77 |
| 64-A14 | De functioneel beheerder heeft een overzicht van de aanmeldingen die op beoordeling wachten, en kan een aanmelding daar accepteren (#139 r5: "Via tables wordt een overzicht gemaakt om de concepten te vinden. Daar kan de concept omgezet worden naar geaccepteerd."). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:78 |
| 64-A15 | Een nieuwe aanmelding verschijnt uiterlijk dezelfde dag in de werkvoorraad van de functioneel beheerder, met een link naar de aanmelding; zolang er aanmeldingen op beoordeling wachten, ziet hij in de catalogus een markering (zoals een vlaggetje). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:79 |
| 64-A16 | De functioneel beheerder ontvangt wekelijks een e-mail met een overzicht van de aanmeldingen die op beoordeling wachten; er gaat geen e-mail per aanmelding uit. | — | Te verduidelijken | Makkmetp | 2026-12-14 | — | Hoe is deze te testen? | — | input/Organisaite_Test1.md:80 |
| 64-A17 | Het overzicht toont de registraties met status Ter beoordeling (afgeleid: 'concept' in PvE 64 en in #139 r5 is een ingediende aanmelding die op fiattering wacht; het document noemt die status Ter beoordeling en gebruikt Concept voor een nog niet ingediende registratie, §8). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:81 |
| 64-A18 | Bij de beoordeling toont de catalogus de functioneel beheerder mogelijke dubbele registraties: organisaties met dezelfde naam of website. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:82 |
| 64-A19 | "Aanmeldingen van aanbieders worden door functioneel beheer beoordeeld." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:83 |
| 64-A20 | Bij goedkeuring wordt de organisatie geactiveerd: de status wordt Actief (document §6, §8). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:84 |
| 64-A21 | De functioneel beheerder kan een aanmelding wijzigen, en samenvoegen met een bestaande organisatie (PvE 64); samenvoegen werkt zoals in 65. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:85 |
| 64-A22 | De functioneel beheerder kan een aanmelding afwijzen, met een verplichte toelichting. De aanmelder krijgt die toelichting per e-mail, en de aanmelding met de persoonsgegevens wordt verwijderd; er is geen status Afgewezen. De aanmelder kan zich opnieuw aanmelden. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:86 |
| 64-A23 | Het afwijzen staat in de audit-logging (Niet-functioneel 90). | — | Te verduidelijken | Makkmetp | 2026-12-14 | — | — | ORG-B009 | input/Organisaite_Test1.md:87 |
| 64-A24 | De functioneel beheerder kan een organisatie verwijderen die geen rol meer heeft in de catalogus. Wat er met de accounts gebeurt: zie Toegangsbeveiliging 81. | — | Akkoord | Makkmetp | 2026-12-14 | — | Een organisatie is te verwijderen | — | input/Organisaite_Test1.md:88 |
| 64-A25 | Wordt aanbod van de organisatie nog gebruikt, dan wordt zij niet verwijderd: VNG wordt registratiebeheerder van de organisatie en haar aanbod, en de functioneel beheerder houdt de gegevens bij. Aanbod wordt gebruikt als een gebruik, koppeling of dienst van een andere organisatie ernaar verwijst (afgeleid: de regel voor het verwijderen van een applicatie, Aanbod 2). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:89 |
| 64-A26 | Het aanbod dat niet wordt gebruikt, kan de functioneel beheerder dan verwijderen. | — | Akkoord | Makkmetp | 2026-12-14 | — | Getest bij Horlings | — | input/Organisaite_Test1.md:90 |
| 64-A27 | De organisatie en het overgebleven aanbod krijgen de vermelding Gegevens bijgehouden door VNG en zijn niet meer publiek: zie de tabel in Toegangsbeveiliging 79. | — | Akkoord | Makkmetp | 2026-12-14 | — | Mogelijk nog wel tekstuele wijziging nodig voor het label. | — | input/Organisaite_Test1.md:91 |
| 64-A28 | Een via het aanmeldformulier aangemelde aanbieder is pas zichtbaar en vindbaar voor bezoekers, ingelogd en uitgelogd, nadat VNG de aanmelding heeft beoordeeld (#447). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:92 |
| 64-A29 | Een organisatie met status Ter beoordeling verschijnt voor bezoekers niet in overzichten, zoekresultaten, detailpagina's, exports of de API (afgeleid: volgens §8 is zij dan niet beoordeeld; #447 eist dat zij dan niet zichtbaar of vindbaar is, en de reden, geen content publiceren via het formulier, geldt voor elk kanaal). | — | Akkoord | Makkmetp | 2026-12-14 | — | Als dit voor bezoeker is zonder inlog dan klopt het. VNG-raadplegers zien deze informatie wel. | — | input/Organisaite_Test1.md:93 |

## Bevindingen

### ORG-B008 — Bij het inactief zetten wordt geen reden gevraagd.

- Criteria: 64-A8
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: Makkmetp
- Datum: 2026-12-14T13:27:33.548Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Op https://swc2.catalogusxl.nl/softwarecatalogus/beheer/fiattering?status=actief&q=
Selecteer de optie Zet op inactief

**Verwacht:**

De functioneel beheerder zet een registratie van Ter beoordeling naar Actief, en van Actief naar Inactief en terug; bij Inactief zetten vraagt de catalogus om bevestiging.

**Werkelijk:**

Er wordt geen reden gevraagd waarom deorganisatie op inactief is gezet.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B009 — Naam van organisatie bewaren

- Criteria: 64-A23
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: Makkmetp
- Datum: 2026-12-14T14:18:26.352Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Op https://swc2.catalogusxl.nl/softwarecatalogus/beheer/fiattering?status=afgewezen&q=

**Verwacht:**

Het afwijzen staat in de audit-logging (Niet-functioneel 90).

**Werkelijk:**

Als https://swc2.catalogusxl.nl/softwarecatalogus/beheer/fiattering?status=afgewezen&q= de audit logging is, dan staat daar de reden. Alleen zonder naam van de organisatie is niet te herleiden voor welke organisatie dit was.

Er staat onder organisatie:
Proef Afwijzen 1796766565

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

