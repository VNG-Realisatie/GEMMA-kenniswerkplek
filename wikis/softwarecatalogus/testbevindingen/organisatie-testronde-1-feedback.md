# Feedback op testronde 1, Organisatie

Voor de product owner. Stand van 2026-12-16. Per bevinding van de testers: welke eis zij raakt, wat het besluit is, en waarom. De redacteur of de product owner beslist. De besluiten zijn op 2026-12-16 in de eisen verwerkt; wat van de werkwijze bij een herindeling afhangt, wacht op de [open vraag](#open-vragen).

| Status | Betekenis |
|---|---|
| Besloten | De redacteur of de product owner heeft besloten; waar nodig is de genoemde eis aangepast |
| Vraag | Nog niet besloten: de keuze staat onder [Open vragen](#open-vragen) |
| Bouwfout | De eis klopt, de catalogus nog niet. Na herstel opnieuw testen |
| Afgerond | Er is niets meer nodig |

Een code zoals *63-O21* is criterium O21 van PvE 63 in Organisatie, zoals het was vóór het indikken van 2026-12-16; welk criterium het nu is, staat in [Van oud naar nieuw](../werkwijze/indikken/organisatie.md#van-oud-naar-nieuw). De criteria 63-O12, O23, O24 en O38 en 78-O18 bestaan niet meer: zij zijn samengevoegd of vervallen. De bevindingen van 9 en 14 december gebruiken dezelfde nummers voor verschillende punten; daarom staat de datum erbij.

## Aanmelden van een organisatie (PvE 63)

| Bevinding | Eis | Besluit | Waarom | Status |
|---|---|---|---|---|
| Deelname (aanbieder of afnemer) is te kiezen op het publieke formulier (9 dec: B001, B014; 14 dec: B001) | Aanbieder bij aanmelding (63-O21) | Het publieke formulier vraagt de deelname niet; wie zich daar aanmeldt, is aanbieder | Alleen gemeenten en samenwerkingen kunnen afnemer zijn, en die voert VNG op | Besloten (redacteur, 2026-12-16) |
| Veld *Functie* bij de persoon die zich aanmeldt (14 dec: B001) | Aanmelder is contactpersoon (63-O37); Geen functie van een gebruiker ([Toegangsbeveiliging](../specificaties/eisen/toegangsbeveiliging.md#78-collegas-toegang-geven) 78-O18); [GIV-Gemeenten](../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging) | Een contactpersoon krijgt een functie per organisatie, niet verplicht. Wie zijn e-mailadres ziet, ziet ook zijn functie (Organisatie 70-O6). Dit wijzigt het GIV-Gemeenten; 78-O18 vervalt | Iemand kan bij meer organisaties horen, met bij elke een andere functie | Besloten (redacteur, 2026-12-16) |
| Telefoonnummer ziet er anders uit (14 dec: B002) | [UX, Componenten en bediening](../specificaties/eisen/ux-vormgeving.md#componenten-en-bediening) (PvE 88) | Zelfde vormgeving als de andere velden | Velden horen er hetzelfde uit te zien | Bouwfout |
| Website werkt alleen met `https://` (9 dec: B002, B003; 14 dec: B003) | [UX, Invoervelden](../specificaties/eisen/ux-formulier-richtlijnen.md#invoervelden) (PvE 88) | `vng.nl` en `www.vng.nl` worden geaccepteerd en omgezet | De eis is er gekomen door de bevinding van 9 december | Bouwfout |
| Teksten te lang, onjuist of onvriendelijk (9 dec: B004, B007, B011, B013; 14 dec: B006) | Uitleg over community en samenwerking (63-O4); Toelichting per soort (63-O33); Samenwerking via VNG (63-O36) | Eén zin over gemeenten en samenwerkingen in de intro, en alleen korte uitleg bij de soorten die te kiezen zijn | Uitleg over wat niet te kiezen is, maakt het formulier langer. VNG kan elke tekst zelf aanpassen (PvE 23) | Besloten (redacteur, 2026-12-16) |
| Welke soorten organisatie te kiezen zijn (14 dec: B006) | Te kiezen soorten (63-O3); Zelf aanmelden (63-O20) | Publiek formulier: leverancier en community. Functioneel beheerder: alle vijf soorten | 63-O3 noemt alle vijf, zonder te zeggen op welk formulier | Besloten (redacteur, 2026-12-16) |
| Uitleg over rechtsvormen neemt veel ruimte in (9 dec: B020; 14 dec: B007) | Uitleg over rechtsvormen (63-O34) | De uitleg staat in een tooltip achter een knop bij het veld; die opent ook met klikken, toetsenbord en aanraken | Zij is niet nodig om het veld in te vullen | Besloten (redacteur, 2026-12-16) |
| Tekst van de stappen boven het formulier (9 dec: B019; 14 dec: B005) | Stappen boven het formulier (63-O30) | De tekst van 14 december overnemen: *Vul in en verstuur*, *Bevestig het e-mailadres*, *We beoordelen de aanvraag*, *Krijg toegang na goedkeuring* | Een aanmelder kent de term functioneel beheer niet | Besloten (redacteur, 2026-12-16) |
| Twee velden voor de naam: zoeken en invullen (9 dec: B018; 14 dec: opmerking bij 63-A40) | Zoeken in het naamveld (63-O26) | Het naamveld zoekt tijdens het typen; het aparte zoekveld vervalt | De eis is na 9 december al aangepast | Bouwfout |
| Formulier weigert een e-mailadres dat al bekend is (14 dec: 63-A2, door de tester akkoord) | Eerste beheeraccount van de aanmelder ([Toegangsbeveiliging](../specificaties/eisen/toegangsbeveiliging.md#80-het-eerste-beheeraccount) 80-O8) | Met een bestaand account kun je nog een organisatie aanmelden. Het formulier zegt niet dat het adres bekend is | Iemand kan voor meer organisaties werken, en de melding laat aan iedereen zien wie een account heeft | Besloten (redacteur, 2026-12-16) |
| Formulier weigert een organisatie die al bestaat (14 dec: 63-A5, door de tester akkoord) | Controle of de organisatie bestaat (63-O25); Mogelijke dubbelen bij de beoordeling (64-O10) | Alleen weigeren bij de naam van een actieve organisatie die haar gegevens zelf bijhoudt. Anders gaat de aanmelding door en ziet VNG een mogelijke dubbele | Een leverancier die een gemeente eerder registreerde, moet zich zelf kunnen aanmelden | Besloten (redacteur, 2026-12-16) |
| *Uitgenodigd* is niet zichtbaar voor de functioneel beheerder (14 dec: B004) | E-mailadres bevestigen (63-O29); Status na bevestigen (63-O32); Overzicht van aanmeldingen (64-O5) | De functioneel beheerder krijgt inzicht in de verstuurde uitnodigingen: aanmelders die hun e-mailadres nog niet bevestigden, nieuwe gebruikers (Toegangsbeveiliging 78-O14) en ontbrekende aanbieders (Aanbod 10-O11), in één overzicht met de datum van versturen en of er is gereageerd. Een aanmelding die na 7 dagen niet is bevestigd, wordt verwijderd | Hij kan helpen als een e-mail niet aankomt | Besloten (redacteur, 2026-12-16) |
| Overzicht na het bevestigen is te lang (9 dec: B009) | Aanmelding inzien (63-O28) | Een beknopt overzicht per onderdeel (organisatie, contactpersoon, toelichting) met de status, zonder uitlegteksten | De aanmelder hoeft alleen te zien wat hij instuurde | Besloten (redacteur, 2026-12-16) |
| Link naar de aanmelding werkt ook voor anderen (9 dec: B010) | Aanmelding inzien (63-O28); Link zonder account (Toegangsbeveiliging 80-O10) | Wie de link heeft, ziet de aanmelding. De link vervalt zodra VNG beslist | De aanmelder heeft nog geen account om mee in te loggen | Besloten (redacteur, 2026-12-16) |
| Samenwerkingtype is een vrij veld (9 dec: B016) | Aanvullende vragen (63-O19) | Een keuzelijst met zeven waarden | De lijst zegt waarop gemeenten samenwerken, niet in welke rechtsvorm | Besloten (product owner, 2026-12-15) |
| Minstens één lid bij een community (9 dec: B017) | Aanvullende vragen (63-O19) | Leden blijven optioneel; de eis wijzigt niet | Een lid kan alleen een organisatie zijn die al in de catalogus staat | Besloten (redacteur, 2026-12-16) |
| Leden toevoegen aan een community kan niet (9 dec: B006, B008, B015) | Aanvullende vragen (63-O18, O19) | Op 14 december akkoord bevonden | | Afgerond |
| Status *Concept* nog nodig? (9 dec: B005) | Statussen (64-O1) | Nee | Een aanmelding wordt pas bewaard als zij is ingestuurd (besluit van de redacteur, 2026-12-02) | Afgerond |
| Aanbod-beheerder kan geen gebruiker toevoegen (9 dec: B012) | Collega's toegang geven (Toegangsbeveiliging 78-O3) | Op 14 december akkoord bevonden; komt terug bij het testen van Toegangsbeveiliging | | Afgerond |

## Beoordelen van aanmeldingen (PvE 64)

| Bevinding | Eis | Besluit | Waarom | Status |
|---|---|---|---|---|
| Afgewezen organisatie staat zonder naam in de lijst (14 dec: B009) | Statussen (64-O1); Afwijzen (64-O14); Afwijzen in de logging (64-O15) | Geen lijst en geen status *Afgewezen*: de aanmelding wordt verwijderd. De logging bewaart twee jaar de naam van de organisatie, de reden, en wie wanneer afwees | De catalogus bewaart geen gegevens van wie geen toegang kreeg; het blijft te herleiden | Besloten (redacteur, 2026-12-16) |
| Geen reden gevraagd bij Inactief (14 dec: B008) | Actief en Inactief zetten (64-O4) | Een reden is verplicht; alleen VNG ziet haar | Alle gebruikers van de organisatie verliezen hun rechten; een collega moet later weten waarom | Besloten (redacteur, 2026-12-16) |
| Wie ziet een inactieve organisatie? (14 dec: opmerking bij 64-A9) | Zichtbaarheid van Inactief (64-O22, O23) | VNG, en gemeenten en samenwerkingen die haar aanbod gebruiken | De eis zei *bezoekers*, en dat was onduidelijk voor wie is ingelogd | Besloten (redacteur, 2026-12-16) |
| Wie ziet een aanmelding die wordt beoordeeld? (14 dec: opmerking bij 64-A29) | Zichtbaarheid vóór de beoordeling (64-O20, O21) | De functioneel beheerder, en wie de link heeft. Een VNG-raadpleger niet | De aanmelding bevat een naam en e-mailadres | Besloten (redacteur, 2026-12-16) |
| Filteren op status, sorteren en zoeken (14 dec: opmerking bij 64-A6) | Overzicht van aanmeldingen (64-O5, O8) | Eén overzicht van alle organisaties, te filteren op status, te sorteren en te doorzoeken; het opent met wat op beoordeling wacht | De eis noemt alleen aanmeldingen die op beoordeling wachten, maar op Inactief zetten gaat over alle organisaties | Besloten (redacteur, 2026-12-16) |

## Samenvoegen (PvE 65)

| Bevinding | Eis | Besluit | Waarom | Status |
|---|---|---|---|---|
| Inloggen lukt niet na samenvoegen (14 dec: B010) | Accounts gaan mee (65-O5; Toegangsbeveiliging 81-O9) | De bouwer zoekt de oorzaak | Accounts horen mee te gaan naar de organisatie die overblijft | Bouwfout |
| Inloggen na samenvoegen (14 dec: B010) | Accounts gaan mee (65-O5) | Je blijft inloggen met hetzelfde e-mailadres, wachtwoord en dezelfde tweede factor | Dat staat er nu niet | Besloten (redacteur, 2026-12-16) |
| Aantallen vóór het samenvoegen (14 dec: 65-A1, door de tester akkoord) | Ontbreekt bij PvE 65 | De waarschuwing vooraf noemt hoeveel applicaties, gebruik, accounts en koppelingen meegaan | Het is gebouwd en akkoord bevonden, maar het is geen eis | Besloten (redacteur, 2026-12-16) |
| Kan een beheerder al eerder aan de slag? (14 dec: B011) | Ingangsdatum (65-O10); Organisaties opvoeren (66-O1); Dubbel gebruik (65-O8) | VNG voert bij een herindeling de nieuwe gemeente vooraf op, zodat gemeenten haar landschap al kunnen vullen. Hoe het gebruik overgaat: zie de open vraag | Zo gaat het in de praktijk bij een herindeling | Vraag |
| Tellen en overnemen bij een herindeling (uitwerking van 14 dec: B011) | Overige relaties (65-O6); Aantal afnemers (Aanbod 20) | De nieuwe gemeente telt pas mee vanaf de ingangsdatum. Overeenkomsten, documenten en notities gaan over naar haar gebruik | Geen dubbele tellingen; contracten lopen door | Besloten (redacteur, 2026-12-16) |

## Vragen van de testers over een criterium

| Vraag | Eis | Antwoord | Status |
|---|---|---|---|
| Hoe testen we het interne ID, het scheiden van organisatie- en persoonsgegevens en de logging? (63-A28, A29; 64-A23) | 63-O13, O15; 64-O15 | De bouwer toont het aan met een testrapport; het is niet op het scherm te zien | Besloten (redacteur, 2026-12-16) |
| Hoe testen we de wekelijkse e-mail? (64-A16) | 64-O7 | De bouwer toont met een testrapport aan dat zij elke week gaat; de tester beoordeelt één voorbeeldmail op inhoud | Besloten (redacteur, 2026-12-16) |
| Hoe testen we de verwijzing van de oude organisatie? (65-A11) | 65-O9 | De bouwer zet de oude link klaar; de tester opent die na het samenvoegen en komt uit bij de nieuwe organisatie. De eis wijzigt niet | Besloten (redacteur, 2026-12-16) |
| Wat is de *deelnamekeuze*? (63-A27) | 63-O12 | Of een organisatie aanbieder is, afnemer, of beide. Het criterium gaat op in 63-O10, met één lijst van verplichte gegevens; deelname is niet verplicht bij een koepelorganisatie | Besloten (redacteur, 2026-12-16) |
| Welke beperking wordt bedoeld? (63-A37, A38) | 63-O22, O23, O24 | Alleen de functioneel beheerder voert gemeenten en samenwerkingen op, ook als zij aanbieder zijn. De drie worden één criterium | Besloten (redacteur, 2026-12-16) |
| Waar slaat *zie 64* op? (63-A47) | 63-O38 | Op de statussen bij PvE 64. Het criterium vervalt, want het is alleen een verwijzing | Besloten (redacteur, 2026-12-16) |
| Wat betekent 65-Z4? | Geen eis van PvE 65 | Je kiest een organisatie uit suggesties zonder het scherm te verlaten. Dat staat al in [UX, Invoervelden](../specificaties/eisen/ux-formulier-richtlijnen.md#invoervelden) | Besloten (redacteur, 2026-12-16) |

## Open vragen

### Hoe gaat het gebruik bij een herindeling over naar de nieuwe gemeente?

Raakt PvE 65 en 66. Nu kent de eis alleen samenvoegen op een ingangsdatum. In de praktijk voert VNG de nieuwe gemeente al eerder op, en willen de oude gemeenten haar landschap vooraf vullen en zelf kiezen wat overgaat. Er zijn twee werkwijzen:

| | A. Vooraf overnemen | B. Samenvoegen op de ingangsdatum |
|---|---|---|
| Voorbereiden | VNG voert de nieuwe gemeente op, met de ingangsdatum en de oude gemeenten die erin opgaan | Zelfde |
| Vóór de ingangsdatum | De oude gemeente vinkt in haar eigen landschap aan welk gebruik overgaat. De catalogus kopieert het naar de nieuwe gemeente, met documenten, overeenkomsten, notities en andere relaties. De nieuwe gemeente werkt het verder bij | De nieuwe gemeente bouwt haar landschap zelf op |
| Op de ingangsdatum | De nieuwe gemeente telt mee, de oude niet meer. De oude gemeente ziet welk gebruik nog niet is overgenomen en bevestigt dat het mag vervallen; daarna verwijdert VNG haar | De catalogus voegt de oude gemeenten samen met de nieuwe. Gebruik dat de nieuwe nog niet heeft, gaat mee; dubbel gebruik van de oude wordt verwijderd, en wat eraan hangt gaat over |
| Wie kiest | De gemeenten zelf, per gebruik | Niemand vooraf; de nieuwe gemeente ruimt achteraf op |
| Risico | Wat niemand aanvinkt, verdwijnt; de bevestiging vooraf beperkt dat | Verouderd gebruik komt in het nieuwe landschap |
| Bouw | Extra: aanvinken en kopiëren in het landschap | Sluit aan op het samenvoegen dat er al is |

**Advies: A.** De gemeenten kiezen dan bewust, en de nieuwe gemeente begint met een landschap dat klopt.

Kies je A, dan graag ook:

- **Twee oude gemeenten vinken dezelfde applicatie aan.** Advies: de nieuwe gemeente heeft haar één keer. De gegevens van de eerste blijven staan; documenten, overeenkomsten en notities van de tweede komen erbij.
- **Accounts van de oude gemeenten.** Advies: zij gaan mee naar de nieuwe gemeente, met hun gebruikersrollen, zoals bij samenvoegen. Anders worden zij met de oude gemeente verwijderd.

Een overname van een leverancier blijft in beide gevallen samenvoegen.
