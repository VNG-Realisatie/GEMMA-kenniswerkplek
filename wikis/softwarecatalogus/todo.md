# Todo

Wat nu niet in de wiki kan worden opgelost, omdat een bron moet worden bijgewerkt, de redacteur of de product owner moet beslissen, of een ander iets moet uitzoeken. Elk punt noemt de bron, de afwijking en waar de specificatie ernaar verwijst. Het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) is het model van de catalogus; het Archi-model is een bron en wordt niet meer bijgehouden ([Bronnen](docs/bronnen.md); besluit van de redacteur, 2026-12-10). Entiteiten, relaties, gegevens, waarden en kardinaliteiten staan daar, niet hier. Beantwoorde vragen en afgeronde punten staan hier niet meer; wat besloten is, staat in de specificaties, het GIV-Gemeenten en de bijlage met omzettingstabellen.

## Vragen aan de product owner

De redacteur legt ze per onderwerp voor. *PvE n* is eis n van het Programma van Eisen. Een antwoord gaat in de specificatie.

### Aanbod

- [ ] **Contact met een ontbrekende aanbieder.** Wie benadert een aanbieder die niet in de catalogus staat (gemeenten, VNG of beide), en wat als zij niet reageert? PvE 10.
- [ ] **Diensten bij een koppeling die alleen in gebruik is.** Kan een andere dienstverlener voor zo'n koppeling een dienst vastleggen, en hoe vindt hij haar? Een aanbieder ziet de koppeling alleen als zij een applicatie van hem raakt. PvE 16, 40, 84; [Aanbod 16](specificaties/eisen/aanbod.md#16-diensten-bij-een-applicatie).
- [ ] **Voorstel van gebruik van een koppeling.** Een aanbieder kan een afnemer het gebruik van een koppeling voorstellen en ziet of zij bevestigt. Daarmee weet hij welke andere applicatie of intermediair de afnemer gebruikt, terwijl PvE 84 het applicatielandschap van een afnemer afschermt. Aanvaardbaar, bijvoorbeeld omdat de afnemer instemt met bevestigen, of mag een aanbieder dit niet voorstellen? PvE 8, 40, 84; [Aanbod 8](specificaties/eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren).
- [ ] **Beoordelingen in scope?** PvE 18 en 46 (Wens) vragen ratings en testimonials. Zo ja: cijfer, sterren of tekst, wie ziet ze, mag de aanbieder reageren, anoniem, alleen door afnemers van de dienst?
- [ ] **Sterren.** Wat is "voortgang gemeenten (sterren)" en hoe verdient een gemeente een ster? PvE 20, 42.
- [ ] **Adviesdiensten gewenst?** Het GIV-Gemeenten heeft een [Adviesdienst](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#adviesdienst) die niet bij een applicatie of koppeling hoort, zodat ook adviesbureaus zonder software aanbieder zijn. Zo nee, dan is advies weer een diensttype. PvE 16, 17.
- [ ] **Beginwaarden van de prijsvorm.** Geen bron noemt waarden. Voorstel: vaste prijs, per uur, abonnement, op aanvraag, kosteloos. PvE 16.
- [ ] **Levenscyclus van een softwareversie.** De aanbodstatus is in ontwikkeling, beschikbaar, einde ondersteuning, teruggetrokken. Leveranciers kennen ook *End of Sale*: niet meer te koop, wel ondersteund. Voeg *niet meer leverbaar* toe vóór einde ondersteuning, en wat betekent *teruggetrokken* dan? Raakt Aanbod 2, filters, signalen en migratie. [Aanbodstatus](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#waardenlijsten-in-aanbod).

### Gebruik

- [ ] **Overeenkomst: eis of later?** Een besluitnemer noemde contractinformatie *Buiten scope oplevering*; de leverancier stelde een wens voor. Blijft PvE 36 een eis, in de eerste oplevering? [Gebruik 36](specificaties/eisen/gebruik.md#36-contractinformatie).
- [ ] **Delen van overeenkomsten en documenten.** Wie bepaalt of een overeenkomst of document van een afnemer gedeeld wordt met andere gemeenten, samenwerkingen en VNG (aanbieders zien het nooit)? Suggestie: de functioneel beheerder stelt dit per documenttype en overeenkomsttype in; of de gebruik-beheerder kiest per document. PvE 32, 36, 37.
- [ ] **BIV-referentie als startpunt.** Een referentiecomponent heeft een BIV-referentie uit de GEMMA; geen eis zegt hoe die de BIV-classificatie van een gebruik helpt. Aanbeveling: de gebruik-beheerder ziet per aspect de hoogste referentiewaarde met de reden, en kiest zelf; niets wordt vooraf ingevuld. PvE 37; [Gebruik 37](specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties).
- [ ] **BIV-niveau.** Het model kent laag, midden en hoog; geen bron bevestigt dat. Klopt dat, of gebruiken gemeenten een andere indeling (BBN-niveaus van de BIO)? Is de GEMMA-schaal 1, 2, 3 gelijk aan laag, midden, hoog? PvE 37.
- [ ] **Kosten van een overeenkomst: met of zonder btw.** Zijn Eenmalige en Jaarlijkse kosten inclusief of exclusief btw? [Gebruik 36](specificaties/eisen/gebruik.md#36-contractinformatie).

### Organisatie

- [ ] **Wat van een contactpersoon openbaar is.** Een contactpersoon is een gebruikersaccount en het e-mailadres is de inlognaam; de publieke API en het scherm maken hem openbaar. Voorstel: bezoekers zien de naam en de algemene contactgegevens van de aanbieder; e-mailadres en telefoonnummer alleen wie ingelogd is. Alternatieven: een contactformulier, of alles openbaar. PvE 70, 104; [Organisatie 70](specificaties/eisen/organisatie.md#70-contactpersonen-per-applicatie).
- [ ] **Beginwaarden van het samenwerkingtype.** De [testbevinding ORG-B016](bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) stelt twaalf waarden voor (onder andere omgevingsdienst, ambtelijke fusie, gemeenschappelijke regeling). Het model heeft belastingsamenwerking, ICT-samenwerking en omgevingsdienst. Overnemen?

### Toegangsbeveiliging

- [ ] **De laatste contactpersoon verwijdert zijn account.** Nu kan dat alleen met een opvolger. Akkoord, of mag hij weg, waarna de functioneel beheerder een signaal krijgt? PvE 81; [Toegangsbeveiliging 81](specificaties/eisen/toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie).

### Beheren content en configuratie

- [ ] **Beginschermen per rol.** Er is één dashboard voor iedereen. Komen er beginschermen per rol? Voorstel: de functioneel beheerder stelt ze samen uit een tekst en vaste blokken (werkvoorraad, nieuwe applicaties, aflopende overeenkomsten, aanmeldingen). PvE 26 (Wens).

### Referentiearchitectuur

- [ ] **Andere referentiearchitecturen.** Welke volgen na de GEMMA, en hoe kiest een aanbieder zijn sectoren? PvE 2.
- [ ] **Herkomst van de bedrijfsobjecten.** Komt de lijst (zoals Zaak, Natuurlijk persoon) met de GEMMA-release mee, of uit het GGM met eigen beheer? PvE 21, 40, 45, 73.

### API

- [ ] **Termijn voor een nieuwe versie van de API-standaarden.** [API 86](specificaties/eisen/api.md#86-api-first-volgens-de-nl-api-strategie) noemt "een afgesproken termijn". Welke, en waar staat die? Voorstel: in het contract, bijvoorbeeld twaalf maanden na plaatsing op de lijst van het Forum Standaardisatie. PvE 86.
- [ ] **Toegang voor een externe toepassing.** Wie geeft een toepassing zoals een CMDB toegang tot de besloten API's, namens welke organisatie, met welke rechten, en hoe meldt zij zich aan (PvE 92: twee factoren)? Voorstel: de beheerder van de organisatie registreert haar met één rol; OAuth 2.0 volgens het NL GOV Assurance profile met een intrekbaar geheim; elke aanroep wordt vastgelegd. Alternatieven: een persoonlijk token, of toegang via de functioneel beheerder. PvE 105, 106, 107.

### UX

- [ ] **Wanneer een wizard.** Welke formulieren worden een wizard, en vanaf welk criterium? Kandidaten: organisatie aanmelden (PvE 63), applicatie registreren (PvE 2), applicaties toevoegen aan het overzicht (PvE 35). [Formulieren en invoer](specificaties/eisen/ux-formulier-richtlijnen.md#enkel-formulier-of-wizard).
- [ ] **Taken en drempel van de gebruikerstest.** UX 88 vraagt minstens vijf gebruikers per groep, taken zonder uitleg vooraf, en gehaald als de meesten elke taak zelf afronden. Welke taken per groep, en wanneer is "de meesten" gehaald? [UX 88](specificaties/eisen/ux.md#88-intuïtief-en-eenvoudig-te-gebruiken).
- [ ] **Kleuren voor de donkere weergave.** De VNG-huisstijl heeft ze niet. Staan ze in de huisstijldocumenten van de leverancier, of stelt VNG ze vast? [Vormgeving en componenten](specificaties/eisen/ux-vormgeving.md#huisstijl-en-weergave).
- [ ] **Logo: bestandssoorten en grootte.** Welke bestandssoorten (PNG, JPG, ook SVG?) en welke maximale grootte? [Formulieren en invoer](specificaties/eisen/ux-formulier-richtlijnen.md#invoervelden).

## Testbevindingen verwerken

Bevindingen uit [testronde 1 van Organisatie](bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) die een criterium van [Organisatie 63](specificaties/eisen/organisatie.md#63-zelf-een-organisatie-aanmelden) raken en niet bij UX horen; voor een volgende ronde over Organisatie.

- [ ] **Deelname op het publieke formulier** (ORG-B001, B014). Verbergt het publieke formulier de keuze van de deelname (altijd aanbieder, zoals 63-A35), en kan een leverancier of community ook afnemer zijn?
- [ ] **Leden van een community** (ORG-B017 tegen 63-A33). Minstens één lid, of optioneel?
- [ ] **Status Concept** (ORG-B005). Het criterium bij 63-A4 noemt Concept nog, terwijl de registratiestatus geen Concept kent.
- [ ] **Inzage via een gedeelde link** (ORG-B010 tegen 63-A14). Mag de link naar een aanmelding Ter beoordeling werken voor wie haar krijgt?
- [ ] **Te verduidelijken criteria** (63-A27, A28, A29, A37, A38, A47). De testers vragen wat de deelnamekeuze is, hoe een intern ID en het scheiden van organisatie- en persoonsgegevens te testen zijn, welke beperking bedoeld is, en wat de verwijzing naar 64 betekent.

## Voor de beheerder van de GEMMA

- [ ] **Status voor alle concepten.** In de release van 2026-10-02 hebben alle 83 bedrijfsobjecten, 2 referentiecomponenten, 1 technologiecomponent en 1 buitengemeentelijke voorziening geen GEMMA status, en zijn alle technologiecomponenten *in ontwikkeling*. De catalogus toont alleen concepten *in gebruik* of *einde ondersteuning*; de GEMMA moet deze concepten een status geven, anders zijn het filter op bedrijfsobjecten en de classificatie van systeemsoftware leeg (besluit van de redacteur, 2026-12-13). [Referentiearchitectuur 74](specificaties/eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten).
- [ ] **Architectuurstatus.** Het GIV-Gemeenten neemt de GEMMA status van een concept over (in ontwikkeling, in gebruik, einde ondersteuning); de betekenis per waarde is afgeleid. Bevestigen bij de beheerder van de GEMMA.
- [ ] **Statuswaarden in de termen van standaardbeheer.** De GEMMA gebruikt bij een standaardversie (Status, in de catalogus Beheerstatus) en bij een concept (GEMMA status, in de catalogus Architectuurstatus) dezelfde waarden als bij het aanbod van software: in ontwikkeling, in gebruik, einde ondersteuning, teruggetrokken. *In gebruik* betekent daar *vastgesteld*, maar in de catalogus betekent het dat een gemeente iets gebruikt (de gebruiksstatus van een afnemer, de koppelingstatus); naast elkaar op één scherm, zoals een applicatie met haar standaarden, leest een gebruiker het verkeerd. Verzoek: gebruik de termen van het standaardbeheer bij de overheid: **in ontwikkeling, vastgesteld, verouderd, teruggetrokken** voor een standaardversie, en **in ontwikkeling, vastgesteld, verouderd** voor een concept. Bron: de documentstatussen van Logius (NL-ReSpec: werkversie, consultatieversie, versie ter vaststelling, vastgestelde versie; volgens een [momentopname van MinBZK](https://github.com/MinBZK/LegitiMaat/blob/main/snapshot.html) ook verouderde versie en teruggetrokken versie; [API Standaarden beheermodel](https://logius-standaarden.github.io/API-Standaarden-Beheermodel/)); [BOMOS](https://www.forumstandaardisatie.nl/sites/default/files/BFS/4-basisinformatie/publicaties/Publicatie-BOMOS-2i.pdf) van Forum Standaardisatie, dat de levenscyclus van een (versie van een) standaard eindigt met uitfasering volgens een bekendgemaakt tijdpad. Verplicht en aanbevolen ([lijststatussen van Forum Standaardisatie](https://www.forumstandaardisatie.nl/standaarden-in-behandeling)) staan in de catalogus al apart, bij *vraagt* tussen referentiecomponent en standaard. Tot de GEMMA besluit, neemt de catalogus haar waarden over (besluit van de redacteur, 2026-12-13). [GIV-Gemeenten, Beheerstatus en Architectuurstatus](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#waardenlijsten-in-referentiearchitectuur). [GIV-Gemeenten, Architectuurstatus](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur).

## Vragen aan ArchiXL

ArchiXL is opdrachtnemer voor GEMMA Online.

- [ ] **Controles bij publieke formulieren.** Elk publiek formulier krijgt een spamfilter en extra controles zoals ArchiXL voor GEMMA Online maakte (besluit van de product owner, 2026-12-08). Het [aanvraagformulier van GEMMA Online](https://www.gemmaonline.nl/wiki/Speciaal:GebruikerAanvragen) toont alleen de bevestiging van het e-mailadres en de beoordeling door een beheerder. Welke spamfilter gebruikt het, en welke controles doet de server? Het antwoord wordt toetsbare criteria in [Niet-functioneel 92](specificaties/eisen/niet-functioneel.md#92-inloggen-met-twee-factoren). PvE 63, 82, 92.

## Doorgeschoven naar andere functiegebieden

Open vragen die bij een ander functiegebied of bij de IBD-wensen horen; ze worden daar opgepakt.

- [ ] **IBD-wensen: Verklaringen.** Het filter veronderstelt dat aanbieders verklaringen delen (PvE 53, functionaliteitgroep IBD-wensen); het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#document) heeft daarvoor het Document met een Documenttype.
- [ ] **IBD-wensen (overgeslagen): Rollen CISO en IBD-beheerder.** Het PvE noemt de CISO (PvE 50, 59, 92) en de IBD-beheerder (PvE 52, 56, 57, 60, 61), het Archi-model de CISO; besluit van de redacteur (2026-12-02): ze komen bij het uitwerken van de wensen. Dan vastleggen: hun rechten, of ze organisatiegebonden (CISO bij een afnemer) of voorzieningsbreed (IBD-beheerder) zijn, en wie ze toekent. Specificatie: 79.
- [ ] **IBD-wensen (overgeslagen): Privacygevoelig, Bedrijfskritisch, BBN-score.** Het GIV kent ze bij het voorzieninggebruik, de huidige catalogus niet; besluit van de redacteur (2026-12-03): ze komen bij het uitwerken van PvE 50 (de CISO classificeert de applicaties in het eigen overzicht), en dan in het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik) als attributen van Gebruik.
- [ ] **IBD-wensen (overgeslagen): Kwetsbaarheid.** Het GIV heeft een Kwetsbaarheid (op te halen uit een externe bron, zoals CVE); het GIV-Gemeenten niet, en zonder reden ([#96](bronduidingen/issues/96.md), Conflicten). Bij het uitwerken van PvE 59–61 vastleggen of zij terugkomt of een bewuste afwijking is. Specificatie: 93.
