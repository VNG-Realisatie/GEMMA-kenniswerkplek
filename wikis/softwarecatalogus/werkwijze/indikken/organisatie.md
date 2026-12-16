# Organisatie (PvE 63–71)

Een organisatie meldt zich aan of VNG voert haar op; de functioneel beheerder beoordeelt, houdt de deelname bij en voegt samen na een overname of herindeling. Iedereen vindt de aanbieders met hun contactpersonen, gemeenten en samenwerkingen ook de afnemers.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen buiten het pakket waarop een criterium steunt. Het advies geldt voor de hele specificatie, niet alleen voor dit pakket (analyse van 2026-12-16).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 63 | Zelf een organisatie aanmelden | Eis | 1, 2, 3 | |
| 64 | Aanmeldingen beoordelen en activeren | Eis | 2, 7 | |
| 65 | Organisaties samenvoegen | Eis | 8, 9 | |
| 66 | Organisaties opvoeren | Eis | 3 | |
| 67 | Een ontbrekende aanbieder registreren | Eis | 2, 4 | |
| 68 | Overzicht van aanbieders | Eis | 5, 6 | |
| 69 | Overzicht van afnemers | Eis | 5 | |
| 70 | Contactpersonen per applicatie | Eis | 5, 6 | |
| 71 | Aanvullende informatie over de organisatie | Eis | 5, 6 | |
| Aanbod 14, 15 | Cloudprovider, hostinglocatie en jurisdictie; Waar een gebruikte applicatie draait | Wens (advies: Eis) | C19, C26, C32 | Verweven: de hostingdienst en de regels R12 en R13 staan in het GIV-Gemeenten, en Gebruik 31 (filter op hostinglocatie) en Data-migratie 30 (SaaS bij een gebruik) steunen op 15 |
| Aanbod 16 | Diensten bij een applicatie | Wens (advies: Eis) | C19, C21, C24, C26, C28, C32 | Verweven: de enige manier om een dienst te registreren, terwijl de PvE-tekst van 68 en 71 (Eis) en API 105 en 106 diensten vragen |
| Aanbod 17 | Afgenomen diensten registreren | Wens | C30, C32 | Los te trekken met reparatie: het gebruik van een dienst (R14) en de uitbestede dienst van een samenwerking (Gebruik 39) vervallen; het model kan blijven |
| Aanbod 20 | Statistieken | Wens | Besluit 8c (herindeling) | Los te trekken met reparatie: Gebruik 42 en de rij in de autorisatiematrix verwijzen ernaar; het aantal afnemers blijft in Toegangsbeveiliging 79 |
| Beheren content en configuratie 26 | Beginschermen per rol | Wens | C8, C17, C35 | Los te trekken met reparatie: de werkvoorraad blijft eis (64-O6, 65-O4, 66-O10), maar alleen 26 zegt dat zij op het dashboard staat; één zin over haar plaats bij een eis |
| Niet-functioneel 90 | Logging van activiteiten | Wens (advies: Eis) | C13 | Verweven: 64-O15 en de logging van rechten (Toegangsbeveiliging 78-O42 tot en met O51) steunen erop, en 20 haalt er zijn gegevens uit |

De overige wensen (Aanbod 11–13, 18, 19, 21; Beheren content en configuratie 25, 27; Gebruik 43–46; Toegangsbeveiliging 85; Niet-functioneel 87, 99) zijn los te trekken: geen criterium van dit pakket steunt erop.

## Acceptatiecriteria

