# Todo

Wat nu niet in de wiki kan worden opgelost, omdat een bron moet worden bijgewerkt of de redacteur of de product owner moet beslissen. Elk punt noemt de bron, de afwijking en waar de specificatie ernaar verwijst. Het Archi-model Softwarecatalogus is leidend ([Bronnen](bronnen.md)) en conceptueel: entiteiten, relaties en hun namen moeten kloppen en compleet zijn; gegevens, waarden en kardinaliteiten staan in [Informatiemodel](specificaties/informatiemodel.md), niet hier (besluit van de redacteur, 2026-12-02). Beantwoorde vragen en afgeronde punten staan hier niet meer; wat besloten is, staat in de specificaties, het informatiemodel en de bijlage met omzettingstabellen.

## Vragen aan de product owner

De redacteur legt ze voor aan de product owner, per onderwerp. *PvE n* is eis n van het Programma van Eisen (Bijlage 1.2). Een antwoord gaat in de specificatie, niet in het vervangen document Registratie van organisaties 0.1 (besluit van de redacteur, 2026-12-03).

### Aanmelden en organisaties

- [ ] **Signaal bij een nieuwe aanmelding.** Krijgt de functioneel beheerder een melding (e-mail naar een functionele mailbox) naast het overzicht van aanmeldingen? PvE 63.
- [ ] **Afwijzen.** Wat gebeurt er met een aanmelding die niet wordt goedgekeurd: terug naar de aanmelder met toelichting, verwijderen, of de status Afgewezen? PvE 64.
- [ ] **Verplichte gegevens.** Het document Registratie van organisaties 0.1 noemt verschillende verplichte gegevens (§4, §6 stap 3, §9). Wij volgen §4: naam, organisatietype, organisatierol, website, algemeen e-mailadres en aanspreekpunt. Klopt dat, en is het telefoonnummer van de organisatie verplicht? PvE 63.
- [ ] **Aanvullende vragen per organisatietype.** Registratie van organisaties 0.1 §4: "wordt afzonderlijk vastgesteld". Welke vragen zijn dat? PvE 63.
- [ ] **Werking van samenvoegen.** Welke relaties gaan over bij samenvoegen (aanbod, gebruik, koppelingen, diensten, contactpersonen, deelname aan samenwerkingen), en verdwijnt de oude organisatie (met een verwijzing naar de nieuwe) of wordt zij Inactief? De accountkoppelingen gaan mee. PvE 65.
- [ ] **Register voor gemeenten en samenwerkingen.** Komen ze uit een register (CBS, organisaties.overheid.nl, TOOI), met een signaal bij een herindeling, of voert de functioneel beheerder ze met de hand op? PvE 65, 66.
- [ ] **Wie de deelname aan een samenwerking vastlegt.** Wie registreert dat een gemeente deelnemer van een samenwerking is: de samenwerking, de gemeente, of de een met bevestiging door de ander? Dat bepaalt voor wie een samenwerking gebruik mag registreren. PvE 39.
- [ ] **Zelf aanmelden bij een bestaande organisatie.** PvE 82 (Eis) wil dat nieuwe gebruikers zich aanmelden en dat de beheerder fiatteert. Het document Gebruikers en autorisatie (§4, §11) kent alleen de route per e-mail naar de beheerder en laat een registratieformulier open. Komt er een formulier, of vervult die route de eis? En hoe vindt een nieuwe gebruiker de beheerder van zijn organisatie, nu een bezoeker de contactgegevens van een gemeente niet ziet? PvE 82.

### Sectoren en referentiearchitecturen

- [ ] **Andere referentiearchitecturen.** Meerdere sectoren zijn in scope, de GEMMA eerst. Welke referentiearchitecturen volgen, en hoe kiest een aanbieder welke sectoren voor hem relevant zijn? PvE 2.
- [ ] **Afnemers uit andere sectoren.** Alleen een gemeente of samenwerking kan afnemer zijn. Kunnen organisaties uit andere sectoren afnemer zijn, en zien zij elkaars gebruik of dat van gemeenten? PvE 32.

