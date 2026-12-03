# Todo

Wat nu niet in de wiki kan worden opgelost, omdat een bron moet worden bijgewerkt of de redacteur of de product owner moet beslissen. Elk punt noemt de bron, de afwijking en waar de specificatie ernaar verwijst. Het Archi-model Softwarecatalogus is leidend ([Bronnen](docs/bronnen.md)) en conceptueel: entiteiten, relaties en hun namen moeten kloppen en compleet zijn; gegevens, waarden en kardinaliteiten staan in [Informatiemodel](specificaties/informatiemodel.md), niet hier (besluit van de redacteur, 2026-12-02). Beantwoorde vragen en afgeronde punten staan hier niet meer; wat besloten is, staat in de specificaties, het informatiemodel en de bijlage met omzettingstabellen.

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
- [ ] **Bewaartermijnen.** Hoe lang worden de audit-logging (met de logging van rechten, Gebruikers en autorisatie §8, §11), de technische logging en de gebruiksgebeurtenissen bewaard, en hoe lang blijft een account zonder accountkoppeling bestaan? PvE 78, 90.

### Besloten API's

- [ ] **Toegang voor een externe toepassing.** Een toepassing, zoals een CMDB van een gemeente, leest en registreert via de besloten API's. Wie geeft haar toegang, namens welke organisatie en met welke rechten, en hoe meldt zij zich aan, nu elk account met twee factoren inlogt (PvE 92)? Voorstel: de beheerder van een organisatie registreert de toepassing met één rol van die organisatie; aanmelden met OAuth 2.0 volgens het NL GOV Assurance profile, met een geheim dat verloopt en direct in te trekken is; elke aanroep wordt vastgelegd. Alternatieven: een persoonlijk token van een account, of toegang per toepassing via de functioneel beheerder. PvE 105, 106, 107.

### Beginschermen en teksten

- [ ] **Beginschermen per rol.** Voorlopig is er één dashboard voor iedereen. Komen er beginschermen per rol, en welke blokken zijn er? Voorstel: de functioneel beheerder stelt per rol een beginscherm samen uit een tekst en blokken uit een vaste set (werkvoorraad, nieuw opgevoerde applicaties, aflopende overeenkomsten, aanmeldingen). PvE 26 (Wens).
- [ ] **Welke teksten zijn te wijzigen?** Ook labels, of alleen toelichtingen en foutmeldingen? Voorstel: elk label, elke toelichting en elke foutmelding, zonder nieuwe release. PvE 23.

## Doorgeschoven naar andere functiegebieden

Open vragen die bij een ander functiegebied of bij de IBD-wensen horen; ze worden daar opgepakt.

