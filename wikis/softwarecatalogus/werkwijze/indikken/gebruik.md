# Gebruik (PvE 31–46)

Een gemeente of samenwerking legt vast welke applicaties en koppelingen zij gebruikt, en deelt die kennis met andere gemeenten. Aanbieders geven aan hoe zij een koppeling ondersteunen.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen buiten het pakket waarop een criterium steunt. Het advies geldt voor de hele specificatie, zoals in [Organisatie](organisatie.md#pve-eisen-en-wensen).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 31 | Het eigen applicatieoverzicht filteren | Eis | 6 | |
| 32 | Zoeken en filteren in al het gebruik | Eis | 6 | |
| 33 | Gluren bij de buren | Eis | 6 | |
| 34 | Afnemers en vergelijkbare applicaties bij een applicatie | Eis | 6 | |
| 35 | Applicaties toevoegen aan het applicatieoverzicht | Eis | 1 | |
| 36 | Contractinformatie | Eis | 1 | |
| 37 | Alle informatie over de eigen applicaties | Eis | 1 | |
| 38 | Voorgestelde gebruiken bevestigen | Eis | Geen: staat bij Gebruik voorstellen en Voorgesteld gebruik bevestigen of afwijzen ([Aanbod vastleggen](aanbod-vastleggen.md) C24, C25) | |
| 39 | Een samenwerking registreert voor haar gemeenten | Eis | 2 | |
| 40 | Koppelingen registreren | Eis | 3, 4, 5 | |
| 41 | Standaard en toelichting bij een koppeling | Eis | 1, 3, 4, 5 | |
| 42 | Statistieken over het eigen applicatieoverzicht | Eis | 7 | |
| 43 | Advies met AI over het eigen landschap | Wens | 7 | Los te trekken: niets steunt erop |
| 44 | Gegevens uitwisselen met externe bronnen | Wens | 8 | Los te trekken: niets steunt erop. Downloaden kan dan nog (Aanbod 12a, Eis), en uitwisselen via de API ook (API 105 en 107, Eis) |
| 45 | Koppelingendiagram | Wens | 5 | Los te trekken: niets steunt erop |
| 46 | Applicaties beoordelen | Wens | Nog niet ingedikt | Los te trekken: niets steunt erop |
| Aanbod 13 | Importeren uit een spreadsheet | Wens | C33 | Los te trekken met reparatie: vooraf zien wat er verandert en de melding van fouten komen dan in C33 |
| Aanbod 15 | Waar een gebruikte applicatie draait | Wens (advies: Eis) | C24, C30 | Verweven: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen); zonder vervallen de filters en de statistiek over hosting |
| Aanbod 16 | Diensten bij een applicatie | Wens (advies: Eis) | C15 | Verweven: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen) |
| Aanbod 17 | Afgenomen diensten registreren | Wens | C1, C2, C7, C9, C24, C27, C30, C32 | Los te trekken met reparatie: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen); hier vervallen de zinnen over een afgenomen dienst |
| Aanbod 21 | Applicaties vergelijken | Wens | C29 | Los te trekken met reparatie: naast elkaar zetten vervalt |
| Beheren content en configuratie 26 | Beginschermen per rol | Wens | C8, C10, C11, C15, C16, C18 | Los te trekken met reparatie, zoals bij [Organisatie](organisatie.md#pve-eisen-en-wensen): de werkvoorraad blijft eis |

De overige wensen zijn los te trekken: geen criterium van dit pakket steunt erop.

## Acceptatiecriteria

Een criterium is de eis, voor bouwer en product owner. De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../../specificaties/testdatabase/testdatabase.md) en de labels uit [UX-teksten](../../specificaties/eisen/ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

Het *applicatieoverzicht* is al het gebruik van één gemeente of samenwerking, ook wat een samenwerking voor een gemeente registreerde. Alleen een gemeente of samenwerking heeft gebruik. Wat een gebruik-beheerder voor de eigen organisatie doet, kan een functioneel beheerder voor elke gemeente en samenwerking, behalve bij interne gegevens: die ziet hij niet.

### 1. Het applicatieoverzicht bijhouden (gebruik-beheerder; PvE 35, 36, 37, 41)

Dekt: Applicaties toevoegen aan het applicatieoverzicht (PvE 35), Contractinformatie (PvE 36), Alle informatie over de eigen applicaties (PvE 37), Standaard en toelichting bij een koppeling (PvE 41).

#### C1 Applicatie toevoegen

De gebruik-beheerder voegt een applicatie toe aan het applicatieoverzicht van de eigen organisatie:

- dat begint met één handeling, bij elke applicatie in een zoekresultaat, in een overzicht en op haar eigen pagina; systeemsoftware en een dienst *(wens: Aanbod 17)* voegt hij net zo toe;
- de applicatie en de aanbieder zijn dan ingevuld;
- heeft zijn organisatie al een gebruik van de applicatie, dan meldt de catalogus dat, en opent hij dat gebruik; een tweede is er niet;
- registreerde een samenwerking het gebruik voor zijn gemeente, dan waarschuwt de catalogus, en kan hij doorgaan;
- is de applicatie niet meer leverbaar, dan waarschuwt de catalogus, met de aanbieder, de datum en dat hij het gebruik toch kan registreren.

<dl><dd><small><em>Test</em>

- Ria: zoek Servicebus en zoek een manier om haar toe te voegen → Die is er niet.
- Pieter: voeg vanuit de zoekresultaten Zaaksysteem toe → Een melding dat Gemeente Oost het al gebruikt; je kunt dat gebruik openen.
- Wim: kies Gemeente West en voeg Belastingsysteem toe → Een waarschuwing dat Samenwerking Ring het al voor West registreerde; annuleer.
- Pieter: zoek Archiefpakket, toon ook wat niet meer leverbaar is, en voeg het toe → Archiefpakket en Leverancier Noord zijn ingevuld, met een waarschuwing dat Leverancier Noord het sinds 1 jaar niet meer levert en dat je het toch kunt registreren.

</small>
</dd></dl>

#### C2 Gebruik beschrijven

De gebruik-beheerder legt vast hoe zijn organisatie de software gebruikt:

- verplicht zijn de gebruiksstatus en waarvoor zij de software gebruikt: minstens één referentiecomponent bij een applicatie, minstens één technologiecomponent bij systeemsoftware, uit die waarvoor de aanbieder haar geschikt opgaf;
- als hij wil, kiest hij de versies, de datum waarop de status inging of ingaat, en contactpersonen;
- kiest hij een versie met einde ondersteuning, dan waarschuwt de catalogus; de gebruiksstatus bepaalt hij altijd zelf;
- zonder versie hoeft hij bij een upgrade niets te wijzigen.

De titel van het formulier en van de pagina zegt wat het gebruik betreft: een applicatie, een koppeling of een dienst *(wens: Aanbod 17)*.

<dl><dd><small><em>Test</em>

- Pieter: open bij Archiefpakket de keuzelijst van *Gebruikt voor* → Alleen Archiefbeheercomponent.
- Pieter: kies *Status van het gebruik* In productie en sla op zonder *Gebruikt voor* → Een foutmelding: kies er minstens één.
- Pieter: kies Archiefbeheercomponent, en bij *Versies in gebruik* 1.0 → Een waarschuwing dat versie 1.0 niet meer wordt ondersteund.
- Pieter: sla op → Archiefpakket staat in het applicatieoverzicht van Gemeente Oost, met In productie.
- Pieter: wijzig bij Belastingsysteem *Status van het gebruik* in In productie, met bij *Datum waarop de status ingaat* vandaag → Opgeslagen.
- Systeemsoftware is nog niet te testen: in de GEMMA-release van 2026-10-02 zijn de technologiecomponenten in ontwikkeling, en zulke concepten toont de catalogus niet.

</small>
</dd></dl>

#### C3 BIV-classificatie vastleggen

De gebruik-beheerder schat bij een gebruik de beschikbaarheid, de integriteit en de vertrouwelijkheid in, elk als laag, midden of hoog. Andere gemeenten en samenwerkingen en VNG zien de classificatie.

<dl><dd><small><em>Test</em>

- Pieter: kies bij het gebruik van Zaaksysteem bij *BIV-classificatie: Beschikbaarheid* Hoog en sla op → Opgeslagen; de andere twee mogen leeg blijven.
- Wim: open in het applicatieoverzicht van Gemeente Oost het gebruik van Zaaksysteem → *BIV-classificatie: Beschikbaarheid* Hoog.

</small>
</dd></dl>

#### C4 Interne gegevens en documenten vastleggen

De gebruik-beheerder legt bij een gebruik vast wat niet in de andere gegevens past:

- een interne notitie;
- risico's voor informatiebeveiliging en privacy, en maatregelen;
- documenten, als link of als bestand; per document kiest hij of het gedeeld wordt met andere gemeenten en samenwerkingen of intern is, en zonder keuze is het intern.

De notitie, de risico's, de maatregelen en de interne documenten ziet alleen de eigen organisatie. Al het andere van een gebruik zien ook andere gemeenten en samenwerkingen en VNG; voor een overeenkomst geldt Contractinformatie bekijken (C6). Dat geldt ook voor exports en API's.

<dl><dd><small><em>Test</em>

- Pieter: voeg bij het gebruik van Zaaksysteem een document toe, met *Documentnaam* Beheerplan Oost, *Soort document* Overig, een *Link* en *Delen met andere afnemers?* Ja → Het staat bij *Documenten*, naast DPIA Oost.
- Ria: open het gebruik van Zaaksysteem → Beide documenten, de *Interne notitie* en het risico.
- Wim: open in het applicatieoverzicht van Gemeente Oost het gebruik van Zaaksysteem → Beheerplan Oost; geen DPIA Oost, *Interne notitie*, risico of maatregel.
- Fatima: open hetzelfde gebruik → Hetzelfde als Wim.

</small>
</dd></dl>

#### C32 Toelichting bij het gebruik geven

De gebruik-beheerder geeft bij een gebruik van de eigen organisatie, als hij wil, een toelichting om kennis te delen met andere gemeenten en samenwerkingen, zoals een ervaring of een tip:

- dat kan bij software, bij een koppeling en bij een dienst *(wens: Aanbod 17)*;
- bij een koppeling kan het altijd, ook als een aanbieder of VNG de toelichting van de koppeling zelf bijhoudt;
- aanbieders en bezoekers zien haar niet.

<dl><dd><small><em>Test</em>

- Pieter: vul bij het gebruik van Zaaksysteem bij *Toelichting* Overstap duurde drie maanden in en sla op → Opgeslagen.
- Vera: open in het applicatieoverzicht van Gemeente Oost het gebruik van Zaaksysteem → De *Toelichting* Overstap duurde drie maanden; geen *Interne notitie*.
- Pieter: vul bij je gebruik van koppeling 1 bij *Toelichting* Eerst getest met tien aanslagen in en sla op → Opgeslagen; de *Toelichting* van koppeling 1 zelf kun je niet wijzigen.
- Wim: open in het applicatieoverzicht van Gemeente Oost het gebruik van koppeling 1 → De *Toelichting* Eerst getest met tien aanslagen.
- Joost: open koppeling 1 → Die toelichting staat er niet.

</small>
</dd></dl>

#### C5 Overeenkomst vastleggen

De gebruik-beheerder legt, als hij wil, een overeenkomst vast voor een of meer gebruiken van de eigen organisatie:

- verplicht zijn de overeenkomstnaam, de soort overeenkomst, de ingangsdatum, de aanbieder en of hij haar deelt met andere gemeenten en samenwerkingen;
- als hij wil, vult hij de afloopdatum, de eenmalige en jaarlijkse kosten en de verlengingsopties in;
- bij een raamovereenkomst voor meer gemeenten legt elke gemeente haar eigen overeenkomst vast.

<dl><dd><small><em>Test</em>

- Pieter: registreer bij het gebruik van Archiefpakket een overeenkomst, met *Overeenkomstnaam* Licentie Archief, *Soort overeenkomst* Gebruiksrecht, *Looptijd: Ingangsdatum* vandaag, *Prijs: Jaarlijkse kosten* 12000 en *Aanbieder* Leverancier Noord, en sla op → Een foutmelding bij *Delen met andere afnemers?*.
- Pieter: kies Ja en sla op → Licentie Archief staat bij *Overeenkomsten*, met € 12.000,00 per jaar.

</small>
</dd></dl>

#### C6 Contractinformatie bekijken

Wie een overeenkomst ziet, hangt af van of zij gedeeld is:

- een gedeelde overeenkomst zien gemeenten, samenwerkingen en VNG;
- een overeenkomst die niet gedeeld is, ziet alleen de organisatie die haar vastlegde;
- een leverancier of community ziet geen enkele overeenkomst, ook niet een waarbij zij zelf partij is.

<dl><dd><small><em>Test</em>

- Wim: open in het applicatieoverzicht van Gemeente Oost het gebruik van Archiefpakket → Licentie Archief, met looptijd en prijs.
- Wim: open daar het gebruik van Zaaksysteem → Geen overeenkomst.
- Vera: open in het applicatieoverzicht van Gemeente Oost beide gebruiken → Alleen Licentie Archief.
- Sanne: open Archiefpakket en klik op het aantal afnemers → Gemeente Oost, zonder overeenkomst.

</small>
</dd></dl>

#### C7 Gebruik verwijderen

De gebruik-beheerder verwijdert een gebruik van de eigen organisatie, bijvoorbeeld omdat het per vergissing is geregistreerd; gebruikt zijn organisatie de software niet meer, dan kiest hij de gebruiksstatus Uitgefaseerd:

- vooraf noemt een waarschuwing wat mee vervalt: de documenten bij het gebruik, en de overeenkomsten en afgenomen diensten *(wens: Aanbod 17)* die alleen bij dit gebruik horen;
- een gebruik dat een samenwerking registreerde, verwijdert alleen de samenwerking.

<dl><dd><small><em>Test</em>

- Pieter: verwijder het gebruik van Archiefpakket → Een waarschuwing dat Licentie Archief vervalt; annuleer.
- Wim: kies Gemeente West en verwijder in het applicatieoverzicht Belastingsysteem → Dat kan niet: Samenwerking Ring registreerde dit gebruik.

</small>
</dd></dl>

### 2. Registreren voor deelnemende gemeenten (gebruik-beheerder; PvE 39)

Dekt: Een samenwerking registreert voor haar gemeenten (PvE 39).

#### C8 Deelnemers van een samenwerking beheren

De gebruik-beheerder van een samenwerking kiest welke gemeenten deelnemer zijn:

- de deelname geldt direct, zonder bevestiging door de gemeente;
- de gebruik-beheerders van de gemeente krijgen een signaal in hun werkvoorraad als de samenwerking haar toevoegt of weghaalt;
- een gemeente kan deelnemer zijn van meer samenwerkingen;
- de functioneel beheerder kan de deelnemers van elke samenwerking wijzigen.

<dl><dd><small><em>Test</em>

- Wim: kies Samenwerking Ring en voeg bij *Deelnemende gemeenten* Gemeente Dal toe → Gemeente Oost, Gemeente West en Gemeente Dal.
- Daan: open de werkvoorraad → Een signaal dat Samenwerking Ring Gemeente Dal als deelnemer toevoegde.
- Fatima: open Samenwerking Ring → Je kunt *Deelnemende gemeenten* wijzigen.

</small>
</dd></dl>

#### C9 Gebruik voor deelnemers registreren

De gebruik-beheerder van een samenwerking registreert één gebruik, en kiest voor wie het geldt:

- alle deelnemers tegelijk, of elke deelnemer apart; andere gemeenten kan hij niet kiezen;
- of de samenwerking het zelf ook gebruikt;
- het gebruik staat in het applicatieoverzicht van de samenwerking, en in dat van elke gekozen gemeente;
- dat geldt ook voor een koppeling, en voor een uitbestede dienst, zoals applicatiebeheer door de samenwerking *(wens: Aanbod 17)*;
- wordt een gemeente later deelnemer, dan voegt hij haar zelf toe aan het gebruik.

<dl><dd><small><em>Test</em>

- Wim: voeg voor Samenwerking Ring Servicebus toe, met *Status van het gebruik* In productie, bij *Gebruikt voor* Gemeentelijke servicebuscomponent en *Interne notitie* Beheer door Ring → Bij *Deelnemende gemeenten* zijn alleen Oost, West en Dal te kiezen.
- Wim: kies alle deelnemers en haal Gemeente West weer weg → Oost en Dal zijn gekozen.
- Wim: kies bij *Gebruikt de samenwerking dit zelf ook?* Ja en sla op → Servicebus staat in het applicatieoverzicht van Samenwerking Ring.
- Wim: wissel naar Gemeente West en open het applicatieoverzicht → Servicebus staat er niet in.
- Testrapport: een uitbestede dienst van de samenwerking staat in het applicatieoverzicht van de gekozen gemeente.

</small>
</dd></dl>

#### C10 Gebruik van een samenwerking bekijken

Een gemeente ziet in haar applicatieoverzicht wat een samenwerking voor haar registreerde, met de naam van de samenwerking:

- zij ziet ook de interne gegevens van dat gebruik; andere organisaties dan de samenwerking en de gekozen gemeenten zien die niet;
- zij kan het niet wijzigen of verwijderen;
- haar gebruik-beheerder kan de deelname aan dit ene gebruik beëindigen; het verdwijnt dan uit haar applicatieoverzicht, en de samenwerking krijgt een signaal in haar werkvoorraad.

<dl><dd><small><em>Test</em>

- Pieter: open het applicatieoverzicht van Gemeente Oost → Servicebus, met bij *Geregistreerd door* Samenwerking Ring.
- Pieter: open het gebruik van Servicebus → De *Interne notitie* Beheer door Ring; je kunt niets wijzigen.
- Wim: kies Gemeente West en open in het applicatieoverzicht van Samenwerking Ring het gebruik van Servicebus → Geen *Interne notitie*.
- Pieter: beëindig de deelname van Gemeente Oost aan dit gebruik → Servicebus staat niet meer in het applicatieoverzicht van Oost.
- Wim: kies Samenwerking Ring en open de werkvoorraad → Een signaal over Gemeente Oost en Servicebus; bij het gebruik staat Oost niet meer bij *Deelnemende gemeenten*.

</small>
</dd></dl>

#### C11 Deelname aan een samenwerking beëindigen

De gebruik-beheerder van een gemeente beëindigt haar deelname aan een samenwerking:

- dat geldt direct, en de samenwerking krijgt een signaal in haar werkvoorraad;
- wat de samenwerking voor de gemeente registreerde, verdwijnt uit het applicatieoverzicht van de gemeente, ook als de samenwerking of de functioneel beheerder de gemeente als deelnemer weghaalt; het gebruik van de samenwerking zelf blijft.

<dl><dd><small><em>Test</em>

- Daan: open het applicatieoverzicht van Gemeente Dal → Servicebus.
- Daan: beëindig de deelname aan Samenwerking Ring → Servicebus staat niet meer in het applicatieoverzicht van Dal.
- Wim: kies Samenwerking Ring en open de werkvoorraad → Een signaal dat Gemeente Dal geen deelnemer meer is.
- Wim: open het applicatieoverzicht van Samenwerking Ring → Servicebus staat er nog.

</small>
</dd></dl>

### 3. Een koppeling registreren (gebruik-beheerder; PvE 40, 41)

Dekt: Koppelingen registreren (PvE 40), Standaard en toelichting bij een koppeling (PvE 41).

Een koppeling verbindt applicaties, geen versies, en heeft geen eigenaar: zij is gedeelde kennis. Een gebruik-beheerder registreert dat zijn organisatie haar gebruikt; *betrokken* zijn de aanbieders van de applicatie links, de applicatie rechts en de intermediair.

#### C12 Koppeling kiezen

De gebruik-beheerder kiest welke koppeling zijn organisatie gebruikt:

- eerst de applicatie links, daarna rechts een andere applicatie of een buitengemeentelijke voorziening uit de GEMMA; links blijft op elk scherm links;
- dan de richting van de gegevens, en als die er is één intermediair: software die geschikt is voor een referentiecomponent of technologiecomponent die de GEMMA als intermediair aanwijst, zoals de Gemeentelijke servicebuscomponent;
- vóór het opslaan ziet hij de koppelingen die er al zijn tussen deze twee kanten, met richting, intermediair en ondersteuningsniveaus;
- er is één koppeling per combinatie van kanten, richting en intermediair, ook als links en rechts zijn omgewisseld; bestaat zij al, dan registreert hij zijn gebruik van die koppeling;
- is een applicatie niet meer leverbaar, dan krijgt hij dezelfde waarschuwing als bij Applicatie toevoegen (C1).

<dl><dd><small><em>Test</em>

- Wim: registreer voor Gemeente West een koppeling, met links Belastingsysteem en rechts Zaaksysteem → Koppelingen 1 en 2, bij 2 met *Intermediair* Servicebus, en bij beide de ondersteuningsniveaus van Leverancier Noord en Leverancier Zuid.
- Wim: kies bij *Richting van de gegevens* Links, zonder *Intermediair* → Dit is koppeling 1; je kunt alleen je gebruik ervan registreren.
- Wim: kies koppeling 1 → Het formulier voor je gebruik van koppeling 1.

</small>
</dd></dl>

#### C13 Standaard bij het gebruik kiezen

De gebruik-beheerder legt vast hoe zijn organisatie de koppeling bouwde:

- hij kiest een of meer standaardversies, geeft aan dat er ook gegevens buiten een standaard worden uitgewisseld (maatwerk), of kiest *weet ik niet*; minstens één van deze is verplicht;
- als hij wil, kiest hij de protocollen;
- de keuzelijst toont per standaard haar versies, en eerst de standaardversies die de aansluitingen van de koppeling ondersteunen;
- heeft de koppeling geen aansluiting, dan toont zij de standaardversies die beide kanten ondersteunen, en met een intermediair die van elke kant; bij een buitengemeentelijke voorziening zijn dat de versies van de standaarden die zij volgens de GEMMA gebruikt;
- zijn die er niet, dan meldt de catalogus dat;
- elke andere standaardversie uit de GEMMA kan hij ook kiezen.

Hij houdt dit altijd zelf bij, ook als een aanbieder of VNG de gegevens van de koppeling bijhoudt.

<dl><dd><small><em>Test</em>

- Wim: kies bij koppeling 1 *Status van het gebruik* In productie en sla op → Een foutmelding: kies een standaard, maatwerk of weet ik niet.
- Wim: open *Standaarden* → Bovenaan StUF ZKN 3.10.
- Wim: kies StUF ZKN 3.10 en StUF BG 3.10, bij *Wisselt de koppeling ook gegevens uit die niet in een standaard zijn beschreven?* Ja en bij *Protocol* Webservice, en sla op → Koppeling 1 staat in het applicatieoverzicht van Gemeente West, met deze gegevens.
- Pieter: open bij je gebruik van koppeling 3 *Standaarden* → Een melding dat er geen standaardversie is die beide kanten ondersteunen.
- Pieter: zoek en kies BAG Extract 2.1, kies bij *Protocol* File-transfer en sla op → Opgeslagen.

</small>
</dd></dl>

#### C14 Nieuwe koppeling beschrijven

Bestaat de koppeling nog niet, dan registreert de gebruik-beheerder haar samen met zijn gebruik:

- verplicht zijn de kanten, de richting, de standaard zoals bij Standaard bij het gebruik kiezen (C13) en de gebruiksstatus;
- als hij wil, kiest hij de bedrijfsobjecten die worden uitgewisseld, en schrijft hij een toelichting bij de koppeling;
- zijn organisatie houdt de bedrijfsobjecten en de toelichting bij, tot een betrokken aanbieder de koppeling ondersteunt;
- andere gemeenten en samenwerkingen zien de koppeling met haar toelichting, en kunnen haar ook gebruiken;
- welke organisatie haar registreerde, blijft vastgelegd *(automatisch)*.

<dl><dd><small><em>Test</em>

- Wim: registreer voor Gemeente West een koppeling, met links Burgerloket en rechts Zaaksysteem → Geen bestaande koppelingen.
- Wim: kies *Richting van de gegevens* Links en rechts, en open *Intermediair* → Alleen Servicebus.
- Wim: kies Servicebus, weet ik niet en *Status van het gebruik* In productie, vul bij de *Toelichting* van de koppeling Statusberichten in, en sla op → De koppeling staat in het applicatieoverzicht van West, met *Gegevens bijgehouden door* Afnemer.
- Pieter: open de koppeling Burgerloket–Zaaksysteem → De *Toelichting* Statusberichten; je kunt haar niet wijzigen.
- Bedrijfsobjecten zijn nog niet te testen: ze hebben in de GEMMA-release van 2026-10-02 geen status, en zulke concepten toont de catalogus niet.

</small>
</dd></dl>

#### C15 Verkeerde koppeling vervangen

Kanten, richting en intermediair wijzigt niemand, want zij bepalen welke koppeling het is. Klopt er een niet, dan registreert de gebruik-beheerder het gebruik van de juiste koppeling, en verwijdert hij dat van de verkeerde:

- gebruikt niemand een koppeling meer en ondersteunt geen aanbieder haar, dan verwijdert de catalogus haar, na een waarschuwing; het ondersteuningsniveau Niet ondersteund houdt haar niet in stand;
- wordt een dienst alleen voor die koppeling aangeboden, dan krijgt de aanbod-beheerder van de dienst een signaal in zijn werkvoorraad *(wens: Aanbod 16)*.

<dl><dd><small><em>Test</em>

- Pieter: registreer een koppeling met links Zaaksysteem, rechts LV-BAG en *Richting van de gegevens* Rechts, met weet ik niet en *Status van het gebruik* Gepland → Eerst zie je koppeling 3; na het opslaan staan beide in het applicatieoverzicht van Gemeente Oost.
- Pieter: wijzig bij de nieuwe koppeling de richting → Dat kan niet.
- Pieter: verwijder je gebruik van de nieuwe koppeling → Een waarschuwing dat de koppeling ook verdwijnt.
- Pieter: bevestig → Bij Zaaksysteem staat met LV-BAG alleen nog koppeling 3.
- Testrapport: het signaal over een dienst zonder koppeling.

</small>
</dd></dl>

### 4. Een koppeling ondersteunen (aanbod-beheerder en functioneel beheerder; PvE 40, 41)

Dekt: Koppelingen registreren (PvE 40), Standaard en toelichting bij een koppeling (PvE 41).

Een *ondersteuningsniveau* zegt wat een aanbieder voor de koppeling doet. Het is geen garantie: afspraken over nakoming horen in de overeenkomst tussen afnemer en aanbieder.

#### C16 Signaal over een nieuwe koppeling bekijken

Registreert een afnemer een nieuwe koppeling, dan krijgen de aanbod-beheerders van elke betrokken aanbieder een signaal in hun werkvoorraad, zonder de naam van de afnemer.

<dl><dd><small><em>Test</em>

- Sanne: open de werkvoorraad → Een signaal over de koppeling Burgerloket–Zaaksysteem; Gemeente West staat er niet bij.
- Daan: open de werkvoorraad → Hetzelfde signaal: Servicebus is de intermediair.

</small>
</dd></dl>

#### C17 Ondersteuningsniveau geven

De aanbod-beheerder van een betrokken aanbieder geeft aan hoe zijn organisatie de koppeling ondersteunt:

- één niveau per koppeling, met als hij wil een toelichting: Niet ondersteund, Werkt nu of Onderdeel van het product; bij elke waarde staat wat zij betekent;
- bij Werkt nu legt de catalogus de datum van bevestiging vast; bevestigt hij het later opnieuw, dan wordt het die datum;
- met Werkt nu of Onderdeel van het product is de koppeling aangeboden en publiek; de aanbieders die zo'n niveau geven, houden dan samen de aansluitingen, de bedrijfsobjecten en de toelichting van de koppeling bij, en de afnemer die haar registreerde niet meer;
- Niet ondersteund blijft zichtbaar, en verandert niet wie de gegevens bijhoudt.

Een aanbieder die niet betrokken is, ook een dienstverlener voor de koppeling, geeft geen ondersteuningsniveau.

<dl><dd><small><em>Test</em>

- Daan: geef bij koppeling 1 een ondersteuningsniveau → Dat kan niet: Gemeente Dal is niet betrokken.
- Daan: kies bij koppeling 2 *Ondersteuningsniveau* Niet ondersteund → Opgeslagen; *Gegevens bijgehouden door* is nog Aanbieder.
- Joost: bevestig Werkt nu bij koppeling 2 opnieuw → De datum van bevestiging is vandaag.
- Sanne: open bij de koppeling Burgerloket–Zaaksysteem *Ondersteuningsniveau* → Drie waarden, elk met uitleg.
- Sanne: kies Werkt nu en sla op → Een foutmelding: leg voor elke kant de aansluiting vast.

</small>
</dd></dl>

#### C18 Aansluiting vastleggen

Wie een koppeling ondersteunt met Werkt nu of Onderdeel van het product, legt vast hoe zij aansluit:

- zonder intermediair één aansluiting voor beide kanten samen, met een intermediair één per kant, ook voor de kant van een buitengemeentelijke voorziening;
- per aansluiting minstens één standaardversie of maatwerk, en bij maatwerk een beschrijving; als hij wil ook de protocollen;
- de keuzelijst toont eerst de standaardversies die de software aan die kant ondersteunt, of bij een buitengemeentelijke voorziening die van haar standaarden; elke andere standaardversie uit de GEMMA kan ook;
- de standaardversies en protocollen die afnemers bij hun gebruik opgaven, kan hij overnemen;
- elke aanbieder die de koppeling ondersteunt, voegt een standaardversie toe of haalt haar weg, zonder akkoord van de andere;
- haalt hij er een weg, dan krijgen de afnemers die haar gebruiken en de andere betrokken aanbieders een signaal in hun werkvoorraad; het gebruik verandert niet.

Een andere aanbieder, en ook een afnemer of VNG, legt geen aansluiting vast.

<dl><dd><small><em>Test</em>

- Sanne: kies bij Burgerloket–Zaaksysteem voor de kant Links maatwerk, zonder beschrijving, en voor de kant Rechts StUF ZKN 3.10 → Een foutmelding bij *Beschrijving van het maatwerk*.
- Sanne: vul Statusberichten in eigen formaat in en sla op → *Status van de koppeling* ook Aangeboden, en *Gegevens bijgehouden door* Aanbieder.
- Wim: wijzig de *Toelichting* van Burgerloket–Zaaksysteem → Dat kan niet meer.
- Joost: open de aansluiting van koppeling 1 → StUF BG 3.10 en Webservice staan klaar om over te nemen, zonder de naam van een afnemer.
- Joost: voeg StUF BG 3.10 toe, haal StUF ZKN 3.10 weg en sla op → Opgeslagen.
- Wim: kies Gemeente West en open de werkvoorraad → Een signaal dat koppeling 1 StUF ZKN 3.10 niet meer ondersteunt; bij je gebruik staat zij nog.
- Sanne: open de werkvoorraad → Hetzelfde signaal, zonder de naam van een afnemer.

</small>
</dd></dl>

#### C19 Koppeling opvoeren als aanbieder

De aanbod-beheerder voert een koppeling op die nog niemand gebruikt:

- zijn organisatie is betrokken: zij is aanbieder van de applicatie links, de applicatie rechts of de intermediair;
- hij kiest haar zoals in Koppeling kiezen (C12); bestaat zij al, dan geeft hij daar zijn ondersteuningsniveau;
- hij geeft meteen Werkt nu of Onderdeel van het product, met de aansluitingen.

<dl><dd><small><em>Test</em>

- Joost: voer een koppeling op met links Zaaksysteem en rechts LV-BAG → Dat kan niet: geen van beide is van Leverancier Zuid.
- Joost: voer een koppeling op met links Belastingsysteem, rechts LV-BAG en *Richting van de gegevens* Links, en open *Ondersteuningsniveau* → Alleen Werkt nu en Onderdeel van het product.
- Joost: kies Onderdeel van het product en BAG Extract 2.1 en sla op → Opgeslagen.
- Bezoeker: open Belastingsysteem → Ook de koppeling met LV-BAG, met *Status van de koppeling* Aangeboden.

</small>
</dd></dl>

#### C20 Ondersteuning intrekken

De aanbod-beheerder trekt het ondersteuningsniveau van zijn organisatie in, of wijzigt het in Niet ondersteund. Ondersteunt daarna geen enkele aanbieder de koppeling nog:

- dan is zij niet meer aangeboden en niet meer publiek;
- registreerde een afnemer haar, dan houdt die afnemer de bedrijfsobjecten en de toelichting weer bij; anders VNG;
- de aansluitingen blijven te zien; niemand wijzigt ze, tot een aanbieder de koppeling weer ondersteunt;
- gebruikt ook niemand haar, dan verdwijnt zij, zoals bij Verkeerde koppeling vervangen (C15).

<dl><dd><small><em>Test</em>

- Joost: trek het ondersteuningsniveau bij Belastingsysteem–LV-BAG in → Een waarschuwing dat de koppeling verdwijnt.
- Joost: bevestig → Bij Belastingsysteem staat geen koppeling met LV-BAG meer.
- Sanne: kies bij Burgerloket–Zaaksysteem Niet ondersteund → *Gegevens bijgehouden door* Afnemer.
- Wim: kies Gemeente West en wijzig de *Toelichting* van Burgerloket–Zaaksysteem → Opgeslagen; de aansluitingen staan er nog.
- Bezoeker: open Zaaksysteem → Burgerloket–Zaaksysteem staat er niet bij.
- Testrapport: ondersteunt geen aanbieder meer een koppeling die een aanbieder opvoerde en een afnemer gebruikt, dan houdt VNG haar bij.

</small>
</dd></dl>

#### C21 Conflict over een koppeling afhandelen

Zijn betrokken aanbieders het oneens over de gegevens van een koppeling, of een aanbieder en de afnemers die haar gebruiken, dan neemt de functioneel beheerder haar over:

- VNG houdt dan de bedrijfsobjecten en de toelichting bij; de aansluitingen blijven bij de aanbieders die haar ondersteunen;
- na het afhandelen geeft hij de koppeling terug.

<dl><dd><small><em>Test</em>

- Fatima: kies bij koppeling 1 *Gegevens bijgehouden door* VNG, en wijzig de *Toelichting* → Opgeslagen.
- Sanne: open koppeling 1 → De *Toelichting* is niet te wijzigen, de aansluiting wel.
- Fatima: geef koppeling 1 terug → *Gegevens bijgehouden door* Aanbieder.

</small>
</dd></dl>

### 5. Koppelingen bekijken (iedereen; PvE 40, 41, 45 (wens))

Dekt: Koppelingen registreren (PvE 40), Standaard en toelichting bij een koppeling (PvE 41), Koppelingendiagram (PvE 45, wens).

#### C22 Koppeling bekijken

Iedereen die een koppeling mag zien, ziet hoe zij werkt en wie haar ondersteunt:

- per betrokken aanbieder het ondersteuningsniveau met de toelichting, en bij Werkt nu de datum; ook Niet ondersteund; zonder niveau staat er *geen uitspraak*;
- per kant de aansluiting: protocollen, standaardversies, en maatwerk met de beschrijving; zonder aansluiting staat er *niets bekend*;
- apart daarvan de standaardversies, de protocollen en het maatwerk die alleen in gebruik zijn, elk met het aantal afnemers; hun namen ziet alleen wie het gebruik van anderen mag zien.

<dl><dd><small><em>Test</em>

- Bezoeker: open koppeling 2 → Leverancier Noord Onderdeel van het product, Leverancier Zuid Werkt nu met de datum van vandaag, Gemeente Dal Niet ondersteund.
- Bezoeker: bekijk daar de aansluitingen → Links StUF ZKN 3.10, rechts Betalen en invorderen services 1.0, beide met Webservice.
- Bezoeker: open koppeling 1 → De aansluiting heeft API en StUF BG 3.10; alleen in gebruik zijn StUF ZKN 3.10, Webservice en maatwerk, elk met 1 afnemer, zonder naam.
- Ria: open koppeling 1 → Bij wat alleen in gebruik is, staat Gemeente West.
- Wim: open koppeling 3 → Leverancier Noord geen uitspraak, de aansluiting niets bekend, en alleen in gebruik BAG Extract 2.1 en File-transfer, door Gemeente Oost.

</small>
</dd></dl>

#### C23 Koppelingendiagram bekijken (wens)

Een gebruiker van een gemeente of samenwerking ziet de koppelingen van een applicatieoverzicht als diagram, van de eigen organisatie en van een andere:

- de applicaties en buitengemeentelijke voorzieningen, met een pijl in de richting van de gegevens;
- bij elke pijl de bedrijfsobjecten en de protocollen van de aansluitingen; is er geen aansluiting, dan de protocollen van het gebruik;
- een koppeling met een intermediair is één stroom tussen de twee kanten, met de intermediair als label.

<dl><dd><small><em>Test</em>

- Ria: open het koppelingendiagram van Gemeente Oost → Een pijl van Zaaksysteem naar Belastingsysteem met API, en een van LV-BAG naar Zaaksysteem met File-transfer.
- Ria: open het koppelingendiagram van Gemeente West → Onder meer één stroom in twee richtingen tussen Burgerloket en Zaaksysteem, met het label Servicebus.

</small>
</dd></dl>

### 6. Gebruik vinden en vergelijken (gebruikers van gemeenten, samenwerkingen en VNG; PvE 31, 32, 33, 34)

Dekt: Het eigen applicatieoverzicht filteren (PvE 31), Zoeken en filteren in al het gebruik (PvE 32), Gluren bij de buren (PvE 33), Afnemers en vergelijkbare applicaties bij een applicatie (PvE 34).

Een *afnemer* telt overal hetzelfde: zij heeft een bevestigd gebruik dat In productie of Uit te faseren is, of een samenwerking registreerde dat voor haar. De samenwerking telt zelf alleen mee als zij het ook zelf gebruikt, en een gemeente telt één keer.

#### C24 Applicatieoverzicht filteren

Wie een applicatieoverzicht ziet, filtert het tot de lijst die hij nodig heeft, ook om te plotten of te exporteren. Er zijn filters op:

- referentiecomponent waarvoor de software wordt gebruikt, en aanbieder;
- gebruiksstatus, en ondersteuningsstatus van de gebruikte versie;
- soort gebruik: applicatie, koppeling of dienst *(wens: Aanbod 17)*;
- samenwerking die het gebruik registreerde;
- hostingoptie en hostinglocatie *(wens: Aanbod 15)*;
- afgenomen dienst: de applicaties waarvoor zij wordt afgenomen, en omgekeerd *(wens: Aanbod 17)*.

<dl><dd><small><em>Test</em>

- Ria: open het applicatieoverzicht van Gemeente Oost → Zaaksysteem, Belastingsysteem, Archiefpakket, en koppelingen 1 en 3.
- Ria: filter bij de ondersteuning van de versie op Einde ondersteuning → Archiefpakket.
- Ria: haal dat filter weg en filter bij *Hostinglocatie* op Nederland → Zaaksysteem.
- Wim: open het applicatieoverzicht van Gemeente West en filter op Samenwerking Ring → Belastingsysteem.

</small>
</dd></dl>

#### C25 Zoeken in al het gebruik

Een gebruiker van een gemeente, samenwerking of VNG zoekt in het gebruik van alle gemeenten en samenwerkingen:

- het resultaat is de gebruikte software, met per applicatie de afnemers en hun contactpersoon;
- er zijn dezelfde filters als in het applicatieoverzicht, en ook op afnemer, op haar soort organisatie en op de samenwerking waarvan zij deelnemer is.

<dl><dd><small><em>Test</em>

- Ria: zoek in al het gebruik op Zaaksysteem → Gemeente Oost met Pieter Bakker, en Gemeente West met Wim Maas.
- Ria: haal de zoekterm weg en filter bij *Soort organisatie* op Samenwerking → Belastingsysteem en Servicebus, van Samenwerking Ring.
- Vera: zoek in al het gebruik op Burgerloket → Gemeente West.

</small>
</dd></dl>

#### C26 Applicatieoverzicht van een andere organisatie bekijken

Een gebruiker van een gemeente, samenwerking of VNG opent het applicatieoverzicht van een andere gemeente of samenwerking, vanuit het overzicht van afnemers of vanuit de afnemers van een applicatie:

- het heeft dezelfde filters als het eigen applicatieoverzicht;
- bij elk gebruik staat de contactpersoon, met zijn contactgegevens, om kennis te delen;
- heeft een gebruik geen contactpersoon, dan staan er de contactpersonen van de organisatie.

<dl><dd><small><em>Test</em>

- Ria: open het applicatieoverzicht van Gemeente West → Zaaksysteem, Burgerloket, Belastingsysteem, koppeling 1 en Burgerloket–Zaaksysteem.
- Ria: filter het op Mijngemeentecomponent → Burgerloket.
- Ria: open het gebruik van Burgerloket → Wim Maas, met `wim@test.example`.
- Wim: open in het applicatieoverzicht van Gemeente Oost het gebruik van koppeling 3 → Pieter Bakker, als contactpersoon van Gemeente Oost.

</small>
</dd></dl>

#### C27 Vergelijkbare gemeenten vinden

De gebruiker ziet welke gemeenten en samenwerkingen het meest op de eigen organisatie lijken:

- hij kiest waarop hij vergelijkt: al het gebruik, of alleen software, koppelingen of diensten *(wens: Aanbod 17)*; zonder keuze is het al het gebruik;
- per organisatie staan er een percentage en de aantallen: wat in beide applicatieoverzichten staat, gedeeld door wat in minstens één van beide staat; alleen bevestigd gebruik dat In productie of Uit te faseren is, telt mee;
- de meest vergelijkbare staat bovenaan, en wie niets deelt, staat er niet bij;
- hij filtert op samenwerking, en opent vanuit de lijst een applicatieoverzicht.

<dl><dd><small><em>Test</em>

- Ria: open de vergelijkbare gemeenten van Gemeente Oost → Gemeente West met 29% (2 van 7) en Samenwerking Ring met 20% (1 van 5).
- Ria: vergelijk alleen op software → Gemeente West met 50% (2 van 4) en Samenwerking Ring met 25% (1 van 4).
- Ria: vergelijk alleen op koppelingen → Niemand: Gemeente Oost deelt geen koppeling die in productie is.
- Ria: vergelijk weer op al het gebruik en filter op deelnemers van Samenwerking Ring → Alleen Gemeente West.

</small>
</dd></dl>

#### C28 Afnemers van een applicatie bekijken

Bij een applicatie staat hoeveel afnemers zij heeft. Een gebruiker van een gemeente, samenwerking of VNG klikt door:

- hij ziet de namen van de afnemers, met de contactpersoon van hun gebruik;
- gebruikt een gemeente haar via een samenwerking, dan staat de naam van de samenwerking erbij;
- apart daarvan ziet hij, zonder dat zij meetellen: wie haar gepland of uitgefaseerd heeft, en de gebruiken die een aanbieder voorstelde en die nog niet zijn bevestigd.

Een bezoeker ziet alleen het aantal.

<dl><dd><small><em>Test</em>

- Bezoeker: open Belastingsysteem → 2 afnemers, zonder namen.
- Ria: klik bij Belastingsysteem op het aantal → Gemeente Oost met Pieter Bakker, en Gemeente West via Samenwerking Ring; Samenwerking Ring telt zelf niet mee.
- Daan: stel het gebruik van Servicebus voor aan Gemeente Oost, en voeg Zaaksysteem toe aan het applicatieoverzicht van Gemeente Dal, met Generiek zaakafhandelcomponent en *Status van het gebruik* Gepland → Beide zijn opgeslagen.
- Ria: klik bij Servicebus op het aantal → 1 afnemer, Samenwerking Ring; apart het voorstel aan Gemeente Oost.
- Ria: klik bij Zaaksysteem op het aantal → 2 afnemers, Gemeente Oost en Gemeente West; apart Gemeente Dal, met Gepland.
- Testrapport: een gemeente met een eigen gebruik en een gebruik via een samenwerking telt één keer.

</small>
</dd></dl>

#### C29 Vergelijkbare applicaties bekijken

Een gebruiker van een gemeente, samenwerking of VNG ziet bij een applicatie welke andere voor dezelfde referentiecomponenten zijn:

- de applicatie met de meeste dezelfde referentiecomponenten staat bovenaan;
- het gaat om de referentiecomponenten waarvoor afnemers een applicatie gebruiken; heeft zij geen afnemer, dan om die waarvoor de aanbieder haar geschikt opgaf;
- hij kiest vanuit de lijst applicaties om naast elkaar te zetten *(wens: Aanbod 21)*.

<dl><dd><small><em>Test</em>

- Ria: open Burgerloket → Bij de vergelijkbare applicaties Afsprakenmodule.
- Ria: kies Burgerloket en Afsprakenmodule om te vergelijken → Ze staan naast elkaar.
- Testrapport: de volgorde bij applicaties met een verschillend aantal gedeelde referentiecomponenten.

</small>
</dd></dl>

### 7. Inzicht in het eigen applicatieoverzicht (gebruikers van gemeenten en samenwerkingen; PvE 42, 43 (wens))

Dekt: Statistieken over het eigen applicatieoverzicht (PvE 42), Advies met AI over het eigen landschap (PvE 43, wens).

#### C30 Statistieken over het eigen applicatieoverzicht bekijken

De gebruiker ziet cijfers over het applicatieoverzicht van de eigen organisatie, elk naast het landelijke gemiddelde en het gemiddelde van de vergelijkbare gemeenten:

- het aantal applicaties, koppelingen en diensten *(wens: Aanbod 17)*;
- hoe vaak een gebruikte versie einde ondersteuning heeft, met daarnaast het aantal gebruiken zonder versie;
- hoeveel gebruikte applicaties niet meer leverbaar zijn, ook zonder versie;
- het aantal koppelingen met een standaard en het aantal met maatwerk; een koppeling met beide telt bij beide, en een koppeling met *weet ik niet* bij geen van beide;
- de overgang naar de cloud: het aantal applicaties per hostingoptie, en per hostinglocatie in de Verenigde Staten, in de EU en in een ander land buiten de EU; met meer dan één hostinglocatie telt zij als *meerdere*, en on-premises telt apart *(wens: Aanbod 15)*.

Een gebruik telt mee als het bevestigd is en In productie of Uit te faseren. Het landelijke gemiddelde is dat van alle gemeenten en samenwerkingen met minstens één zo'n gebruik, het andere dat van de tien meest vergelijkbare, gemeten over al het gebruik *(automatisch)*.

<dl><dd><small><em>Test</em>

- Ria: bekijk de aantallen van Gemeente Oost → 3 applicaties en 1 koppeling: koppeling 1 is gepland, en Servicebus is alleen voorgesteld.
- Ria: bekijk het aantal applicaties naast dat van anderen → Landelijk gemiddeld 2,7 en bij vergelijkbare gemeenten 2,5.
- Ria: bekijk de ondersteuning en de leverbaarheid → 1 keer einde ondersteuning en 1 applicatie die niet meer leverbaar is, beide Archiefpakket.
- Ria: bekijk de hosting → 1 applicatie met SaaS, in de EU.
- Wim: kies Gemeente West en bekijk de koppelingen → 1 met een standaard en 1 met maatwerk, beide koppeling 1; Burgerloket–Zaaksysteem telt bij geen van beide.

</small>
</dd></dl>

#### C31 Advies over het eigen applicatielandschap vragen (wens)

De gebruiker vraagt AI om advies over het applicatielandschap van de eigen organisatie en de stappen die hij kan zetten, zoals:

- een gezamenlijke inkoop, met wie en waarvoor;
- welke gemeente op de zijne lijkt, volgens Vergelijkbare gemeenten vinden (C27);
- applicaties die bij zijn organisatie passen;
- de referentiecomponenten waarvoor zijn organisatie nog geen applicatie gebruikt.

<dl><dd><small><em>Test</em>

- Ria: vraag welke gemeente het meest op Gemeente Oost lijkt → Gemeente West.
- Ria: vraag voor welke referentiecomponenten Gemeente Oost nog geen applicatie heeft → Onder meer Mijngemeentecomponent, niet Archiefbeheercomponent.

</small>
</dd></dl>

### 8. Uitwisselen met een bronsysteem (gebruik-beheerder; PvE 44 (wens))

Dekt: Gegevens uitwisselen met externe bronnen (PvE 44, wens).

#### C33 Gegevens uitwisselen via een bestand (wens)

De gebruik-beheerder wisselt het applicatieoverzicht van de eigen organisatie uit met een bronsysteem, zoals een CMDB, door op het scherm een bestand te downloaden en te uploaden, zonder API:

- hij downloadt het applicatieoverzicht, en uploadt een bestand uit het bronsysteem met dezelfde kolomnamen, beide in Excel of CSV;
- het bestand hoeft niet alle kolommen en regels te hebben: wat er niet in staat, blijft in de catalogus zoals het was;
- een regel zonder Object ID herkent de catalogus aan de naam van de software en de aanbieder, of bij een koppeling aan de kanten, de richting en de intermediair; heeft zijn organisatie er nog geen gebruik van, dan wordt het een nieuw gebruik;
- kent de catalogus de software of koppeling niet, dan is dat een fout;
- een gebruik waarvan een verplicht gegeven ontbreekt, wordt opgeslagen als onvolledig, en vooraf ziet hij wat er ontbreekt.

Voor de rest gaat het uploaden zoals Spreadsheet importeren (Aanbod vinden C13): vooraf zien wat er verandert, en bij een fout wordt niets verwerkt.

<dl><dd><small><em>Test</em>

- Pieter: download het applicatieoverzicht van Gemeente Oost als CSV → Een bestand met onder meer Zaaksysteem, Belastingsysteem en koppeling 3.
- Pieter: maak een CSV-bestand met alleen de kolommen voor de software, de aanbieder en *Status van het gebruik*, met Belastingsysteem van Leverancier Zuid, Uit te faseren, en Applicatie Onbekend van Leverancier Zuid, In productie; upload het → Een foutmelding bij Applicatie Onbekend; er is niets verwerkt.
- Pieter: vervang in het bestand Applicatie Onbekend door Burgerloket van Leverancier Ver en upload het → Vooraf zie je 1 wijziging, bij Belastingsysteem, en 1 nieuw gebruik, waarbij *Gebruikt voor* ontbreekt.
- Pieter: bevestig → Belastingsysteem is Uit te faseren, met nog dezelfde versie; Burgerloket staat in het applicatieoverzicht, met de markering onvolledig; Zaaksysteem is niet gewijzigd.

</small>
</dd></dl>

### Nog niet ingedikt (PvE 46)

Deze wens blijft staan zoals in de specificatie: zij wordt na de eerste oplevering uitgewerkt, en tot dan wordt er niets voor gebouwd (besluit van de product owner, 2026-12-15; [todo](../../todo.md#doorgeschoven-naar-andere-functiegebieden)).

- **46-O1** Een gebruik-beheerder kan aan applicaties een rating en/of testimonial geven.
- **46-O2** Andere en potentiële gebruikers zien de ratings en testimonials bij het maken van een keuze.

## Bij dit voorstel

Voor de product owner; vervalt na akkoord. Voorstel van 2026-12-16 bij de [specificatie](../../specificaties/eisen/gebruik.md): 16 eisen, van 158 naar 33 criteria in 8 clusters; de 2 criteria van PvE 46 blijven staan.

### Wacht op de product owner

Deze vragen staan in de [todo](../../todo.md#gebruik).

- **Overeenkomst: eis of later (C5, C6).** Komt contractinformatie in de eerste oplevering?
- **Delen van overeenkomsten en documenten (C4, C5).** Wie bepaalt of iets gedeeld wordt; tot dan kiest de gebruik-beheerder het zelf.
- **Kosten met of zonder btw (C5).**
- **BIV-niveau en BIV-referentie (C3).** Of laag, midden en hoog de juiste indeling is, en hoe de referentiewaarde van de GEMMA de gebruik-beheerder helpt.

### Vragen die de bouw blokkeren

Geen.

### Vragen waarbij de bouw met het advies verder kan

Geen.

### Aangevuld uit andere eisen en het GIV-Gemeenten

Een *aanname* staat in geen bron; de redacteur kan haar wijzigen.

| Aanvulling | Bron |
|---|---|
| De functioneel beheerder registreert ook gebruik, zonder interne gegevens: inleiding | [Autorisatiematrix](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), *Registreren gebruikte pakketten* en *Registreren koppelingen* |
| Een afnemer geeft bij elk gebruik een toelichting om te delen, los van de interne notitie: Toelichting bij het gebruik geven (C32) | Besluit van de redacteur, 2026-12-16. De koppeling zelf heeft ook een toelichting, en wie die bijhoudt, blijft zoals in R3. Dat VNG haar ook ziet en aanbieders niet, volgt uit 79-O20 en uit wat een aanbieder van een gebruik ziet |
| Een tweede gebruik van dezelfde applicatie is er niet; naast dat van een samenwerking mag een eigen gebruik wel: Applicatie toevoegen (C1) | 35-O10 waarschuwt alleen, maar een afnemer heeft één gebruik per applicatie ([GIV-Gemeenten, Gebruik](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)); het gebruik van een samenwerking is van de samenwerking. Het tweede is een aanname |
| Zonder keuze is een document intern: Interne gegevens en documenten vastleggen (C4) | Aanname: *Gedeeld* is niet verplicht in het GIV-Gemeenten; zo deelt niemand iets per vergissing |
| De deelnemende gemeenten zien van een gebruik van de samenwerking ook de risico's en maatregelen: Gebruik van een samenwerking bekijken (C10) | Aanname, gelijk aan de notitie en de interne documenten (37-O12, O13); 79-O12 noemt ze samen *interne gegevens* |
| Een niet gedeelde overeenkomst van een samenwerking zien de deelnemers niet: Contractinformatie bekijken (C6) | 36-O2, letterlijk: alleen de afnemer zelf |
| Een gebruik verwijderen, en wat mee vervalt: Gebruik verwijderen (C7) | Aanname: [API 107](../../specificaties/eisen/api.md#107-gebruik-registreren-via-een-besloten-api) (O3) noemt beëindigen en 40-O14 verwijderen, maar geen eis zegt hoe. Een overeenkomst betreft minstens één gebruik, en een afgenomen dienst hoort bij minstens één (R14) |
| Ook een signaal als een gemeente als deelnemer wordt weggehaald: Deelnemers van een samenwerking beheren (C8) | Aanname: 39-O6 noemt alleen het vastleggen, maar bij weghalen verdwijnt er gebruik uit haar applicatieoverzicht |
| *Alle deelnemers* geldt voor de deelnemers van dat moment: Gebruik voor deelnemers registreren (C9) | GIV-Gemeenten, *is voor deelnemer*: een relatie met elke gekozen deelnemer |
| Een signaal aan de samenwerking als een gemeente haar deelname beëindigt: C10, C11 | Aanname: 39-O10 zegt dat de samenwerking het *ziet*; een signaal in de werkvoorraad is daarvoor de gewone weg |
| Eindigt de deelname, dan vervalt het gebruik voor de gemeente: Deelname aan een samenwerking beëindigen (C11) | GIV-Gemeenten, *is voor deelnemer* en R7 |
| Welke software intermediair kan zijn: Koppeling kiezen (C12) | De view *Definitie intermediaircomponenten* in het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen) wijst ze aan (redacteur, 2026-12-16): de Gemeentelijke servicebuscomponent, Gegevensdistributiecomponent, Gegevensmagazijncomponent en Notificatierouteringcomponent, en technologiecomponenten zoals API-gateway en Message broker. De view staat nog niet in de GEMMA-release van 2026-10-02 ([todo](../../todo.md#voor-de-beheerder-van-de-gemma)). Een concept in ontwikkeling telt pas mee als het in gebruik is |
| Minstens één van standaard, maatwerk en weet ik niet: Standaard bij het gebruik kiezen (C13) | 40-O12 en 41-O6 |
| Wie de koppeling bijhoudt als een aanbieder haar opvoerde en niemand haar meer ondersteunt: Ondersteuning intrekken (C20) | 40-O25 en R3: VNG, als geen aanbieder met zo'n niveau meer deelneemt; dat het ook bij intrekken geldt, is een aanname |
| De aansluitingen blijven staan als niemand de koppeling meer ondersteunt: C20 | Aanname: de kennis blijft nuttig voor wie haar gebruikt, en alleen een aanbieder die ondersteunt mag ze wijzigen (R17) |
| VNG geeft een koppeling na een conflict terug: Conflict over een koppeling afhandelen (C21) | Aanname: 40-O25 zegt niet hoe het conflict eindigt |
| Wie een applicatieoverzicht ziet, filtert het: Applicatieoverzicht filteren (C24) | 33-O4: dat van een ander heeft dezelfde filters; de autorisatiematrix noemt bij *Filteren pakketoverzicht* alleen het eigen |
| VNG ziet ook de afnemers en de vergelijkbare applicaties: C25, C28, C29 | 32-O10 en O11; 79-O20: VNG ziet wat een afnemer ziet |
| Een gemeente telt één keer als afnemer: inleiding van cluster 6 | Aanname: volgt uit het tellen van gemeenten, niet van gebruiken (34-O6, O7) |
| Hoe de overlap wordt berekend: Vergelijkbare gemeenten vinden (C27) | Kiezen tussen al het gebruik, software, diensten en koppelingen: besluit van de redacteur, 2026-12-16. De berekening is een aanname, want 33-O9 noemt alleen een percentage: gedeeld door wat beide samen gebruiken, lijkt een grote gemeente niet vanzelf op iedereen. Ook een aanname: al het gebruik is de standaard, en de maat voor C30 |
| Welk gebruik meetelt, en over wie de gemiddelden gaan: Statistieken over het eigen applicatieoverzicht bekijken (C30) | Aanname, gelijk aan het aantal afnemers (34-O6) en aan [Aanbod vinden](aanbod-vinden.md) (cluster 6); met een gepland of uitgefaseerd gebruik klopt het beeld niet. Tien is een aanname |
| Uitwisselen met een CMDB kan ook op het scherm, met een bestand: Gegevens uitwisselen via een bestand (C33) | Besluit van de redacteur, 2026-12-16. Aannames: ook CSV, omdat een CMDB dat vaak levert; herkennen zonder Object ID, omdat een bronsysteem dat niet kent; en onvolledig opslaan, zoals bij API 107 (O10) |
| Ook de hostinglocatie *Ander land buiten de EU* telt: C30 | De waardenlijst in het GIV-Gemeenten; 42-O2 noemt alleen de VS en Europa |

### Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: R1, R3, R6, R7, R9, R10, R11, R13 tot en met R18 en de relaties van Gebruik, Koppeling, Aansluiting, Overeenkomst en Document | Verwerkt. Bij het overnemen te wijzigen: Gebruik krijgt een Toelichting (niet verplicht, C32); bij *loopt via*, en ook in 40-O6, is een intermediair software die geschikt is voor een referentiecomponent of technologiecomponent op de view *Definitie intermediaircomponenten* (C12) |
| [UX-teksten](../../specificaties/eisen/ux-teksten.md), uit het GIV-Gemeenten gegenereerd | Bij het overnemen te herstellen: *(niet verplicht)* vervalt bij *Gebruikt voor* (C2), bij *Beschrijving van het maatwerk* als er maatwerk is (C18), en bij *Standaarden* van een gebruik, dat ook een keuze *weet ik niet* krijgt (C13); de uitleg *Een notitie voor je eigen organisatie* klopt niet bij een samenwerking (C10). De toelichting bij een gebruik krijgt een eigen label, bijvoorbeeld *Toelichting op je gebruik*, want op het formulier van een nieuwe koppeling staat ook de toelichting van de koppeling (C14, C32) |
| [Autorisatiematrix](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) (79) | Bij het overnemen te wijzigen: *Filteren pakketoverzicht* volgt *Raadplegen gebruik*, dus ook de VNG-raadpleger en het applicatieoverzicht van een ander (33-O4) |
| Begrippen, *Signaal* | Bij het overnemen aan te vullen: aan een gemeente die als deelnemer wordt weggehaald (C8), aan een samenwerking waarvan een gemeente haar deelname beëindigt (C10, C11), en over een weggehaalde standaardversie (C18) |
| Voorstel [Organisatie](organisatie.md) | Bij het overnemen te herstellen in de testregels van Afnemers zoeken (C20): Gemeente West heeft 3 applicaties, want Belastingsysteem staat via Samenwerking Ring in haar applicatieoverzicht; en het filter op Belastingsysteem geeft ook Gemeente West. Het kiezen van deelnemers bij het opvoeren blijft daar (C4, C14) |
| Voorstel [Toegangsbeveiliging](toegangsbeveiliging.md) | Dubbel, hier vervallen: wie het gebruik van anderen ziet (32-O8 tot en met O13 en 33-O5: Gebruik van andere organisaties bekijken, C16, en Afnemers van het eigen aanbod bekijken, C17), wie een koppeling ziet (40-O15, O21 deels: Aanbod bekijken, C18) en contactpersonen kiezen (37-O8: Contactpersoon kiezen, C4) |
| Voorstel [Aanbod vastleggen](aanbod-vastleggen.md) | Dubbel, hier vervallen: 38 helemaal (C24, C25), 35-O7 (C15), 35-O8 en 37-O9 (C27, C32), 40-O28 (C31) en 41-O12 (C9) |
| Voorstel [Aanbod vinden](aanbod-vinden.md) | Dubbel, hier vervallen: de export naar een spreadsheet (31-O2: C11), de waarschuwing bij een import (35-O11: C13), naast elkaar zetten (34-O11: C6, C7), andere statistieken (42-O7: C16, C17) en dat advies nooit meer toont dan de vrager mag zien (43-O2: C19). Het uploaden (C33) bouwt voort op de import daar (C13 tot en met C15) |
| Voorstel [Referentiearchitectuur](referentiearchitectuur.md) | Dubbel, hier vervallen: plotten en exporteren (31-O2: C9, C16) en een concept kiezen (37-O3: C5) |
| API 105 en 107 | Uitwisselen via de API is daar gedekt, voor pakket 7; met een bestand staat het hier (C33), en bij het overnemen te wijzigen in de omschrijving en O2 van 44. 37-O5 weigert een gebruik zonder referentiecomponent ook via de API, maar 107-O9 en O10 slaan het op als onvolledig; 107 gaat voor, bij het overnemen te wijzigen in 37-O5 |
| Open vraag bij 32, *Afnemers uit andere sectoren* | Vervallen: de sector is impliciet per instantie van de catalogus (besluit van de redacteur); bij het overnemen te verwijderen, want de todo noemt haar niet meer |
| Data-migratie 30 | Dubbel, hier vervallen: 37-O6 (een gemigreerd gebruik zonder referentiecomponent) |
| De testdatabase | Aangevuld met BAG Extract 2.1. De testregels van de andere voorstellen blijven kloppen |

### Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Filteren (31-O1), Per samenwerking (31-O3), Filters (31-O4), Wie filtert (31-O7) | Applicatieoverzicht filteren (C24) |
| Plotten en exporteren (31-O2) | Applicatieoverzicht filteren (C24); het plotten en exporteren zelf vervalt: staat bij Referentiearchitectuur (C9, C16) en Aanbod vinden (C11) |
| Wat het applicatieoverzicht is (31-O5, O6) | Naar de inleiding van de criteria; O6 ook Gebruik van een samenwerking bekijken (C10) |
| Zoeken in al het gebruik (32-O1), Afnemers en contactpersoon (32-O2), Filters (32-O3) | Zoeken in al het gebruik (C25) |
| Twee ingangen (32-O4) | Zoeken in al het gebruik (C25), Applicatieoverzicht van een andere organisatie bekijken (C26) |
| Alles van elkaar zien (32-O5, O6), Uitzonderingen (32-O7) | Interne gegevens en documenten vastleggen (C4), Contractinformatie bekijken (C6); de inzage zelf staat bij Gebruik van andere organisaties bekijken (Toegangsbeveiliging C16) |
| Soort organisatie en rol (32-O8, O9), Functioneel beheerder en VNG-raadpleger (32-O10, O11) | Vervallen: staan bij Gebruik van andere organisaties bekijken (Toegangsbeveiliging C16); wie wat mag, staat in de autorisatiematrix |
| Aanbieder (32-O12) | Vervalt: staat bij Afnemers van het eigen aanbod bekijken (Toegangsbeveiliging C17) |
| Bezoeker (32-O13) | Afnemers van een applicatie bekijken (C28) |
| Andere overheden (32-O14) | Vervalt: geen handeling in de catalogus |
| Exports en API's (32-O15) | Interne gegevens en documenten vastleggen (C4) |
| Gluren bij de buren (33-O1, O2), Kiezen (33-O3), Filters (33-O4), Contact (33-O6, O7) | Applicatieoverzicht van een andere organisatie bekijken (C26) |
| Van welke organisatie (33-O5) | Vervalt: staat bij Gebruik van andere organisaties bekijken (Toegangsbeveiliging C16) |
| Vergelijkbare gemeenten (33-O8, O9) | Vergelijkbare gemeenten vinden (C27) |
| Dezelfde maat (33-O10) | Statistieken over het eigen applicatieoverzicht bekijken (C30), Advies over het eigen applicatielandschap vragen (C31) |
| Afnemers en vergelijkbare applicaties (34-O1) | Afnemers van een applicatie bekijken (C28), Vergelijkbare applicaties bekijken (C29) |
| Contact zoeken (34-O2), Aantal en namen (34-O3, O4), Alleen bevestigd (34-O5), Welke status telt (34-O6), Via een samenwerking (34-O7), Voorgesteld (34-O8), Wie (34-O9) | Afnemers van een applicatie bekijken (C28) en de inleiding van cluster 6 |
| Vergelijkbare applicaties (34-O10), Naast elkaar (34-O11) | Vergelijkbare applicaties bekijken (C29) |
| Toevoegen (35-O1), Eén handeling (35-O9), Eén gebruik (35-O10) | Applicatie toevoegen (C1) |
| Anderen zien het (35-O2) | Interne gegevens en documenten vastleggen (C4) |
| Wat toevoegen is (35-O3), Versie optioneel (35-O4) | Applicatie toevoegen (C1), Gebruik beschrijven (C2) |
| Alleen gemeente of samenwerking (35-O5), Wie (35-O6) | Naar de inleiding van de criteria |
| Niet gevonden (35-O7) | Vervalt: staat bij Ontbrekende applicatie registreren (Aanbod vastleggen C15) |
| Afgenomen dienst (35-O8) | Vervalt: staat bij Afgenomen dienst registreren (Aanbod vastleggen C32) |
| Niet meer leverbaar (35-O11) | Applicatie toevoegen (C1), Gebruik beschrijven (C2); de letterlijke tekst en de argumenten vervallen, en de import staat bij Spreadsheet importeren (Aanbod vinden C13) |
| Contractinformatie (36-O1), Optioneel (36-O2), Gegevens (36-O5) | Overeenkomst vastleggen (C5); wie haar ziet: Contractinformatie bekijken (C6) |
| Wie haar ziet (36-O3, O4, O6) | Contractinformatie bekijken (C6) |
| Alle informatie (37-O1, O2), Waarvoor (37-O3, O5), Naam van een gebruik (37-O4) | Gebruik beschrijven (C2), BIV-classificatie vastleggen (C3); hoe hij een concept kiest, vervalt: staat bij Referentiearchitectuur C5 |
| Gemigreerd gebruik (37-O6) | Vervalt: staat bij Data-migratie 30 |
| Overeenkomst en documenten (37-O7) | Overeenkomst vastleggen (C5), Interne gegevens en documenten vastleggen (C4) |
| Contactpersoon (37-O8) | Gebruik beschrijven (C2); wie te kiezen is, staat bij Contactpersoon kiezen (Toegangsbeveiliging C4) |
| Waar het draait en diensten (37-O9) | Vervalt: staat bij Aanbod vastleggen (C27, C32) |
| Interne notitie (37-O10, O11), Documenten (37-O13), Wat anderen zien (37-O14, O15) | Interne gegevens en documenten vastleggen (C4); O14 ook BIV-classificatie vastleggen (C3) |
| Notitie van een samenwerking (37-O12) | Gebruik van een samenwerking bekijken (C10) |
| Voorgestelde gebruiken (38-O1 tot en met O7) | Vervallen: dubbel met Gebruik voorstellen en Voorgesteld gebruik bevestigen of afwijzen (Aanbod vastleggen C24, C25) |
| Direct toevoegen (38-O8) | Applicatie toevoegen (C1) |
| Voor gemeenten registreren (39-O1, O2), Deelnemers kiezen (39-O4), Eén gebruik (39-O8), Uitbestede dienst (39-O11) | Gebruik voor deelnemers registreren (C9) |
| Meer samenwerkingen (39-O3), Deelnemers beheren (39-O5, O7) | Deelnemers van een samenwerking beheren (C8) |
| Signaal en beëindigen (39-O6) | Deelnemers van een samenwerking beheren (C8), Deelname aan een samenwerking beëindigen (C11) |
| In het applicatieoverzicht van de gemeente (39-O9), Deelname aan een gebruik (39-O10) | Gebruik van een samenwerking bekijken (C10) |
| Voorgesteld gebruik voor deelnemers (39-O12) | Vervalt: staat bij Voorgesteld gebruik bevestigen of afwijzen (Aanbod vastleggen C25) |
| Koppelingen registreren (40-O1), Voorzieningen uit de GEMMA (40-O4), Intermediair (40-O6), Volgorde (40-O10), Bestaande koppelingen (40-O11), Niet meer leverbaar (40-O27) | Koppeling kiezen (C12) |
| Geen versies (40-O2), Geen eigenaar (40-O9) | Naar de inleiding van cluster 3 |
| Intern en extern (40-O3) | Vervalt: staat in het GIV-Gemeenten |
| Wat hij vastlegt (40-O5), Verplicht en optioneel (40-O12), Registrator (40-O13) | Nieuwe koppeling beschrijven (C14) |
| Gebruik van dezelfde koppeling (40-O7) | Koppeling kiezen (C12), Nieuwe koppeling beschrijven (C14) |
| Wie registreert (40-O8) | Naar de inleiding van de criteria; de aanbod-beheerder: Ondersteuningsniveau geven (C17), Koppeling opvoeren als aanbieder (C19) |
| Niet te wijzigen (40-O14) | Verkeerde koppeling vervangen (C15) |
| Betrokken aanbieders (40-O15) | Naar de inleiding van cluster 3, Ondersteuningsniveau geven (C17); welke koppelingen hij ziet, staat bij Toegangsbeveiliging (C17, C18), en het voorstellen bij Aanbod vastleggen (C24) |
| Signaal (40-O16) | Signaal over een nieuwe koppeling bekijken (C16) |
| Eén niveau (40-O17), Waarden (40-O18), Datum van bevestiging (40-O19) | Ondersteuningsniveau geven (C17); intrekken: Ondersteuning intrekken (C20) |
| Aanbieder voert op (40-O20) | Koppeling opvoeren als aanbieder (C19) |
| Niveaus zichtbaar (40-O21) | Koppeling bekijken (C22) |
| Wie de gegevens bijhoudt (40-O22), Niet ondersteund (40-O23) | Ondersteuningsniveau geven (C17), Ondersteuning intrekken (C20) |
| Geen garantie (40-O24) | Naar de inleiding van cluster 4 |
| Conflict (40-O25) | Conflict over een koppeling afhandelen (C21), Ondersteuning intrekken (C20) |
| Einde van een koppeling (40-O26) | Verkeerde koppeling vervangen (C15), Ondersteuning intrekken (C20) |
| Dienstverlener uitnodigen (40-O28) | Vervalt: staat bij Dienstverlener uitnodigen voor een koppeling (Aanbod vastleggen C31) |
| Standaard en toelichting (41-O1) | Standaard bij het gebruik kiezen (C13), Nieuwe koppeling beschrijven (C14), Toelichting bij het gebruik geven (C32) |
| Anderen zien de kennis (41-O2) | Nieuwe koppeling beschrijven (C14), Koppeling bekijken (C22) |
| Keuze van de afnemer (41-O3, O4, O5, O6), Zelf bijhouden (41-O7) | Standaard bij het gebruik kiezen (C13) |
| Aansluitingen (41-O8, O9, O10, O11) | Aansluiting vastleggen (C18) |
| Signaal over een standaardversie (41-O12) | Vervalt: staat bij Signaal over een standaardversie afhandelen (Aanbod vastleggen C9) |
| Niveau per koppeling (41-O13) | Ondersteuningsniveau geven (C17) |
| Aansluiting tonen (41-O14), Alleen in gebruik (41-O15) | Koppeling bekijken (C22) |
| Statistieken (42-O1, O2), Wat telt (42-O3), Hosting (42-O4, O5), Vergelijken (42-O8), Zonder versie (42-O9), Niet meer leverbaar (42-O10) | Statistieken over het eigen applicatieoverzicht bekijken (C30) |
| Wie (42-O6), Andere statistieken (42-O7) | Vervallen: staan in de autorisatiematrix en bij Aanbod vinden (C16, C17) |
| Advies met AI (43-O1), Zonder applicatie (43-O3) | Advies over het eigen applicatielandschap vragen (C31) |
| Binnen de eigen inzage (43-O2) | Vervalt: staat bij Advies vragen (Aanbod vinden C19) |
| Uitwisselen met een bronsysteem (44-O1, O2, O3) | Gegevens uitwisselen via een bestand (C33); de uitwisseling via de API vervalt: staat bij API 105 en 107 |
| Diagram (45-O1, O2, O3), Intermediair (45-O4) | Koppelingendiagram bekijken (C23) |
| Beoordelen (46-O1, O2) | Blijft staan: na de eerste oplevering |