### Aanbod en gebruik

- [ ] **Contact met een ontbrekende aanbieder.** Wie benadert een aanbieder die niet in de catalogus staat om toe te treden (gemeenten, VNG of beide), en wat gebeurt er als zij niet reageert? PvE 10.
- [ ] **Beoordelingen in scope?** PvE 18 en 46 (Wens) vragen ratings en testimonials. Zo ja: wat is een beoordeling (cijfer, sterren of tekst), wie ziet hem, kan de aanbieder reageren, is hij anoniem, en mag alleen een afnemer die de dienst gebruikt beoordelen?
- [ ] **Sterren.** Wat is "voortgang gemeenten (sterren)", en hoe verdient een gemeente een ster? PvE 20, 42.
- [ ] **Eis of wens.** Een besluitnemer gaf contractinformatie het label *Buiten scope oplevering*, en de leverancier stelde voor er een wens van te maken. Blijft PvE 36 een eis?
- [ ] **Beginwaarden van de prijsvorm van een dienst.** De prijsvorm is verplicht (PvE 16), maar geen bron noemt waarden. Voorstel: vaste prijs, per uur, abonnement, op aanvraag, kosteloos.
- [ ] **BIV-niveau.** Het model kent laag, midden en hoog voor beschikbaarheid, integriteit en vertrouwelijkheid; geen bron bevestigt dat. Klopt dat, of gebruiken gemeenten een andere indeling (zoals de BBN-niveaus van de BIO)? PvE 37.
- [ ] **Herkomst van de bedrijfsobjecten.** Komt de lijst bedrijfsobjecten (zoals Zaak, Natuurlijk persoon) met de GEMMA-release mee, zodat de import van PvE 73 haar bijwerkt, of komt ze uit het GGM, met een eigen beheer? PvE 21, 40, 45.

### Gebruikers, rollen en bewaartermijnen

- [ ] **Gebruikers en rollen migreren.** Hoe activeert een gebruiker zijn account na de migratie, en wie is het eerste beheeraccount van een gemigreerde organisatie? Voorstel: de contactpersoon wordt aanspreekpunt en beheerder; elk account krijgt een uitnodiging waarmee de gebruiker de tweede factor instelt, en een verlopen link stuurt de beheerder of de functioneel beheerder opnieuw. PvE 30, 78, 80.
- [ ] **Notificaties.** De huidige catalogus kent een notificatievoorkeur per gebruiker. Kent de nieuwe catalogus notificaties? Zo ja, dan gaat de voorkeur mee; zo nee, dan vervalt zij. PvE 30.
- [ ] **Bewaartermijnen.** Hoe lang wordt de logging van rechten bewaard (Gebruikers en autorisatie §8, §11), en hoe lang blijft een account zonder accountkoppeling bestaan? PvE 78.

### Beginschermen en teksten

- [ ] **Beginschermen per rol.** Voorlopig is er één dashboard voor iedereen. Komen er beginschermen per rol, en welke blokken zijn er? Voorstel: de functioneel beheerder stelt per rol een beginscherm samen uit een tekst en blokken uit een vaste set (werkvoorraad, nieuw opgevoerde pakketten, aflopende overeenkomsten, aanmeldingen). PvE 26 (Wens).
- [ ] **Welke teksten zijn te wijzigen?** Ook labels, of alleen toelichtingen en foutmeldingen? Voorstel: elk label, elke toelichting en elke foutmelding, zonder nieuwe release. PvE 23.

## Later te beslissen

