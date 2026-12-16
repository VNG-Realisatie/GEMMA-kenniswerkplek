# Softwarecatalogus — acceptatietest Organisatie · PvE-63

- Testronde: Testronde 1
- Omgeving: —
- Build/release: —
- Exportdatum: 2026-12-14T14:05:35.517Z
- Toetsbasis: 1 eisen, 47 criteria
- Afbeeldingen: meegeleverd in de map images/

## PvE-63_Beheren organisaties

Als aanbod-beheerder wil ik zelf mijn organisatiegegevens in concept kunnen registreren, zodat mijn aanmelden snel en zonder fouten afgehandeld kan worden.

Bron eis: input/20261209-organisatie-input.md:222; werklijst: input/Organisaite_Test1.md:5

| Code | Acceptatiecriterium | Automatisch | Resultaat | Tester | Datum | Versie | Toelichting | Bevindingen | Bron |
|---|---|---|---|---|---|---|---|---|---|
| 63-A1 | Het registratieformulier is zonder inloggen bereikbaar en vraagt de gegevens van de organisatie én van de persoon die zich meldt, met de naam van de organisatie en een e-mailadres als minimum. Het vraagt geen wachtwoord: dat stelt de gebruiker later zelf in (eis 92, A4). Zonder de verplichte gegevens komt er geen registratie tot stand. | — | Afwijking | PM | 2026-12-09 | — | Het formulier is bereikbaar. Maar niet alle velden kloppen of zijn nodig. ORG-B001, ORG-B002,ORG-B003 | ORG-B001, ORG-B002, ORG-B003 | input/Organisaite_Test1.md:9 |
| 63-A2 | Een e-mailadres dat al aan een gebruiker is gekoppeld, levert geen tweede account op. De melding zegt dat het adres al bekend is en wijst naar inloggen. | — | Akkoord | PM | 2026-12-09 | — | Na het opvoeren van een al geregistreerd mail adres volgt de melding "- Dit e-mailadres is al bekend. Log in met je bestaande account; er wordt geen tweede account aangemaakt." | — | input/Organisaite_Test1.md:10 |
| 63-A3 | Na een geslaagde aanmelding bestaat er een organisatie met de status Ter beoordeling, met een gebruiker die eraan gekoppeld is. De bevestiging zegt dat de aanmelding nog door functioneel beheer wordt beoordeeld. | — | Akkoord | Makkmetp | 2026-12-14 | — | De tekst daar nog aangepast te worden. Functioneel werkt het. | — | input/Organisaite_Test1.md:11 |
| 63-A4 | Een organisatie die nog niet actief is, draagt haar status (Concept, Ter beoordeling of Afgewezen) zichtbaar op haar eigen pagina en in het overzicht van organisaties, zodat niemand haar voor een actieve organisatie aanziet. | — | Afwijking | Makkmetp | 2026-12-14 | — | Na bevestiging heeft de leverancier de status Actief.<br>De statussen die er nu zijn, zijn:<br>Ter beoordeling<br>Actief<br>Inactief<br>Afgewezen | ORG-B004 | input/Organisaite_Test1.md:12 |
| 63-A5 | Wie zich aanmeldt met de naam van een organisatie die al bestaat, krijgt geen tweede organisatie met die naam. De melding wijst naar aanmelden bij de bestaande organisatie (eis 82). | — | Akkoord | Makkmetp | 2026-12-14 | — | Er staat inderdaad een melding bovenaan de pagina en de organisatie wordt niet aangemaakt | — | input/Organisaite_Test1.md:13 |
| 63-A6 | Een aanbieder kan zichzelf aanmelden als leverancier of community. De typen Gemeente en Samenwerking zijn bij zelfaanmelding niet te kiezen, ook niet als de gemeente of samenwerking als aanbieder wil deelnemen. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:14 |
| 63-A7 | "Een community die uitsluitend uit gemeenten bestaat, kan als community worden geregistreerd." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | Het toevoegen van alleen gemeenten is gelukt. | — | input/Organisaite_Test1.md:15 |
| 63-A8 | "Programma en project zijn geen selecteerbare organisatietypen." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:16 |
| 63-A9 | Het formulier licht de definities van vereniging (overkoepelend), community en samenwerking toe. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:17 |
| 63-A10 | Na de keuze van het organisatietype verschijnen de aanvullende vragen die bij dat type horen. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:18 |
| 63-A11 | Een onvolledige registratie kan als concept worden bewaard, en later worden aangevuld of verwijderd. Een registratie kan pas ter beoordeling worden ingediend als de verplichte gegevens, waaronder het aanspreekpunt, zijn ingevuld. | — | Niet van toepassing | Makkmetp | 2026-12-14 | — | Deze komt te vervallen.<br>Reden: Overbodig. Het formulier wordt altijd afgerond.<br>Beslisser: PM | — | input/Organisaite_Test1.md:19 |
| 63-A12 | "Er wordt geen KvK-nummer of ander extern registratienummer gevraagd." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:20 |
| 63-A13 | Na indienen ziet de aanmelder dat de aanmelding is ontvangen en na bevestiging van zijn e-mailadres door een beheerder wordt beoordeeld; na goedkeuring volgt een e-mail met inloggegevens en instructies (#139 r11). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:21 |
| 63-A14 | Staat de registratie Ter beoordeling, dan kan de aanmelder haar alleen inzien; voor anderen is zij onzichtbaar. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:22 |
| 63-A15 | Bij elk organisatietype in het formulier staat een toelichting die naar de bestaande registraties verwijst ("Alle Nederlandse gemeenten zijn al opgenomen in de Softwarecatalogus"; eerst de lijst controleren) en het contactadres noemt (#139 r11). De teksten volgen de definities van de organisatietypen in Informatiemodel. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:23 |
| 63-A16 | Een samenwerking die niet in de catalogus staat, wordt verwezen naar de functioneel beheerder; zij kan zich niet via het formulier aanmelden. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:24 |
| 63-A17 | Aan een geregistreerde organisatie kunnen later meer gebruikers worden verbonden, zonder nieuwe registratie. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:25 |
| 63-A18 | "Er is één formulier voor het registreren van alle organisatietypen." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:26 |
| 63-A19 | "Bij registratie wordt één organisatietype geselecteerd." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:27 |
| 63-A20 | De selecteerbare organisatietypen zijn Gemeente, Leverancier, Samenwerking, Community en Koepelorganisatie (besluit van de redacteur, 2026-12-02), met de omschrijvingen in Informatiemodel (Archi-model; document §2, zonder Vereniging of stichting). | — | Afwijking | Makkmetp | 2026-12-14 | — | Voor de FB zijn de selecteerbare organisatietypen:<br>Leverancier, community, gemeente, samenwerking, koepelorganisatie<br><br>Voor het publieke formulier zijn de selecteerbare organisatietypen:<br>Leverancier of community<br><br>De omschrijving dienen aanpasbaar te blijven. Het informatiemodel is niet de plek om informatie op te halen. | ORG-B006 | input/Organisaite_Test1.md:28 |
| 63-A21 | "De definities van community en samenwerking worden in het formulier toegelicht." (document §9) De toets (§2): wat vertegenwoordigt de registratie? Een groep rond softwareontwikkeling en -beheer is een community; een gezamenlijke gemeentelijke uitvoerings- of bedrijfsvoeringsorganisatie is een samenwerking. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:29 |
| 63-A22 | "Deelname als aanbieder en afnemer wordt afzonderlijk van het organisatietype vastgelegd." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:30 |
| 63-A23 | "Een gemeente of samenwerking kan tegelijkertijd aanbieder en afnemer zijn." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:31 |
| 63-A24 | "Open source is geen selecteerbaar organisatietype." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:32 |
| 63-A25 | De registratie legt de gegevens van een Organisatie uit het informatiemodel vast; verplicht zijn naam, organisatietype, organisatierol, website, algemeen e-mailadres en aanspreekpunt (document §4). Wat verder verplicht is, volgt de kardinaliteiten in het informatiemodel; het telefoonnummer is optioneel. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:33 |
| 63-A26 | Een gemigreerde organisatie zonder een verplicht gegeven gaat mee als onvolledig en vult het aan bij de eerstvolgende wijziging; bij een gemeente gaat het CBS-nummer mee: zie Data-migratie 30. | — | Niet getest | — | — | — | — | — | input/Organisaite_Test1.md:34 |
| 63-A27 | "Iedere organisatie heeft vóór activering minimaal een naam, organisatietype, deelnamekeuze en aanspreekpunt met naam en e-mailadres." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:35 |
| 63-A28 | "Iedere organisatie krijgt automatisch een intern, uniek ID." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | Dit is een aanname, aangezien dit niet door ons te testen is. | — | input/Organisaite_Test1.md:36 |
| 63-A29 | "Organisatiegegevens worden afzonderlijk vastgelegd van persoonsgegevens." (document §9) | — | Te verduidelijken | Makkmetp | 2026-12-14 | — | Hoe kunnen we dit testen? | — | input/Organisaite_Test1.md:37 |
| 63-A30 | "De registratie ondersteunt dat later meerdere gebruikers aan dezelfde organisatie worden verbonden." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:38 |
| 63-A31 | "Een wijziging van aanspreekpunt vereist geen nieuwe organisatieregistratie." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:39 |
| 63-A32 | "Het formulier ondersteunt aanvullende vragen per organisatietype." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:40 |
| 63-A33 | De aanvullende vragen zijn: bij een gemeente het CBS-nummer (verplicht), bij een samenwerking het samenwerkingtype (verplicht) en de deelnemende gemeenten, en bij een community de leden (optioneel); bij een leverancier en een koepelorganisatie zijn er geen. Deelnemers en leden kiest de invuller uit de organisaties in de catalogus (is deelnemer van, is lid van, informatiemodel). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:41 |
| 63-A34 | Een aanmelder kan een organisatie zelf aanmelden als Leverancier of Community (document §9, zonder vereniging/stichting volgens het Archi-model). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:42 |
| 63-A35 | Bij een aanmelding staat de organisatierol aanbieder aan (document §5). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:43 |
| 63-A36 | "Alleen functioneel beheer kan gemeenten en samenwerkingen opvoeren." (document §9) | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:44 |
| 63-A37 | "Deze beperking geldt ook voor gemeenten en samenwerkingen die als aanbieder deelnemen." (document §9) | — | Te verduidelijken | Makkmetp | 2026-12-14 | — | Welke beperking? | — | input/Organisaite_Test1.md:45 |
| 63-A38 | "Deze beperking wordt zowel in de interface als bij verwerking van de registratie gecontroleerd." (document §9) | — | Te verduidelijken | Makkmetp | 2026-12-14 | — | Welke beperking? | — | input/Organisaite_Test1.md:46 |
| 63-A39 | Vóór het invullen controleert de aanmelder of de organisatie al bestaat; bestaat zij, dan wordt geen nieuwe registratie aangemaakt en wordt het verzoek verwezen naar het bestaande aanspreekpunt of de functioneel beheerder (document §6). | — | Niet van toepassing | Makkmetp | 2026-12-14 | — | Deze lijkt dubbel<br>Reden: Dubbele acceptatie criteria<br>Beslisser: PM | — | input/Organisaite_Test1.md:47 |
| 63-A40 | De aanmelder zoekt vóór het invullen op naam en website van de organisatie. | — | Te verduidelijken | Makkmetp | 2026-12-14 | — | Het zou fijn zijn als er niet een apart zoekvenster nodig is, om deze functionaliteit te hebben.<br>Kan er in het venster waar een organisatienaam wordt opgevoerd de controle op de naamgeving plaatsvinden? | — | input/Organisaite_Test1.md:48 |
| 63-A41 | Een registratie wordt pas bewaard als de aanmelder haar instuurt; een registratie die niet is ingestuurd, wordt niet bewaard. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:49 |
| 63-A42 | Na het insturen bevestigt de aanmelder zijn e-mailadres via een bevestigingsmail; pas daarna gaat de aanmelding naar de functioneel beheerder. De bescherming tegen spam geldt zoals bij elk publiek formulier: zie Niet-functioneel 92. | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:50 |
| 63-A43 | Boven het formulier staan de stappen: invullen en insturen, het e-mailadres bevestigen, de beoordeling door de functioneel beheerder, en na goedkeuring toegang (afgeleid: aanvraagformulier van GEMMA Online, geraadpleegd 2026-12-08). | — | Niet van toepassing | Makkmetp | 2026-12-14 | — | —<br>Reden: Is dubbel<br>Beslisser: PM | ORG-B005 | input/Organisaite_Test1.md:51 |
| 63-A44 | De verplichte velden zijn als verplicht gemarkeerd, en de aanmelder kan een toelichting meegeven, niet verplicht, die de functioneel beheerder bij de beoordeling ziet (afgeleid: aanvraagformulier van GEMMA Online, geraadpleegd 2026-12-08). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:52 |
| 63-A45 | Een ingediende aanmelding krijgt na de bevestiging van het e-mailadres de status Ter beoordeling (document §6). | — | Akkoord | Makkmetp | 2026-12-14 | — | — | — | input/Organisaite_Test1.md:53 |
| 63-A46 | De toelichting bij de organisatietypen legt uit dat vereniging, stichting en gemeenschappelijke regeling rechtsvormen zijn, geen organisatietype: een vereniging of stichting registreert zich als het type dat zij vertegenwoordigt, meestal community of samenwerking (Begrippen, Rechtsvorm). De rechtsvorm wordt niet geregistreerd. | — | Te verduidelijken | Makkmetp | 2026-12-14 | — | Het zou mooi zijn als deze informatie achter een "i" of help-tekst optie komt. Nu neemt het teveel ruimte in beslag, terwijl het voor het merendeel geen toegevoegde waarde heeft. | ORG-B007 | input/Organisaite_Test1.md:54 |
| 63-A47 | Statussen en zichtbaarheid vóór beoordeling: zie 64. | — | Te verduidelijken | Makkmetp | 2026-12-14 | — | Onduidelijk waar deze betrekking op heeft. | — | input/Organisaite_Test1.md:55 |

<details><summary>Beoordelingsgeschiedenis 63-A5</summary>

- 2026-12-14 — Makkmetp — Niet getest — : —

</details>

<details><summary>Beoordelingsgeschiedenis 63-A31</summary>

- 2026-12-14 — Makkmetp — Niet getest — : —

</details>

<details><summary>Beoordelingsgeschiedenis 63-A37</summary>

- 2026-12-14 — Makkmetp — Niet getest — : Welke beperking?

</details>

## Bevindingen

### ORG-B001 — Formulier velden voor het publiekelijk formulier selecteerbaar

- Criteria: 63-A1
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: —
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: input/Organisatie_Test1_RequirementsXL.md:68

**Stappen:**

Op het fomulier https://swc2.catalogusxl.nl/softwarecatalogus/registreer en geef aan dat je je als leverancier wilt registreren

**Verwacht:**

Een formulier waar je je alleen als aanbieder kan aanmelden met de volgende verplichte velden: naam organisatie(verplicht), type organisatie (leverancier of community)(verplicht), URL van de website(verplicht), E-mail(verplicht), Telefoonnummer, Voornaam(verplicht), Achternaam(verplicht),E-mailadres(verplicht), Functie

**Werkelijk:**

Het is nu mogelijk om je soort deelname aan te geven. Afnemers zijn gemeenten en Samenwerkingen die alleen door de Functioneel beheer worden opgevoerd. Alles wat aangemaakt wordt via het publiekelijke formulier is "Aanbieder". Het is dus niet nodig om dit te tonen, maar wel als default mee te geven.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B002 — Formulier veld telefoonnummer andere vormgeving

- Criteria: 63-A1
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: —
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: input/Organisatie_Test1_RequirementsXL.md:76

**Stappen:**

Op het fomulier https://swc2.catalogusxl.nl/softwarecatalogus/registreer en geef aan dat je je als leverancier wilt registreren

**Verwacht:**

Dat de styling van alle velden gelijk is.

**Werkelijk:**

De styling van het veld telefoonnummer is anders.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B003 — Formulier veld URL

- Criteria: 63-A1
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: —
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: input/Organisatie_Test1_RequirementsXL.md:84

**Stappen:**

Op het fomulier https://swc2.catalogusxl.nl/softwarecatalogus/registreer en geef aan dat je je als leverancier wilt registreren. Voer een URL op in het veld Website

**Verwacht:**

Dat alle vormen van URL's (https://www.google.nl, www.google.nl, google.nl, en dergelijk) omgezet worden naar een geldige URL

**Werkelijk:**

Alleen URL's met https:// ervoor worden geaccepteerd.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B004 — Label "Uitgenodigd" niet zichtbaar

- Criteria: 63-A4
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: Makkmetp
- Datum: 2026-12-14T10:17:17.078Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Maak een nieuwe organisatie aan.
Wacht met bevestigen van het mail adres.
Zoek de organisatie op als FB en open de organisatie pagina.

**Verwacht:**

Een organisatie die nog niet actief is, draagt haar status (Concept, Ter beoordeling of Afgewezen) zichtbaar op haar eigen pagina en in het overzicht van organisaties, zodat niemand haar voor een actieve organisatie aanziet.

**Werkelijk:**

Wanneer een leverancier haar mailadres nog moet bevestigen heeft de organisatie het label "Uitgenodigd".
Op https://swc2.catalogusxl.nl/softwarecatalogus/organisaties/<leverancier>  ingelogd als FB is deze status niet te zien.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B005 — Processtappen anders noemen boven registratie formulier

- Criteria: 63-A43
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: Makkmetp
- Datum: 2026-12-14T11:04:46.941Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Vul in en verstuur
Bevestig het e-mailadres
We beoordelen de aanvraag
Krijg toegang na goedkeuring

**Verwacht:**

Graag de stappen aanpassen naar:

**Werkelijk:**

Boven het formulier staan de stappen: invullen en insturen, het e-mailadres bevestigen, de beoordeling door de functioneel beheerder, en na goedkeuring toegang (afgeleid: aanvraagformulier van GEMMA Online, geraadpleegd 2026-12-08).

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B006 — Teksten niet uit informatiemodel halen

- Criteria: 63-A20
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: Makkmetp
- Datum: 2026-12-14T12:03:44.277Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Open het registratieformulier

**Verwacht:**

Voor de FB zijn de selecteerbare organisatietypen:
Leverancier, community, gemeente, samenwerking, koepelorganisatie

Voor het publieke formulier zijn de selecteerbare organisatietypen:
Leverancier of community

**Werkelijk:**

De selecteerbare organisatietypen zijn Gemeente, Leverancier, Samenwerking, Community en Koepelorganisatie (besluit van de redacteur, 2026-12-02), met de omschrijvingen in Informatiemodel (Archi-model; document §2, zonder Vereniging of stichting).

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B007 — Helptekst van maken

- Criteria: 63-A46
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: Makkmetp
- Datum: 2026-12-14T12:32:14.172Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Open het registratieformulier

**Verwacht:**

Het zou mooi zijn als deze informatie achter een "i" of help-tekst optie komt. Nu neemt het teveel ruimte in beslag, terwijl het voor het merendeel geen toegevoegde waarde heeft.

**Werkelijk:**

De toelichting bij de organisatietypen legt uit dat vereniging, stichting en gemeenschappelijke regeling rechtsvormen zijn, geen organisatietype: een vereniging of stichting registreert zich als het type dat zij vertegenwoordigt, meestal community of samenwerking (Begrippen, Rechtsvorm). De rechtsvorm wordt niet geregistreerd.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

