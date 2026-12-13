# Todo

Wat nu niet in de wiki kan worden opgelost, omdat een bron moet worden bijgewerkt, de redacteur of de product owner moet beslissen, of een ander iets moet uitzoeken. Elk punt noemt de bron, de afwijking en waar de specificatie ernaar verwijst. Het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) is het model van de catalogus; het Archi-model is een bron en wordt niet meer bijgehouden ([Bronnen](docs/bronnen.md); besluit van de redacteur, 2026-12-10). Entiteiten, relaties, gegevens, waarden en kardinaliteiten staan daar, niet hier. Beantwoorde vragen en afgeronde punten staan hier niet meer; wat besloten is, staat in de specificaties, het GIV-Gemeenten en de bijlage met omzettingstabellen.

## Vragen aan de product owner

De redacteur legt ze voor aan de product owner, per onderwerp. *PvE n* is eis n van het Programma van Eisen (Bijlage 1.2). Een antwoord gaat in de specificatie, niet in het vervangen document Registratie van organisaties 0.1 (besluit van de redacteur, 2026-12-03).

### Sectoren en referentiearchitecturen

- [ ] **Andere referentiearchitecturen.** Meerdere sectoren zijn in scope, de GEMMA eerst. Welke referentiearchitecturen volgen, en hoe kiest een aanbieder welke sectoren voor hem relevant zijn? PvE 2.

### Aanbod en gebruik