- [ ] **Autorisatie van een toepassing.** Wie geeft een externe toepassing toegang tot de besloten API's (PvE 105–107), namens welke organisatie en met welke rechten, en hoe authenticeert zij zich, nu elk account met twee factoren inlogt (PvE 92)? Opties uit de beslisronde: (1) de beheerder van een organisatie registreert een toepassing met één rol van die organisatie, OAuth 2.0 volgens het NL GOV Assurance profile (pas toe of leg uit), een geheim met vervaldatum, direct in te trekken, elke aanroep vastgelegd; (2) een persoonlijk token van een account, met de rechten bij de actieve organisatie; (3) toegang per toepassing via de functioneel beheerder. Daarna: de regel *Besloten API's* van de matrix in [Toegangsbeveiliging 79](specificaties/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) invullen en het Archi-model aanvullen. Specificaties: [API en informatiemodel](specificaties/api-en-informatiemodel.md) 105–107.

## Doorgeschoven naar andere functiegebieden

Open vragen die bij een ander functiegebied of bij de IBD-wensen horen; ze worden daar opgepakt.

- [ ] **IBD-wensen: Verklaringen.** Het filter veronderstelt dat aanbieders verklaringen delen (PvE 53, functionaliteitgroep IBD-wensen); het [Archi-model](bronduidingen/modellen/softwarecatalogus-archi-2026-12-03.md) heeft daarvoor de Verklaring met een type.
- [ ] **IBD-wensen (overgeslagen): Rollen CISO en IBD-beheerder.** Het PvE noemt de CISO (PvE 50, 59, 92) en de IBD-beheerder (PvE 52, 56, 57, 60, 61), het Archi-model de CISO; besluit van de redacteur (2026-12-02): ze komen bij het uitwerken van de wensen. Dan vastleggen: hun rechten, of ze organisatiegebonden (CISO bij een afnemer) of voorzieningsbreed (IBD-beheerder) zijn, en wie ze toekent. Specificatie: 79.
- [ ] **IBD-wensen (overgeslagen): Privacygevoelig, Bedrijfskritisch, BBN-score.** Het GIV kent ze bij het voorzieninggebruik, de huidige catalogus niet; besluit van de redacteur (2026-12-03): ze komen bij het uitwerken van PvE 50 (de CISO classificeert de pakketten in het eigen overzicht), en dan in [Informatiemodel](specificaties/informatiemodel.md#gebruik) als attributen van Gebruik.
- [ ] **IBD-wensen (overgeslagen): Kwetsbaarheid.** Het GIV heeft een Kwetsbaarheid (op te halen uit een externe bron, zoals CVE); het Archi-model niet, en zonder reden ([#96](bronduidingen/issues/96.md), Conflicten). Bij het uitwerken van PvE 59–61 vastleggen of zij terugkomt of een bewuste afwijking is. Specificatie: 93.
- [ ] **Niet-functioneel (overgeslagen): Gebeurtenissen vastleggen.** De statistieken van PvE 20 vragen dat de catalogus exports, geladen views, zoekopdrachten, vergelijkingen, bekeken pakketten, bewerkingen en inloggen vastlegt; dat raakt logging (PvE 90) en webstatistieken (PvE 97).

## Archi-model aanpassen

Bronduiding: [Archi-model](bronduidingen/modellen/softwarecatalogus-archi-2026-12-03.md). Wat het model nog moet aanpassen in entiteiten, relaties en namen, opdat het klopt en compleet is. Werkwijze (besluit van de redacteur, 2026-12-02): eerst per punt het besluit hier vastleggen; daarna verwerkt één jArchi-script alle besloten punten in het werkbestand van de coArchi-repository, dat de redacteur in Archi draait, nakijkt en via coArchi commit; het gewijzigde model wordt een nieuwe momentopname (skill `softwarecatalogus-bron-toevoegen`) en pas dan gaan de punten af.

- [ ] **Documentatie van Gebruik *van* Dienst.** Het script zette "Ook de hostingdienst waarop het gebruikte pakket draait." vóór het besluit dat teksten over het informatiemodel *softwarepakket* zeggen (besluit van de redacteur, 2026-12-03). Te doen: in Archi de documentatie van de relatie Gebruik (voorzieninggebruik) *van* Dienst (voorzieningaanbod) wijzigen in "Ook de hostingdienst waarop het gebruikte softwarepakket draait." Het script opnieuw draaien kan niet: het zet GEMMA-domein terug onder het informatiedomein, waar de redacteur het onder Referentiearchitectuur hing.
- [ ] **Stand vaststellen bij de gunning.** Besluit (besluiten van de redacteur, 2026-12-02 en 2026-12-03): VNG stelt een stand van het conceptueel informatiemodel gemeenten vast (het Archi-model met [Informatiemodel](specificaties/informatiemodel.md)) en levert die bij de gunning mee; de leverancier zet het om naar het GIV en maakt het logische en technische model; een latere wijziging is een nieuwe stand met een wijzigingslijst. Te doen: het model afmaken volgens [het plan](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md), daarna bij de voorbereiding van de aanbesteding de stand vaststellen en een wijzigingslijst bijhouden. Specificatie: [API en informatiemodel](specificaties/api-en-informatiemodel.md) 93.
- [ ] **Programma.** Het document legt de relatie van een product met een programma vast met een label (§1); het model kent haar niet. Besluit (besluit van de redacteur, 2026-12-02): een relatie met een *Programma*, geen label ([Informatiemodel](specificaties/informatiemodel.md#aanbod)). Te doen: opnemen als wens 28 in scope komt. Specificatie: 28 (Wens).
- [ ] **Standaard van referentiecomponent.** Verplicht of aanbevolen is in de GEMMA de `Verbindingsrol` van de relatie tussen referentiecomponent en standaard; het informatiemodel heeft daarvoor de relatie *Standaard van referentiecomponent* met het attribuut Verbindingsrol (besluit van de redacteur, 2026-12-03, toets van blok 4 in [het plan voor het informatiemodel](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md)). Te doen: de relatie in de view *Informatiedomein referentiearchitectuur*. Specificaties: [Aanbod 1](specificaties/aanbod.md#1-zoeken-en-filteren-op-standaarden), 4.
- [ ] **Namen in de AMEFF-export.** De views van de gekozen variant in de map *5. AMEFF export* gebruiken namen die afwijken van het informatiemodel (besluit van de redacteur, 2026-12-03, toets van blok 4). Te doen: *aangeboden als* wordt *wordt geleverd als* (zoals in de view *Informatiedomein aanbod en gebruik*), buitengemeentelijke component wordt buitengemeentelijke voorziening, samenwerkingsverband wordt samenwerking, leden wordt *is onderdeel van*. De werkwoordsvormen *is geschikt voor*, *wordt gebruikt voor*, *wordt afgenomen als* en *is afnemer van* blijven: ze staan als namen in de export onder *Andere termen* in [Informatiemodel](specificaties/informatiemodel.md). Specificatie: [Referentiearchitectuur 72](specificaties/referentiearchitectuur.md#72-pakketoverzicht-exporteren-als-ameff-bestand).

## Data-migratie

Voor wie de migratie uitvoert; de besluiten staan in de [bijlage met omzettingstabellen](specificaties/data-migratie-omzetting.md).

- [ ] **SQL-scripts aanvullen.** De [scripts](bronduidingen/documenten/datamigratie-sql-2026-12-03.md) wijken af van de [bijlage](specificaties/data-migratie-omzetting.md): ze halen addendum, de velden van *supports*, de beschrijving van de oplossing, de datum einde ondersteuning en de testrapporten op de oude site niet op; ze nemen compliancy en referentiecomponenten alleen van de laatste versie, zetten de rollen 7 en 8 niet op VNG, geven elk account het telefoonnummer van de organisatie, en maken de gemeente afnemer van een gebruik dat een samenwerking voor haar registreerde. Voor wie de migratie uitvoert. Specificatie: 30.
- [ ] **Duiding van *gemma product reference component* (V18).** De bijlage duidt de relatie als de verbinding tussen gebruik en referentiecomponent, die in *gebruikt voor* zit ([omzetting](specificaties/data-migratie-omzetting.md#gebruik)). Na te gaan in de exportdatabase door wie de migratie uitvoert. Specificatie: 30.
