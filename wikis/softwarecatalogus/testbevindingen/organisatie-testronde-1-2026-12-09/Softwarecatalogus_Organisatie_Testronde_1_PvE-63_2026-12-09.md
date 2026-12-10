# Softwarecatalogus — acceptatietest Organisatie · PvE-63

- Testronde: Testronde 1
- Omgeving: —
- Build/release: —
- Exportdatum: 2026-12-09T18:57:25.035Z
- Toetsbasis: 1 eisen, 47 criteria
- Afbeeldingen: ingesloten als data-URL in dit bestand

## PvE-63 — Beheren organisaties

Als aanbod-beheerder wil ik zelf mijn organisatiegegevens in concept kunnen registreren, zodat mijn aanmelden snel en zonder fouten afgehandeld kan worden.

Bron eis: input/20261209-organisatie-input.md:222; werklijst: input/Organisaite_Test1.md:5

| Code | Acceptatiecriterium | Automatisch | Resultaat | Tester | Datum | Versie | Toelichting | Bevindingen | Bron |
|---|---|---|---|---|---|---|---|---|---|
| 63-A1 | Het registratieformulier is zonder inloggen bereikbaar en vraagt de gegevens van de organisatie én van de persoon die zich meldt, met de naam van de organisatie en een e-mailadres als minimum. Het vraagt geen wachtwoord: dat stelt de gebruiker later zelf in (eis 92, A4). Zonder de verplichte gegevens komt er geen registratie tot stand. | — | Afwijking | PM | 2026-12-09 | — | Het formulier is bereikbaar. Maar niet alle velden kloppen of zijn nodig. ORG-B001, ORG-B002,ORG-B003 | ORG-B001, ORG-B002, ORG-B003 | input/Organisaite_Test1.md:9 |
| 63-A2 | Een e-mailadres dat al aan een gebruiker is gekoppeld, levert geen tweede account op. De melding zegt dat het adres al bekend is en wijst naar inloggen. | — | Akkoord | PM | 2026-12-09 | — | Na het opvoeren van een al geregistreerd mail adres volgt de melding "- Dit e-mailadres is al bekend. Log in met je bestaande account; er wordt geen tweede account aangemaakt." | — | input/Organisaite_Test1.md:10 |
| 63-A3 | Na een geslaagde aanmelding bestaat er een organisatie met de status Ter beoordeling, met een gebruiker die eraan gekoppeld is. De bevestiging zegt dat de aanmelding nog door functioneel beheer wordt beoordeeld. | — | Akkoord | PM | 2026-12-09 | — | De organisatie heeft ter beoordeling. De gebruiker heeft de status In afwachting. | — | input/Organisaite_Test1.md:11 |
| 63-A4 | Een organisatie die nog niet actief is, draagt haar status (Concept, Ter beoordeling of Afgewezen) zichtbaar op haar eigen pagina en in het overzicht van organisaties, zodat niemand haar voor een actieve organisatie aanziet. | — | Afwijking | PM | 2026-12-09 | — | Gezocht naar de leverancier: deze heeft de melding Ter beoordeling. <br>Volgens mij is de status "Concept" niet meer van nodig. Zie de laatste versie van het document van GitHub | ORG-B005 | input/Organisaite_Test1.md:12 |
| 63-A5 | Wie zich aanmeldt met de naam van een organisatie die al bestaat, krijgt geen tweede organisatie met die naam. De melding wijst naar aanmelden bij de bestaande organisatie (eis 82). | — | Akkoord | PM | 2026-12-09 | — | Een identieke leverancier proberen aan te maken. Deze gaf bovenaan de melding:<br>Er staat al een organisatie met deze website in de catalogus: Fietswinkel. Er komt geen nieuwe registratie. Meld je aan bij die organisatie via "Meld je aan bij een bestaande organisatie", of neem contact op met functioneel beheer via softwarecatalogus@vng.nl. | — | input/Organisaite_Test1.md:13 |
| 63-A6 | Een aanbieder kan zichzelf aanmelden als leverancier of community. De typen Gemeente en Samenwerking zijn bij zelfaanmelding niet te kiezen, ook niet als de gemeente of samenwerking als aanbieder wil deelnemen. | — | Afwijking | PM | 2026-12-09 | — | Op het formulier staat nu een lange tekst over Niet via dit formulier. <br>Deze uitleg is overbodig en kan korter door het in de intro tekst op te nemen in de vorm van: "Alle gemeenten en gemeentelijke samenwerkingen worden door de VNG opgevoerd. Mocht er eentje niet tussen staan, geef dat dan door aan Softwarecatalogus@vng.nl" <br><br>De tekst voor Koepelorganisaties is overbodig en niet nodig. | ORG-B004 | input/Organisaite_Test1.md:14 |
| 63-A7 | "Een community die uitsluitend uit gemeenten bestaat, kan als community worden geregistreerd." (document §9) | — | Afwijking | PM | 2026-12-09 | — | Bij het aanmaken van een community is het niet mogelijk om organisaties toe te voegen of uit te nodigen deel te nemen. <br>Als functioneel beheerder en als beheerder van de organisatie is dat ook niet mogelijk. | ORG-B006 | input/Organisaite_Test1.md:15 |
| 63-A8 | "Programma en project zijn geen selecteerbare organisatietypen." (document §9) | — | Akkoord | PM | 2026-12-09 | — | — | — | input/Organisaite_Test1.md:16 |
| 63-A9 | Het formulier licht de definities van vereniging (overkoepelend), community en samenwerking toe. | — | Afwijking | PM | 2026-12-09 | — | — | ORG-B007 | input/Organisaite_Test1.md:17 |
| 63-A10 | Na de keuze van het organisatietype verschijnen de aanvullende vragen die bij dat type horen. | — | Afwijking | PM | 2026-12-09 | — | Bij het selecteren van een community missen nog vragen over welke organisatie erbij horen. | ORG-B008 | input/Organisaite_Test1.md:18 |
| 63-A11 | Een onvolledige registratie kan als concept worden bewaard, en later worden aangevuld of verwijderd. Een registratie kan pas ter beoordeling worden ingediend als de verplichte gegevens, waaronder het aanspreekpunt, zijn ingevuld. | — | Niet van toepassing | PM | 2026-12-09 | — | Hier is voor gekozen om dit niet te verzorgen.<br>Reden: Overbodige optie.<br>Beslisser: PM | — | input/Organisaite_Test1.md:19 |
| 63-A12 | "Er wordt geen KvK-nummer of ander extern registratienummer gevraagd." (document §9) | — | Akkoord | PM | 2026-12-09 | — | Niet gezien | — | input/Organisaite_Test1.md:20 |
| 63-A13 | Na indienen ziet de aanmelder dat de aanmelding is ontvangen en na bevestiging van zijn e-mailadres door een beheerder wordt beoordeeld; na goedkeuring volgt een e-mail met inloggegevens en instructies (#139 r11). | — | Akkoord | PM | 2026-12-09 | — | Mogelijk is er nog wel verfijning nodig in de journey. | — | input/Organisaite_Test1.md:21 |
| 63-A14 | Staat de registratie Ter beoordeling, dan kan de aanmelder haar alleen inzien; voor anderen is zij onzichtbaar. | — | Afwijking | PM | 2026-12-09 | — | Het klopt dat je na bevestiging van je mail adres je registratie te zien krijgt met de status "Ter beoordeling". Alleen is dat het complete formulier. Dit kan beknopter. | ORG-B009, ORG-B010 | input/Organisaite_Test1.md:22 |
| 63-A15 | Bij elk organisatietype in het formulier staat een toelichting die naar de bestaande registraties verwijst ("Alle Nederlandse gemeenten zijn al opgenomen in de Softwarecatalogus"; eerst de lijst controleren) en het contactadres noemt (#139 r11). De teksten volgen de definities van de organisatietypen in Informatiemodel. | — | Afwijking | PM | 2026-12-09 | — | Tekstueel kan het vriendelijker. De uitleg voor een community en leveranciers klopt niet. VNG Realisatie is onderdeel van de koepel organisatie. Dit dient beter omschreven te worden. | ORG-B011 | input/Organisaite_Test1.md:23 |
| 63-A16 | Een samenwerking die niet in de catalogus staat, wordt verwezen naar de functioneel beheerder; zij kan zich niet via het formulier aanmelden. | — | Akkoord | PM | 2026-12-09 | — | Letterlijk gezien staat het er. Alleen tekstueel is het teveel van het goede. Daarnaast hoeft koepelorganisatie er niet in opgenomen te worden. | — | input/Organisaite_Test1.md:24 |
| 63-A17 | Aan een geregistreerde organisatie kunnen later meer gebruikers worden verbonden, zonder nieuwe registratie. | — | Te verduidelijken | PM | 2026-12-09 | — | Via het formulier aanmelden bij een organisatie kan een nieuwe gebruiker zich rechtstreeks aanmelden bij een organisatie. <br>Hiervan ontvangt de beheerder een melding en kan deze afronden. <br>Als beheerder zelf een gebruiker opvoeren is niet gelukt. | ORG-B012 | input/Organisaite_Test1.md:25 |
| 63-A18 | "Er is één formulier voor het registreren van alle organisatietypen." (document §9) | — | Akkoord | PM | 2026-12-09 | — | Er is inderdaad één formulier te vinden via functioneel beheer: <br>- Beheer<br>- Organisaties<br>- Nieuwe organisatie en dan opent zich een erg lang overzicht met dubbele informatie. <br>Bijvoorbeeld het zoekvenster Bestaat de organisatie al? en Bestaande organisatie | — | input/Organisaite_Test1.md:26 |
| 63-A19 | "Bij registratie wordt één organisatietype geselecteerd." (document §9) | — | Akkoord | PM | 2026-12-09 | — | Klopt. Wanneer een andere wordt geselecteerd dan wordt de eerder geselecteerde weer leeg. | — | input/Organisaite_Test1.md:27 |
| 63-A20 | De selecteerbare organisatietypen zijn Gemeente, Leverancier, Samenwerking, Community en Koepelorganisatie (besluit van de redacteur, 2026-12-02), met de omschrijvingen in Informatiemodel (Archi-model; document §2, zonder Vereniging of stichting). | — | Te verduidelijken | PM | 2026-12-09 | — | — | ORG-B013 | input/Organisaite_Test1.md:28 |
| 63-A21 | "De definities van community en samenwerking worden in het formulier toegelicht." (document §9) De toets (§2): wat vertegenwoordigt de registratie? Een groep rond softwareontwikkeling en -beheer is een community; een gezamenlijke gemeentelijke uitvoerings- of bedrijfsvoeringsorganisatie is een samenwerking. | — | Te verduidelijken | PM | 2026-12-09 | — | De teksten zijn veel te lang en overbodig. Dit kan allemaal beknopter. | — | input/Organisaite_Test1.md:29 |
| 63-A22 | "Deelname als aanbieder en afnemer wordt afzonderlijk van het organisatietype vastgelegd." (document §9) | — | Akkoord | PM | 2026-12-09 | — | Gezien | — | input/Organisaite_Test1.md:30 |
| 63-A23 | "Een gemeente of samenwerking kan tegelijkertijd aanbieder en afnemer zijn." (document §9) | — | Afwijking | PM | 2026-12-09 | — | Beide opties zijn te selecteren als elk organisatietype.<br>Zo ook voor het publieke formulier waar dat niet mogelijk moet zijn. | ORG-B014 | input/Organisaite_Test1.md:31 |
| 63-A24 | "Open source is geen selecteerbaar organisatietype." (document §9) | — | Akkoord | PM | 2026-12-09 | — | — | — | input/Organisaite_Test1.md:32 |
| 63-A25 | De registratie legt de gegevens van een Organisatie uit het informatiemodel vast; verplicht zijn naam, organisatietype, organisatierol, website, algemeen e-mailadres en aanspreekpunt (document §4). Wat verder verplicht is, volgt de kardinaliteiten in het informatiemodel; het telefoonnummer is optioneel. | — | Akkoord | PM | 2026-12-09 | — | — | — | input/Organisaite_Test1.md:33 |
| 63-A26 | Een gemigreerde organisatie zonder een verplicht gegeven gaat mee als onvolledig en vult het aan bij de eerstvolgende wijziging; bij een gemeente gaat het CBS-nummer mee: zie Data-migratie 30. | — | Niet van toepassing | PM | 2026-12-09 | — | Dit is pas later van toepassing bij de migratie<br>Reden: Pas in de migratie fase te beoordelen<br>Beslisser: PM | — | input/Organisaite_Test1.md:34 |
| 63-A27 | "Iedere organisatie heeft vóór activering minimaal een naam, organisatietype, deelnamekeuze en aanspreekpunt met naam en e-mailadres." (document §9) | — | Te verduidelijken | PM | 2026-12-09 | — | Al deze velden zijn verplicht. <br>Als met deelnamekeuze organisatietype wordt bedoelt, dan klopt het. | — | input/Organisaite_Test1.md:35 |
| 63-A28 | "Iedere organisatie krijgt automatisch een intern, uniek ID." (document §9) | — | Te verduidelijken | PM | 2026-12-09 | — | Hoe is deze te testen? | — | input/Organisaite_Test1.md:36 |
| 63-A29 | "Organisatiegegevens worden afzonderlijk vastgelegd van persoonsgegevens." (document §9) | — | Te verduidelijken | PM | 2026-12-09 | — | Hoe is deze te testen? | — | input/Organisaite_Test1.md:37 |
| 63-A30 | "De registratie ondersteunt dat later meerdere gebruikers aan dezelfde organisatie worden verbonden." (document §9) | — | Afwijking | PM | 2026-12-09 | — | Dat kan inderdaad, door je aan te melden bij een andere organisatie. Vanuit de rol van aanbod beheerder heb ik de functie niet kunnen vinden. Of is dat via hetzelfde formulier? | — | input/Organisaite_Test1.md:38 |
| 63-A31 | "Een wijziging van aanspreekpunt vereist geen nieuwe organisatieregistratie." (document §9) | — | Akkoord | PM | 2026-12-09 | — | — | — | input/Organisaite_Test1.md:39 |
| 63-A32 | "Het formulier ondersteunt aanvullende vragen per organisatietype." (document §9) | — | Afwijking | PM | 2026-12-09 | — | Niet gevonden | ORG-B015 | input/Organisaite_Test1.md:40 |
| 63-A33 | De aanvullende vragen zijn: bij een gemeente het CBS-nummer (verplicht), bij een samenwerking het samenwerkingtype (verplicht) en de deelnemende gemeenten, en bij een community de leden (optioneel); bij een leverancier en een koepelorganisatie zijn er geen. Deelnemers en leden kiest de invuller uit de organisaties in de catalogus (is deelnemer van, is lid van, informatiemodel). | — | Afwijking | PM | 2026-12-09 | — | — | ORG-B016, ORG-B017 | input/Organisaite_Test1.md:41 |
| 63-A34 | Een aanmelder kan een organisatie zelf aanmelden als Leverancier of Community (document §9, zonder vereniging/stichting volgens het Archi-model). | — | Akkoord | PM | 2026-12-09 | — | Dit is gelukt. | — | input/Organisaite_Test1.md:42 |
| 63-A35 | Bij een aanmelding staat de organisatierol aanbieder aan (document §5). | — | Akkoord | PM | 2026-12-09 | — | Deze staat inderdaad geselecteerd. | — | input/Organisaite_Test1.md:43 |
| 63-A36 | "Alleen functioneel beheer kan gemeenten en samenwerkingen opvoeren." (document §9) | — | Akkoord | PM | 2026-12-09 | — | Tot nu toe alleen gezien via het FB form | — | input/Organisaite_Test1.md:44 |
| 63-A37 | "Deze beperking geldt ook voor gemeenten en samenwerkingen die als aanbieder deelnemen." (document §9) | — | Te verduidelijken | PM | 2026-12-09 | — | Welke beperking? | — | input/Organisaite_Test1.md:45 |
| 63-A38 | "Deze beperking wordt zowel in de interface als bij verwerking van de registratie gecontroleerd." (document §9) | — | Te verduidelijken | PM | 2026-12-09 | — | Welke beperking? | — | input/Organisaite_Test1.md:46 |
| 63-A39 | Vóór het invullen controleert de aanmelder of de organisatie al bestaat; bestaat zij, dan wordt geen nieuwe registratie aangemaakt en wordt het verzoek verwezen naar het bestaande aanspreekpunt of de functioneel beheerder (document §6). | — | Afwijking | PM | 2026-12-09 | — | Dit vindt nu in twee verschillende vensters plaats | ORG-B018 | input/Organisaite_Test1.md:47 |
| 63-A40 | De aanmelder zoekt vóór het invullen op naam en website van de organisatie. | — | Akkoord | PM | 2026-12-09 | — | Dit werkt. Maar of een aanmelder dit doet is niet duidelijk. Het wordt nog niet afgedwongen | — | input/Organisaite_Test1.md:48 |
| 63-A41 | Een registratie wordt pas bewaard als de aanmelder haar instuurt; een registratie die niet is ingestuurd, wordt niet bewaard. | — | Akkoord | PM | 2026-12-09 | — | — | — | input/Organisaite_Test1.md:49 |
| 63-A42 | Na het insturen bevestigt de aanmelder zijn e-mailadres via een bevestigingsmail; pas daarna gaat de aanmelding naar de functioneel beheerder. De bescherming tegen spam geldt zoals bij elk publiek formulier: zie Niet-functioneel 92. | — | Akkoord | PM | 2026-12-09 | — | — | — | input/Organisaite_Test1.md:50 |
| 63-A43 | Boven het formulier staan de stappen: invullen en insturen, het e-mailadres bevestigen, de beoordeling door de functioneel beheerder, en na goedkeuring toegang (afgeleid: aanvraagformulier van GEMMA Online, geraadpleegd 2026-12-08). | — | Afwijking | PM | 2026-12-09 | — | — | ORG-B019 | input/Organisaite_Test1.md:51 |
| 63-A44 | De verplichte velden zijn als verplicht gemarkeerd, en de aanmelder kan een toelichting meegeven, niet verplicht, die de functioneel beheerder bij de beoordeling ziet (afgeleid: aanvraagformulier van GEMMA Online, geraadpleegd 2026-12-08). | — | Akkoord | PM | 2026-12-09 | — | — | — | input/Organisaite_Test1.md:52 |
| 63-A45 | Een ingediende aanmelding krijgt na de bevestiging van het e-mailadres de status Ter beoordeling (document §6). | — | Akkoord | PM | 2026-12-09 | — | — | — | input/Organisaite_Test1.md:53 |
| 63-A46 | De toelichting bij de organisatietypen legt uit dat vereniging, stichting en gemeenschappelijke regeling rechtsvormen zijn, geen organisatietype: een vereniging of stichting registreert zich als het type dat zij vertegenwoordigt, meestal community of samenwerking (Begrippen, Rechtsvorm). De rechtsvorm wordt niet geregistreerd. | — | Afwijking | PM | 2026-12-09 | — | https://swc2.catalogusxl.nl/softwarecatalogus/registreer<br>Kan de toelichting niet achter een help icoon of zo iets. | ORG-B020 | input/Organisaite_Test1.md:54 |
| 63-A47 | Statussen en zichtbaarheid vóór beoordeling: zie 64. | — | Te verduidelijken | PM | 2026-12-09 | — | Wat wordt hier bedoelt? | — | input/Organisaite_Test1.md:55 |

<details><summary>Beoordelingsgeschiedenis 63-A6</summary>

- 2026-12-09 — PM — Afwijking — : Op het formulier staat nu een lange tekst over Niet via dit formulier.  / Deze uitleg is overbodig en kan korter door het in de intro tekst op te nemen in de vorm van: "Alle gemeenten en gemeentelijke samenwerkingen worden door de VNG opgevoerd. Mocht er eentje niet tussen staan, geef dat dan door aan Softwarecatalogus@vng.nl"  /  / De tekst voor Koepelorganisaties is overbodig en niet nodig.

</details>

<details><summary>Beoordelingsgeschiedenis 63-A7</summary>

- 2026-12-09 — PM — Afwijking — : Bij het aanmaken van een community is het niet mogelijk om organisaties toe te voegen of uit te nodigen deel te nemen.  / Als functioneel beheerder en als beheerder van de organisatie is dat ook niet mogelijk
- 2026-12-09 — PM — Afwijking — : Bij het aanmaken van een community is het niet mogelijk om organisaties toe te voegen of uit te nodigen deel te nemen.  / Als functioneel beheerder en als beheerder van de organisatie is dat ook niet mogelijk.

</details>

<details><summary>Beoordelingsgeschiedenis 63-A31</summary>

- 2026-12-09 — PM — Niet getest — : —
- 2026-12-09 — PM — Niet getest — : —

</details>

## Bevindingen

### ORG-B001 — Deelname (organisatierol) niet tonen in het publiekelijke formulier

- Criteria: 63-A1
- Soort: Fout
- Route: Bouw
- Impact: Midden
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T13:36:48.680Z
- Versie: —
- Rol: Bezoeker
- Herstelversie: —
- Bewijslink: https://swc2.catalogusxl.nl/softwarecatalogus/registreer (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Open het publiekelijke registratie formulier. 
Vul het formulier https://swc2.catalogusxl.nl/softwarecatalogus/registreer in

**Verwacht:**

Een formulier zonder de optie om Deelname(organisatierol) te kunnen kiezen. 
De keuze voor de rol is alleen beschikbaar voor de functioneel beheerder. Organisaties die zich publiekelijk registreren zijn altijd een aanbieder. Een FB dient dit nog wel te kunnen wijzigen.

**Werkelijk:**

Er is de optie om Deelname(organisatierol) te kunnen kiezen.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B002 — URL's veld Website (verplicht) 

- Criteria: 63-A1
- Soort: Fout
- Route: Bouw
- Impact: Midden
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T13:40:05.108Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Open https://swc2.catalogusxl.nl/softwarecatalogus/registreer
Voer bij het veld Website een URL in:
\- https://vng.nl
\- vng.nl
-www.vng.nl

Alleen de eerste wordt geaccepteerd.

**Verwacht:**

Verwacht wordt dat de opgevoerde URL's automatisch worden omgezet naar een correcte URL.

**Werkelijk:**

De volgende twee vormen krijgen een foutmelding.
\- vng.nl
-www.vng.nl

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

### ORG-B004 — Tekst voor gemeenten en samenwerking overbodig/te uit gebreid op registratie formulier

- Criteria: 63-A6
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T15:17:39.001Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Op het registratieformulier

**Verwacht:**

Een aanbieder kan zichzelf aanmelden als leverancier of community. De typen Gemeente en Samenwerking zijn bij zelfaanmelding niet te kiezen, ook niet als de gemeente of samenwerking als aanbieder wil deelnemen.

**Werkelijk:**

Op het formulier staat nu een lange tekst over Niet via dit formulier. 
Deze uitleg is overbodig en kan korter door het in de intro tekst op te nemen in de vorm van: "Alle gemeenten en gemeentelijke samenwerkingen worden door de VNG opgevoerd. Mocht er eentje niet tussen staan, geef dat dan door aan Softwarecatalogus@vng.nl" 

De tekst voor Koepelorganisaties is overbodig en niet nodig.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B005 — Status Concept niet meer nodig(?)

- Criteria: 63-A4
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T15:18:50.190Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Op het registratie formulier en meld een organisatie aan.
Zoek daarna de organisatie op.

**Verwacht:**

Een organisatie die nog niet actief is, draagt haar status (Concept, Ter beoordeling of Afgewezen) zichtbaar op haar eigen pagina en in het overzicht van organisaties, zodat niemand haar voor een actieve organisatie aanziet.

**Werkelijk:**

Gezocht naar de leverancier: deze heeft de melding Ter beoordeling. 
Volgens mij is de status "Concept" niet meer van nodig. Zie de laatste versie van het document van GitHub

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B006 — Het toevoegen van organisaties aan een Community is nog niet mogelijk

- Criteria: 63-A7
- Soort: Onduidelijkheid
- Route: Vraag bij criterium
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T15:21:33.415Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Bij het registreren van een community - geen mogelijkheid
Na het activeren van een account en het open van je organisatie pagina - geen mogelijkheid om organisatie op te voeren.
Als FB is deze optie er ook niet.

**Verwacht:**

"Een community die uitsluitend uit gemeenten bestaat, kan als community worden geregistreerd." (document §9)

**Werkelijk:**

Bij het aanmaken van een community is het niet mogelijk om organisaties toe te voegen of uit te nodigen deel te nemen. 
Als functioneel beheerder en als beheerder van de organisatie is dat ook niet mogelijk.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B007 — Te veel definities in het registratie formulier.

- Criteria: 63-A9
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T15:24:32.249Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Op het registratie formulier.

**Verwacht:**

Het formulier licht de definities van leveranciers en community toe. Daarbij geeft het aan dat een geregistreerde gemeentelijke samenwerking geen community is.

**Werkelijk:**

Er staat te veel uitleg over koepels, community en samenwerkingen.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B008 — Organisaties zijn niet toe te voegen aan communities

- Criteria: 63-A10
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T15:26:22.516Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Op het registratie formulier

**Verwacht:**

Na de keuze van het organisatietype verschijnen de aanvullende vragen die bij dat type horen.

**Werkelijk:**

Bij het selecteren van een community missen nog vragen over welke organisatie erbij horen.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B009 — Beknopter overzicht van registratie na bevestigen van mailadres.

- Criteria: 63-A14
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T15:44:14.711Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Bevestig via de mail je mailadres dan opent het eerder ingediende registratie overzicht.

**Verwacht:**

Een beknopter overzicht van de registratie. Bijvoorbeeld in een tabelvorm:

\## Organisatie
Organisatietype: <type>
Website: 
Algemeen contactadres: 

\## Contactpersoon
Voornaam:
Achternaam:
E-mailadres:
Functie: 

Toelichting:

**Werkelijk:**

Teveel helpende teksten uit het formulier die zijn overgenomen.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B010 — URL van de aanmelding na de activatie te openen via andere browsers

- Criteria: 63-A14
- Soort: Onduidelijkheid
- Route: Vraag bij criterium
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T15:51:28.645Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Registreer een organisatie.
Bevestig het mailadres
Een link naar de registratie wordt geopend.
Kopieer deze link en plak deze in een anonieme browser.

**Verwacht:**

Staat de registratie Ter beoordeling, dan kan de aanmelder haar alleen inzien; voor anderen is zij onzichtbaar.

**Werkelijk:**

De link kan doorgestuurd worden en op die manier kan de registratie door een ander in te zien zijn. 
Dit hoeft niet fout te zijn, alleen deze criteria klopt dan niet.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B011 — Teksten bij registratie van organisatietype klopt niet.

- Criteria: 63-A15
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T16:00:38.472Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Op het registratie formulier en lees de tekst bij Organisatietype

**Verwacht:**

Bij elk organisatietype in het formulier staat een toelichting die naar de bestaande registraties verwijst ("Alle Nederlandse gemeenten zijn al opgenomen in de Softwarecatalogus"; eerst de lijst controleren) en het contactadres noemt (#139 r11). De teksten volgen de definities van de organisatietypen in Informatiemodel.

**Werkelijk:**

Er staat een uitleg, alleen klopt deze niet.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B012 — Als ingelogd aanbod-beheerder kan ik geen gebruikers aanmaken

- Criteria: 63-A17
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T16:10:59.934Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Log in als community beheerder.
Zoek de optie om een gebruiker aan te maken.....

**Verwacht:**

Aan een geregistreerde organisatie kunnen later meer gebruikers worden verbonden, zonder nieuwe registratie.

**Werkelijk:**

Ik heb de optie niet gevonden.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B013 — Omschrijvingen uit het informatiemodel zijn niet klantvriendelijk

- Criteria: 63-A20
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T16:22:43.624Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Op het registratie formulier voor organisatie via de FB.

**Verwacht:**

De selecteerbare organisatietypen zijn Gemeente, Leverancier, Samenwerking, Community en Koepelorganisatie (besluit van de redacteur, 2026-12-02), met de omschrijvingen in Informatiemodel (Archi-model; document §2, zonder Vereniging of stichting).

**Werkelijk:**

Er staan omschrijvingen. Tekstueel kan dat verbeterd worden.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B014 — Leverancier en community kan zich aanmelden als aanbieder en afnemer

- Criteria: 63-A23
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T16:27:59.660Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

op het registratieformulier
selecteer leverancier of community
selecteer aanbieder en afnemer

**Verwacht:**

"Een gemeente of samenwerking kan tegelijkertijd aanbieder en afnemer zijn." (document §9)

**Werkelijk:**

Een gemeente of samenwerking kan dat inderdaad. Net als een koepel
Maar een leverancier of community kan dat niet.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B015 — Aanvullende vragen zijn niet gevonden.

- Criteria: 63-A32
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T16:39:29.963Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Open het publiekelijke registratie formulier
Zoek naar de aanvullende vragen bij de verschillende organisatietypen

**Verwacht:**

"Het formulier ondersteunt aanvullende vragen per organisatietype." (document §9)

**Werkelijk:**

Geen aanvullende vragen voor bijvoorbeeld community's

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B016 — Samenwerkingstype is een beperkte lijst. Maak er een selectielijst van

- Criteria: 63-A33
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T16:55:21.509Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Open het registratie formulier via de FB
Selecteer Samenwerking als type.
Het samenwerkingstype veld is vrij invulbaar

**Verwacht:**

Wordt dat onder Samenwerkingstype een lijst staat van de verschillende types die voor gemeenten gelden:
ICT (bijvoorbeeld Shared Service Center)
 Omgevingsdienst 
 Ambtelijke fusie 
 Sociaal Domein samenwerking 
 Belastingsamenwerking 
 Gemeenschappelijke Regeling (samenwerking meerdere domeinen) 
Gemeenschappelijke Regeling (samenwerking meerdere domeinen) 
 Uitvoeringsorganisatie 
 Archiefdienst (regionaal)
 Bedrijfsvoeringsorganisatie
 Gemeenschappelijke Regeling 
 Centrumgemeenteregeling 
 DVO 
 Gemeentelijke herindeling (gepland)
 Shared Service Center

**Werkelijk:**

Zoekveld zonder enig idee welke mogelijkheden er zijn.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B017 — Minimaal één lid toevoegen bij Community

- Criteria: 63-A33
- Soort: Fout
- Route: Bouw
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T16:57:34.947Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Open het publieke registratieformulier
Selecteer Community
Sla het veld community leden over

**Verwacht:**

Bij een community dient minimaal één lid opgevoerd te worden.

**Werkelijk:**

community de leden  is nu optioneel

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B018 — Is het zoeken naar een organisatie in één (zoek)venster/invoerveld op te lossen

- Criteria: 63-A39
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T17:04:02.182Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Open het registratie formulier
Er staan twee venster/invoervelden:
Zoek op naam & Naam van de organisatie - is deze laatste niet zo te maken zodat de Zoek op naam overbodig is.

**Verwacht:**

Is het invoerveld Naam van de organisatie  niet zo te maken zodat de Zoek op naam overbodig is.

**Werkelijk:**

Het lijkt nu dubbel

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B019 — Termen anders

- Criteria: 63-A43
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T18:27:22.190Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Formulier om je organisatie aan te melden.

**Verwacht:**

De term Functioneel Beheer past daar niet.
Het is eerder Beoordeling door VNG (koepelorganisatie)

Sowieso is de term functioneel beheer nergens gewenst.

**Werkelijk:**

Boven het formulier staan de stappen: invullen en insturen, het e-mailadres bevestigen, de beoordeling door de functioneel beheerder, en na goedkeuring toegang (afgeleid: aanvraagformulier van GEMMA Online, geraadpleegd 2026-12-08).

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

### ORG-B020 — Helpteksten achter een icoon

- Criteria: 63-A46
- Soort: Verbeterwens
- Route: Specificatie eerst
- Impact: —
- Status: Nieuw
- Melder: —
- Datum: 2026-12-09T18:35:24.425Z
- Versie: —
- Rol: —
- Herstelversie: —
- Bewijslink: — (externe verwijzing)
- GitHub-link: —
- Bron: —

**Stappen:**

Open  https://swc2.catalogusxl.nl/softwarecatalogus/registreer

**Verwacht:**

Kan de toelichting niet achter een help icoon of zo iets.
Het zorgt nu voor erg lange formulieren.

**Werkelijk:**

De toelichting bij de organisatietypen legt uit dat vereniging, stichting en gemeenschappelijke regeling rechtsvormen zijn, geen organisatietype: een vereniging of stichting registreert zich als het type dat zij vertegenwoordigt, meestal community of samenwerking (Begrippen, Rechtsvorm). De rechtsvorm wordt niet geregistreerd.

**Reacties**

Geen

**Besluiten**

Geen

**Hertests**

Geen

