# Todo

Wat nu niet in de wiki kan worden opgelost, omdat een bron moet worden bijgewerkt, de redacteur of de product owner moet beslissen, of een ander iets moet uitzoeken. Elk punt noemt de bron, de afwijking en waar de specificatie ernaar verwijst. Het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) is het model van de catalogus; het Archi-model is een bron en wordt niet meer bijgehouden ([Bronnen](docs/bronnen.md); besluit van de redacteur, 2026-12-10). Entiteiten, relaties, gegevens, waarden en kardinaliteiten staan daar, niet hier. Beantwoorde vragen en afgeronde punten staan hier niet meer; wat besloten is, staat in de specificaties, het GIV-Gemeenten en de bijlage met omzettingstabellen.

## Vragen aan de product owner

De redacteur legt ze per onderwerp voor. *PvE n* is eis n van het Programma van Eisen. Een antwoord gaat in de specificatie.

### Gebruik

- [ ] **Uitstel van de contracten bevestigen.** De verwerkersovereenkomst en de dienstverleningsovereenkomst komen in de eerste oplevering (besluit van de redacteur, 2026-12-17). Uitgesteld zijn de soorten Gebruiksrecht en Abonnement, de kosten en de verlengingsopties, die PvE 36 (Eis) wel vraagt. De product owner legt het uitstel voor aan de opdrachtgever. [Gebruik 36](specificaties/eisen/gebruik.md#36-contractinformatie).
- [ ] **Kosten van een overeenkomst: met of zonder btw.** Zijn Eenmalige en Jaarlijkse kosten inclusief of exclusief btw? Pas nodig als de contracten komen. [Gebruik 36](specificaties/eisen/gebruik.md#36-contractinformatie).

### Beheren content en configuratie

- [ ] **Widgets op het dashboard.** Aanbieders en afnemers krijgen een dashboard met widgets die passen bij hun taken (besluit van de product owner, 2026-12-17). Welke? PvE 26 (Wens); [Beheren content en configuratie 26](specificaties/eisen/beheren-content-en-configuratie.md#26-beginschermen-per-rol).
  - A, taken: voor beide de werkvoorraad en de gegevens die zij moeten aanvullen.
  - B, taken en overzicht (advies): A, met voor de aanbieder zijn aanbod in aantallen en het aantal afnemers per applicatie, en voor de afnemer haar applicatieoverzicht in aantallen per status en de software waarvan de levering of ondersteuning eindigt.
  - C, ook de markt: B, met voor de aanbieder de gevraagde standaarden die zijn aanbod mist, en voor de afnemer nieuwe applicaties en wat vergelijkbare gemeenten gebruiken.
  - Raadplegers: dezelfde widgets zonder werkvoorraad en aan te vullen gegevens (advies), of geen widgets, zoals nu.

### Data-migratie

- [ ] **Impact van het vervallen van *in ontwikkeling*.** Besloten is dat gebruikte versies meegaan als ondersteund en ongebruikte niet meegaan. Uit te werken: hoeveel het er zijn, of een applicatie zonder overgebleven versies vervalt als er een koppeling naar verwijst, of gepland en uitgefaseerd gebruik meetelt, wat er met referentiecomponenten, standaarden en testrapporten gebeurt, en of de leverancier bericht krijgt. De besloten afspraak blijft staan; dit is nodig vóór de migratie. Eerst telt de proefmigratie de versies en applicaties, daarna volgt de keuze per punt. PvE 30; [Data-migratie 30](specificaties/data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren).

### UX

- [ ] **Wanneer een wizard.** Welke formulieren worden een wizard, en vanaf welk criterium? Gaat mee in het UX/UI-onderzoek (product owner, 2026-12-17). [Formulieren en invoer](specificaties/eisen/ux-formulier-richtlijnen.md#enkel-formulier-of-wizard).
  - Voorbeeld 1, organisatie aanmelden (PvE 63): je organisatie, contactpersoon, controleren en versturen. Iemand doet dit één keer en kent de catalogus niet: geschikt.
  - Voorbeeld 2, applicatie registreren (PvE 2): soort en naam, referentiecomponenten, standaarden, hosting, controleren. Veel invoer, en latere vragen hangen af van eerdere antwoorden: geschikt.
  - Voorbeeld 3, applicaties toevoegen aan het overzicht (PvE 35): applicatie, status en waarvoor gebruikt. Kort, en een beheerder doet het vaak achter elkaar: beter één formulier.
  - A (advies): een wizard als de taak zeldzaam is, of als latere vragen afhangen van eerdere antwoorden; dus 1 en 2, niet 3.
  - B: alle drie een wizard.
  - C: pas kiezen na het UX/UI-onderzoek.
- [ ] **Kerntaken van de gebruikerstest.** De drempel is besloten: per groep en per taak slaagt minstens 80%. VNG werkt nog de kerntaken uit voor aanbieders, afnemers en bezoekers. [UX 88](specificaties/eisen/ux.md#88-intuïtief-en-eenvoudig-te-gebruiken).
- [ ] **Kleuren voor de donkere weergave.** De VNG-huisstijl heeft ze niet. Staan ze in de huisstijldocumenten van de leverancier, of stelt VNG ze vast? Gaat mee in het UX/UI-onderzoek (product owner, 2026-12-17). [Vormgeving en componenten](specificaties/eisen/ux-vormgeving.md#huisstijl-en-weergave).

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

ArchiXL is de bouwer van de vernieuwing en opdrachtnemer voor GEMMA Online.

- [ ] **Controles bij publieke formulieren.** Elk publiek formulier krijgt een spamfilter en extra controles zoals ArchiXL voor GEMMA Online maakte (besluit van de product owner, 2026-12-08). Het [aanvraagformulier van GEMMA Online](https://www.gemmaonline.nl/wiki/Speciaal:GebruikerAanvragen) toont alleen de bevestiging van het e-mailadres en de beoordeling door een beheerder. Welke spamfilter gebruikt het, en welke controles doet de server? Het antwoord wordt toetsbare criteria in [Niet-functioneel 92](specificaties/eisen/niet-functioneel.md#92-inloggen-met-twee-factoren). PvE 63, 82, 92.
- [ ] **Wensen die als eis behandeld moeten worden.** Een aantal wensen is zo verweven met eisen en het GIV-Gemeenten dat eruit halen gaten achterlaat. Aanbod 16 (diensten bij een applicatie) is de enige manier om een dienst te registreren, terwijl PvE 68, 71 en API 105 en 106 (Eis) diensten vragen. Niet-functioneel 90 (logging) draagt de logging van een afwijzing (Organisatie 64) en van rechten (Toegangsbeveiliging 78). Aanbod 14 en 15 (hosting) staan in het GIV-Gemeenten (R12, R13), en Gebruik 31 en Data-migratie 30 steunen op 15. Advies: 16, 90, en 14 en 15 samen, als eis behandelen; de andere wensen kunnen los. Per pakket staat het advies in de tabel *PvE-eisen en wensen* van het voorstel, zoals in [Organisatie](werkwijze/indikken/organisatie.md#pve-eisen-en-wensen).
- [ ] **Andere referentiearchitecturen.** Welke volgen na de GEMMA, en hoe kiest een aanbieder zijn sectoren? PvE 2.
- [ ] **Termijn voor een nieuwe versie van de API-standaarden.** [API 86](specificaties/eisen/api.md#86-api-first-volgens-de-nl-api-strategie) noemt "een afgesproken termijn". Welke, en waar staat die? Voorstel: in het contract, bijvoorbeeld twaalf maanden na plaatsing op de lijst van het Forum Standaardisatie. PvE 86.

## Doorgeschoven naar andere functiegebieden

Open vragen die bij een ander functiegebied of bij de IBD-wensen horen; ze worden daar opgepakt.

- [ ] **Beoordelingen (wens).** Ratings en testimonials (PvE 18, 46) worden na de eerste oplevering uitgewerkt (besluit van de product owner, 2026-12-15): cijfer, sterren of tekst, wie ze ziet, of de aanbieder mag reageren, anoniem of niet, en of alleen afnemers ze geven. [Aanbod 18](specificaties/eisen/aanbod.md#18-dienstverleners-beoordelen).
- [ ] **IBD-wensen: Verklaringen.** Het filter veronderstelt dat aanbieders verklaringen delen (PvE 53, functionaliteitgroep IBD-wensen); het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#document) heeft daarvoor het Document met een Documenttype.
- [ ] **IBD-wensen (overgeslagen): Rollen CISO en IBD-beheerder.** Het PvE noemt de CISO (PvE 50, 59, 92) en de IBD-beheerder (PvE 52, 56, 57, 60, 61), het Archi-model de CISO; besluit van de redacteur (2026-12-02): ze komen bij het uitwerken van de wensen. Dan vastleggen: hun rechten, of ze organisatiegebonden (CISO bij een afnemer) of voorzieningsbreed (IBD-beheerder) zijn, en wie ze toekent. Specificatie: 79.
- [ ] **IBD-wensen (overgeslagen): Privacygevoelig, Bedrijfskritisch, BBN-score.** Het GIV kent ze bij het voorzieninggebruik, de huidige catalogus niet; besluit van de redacteur (2026-12-03): ze komen bij het uitwerken van PvE 50 (de CISO classificeert de applicaties in het eigen overzicht), en dan in het [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik) als attributen van Gebruik.
- [ ] **IBD-wensen: BIV-waarden uit de GEMMA tonen.** Bij het classificeren van een gebruik staat naast elk aspect de BIV-referentie van de referentiecomponent met de reden, zoals "GEMMA: Midden, vanwege …"; bij meer referentiecomponenten telt de hoogste waarde. De gemeente kiest zelf en er wordt niets vooraf ingevuld (besluit van de redacteur, 2026-12-17). Uitwerken bij PvE 50; raakt [Gebruik 37](specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties).
- [ ] **IBD-wensen (overgeslagen): Kwetsbaarheid.** Het GIV heeft een Kwetsbaarheid (op te halen uit een externe bron, zoals CVE); het GIV-Gemeenten niet, en zonder reden ([#96](bronduidingen/issues/96.md), Conflicten). Bij het uitwerken van PvE 59–61 vastleggen of zij terugkomt of een bewuste afwijking is. Specificatie: 93.