- [ ] **Contact met een ontbrekende aanbieder.** Wie benadert een aanbieder die niet in de catalogus staat om toe te treden (gemeenten, VNG of beide), en wat gebeurt er als zij niet reageert? PvE 10.
- [ ] **Diensten voor een koppeling die alleen in gebruik is.** Een koppeling heeft geen eigenaar; een aanbieder ziet een koppeling die niet aangeboden wordt, alleen als zij een applicatie van hem raakt (PvE 40, 84). Kan een andere dienstverlener voor zo'n koppeling een dienst vastleggen (PvE 16), en zo ja, hoe vindt hij haar? [Aanbod 16](specificaties/eisen/aanbod.md#16-diensten-bij-een-applicatie).
- [ ] **Zichtbaarheid na een voorgesteld gebruik van een koppeling.** Een betrokken aanbieder kan een afnemer het gebruik van een koppeling voorstellen, en ziet bij die afnemer het voorstel en of zij het bevestigde (besluit van de redacteur, 2026-12-12). Bevestigt de afnemer, dan weet de aanbieder dat zij ook de applicatie aan de andere kant of de intermediair gebruikt, ook als die van een andere aanbieder is; ook de weigering "de afnemer gebruikt de koppeling al" verraadt dat. PvE 84 wil dat aanbieders het applicatielandschap van een afnemer niet zien. Is dat aanvaardbaar, bijvoorbeeld omdat de afnemer met bevestigen instemt, of mag een aanbieder geen gebruik van een koppeling voorstellen? PvE 8, 40, 84. [Aanbod 8](specificaties/eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren).
- [ ] **Beoordelingen in scope?** PvE 18 en 46 (Wens) vragen ratings en testimonials. Zo ja: wat is een beoordeling (cijfer, sterren of tekst), wie ziet hem, kan de aanbieder reageren, is hij anoniem, en mag alleen een afnemer die de dienst gebruikt beoordelen?
- [ ] **Sterren.** Wat is "voortgang gemeenten (sterren)", en hoe verdient een gemeente een ster? PvE 20, 42.
- [ ] **Eis of wens, nu of later.** Een besluitnemer gaf contractinformatie het label *Buiten scope oplevering*, en de leverancier stelde voor er een wens van te maken. Blijft PvE 36 een eis, en moet de overeenkomst al in de eerste oplevering worden toegevoegd, of is zij voor later? Een afnemer legt een overeenkomst optioneel vast en kiest of zij haar deelt met andere afnemers (besluit van de redacteur, 2026-12-12). [Gebruik 36](specificaties/eisen/gebruik.md#36-contractinformatie).
- [ ] **Delen van overeenkomsten en documenten.** Wie bepaalt of een overeenkomst of document van een afnemer gedeeld wordt met andere gemeenten, samenwerkingen en VNG (aanbieders zien het nooit)? Suggestie: de functioneel beheerder stelt per documenttype en per overeenkomsttype in of het standaard gedeeld wordt, of dat de gebruik-beheerder het per overeenkomst of document kiest. PvE 32, 36, 37. [Gebruik 36](specificaties/eisen/gebruik.md#36-contractinformatie), [Gebruik 37](specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties).
- [ ] **Wat van een contactpersoon openbaar is.** Een contactpersoon is een gebruikersaccount, zonder eigen contactgegevens, en het e-mailadres van een account is de gebruikersnaam ([GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruikersaccount)). [Organisatie 70](specificaties/eisen/organisatie.md#70-contactpersonen-per-applicatie) en [API 104](specificaties/eisen/api.md#104-het-aanbod-lezen-via-een-publieke-api) maken de contactpersoon openbaar, en daarmee inlognamen; de publieke API levert hetzelfde als het scherm (besluit van de redacteur, 2026-12-13). Voorstel: bezoekers en de publieke API zien de naam van de contactpersoon en de algemene contactgegevens van de aanbieder; e-mailadres en telefoonnummer ziet alleen wie ingelogd is. Alternatieven: een contactformulier zonder getoond e-mailadres, of alles openbaar met het risico vastgelegd. PvE 3, 70, 104.
- [ ] **De BIV-referentie als startpunt.** Een referentiecomponent heeft een BIV-referentie uit de GEMMA, het startpunt voor de eigen BIV-classificatie van een gebruik ([GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiecomponent)); geen eis zegt hoe. Aanbeveling: bij het invullen ziet de gebruik-beheerder per aspect de hoogste referentiewaarde van de referentiecomponenten waarvoor het gebruik *wordt gebruikt*, met de reden, en kiest zelf; niets wordt vooraf ingevuld, zodat de classificatie een eigen inschatting blijft. Suggesties: de hoogste waarde vooraf invullen en laten aanpassen; een afwijking van de referentie laten toelichten; in [Gebruik 42](specificaties/eisen/gebruik.md#42-statistieken-over-het-eigen-applicatieoverzicht) tellen hoeveel gebruiken onder de referentie zijn geclassificeerd. PvE 37. [Gebruik 37](specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties).
- [ ] **Adviesdiensten gewenst?** Het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#adviesdienst) heeft nu een Adviesdienst: een dienst, zoals advies bij de keuze van software, die niet voor een softwareproduct of koppeling hoeft te worden aangeboden of afgenomen (besluit van de redacteur, 2026-12-12). Alle andere diensten horen bij een applicatie of koppeling (PvE 16, 17). Wil de product owner adviesdiensten in de catalogus, zodat ook adviesbureaus zonder eigen software aanbieder zijn? Zo nee, dan vervalt de specialisatie en is advies weer een diensttype. [Aanbod 16](specificaties/eisen/aanbod.md#16-diensten-bij-een-applicatie), [17](specificaties/eisen/aanbod.md#17-afgenomen-diensten-registreren).
- [ ] **Beginwaarden van de prijsvorm van een dienst.** De prijsvorm is verplicht (PvE 16), maar geen bron noemt waarden. Voorstel: vaste prijs, per uur, abonnement, op aanvraag, kosteloos.
- [ ] **BIV-niveau.** Het model kent laag, midden en hoog voor beschikbaarheid, integriteit en vertrouwelijkheid; geen bron bevestigt dat. Klopt dat, of gebruiken gemeenten een andere indeling (zoals de BBN-niveaus van de BIO)? De GEMMA geeft de BIV-referentie van een referentiecomponent als 1, 2 of 3; is dat laag, midden, hoog, en neemt de catalogus die schaal over? PvE 37.
- [ ] **Herkomst van de bedrijfsobjecten.** Komt de lijst bedrijfsobjecten (zoals Zaak, Natuurlijk persoon) met de GEMMA-release mee, zodat de import van PvE 73 haar bijwerkt, of komt ze uit het GGM, met een eigen beheer? PvE 21, 40, 45.

### Besloten API's

- [ ] **Termijn voor een nieuwe versie van de API-standaarden.** [API 86](specificaties/eisen/api.md#86-api-first-volgens-de-nl-api-strategie) laat de opdrachtnemer een nieuwe versie van de OpenAPI Specification of de REST-API Design Rules op de lijst van het Forum Standaardisatie doorvoeren "binnen een afgesproken termijn". Welke termijn, en waar staat die? Voorstel: in het contract met de opdrachtnemer, bijvoorbeeld twaalf maanden na plaatsing op de lijst. PvE 86.
- [ ] **Toegang voor een externe toepassing.** Een toepassing, zoals een CMDB van een gemeente, leest en registreert via de besloten API's. Wie geeft haar toegang, namens welke organisatie en met welke rechten, en hoe meldt zij zich aan, nu elk account met twee factoren inlogt (PvE 92)? Voorstel: de beheerder van een organisatie registreert de toepassing met één rol van die organisatie; aanmelden met OAuth 2.0 volgens het NL GOV Assurance profile, met een geheim dat verloopt en direct in te trekken is; elke aanroep wordt vastgelegd. Alternatieven: een persoonlijk token van een account, of toegang per toepassing via de functioneel beheerder. PvE 105, 106, 107.

### Beginschermen en teksten

- [ ] **Beginschermen per rol.** Voorlopig is er één dashboard voor iedereen. Komen er beginschermen per rol, en welke blokken zijn er? Voorstel: de functioneel beheerder stelt per rol een beginscherm samen uit een tekst en blokken uit een vaste set (werkvoorraad, nieuw opgevoerde applicaties, aflopende overeenkomsten, aanmeldingen). PvE 26 (Wens).

### Gebruikersvriendelijkheid (UX)

- [ ] **Wanneer een wizard.** Welke formulieren worden een wizard (een formulier in stappen), en vanaf welk criterium: een keuze die bepaalt wat er verder gevraagd wordt, meer objecten in één handeling, of een aantal velden? Kandidaten: organisatie aanmelden (PvE 63), applicatie registreren (PvE 2), applicaties toevoegen aan het applicatieoverzicht (PvE 35). NL DS vraagt eerst gebruikersonderzoek. [UX 88e](specificaties/eisen/ux.md#88e-patronen).
- [ ] **Beginwaarden van het samenwerkingtype.** De testbevinding ORG-B016 stelt een lijst voor: ICT (Shared Service Center), omgevingsdienst, ambtelijke fusie, sociaal domein, belastingsamenwerking, gemeenschappelijke regeling (meerdere domeinen), uitvoeringsorganisatie, archiefdienst, bedrijfsvoeringsorganisatie, centrumgemeenteregeling, DVO, gemeentelijke herindeling (gepland). Het informatiemodel heeft nu belastingsamenwerking, ICT-samenwerking en omgevingsdienst als beginlijst. Overnemen? [Informatiemodel](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#waardenlijsten-in-organisatie); [testbevindingen](bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md).

### Accounts

- [ ] **De laatste contactpersoon van een organisatie verwijdert zijn account.** Nu kan het account van de laatste contactpersoon van een organisatie pas weg als er een opvolger is, ook als hij het zelf verwijdert. Akkoord, of mag hij weg, staat de organisatie zonder contactpersoon en krijgt de functioneel beheerder een signaal? PvE 81. [Toegangsbeveiliging 81](specificaties/eisen/toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie).

## Te lezen door de redacteur

Pagina's die na de omzetting naar het GIV-Gemeenten (blok 5, 2026-12-11) nog door de redacteur gelezen worden.

- [ ] [Begrippen](specificaties/informatiemodel%20en%20begrippen/begrippen.md)
- [ ] [Organisatie](specificaties/eisen/organisatie.md)
- [ ] [Toegangsbeveiliging](specificaties/eisen/toegangsbeveiliging.md)
- [ ] [Aanbod](specificaties/eisen/aanbod.md)
- [ ] [Gebruik](specificaties/eisen/gebruik.md)
- [ ] [Referentiearchitectuur](specificaties/eisen/referentiearchitectuur.md)
- [ ] [API](specificaties/eisen/api.md)
- [ ] [Data-migratie](specificaties/data-migratie/data-migratie.md)
- [ ] [Proces Toegangsbeveiliging](specificaties/processen/toegangsbeveiliging-proces.svg)

## Testbevindingen verwerken

Bevindingen uit [testronde 1 van Organisatie](bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) die een criterium van [Organisatie 63](specificaties/eisen/organisatie.md#63-zelf-een-organisatie-aanmelden) raken en niet bij UX horen; voor een volgende ronde over Organisatie.

- [ ] **Deelname op het publieke formulier** (ORG-B001, B014). Verbergt het publieke formulier de keuze van de deelname (altijd aanbieder, zoals 63-A35), en kan een leverancier of community ook afnemer zijn?
- [ ] **Leden van een community** (ORG-B017 tegen 63-A33). Minstens één lid, of optioneel?
- [ ] **Status Concept** (ORG-B005). Het criterium bij 63-A4 noemt Concept nog, terwijl de registratiestatus geen Concept kent.
- [ ] **Inzage via een gedeelde link** (ORG-B010 tegen 63-A14). Mag de link naar een aanmelding Ter beoordeling werken voor wie haar krijgt?
- [ ] **Te verduidelijken criteria** (63-A27, A28, A29, A37, A38, A47). De testers vragen wat de deelnamekeuze is, hoe een intern ID en het scheiden van organisatie- en persoonsgegevens te testen zijn, welke beperking bedoeld is, en wat de verwijzing naar 64 betekent.

## Voor de beheerder van de GEMMA

- [ ] **Status voor alle concepten.** In de release van 2026-10-02 hebben alle 83 bedrijfsobjecten, 2 referentiecomponenten, 1 technologiecomponent en 1 buitengemeentelijke voorziening geen GEMMA status, en zijn alle technologiecomponenten *in ontwikkeling*. De catalogus toont alleen concepten *in gebruik* of *einde ondersteuning*; de GEMMA moet deze concepten een status geven, anders zijn het filter op bedrijfsobjecten en de classificatie van systeemsoftware leeg (besluit van de redacteur, 2026-12-13). [Referentiearchitectuur 74](specificaties/eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten).
- [ ] **Architectuurstatus.** Het GIV-Gemeenten neemt de GEMMA status van een concept over (in ontwikkeling, in gebruik, einde ondersteuning); de betekenis per waarde is afgeleid. Bevestigen bij de beheerder van de GEMMA. [GIV-Gemeenten, Architectuurstatus](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur).

## Vragen aan ArchiXL

ArchiXL is opdrachtnemer voor GEMMA Online.

- [ ] **Controles bij publieke formulieren.** Elk publiek formulier krijgt een spamfilter en extra controles zoals ArchiXL voor GEMMA Online maakte (besluit van de product owner, 2026-12-08). Het [aanvraagformulier van GEMMA Online](https://www.gemmaonline.nl/wiki/Speciaal:GebruikerAanvragen) toont alleen de bevestiging van het e-mailadres en de beoordeling door een beheerder. Welke spamfilter gebruikt het, en welke controles doet de server? Het antwoord wordt toetsbare criteria in [Niet-functioneel 92](specificaties/eisen/niet-functioneel.md#92-inloggen-met-twee-factoren). PvE 63, 82, 92.

## Doorgeschoven naar andere functiegebieden

Open vragen die bij een ander functiegebied of bij de IBD-wensen horen; ze worden daar opgepakt.

- [ ] **IBD-wensen: Verklaringen.** Het filter veronderstelt dat aanbieders verklaringen delen (PvE 53, functionaliteitgroep IBD-wensen); het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#document) heeft daarvoor het Document met een Documenttype.
- [ ] **IBD-wensen (overgeslagen): Rollen CISO en IBD-beheerder.** Het PvE noemt de CISO (PvE 50, 59, 92) en de IBD-beheerder (PvE 52, 56, 57, 60, 61), het Archi-model de CISO; besluit van de redacteur (2026-12-02): ze komen bij het uitwerken van de wensen. Dan vastleggen: hun rechten, of ze organisatiegebonden (CISO bij een afnemer) of voorzieningsbreed (IBD-beheerder) zijn, en wie ze toekent. Specificatie: 79.
- [ ] **IBD-wensen (overgeslagen): Privacygevoelig, Bedrijfskritisch, BBN-score.** Het GIV kent ze bij het voorzieninggebruik, de huidige catalogus niet; besluit van de redacteur (2026-12-03): ze komen bij het uitwerken van PvE 50 (de CISO classificeert de applicaties in het eigen overzicht), en dan in het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik) als attributen van Gebruik.
- [ ] **IBD-wensen (overgeslagen): Kwetsbaarheid.** Het GIV heeft een Kwetsbaarheid (op te halen uit een externe bron, zoals CVE); het GIV-Gemeenten niet, en zonder reden ([#96](bronduidingen/issues/96.md), Conflicten). Bij het uitwerken van PvE 59–61 vastleggen of zij terugkomt of een bewuste afwijking is. Specificatie: 93.