- [ ] **IBD-wensen: Verklaringen.** Het filter veronderstelt dat aanbieders verklaringen delen (PvE 53, functionaliteitgroep IBD-wensen); het [Archi-model](bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) heeft daarvoor de Verklaring met een type.
- [ ] **IBD-wensen (overgeslagen): Rollen CISO en IBD-beheerder.** Het PvE noemt de CISO (PvE 50, 59, 92) en de IBD-beheerder (PvE 52, 56, 57, 60, 61), het Archi-model de CISO; besluit van de redacteur (2026-12-02): ze komen bij het uitwerken van de wensen. Dan vastleggen: hun rechten, of ze organisatiegebonden (CISO bij een afnemer) of voorzieningsbreed (IBD-beheerder) zijn, en wie ze toekent. Specificatie: 79.
- [ ] **IBD-wensen (overgeslagen): Privacygevoelig, Bedrijfskritisch, BBN-score.** Het GIV kent ze bij het voorzieninggebruik, de huidige catalogus niet; besluit van de redacteur (2026-12-03): ze komen bij het uitwerken van PvE 50 (de CISO classificeert de applicaties in het eigen overzicht), en dan in [Informatiemodel](specificaties/informatiemodel.md#gebruik) als attributen van Gebruik.
- [ ] **IBD-wensen (overgeslagen): Kwetsbaarheid.** Het GIV heeft een Kwetsbaarheid (op te halen uit een externe bron, zoals CVE); het Archi-model niet, en zonder reden ([#96](bronduidingen/issues/96.md), Conflicten). Bij het uitwerken van PvE 59–61 vastleggen of zij terugkomt of een bewuste afwijking is. Specificatie: 93.

## Archi-model aanpassen

Bronduiding: [Archi-model](bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md). Wat het model nog moet aanpassen in entiteiten, relaties en namen, opdat het klopt en compleet is. Werkwijze (besluit van de redacteur, 2026-12-02): eerst per punt het besluit hier vastleggen; daarna verwerkt één jArchi-script alle besloten punten in het werkbestand van de coArchi-repository, dat de redacteur in Archi draait, nakijkt en via coArchi commit; het gewijzigde model wordt een nieuwe momentopname (skill `softwarecatalogus-bron-toevoegen`) en pas dan gaan de punten af.

- [ ] **Wizards verwijderen.** De views *Wizard applicatie*, *Wizard koppeling* en *Wizard dienst* en de gebeurtenissen *Dashboard Applicatie toevoegen*, *Dashboard Dienst toevoegen* en *Dashboard Koppeling toevoegen* zijn schermen van de vorige ronde, geen informatiemodel; ze gaan uit het model (besluit van de redacteur, 2026-12-03).

De view *Softwarecatalogus Pakket van Eisen* wijkt in rollen en toegang af van de autorisatiematrix in [Toegangsbeveiliging 79](specificaties/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), die voorgaat (vergelijking 2026-12-03):

- [ ] **Rollen van VNG Realisatie.** In de view is VNG Realisatie aanbod- en gebruik-beheerder, gebruik-raadpleger en aanbod-raadpleger. Volgens 79 heeft VNG, een koepelorganisatie, alleen de voorzieningsbrede rollen functioneel beheerder en VNG-raadpleger; gebruik-rollen bestaan alleen bij een afnemer. De rol VNG-raadpleger ontbreekt in de view.
- [ ] **Aanbod-raadpleger.** De view kent de aanbod-raadpleger als rol, toegewezen aan Publiek, Samenwerking, Open Source community en VNG Realisatie (elders in het model ook Gemeente). Volgens 79 is dat de bezoeker: geen rol, maar de toegang zonder rol.
- [ ] **Samenwerking zonder gebruik-rollen.** In de view is een samenwerking alleen aanbod-raadpleger; volgens 79 kan zij gebruik-beheerder en gebruik-raadpleger hebben, en registreert zij ook voor haar deelnemers ([Gebruik 39](specificaties/gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten)).
- [ ] **Gecombineerde rol Aanbod- en gebruik-beheerder.** De view aggregeert aanbod-beheerder en gebruik-beheerder tot één rol, en Aanbod, Organisatie en Toegangsbeveiliging dienen alleen die combinatie: de aanbod-beheerder van een leverancier krijgt zo geen enkele dienst. De matrix kent geen gecombineerde rol; een accountkoppeling heeft één of meer gebruikersrollen.
- [ ] **Serving-relaties onvolledig.** De view geeft minder toegang dan de matrix: Aanbod en Gebruik dienen de functioneel beheerder niet; Gebruik dient de aanbod-beheerder niet (voorstellen van een gebruik, koppelingen en statistieken van het eigen aanbod); Referentiearchitectuur dient alleen de functioneel beheerder (de matrix geeft concepten en plotten aan iedereen, exporteren aan elke rol); Organisatie dient de raadplegers en de bezoeker niet (overzicht van aanbieders en afnemers); de gebruik-raadpleger mist Filteren pakketoverzicht en Exporteren, de bezoeker de statistieken; Impersonatie dient niemand.
- [ ] **Gebruik aggregeert zichzelf en Aanbod.** In de view heeft Gebruik een aggregatie naar zichzelf en naar Aanbod; daardoor krijgt de gebruik-beheerder alle functionaliteit van Aanbod.
- [ ] **Dubbele Aanbod-beheerder.** Het model heeft twee elementen Aanbod-beheerder, één met een spatie achter de naam (in de schermviews).
