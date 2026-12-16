# Todo

Wat nu niet in de wiki kan worden opgelost, omdat een bron moet worden bijgewerkt, de redacteur of de product owner moet beslissen, of een ander iets moet uitzoeken. Elk punt noemt de bron, de afwijking en waar de specificatie ernaar verwijst. Het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) is het model van de catalogus; het Archi-model is een bron en wordt niet meer bijgehouden ([Bronnen](docs/bronnen.md); besluit van de redacteur, 2026-12-10). Entiteiten, relaties, gegevens, waarden en kardinaliteiten staan daar, niet hier. Beantwoorde vragen en afgeronde punten staan hier niet meer; wat besloten is, staat in de specificaties, het GIV-Gemeenten en de bijlage met omzettingstabellen.

## Vragen aan de product owner

De redacteur legt ze per onderwerp voor. *PvE n* is eis n van het Programma van Eisen. Een antwoord gaat in de specificatie.

### Wensen

- [ ] **Wensen die als eis behandeld moeten worden.** Een aantal wensen is zo verweven met eisen en het GIV-Gemeenten dat eruit halen gaten achterlaat. Aanbod 16 (diensten bij een applicatie) is de enige manier om een dienst te registreren, terwijl PvE 68, 71 en API 105 en 106 (Eis) diensten vragen. Niet-functioneel 90 (logging) draagt de logging van een afwijzing (Organisatie 64) en van rechten (Toegangsbeveiliging 78). Aanbod 14 en 15 (hosting) staan in het GIV-Gemeenten (R12, R13), en Gebruik 31 en Data-migratie 30 steunen op 15. Advies: 16, 90, en 14 en 15 samen, als eis behandelen; de andere wensen kunnen los. Per pakket staat het advies in de tabel *PvE-eisen en wensen* van het voorstel, zoals in [Organisatie](werkwijze/indikken/organisatie.md#pve-eisen-en-wensen).

### Organisatie

- [ ] **Een aanmelding samenvoegen met een bestaande organisatie.** Dat werkt zoals het samenvoegen van organisaties, waarbij de accounts meegaan. Maar een aanmelder heeft vóór het activeren nog geen account. Krijgt hij na het samenvoegen toegang tot de bestaande organisatie, en met welke rol? Suggestie: geen automatische toegang; hij krijgt bericht dat zijn organisatie al bestaat en vraagt toegang aan bij haar beheerder. PvE 64, 65, 80; [Organisatie 64](specificaties/eisen/organisatie.md#64-aanmeldingen-beoordelen-en-activeren).
- [ ] **Herindeling: vooraf overnemen of samenvoegen.** VNG voert de nieuwe gemeente vóór de ingangsdatum op. Vinken de oude gemeenten vooraf aan welk gebruik, met documenten en andere relaties, overgaat, waarna VNG hen na de ingangsdatum verwijdert (A)? Of voegt de catalogus op de ingangsdatum samen, waarbij alles meegaat en dubbel gebruik vervalt (B)? Advies: A, met een controle op wat niet is overgenomen. PvE 65, 66; [uitwerking](testbevindingen/organisatie-testronde-1-feedback.md#hoe-gaat-het-gebruik-bij-een-herindeling-over-naar-de-nieuwe-gemeente).

### Gebruik

- [ ] **Overeenkomst: eis of later?** Een besluitnemer noemde contractinformatie *Buiten scope oplevering*; de leverancier stelde een wens voor. Blijft PvE 36 een eis, in de eerste oplevering? [Gebruik 36](specificaties/eisen/gebruik.md#36-contractinformatie).
- [ ] **Delen van overeenkomsten en documenten.** Wie bepaalt of een overeenkomst of document van een afnemer gedeeld wordt met andere gemeenten, samenwerkingen en VNG (aanbieders zien het nooit)? Suggestie: de functioneel beheerder stelt dit per documenttype en overeenkomsttype in; of de gebruik-beheerder kiest per document. PvE 32, 36, 37.
- [ ] **BIV-referentie als startpunt.** Een referentiecomponent heeft een BIV-referentie uit de GEMMA; geen eis zegt hoe die de BIV-classificatie van een gebruik helpt. Aanbeveling: de gebruik-beheerder ziet per aspect de hoogste referentiewaarde met de reden, en kiest zelf; niets wordt vooraf ingevuld. PvE 37; [Gebruik 37](specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties).
- [ ] **BIV-niveau.** Het model kent laag, midden en hoog; geen bron bevestigt dat. Klopt dat, of gebruiken gemeenten een andere indeling (BBN-niveaus van de BIO)? Is de GEMMA-schaal 1, 2, 3 gelijk aan laag, midden, hoog? PvE 37.
- [ ] **Kosten van een overeenkomst: met of zonder btw.** Zijn Eenmalige en Jaarlijkse kosten inclusief of exclusief btw? [Gebruik 36](specificaties/eisen/gebruik.md#36-contractinformatie).

### Beheren content en configuratie

- [ ] **Beginschermen per rol.** Er is één dashboard voor iedereen. Komen er beginschermen per rol? Voorstel: de functioneel beheerder stelt ze samen uit een tekst en vaste blokken (werkvoorraad, nieuwe applicaties, aflopende overeenkomsten, aanmeldingen). PvE 26 (Wens).

### Referentiearchitectuur

- [ ] **Andere referentiearchitecturen.** Welke volgen na de GEMMA, en hoe kiest een aanbieder zijn sectoren? PvE 2.
- [ ] **Herkomst van de bedrijfsobjecten.** Komt de lijst (zoals Zaak, Natuurlijk persoon) met de GEMMA-release mee, of uit het GGM met eigen beheer? PvE 21, 40, 45, 73.

### Data-migratie

- [ ] **Impact van het vervallen van *in ontwikkeling*.** Besloten is dat gebruikte versies meegaan als ondersteund en ongebruikte niet meegaan. Uit te werken: hoeveel het er zijn, of een applicatie zonder overgebleven versies vervalt als er een koppeling naar verwijst, of gepland en uitgefaseerd gebruik meetelt, wat er met referentiecomponenten, standaarden en testrapporten gebeurt, en of de leverancier bericht krijgt. PvE 30; [Data-migratie 30](specificaties/data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren).

### API

- [ ] **Termijn voor een nieuwe versie van de API-standaarden.** [API 86](specificaties/eisen/api.md#86-api-first-volgens-de-nl-api-strategie) noemt "een afgesproken termijn". Welke, en waar staat die? Voorstel: in het contract, bijvoorbeeld twaalf maanden na plaatsing op de lijst van het Forum Standaardisatie. PvE 86.
- [ ] **Toegang voor een externe toepassing.** Wie geeft een toepassing zoals een CMDB toegang tot de besloten API's, namens welke organisatie, met welke rechten, en hoe meldt zij zich aan (PvE 92: twee factoren)? Voorstel: de beheerder van de organisatie registreert haar met één rol; OAuth 2.0 volgens het NL GOV Assurance profile met een intrekbaar geheim; elke aanroep wordt vastgelegd. Alternatieven: een persoonlijk token, of toegang via de functioneel beheerder. PvE 105, 106, 107.

### UX

- [ ] **Wanneer een wizard.** Welke formulieren worden een wizard, en vanaf welk criterium? Kandidaten: organisatie aanmelden (PvE 63), applicatie registreren (PvE 2), applicaties toevoegen aan het overzicht (PvE 35). [Formulieren en invoer](specificaties/eisen/ux-formulier-richtlijnen.md#enkel-formulier-of-wizard).
- [ ] **Taken en drempel van de gebruikerstest.** UX 88 vraagt minstens vijf gebruikers per groep, taken zonder uitleg vooraf, en gehaald als de meesten elke taak zelf afronden. Welke taken per groep, en wanneer is "de meesten" gehaald? [UX 88](specificaties/eisen/ux.md#88-intuïtief-en-eenvoudig-te-gebruiken).
- [ ] **Kleuren voor de donkere weergave.** De VNG-huisstijl heeft ze niet. Staan ze in de huisstijldocumenten van de leverancier, of stelt VNG ze vast? [Vormgeving en componenten](specificaties/eisen/ux-vormgeving.md#huisstijl-en-weergave).
- [ ] **Logo: bestandssoorten en grootte.** Welke bestandssoorten (PNG, JPG, ook SVG?) en welke maximale grootte? [Formulieren en invoer](specificaties/eisen/ux-formulier-richtlijnen.md#invoervelden).

## Voor de tester

- [ ] **Elke testronde in een eigen map.** Het testgereedschap zet een export los in `testbevindingen/`; dan geven de controles fouten. Zet de export ongewijzigd in `testbevindingen/<functiegebied>-testronde-<n>-<datum>/`, met een `manifest.json` ([Bronnen](docs/bronnen.md)).
- [ ] **Afbeeldingen meeleveren.** De [exports van 2026-12-14](testbevindingen/organisatie-testronde-1-2026-12-14/manifest.json) noemen een map `images/` die niet in de repository staat. Lever die map alsnog aan, en bij een volgende ronde meteen mee.

## Voor de beheerder van de GEMMA

- [ ] **Status voor alle concepten.** In de release van 2026-10-02 hebben alle 83 bedrijfsobjecten, 2 referentiecomponenten, 1 technologiecomponent en 1 buitengemeentelijke voorziening geen GEMMA status, en zijn alle technologiecomponenten *in ontwikkeling*. De catalogus toont alleen concepten *in gebruik* of *einde ondersteuning*; de GEMMA moet deze concepten een status geven, anders zijn het filter op bedrijfsobjecten en de classificatie van systeemsoftware leeg, en kan een afnemer geen gebruik van systeemsoftware registreren (R11) (besluit van de redacteur, 2026-12-13). [Referentiearchitectuur 74](specificaties/eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten).
- [ ] **View met technologiecomponenten.** Geen enkele Softwarecatalogus-view in de release van 2026-10-02 bevat technologiecomponenten, dus systeemsoftware heeft geen plek op een view en in de views van de export. Verzoek: geef de view *Technologiecomponenten en -services*, die al een korte titel heeft (*Technologiecomponentenlandschap*), de waarde `Publiceren=Softwarecatalogus en GEMMA Online en redactie`. [Referentiearchitectuur 77](specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view).
- [ ] **View met intermediairs.** Welke referentiecomponenten en technologiecomponenten intermediair kunnen zijn, staat op de view *Definitie intermediaircomponenten* in het Archi-werkbestand van 2026-12-03, maar niet in de release van 2026-10-02. Verzoek: neem de view op in de volgende release, anders kan de catalogus de keuzelijst voor de intermediair van een koppeling er niet uit afleiden. [Gebruik 40](specificaties/eisen/gebruik.md#40-koppelingen-registreren).
- [ ] **Architectuurstatus.** Het GIV-Gemeenten neemt de GEMMA status van een concept over (in ontwikkeling, in gebruik, einde ondersteuning); de betekenis per waarde is afgeleid. Bevestigen bij de beheerder van de GEMMA.
- [ ] **Statuswaarden in de termen van standaardbeheer.** De GEMMA gebruikt bij een standaardversie (Status, in de catalogus Beheerstatus) en bij een concept (GEMMA status, in de catalogus Architectuurstatus) dezelfde waarden als bij het aanbod van software: in ontwikkeling, in gebruik, einde ondersteuning, teruggetrokken. *In gebruik* betekent daar *vastgesteld*, maar in de catalogus betekent het dat een gemeente iets gebruikt (de gebruiksstatus van een afnemer, de koppelingstatus); naast elkaar op één scherm, zoals een applicatie met haar standaarden, leest een gebruiker het verkeerd. Verzoek: gebruik de termen van het standaardbeheer bij de overheid: **in ontwikkeling, vastgesteld, verouderd, teruggetrokken** voor een standaardversie, en **in ontwikkeling, vastgesteld, verouderd** voor een concept. Bron: de documentstatussen van Logius (NL-ReSpec: werkversie, consultatieversie, versie ter vaststelling, vastgestelde versie; volgens een [momentopname van MinBZK](https://github.com/MinBZK/LegitiMaat/blob/main/snapshot.html) ook verouderde versie en teruggetrokken versie; [API Standaarden beheermodel](https://logius-standaarden.github.io/API-Standaarden-Beheermodel/)); [BOMOS](https://www.forumstandaardisatie.nl/sites/default/files/BFS/4-basisinformatie/publicaties/Publicatie-BOMOS-2i.pdf) van Forum Standaardisatie, dat de levenscyclus van een (versie van een) standaard eindigt met uitfasering volgens een bekendgemaakt tijdpad. Verplicht en aanbevolen ([lijststatussen van Forum Standaardisatie](https://www.forumstandaardisatie.nl/standaarden-in-behandeling)) staan in de catalogus al apart, bij *vraagt* tussen referentiecomponent en standaard. Tot de GEMMA besluit, neemt de catalogus haar waarden over (besluit van de redacteur, 2026-12-13). [GIV-Gemeenten, Beheerstatus en Architectuurstatus](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#waardenlijsten-in-referentiearchitectuur). [GIV-Gemeenten, Architectuurstatus](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur).

## Vragen aan ArchiXL

ArchiXL is opdrachtnemer voor GEMMA Online.

- [ ] **Controles bij publieke formulieren.** Elk publiek formulier krijgt een spamfilter en extra controles zoals ArchiXL voor GEMMA Online maakte (besluit van de product owner, 2026-12-08). Het [aanvraagformulier van GEMMA Online](https://www.gemmaonline.nl/wiki/Speciaal:GebruikerAanvragen) toont alleen de bevestiging van het e-mailadres en de beoordeling door een beheerder. Welke spamfilter gebruikt het, en welke controles doet de server? Het antwoord wordt toetsbare criteria in [Niet-functioneel 92](specificaties/eisen/niet-functioneel.md#92-inloggen-met-twee-factoren). PvE 63, 82, 92.

## Doorgeschoven naar andere functiegebieden

Open vragen die bij een ander functiegebied of bij de IBD-wensen horen; ze worden daar opgepakt.

- [ ] **Beoordelingen (wens).** Ratings en testimonials (PvE 18, 46) worden na de eerste oplevering uitgewerkt (besluit van de product owner, 2026-12-15): cijfer, sterren of tekst, wie ze ziet, of de aanbieder mag reageren, anoniem of niet, en of alleen afnemers ze geven. [Aanbod 18](specificaties/eisen/aanbod.md#18-dienstverleners-beoordelen).
- [ ] **IBD-wensen: Verklaringen.** Het filter veronderstelt dat aanbieders verklaringen delen (PvE 53, functionaliteitgroep IBD-wensen); het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#document) heeft daarvoor het Document met een Documenttype.
- [ ] **IBD-wensen (overgeslagen): Rollen CISO en IBD-beheerder.** Het PvE noemt de CISO (PvE 50, 59, 92) en de IBD-beheerder (PvE 52, 56, 57, 60, 61), het Archi-model de CISO; besluit van de redacteur (2026-12-02): ze komen bij het uitwerken van de wensen. Dan vastleggen: hun rechten, of ze organisatiegebonden (CISO bij een afnemer) of voorzieningsbreed (IBD-beheerder) zijn, en wie ze toekent. Specificatie: 79.
- [ ] **IBD-wensen (overgeslagen): Privacygevoelig, Bedrijfskritisch, BBN-score.** Het GIV kent ze bij het voorzieninggebruik, de huidige catalogus niet; besluit van de redacteur (2026-12-03): ze komen bij het uitwerken van PvE 50 (de CISO classificeert de applicaties in het eigen overzicht), en dan in het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik) als attributen van Gebruik.
- [ ] **IBD-wensen (overgeslagen): Kwetsbaarheid.** Het GIV heeft een Kwetsbaarheid (op te halen uit een externe bron, zoals CVE); het GIV-Gemeenten niet, en zonder reden ([#96](bronduidingen/issues/96.md), Conflicten). Bij het uitwerken van PvE 59–61 vastleggen of zij terugkomt of een bewuste afwijking is. Specificatie: 93.
