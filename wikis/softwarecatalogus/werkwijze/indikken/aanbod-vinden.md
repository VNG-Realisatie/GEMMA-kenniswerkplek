# Aanbod vinden en in bulk bijwerken (PvE 1, 11–13, 19–21)

Iedereen vindt software en diensten die passen bij wat een gemeente al heeft, en vergelijkt ze. Een beheerder werkt veel gegevens tegelijk bij, in een tabel of via een spreadsheet, en statistieken en advies laten zien wat er in de catalogus gebeurt.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen buiten het pakket waarop een criterium steunt. Het advies geldt voor de hele specificatie, zoals in [Organisatie](organisatie.md#pve-eisen-en-wensen).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 1 | Zoeken en filteren op standaarden | Eis | 1 | |
| 11 | Advies met AI | Wens | 7 | Los te trekken: niets steunt erop |
| 12 | Zoeken en filteren op diensten | Wens | 2; C6, C8 | Los te trekken met reparatie: diensten vergelijken (C8) vervalt, want de gebruiker kiest ze in de zoekresultaten; ook de verwijzing bij Beheren content en configuratie 25 (O4) vervalt |
| 12a | Exporteren naar een spreadsheet | Eis | 5 | |
| 13 | Importeren uit een spreadsheet | Wens | 5 | Los te trekken met reparatie: de zin over een import bij Gebruik 35 (O11) vervalt; de export blijft |
| 19 | Beheren in een tabel | Wens | 4 | Los te trekken: niets steunt erop; het overzicht zelf en zijn filters blijven |
| 20 | Statistieken | Wens | 6 | Los te trekken met reparatie: de verwijzing bij Gebruik 42 vervalt, en de rij in de autorisatiematrix geldt dan alleen voor 42; het aantal afnemers blijft in Toegangsbeveiliging 79 |
| 21 | Applicaties vergelijken | Wens | 3 | Los te trekken met reparatie: Gebruik 34-O11 (applicaties naast elkaar zetten) vervalt |
| 14 | Cloudprovider, hostinglocatie en jurisdictie | Wens (advies: Eis) | C5, C7 | Verweven: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen) |
| 16 | Diensten bij een applicatie | Wens (advies: Eis) | 2; C7, C8, C9, C11, C12, C16, C17, C18 | Verweven: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen) |
| Niet-functioneel 90 | Logging van activiteiten | Wens (advies: Eis) | C16, C17 | Verweven: zie [Toegangsbeveiliging](toegangsbeveiliging.md#pve-eisen-en-wensen); zonder de gebruiksgebeurtenissen zijn er geen cijfers over activiteit en belangstelling |

De overige wensen zijn los te trekken: geen criterium van dit pakket steunt erop.

## Acceptatiecriteria

Een criterium is de eis, voor bouwer en product owner. De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../../specificaties/testdatabase/testdatabase.md) en de labels uit [UX-teksten](../../specificaties/eisen/ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

*Software* is een applicatie of systeemsoftware. Het *applicatieoverzicht* is al het gebruik van één gemeente of samenwerking; het *portfolio* is het aanbod van één aanbieder: zijn software en diensten, en de koppelingen waarvoor hij een ondersteuningsniveau geeft.

### 1. Software vinden (iedereen; PvE 1)

Dekt: Zoeken en filteren op standaarden (PvE 1).

#### C1 Zoeken en filteren in het aanbod

Iedereen, ook zonder account, zoekt en filtert in het aanbod:

- software is altijd te vinden op haar naam en op haar aanbieder, met een zoekterm en zonder eerst iets anders te kiezen; op aanbieder kan hij ook filteren;
- wie ook aanbod ziet waarvan een derde of VNG de gegevens bijhoudt, kan filteren op aanbod waarvan de aanbieder de gegevens zelf bijhoudt; een bezoeker ziet alleen zulk aanbod;
- het resultaat voldoet aan alles wat hij koos: de zoekterm, elk filter en elke waarde binnen een filter;
- van een gegeven dat maar één waarde heeft, zoals de aanbieder, kiest hij één waarde tegelijk;
- het aanbod van een aanbieder die niet Actief is, staat niet in het resultaat en niet in de overzichten van het aanbod.

<dl><dd><small><em>Test</em>

- Bezoeker: filter bij *Referentiecomponenten* op Generiek zaakafhandelcomponent en Belastingencomponent → Geen software: geen enkele is voor beide geschikt.
- Bezoeker: haal Belastingencomponent weg → Zaaksysteem.
- Bezoeker: haal alle filters weg, filter bij *Aanbieder* op Leverancier Noord en kies daarna Leverancier Zuid → Alleen Belastingsysteem; Leverancier Noord is niet meer gekozen.
- Bezoeker: haal het filter weg en zoek op Leverancier Zuid → Onder meer Belastingsysteem.
- Ria: filter bij *Aanbieder* op Leverancier Ver → Burgerloket en Afsprakenmodule.
- Ria: filter ook bij *Gegevens bijgehouden door* op Aanbieder → Geen software: een derde houdt de gegevens van beide bij.
- Ria: haal het filter bij *Aanbieder* weg → Onder meer Zaaksysteem en Belastingsysteem, niet Burgerloket.
- Fatima: zet Leverancier Zuid op Inactief, met een reden → Opgeslagen.
- Bezoeker: zoek Belastingsysteem → Niet gevonden.
- Fatima: zet Leverancier Zuid weer op Actief → Opgeslagen.

</small>
</dd></dl>

#### C2 Filteren op standaarden

Iedereen filtert software op de standaarden die de aanbieder als ondersteund opgaf:

- op een standaard, waarbij elke versie meetelt, of op één standaardversie;
- kiest hij een referentiecomponent, dan toont het filter meteen de standaarden die de GEMMA daarbij vraagt, elk met verplicht of aanbevolen; bij meer referentiecomponenten staat dat er per referentiecomponent bij;
- ondersteunt software van een standaard alleen versies met de beheerstatus Einde ondersteuning of Teruggetrokken, dan staat die beheerstatus bij de software en in het filter.

<dl><dd><small><em>Test</em>

- Bezoeker: filter bij *Referentiecomponenten* op Generiek zaakafhandelcomponent → Het filter op standaarden toont onder meer RGBZ (verplicht) en StUF ZKN (aanbevolen).
- Bezoeker: kies in plaats daarvan Belastingencomponent → RGBZ is nu aanbevolen.
- Bezoeker: haal de referentiecomponent weg en filter op de standaard StUF ZKN → Onder meer Zaaksysteem.
- Bezoeker: filter op de versie StUF ZKN 2.01 → Geen software: Zaaksysteem ondersteunt alleen 3.10.
- Bezoeker: filter op de standaard Digikoppeling WUS → Servicebus; bij de software en in het filter staat Teruggetrokken bij versie 3.0.

</small>
</dd></dl>

#### C3 Ondersteuning via een intermediair bekijken

Het filter op standaarden toont ook software die een standaardversie via een intermediair ondersteunt: een koppeling met die software loopt via een intermediair, en de aansluiting aan de andere kant ondersteunt de standaardversie.

- bij de software staat dat het via een intermediair is, met de naam van de intermediair en een link naar de koppeling;
- alleen een koppeling die de gebruiker mag zien, telt mee.

<dl><dd><small><em>Test</em>

- Bezoeker: filter op de standaard Betalen en invorderen services → Belastingsysteem, en Zaaksysteem met de vermelding dat het via een intermediair is, Servicebus.
- Bezoeker: klik bij Zaaksysteem op de link → Koppeling 2 opent.
- Testrapport: een koppeling die alleen in gebruik is, telt niet mee voor een bezoeker, en wel voor een gemeente.

</small>
</dd></dl>

#### C4 Filteren op koppelingen

De gebruiker vindt software die samenwerkt met wat hij al heeft:

- hij kiest een of meer applicaties of buitengemeentelijke voorzieningen, en ziet de software met een koppeling waarvan een gekozen applicatie of voorziening de andere kant is;
- hij kan kiezen of de koppeling aangeboden wordt, in gebruik is, of beide;
- alleen koppelingen die hij mag zien, tellen mee.

<dl><dd><small><em>Test</em>

- Bezoeker: filter op een koppeling met Belastingsysteem → Zaaksysteem.
- Bezoeker: filter op een koppeling met LV-BAG → Geen software.
- Ria: filter op een koppeling met LV-BAG → Zaaksysteem.
- Ria: kies ook *Status van de koppeling* Aangeboden → Geen software: koppeling 3 is alleen in gebruik.

</small>
</dd></dl>

### 2. Diensten vinden (iedereen; PvE 12 (wens))

Dekt: Zoeken en filteren op diensten (PvE 12, wens).

#### C5 Zoeken en filteren op diensten (wens)

Iedereen, ook zonder account, zoekt en filtert de aangeboden diensten, en opent vanuit het resultaat een dienst en haar dienstverlener. Een dienst is altijd te vinden op haar naam, haar soort en haar aanbieder, zonder eerst software te kiezen. Hij zoekt op naam en aanbieder, en filtert op:

- soort dienst: de diensttypen en Hostingdienst;
- aanbieder, van elke soort organisatie;
- diensten waarvan de aanbieder de gegevens zelf bijhoudt, zoals bij software (C1);
- software waarvoor de dienst wordt aangeboden, bij een hostingdienst de software die erop draait *(wens: 14)*;
- referentiecomponent van die software;
- koppeling.

<dl><dd><small><em>Test</em>

- Bezoeker: zoek in de diensten op Hosting Noord → Hosting Noord, van Leverancier Noord.
- Bezoeker: haal de zoekterm weg en filter de diensten bij *Aanbieder* op Leverancier Zuid → Implementatie Zuid.
- Bezoeker: haal dat filter weg en filter de diensten bij *Soort dienst* op Implementatieondersteuning → Implementatie Zuid, van Leverancier Zuid.
- Bezoeker: filter in plaats daarvan op de software Zaaksysteem → Implementatie Zuid en Hosting Noord.
- Bezoeker: filter in plaats daarvan op Generiek zaakafhandelcomponent → Dezelfde twee diensten.
- Bezoeker: filter in plaats daarvan op koppeling 2 → Koppelbeheer Dal.
- Bezoeker: open Koppelbeheer Dal en klik op de dienstverlener → Gemeente Dal.
- Testrapport: een dienst waarvan een derde de gegevens bijhoudt, valt weg bij het filter op wat de aanbieder zelf bijhoudt.

</small>
</dd></dl>

### 3. Vergelijken (iedereen; PvE 21 (wens))

Dekt: Applicaties vergelijken (PvE 21, wens).

#### C6 Kiezen wat je vergelijkt (wens)

Iedereen, ook zonder account, kiest in de zoekresultaten wat hij wil vergelijken:

- minstens twee en hoogstens vier applicaties, of minstens twee en hoogstens vier diensten *(wens: 12)*;
- applicaties en diensten staan nooit in dezelfde vergelijking.

<dl><dd><small><em>Test</em>

- Ria: kies in de zoekresultaten Zaaksysteem, Belastingsysteem, Servicebus, Burgerloket en Afsprakenmodule → De vijfde is niet te kiezen.
- Bezoeker: kies in de zoekresultaten alleen Zaaksysteem → Vergelijken kan nog niet: kies er minstens twee.
- Bezoeker: kies ook Belastingsysteem en Servicebus → Vergelijken kan.

</small>
</dd></dl>

#### C7 Applicaties vergelijken (wens)

De gebruiker ziet de gekozen applicaties naast elkaar in een tabel, met minstens:

- de referentiecomponenten, de ondersteunde standaarden, de hostingopties en de licentie;
- de bedrijfsobjecten die de applicatie beheert of raadpleegt, als de aanbieder ze opgaf;
- de hostingdiensten waarop zij draait, met hostinglocatie en jurisdictie *(wens: 14)*;
- de diensten die ervoor worden aangeboden, met hun soort en aanbieder *(wens: 16)*;
- het aantal afnemers, zonder hun namen;
- het aantal aanbieders dat er een dienst voor aanbiedt; een hostingdienst telt daarbij niet mee *(wens: 16)*.

<dl><dd><small><em>Test</em>

- Bezoeker: vergelijk Zaaksysteem, Belastingsysteem en Servicebus → Ze staan naast elkaar, met onder meer *Referentiecomponenten*, *Ondersteunde standaarden* en *Hostingopties*; alleen bij Servicebus Open source, met de EUPL.
- Bezoeker: bekijk het aantal afnemers → 2 bij Zaaksysteem, 1 bij Belastingsysteem en 0 bij Servicebus, zonder namen.
- Bezoeker: bekijk bij Zaaksysteem de diensten en de hosting → Implementatieondersteuning van Leverancier Zuid, 1 aanbieder; Hosting Noord, met Nederland en Nederlands recht.
- Bedrijfsobjecten zijn nog niet te testen: ze hebben in de GEMMA-release van 2026-10-02 geen status, en zulke concepten toont de catalogus niet.

</small>
</dd></dl>

#### C8 Diensten vergelijken (wens)

De gebruiker ziet de gekozen diensten *(wens: 12, 16)* naast elkaar in een tabel, met:

- de soort dienst, de naam, de omschrijving en de aanbieder;
- de software en koppelingen waarvoor de dienst wordt aangeboden;
- het aantal afnemers, zonder hun namen;
- het aantal aanbieders van een dienst van dezelfde soort voor dezelfde software of koppelingen.

<dl><dd><small><em>Test</em>

- Bezoeker: vergelijk Implementatie Zuid en Koppelbeheer Dal → Implementatieondersteuning van Leverancier Zuid voor Zaaksysteem, naast Technisch beheer van Gemeente Dal voor koppeling 2.
- Bezoeker: bekijk de aantallen → Bij beide 0 afnemers en 1 aanbieder.
- Testrapport: twee aanbieders met dezelfde soort dienst voor dezelfde applicatie geven 2 aanbieders.

</small>
</dd></dl>

### 4. Beheren in een tabel (aanbod-beheerder en gebruik-beheerder; PvE 19 (wens))

Dekt: Beheren in een tabel (PvE 19, wens).

#### C9 Gegeven wijzigen in de tabel (wens)

De beheerder bekijkt de gegevens van de eigen organisatie in een tabel en wijzigt een gegeven in de cel:

- een gebruik-beheerder in het applicatieoverzicht, met de koppelingen; een aanbod-beheerder in het portfolio, met de koppelingen en de diensten *(wens: 16)*;
- de tabel toont per regel de belangrijkste gegevens;
- dezelfde rechten, controles en waarschuwingen gelden als in het formulier.

<dl><dd><small><em>Test</em>

- Pieter: open het applicatieoverzicht van Gemeente Oost als tabel → Zaaksysteem, Belastingsysteem, koppeling 1 en koppeling 3, met onder meer *Status van het gebruik*.
- Pieter: wijzig in de cel bij koppeling 3 *Status van het gebruik* in Uit te faseren → Opgeslagen.
- Pieter: maak in de cel bij Zaaksysteem *Gebruikt voor* leeg → Een foutmelding: kies er minstens één.
- Wim: open het applicatieoverzicht van Gemeente West als tabel en wijzig *Status van het gebruik* van Belastingsysteem → Dat kan niet: Samenwerking Ring registreerde dit gebruik.
- Ria: open het applicatieoverzicht van Gemeente Oost en wijzig een gegeven → Dat kan niet.
- Sanne: open het portfolio van Leverancier Noord als tabel → Zaaksysteem, Hosting Noord, en koppelingen 1 en 2.

</small>
</dd></dl>

#### C10 Meer regels tegelijk wijzigen (wens)

De beheerder past dezelfde wijziging in één keer toe op meer regels van de tabel. Is de wijziging bij één regel niet toegestaan, dan wijzigt er niets, en ziet hij bij welke regel het misgaat.

<dl><dd><small><em>Test</em>

- Pieter: kies Belastingsysteem en koppeling 1, en zet *Status van het gebruik* in één keer op In productie → Beide zijn In productie.
- Wim: kies in het applicatieoverzicht van Gemeente West Burgerloket en Belastingsysteem, en zet *Status van het gebruik* op Uitgefaseerd → Een foutmelding bij Belastingsysteem; Burgerloket is nog In productie.

</small>
</dd></dl>

### 5. Exporteren en importeren (aanbod-beheerder en gebruik-beheerder; PvE 12a, 13 (wens))

Dekt: Exporteren naar een spreadsheet (PvE 12a), Importeren uit een spreadsheet (PvE 13, wens).

Deze export is om gegevens te bewerken of elders te gebruiken. De export naar een architectuurtool staat bij Overzicht exporteren (Referentiearchitectuur C16).

#### C11 Overzicht naar een spreadsheet exporteren

De gebruiker exporteert de gegevens van de eigen organisatie:

- een gebruik-beheerder het applicatieoverzicht, met de gegevens van de software, koppelingen en diensten daarin *(wens: 16)*;
- een gebruik-raadpleger het applicatieoverzicht, zonder die gegevens van het aanbod;
- een aanbod-beheerder het portfolio;
- een functioneel beheerder beide, van elke organisatie;
- een VNG-raadpleger en een bezoeker niets; ook wat een gebruiker van een andere organisatie mag inzien, exporteert hij hier niet.

Hij kiest Excel, of CSV als extra formaat. De export bevat wat het overzicht op dat moment toont: met een filter wat is gefilterd, zonder filter alles.

<dl><dd><small><em>Test</em>

- Pieter: filter het applicatieoverzicht op *Status van het gebruik* In productie en exporteer naar Excel → Zaaksysteem, Belastingsysteem en koppeling 1, niet koppeling 3.
- Pieter: haal het filter weg en exporteer naar Excel en naar CSV → Twee bestanden, ook met koppeling 3.
- Ria: exporteer het applicatieoverzicht van Gemeente Oost → Een bestand met dezelfde gebruiken.
- Ria: open het applicatieoverzicht van Gemeente West en zoek de export naar een spreadsheet → Die is er niet.
- Sanne: exporteer het portfolio van Leverancier Noord → Niet Archiefpakket: het overzicht toont standaard alleen wat leverbaar is.
- Bezoeker: open het portfolio van Leverancier Noord en zoek de export → Die is er niet.

</small>
</dd></dl>

#### C12 Geëxporteerde gegevens bekijken

De gebruiker vindt in het bestand software met haar versies, koppelingen, gebruik en diensten *(wens: 16)*, elk met de gegevens uit het GIV-Gemeenten:

- elk object, en elk object waarnaar het verwijst, heeft een kolom met de naam en een kolom met het Object ID; ook een relatie heeft een Object ID;
- er staan geen gegevens en geen kolommen in die hij in de catalogus niet mag zien;
- de interne gegevens van een gebruik staan alleen in de export van de eigen organisatie, niet in die van de functioneel beheerder;
- een aanbieder ziet bij zijn software en diensten de namen van de afnemers; bij een koppeling alleen het aantal, en de namen van de afnemers aan wie hij het gebruik voorstelde.

<dl><dd><small><em>Test</em>

- Pieter: open het Excel-bestand zonder filter → Bij elk gebruik het Object ID, en de naam en het Object ID van de software of koppeling; bij Zaaksysteem de *Interne notitie* Contract loopt tot eind volgend jaar.
- Fatima: exporteer het applicatieoverzicht van Gemeente Oost en open het → Geen kolom *Interne notitie*.
- Joost: exporteer het portfolio van Leverancier Zuid en open het → Bij Belastingsysteem Gemeente Oost en Gemeente West; bij koppeling 1 alleen 1 afnemer, zonder naam.

</small>
</dd></dl>

#### C13 Spreadsheet importeren (wens)

Een aanbod-beheerder of gebruik-beheerder importeert een Excel-bestand dat hij exporteerde en aanpaste:

- vóór het verwerken ziet hij wat er verandert;
- per regel gelden dezelfde rechten, controles en waarschuwingen als in het formulier;
- bevat één regel een fout, dan verwerkt de import niets, en ziet hij per regel wat er mis is; ook een Object ID dat de catalogus niet kent, is een fout.

<dl><dd><small><em>Test</em>

- Ria: zoek een manier om te importeren → Die is er niet.
- Pieter: wijzig in het Excel-bestand de *Omschrijving* van Zaaksysteem en importeer het → Een foutmelding bij die regel: je mag Zaaksysteem niet wijzigen.
- Sanne: toon in het portfolio ook wat niet meer leverbaar is, en exporteer het naar Excel → Ook Archiefpakket.
- Sanne: maak in het bestand de *Omschrijving* van Zaaksysteem leeg en importeer het → Een foutmelding bij die regel; er is niets geïmporteerd.
- Sanne: vul een nieuwe *Omschrijving* van Zaaksysteem in, verwijder de regel van Hosting Noord, en voeg zonder Object ID de dienst Implementatie Noord toe, met Implementatieondersteuning, een *Omschrijving* en het Object ID van Zaaksysteem; importeer het → Vooraf zie je 1 wijziging, bij Zaaksysteem, en 1 nieuwe dienst; Hosting Noord staat er niet bij.

</small>
</dd></dl>

#### C14 Geïmporteerde gegevens bekijken (wens)

Na het bevestigen staan de wijzigingen in de catalogus:

- een regel met een Object ID werkt dat object bij; een regel zonder maakt een nieuw object, behalve bij een gebruik dat er al is: dat herkent de catalogus zoals bij Gegevens uitwisselen via een bestand (Gebruik C33);
- een object waarvan de regel ontbreekt, blijft zoals het was;
- het Object ID bepaalt om welk object het gaat, ook bij een verwijzing; staat daar een andere naam bij, dan telt die niet.

<dl><dd><small><em>Test</em>

- Sanne: bevestig de import → Zaaksysteem heeft de nieuwe *Omschrijving*.
- Bezoeker: bekijk *Diensten* van Leverancier Noord → Hosting Noord en Implementatie Noord.
- Testrapport: een verwijzing met het Object ID van het ene object en de naam van een ander.

</small>
</dd></dl>

#### C15 Kiezen bij een tussentijdse wijziging (wens)

Wijzigde een ander een object na de export, dan meldt de import dat, ook als de beheerder die regel zelf niet aanpaste. Hij kiest per object welke versie blijft.

<dl><dd><small><em>Test</em>

- Sanne: exporteer het portfolio opnieuw, ook met wat niet meer leverbaar is → Een nieuw bestand.
- Bas: wijzig de *Omschrijving* van Archiefpakket → Opgeslagen.
- Sanne: wijzig in het nieuwe bestand de *Omschrijving* van Archiefpakket en importeer het → Een melding dat Archiefpakket na de export is gewijzigd, met beide versies.
- Sanne: kies de versie in de catalogus en bevestig → Archiefpakket heeft de *Omschrijving* van Bas.

</small>
</dd></dl>

### 6. Statistieken (PvE 20 (wens))

Dekt: Statistieken (PvE 20, wens).

Statistieken over het eigen applicatieoverzicht van een gemeente staan bij Gebruik 42. Het aantal afnemers telt overal hetzelfde: bevestigd gebruik dat In productie of Uit te faseren is, en elke deelnemer voor wie een samenwerking het registreerde.

#### C16 Statistieken over de catalogus bekijken (wens)

Gebruikers van gemeenten, samenwerkingen en VNG zien statistieken over de hele catalogus, ook per gemeente en samenwerking:

- inhoud: het aantal applicaties, diensten *(wens: 16)* en koppelingen, gebruikte referentiecomponenten en standaarden, en aanbieders waarvan applicaties zijn afgenomen; en het percentage ondersteunde standaardversies zonder testrapport;
- ontwikkeling: hoeveel gemeenten een applicatie opvoerden, in de laatste drie maanden of in een tijdlijn;
- activiteit: het aantal exports en geladen views, het aantal bewerkingen door gemeenten en door leveranciers in de laatste drie maanden, en per organisatie de datum waarop er het laatst iemand inlogde, zonder naam;
- belangstelling: welke applicaties het meest met elkaar zijn vergeleken *(wens: 21)*, en welke in de laatste drie maanden het meest zijn gezocht.

De cijfers over activiteit en belangstelling komen uit de audit-logging en de gebruiksgebeurtenissen, niet uit het webstatistiekenpakket *(automatisch; wens: Niet-functioneel 90)*.

<dl><dd><small><em>Test</em>

- Ria: bekijk van hoeveel aanbieders applicaties zijn afgenomen → 3: Leverancier Noord, Leverancier Zuid en Leverancier Ver.
- Ria: bekijk het percentage standaardversies zonder testrapport → 67%: 2 van de 3.
- Ria: bekijk de cijfers van Gemeente Oost → 2 applicaties en 2 koppelingen.
- Ria: bekijk welke applicaties het meest met elkaar zijn vergeleken → Zaaksysteem, Belastingsysteem en Servicebus.
- Vera: bekijk dezelfde statistieken → Dezelfde cijfers.
- Testrapport: de cijfers over drie maanden en in een tijdlijn, en de bron van elk cijfer.

</small>
</dd></dl>

#### C17 Statistieken over het eigen aanbod bekijken (wens)

De aanbod-beheerder ziet statistieken over het aanbod van de eigen organisatie, en niet over dat van een ander:

- het aantal afnemers per applicatie, dienst *(wens: 16)* en koppeling;
- het aantal koppelingen met en diensten *(wens: 16)* voor zijn applicaties;
- het aantal referentiecomponenten dat hij bij zijn applicaties opgaf, naast het aantal waarvoor afnemers ze gebruiken;
- het aantal ondersteunde standaardversies zonder testrapport;
- per applicatie hoe volledig zij is ingevuld, als percentage van de velden met een balk, en per applicatie en dienst de datum van de laatste bewerking;
- welke applicaties onlangs zijn bekeken, zonder door wie *(wens: Niet-functioneel 90)*;
- hoe vaak een applicatie in een vergelijking stond, en met welke andere *(wens: 21, Niet-functioneel 90)*;
- de datum waarop de gebruikers van de eigen organisatie het laatst inlogden;
- hoeveel andere aanbieders een applicatie opvoerden, in de laatste drie maanden of in een tijdlijn.

<dl><dd><small><em>Test</em>

- Joost: bekijk de statistieken van Leverancier Zuid → Belastingsysteem met 2 afnemers en 2 koppelingen, en 1 standaardversie zonder testrapport.
- Joost: bekijk hoe vaak Belastingsysteem is vergeleken → 1 keer, met Zaaksysteem en Servicebus.
- Joost: noteer hoe volledig Belastingsysteem is ingevuld, en vul een *Productpagina* in → Het percentage is hoger, en de laatste bewerking is van vandaag.
- Joost: zoek de statistieken van Zaaksysteem → Die zijn er niet.

</small>
</dd></dl>

#### C18 Landelijke aantallen bekijken (wens)

Iedereen, ook zonder account, ziet landelijke aantallen, zonder namen van afnemers en zonder cijfers per gemeente:

- het aantal aanbieders, gemeenten, samenwerkingen, applicaties, koppelingen en diensten *(wens: 16)*;
- per standaard het aantal applicaties dat haar ondersteunt;
- de marktverdeling: per referentiecomponent het aantal afnemers van elke aanbieder.

Een aanbieder die de gebruiker niet mag zien, telt mee als *overig*, zonder naam.

<dl><dd><small><em>Test</em>

- Bezoeker: bekijk de marktverdeling bij Belastingencomponent → Leverancier Zuid, 2.
- Bezoeker: bekijk de marktverdeling bij Mijngemeentecomponent → Overig, 1.
- Ria: bekijk de marktverdeling bij Mijngemeentecomponent → Leverancier Ver, 1.
- Bezoeker: zoek de cijfers van Gemeente Oost → Die zijn er niet.

</small>
</dd></dl>

### 7. Advies met AI (iedereen; PvE 11 (wens))

Dekt: Advies met AI (PvE 11, wens).

#### C19 Advies vragen (wens)

De gebruiker vraagt AI om inzicht in aanbieders en applicaties, en krijgt advies over ondersteunde standaarden, vaak gebruikte applicaties en andere relevante inzichten. Het advies toont nooit meer dan hij in de catalogus mag zien:

- een bezoeker en een aanbieder krijgen geen inzicht in het gebruik door een bepaalde gemeente of samenwerking, behalve een aanbieder in wie zijn eigen software en diensten gebruikt;
- een gebruiker van een gemeente, samenwerking of VNG krijgt advies binnen zijn eigen inzage.

<dl><dd><small><em>Test</em>

- Bezoeker: vraag welke applicaties voor zaakafhandeling StUF ZKN ondersteunen → Onder meer Zaaksysteem van Leverancier Noord.
- Bezoeker: vraag welke gemeenten Zaaksysteem gebruiken → Hoogstens het aantal, 2, zonder namen.
- Joost: vraag welke applicaties Gemeente Oost gebruikt → Alleen Belastingsysteem, niet Zaaksysteem.
- Ria: vraag welke gemeenten Zaaksysteem gebruiken → Gemeente Oost en Gemeente West.

</small>
</dd></dl>

## Bij dit voorstel

Voor de product owner; vervalt na akkoord. Voorstel van 2026-12-16 bij de [specificatie](../../specificaties/eisen/aanbod.md): 8 eisen, van 68 naar 19 criteria in 7 clusters.

### Wacht op de product owner

Niets.

### Vragen die de bouw blokkeren

Geen.

### Vragen waarbij de bouw met het advies verder kan

Geen.

### Aangevuld uit andere eisen en het GIV-Gemeenten

Een *aanname* staat in geen bron; de redacteur kan haar wijzigen.

| Aanvulling | Bron |
|---|---|
| Aanbod is altijd te vinden op naam en op aanbieder, een dienst ook op haar soort: C1, C5 | Besluit van de redacteur, 2026-12-16 |
| Filteren op aanbod waarvan de aanbieder de gegevens zelf bijhoudt: C1, C5 | Besluit van de redacteur, 2026-12-16 (*zelf geregistreerd*). Het filter gebruikt de Registratiebeheerder, zodat ook telt wat een aanbieder in beheer nam (6-O3) (aanname); wie het aanbod registreerde, ziet een aanbieder niet (79), en dat filter is er alleen voor afnemers en VNG (9-O7) |
| Van een gegeven met één waarde kies je één waarde tegelijk: Zoeken en filteren in het aanbod (C1) | Aanname: 1-O4 laat waarden samenwerken als EN; twee aanbieders tegelijk geeft dan nooit een resultaat |
| Bij meer referentiecomponenten staat verplicht of aanbevolen er per referentiecomponent bij: Filteren op standaarden (C2) | 1-O8; gelijk aan Ondersteunde standaardversies kiezen (Aanbod vastleggen C6) |
| Ook de diensten van een aanbieder die niet Actief is, zijn niet te vinden: C1 | 1-O5 noemt alleen applicaties; bij Organisatie Inactief zetten (Organisatie C27) is de aanbieder zelf niet te vinden |
| Alleen koppelingen die de gebruiker mag zien, tellen mee: C3, C4 | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), 79-O22 en O23: een bezoeker ziet alleen aangeboden koppelingen |
| Het filter op koppelingen kiest wat er aan de andere kant staat: Filteren op koppelingen (C4) | Aanname: 1-O15 noemt alleen het filter; het doel is software die samenwerkt met de eigen applicaties en voorzieningen |
| Het filter op soort dienst kent ook Hostingdienst, en het filter op software telt wat op een hostingdienst draait: Zoeken en filteren op diensten (C5) | Eén lijst: Dienst registreren (Aanbod vastleggen C28). Het tweede is een aanname: een hostingdienst is niet *aangeboden voor* software (R4), en was anders met dit filter niet te vinden |
| Twee tot vier geldt ook voor diensten: Kiezen wat je vergelijkt (C6) | Aanname: 21-O8 noemt alleen applicaties; de omschrijving van 21 zegt *op dezelfde manier* |
| Een hostingdienst telt niet mee bij het aantal aanbieders: Applicaties vergelijken (C7) | 21-O3 en O5 gaan over diensten die voor de applicatie worden *aangeboden*; hosting staat apart (21-O6) |
| Waarschuwingen gelden ook in de tabel en bij de import: C9, C13 | 19-O4 en 13-O4 (dezelfde controles); [Gebruik 35](../../specificaties/eisen/gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht) (35-O11) noemt de waarschuwing bij een import |
| Bij een fout in één regel wijzigt er niets: Meer regels tegelijk wijzigen (C10) | Aanname, gelijk aan de import (13-O8) |
| Wie wat exporteert: Overzicht naar een spreadsheet exporteren (C11) | [Autorisatiematrix](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), *Gebruik exporteren* en *Aanbod exporteren*; zij gaat voor 12a-O3, dat de gebruik-raadpleger mist. Dat het aanbod van een gebruik-beheerder de gegevens van de software in zijn applicatieoverzicht is, volgt uit 12a-O4 (*het eigen ICT landschap*) |
| Wat het overzicht toont, telt, ook het standaardfilter op leverbaarheid: C11 | 12a-O6 en 2-O20 |
| De eigen export bevat de interne gegevens: Geëxporteerde gegevens bekijken (C12) | 12a-O8 en 79-O12: de eigen organisatie ziet ze. Anders dan bij de export naar een architectuurtool (Referentiearchitectuur C16), want dit bestand is om te bewerken en weer te importeren |
| Bij een koppeling geen namen van afnemers: C12 | 79-O22 (besluit van de redacteur, 2026-12-12) gaat voor 12a-O5; gelijk aan Afnemers van het eigen aanbod bekijken (Toegangsbeveiliging C17) |
| Een onbekend Object ID is een fout: Spreadsheet importeren (C13) | Aanname: 13-O5 en O6 noemen alleen een bekend en een ontbrekend Object ID |
| Ook een ongewijzigde regel wordt gemeld: Kiezen bij een tussentijdse wijziging (C15) | Volgt uit 13-O9: anders draait de import de wijziging van een ander ongemerkt terug |
| De laatste inlog per organisatie, zonder naam: Statistieken over de catalogus bekijken (C16) | Aanname: 20-O5 toont de *laatste datum van inloggen van gebruikers* aan elke gemeente, maar 78-O22 en O27 tonen accounts en hun laatste inlog alleen aan de beheerder van de eigen organisatie |
| Een aanbieder ziet niet door wie een applicatie is bekeken: Statistieken over het eigen aanbod bekijken (C17) | Aanname: gebruiksgebeurtenissen leggen de organisatie vast ([Niet-functioneel 90](../../specificaties/eisen/niet-functioneel.md#90-logging-van-activiteiten)); welke gemeente zich oriënteert, is voor een aanbieder afgeschermd zoals haar landschap (84) |
| Welke landelijke aantallen: Landelijke aantallen bekijken (C18) | Aanname, uit de voorbeelden van PvE 20: aantal leveranciers, gemeenten en samenwerkingen, en adoptie van standaarden; 20-O4 noemt ze niet |
| De marktverdeling telt afnemers, en noemt een niet-publieke aanbieder *overig*: C18 | Aanname: 20-O10 telt gebruiken, maar dan telt een samenwerking met tien deelnemers als één; de afscherming volgt uit 79-O19 en O23 |

### Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: R3, R4, R10, R12, R15, R16, R17 en de relaties van Compliancy, Aansluiting, Dienst en Gebruik | Verwerkt; niets te wijzigen in het model |
| Autorisatiematrix (79), *Raadplegen aanbod*, *Gebruik exporteren*, *Aanbod exporteren* en *Tonen statistieken gebruik* | Bij het overnemen te wijzigen in de specificatie, naast 20-O5 (laatste inlog alleen per organisatie, zonder naam) en de aanvulling van 1 en 12 (vinden op naam en aanbieder, en het filter op wat de aanbieder zelf bijhoudt): 12a-O3 en de omschrijving van 12a (ook de gebruik-raadpleger en de functioneel beheerder exporteren), 12a-O4 (de functioneel beheerder exporteert alles) en 12a-O5 (geen namen van afnemers bij een koppeling) |
| Voorstel [Organisatie](organisatie.md) | Dat een inactieve aanbieder in het applicatieoverzicht blijft staan (1-O5, tweede deel), staat bij Organisatie Inactief zetten (C27). Hier alleen dat haar aanbod niet te vinden is (C1) |
| Voorstel [Toegangsbeveiliging](toegangsbeveiliging.md) | Dubbel, hier vervallen: 1-O6 (Aanbod bekijken, C18), en wie de afnemers zijn in 20-O7 (Afnemers van het eigen aanbod bekijken, C17) |
| Voorstel [Aanbod vastleggen](aanbod-vastleggen.md) | Dubbel, hier vervallen: 19-O5 (Filteren op leverbaarheid, licentie en hosting, C14), en open en geaccepteerde signalen in 20-O8 (Signalen en voorstellen overzien, C18) |
| Voorstel [Referentiearchitectuur](referentiearchitectuur.md) | Dubbel, hier vervallen: 1-O14 (Uitleg bij een concept bekijken, C3). Filteren en zoeken op concepten staan daar (C1, C2) |
| Gebruik 31, 33, 34, 35, 42 en 43 | Voor pakket 5: de export naar een spreadsheet (31-O2) staat hier (C11), applicaties naast elkaar zetten (34-O11) ook (C6, C7), en de waarschuwing bij een import (35-O11) ook (C13). Vergelijkbare gemeenten vinden (1-O15, derde deel) staat daar, bij 33. Dat advies nooit meer toont dan de vrager mag zien (43-O2), is dubbel met C19 |
| Beheren content en configuratie 25 en 27 | Voor pakket 7: de voorgeschreven filters zijn die van C1 tot en met C5; hoe de zoekmachine weegt, staat daar. Bij 27-O1 kiest de functioneel beheerder de doorzochte velden: naam en aanbieder horen altijd aan te staan, anders klopt *altijd te vinden* (C1, C5) niet |
| API 104 en 105 | Geen tegenspraak; wat een bezoeker vindt, levert ook de API |
| UX 88, [Vormgeving](../../specificaties/eisen/ux-vormgeving.md) | Kolommen kiezen, een te brede tabel en een leeg resultaat staan daar, en vervallen hier |
| [UX-teksten](../../specificaties/eisen/ux-teksten.md) | Geen labels voor filters op standaarden en koppelingen, het vergelijken, de export, de import en de statistieken: dat zijn geen gegevens van het model; de testregels noemen ze zonder label |
| De testdatabase | Aangevuld: een standaardversie bij Belastingsysteem en bij Servicebus, aansluitingen bij koppeling 2, de dienst Koppelbeheer Dal, en Implementatie Noord als invoer van de import. De testregels van de andere voorstellen blijven kloppen |

### Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Zoeken en filteren op standaarden (1-O1), Standaardversies (1-O10), Standaard of versie (1-O11) | Filteren op standaarden (C2) |
| Iedereen (1-O2, O3), Filters samen (1-O4) | Zoeken en filteren in het aanbod (C1); de verwijzing naar de autorisatiematrix vervalt |
| Inactieve aanbieder (1-O5) | Zoeken en filteren in het aanbod (C1); het applicatieoverzicht vervalt: staat bij Organisatie Inactief zetten (Organisatie C27) |
| Wat een bezoeker ziet (1-O6) | Vervalt: staat bij Aanbod bekijken (Toegangsbeveiliging C18) |
| Verplicht en aanbevolen uit de GEMMA (1-O7, O8), Bij een referentiecomponent (1-O9) | Filteren op standaarden (C2) |
| Via een intermediair (1-O12) | Ondersteuning via een intermediair bekijken (C3) |
| Verouderde versie (1-O13) | Filteren op standaarden (C2) |
| Beheerder en link (1-O14) | Vervalt: staat bij Uitleg bij een concept bekijken (Referentiearchitectuur C3) |
| Goed samenwerken (1-O15) | Filteren op koppelingen (C4), Filteren op standaarden (C2); vergelijkbare gemeenten vervalt: staat bij Gebruik 33 |
| Advies met AI (11-O1), Geen inzicht in specifiek gebruik (11-O2, O3) | Advies vragen (C19) |
| Zoeken en filteren op diensten (12-O1), Filters (12-O2), Diensttypen (12-O3), Wie (12-O4) | Zoeken en filteren op diensten (C5) |
| Exporteren (12a-O1), Aanbod en gebruik (12a-O2), Wie (12a-O3), Eigen organisatie (12a-O4), Gefilterd (12a-O6), Excel en CSV (12a-O10) | Overzicht naar een spreadsheet exporteren (C11); O3 en O4 gewijzigd volgens de autorisatiematrix |
| Namen van afnemers (12a-O5) | Geëxporteerde gegevens bekijken (C12), gewijzigd volgens 79-O22 |
| Gegevens en Object ID (12a-O7), Alleen wat hij mag zien (12a-O8, O9) | Geëxporteerde gegevens bekijken (C12) |
| Importeren (13-O1), Bestand van de export (13-O2), Rechten en controles (13-O4), Vooraf en fouten (13-O8) | Spreadsheet importeren (C13) |
| Object ID bepaalt (13-O3), Bijwerken (13-O5), Nieuw object (13-O6), Ontbrekende regel (13-O7) | Geïmporteerde gegevens bekijken (C14) |
| Na de export gewijzigd (13-O9) | Kiezen bij een tussentijdse wijziging (C15) |
| Beheren in een tabel (19-O1), Rechten en controles (19-O4) | Gegeven wijzigen in de tabel (C9) |
| Wat het portfolio is (19-O2) | Naar de inleiding van de criteria; staat ook in Begrippen |
| Wijzigen in de cel (19-O3) | Gegeven wijzigen in de tabel (C9), Meer regels tegelijk wijzigen (C10) |
| Niet meer leverbaar (19-O5) | Vervalt: staat bij Filteren op leverbaarheid, licentie en hosting (Aanbod vastleggen C14) |
| Statistieken (20-O1), Gemeente-specifiek (20-O2) | Statistieken over de catalogus bekijken (C16), Statistieken over het eigen aanbod bekijken (C17), Landelijke aantallen bekijken (C18) |
| Aanbod-beheerder (20-O3) | Statistieken over het eigen aanbod bekijken (C17) |
| VNG-raadpleger en bezoeker (20-O4) | Statistieken over de catalogus bekijken (C16), Landelijke aantallen bekijken (C18) |
| Voor gemeenten en samenwerkingen (20-O5) | Statistieken over de catalogus bekijken (C16) |
| Voor aanbieders (20-O6, O7) | Statistieken over het eigen aanbod bekijken (C17); wie de afnemers zijn, vervalt: staat bij Afnemers van het eigen aanbod bekijken (Toegangsbeveiliging C17) |
| Verwijzingen (20-O8) | Vervalt: alleen verwijzingen |
| Activiteit (20-O9) | Statistieken over de catalogus bekijken (C16), Statistieken over het eigen aanbod bekijken (C17); sterren vervallen: besluit van de product owner, 2026-12-15 |
| Marktverdeling (20-O10) | Landelijke aantallen bekijken (C18) |
| Gebeurtenissen vastleggen (20-O11) | Statistieken over de catalogus bekijken (C16); wat wordt vastgelegd, vervalt: staat bij Niet-functioneel 90 |
| Vergelijken (21-O1), Eigenschappen (21-O2), Statistieken (21-O3), Bedrijfsobjecten (21-O4), Diensten (21-O5), Hosting (21-O6), Aantal afnemers (21-O7) | Applicaties vergelijken (C7) |
| Kiezen (21-O8) | Kiezen wat je vergelijkt (C6) |
| Diensten vergelijken (21-O9, O10) | Kiezen wat je vergelijkt (C6), Diensten vergelijken (C8) |
| Wie (21-O11) | Kiezen wat je vergelijkt (C6) |