Een criterium is de eis, voor bouwer en product owner. De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](testdatabase.md) en de labels uit [UX-teksten](../../specificaties/eisen/ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

### 1. Een organisatie aanmelden (aanmelder; PvE 63, 80)

Dekt: Zelf een organisatie aanmelden (PvE 63), Het eerste beheeraccount (PvE 80).

#### C1 Aanmeldformulier openen

Een bezoeker opent het publieke aanmeldformulier:

- boven het formulier staan vier stappen; de beginstand is *Vul in en verstuur*, *Bevestig het e-mailadres*, *We beoordelen de aanvraag* en *Krijg toegang na goedkeuring*;
- de intro zegt in één zin dat VNG gemeenten en samenwerkingen opvoert, met het contactadres van VNG.

<dl><dd><small><em>Test</em>

- Bezoeker: open het aanmeldformulier → Boven het formulier de vier stappen, in de intro de zin over gemeenten en samenwerkingen met een contactadres.

</small>
</dd></dl>

#### C2 Organisatie zoeken

De aanmelder typt de naam van de organisatie in het veld voor de organisatienaam:

- tijdens het typen toont het veld de organisaties met een gelijkende naam of website die een bezoeker mag zien;
- er is geen apart zoekveld;
- is de naam die van een organisatie die Actief is en haar gegevens zelf bijhoudt, dan kan hij niet insturen en verwijst de catalogus hem naar de contactpersoon van die organisatie of naar de functioneel beheerder;
- bij elke andere naam kan hij verder, ook als een derde of VNG de gegevens van die organisatie bijhoudt.

<dl><dd><small><em>Test</em>

- Bezoeker: typ Noor → Leverancier Noord verschijnt onder het veld.
- Bezoeker: vul Leverancier Noord in en verstuur → Je kunt niet insturen; je ziet Sanne Berg en VNG als contact.
- Bezoeker: typ Ver → Leverancier Ver verschijnt niet.
- Bezoeker: vul Leverancier Ver in → Je kunt verder.

</small>
</dd></dl>

#### C3 Soort organisatie kiezen

De aanmelder kiest één soort organisatie:

- te kiezen zijn alleen Leverancier en Community, elk met een korte aanvullende uitleg;
- de aanvullende uitleg bij het veld zegt dat vereniging, stichting en gemeenschappelijke regeling rechtsvormen zijn en geen soort organisatie; de rechtsvorm wordt niet vastgelegd;
- het formulier vraagt de deelname niet: wie zich aanmeldt, is aanbieder;
- een gemeente of samenwerking weigert de catalogus, ook als zij buiten het formulier om binnenkomt *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: open *Soort organisatie* → Alleen Leverancier en Community, elk met uitleg.
- Bezoeker: open de aanvullende uitleg bij het veld → De uitleg over rechtsvormen.
- Bezoeker: bekijk het formulier → Er is geen veld *Wat doet je organisatie in de catalogus?*.
- Testrapport: een aanmelding van een gemeente of samenwerking die buiten het formulier om binnenkomt, wordt geweigerd.

</small>
</dd></dl>

#### C4 Organisatiegegevens invullen

Wie een organisatie registreert, met het aanmeldformulier of als functioneel beheerder, vult in:

- de organisatienaam, de website en het algemene e-mailadres, en als hij wil een telefoonnummer;
- bij een gemeente het CBS-nummer;
- bij een samenwerking de soort samenwerking, en als hij wil de deelnemende gemeenten;
- bij een community, als hij wil, de leden: gemeenten, leveranciers en samenwerkingen, ook alleen gemeenten;
- bij een aanmelding de aanmelder zelf als contactpersoon, met voornaam, achternaam en e-mailadres, en als hij wil zijn functie;
- bij een aanmelding, als hij wil, een toelichting voor VNG.

Verder:

- deelnemers en leden kiest hij in een zoekbare keuzelijst van organisaties in de catalogus, met de soort bij elke optie;
- er is geen veld voor een KvK-nummer of een ander extern nummer;
- de organisatie krijgt een uniek organisatie-ID *(automatisch)*;
- haar gegevens staan los van die van personen *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: kies Community → Het veld *Leden* verschijnt.
- Bezoeker: typ Oost bij *Leden* → Gemeente Oost, met de soort Gemeente.
- Bezoeker: kies Gemeente Oost en Gemeente West als leden → Beide staan bij *Leden*.
- Bezoeker: bekijk de velden voor de contactpersoon → Voornaam, achternaam, e-mailadres en *Functie* (niet verplicht); nergens een KvK-nummer.
- Bezoeker: vul in: Community Bron, `www.bron.example`, `info@bron.example`, Bram Kok, `bram@test.example` en een toelichting → Alles is ingevuld.
- Testrapport: het organisatie-ID, en organisatiegegevens apart van persoonsgegevens.

</small>
</dd></dl>

#### C5 Aanmelding insturen

De aanmelder stuurt de aanmelding in:

- pas dan bewaart de catalogus haar;
- hij ziet dat zij is ontvangen, dat VNG haar beoordeelt na de bevestiging van zijn e-mailadres, en dat na goedkeuring een e-mail met inloggegevens volgt;
- hij krijgt een bevestigingsmail;
- bevestigt hij, dan krijgt de aanmelding de registratiestatus Ter beoordeling en gaat zij naar de functioneel beheerder;
- bevestigt hij niet binnen 7 dagen, dan verwijdert de catalogus haar *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: vul een aanmelding in en sluit het venster zonder insturen → Fatima vindt haar nergens.
- Bezoeker: stuur de aanmelding van Community Bron in → Je ziet dat zij is ontvangen en wat er nu gebeurt.
- Bezoeker: bevestig het e-mailadres met de mail in de mailbox van Bram → Je ziet dat VNG de aanmelding beoordeelt.
- Bezoeker: stuur nog een aanmelding in en bevestig niet → Bij de volgende testronde vindt Fatima haar nergens.

</small>
</dd></dl>

#### C6 Aanmelding bekijken

De aanmelder krijgt per e-mail een link naar zijn aanmelding:

- de link toont een beknopt overzicht per onderdeel (organisatie, contactpersoon, toelichting), met de registratiestatus en zonder uitlegteksten;
- wijzigen kan hij de aanmelding niet;
- iedereen die de link heeft, ziet de aanmelding;
- de link vervalt zodra VNG beslist.

<dl><dd><small><em>Test</em>

- Bezoeker: open de link uit de e-mail → Een beknopt overzicht met *Registratiestatus* Ter beoordeling, zonder knop om te wijzigen.
- Bezoeker: open dezelfde link in een ander venster → Hetzelfde overzicht.

</small>
</dd></dl>

### 2. Aanmeldingen beoordelen (functioneel beheerder; PvE 63, 64, 67, 80)

Dekt: Aanmeldingen beoordelen en activeren (PvE 64), Zelf een organisatie aanmelden (PvE 63), Een ontbrekende aanbieder registreren (PvE 67), Het eerste beheeraccount (PvE 80).

#### C7 Organisaties overzien

De functioneel beheerder heeft één overzicht van alle organisaties:

- het opent met de organisaties die Ter beoordeling zijn;
- hij kan filteren op registratiestatus, sorteren en zoeken;
- hij kan een aanmelding er meteen activeren.

<dl><dd><small><em>Test</em>

- Fatima: open het overzicht van organisaties → Bovenaan Leverancier Nieuw en Community Bron, met *Registratiestatus* Ter beoordeling.
- Fatima: filter op Inactief → Alleen Leverancier Oud.
- Fatima: zoek op Zuid → Leverancier Zuid.

</small>
</dd></dl>

#### C8 Werkvoorraad met aanmeldingen bekijken

De functioneel beheerder volgt de nieuwe aanmeldingen:

- een nieuwe aanmelding staat uiterlijk dezelfde dag in zijn werkvoorraad, met een link ernaar;
- zolang er aanmeldingen wachten, toont de catalogus hem een markering;
- eens per week krijgt hij een e-mail met de aanmeldingen die wachten *(automatisch)*;
- per aanmelding krijgt hij geen e-mail.

<dl><dd><small><em>Test</em>

- Fatima: open de werkvoorraad → Community Bron, met een link naar de aanmelding.
- Fatima: bekijk de navigatie → Een markering voor de wachtende aanmeldingen.
- Fatima: open de voorbeeldmail die de bouwer klaarzette → Leverancier Nieuw en Community Bron.
- Testrapport: elke week één e-mail, en geen e-mail per aanmelding.

</small>
</dd></dl>

#### C9 Verstuurde uitnodigingen bekijken

De functioneel beheerder ziet in één overzicht de verstuurde uitnodigingen, met de datum van versturen en of er is gereageerd:

- van aanmelders die hun e-mailadres nog niet bevestigden; zo'n aanmelding ziet hij alleen hier;
- van nieuwe gebruikers (Toegangsbeveiliging 78);
- van ontbrekende aanbieders (Aanbod 10).

<dl><dd><small><em>Test</em>

- Fatima: open de verstuurde uitnodigingen nadat Community Bron is ingestuurd, vóór de bevestiging → Community Bron, met de datum van vandaag, zonder reactie.
- Fatima: open op dat moment het overzicht van organisaties → Community Bron staat er niet in.

</small>
</dd></dl>

#### C10 Aanmelding beoordelen

De functioneel beheerder beoordeelt een aanmelding:

- de catalogus toont hem de mogelijke dubbele registraties: organisaties met dezelfde naam of website, ook als een derde of VNG hun gegevens bijhoudt;
- hij kan de aanmelding wijzigen.

<dl><dd><small><em>Test</em>

- Fatima: open de aanmelding van Community Bron → De toelichting van Bram, en geen mogelijke dubbele registraties.

</small>
</dd></dl>

#### C11 Aanmelding activeren

De functioneel beheerder activeert een aanmelding:

- de registratiestatus wordt Actief;
- het account van de aanmelder wordt het eerste beheeraccount en de eerste contactpersoon;
- de aanmelder krijgt een e-mail met inloggegevens en instructies;
- de link naar de aanmelding vervalt;
- de organisatie is vanaf nu zichtbaar en vindbaar; tot dan zien alleen de functioneel beheerder en wie de link heeft haar, en vindt ieder ander, ook de VNG-raadpleger, haar niet in overzichten, zoekresultaten, detailpagina's, exports of de API.

<dl><dd><small><em>Test</em>

- Vera: zoek Community Bron → Niet gevonden.
- Fatima: activeer Community Bron → *Registratiestatus* Actief.
- Bezoeker: open de mailbox van Bram → Een e-mail met inloggegevens en instructies.
- Bezoeker: open de link naar de aanmelding → Zij is niet meer te openen.
- Bezoeker: zoek Community Bron in het overzicht van aanbieders → Gevonden.

</small>
</dd></dl>

#### C12 Aanmelding samenvoegen met een bestaande organisatie

Is de organisatie van een aanmelding al geregistreerd, dan voegt de functioneel beheerder de aanmelding samen met die organisatie, zoals bij Organisaties kiezen (C29) tot en met Samenvoegen bevestigen (C31). Registreerde een derde die organisatie, dan:

- neemt zij daarmee haar registratie in beheer: de registratiebeheerder wordt Aanbieder;
- wordt de aanmelder haar eerste beheeraccount en eerste contactpersoon.

<dl><dd><small><em>Test</em>

- Bezoeker: meld Leverancier Ver aan als Bram Kok, met `www.ver.example`, en bevestig → De aanmelding is Ter beoordeling.
- Fatima: open de aanmelding → Mogelijke dubbele registratie: Leverancier Ver, *Gegevens bijgehouden door* Derde.
- Fatima: voeg de aanmelding samen met Leverancier Ver → Bij Ver staat *Gegevens bijgehouden door* Aanbieder, met Bram Kok bij *Contactpersonen organisatie*.
- Bezoeker: zoek Leverancier Ver → Gevonden.

</small>
</dd></dl>

#### C13 Aanmelding afwijzen

De functioneel beheerder wijst een aanmelding af:

- met een toelichting, die verplicht is;
- de aanmelder krijgt de toelichting per e-mail, en kan zich opnieuw aanmelden;
- de catalogus verwijdert de aanmelding met de persoonsgegevens; er is geen status Afgewezen en geen lijst van afgewezen aanmeldingen;
- de audit-logging bewaart twee jaar de naam van de organisatie, de toelichting en wie wanneer afwees *(automatisch; wens: Niet-functioneel 90)*.

<dl><dd><small><em>Test</em>

- Fatima: wijs Leverancier Nieuw af met een toelichting → Nieuw staat niet meer in het overzicht van organisaties, met geen enkel filter.
- Bezoeker: open de mailbox van Nora Post → Een e-mail met de toelichting.
- Testrapport: de logging van de afwijzing, twee jaar bewaard.

</small>
</dd></dl>

### 3. Organisaties opvoeren en bijhouden (functioneel beheerder; PvE 63, 66, 79)

Dekt: Organisaties opvoeren (PvE 66), Zelf een organisatie aanmelden (PvE 63), Gebruikersrollen en rechten (PvE 79).

#### C14 Organisatie opvoeren

De functioneel beheerder registreert een organisatie met het formulier van Organisatiegegevens invullen (C4):

- hij kiest uit alle vijf soorten organisatie: Gemeente, Leverancier, Samenwerking, Community en Koepelorganisatie;
- hij kiest de deelname: aanbieder, afnemer of beide; afnemer kan alleen een gemeente of samenwerking zijn, en bij een koepelorganisatie mag de deelname leeg blijven;
- als contactpersoon kiest hij een bestaand account, of maakt hij er een aan met voornaam, achternaam en e-mailadres; dat account wordt het eerste beheeraccount;
- een sector kiest hij niet: een afnemer behoort tot de sector Gemeenten;
- na het opslaan is de organisatie Actief;
- daarna kan hij er meer accounts bij aanmaken.

<dl><dd><small><em>Test</em>

- Fatima: kies bij *Soort organisatie* Gemeente → Het veld *Gemeentecode (CBS)* verschijnt.
- Fatima: kies Samenwerking → De velden *Soort samenwerking* en *Deelnemende gemeenten*, met alleen gemeenten in de keuzelijst.
- Fatima: kies Leverancier → Afnemer is niet te kiezen.
- Fatima: voer Gemeente Meer op, met CBS-nummer 1999, deelname Afnemer en een nieuw account Mila Groen (`mila@test.example`) als contactpersoon → Gemeente Meer is Actief; er was geen veld *Behoort tot*.
- Bezoeker: open de mailbox van Mila → Een uitnodiging.

</small>
</dd></dl>

#### C15 Deelname wijzigen

De functioneel beheerder wijzigt de deelname van een organisatie, zoals een gemeente of samenwerking die ook aanbieder wordt:

- de soort organisatie en het organisatie-ID blijven *(ID: automatisch)*; er komt geen nieuwe registratie;
- de deelname Afnemer haalt hij alleen weg als de organisatie geen gebruik meer heeft;
- de deelname Aanbieder haalt hij alleen weg als zij geen aanbod meer heeft.

<dl><dd><small><em>Test</em>

- Fatima: geef Samenwerking Ring ook de deelname Aanbieder → Ring staat in het overzicht van aanbieders, met de soort Samenwerking.
- Testrapport: het organisatie-ID van Ring is niet veranderd.
- Fatima: haal bij Samenwerking Ring de deelname Afnemer weg → Dat kan niet: Ring heeft gebruik.

</small>
</dd></dl>

#### C16 Organisatiegegevens wijzigen

Wie de organisatiegegevens wijzigt:

- de beheerder van een organisatie die van de eigen organisatie;
- de functioneel beheerder die van elke organisatie;
- de soort organisatie, de deelname en de registratiestatus alleen de functioneel beheerder.

Een gemigreerde organisatie die onvolledig is, wordt pas opgeslagen als het ontbrekende gegeven is ingevuld.

<dl><dd><small><em>Test</em>

- Sanne: wijzig het *Algemeen telefoonnummer* van Leverancier Noord → Het nieuwe nummer staat bij Noord.
- Sanne: open *Soort organisatie* van Leverancier Noord → Je kunt het niet wijzigen.
- Testrapport: een onvolledige gemigreerde organisatie wordt pas opgeslagen als het ontbrekende gegeven is ingevuld.

</small>
</dd></dl>

#### C17 Signaal uit het register bekijken

De catalogus vergelijkt de gemeenten met een openbaar overheidsregister, zoals CBS, organisaties.overheid.nl of TOOI *(automatisch)*:

- een verschil, ook een aangekondigde herindeling, geeft de functioneel beheerder een signaal in zijn werkvoorraad;
- een samenwerking geeft alleen een signaal als zij in de catalogus staat en in het register wijzigt;
- de catalogus neemt niets over: de functioneel beheerder wijzigt de organisatie met de hand.

<dl><dd><small><em>Test</em>

- Fatima: open de werkvoorraad nadat de bouwer voor Gemeente West een verschil met het register klaarzette → Een signaal voor West; West zelf is niet gewijzigd.
- Testrapport: een samenwerking die in de catalogus ontbreekt, geeft geen signaal.

</small>
</dd></dl>

### 4. Een ontbrekende aanbieder registreren (gebruik-beheerder; PvE 67)

Dekt: Een ontbrekende aanbieder registreren (PvE 67).

#### C18 Ontbrekende aanbieder registreren

Een gebruik-beheerder registreert een aanbieder die niet in de catalogus staat:

- hij kan ook een open source community registreren;
- hij kiest Leverancier of Community, en vult de organisatiegegevens in; het formulier vraagt geen contactpersoon;
- de aanbieder krijgt *Gegevens bijgehouden door derde*;
- de catalogus legt vast welke organisatie haar registreerde *(automatisch)*;
- een aanbod-beheerder kan dat ook, maar alleen voor een applicatie waarmee hij een koppeling registreert (Aanbod 10).

<dl><dd><small><em>Test</em>

- Pieter: registreer de ontbrekende aanbieder Leverancier Kust en open *Soort organisatie* → Alleen Leverancier en Community; geen veld voor een contactpersoon.
- Pieter: sla Leverancier Kust op, met `www.kust.example` en `info@kust.example` → *Gegevens bijgehouden door* Derde.
- Bezoeker: zoek Leverancier Kust → Niet gevonden.

</small>
</dd></dl>

### 5. Organisaties vinden en contact opnemen (iedereen; PvE 68, 69, 70, 71)

Dekt: Overzicht van aanbieders (PvE 68), Overzicht van afnemers (PvE 69), Contactpersonen per applicatie (PvE 70), Aanvullende informatie over de organisatie (PvE 71).

#### C19 Aanbieders zoeken

Iedereen, ook een bezoeker, heeft een overzicht van de aanbieders, van elke soort organisatie, met:

- per aanbieder de naam, het logo, de soort organisatie en het aantal applicaties;
- per aanbieder het aantal diensten *(wens: Aanbod 14, 16)*;
- zoeken;
- een filter op soort organisatie;
- een filter op het documenttype van een document over de aanbieder, zoals een ISO-certificering;
- een filter op het overeenkomsttype van een gedeelde overeenkomst die de aanbieder sloot, zoals een verwerkersovereenkomst, alleen voor wie gedeelde overeenkomsten mag zien;
- een link naar de organisatiepagina van elke aanbieder.

<dl><dd><small><em>Test</em>

- Bezoeker: open het overzicht van aanbieders → Onder meer Leverancier Noord met 2 applicaties en 1 dienst, Gemeente Dal en Community Plein; Leverancier Oud niet.
- Bezoeker: filter op de soort Gemeente → Alleen Gemeente Dal.
- Bezoeker: zoek de aanbieders met een ISO-certificering → Leverancier Zuid.
- Bezoeker: kies Leverancier Noord → De organisatiepagina van Noord.

</small>
</dd></dl>

#### C20 Afnemers zoeken

Een gebruik-raadpleger heeft een overzicht van de afnemers, met:

- per afnemer de naam, de soort organisatie en het aantal applicaties in gebruik;
- zoeken;
- filters op soort organisatie, referentiecomponent, applicatie, aanbieder en standaard;
- een link naar het applicatieoverzicht van elke afnemer.

<dl><dd><small><em>Test</em>

- Ria: open het overzicht van afnemers → Onder meer Gemeente Oost, Gemeente West, Gemeente Dal en Samenwerking Ring; bij Gemeente West 2 applicaties.
- Ria: filter op de applicatie Belastingsysteem → Gemeente Oost en Samenwerking Ring.
- Ria: kies Gemeente West → Het applicatieoverzicht van West, met Zaaksysteem en Burgerloket.
- Sanne: zoek het overzicht van afnemers → Het is er niet.

</small>
</dd></dl>

#### C21 Contactgegevens bekijken

Bij een organisatie, applicatie of dienst toont de catalogus de contactgegevens en de contactpersonen:

- de website, het algemene e-mailadres en het telefoonnummer van een aanbieder ziet iedereen, ook als zij een gemeente of samenwerking is; die van een organisatie die alleen afnemer is, alleen ingelogde gebruikers van gemeenten, samenwerkingen en VNG;
- bij een organisatie staan alleen haar eigen contactpersonen, bij een applicatie de contactpersonen daarvan;
- bij een dienst staan de contactpersonen van die dienst *(wens: Aanbod 16)*;
- ingelogde gebruikers van gemeenten, samenwerkingen en VNG zien van een contactpersoon de naam, het e-mailadres, het telefoonnummer en de functie;
- ieder ander ziet alleen de voornaam en achternaam van de contactpersonen van een aanbieder en van haar applicaties en diensten; de contactpersonen van een organisatie die alleen afnemer is, en van een gebruik, ziet hij niet.

Dat geldt ook voor exports en de API.

<dl><dd><small><em>Test</em>

- Bezoeker: open Leverancier Noord → *Website*, *Algemeen e-mailadres* en Sanne Berg, zonder haar e-mailadres.
- Pieter: open Leverancier Zuid → Joost Dijk, met `joost@test.example` en Productmanager.
- Joost: open Gemeente Oost → Geen website, e-mailadres of contactpersoon.
- Bezoeker: open Gemeente Dal → *Website*, *Algemeen e-mailadres* en Daan Visser, zonder zijn e-mailadres.
- Vera: open Gemeente West → *Website*, *Algemeen e-mailadres* en Wim Maas met zijn e-mailadres.

</small>
</dd></dl>

#### C22 Contactformulier versturen

Wie van een contactpersoon alleen de naam ziet, stuurt hem een bericht met het contactformulier bij die contactpersoon:

- de catalogus stuurt het bericht naar het e-mailadres van de contactpersoon;
- de afzender ziet dat e-mailadres niet.

<dl><dd><small><em>Test</em>

- Bezoeker: stuur Sanne Berg een bericht met het contactformulier bij Zaaksysteem → Haar e-mailadres is nergens te zien; het bericht staat in haar mailbox.

</small>
</dd></dl>

#### C23 Contactverzoeken volgen

De functioneel beheerder volgt de contactverzoeken:

- hij ziet het aantal contactverzoeken;
- kan een bericht niet worden bezorgd omdat het e-mailadres van de contactpersoon niet meer geldig is, dan krijgt hij een melding.

<dl><dd><small><em>Test</em>

- Fatima: bekijk het aantal contactverzoeken → Eén meer dan vóór Contactformulier versturen (C22).
- Testrapport: een bericht dat niet kan worden bezorgd, geeft de functioneel beheerder een melding.

</small>
</dd></dl>

### 6. De eigen organisatie presenteren (aanbod-beheerder; PvE 68, 70, 71)

Dekt: Contactpersonen per applicatie (PvE 70), Aanvullende informatie over de organisatie (PvE 71), Overzicht van aanbieders (PvE 68).

#### C24 Contactpersonen aanwijzen

De aanbod-beheerder wijst accounts van de eigen organisatie aan als contactpersoon:

- van de organisatie;
- van een of meer van haar applicaties;
- van een of meer van haar diensten *(wens: Aanbod 16)*.

Een organisatie, applicatie of dienst kan meer contactpersonen hebben.

<dl><dd><small><em>Test</em>

- Sanne: wijs Bas Kramer aan als contactpersoon van Leverancier Noord, Archiefpakket en Hosting Noord → Bas staat bij *Contactpersonen organisatie* van Noord, en bij Archiefpakket en Hosting Noord, naast Sanne.
- Sanne: zoek Pieter Bakker als contactpersoon → Hij is niet te kiezen.

</small>
</dd></dl>

#### C25 Organisatie beschrijven

De aanbod-beheerder legt bij de eigen organisatie vast, van elke soort organisatie:

- een korte beschrijving, platte tekst van ten hoogste 300 tekens, die in overzichten en zoekresultaten staat;
- een lange beschrijving met opmaak in Markdown: koppen, vet, cursief, lijsten en links;
- ondersteunende pagina's, zoals een support-portaal of handleiding, elk met een naam en een adres.

<dl><dd><small><em>Test</em>

- Sanne: vul bij Leverancier Noord een *Korte beschrijving* van 301 tekens in → Een foutmelding met het maximum.
- Sanne: vul een *Lange beschrijving* met een kop, een lijst en een link in → De organisatiepagina toont ze opgemaakt.
- Sanne: voeg de pagina Supportportaal toe met het adres `www.noord.example/support` → De link staat op de organisatiepagina.
- Bezoeker: zoek Noord → Het zoekresultaat toont de korte beschrijving.
- Daan: vul een *Korte beschrijving* in bij Gemeente Dal → Zij wordt opgeslagen.

</small>
</dd></dl>

#### C26 Organisatiepagina bekijken

De organisatiepagina van een aanbieder toont:

- in tabbladen haar applicaties, contactpersonen en koppelingen;
- een tabblad met haar diensten *(wens: Aanbod 14, 16)*;
- in het tabblad met koppelingen alleen de koppelingen waarvoor zij Werkt nu of Onderdeel van het product geeft, met dat ondersteuningsniveau; een koppeling met Niet ondersteund ziet daar alleen haar eigen aanbod-beheerder;
- de samenwerkingen en communities waarvan zij deelnemer of lid is;
- haar ondersteunende pagina's, als links.

<dl><dd><small><em>Test</em>

- Bezoeker: open Leverancier Zuid → *Applicaties en systeemsoftware*: Belastingsysteem; *Diensten*: Implementatie Zuid; *Contactpersonen organisatie*: Joost Dijk; *Communities*: Community Plein.
- Bezoeker: open het tabblad *Ondersteunde koppelingen* van Zuid → Koppeling 1 met Onderdeel van het product, koppeling 2 met Werkt nu.
- Daan: geef koppeling 2 het *Ondersteuningsniveau* Niet ondersteund en open Gemeente Dal → Koppeling 2 staat er, met Niet ondersteund.
- Bezoeker: open Gemeente Dal → Koppeling 2 staat er niet.

</small>
</dd></dl>

### 7. Deelname beëindigen (functioneel beheerder; PvE 64)

Dekt: Aanmeldingen beoordelen en activeren (PvE 64).

#### C27 Organisatie Inactief zetten

De functioneel beheerder zet een organisatie die Actief is op Inactief, en terug:

- bij Inactief zetten bevestigt hij, en geeft hij een reden, die verplicht is;
- zolang zij Inactief is, staat de reden bij haar, en alleen VNG ziet die;
- zolang zij Inactief is, zien alleen VNG en de gemeenten en samenwerkingen die haar aanbod gebruiken, haar; voor ieder ander staat zij niet in overzichten en zoekresultaten;
- haar aanbod en gebruik blijven bewaard;
- een gemeente of samenwerking die haar aanbod gebruikt, ziet in haar applicatieoverzicht dat de aanbieder inactief is.

<dl><dd><small><em>Test</em>

- Fatima: zet Leverancier Zuid op Inactief → Een waarschuwing, met een verplicht veld *Reden van Inactief*.
- Fatima: vul als reden Overgenomen in en bevestig → Zuid is Inactief, met de reden.
- Bezoeker: zoek Leverancier Zuid → Niet gevonden.
- Pieter: open het applicatieoverzicht van Gemeente Oost → Belastingsysteem, met de vermelding dat de aanbieder inactief is.
- Pieter: open Leverancier Zuid → Geen *Reden van Inactief*.
- Vera: open Leverancier Zuid → *Reden van Inactief*: Overgenomen.
- Fatima: zet Leverancier Zuid weer op Actief → De reden is weg.
- Bezoeker: zoek Leverancier Zuid → Gevonden.

</small>
</dd></dl>

#### C28 Organisatie verwijderen

De functioneel beheerder verwijdert een organisatie:

- vooraf ziet hij welke accounts daardoor worden verwijderd (Toegangsbeveiliging 81);
- wordt aanbod van haar nog gebruikt, doordat een gebruik of koppeling van een andere organisatie ernaar verwijst, dan blijft zij bestaan: VNG wordt registratiebeheerder van haar en van haar aanbod, met de vermelding *Gegevens bijgehouden door VNG*, en zij zijn niet meer publiek;
- ook een dienst van een andere organisatie die naar haar aanbod verwijst, telt als gebruik *(wens: Aanbod 16)*;
- aanbod van haar dat niet wordt gebruikt, kan hij dan verwijderen.

<dl><dd><small><em>Test</em>

- Fatima: verwijder Leverancier Oud → Een waarschuwing dat het account van Otto Blom wordt verwijderd.
- Fatima: bevestig → Leverancier Oud is weg, ook met het filter Inactief.
- Fatima: verwijder Leverancier Ver → Ver blijft, met *Gegevens bijgehouden door* VNG, net als Burgerloket.
- Bezoeker: zoek Leverancier Ver → Niet gevonden.
- Fatima: verwijder Afsprakenmodule → Zij is weg.

</small>
</dd></dl>

### 8. Organisaties samenvoegen (functioneel beheerder; PvE 65)

Dekt: Organisaties samenvoegen (PvE 65).

Na een overname van een leverancier of een gemeentelijke herindeling voegt de functioneel beheerder organisaties samen, zodat niemand aanbod en gebruik opnieuw hoeft in te voeren. De *oude organisatie* gaat op in de *resulterende organisatie*. Het geval Herindeling, met de ingangsdatum, wacht op de product owner (zie [Bij dit voorstel](#bij-dit-voorstel)).

#### C29 Organisaties kiezen

De functioneel beheerder kiest:

- een of meer oude organisaties;
- of zij opgaan in een bestaande of in een nieuwe organisatie.

<dl><dd><small><em>Test</em>

- Sanne: open Leverancier Noord → Je kunt niet samenvoegen.
- Fatima: start een samenvoeging en kies Leverancier Zuid als oude organisatie → Zuid is gekozen.
- Fatima: bekijk waarin Zuid kan opgaan → Een bestaande of een nieuwe organisatie.
- Fatima: kies Leverancier Noord → Noord is gekozen.

</small>
</dd></dl>

#### C30 Gegevens kiezen

De functioneel beheerder kiest welke gegevens blijven:

- per organisatiegegeven;
- per applicatie of koppeling die meer dan een van de organisaties gebruikt: de gegevens van het gebruik;
- per dienst die meer dan een van de organisaties afneemt: de gegevens van het gebruik *(wens: Aanbod 17)*.

<dl><dd><small><em>Test</em>

- Fatima: bekijk de gegevens waaruit je kiest → *Website* en *Algemeen e-mailadres* staan er van Noord en van Zuid.
- Fatima: kies de *Website* van Zuid → `www.zuid.example` is gekozen.
- Fatima: kies het *Algemeen e-mailadres* van Noord → `info@noord.example` is gekozen.
- Dubbel gebruik volgt met het geval Herindeling (wacht op de product owner).

</small>
</dd></dl>

#### C31 Samenvoegen bevestigen

De functioneel beheerder bevestigt het samenvoegen:

- eerst ziet hij een waarschuwing met het aantal applicaties, gebruiken, accounts en koppelingen dat meegaat;
- pas als hij bevestigt, voegt de catalogus samen.

<dl><dd><small><em>Test</em>

- Fatima: ga naar de waarschuwing → Er gaan 1 applicatie, geen eigen gebruik, 1 gebruiker en 2 koppelingen mee.
- Fatima: annuleer en zoek Leverancier Zuid → Zuid bestaat nog.
- Fatima: doorloop Organisaties kiezen (C29) en Gegevens kiezen (C30) opnieuw en bevestig → Je ziet dat Zuid is samengevoegd met Noord.

</small>
</dd></dl>

#### C32 Resulterende organisatie bekijken

Na het samenvoegen heeft de resulterende organisatie:

- de gekozen gegevens, en de deelname als aanbieder en afnemer van alle samengevoegde organisaties;
- het aanbod: software en de ondersteuning van koppelingen;
- de diensten die zij aanboden *(wens: Aanbod 14, 16)*;
- het gebruik, met elke applicatie en koppeling één keer;
- het gebruik van diensten, met elke dienst één keer *(wens: Aanbod 17)*;
- de samenwerkingen, communities, documenten en overeenkomsten, ook de documenten en overeenkomsten van elk gebruik dat dubbel was;
- alle andere relaties: geen enkele verwijst nog naar de oude organisatie *(automatisch)*.

<dl><dd><small><em>Test</em>

- Fatima: open Leverancier Noord → *Website* is `www.zuid.example`, *Algemeen e-mailadres* is `info@noord.example`.
- Fatima: bekijk *Applicaties en systeemsoftware* → Zaaksysteem, Archiefpakket en Belastingsysteem.
- Fatima: bekijk *Diensten* → Hosting Noord en Implementatie Zuid.
- Fatima: bekijk *Ondersteunde koppelingen* → Koppelingen 1 en 2, elk één keer.
- Fatima: bekijk *Communities* en *Documenten* → Community Plein en Certificaat Zuid.

</small>
</dd></dl>

#### C33 Oude organisatie opzoeken

Na het samenvoegen:

- is de oude organisatie verdwenen uit de catalogus, en is zij niet Inactief;
- opent haar link de resulterende organisatie;
- verwijst haar organisatie-ID naar de resulterende organisatie *(automatisch)*.

<dl><dd><small><em>Test</em>

- Fatima: zoek Leverancier Zuid → Zij is er niet, ook niet met *Registratiestatus* Inactief.
- Fatima: open de link naar Leverancier Zuid die je vóór Samenvoegen bevestigen (C31) bewaarde → Leverancier Noord opent.

</small>
</dd></dl>

### 9. Verder werken na het samenvoegen (gebruikers van de oude organisatie; PvE 65, 81)

Dekt: Organisaties samenvoegen (PvE 65), Altijd gekoppeld aan een organisatie (PvE 81).

#### C34 Inloggen

Een gebruiker van de oude organisatie werkt verder:

- hij logt in met hetzelfde e-mailadres, hetzelfde wachtwoord en dezelfde tweede factor;
- zijn account hoort bij de resulterende organisatie, met dezelfde gebruikersrollen;
- waarvoor hij contactpersoon was, is hij dat nog;
- hoorde zijn account al bij meer van de samengevoegde organisaties, dan ziet hij de resulterende organisatie één keer, met al zijn gebruikersrollen.

<dl><dd><small><em>Test</em>

- Joost: log in zoals vóór het samenvoegen → Inloggen lukt.
- Joost: bekijk *Organisaties* en *Rollen* → Alleen Leverancier Noord, met de rol Aanbod-beheerder.
- Joost: bekijk *Contactpersoon voor* → Leverancier Noord en Belastingsysteem.
- Testrapport: een gebruiker die bij beide organisaties hoorde, ziet Noord één keer, met al zijn rollen.

</small>
</dd></dl>

#### C35 Ondersteuning van een koppeling bekijken

Gaven de samengevoegde aanbieders elk een ondersteuningsniveau voor dezelfde koppeling, dan toont de koppeling er één:

- waren de niveaus gelijk, dan blijft dat niveau, zonder keuze;
- waren zij verschillend, dan geldt voorlopig het laagste en krijgt de aanbod-beheerder een signaal in zijn werkvoorraad.

<dl><dd><small><em>Test</em>

- Joost: open koppeling 1 → Onder *Ondersteuning door aanbieders* heeft Leverancier Noord het *Ondersteuningsniveau* Onderdeel van het product.
- Joost: open koppeling 2 → Daar heeft Leverancier Noord het *Ondersteuningsniveau* Werkt nu.
- Joost: open je werkvoorraad → Er is een signaal voor koppeling 2, niet voor koppeling 1.

</small>
</dd></dl>

#### C36 Ondersteuningsniveau van een koppeling kiezen

Waren de ondersteuningsniveaus van de samengevoegde aanbieders verschillend:

- de aanbod-beheerder van de resulterende organisatie kiest welk niveau blijft;
- de functioneel beheerder kan dat niet.

<dl><dd><small><em>Test</em>

- Fatima: open koppeling 2 → Je kunt het *Ondersteuningsniveau* van Leverancier Noord niet kiezen.
- Joost: kies bij koppeling 2 het *Ondersteuningsniveau* Onderdeel van het product → De koppeling toont dat ondersteuningsniveau.
- Joost: open je werkvoorraad → Het signaal is weg.

</small>
</dd></dl>

#### C37 Interne gegevens van een gebruik bekijken

De gebruik-beheerder van de resulterende organisatie ziet bij een gebruik de interne notities en de interne documenten van de oude organisaties, ook als het gebruik dubbel was.

<dl><dd><small><em>Test:</em> volgt met het geval Herindeling (wacht op de product owner).</small></dd></dl>

### Nog niet ingedikt (PvE 65, 66)

Deze criteria blijven staan zoals in de specificatie, tot de product owner de werkwijze bij een herindeling kiest (zie [Bij dit voorstel](#bij-dit-voorstel)).

- **65-O10** De functioneel beheerder bepaalt de ingangsdatum van een samenvoeging en kan haar vooraf vastleggen, zoals bij een aangekondigde herindeling; tot die datum blijven de organisaties ongewijzigd. Het signaal van een herindeling: zie 66.
- **66-O12** De functioneel beheerder bepaalt de ingangsdatum van een wijziging en kan haar vooraf vastleggen.

## Bij dit voorstel

Voor de product owner; vervalt na akkoord. Voorstel van 2026-12-16 bij de [specificatie](../../specificaties/eisen/organisatie.md), met de besluiten over de [testbevindingen](../../testbevindingen/organisatie-testronde-1-feedback.md) van die dag: 9 eisen, van 130 naar 37 criteria in 9 clusters; 2 criteria blijven staan tot de keuze over de herindeling. Het proefvoorstel van PvE 65 is opgegaan in de clusters 8 en 9: zijn codes C1–C10 heten nu C29–C37, en Ingangsdatum kiezen (C3) is weer 65-O10.

**Wacht op de product owner**

- [Hoe het gebruik bij een herindeling overgaat](../../testbevindingen/organisatie-testronde-1-feedback.md#hoe-gaat-het-gebruik-bij-een-herindeling-over-naar-de-nieuwe-gemeente): vooraf overnemen (werkwijze A) of samenvoegen op de ingangsdatum (werkwijze B). Na de keuze worden Ingangsdatum (65-O10) en Ingangsdatum van een wijziging (66-O12) criteria, en volgen de testregels van het geval Herindeling. Bij A komen er criteria bij voor het aanvinken en overnemen; bij B vervalt voor een herindeling de keuze bij dubbel gebruik in Gegevens kiezen (C30).
- [Een aanmelding samenvoegen met een bestaande organisatie](../../todo.md#organisatie): krijgt de aanmelder toegang tot een organisatie die al accounts heeft? Raakt Aanmelding samenvoegen met een bestaande organisatie (C12); voor een organisatie die een derde registreerde, is het besloten.

**Vragen die de bouw blokkeren**

Aangehouden door de redacteur (2026-12-16), met alle vragen over samenvoegen: 1 tot en met 8.

1. **Interne gegevens bij dubbel gebruik (C37).** Een gebruik heeft één interne notitie en één IBP-risicoanalyse. Wat blijft er als twee gebruiken één worden? De functioneel beheerder mag deze gegevens niet zien (PvE 79) en kan dus niet kiezen.
   - Advies: alles gaat mee, bij elk samenvoegen van gemeenten of samenwerkingen. De notities komen onder elkaar, met de naam van de oude organisatie; de gebruik-beheerder ruimt op.
2. **Welke organisaties samen mogen (C29).** Mag een gemeente opgaan in een leverancier, of een organisatie in een die Inactief is? Dan kan het gebruik niet mee (GIV-Gemeenten, R1), of verliezen gebruikers hun rechten.
   - Advies: nee. Alleen organisaties van dezelfde soort, en de resulterende organisatie is Actief.
3. **Samenvoegen tot een nieuwe organisatie (C29, C30).** Moet je tijdens het samenvoegen een nieuwe organisatie kunnen maken? VNG kan haar ook eerst opvoeren (Organisatie opvoeren, C14).
   - Advies: nee, eerst opvoeren en dan samenvoegen. Dat scheelt een tweede formulier.
4. **Wie iets registreerde (C32).** Wie staat als registrerende organisatie bij software, diensten en koppelingen van de oude organisatie? Volgens het GIV-Gemeenten verandert dat nooit, maar de oude organisatie verdwijnt.
   - Advies: de resulterende organisatie, als uitzondering in het GIV-Gemeenten.

**Vragen waarbij de bouw met het advies verder kan**

5. **Een vastgelegde samenvoeging (65-O10).** Kan de functioneel beheerder haar tot de ingangsdatum wijzigen of annuleren, en gaat zij daarna vanzelf in? En wat blijft er bij dubbel gebruik dat intussen ontstaat? *(Aangehouden.)*
   - Advies: ja, op beide. Bij nieuw dubbel gebruik blijven de laatst gewijzigde gegevens.
6. **Bericht aan gebruikers (C34).** Krijgen de gebruikers van de oude organisatie bericht? De eis noemt het niet; bij het samenvoegen van applicaties (PvE 9) krijgen afnemers wel een melding. *(Aangehouden.)*
   - Advies: ja, per e-mail, zodat zij weten waarom zij bij een andere organisatie horen.
7. **Dubbele gegevens zonder keuze (C34, C35).** Wat blijft er als bij een gelijk ondersteuningsniveau de bevestigingsdatum en toelichting verschillen, of als een gebruiker bij beide organisaties een andere functie had? *(Aangehouden.)*
   - Advies: de meest recente datum met haar toelichting, en de functie bij de resulterende organisatie.
8. **Wat telt als gebruik in de waarschuwing (C31).** Telt bij een leverancier het gebruik van haar applicaties door afnemers, of alleen haar eigen gebruik? Dat laatste heeft zij niet. *(Aangehouden.)*
   - Advies: toon beide apart. Het eerste zegt hoeveel afnemers het samenvoegen merken.

**Besloten door de redacteur (2026-12-16), met het advies**

- **Welke organisaties het naamveld toont (C2).** Alleen wat een bezoeker mag zien; aanbieders die een derde registreerde, ziet de functioneel beheerder als mogelijke dubbele registratie (C10). Aanbod 6-O10 wijzigt mee bij het overnemen.
- **Wat de beheerder van een organisatie zelf wijzigt (C16).** Alle organisatiegegevens, behalve de soort organisatie, de deelname en de registratiestatus.
- **Deelname intrekken (C15).** Alleen als er geen gebruik of aanbod meer is.
- **Contactgegevens van een gemeente die aanbieder is (C21).** De deelname beslist: van een aanbieder zijn ze publiek, ook bij een gemeente of samenwerking (R19).
- **Wat het overzicht van afnemers toont (C20).** Naam, soort organisatie en het aantal applicaties in gebruik.
- **Zoeken op documenttype en overeenkomsttype (C19).** Filters in het overzicht van aanbieders; de open vraag bij 68 vervalt.

**Aangevuld uit andere eisen en het GIV-Gemeenten**

| Aanvulling | Bron |
|---|---|
| Afnemer is alleen een gemeente of samenwerking: Organisatie opvoeren (C14) | [GIV-Gemeenten, Organisatie](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie), R1 |
| Een ontbrekende aanbieder is een leverancier of community: Ontbrekende aanbieder registreren (C18) | Alleen de functioneel beheerder voert gemeenten en samenwerkingen op (63-O22) |
| Organisatiegegevens wijzigen (C16): de beheerder de eigen organisatie, de functioneel beheerder elke; een onvolledige gemigreerde organisatie vult hij aan | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), *Beheren organisaties*; Data-migratie 30 (63-O11) |
| VNG ziet de contactgegevens zoals een afnemer: Contactgegevens bekijken (C21) | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), 79-O20 |
| Ook een dienst heeft contactpersonen *(wens: Aanbod 16)*: Contactpersonen aanwijzen (C24) | [GIV-Gemeenten, Aanbod](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod): Dienst *heeft contactpersoon*; [Toegangsbeveiliging 78](../../specificaties/eisen/toegangsbeveiliging.md#78-collegas-toegang-geven), 78-O20 |
| Ook de communities waarvan de organisatie lid is: Organisatiepagina bekijken (C26) | [GIV-Gemeenten, Organisatie](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie): *is lid van* |
| Eerst de waarschuwing, dan de bevestiging: Samenvoegen bevestigen (C31) | [Vormgeving en componenten](../../specificaties/eisen/ux-vormgeving.md#meldingen-en-bevestigen), *Ingrijpende handelingen*, noemt samenvoegen als voorbeeld |
| De deelname van alle samengevoegde organisaties: Resulterende organisatie bekijken (C32) | [GIV-Gemeenten, Organisatie](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie): alleen een aanbieder heeft aanbod, alleen een afnemer gebruik |
| Ook een dubbel gebruikte dienst of koppeling wordt één gebruik: Gegevens kiezen (C30), Resulterende organisatie bekijken (C32) | [GIV-Gemeenten, Gebruik](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik): één gebruik per applicatie, dienst of koppeling |
| Documenten en overeenkomsten gaan ook bij een overname mee: Resulterende organisatie bekijken (C32) | [GIV-Gemeenten, Documentatie](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie): beide zijn relaties van een organisatie |
| Een account dat bij meer van de organisaties hoorde, krijgt één accountkoppeling met alle gebruikersrollen: Inloggen (C34) | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten): een accountkoppeling heeft een of meer gebruikersrollen |

**Getoetst aan**

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: regels R1, R2, R8, R9, R15, R19 en de relaties van Organisatie, Aanbod, Gebruik, Documentatie en Toegangsbeveiliging | Vragen 1–4 en 7, het besluit over contactgegevens; zes aanvullingen |
| [UX-teksten](../../specificaties/eisen/ux-teksten.md), uit het GIV-Gemeenten gegenereerd | Bij het overnemen te herstellen in het model: de deelname heet daar *(niet verplicht)*, maar is verplicht behalve bij een koepelorganisatie (63-O10, R2); het veld *Behoort tot* bij een afnemer vervalt (66-O5); de uitleg bij *Soort organisatie* mist de rechtsvormen (63-O34) en de gemeente |
| Toegangsbeveiliging 78, 80 en 81 | Dubbel met dit voorstel, te laten vervallen in pakket 2: 78-O20 (Contactpersonen aanwijzen, C24), 80-O10 (Aanmelding bekijken, C6). Hier vervallen: 70-O3, O4 en O11, die 78-O21, O23, O36 en O37 herhalen. 80-O8 en 81-O4, O9 en O10 blijven in pakket 2 |
| Aanbod 1, 6 en 10; Gebruik 33 | Besluit over het naamveld, met een wijziging van Aanbod 6-O10; ontbrekende applicaties en het in beheer nemen van aanbod (Aanbod 6-O11) blijven in pakket 3 |
| Autorisatiematrix (PvE 79) | Vraag 1, de besluiten over wijzigen en contactgegevens; twee aanvullingen |
| Wat overal geldt: UX 88 met zijn richtlijnen, 90, 92; data-migratie (PvE 30) | Vervallen als dubbel: verplichte velden en *(niet verplicht)* (63-O31 deels, 64-O2), uitleg over wat niet te kiezen is (63-O4 deels), spam (63-O29 deels); de migratie (63-O11) staat bij 30. Een oud organisatie-ID in de API staat al in de [todo](../../todo.md) |
| [Testbevindingen](organisatie-testbevindingen.md) van 2026-12-09 en 2026-12-14 | In stap 3 verwerkt in de specificatie; werken vóór de ingangsdatum wacht op de werkwijze bij een herindeling |
| De testdatabase | Aangevuld: account Bas Kramer, applicatie Afsprakenmodule, het gebruik van Burgerloket door Gemeente West, en de invoer van de tests |

**Van oud naar nieuw**

| Oud | Nieuw |
|---|---|
| Eén formulier (63-O1) | Organisatiegegevens invullen (C4), Organisatie opvoeren (C14) |
| Eén soort (63-O2), Soorten per formulier (63-O3), Zelf aanmelden (63-O20), Programma en project (63-O8), Open source (63-O9) | Soort organisatie kiezen (C3), Organisatie opvoeren (C14); O8, O9 en O20 vervallen: dubbel, alleen de genoemde soorten zijn te kiezen |
| Uitleg per soort (63-O4) | Soort organisatie kiezen (C3); geen uitleg over wat niet te kiezen is, vervalt: dat geldt overal ([Teksten](../../specificaties/eisen/ux-formulier-richtlijnen.md#teksten)) |
| Community van alleen gemeenten (63-O5) | Organisatiegegevens invullen (C4) |
| Deelname los van de soort (63-O6), Gemeente aanbieder en afnemer (63-O7) | Organisatie opvoeren (C14), Deelname wijzigen (C15) |
| Verplichte gegevens (63-O10) | Organisatiegegevens invullen (C4), Organisatie opvoeren (C14) |
| Gemigreerde organisatie (63-O11) | Organisatiegegevens wijzigen (C16); de rest staat bij Data-migratie 30 |
| Organisatie-ID (63-O13), Geen KvK-nummer (63-O14), Organisatie- en persoonsgegevens apart (63-O15), Aanvullende vragen (63-O18, O19) | Organisatiegegevens invullen (C4) |
| Meer gebruikers later (63-O16), Wijziging van aanspreekpunt (63-O17) | Vervallen: dubbel met de accountkoppeling in het GIV-Gemeenten en met Toegangsbeveiliging 78 (O3, O20) |
| Aanbieder bij aanmelding (63-O21) | Soort organisatie kiezen (C3) |
| Alleen de functioneel beheerder voert gemeenten en samenwerkingen op (63-O22) | Soort organisatie kiezen (C3), Organisatie opvoeren (C14) |
| Weigeren bij een bestaande naam (63-O25), Zoeken in het naamveld (63-O26) | Organisatie zoeken (C2) |
| Bewaren na insturen (63-O27), E-mailadres bevestigen (63-O29), Ontvangen (63-O35), Ter beoordeling (63-O32), Na 7 dagen verwijderd (63-O39) | Aanmelding insturen (C5); de e-mail na goedkeuring: Aanmelding activeren (C11); niet bevestigd: Verstuurde uitnodigingen bekijken (C9); spam vervalt: dat geldt overal (Niet-functioneel 92) |
| Aanmelding inzien (63-O28) | Aanmelding bekijken (C6) |
| Stappen (63-O30), Intro (63-O33), Samenwerking via VNG (63-O36) | Aanmeldformulier openen (C1); O36 is dubbel met O33 |
| Niet verplichte velden en toelichting (63-O31) | Organisatiegegevens invullen (C4); *(niet verplicht)* vervalt: dat geldt overal ([Formulieropbouw](../../specificaties/eisen/ux-formulier-richtlijnen.md#formulieropbouw)) |
| Rechtsvormen (63-O34) | Soort organisatie kiezen (C3) |
| Aanmelder is contactpersoon (63-O37) | Organisatiegegevens invullen (C4), Aanmelding activeren (C11) |
| Statussen (64-O1) | Vervalt: de waarden staan in het GIV-Gemeenten; de overgangen in Aanmelding insturen (C5), Aanmelding activeren (C11) en Organisatie Inactief zetten (C27) |
| Alleen insturen met verplichte gegevens (64-O2) | Vervalt: dat geldt overal ([Validatie en foutmeldingen](../../specificaties/eisen/ux-formulier-richtlijnen.md#validatie-en-foutmeldingen)) |
| Insturen en bevestigen (64-O3) | Aanmelding insturen (C5); dubbel met 63-O32 |
| Actief en Inactief zetten (64-O4) | Organisatie Inactief zetten (C27) |
| Overzicht (64-O5), Opent met Ter beoordeling (64-O8) | Organisaties overzien (C7) |
| Werkvoorraad (64-O6), Wekelijkse e-mail (64-O7) | Werkvoorraad met aanmeldingen bekijken (C8) |
| Controle vóór activering (64-O9), Mogelijke dubbelen (64-O10), Wijzigen (64-O13) | Aanmelding beoordelen (C10); O9 is dubbel met O10 |
| Aanbieders beoordeeld (64-O11) | Vervalt: dubbel met Aanmelding beoordelen (C10) en Aanmelding activeren (C11) |
| Activeren (64-O12), Pas daarna zichtbaar (64-O20), Ter beoordeling niet zichtbaar (64-O21) | Aanmelding activeren (C11) |
| Samenvoegen met een bestaande organisatie (64-O13) | Aanmelding samenvoegen met een bestaande organisatie (C12) |
| Afwijzen (64-O14), Logging van een afwijzing (64-O15) | Aanmelding afwijzen (C13) |
| Verstuurde uitnodigingen (64-O24) | Verstuurde uitnodigingen bekijken (C9) |
| Verwijderen (64-O16, O17, O18, O19) | Organisatie verwijderen (C28) |
| Inactief zichtbaar voor (64-O22), Inactieve aanbieder in het landschap (64-O23) | Organisatie Inactief zetten (C27) |
| Samenvoegen met bestaande (65-O1), Samenvoegen tot nieuwe (65-O2) | Organisaties kiezen (C29) |
| Aanbod en gebruik mee (65-O3) | Resulterende organisatie bekijken (C32) |
| Ondersteuningsniveau van een koppeling (65-O4) | Ondersteuning van een koppeling bekijken (C35), Ondersteuningsniveau van een koppeling kiezen (C36) |
| Accounts mee en blijven inloggen (65-O5) | Inloggen (C34) |
| Overige relaties mee (65-O6) | Resulterende organisatie bekijken (C32); contactpersonen: Inloggen (C34); notities en interne documenten: Interne gegevens van een gebruik bekijken (C37) |
| Keuze van organisatiegegevens (65-O7) | Gegevens kiezen (C30) |
| Eén gebruik per applicatie (65-O8) | Gegevens kiezen (C30), Resulterende organisatie bekijken (C32) |
| Oude organisatie verdwijnt (65-O9) | Oude organisatie opzoeken (C33) |
| Ingangsdatum (65-O10) | Blijft staan tot de keuze over de herindeling |
| Waarschuwing met aantallen (65-O11) | Samenvoegen bevestigen (C31) |
| Alle soorten (66-O1), Deelname bij gemeente of samenwerking (66-O2), Werkwijze (66-O3), Contactpersoon is een account (66-O4), Sector impliciet (66-O5), Accounts aanmaken (66-O8) | Organisatie opvoeren (C14); O2 ook Deelname wijzigen (C15) |
| Gemeente wordt aanbieder (66-O6), Soort en ID blijven (66-O7) | Deelname wijzigen (C15) |
| Met de hand (66-O9), Vergelijken met het register (66-O10), Samenwerkingen (66-O11) | Signaal uit het register bekijken (C17) |
| Ingangsdatum van een wijziging (66-O12) | Blijft staan tot de keuze over de herindeling |
| Wie registreert (67-O1), Registratiebeheerder derde (67-O2), Open source community (67-O4) | Ontbrekende aanbieder registreren (C18) |
| Applicaties voor die aanbieder (67-O3) | Vervalt: staat bij Aanbod 10 (O1, O3) |
| Wie haar ziet (67-O5), Wie haar uitnodigt (67-O6) | Vervallen: alleen een verwijzing, naar Toegangsbeveiliging 79 en Aanbod 10 |
| Later zelf aanmelden (67-O7) | Aanmelding samenvoegen met een bestaande organisatie (C12) |
| Geen contactpersoon (67-O8) | Ontbrekende aanbieder registreren (C18), Aanmelding samenvoegen met een bestaande organisatie (C12) |
| Overzicht voor iedereen (68-O1), Selecteren (68-O2), Kolommen (68-O3), Elke soort (68-O4), Filter op soort (68-O9), Documenten en overeenkomsten (68-O10, O11, O12) | Aanbieders zoeken (C19); O2 ook Organisatiepagina bekijken (C26) |
| Contactgegevens per soort gebruiker (68-O5, O6, O7), Contactpersonen van de organisatie (68-O8) | Contactgegevens bekijken (C21) |
| Welke organisaties zichtbaar (68-O13) | Vervalt: alleen een verwijzing, naar 64 en Toegangsbeveiliging 79 |
| Overzicht (69-O1), Selecteren (69-O2), Rol (69-O3), Afnemers (69-O4), Filters (69-O5) | Afnemers zoeken (C20); O3 staat ook in de autorisatiematrix |
| Welke organisaties zichtbaar (69-O6) | Vervalt: alleen een verwijzing, naar 64 |
| Meer contactpersonen (70-O1), Aan applicaties koppelen (70-O2) | Contactpersonen aanwijzen (C24) |
| Account zonder naam (70-O3), Accountkoppeling ingetrokken (70-O4), Zichtbaarheid op het formulier (70-O11) | Vervallen: dubbel met Toegangsbeveiliging 78 (O21, O36, O37, O23) |
| Contactpersoon bij de applicatie (70-O5), Wie wat ziet (70-O6, O7) | Contactgegevens bekijken (C21) |
| Contactformulier (70-O8) | Contactformulier versturen (C22) |
| Aantal contactverzoeken (70-O9), Ongeldig e-mailadres (70-O10) | Contactverzoeken volgen (C23) |
| Korte en lange beschrijving (71-O1, O2, O3), Elke aanbieder (71-O9) | Organisatie beschrijven (C25) |
| Ondersteunende pagina's (71-O8) | Organisatie beschrijven (C25), Organisatiepagina bekijken (C26) |
| Tabbladen (71-O4), Koppelingen (71-O5), Samenwerkingen en communities (71-O7) | Organisatiepagina bekijken (C26) |
| Contactpersonen niet op de organisatiepagina (71-O6) | Contactgegevens bekijken (C21); dubbel met 71-O4 en 68-O8 |
| Geen KvK-nummer (71-O10) | Vervalt: dubbel met Organisatiegegevens invullen (C4) |
