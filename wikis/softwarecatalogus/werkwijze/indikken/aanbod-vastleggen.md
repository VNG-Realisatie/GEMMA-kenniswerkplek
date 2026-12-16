# Aanbod vastleggen (PvE 2–10, 14–18)

Een aanbieder registreert zijn software en diensten één keer, en houdt bij of hij ze levert en ondersteunt. Ontbreekt er iets, dan voert een afnemer het op namens de aanbieder, die de registratie daarna in beheer neemt.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen buiten het pakket waarop een criterium steunt. Het advies geldt voor de hele specificatie, zoals in [Organisatie](organisatie.md#pve-eisen-en-wensen).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 2 | Software registreren en classificeren | Eis | 1, 3, 4 | |
| 3 | Contactpersoon per applicatie | Eis | 1 | |
| 4 | Ondersteunde standaarden en testrapporten | Eis | 2 | |
| 5 | Licentievorm | Eis | 1, 4 | |
| 6 | Registraties van derden in beheer nemen | Eis | 6 | |
| 7 | On-premise of cloud | Eis | 1, 4 | |
| 8 | Afnemers van een applicatie registreren | Eis | 6, 8 | |
| 9 | Overzicht van door derden geregistreerde applicaties en aanbieders | Eis | 7 | |
| 10 | Ontbrekende applicaties opvoeren namens een aanbieder | Eis | 5 | |
| 14 | Cloudprovider, hostinglocatie en jurisdictie | Wens (advies: Eis) | 9; C28, C30, C33 | Verweven: R12 staat in het GIV-Gemeenten, en 15 kiest uit wat hier is vastgelegd |
| 15 | Waar een gebruikte applicatie draait | Wens (advies: Eis) | 9; C30, C33 | Verweven: R13 staat in het GIV-Gemeenten, en Gebruik 31 (filter op hostinglocatie), Gebruik 42 (cloudtransitie) en Data-migratie 30 steunen erop |
| 16 | Diensten bij een applicatie | Wens (advies: Eis) | 10; C10, C12, C13, C18, C19, C20, C21, C22, C23 | Verweven: de enige manier om een dienst te registreren, terwijl de PvE-tekst van 68 en 71 (Eis) en API 105 en 106 diensten vragen |
| 17 | Afgenomen diensten registreren | Wens | 10 | Los te trekken met reparatie: het gebruik van een dienst (R14), het filter op afgenomen diensten (Gebruik 31) en de uitbestede dienst van een samenwerking (Gebruik 39) vervallen; het model kan blijven |
| 18 | Dienstverleners beoordelen | Wens | Nog niet ingedikt | Los te trekken: niets steunt erop |
| 19 | Beheren in een tabel | Wens | C14 | Los te trekken: het filter op leverbaarheid blijft bij het zoeken in het aanbod |
| Beheren content en configuratie 26 | Beginschermen per rol | Wens | C9, C12, C17, C18, C24, C25, C31, C33 | Los te trekken met reparatie, zoals bij [Organisatie](organisatie.md#pve-eisen-en-wensen): de werkvoorraad blijft eis (2, 4, 6, 8, 10) |

De overige wensen zijn los te trekken: geen criterium van dit pakket steunt erop.

## Acceptatiecriteria

Een criterium is de eis, voor bouwer en product owner. De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../../specificaties/testdatabase/testdatabase.md) en de labels uit [UX-teksten](../../specificaties/eisen/ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

*Software* is een applicatie of systeemsoftware. Een *derde* is een organisatie die aanbod registreert namens een andere aanbieder.

### 1. Software registreren (aanbod-beheerder; PvE 2, 3, 5, 7)

Dekt: Software registreren en classificeren (PvE 2), Contactpersoon per applicatie (PvE 3), Licentievorm (PvE 5), On-premise of cloud (PvE 7).

Elke soort organisatie kan aanbieder zijn, ook een gemeente, samenwerking of community.

#### C1 Softwaregegevens invullen

De aanbod-beheerder registreert software van de eigen organisatie, één keer voor afnemers uit alle sectoren:

- hij kiest of het een applicatie of systeemsoftware is;
- hij vult de productnaam en een omschrijving in, en kiest of hij de software nog aan nieuwe afnemers levert;
- als hij wil, vult hij de productpagina en een logo in, en kiest hij contactpersonen uit de accounts van de eigen organisatie;
- als hij wil, kiest hij de software die er onderdeel van is (een suite), en bij een applicatie de bedrijfsobjecten die zij beheert of raadpleegt;
- de eigen organisatie is de aanbieder *(automatisch)*.

<dl><dd><small><em>Test</em>

- Sanne: registreer software voor Leverancier Noord en kies bij *Soort software* Systeemsoftware → Het veld *Technologiecomponenten* verschijnt, *Referentiecomponenten* en *Bedrijfsobjecten* niet.
- Sanne: kies in plaats daarvan Applicatie → De velden *Referentiecomponenten* en *Bedrijfsobjecten* verschijnen.
- Sanne: vul in: *Productnaam* Subsidiesysteem, een *Omschrijving* en bij *Leverbaarheid* Leverbaar → Alles is ingevuld; *Contactpersonen aanbieder* mag leeg blijven.

</small>
</dd></dl>

#### C2 Software classificeren

De aanbod-beheerder kiest waarvoor de software geschikt is:

- bij een applicatie een of meer referentiecomponenten; minstens één is verplicht;
- bij systeemsoftware een of meer technologiecomponenten;
- de concepten komen uit de referentiearchitectuur van een sector; de catalogus ondersteunt er meer naast elkaar, en de GEMMA is de eerste *(automatisch)*;
- afnemers vinden de software met de filters van de referentiearchitectuur van hun eigen sector *(automatisch)*.

<dl><dd><small><em>Test</em>

- Sanne: ga verder zonder keuze bij *Referentiecomponenten* → Een foutmelding: kies er minstens één.
- Sanne: kies Subsidiecomponent en Baliecomponent → Beide staan bij *Referentiecomponenten*.
- Het kiezen van technologiecomponenten is nog niet te testen: in de GEMMA-release van 2026-10-02 zijn ze in ontwikkeling, en zulke concepten toont de catalogus niet.
- Testrapport: een tweede referentiearchitectuur naast de GEMMA, met eigen filters.

</small>
</dd></dl>

#### C3 Licentie kiezen

De aanbod-beheerder kiest één licentievorm, open source of gesloten:

- bij open source kiest hij ook de licentie uit de lijst; dat is verplicht;
- de lijst bevat minstens MIT, GPL, Apache, BSD en EUPL, zonder versienummer, met de meest voorkomende bovenaan;
- als hij wil, legt hij een link naar de licentievoorwaarden vast.

<dl><dd><small><em>Test</em>

- Sanne: kies bij *Licentievorm* Open source en ga verder zonder *Licentie* → Een foutmelding: kies een licentie.
- Sanne: open *Licentie* → Onder meer MIT, GPL, Apache, BSD en EUPL, zonder versienummer.
- Sanne: kies EUPL en vul bij *Licentievoorwaarden* `www.noord.example/licentie` in → Beide zijn ingevuld.

</small>
</dd></dl>

#### C4 Hostingopties kiezen

De aanbod-beheerder kiest alle manieren waarop hij de software levert:

- On-premises (self managed), IaaS, PaaS en SaaS, een of meer tegelijk;
- bij elke waarde staat welke lagen de aanbieder beheert en welke de afnemer.

<dl><dd><small><em>Test</em>

- Sanne: open *Hostingopties* → Vier waarden, elk met uitleg over wie wat beheert.
- Sanne: kies alleen SaaS → SaaS is gekozen.

</small>
</dd></dl>

#### C5 Versies bijhouden

De aanbod-beheerder houdt de versies van de software bij:

- software heeft minstens één versie; voert hij er geen op, dan maakt de catalogus er één, de actuele versie, met de ondersteuningsstatus Ondersteund;
- kan de afnemer de software zelf hosten (On-premises, IaaS of PaaS), dan voert hij zo veel versies op als hij wil, elk met een ondersteuningsstatus;
- is de software er alleen als SaaS, dan blijft het bij die ene versie.

Na het opslaan is de software publiek, en ziet iedereen deze gegevens.

<dl><dd><small><em>Test</em>

- Sanne: bekijk *Versies* terwijl alleen SaaS is gekozen → Eén versie, zonder mogelijkheid er een toe te voegen.
- Sanne: kies bij *Hostingopties* in plaats van SaaS On-premises (self managed) en PaaS → Je kunt versies toevoegen.
- Sanne: voeg de versies 1.0 en 2.0 toe, met *Ondersteuning van de versie* Ondersteund, en sla op → Subsidiesysteem staat bij *Applicaties en systeemsoftware* van Leverancier Noord, met beide versies.
- Bezoeker: zoek Subsidiesysteem → Gevonden, met Leverancier Noord, de EUPL en de hostingopties.
- Bezoeker: filter het aanbod op Subsidiecomponent → Subsidiesysteem.
- Ria: zoek een manier om software te registreren → Die is er niet.

</small>
</dd></dl>

### 2. Ondersteunde standaarden (aanbod-beheerder en iedereen; PvE 4)

Dekt: Ondersteunde standaarden en testrapporten (PvE 4).

#### C6 Ondersteunde standaardversies kiezen

De aanbod-beheerder kiest welke standaardversies de software ondersteunt:

- de keuzelijst toont de standaarden die in de GEMMA bij de gekozen referentiecomponenten horen, met per referentiecomponent of de standaard verplicht of aanbevolen is;
- de lijst verandert mee met de gekozen referentiecomponenten;
- hij kan ook een andere standaard uit de GEMMA kiezen;
- hij kiest altijd een versie, niet alleen een standaard; ook een versie met de beheerstatus Einde ondersteuning of Teruggetrokken;
- als aanvullende uitleg staat bij een standaard haar beheerder, hoe een aanbieder de ondersteuning aantoont, en een link naar beide.

<dl><dd><small><em>Test</em>

- Sanne: open bij Zaaksysteem de keuzelijst van *Ondersteunde standaarden* → Onder meer RGBZ (verplicht) en StUF ZKN (aanbevolen).
- Sanne: voeg bij *Referentiecomponenten* Subsidiecomponent toe, zonder op te slaan → Ook Catalogi API-standaard (verplicht); bij Zaak- en documentservices staat verplicht voor het Generiek zaakafhandelcomponent en aanbevolen voor het Subsidiecomponent.
- Sanne: haal Subsidiecomponent weer weg → Catalogi API-standaard staat niet meer in de lijst.
- Sanne: open de uitleg bij StUF ZKN → VNG Realisatie, een link naar de standaard en een link naar StUF Testplatform.
- Sanne: kies RGBZ 1.0 en StUF ZKN 2.01 en sla op → Beide staan erbij, naast StUF ZKN 3.10.

</small>
</dd></dl>

#### C7 Testrapport toevoegen

De aanbod-beheerder voegt bij een ondersteunde standaardversie een of meer testrapporten toe:

- als link of als bestand;
- de aanbieder is verantwoordelijk voor het rapport; niemand controleert het.

<dl><dd><small><em>Test</em>

- Sanne: voeg bij RGBZ 1.0 een testrapport toe, met *Link* `www.noord.example/rgbz` en *Datum van het document* vandaag → Het staat bij RGBZ 1.0.

</small>
</dd></dl>

#### C8 Ondersteunde standaarden bekijken

Iedereen ziet bij software de ondersteunde standaardversies, in drie groepen:

- *verplicht* en *aanbevolen*: de versies met de beheerstatus In ontwikkeling of In gebruik, van standaarden die bij haar referentiecomponenten horen; een standaard die bij één referentiecomponent verplicht is, staat onder *verplicht*;
- *overige standaardversies*: de versies met een andere beheerstatus en die van andere standaarden, elk met haar beheerstatus.

Verder:

- bij een standaardversie staan de testrapporten, met de datum en de aanbieder, en de uitleg over de standaard;
- voor de groep telt de beheerstatus van de versie, niet de status van de standaard *(automatisch)*;
- wijzigt een nieuwe GEMMA-release de beheerstatus, dan blijft de ondersteuning staan en verschuift de versie naar de juiste groep *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: open Zaaksysteem → Onder verplicht RGBZ 1.0, onder aanbevolen StUF ZKN 3.10, onder overige standaardversies StUF ZKN 2.01 met Teruggetrokken.
- Bezoeker: bekijk StUF ZKN 3.10 → Testrapport Zaaksysteem, van 2 maanden geleden, van Leverancier Noord.
- Testrapport: een gewijzigde beheerstatus in een nieuwe GEMMA-release, en een standaard met een andere status dan haar versie.

</small>
</dd></dl>

#### C9 Signaal over een standaardversie afhandelen

Gebruikt een afnemer bij een koppeling met de software een standaardversie die de aanbieder niet als ondersteund opgaf, of ondersteunt een aansluiting van de koppeling haar:

- dan krijgt de aanbod-beheerder een signaal in zijn werkvoorraad, met die standaardversie en zonder de naam van de afnemer;
- hij beslist zelf of hij haar als ondersteund opgeeft.

Neemt hij een registratie in beheer, dan ziet hij ook daar die standaardversies.

<dl><dd><small><em>Test</em>

- Pieter: kies bij je gebruik van koppeling 1 bij *Standaarden* StUF BG 3.10 en sla op → Zij staat bij het gebruik.
- Joost: open de werkvoorraad → Een signaal over StUF BG 3.10 bij Belastingsysteem; Gemeente Oost staat er niet bij.
- Sanne: open het signaal over StUF BG 3.10 bij Zaaksysteem en geef haar op als ondersteund → Bij Zaaksysteem staat zij onder overige standaardversies, met In gebruik.

</small>
</dd></dl>

### 3. Levering en ondersteuning beëindigen (aanbod-beheerder en gebruik-beheerder; PvE 2)

Dekt: Software registreren en classificeren (PvE 2).

Of de software *leverbaar* is en of een versie *ondersteund* is, staat los van elkaar: wie niet meer levert, kan nog wel ondersteunen.

#### C10 Software niet meer leverbaar maken

De aanbod-beheerder levert de software niet meer aan nieuwe afnemers:

- hij vult een datum in, die verplicht is en in de toekomst mag liggen;
- vooraf ziet hij welke gebruiken en koppelingen naar de software verwijzen, en welke diensten *(wens: 16)*; bij een koppeling ziet hij niet wie haar gebruikt;
- het gebruik, de koppelingen, de diensten en de overeenkomsten blijven staan, en de gebruiksstatus verandert niet;
- elke versie houdt haar ondersteuningsstatus; bij de software staat die per versie, met de datum;
- hij kan de datum wijzigen of de software weer leverbaar maken; dan krijgen de afnemers opnieuw een signaal.

<dl><dd><small><em>Test</em>

- Joost: kies bij Belastingsysteem Niet meer leverbaar, zonder datum → Een foutmelding bij *Datum niet meer leverbaar*.
- Joost: vul een datum over een maand in → Een waarschuwing met het gebruik van Gemeente Oost en Samenwerking Ring, en koppelingen 1 en 2 zonder afnemers.
- Joost: bevestig → Bij Belastingsysteem Niet meer leverbaar, met de datum; versie 1.0 is nog Ondersteund.

</small>
</dd></dl>

#### C11 Ondersteuning van een versie beëindigen

De aanbod-beheerder geeft een versie einde ondersteuning:

- hij vult een datum in, die verplicht is en in de toekomst mag liggen;
- het gebruik blijft staan, en de gebruiksstatus verandert niet.

Is het de laatste ondersteunde versie, dan:

- vraagt de catalogus bij het opslaan of de software niet meer leverbaar is, als zij dat nog wel is; antwoordt hij nee, dan blijft zij leverbaar;
- trekt de catalogus op die datum de ondersteuningsniveaus in die zijn organisatie gaf voor koppelingen met de software, behalve Niet ondersteund; vooraf ziet hij welke;
- blijven de ondersteuningsniveaus van andere aanbieders staan, en ook hun diensten *(wens: 16)*.

<dl><dd><small><em>Test</em>

- Sanne: geef bij Subsidiesysteem versie 1.0 Einde ondersteuning, met bij *Datum einde ondersteuning* vandaag → Opgeslagen, zonder vraag.
- Sanne: geef ook versie 2.0 Einde ondersteuning → De vraag of Subsidiesysteem niet meer leverbaar is.
- Sanne: antwoord nee → *Leverbaarheid* blijft Leverbaar.
- Joost: geef bij Belastingsysteem versie 1.0 Einde ondersteuning, met de datum van vandaag → Een waarschuwing dat je ondersteuningsniveaus voor koppelingen 1 en 2 vervallen.
- Joost: bevestig → Versie 1.0 heeft Einde ondersteuning.
- Bezoeker: open koppeling 1 → Leverancier Noord heeft Onderdeel van het product, Leverancier Zuid geen uitspraak.
- Testrapport: bij een datum in de toekomst vervallen de ondersteuningsniveaus pas op die datum.

</small>
</dd></dl>

#### C12 Signaal over levering of ondersteuning bekijken

Wie door het einde van levering of ondersteuning wordt geraakt, krijgt meteen een signaal in zijn werkvoorraad, ook bij een datum in de toekomst:

- bij software die niet meer leverbaar is: de gebruik-beheerders van alle afnemers, met de aanbieder, de datum, dat zij de software kunnen blijven gebruiken, en of hun versie nog wordt ondersteund;
- bij een versie met einde ondersteuning: de gebruik-beheerders van de afnemers die deze versie bij hun gebruik vastlegden, met de versie en de datum;
- is het de laatste ondersteunde versie: alle afnemers van de software, en die van de koppelingen waarvan het ondersteuningsniveau vervalt;
- bij niet meer leverbaar en bij de laatste ondersteunde versie ook de andere aanbieders die een koppeling met de software ondersteunen of er een dienst voor bieden *(dienst: wens: 16)*; zij beslissen zelf wat zij doen.

In het applicatieoverzicht van de afnemer staat bij het gebruik of de software leverbaar is en of de gebruikte versie wordt ondersteund. Heeft het gebruik geen versie, dan staat erbij dat de afnemer geen signalen over de ondersteuning van haar versie krijgt.

<dl><dd><small><em>Test</em>

- Pieter: open de werkvoorraad → Signalen dat Belastingsysteem over een maand niet meer leverbaar is en dat versie 1.0 vanaf vandaag niet meer wordt ondersteund.
- Pieter: open het applicatieoverzicht van Gemeente Oost → Bij Belastingsysteem Niet meer leverbaar en Einde ondersteuning; *Status van het gebruik* is nog Gepland.
- Sanne: open de werkvoorraad → Een signaal over Belastingsysteem, bij koppelingen 1 en 2; je eigen ondersteuningsniveaus zijn niet veranderd.
- Wim: kies Samenwerking Ring en haal bij het gebruik van Belastingsysteem versie 1.0 weg bij *Versies in gebruik* → Bij het gebruik staat dat je geen signalen over de ondersteuning van je versie krijgt.

</small>
</dd></dl>

#### C13 Software verwijderen

De aanbod-beheerder verwijdert software waar niets naar verwijst, bijvoorbeeld omdat zij per vergissing is geregistreerd:

- verwijst er een gebruik of koppeling naar, of een dienst *(wens: 16)*, dan kan hij haar niet verwijderen, alleen niet meer leverbaar maken;
- de catalogus toont dan wat ernaar verwijst; bij een koppeling niet wie haar gebruikt.

<dl><dd><small><em>Test</em>

- Joost: verwijder Belastingsysteem → Dat kan niet; je ziet de gebruiken en koppelingen die ernaar verwijzen.
- Sanne: verwijder Subsidiesysteem en bevestig → Het staat niet meer bij Leverancier Noord.

</small>
</dd></dl>

### 4. Aanbod filteren (iedereen; PvE 2, 5, 7)

Dekt: Software registreren en classificeren (PvE 2), Licentievorm (PvE 5), On-premise of cloud (PvE 7).

#### C14 Filteren op leverbaarheid, licentie en hosting

Iedereen filtert het aanbod op:

- leverbaarheid: bij het zoeken in het aanbod, en in het eigen portfolio van een aanbieder *(wens: 19)*, staat dit filter standaard op leverbaar; software valt pas weg als de datum voorbij is, en het overzicht noemt hoeveel er daardoor niet is getoond en toont die met één handeling;
- licentie: open source of gesloten, en de naam van de licentie;
- hosting: on-premise of cloud, en onder cloud IaaS, PaaS en SaaS.

<dl><dd><small><em>Test</em>

- Bezoeker: zoek Archiefpakket → Niet in het resultaat, met de melding dat 1 applicatie niet is getoond.
- Bezoeker: toon wat niet is getoond → Archiefpakket, met Niet meer leverbaar.
- Bezoeker: zoek Belastingsysteem → Gevonden: de datum is nog niet voorbij.
- Bezoeker: filter op de licentie EUPL → Servicebus, niet Zaaksysteem.
- Bezoeker: filter op cloud en daarna op SaaS → Beide keren Zaaksysteem, niet Servicebus.
- Sanne: open het portfolio van Leverancier Noord → Zaaksysteem; Archiefpakket is niet getoond.

</small>
</dd></dl>

### 5. Ontbrekende applicaties opvoeren (gebruik-beheerder en functioneel beheerder; PvE 10)

Dekt: Ontbrekende applicaties opvoeren namens een aanbieder (PvE 10).

#### C15 Ontbrekende applicatie registreren

Een gebruik-beheerder registreert een applicatie die ontbreekt, namens haar aanbieder:

- hij zoekt eerst de applicatie; pas als hij haar niet vindt, registreert hij haar;
- hij kiest de aanbieder door te typen, of registreert eerst de ontbrekende aanbieder;
- hij vult de productnaam en de versie in als vrije tekst, en kiest de referentiecomponenten en de ondersteunde standaardversies;
- andere verplichte gegevens, zoals de omschrijving en de licentievorm, mag hij openlaten; de applicatie is dan onvolledig, tot de aanbieder haar in beheer neemt;
- het formulier vraagt geen contactpersoon.

De applicatie heeft daarna de vermelding *Gegevens bijgehouden door derde*, die altijd te zien is:

- hij en andere gemeenten en samenwerkingen kunnen haar opnemen in hun applicatieoverzicht, ook als de aanbieder nooit deelneemt;
- alleen de organisatie die haar registreerde en de functioneel beheerder wijzigen haar, tot de aanbieder haar in beheer neemt of weigert;
- welke organisatie haar registreerde, blijft vastgelegd.

Een aanbod-beheerder kan dat ook, maar alleen voor een applicatie waarmee hij een koppeling registreert.

<dl><dd><small><em>Test</em>

- Pieter: zoek Baliesysteem → Niet gevonden; je kunt haar registreren.
- Pieter: typ Zuid bij *Aanbieder* → Leverancier Zuid.
- Pieter: registreer Baliesysteem voor Leverancier Zuid, met versie 1.0 en Baliecomponent, zonder *Omschrijving* en *Licentievorm* → Opgeslagen, met *Gegevens bijgehouden door* Derde; er was geen veld voor een contactpersoon.
- Wim: kies Gemeente West en voeg Baliesysteem toe aan het applicatieoverzicht → Het staat erin, met *Gegevens bijgehouden door* Derde.
- Wim: wijzig de *Omschrijving* van Baliesysteem → Dat kan niet.
- Wim: registreer voor Leverancier Noord Zaaksysteem Online, met Generiek zaakafhandelcomponent, en voeg het toe aan het applicatieoverzicht met *Status van het gebruik* In productie → Gemeente West gebruikt Zaaksysteem en Zaaksysteem Online.
- Sanne: registreer een koppeling van Zaaksysteem met een applicatie die je niet vindt → Je kunt die applicatie registreren namens een andere aanbieder; annuleer.

</small>
</dd></dl>

#### C16 Ontbrekende aanbieder uitnodigen

De gemeente of samenwerking die een ontbrekende aanbieder registreerde, nodigt haar uit om deel te nemen:

- met een formulier in de catalogus, dat een standaardtekst verstuurt met een link naar het aanmeldformulier;
- de functioneel beheerder ziet de uitnodiging in zijn overzicht van verstuurde uitnodigingen.

<dl><dd><small><em>Test</em>

- Pieter: nodig Leverancier Ver uit → Een formulier met een standaardtekst en de link naar het aanmeldformulier; na het versturen een bevestiging.
- Fatima: open de verstuurde uitnodigingen → Leverancier Ver, met de datum van vandaag, zonder reactie.

</small>
</dd></dl>

#### C17 Aanbieder opvolgen die zich niet aanmeldt

Heeft een ontbrekende aanbieder zich vier weken na haar registratie niet aangemeld, ook als er geen uitnodiging is verstuurd:

- dan krijgt de functioneel beheerder een signaal in zijn werkvoorraad, en neemt VNG het contact over;
- de functioneel beheerder kan de termijn van vier weken aanpassen.

<dl><dd><small><em>Test</em>

- Fatima: wijzig de termijn in zes weken → Opgeslagen.
- Testrapport: na de termijn een signaal, met en zonder uitnodiging.

</small>
</dd></dl>

### 6. Registraties in beheer nemen (aanbod-beheerder; PvE 6, 8)

Dekt: Registraties van derden in beheer nemen (PvE 6), Afnemers van een applicatie registreren (PvE 8).

#### C18 Signalen en voorstellen overzien

De aanbod-beheerder krijgt een signaal in zijn werkvoorraad van elke applicatie, en elke dienst *(wens: 16)*, die een derde voor zijn organisatie registreerde:

- een nieuwe aanbieder krijgt die signalen zodra zij is geactiveerd;
- hij ziet niet welke organisatie de registratie maakte;
- één overzicht toont de signalen en de gebruiken die hij zelf voorstelde, open en geaccepteerd.

<dl><dd><small><em>Test</em>

- Joost: open de werkvoorraad → Een signaal over Baliesysteem; Gemeente Oost staat er niet bij.
- Sanne: open het overzicht van signalen en voorstellen → Open: Zaaksysteem Online.
- Testrapport: na de activering van een aanbieder een signaal per applicatie die derden voor haar registreerden.

</small>
</dd></dl>

#### C19 Registratie in beheer nemen

De aanbod-beheerder neemt een registratie van zijn organisatie in beheer die een derde of VNG bijhoudt:

- eerst vult hij de verplichte gegevens in die ontbreken;
- de vermelding *Gegevens bijgehouden door* vervalt, en de registratie is publiek;
- vanaf dan wijzigt zijn organisatie haar, en de derde niet meer;
- het gebruik van afnemers blijft staan;
- welke organisatie haar registreerde, blijft vastgelegd *(automatisch)*.

<dl><dd><small><em>Test</em>

- Joost: neem Baliesysteem in beheer → Je moet eerst onder meer *Omschrijving*, *Hostingopties* en *Licentievorm* invullen.
- Joost: vul ze in, met On-premises (self managed) en PaaS, en bevestig → Baliesysteem staat bij Leverancier Zuid, zonder de vermelding Derde.
- Bezoeker: zoek Baliesysteem → Gevonden.
- Pieter: wijzig Baliesysteem → Dat kan niet meer.
- Wim: open het applicatieoverzicht van Gemeente West → Baliesysteem staat er nog.

</small>
</dd></dl>

#### C20 Registratie weigeren

De aanbod-beheerder weigert een registratie in beheer te nemen:

- met een reden, die verplicht is;
- VNG houdt haar dan bij, met de vermelding *Gegevens bijgehouden door VNG*, en de derde kan haar niet meer wijzigen;
- de functioneel beheerder handelt haar af;
- later kan de aanbod-beheerder haar alsnog in beheer nemen.

<dl><dd><small><em>Test</em>

- Sanne: weiger Zaaksysteem Online zonder reden → Dat kan niet: de reden is verplicht.
- Sanne: vul in dat het hetzelfde is als Zaaksysteem en bevestig → Het signaal is weg.
- Wim: open Zaaksysteem Online → *Gegevens bijgehouden door* VNG; je kunt het niet wijzigen.

</small>
</dd></dl>

### 7. Registraties van derden beheren (functioneel beheerder; PvE 9)

Dekt: Overzicht van door derden geregistreerde applicaties en aanbieders (PvE 9).

#### C21 Registraties van derden overzien

De functioneel beheerder heeft een overzicht van alle applicaties en aanbieders die een derde bijhoudt, en alle diensten *(wens: 16)*:

- ook wat een aanbieder weigerde in beheer te nemen, met de reden;
- hij kan ze wijzigen.

Gebruikers van gemeenten, samenwerkingen en VNG kunnen het aanbod filteren op de organisatie die het registreerde; een bezoeker en een aanbieder hebben dat filter niet.

<dl><dd><small><em>Test</em>

- Fatima: open het overzicht → Leverancier Ver, Burgerloket en Afsprakenmodule, en Zaaksysteem Online met de reden van Leverancier Noord; Baliesysteem staat er niet in.
- Fatima: wijzig de *Omschrijving* van Afsprakenmodule → Opgeslagen.
- Ria: filter het aanbod bij *Geregistreerd door* op Gemeente Oost → Burgerloket, Afsprakenmodule en Baliesysteem.
- Joost: zoek het filter *Geregistreerd door* → Het is er niet.

</small>
</dd></dl>

#### C22 Applicaties samenvoegen

De functioneel beheerder voegt een applicatie samen met een andere:

- een applicatie die een derde of VNG bijhoudt, met een andere zulke applicatie of met een applicatie van de aanbieder;
- twee applicaties van dezelfde aanbieder alleen op verzoek van die aanbieder; een aanbod-beheerder kan zelf niet samenvoegen, omdat hij dan het gebruik van afnemers zou verplaatsen;
- hij kiest welke applicatie blijft, en welke gegevens en versies;
- gebruikt een afnemer beide applicaties, dan kiest hij per gegeven welk van de twee blijft;
- vooraf noemt een waarschuwing hoeveel gebruiken en koppelingen overgaan, en hoeveel diensten *(wens: 16)*.

<dl><dd><small><em>Test</em>

- Sanne: zoek bij Archiefpakket een manier om het samen te voegen → Die is er niet.
- Fatima: voeg Zaaksysteem Online samen met Zaaksysteem, en laat Zaaksysteem met zijn gegevens en versies blijven → De catalogus vraagt welke gegevens van het gebruik van Gemeente West blijven.
- Fatima: kies *Status van het gebruik* In productie van Zaaksysteem Online en *Versies in gebruik* 1.0 van Zaaksysteem → Een waarschuwing: 1 gebruik, geen koppelingen en geen diensten.
- Fatima: bevestig → Zaaksysteem Online staat niet meer in het overzicht.

</small>
</dd></dl>

#### C23 Samengevoegde applicatie bekijken

Na het samenvoegen:

- horen het gebruik, de koppelingen, de contactpersonen en de diensten *(wens: 16)* van beide bij de applicatie die blijft;
- heeft een afnemer die beide gebruikte, één gebruik, met de interne notities, de risico's, de maatregelen en de documenten van beide;
- heeft een gebruik van een versie die niet bleef, geen versie meer;
- zijn twee koppelingen met dezelfde kanten, richting en intermediair één koppeling, met de gebruiken en ondersteuningsniveaus van beide;
- krijgen de betrokken afnemers een melding;
- opent de link van de vervallen applicatie de applicatie die blijft, en verwijst haar ID daarnaar *(ID: automatisch)*.

<dl><dd><small><em>Test</em>

- Wim: open de werkvoorraad → Een melding dat Zaaksysteem Online is samengevoegd met Zaaksysteem.
- Wim: open het applicatieoverzicht van Gemeente West → Zaaksysteem één keer, met In productie en versie 1.0.
- Wim: open de link naar Zaaksysteem Online die je vóór het samenvoegen bewaarde → Zaaksysteem opent.
- Testrapport: twee gelijke koppelingen worden er één; een gebruik van een vervallen versie heeft geen versie; het ID van de vervallen applicatie verwijst naar Zaaksysteem.

</small>
</dd></dl>

### 8. Gebruik voorstellen en bevestigen (aanbod-beheerder en gebruik-beheerder; PvE 8)

Dekt: Afnemers van een applicatie registreren (PvE 8).

#### C24 Gebruik voorstellen

De aanbod-beheerder stelt voor dat een afnemer software van zijn organisatie gebruikt, of een koppeling waarvan zijn organisatie de applicatie links, de applicatie rechts of de intermediair aanbiedt:

- hij kiest alleen de afnemer; de gegevens van het gebruik vult de afnemer in;
- het gebruik krijgt de bevestigingsstatus Voorgesteld, en staat in het applicatieoverzicht van de afnemer en in de werkvoorraad van haar gebruik-beheerders, zonder e-mail.

Voorstellen kan niet:

- voor software die niet meer leverbaar is, vanaf die datum;
- als de afnemer de software of koppeling al gebruikt, als er al een voorstel openstaat, ook van een andere aanbieder, of als de afnemer een eerder voorstel van hem afwees.

Bij een koppeling zegt de melding alleen dat het voorstel niet kan, niet waarom: een aanbieder ziet niet wie een koppeling gebruikt.

<dl><dd><small><em>Test</em>

- Sanne: stel het gebruik van Archiefpakket voor aan Gemeente Oost → Dat kan niet: Archiefpakket is niet meer leverbaar.
- Daan: stel het gebruik van Servicebus voor aan Gemeente Oost → *Bevestiging* Voorgesteld.
- Daan: stel het gebruik van koppeling 2 voor aan Gemeente Oost → *Bevestiging* Voorgesteld.
- Joost: stel het gebruik van koppeling 2 voor aan Gemeente Oost → Dat kan niet, zonder reden.
- Joost: stel het gebruik van koppeling 1 voor aan Gemeente Oost → Dezelfde melding.

</small>
</dd></dl>

#### C25 Voorgesteld gebruik bevestigen of afwijzen

De gebruik-beheerder van de afnemer bevestigt een voorgesteld gebruik of wijst het af:

- bevestigt hij, dan zijn de software en de aanbieder, of de koppeling, al ingevuld, en vult hij de overige gegevens van het gebruik in;
- pas na de bevestiging telt het gebruik mee als afnemer van de software;
- bij een koppeling waarschuwt de catalogus hem eerst dat de aanbieder daarna ziet dat zijn organisatie ook de andere applicatie en de intermediair gebruikt;
- wijst hij af, dan kan de aanbieder het niet opnieuw voorstellen; de afnemer kan het gebruik later zelf registreren;
- een samenwerking kan ook voor haar deelnemers bevestigen of afwijzen;
- de aanbod-beheerder ziet of zijn voorstel is bevestigd, ook bij een koppeling.

<dl><dd><small><em>Test</em>

- Daan: open Servicebus → 0 afnemers.
- Pieter: open de werkvoorraad → Voorstellen voor Servicebus en koppeling 2, van Gemeente Dal.
- Pieter: bevestig Servicebus → *Applicatie of systeemsoftware* en *Aanbieder* zijn ingevuld; je vult *Status van het gebruik* en *Gebruikt voor* in.
- Pieter: kies In productie en Gemeentelijke servicebuscomponent en sla op → Servicebus staat in het applicatieoverzicht van Gemeente Oost.
- Pieter: bevestig koppeling 2 → Eerst een waarschuwing dat Gemeente Dal ziet dat je Zaaksysteem en Belastingsysteem gebruikt; annuleer.
- Pieter: wijs koppeling 2 af → Zij staat niet meer in je werkvoorraad.
- Daan: open het overzicht van signalen en voorstellen → Geaccepteerd: Servicebus bij Gemeente Oost; bij Servicebus staat 1 afnemer.
- Daan: stel koppeling 2 opnieuw voor aan Gemeente Oost → Dat kan niet.
- Testrapport: een samenwerking bevestigt een voorgesteld gebruik voor een deelnemer.

</small>
</dd></dl>

### 9. Vastleggen waar software draait (aanbod-beheerder en gebruik-beheerder; PvE 14 (wens), 15 (wens))

Dekt: Cloudprovider, hostinglocatie en jurisdictie (PvE 14, wens), Waar een gebruikte applicatie draait (PvE 15, wens).

Een *hostingdienst* is een dienst waarop software draait, zoals Azure; de *cloudprovider* is de aanbieder ervan.

#### C26 Hostingdiensten van software kiezen (wens)

De aanbod-beheerder legt bij software die hij als SaaS levert vast waar zij draait:

- hij kiest minstens één hostingdienst, van de eigen of een andere organisatie; zonder kan hij de software niet opslaan;
- per hostingdienst kiest hij een of meer hostinglocaties en jurisdicties, uit die de hostingdienst beschikbaar heeft;
- is de software er niet als SaaS, dan vraagt het formulier geen hostingdienst: de afnemer legt die vast bij haar gebruik;
- iedereen ziet bij de software de hostingdiensten, met cloudprovider, hostinglocatie en jurisdictie.

<dl><dd><small><em>Test</em>

- Joost: kies bij Baliesysteem bij *Hostingopties* ook SaaS en sla op → Een foutmelding: kies een hostingdienst.
- Joost: kies bij *Hostingdiensten* Hosting Noord → Bij *Hostinglocatie* is alleen Nederland te kiezen, bij *Jurisdictie* alleen Nederlands recht.
- Joost: kies beide en sla op → Opgeslagen.
- Bezoeker: open Baliesysteem → Hosting Noord van Leverancier Noord, met Nederland en Nederlands recht.

</small>
</dd></dl>

#### C27 Vastleggen waar een gebruik draait (wens)

De gebruik-beheerder legt bij zijn gebruik van software vast waar zij voor zijn organisatie draait:

- hij kiest één hostingoptie, uit die de aanbieder voor de software opgaf;
- bij SaaS kiest hij een hostingdienst waarop de software draait, met de hostinglocaties en jurisdicties waarmee de aanbieder haar daar levert; is er één hostingdienst, dan vult de catalogus haar in;
- bij IaaS of PaaS kiest hij een hostingdienst uit de catalogus, met haar hostinglocaties en jurisdicties;
- bij On-premises kiest hij geen hostingdienst.

Bij IaaS, PaaS en SaaS kan hij zonder hostingdienst niet opslaan.

<dl><dd><small><em>Test</em>

- Wim: open het gebruik van Baliesysteem door Gemeente West en open *Hostingoptie* → On-premises (self managed), PaaS en SaaS.
- Wim: kies On-premises (self managed) → Er is geen veld *Hostingdienst*.
- Wim: kies PaaS en sla op zonder *Hostingdienst* → Een foutmelding: kies een hostingdienst.
- Wim: kies SaaS → Hosting Noord, Nederland en Nederlands recht zijn ingevuld.
- Wim: sla op → Bij het gebruik staat Hosting Noord.

</small>
</dd></dl>

### 10. Diensten (aanbod-beheerder, gebruik-beheerder en iedereen; PvE 16 (wens), 17 (wens))

Dekt: Diensten bij een applicatie (PvE 16, wens), Afgenomen diensten registreren (PvE 17, wens).

#### C28 Dienst registreren (wens)

De aanbod-beheerder registreert een dienst van de eigen organisatie:

- hij kiest de soort dienst uit één keuzelijst, met de diensttypen en Hostingdienst; de API geeft soort en diensttype apart *(automatisch)*;
- hij vult een dienstnaam en omschrijving in;
- hij kiest minstens één applicatie, systeemsoftware of koppeling waarvoor hij de dienst aanbiedt, ook bij advies; die mag van een andere aanbieder zijn, en bij een koppeling hoeft zijn organisatie niet betrokken te zijn;
- bij een hostingdienst kiest hij in plaats daarvan de beschikbare hostinglocaties en jurisdicties *(wens: 14)*; welke software erop draait, leggen de aanbieders en afnemers van die software vast;
- als hij wil, kiest hij contactpersonen uit de accounts van de eigen organisatie, en de diensten waarvan zijn dienst gebruikmaakt, ook van een andere aanbieder;
- er is geen veld voor een prijs.

Verwijst er een gebruik, software of andere dienst naar de dienst, dan kan hij haar niet verwijderen, alleen niet meer leverbaar maken.

<dl><dd><small><em>Test</em>

- Daan: registreer een dienst voor Gemeente Dal en open *Soort dienst* → Eén lijst, met onder meer Hostingdienst, Advies en Opleidingen.
- Daan: kies Hostingdienst → De velden *Hostinglocatie* en *Jurisdictie* verschijnen; *Aangeboden voor* is er niet.
- Daan: kies Advies, vul *Dienstnaam* Zaakadvies Dal en een *Omschrijving* in en sla op → Een foutmelding bij *Aangeboden voor*; nergens een veld voor een prijs.
- Daan: kies Zaaksysteem en koppeling 1, en bij *Onderliggende diensten* Implementatie Zuid, en sla op → Zaakadvies Dal staat bij *Diensten* van Gemeente Dal.
- Joost: verwijder Implementatie Zuid → Dat kan niet: Zaakadvies Dal maakt er gebruik van.

</small>
</dd></dl>

#### C29 Diensten bij software of een koppeling bekijken (wens)

Iedereen ziet bij software en bij een koppeling de beschikbare diensten:

- per dienst de soort, de dienstnaam en de dienstverlener;
- bij een dienst ook de diensten waarvan zij gebruikmaakt.

<dl><dd><small><em>Test</em>

- Bezoeker: open Zaaksysteem → Bij *Diensten* Implementatie Zuid van Leverancier Zuid en Zaakadvies Dal van Gemeente Dal.
- Bezoeker: open koppeling 1 → Bij *Diensten* Zaakadvies Dal.
- Bezoeker: open Zaakadvies Dal → Bij *Onderliggende diensten* Implementatie Zuid.

</small>
</dd></dl>

#### C30 Ontbrekende dienst registreren (wens)

Een gebruik-beheerder, of een aanbod-beheerder van een andere organisatie, registreert een dienst die ontbreekt, namens haar aanbieder:

- dat gaat zoals bij Ontbrekende applicatie registreren (C15): de aanbieder kiezen of eerst registreren, en de vermelding *Gegevens bijgehouden door derde*;
- ook een hostingdienst waarop software of een gebruik draait *(wens: 14, 15)*;
- de aanbieder krijgt een signaal, en neemt de dienst in beheer of weigert dat, zoals in cluster 6.

<dl><dd><small><em>Test</em>

- Pieter: registreer voor Leverancier Noord de dienst Beheer Noord, met Applicatiebeheer, voor Zaaksysteem → *Gegevens bijgehouden door* Derde.
- Sanne: open het signaal over Beheer Noord en neem de dienst in beheer → Zij staat bij *Diensten* van Leverancier Noord, zonder de vermelding Derde.

</small>
</dd></dl>

#### C31 Dienstverlener uitnodigen voor een koppeling (wens)

Een gebruik-beheerder nodigt een aanbieder uit om een dienst te registreren voor een koppeling die zijn organisatie gebruikt:

- vóór het versturen ziet hij wat de dienstverlener te zien krijgt;
- de aanbod-beheerders van de dienstverlener krijgen de uitnodiging in hun werkvoorraad;
- de dienstverlener ziet dan de koppeling, met de applicaties aan beide kanten, ook als zij alleen in gebruik is, en verder niets van het applicatielandschap van de afnemer.

<dl><dd><small><em>Test</em>

- Joost: zoek koppeling 3 → Niet gevonden.
- Pieter: nodig Leverancier Zuid uit voor koppeling 3 → Vóór het versturen zie je dat Zuid de koppeling ziet, met Zaaksysteem en LV-BAG, en niets anders van Gemeente Oost.
- Pieter: verstuur de uitnodiging → Een bevestiging.
- Joost: open de uitnodiging in de werkvoorraad → Koppeling 3, met Zaaksysteem en LV-BAG.
- Joost: voeg koppeling 3 toe bij *Aangeboden voor* van Implementatie Zuid → Bij koppeling 3 staat Implementatie Zuid.

</small>
</dd></dl>

#### C32 Afgenomen dienst registreren (wens)

De gebruik-beheerder registreert welke diensten zijn organisatie afneemt:

- een afgenomen dienst is een eigen gebruik, met een eigen gebruiksstatus en overeenkomst;
- hij kiest minstens één gebruik van software of een koppeling uit het eigen applicatieoverzicht waarvoor hij de dienst afneemt, ook bij advies;
- hij kan beginnen bij de dienst en bij het gebruik van de software of koppeling; beide tonen de relatie;
- een hostingdienst kiest hij hier niet: die staat bij Vastleggen waar een gebruik draait (C27);
- andere gemeenten en samenwerkingen zien welke diensten hij afneemt.

<dl><dd><small><em>Test</em>

- Pieter: open het gebruik van Zaaksysteem en zoek bij *Afgenomen diensten* Hosting Noord → Zij is niet te kiezen.
- Pieter: voeg Implementatie Zuid toe, met *Status van het gebruik* In productie → Zij staat bij *Afgenomen diensten*.
- Pieter: open het gebruik van Implementatie Zuid → Bij *Afgenomen voor* Zaaksysteem.
- Pieter: haal Zaaksysteem daar weg en sla op → Een foutmelding: kies minstens één applicatie of koppeling.
- Wim: open het applicatieoverzicht van Gemeente Oost → Implementatie Zuid, bij Zaaksysteem.

</small>
</dd></dl>

#### C33 Dienst niet meer leverbaar maken (wens)

De aanbod-beheerder levert de dienst niet meer aan nieuwe afnemers, zoals bij software:

- een nieuwe dienst is leverbaar; maakt hij haar niet meer leverbaar, dan vult hij een datum in, die verplicht is en in de toekomst mag liggen;
- vooraf ziet hij welke gebruiken en diensten naar de dienst verwijzen, en bij een hostingdienst ook welke software erop draait *(wens: 14, 15)*;
- het gebruik en de overeenkomsten blijven staan, en de gebruiksstatus verandert niet;
- de gebruik-beheerders van de afnemers, ook die met een gebruik dat op de hostingdienst draait *(wens: 15)*, krijgen meteen een signaal in hun werkvoorraad, met de dienstverlener en de datum; ook de aanbieders van een dienst die er gebruik van maakt, en van software die erop draait *(software: wens: 14)*;
- in het applicatieoverzicht van de afnemer staat bij het gebruik dat de dienst niet meer leverbaar is;
- na de datum is de dienst standaard niet te zien bij het zoeken en bij software of een koppeling; er staat hoeveel er niet zijn getoond, en die zijn met één handeling te zien;
- een afnemer kan haar daarna nog als afgenomen dienst registreren, na een waarschuwing;
- hij kan de datum wijzigen of de dienst weer leverbaar maken; dan krijgen dezelfde ontvangers opnieuw een signaal.

<dl><dd><small><em>Test</em>

- Joost: kies bij Implementatie Zuid Niet meer leverbaar, zonder datum → Een foutmelding bij *Datum niet meer leverbaar*.
- Joost: vul de datum van vandaag in → Een waarschuwing met het gebruik van Gemeente Oost en met Zaakadvies Dal.
- Joost: bevestig → Bij Implementatie Zuid Niet meer leverbaar, met de datum.
- Pieter: open de werkvoorraad → Een signaal dat Leverancier Zuid Implementatie Zuid vanaf vandaag niet meer levert.
- Pieter: open het applicatieoverzicht van Gemeente Oost → Implementatie Zuid staat er nog, met Niet meer leverbaar; *Status van het gebruik* is In productie.
- Daan: open de werkvoorraad → Een signaal over Implementatie Zuid, bij Zaakadvies Dal.
- Bezoeker: open Zaaksysteem → Bij *Diensten* staat Implementatie Zuid niet, met de melding dat 1 dienst niet is getoond.
- Sanne: maak Hosting Noord niet meer leverbaar over een maand → Een waarschuwing met onder meer Zaaksysteem en Baliesysteem.
- Sanne: bevestig → Bij Hosting Noord Niet meer leverbaar, met de datum.
- Joost: open de werkvoorraad → Een signaal over Hosting Noord, bij Baliesysteem.

</small>
</dd></dl>

### Nog niet ingedikt (PvE 18)

Deze wens blijft staan zoals in de specificatie: zij wordt na de eerste oplevering uitgewerkt, en tot dan wordt er niets voor gebouwd (besluit van de product owner, 2026-12-15; [todo](../../todo.md#doorgeschoven-naar-andere-functiegebieden)).

- **18-O1** Een gebruik-beheerder kan zijn dienstverleners een rating of testimonial geven.
- **18-O2** Andere gebruikers zien de ratings en testimonials bij het kiezen van een leverancier.

## Bij dit voorstel

Voor de product owner; vervalt na akkoord. Voorstel van 2026-12-16 bij de [specificatie](../../specificaties/eisen/aanbod.md): 14 eisen, van 138 naar 33 criteria in 10 clusters; de 2 criteria van PvE 18 blijven staan.

### Wacht op de product owner

- **Andere referentiearchitecturen (C2).** Welke volgen na de GEMMA, en hoe een aanbieder zijn sectoren kiest; staat in de [todo](../../todo.md#referentiearchitectuur).

### Vragen die de bouw blokkeren

Geen.

### Vragen waarbij de bouw met het advies verder kan

Geen.

### Aangevuld uit andere eisen en het GIV-Gemeenten

Een *aanname* staat in geen bron; de redacteur kan haar wijzigen.

| Aanvulling | Bron |
|---|---|
| Een applicatie heeft minstens één referentiecomponent: Software classificeren (C2) | Aanname: een gebruik heeft er minstens één nodig (R11), en de afnemer kiest uit die van de aanbieder ([Gebruik 37](../../specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties), 37-O3). Zonder kan geen gemeente de applicatie registreren. Nu staat in het GIV-Gemeenten nul of meer |
| Suite en bedrijfsobjecten: Softwaregegevens invullen (C1) | [GIV-Gemeenten, Aanbod](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod): *omvat*, *beheert of raadpleegt* |
| De datum bij niet meer leverbaar en einde ondersteuning is verplicht: C10, C11 | 2-O9: er *hoort* een datum *bij*; de signalen noemen haar |
| Ook de enige versie van SaaS-software kan einde ondersteuning krijgen: C5, C11 | Aanname: 2-O7 geeft haar Ondersteund, maar anders kan een aanbieder nooit zeggen dat de ondersteuning stopt |
| De datum wijzigen of weer leverbaar maken, met een nieuw signaal: Software niet meer leverbaar maken (C10) | Aanname: geen eis zegt het; zonder nieuw signaal klopt het eerste niet meer |
| Andere aanbieders krijgen hun signaal bij niet meer leverbaar en bij de laatste ondersteunde versie: C12 | 2-O15; [Begrippen](../../specificaties/informatiemodel%20en%20begrippen/begrippen.md), *Signaal* |
| Bij een koppeling ziet de aanbieder niet wie haar gebruikt: C10, C13 | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), 79-O22 |
| Verplicht bij één referentiecomponent is *verplicht* in de groepen: Ondersteunde standaarden bekijken (C8) | Aanname: de GEMMA kent beide per referentiecomponent, zoals Zaak- en documentservices |
| Een applicatie van een derde mag onvolledig zijn; de aanbieder vult haar aan als zij haar in beheer neemt: C15, C19 | [Gebruik 41](../../specificaties/eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling) (41-O4) noemt zo'n applicatie onvolledig; 10-O7 vraagt minder dan het GIV-Gemeenten verplicht stelt; 79-O18: onvolledig aanbod van de aanbieder is niet publiek |
| Na een weigering wijzigt de derde de registratie niet meer: Registratie weigeren (C20) | 6-O8: VNG is dan registratiebeheerder |
| Dubbel gebruik bij het samenvoegen van applicaties: C22, C23 | [GIV-Gemeenten, Gebruik](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik): één gebruik per applicatie; gelijk aan Gegevens kiezen (Organisatie C30) en Interne gegevens van een gebruik bekijken (Organisatie C37) |
| Een gebruik van een versie die niet blijft, heeft geen versie: Samengevoegde applicatie bekijken (C23) | Aanname: de versie is bij een gebruik optioneel (Gebruik 35-O4) |
| Ook software die de afnemer al gebruikt, is niet voor te stellen: Gebruik voorstellen (C24) | Eén gebruik per applicatie (Gebruik 35-O10); 8-O12 zegt het alleen voor een koppeling |
| Bij een koppeling zegt de melding niet waarom een voorstel niet kan: Gebruik voorstellen (C24) | 79-O22 en 84-O7: anders leidt de aanbieder eruit af dat de afnemer de koppeling gebruikt |
| Een hostingdienst mag er zijn zonder software: Dienst registreren (C28) | Aanname, in tegenspraak met R4: de aanbieder van de software legt vast waar zij draait, niet de cloudprovider (R12). Met R4 kan een cloudprovider zijn dienst niet registreren, en een aanbieder de dienst niet kiezen |
| Ook een ontbrekende hostingdienst: Ontbrekende dienst registreren (C30) | 16-O11; het GIV-Gemeenten: een hostingdienst is een dienst. Zonder kan software die op een ontbrekende cloud draait, niet worden opgeslagen (R12) |
| Een dienst verwijderen: Dienst registreren (C28) | Aanname, gelijk aan software (2-O13, O14); API 106 noemt het beëindigen van diensten |
| Een dienst heeft een leverbaarheid, met een datum en signalen: Dienst niet meer leverbaar maken (C33) | Besluit van de redacteur, 2026-12-16: zoals bij software. De waarschuwing bij het registreren is die van Gebruik 35-O11 |
| De uitnodiging staat in de werkvoorraad van de dienstverlener: Dienstverlener uitnodigen (C31) | Aanname: 16-O13 zegt niet waar; de [werkvoorraad](../../specificaties/informatiemodel%20en%20begrippen/begrippen.md) is wat een gebruiker moet afhandelen |

### Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: R3, R4, R6, R8, R9, R11 tot en met R16, R19 en de relaties van Softwareproduct, Dienst, Compliancy en Gebruik | Verwerkt. Bij het overnemen te wijzigen: *is geschikt voor* wordt bij een applicatie een of meer (C2), R4 geldt niet bij het registreren van een hostingdienst (C28), en Dienst krijgt een Leverbaarheid en een Datum niet meer leverbaar, waarbij de waardenlijst Leverbaarheid ook voor diensten geldt (C33). Daarna krijgen de diensten in de testdatabase de waarde Leverbaar |
| [UX-teksten](../../specificaties/eisen/ux-teksten.md), uit het GIV-Gemeenten gegenereerd | Bij het overnemen te herstellen: *(niet verplicht)* vervalt bij *Referentiecomponenten* (C2), bij *Licentie* als de licentievorm open source is (C3), en bij de datums als de software niet meer leverbaar is of de versie einde ondersteuning heeft (C10, C11); *Soort dienst* en *Diensttype* worden één veld (16-O7); de uitleg bij PaaS zegt niet wie wat beheert (C4); Leverbaarheid en Datum niet meer leverbaar komen ook bij een dienst, met uitleg die niet alleen over software gaat (C33) |
| Voorstel [Organisatie](organisatie.md) | Dubbel, hier vervallen: 3-O1, O2 en O4 (Contactpersonen aanwijzen, C24, en Contactgegevens bekijken, C21), 6-O10 (Organisatie zoeken, C2, en Aanmelding beoordelen, C10), 10-O6 (Ontbrekende aanbieder registreren, C18). Bij het overnemen: een aanbod-beheerder registreert een ontbrekende aanbieder ook voor een dienst (C30), niet alleen voor een applicatie bij een koppeling |
| Voorstel [Toegangsbeveiliging](toegangsbeveiliging.md) | Dubbel, hier vervallen: 8-O9, O10 en O11 (Afnemers van het eigen aanbod bekijken, C17), 10-O14 (Aanbod bekijken, C18). Bij het overnemen: de testregels van C17 tellen 2 afnemers van Belastingsysteem, maar volgens Gebruik 34-O6 en O7 is dat 1 (Gemeente West, via Samenwerking Ring); Gemeente Oost staat apart, als gepland |
| Autorisatiematrix (79), *Registreren aangeboden pakketten* en *Registreren gebruikte pakketten* | Klopt met de criteria |
| Gebruik 35, 37, 38, 40, 41 | Voor pakket 5: 38-O2, O3, O5, O6 en O7 zijn dubbel met C24 en C25, 40-O28 met C31, en 41-O12 met C9. De waarschuwing bij een gebruik van software die niet meer leverbaar is, blijft bij 35; het ondersteuningsniveau en een koppeling die vervalt, bij 40 |
| API 106 | 2-O6 en 14-O4 dwingen verplichte gegevens ook via de API af; 106-O4 en O5 (besluit van de redacteur, 2026-12-13) zeggen dat onvolledig aanbod wordt opgeslagen en gemarkeerd. 106 gaat voor |
| Referentiearchitectuur 74 en 75 | Een standaard met de architectuurstatus Einde ondersteuning, zoals TMLO, is niet nieuw te kiezen (74-O14), al mag een versie met die beheerstatus wel (4-O17). Dubbel, hier vervallen: hoe je een concept kiest (75-O7) |
| Beheren content en configuratie 23; Data-migratie 30 | Dubbel, hier vervallen: 5-O6 (tweede zin) en 16-O12 (beheer van waardenlijsten), en onvolledige gemigreerde software zonder hostingdienst (14-O4, 15-O5) |
| De testdatabase | Aangevuld: Zaaksysteem ook On-premises, omdat het twee versies heeft (2-O7); datums bij niet meer leverbaar, einde ondersteuning en het testrapport; Servicebus met de EUPL; de hostingoptie bij het gebruik van Zaaksysteem; en de invoer van de tests. De testregels van Organisatie en Toegangsbeveiliging blijven kloppen |

### Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Registreren en classificeren (2-O1), Eén keer (2-O2), Classificeren (2-O3), Soorten concepten (2-O4), Meerdere sectoren (2-O5) | Softwaregegevens invullen (C1), Software classificeren (C2); het kiezen van een concept vervalt: staat bij Referentiearchitectuur 75 |
| Wat software is en heeft (2-O6) | Softwaregegevens invullen (C1), Versies bijhouden (C5); de API vervalt: staat bij API 106 |
| Meerdere versies (2-O7), Zelf hosten (2-O8) | Versies bijhouden (C5) |
| Twee statussen (2-O9) | Software niet meer leverbaar maken (C10), Ondersteuning van een versie beëindigen (C11) |
| Niet meer leverbaar (2-O10, O11) | Software niet meer leverbaar maken (C10), Signaal over levering of ondersteuning bekijken (C12) |
| Vraag bij einde ondersteuning (2-O12) | Ondersteuning van een versie beëindigen (C11) |
| Verwijderen (2-O13, O14) | Software verwijderen (C13); de waarschuwing ook Software niet meer leverbaar maken (C10); de argumenten vervallen |
| Koppelingen blijven staan (2-O15) | Software niet meer leverbaar maken (C10), Ondersteuning van een versie beëindigen (C11); het signaal aan andere aanbieders: C12 |
| Signaal niet meer leverbaar (2-O16), Signaal einde ondersteuning (2-O17), Gebruik zonder versie (2-O18) | Signaal over levering of ondersteuning bekijken (C12); de letterlijke teksten vervallen: de woorden past VNG zelf aan |
| Gebruik verandert niet (2-O19) | Software niet meer leverbaar maken (C10), Ondersteuning van een versie beëindigen (C11) |
| Filter op leverbaarheid (2-O20) | Filteren op leverbaarheid, licentie en hosting (C14) |
| Zichtbaar in het applicatieoverzicht (2-O21) | Signaal over levering of ondersteuning bekijken (C12); de verwijzingen vervallen |
| Contactpersoon aanwijzen (3-O1), Account van de eigen organisatie (3-O2), Niet verplicht (3-O3) | Softwaregegevens invullen (C1); verder dubbel met Contactpersonen aanwijzen (Organisatie C24) |
| Verwijzingen (3-O4) | Vervalt: alleen verwijzingen |
| Standaarden registreren (4-O1), Standaarden bij referentiecomponenten (4-O2, O3, O4), Andere standaard (4-O5), Per versie (4-O6), Beheerstatus (4-O17) | Ondersteunde standaardversies kiezen (C6) |
| Testrapport (4-O7), Niet gecontroleerd (4-O11) | Testrapport toevoegen (C7), Ondersteunde standaarden bekijken (C8) |
| Wat een testrapport is (4-O8) | Vervalt: staat in het GIV-Gemeenten; link of bestand: Testrapport toevoegen (C7) |
| Uitleg over de standaard (4-O9) | Ondersteunde standaardversies kiezen (C6), Ondersteunde standaarden bekijken (C8) |
| Signaal bij een koppeling (4-O10) | Signaal over een standaardversie afhandelen (C9) |
| Bezoekers zien de standaarden (4-O12), Groepen (4-O13, O14, O15, O16), Nieuwe release (4-O18) | Ondersteunde standaarden bekijken (C8) |
| Licentievorm (5-O1), Wat een licentie is (5-O2), Waardenlijst (5-O3, O4), Meest voorkomende bovenaan (5-O5) | Licentie kiezen (C3); dat de lijst niet uit de GEMMA komt, vervalt: staat in het GIV-Gemeenten |
| Alleen uit de lijst (5-O6) | Licentie kiezen (C3); het beheer vervalt: staat bij Beheren content en configuratie 23 |
| Filter op licentie (5-O7) | Filteren op leverbaarheid, licentie en hosting (C14) |
| Applicaties van derden (6-O1), Signaal (6-O2) | Signalen en voorstellen overzien (C18), Registratie in beheer nemen (C19) |
| In beheer nemen (6-O3, O4), Registrator (6-O6), Alleen de aanbieder wijzigt (6-O7) | Registratie in beheer nemen (C19); dat de aanbieder de registrator niet ziet: ook Signalen en voorstellen overzien (C18) |
| Koppeling (6-O5) | Vervalt: staat bij Gebruik 40 (O13, O22) |
| Weigeren (6-O8) | Registratie weigeren (C20), Registraties van derden overzien (C21) |
| Overzicht van signalen en suggesties (6-O9) | Signalen en voorstellen overzien (C18) |
| Controle bij het aanmelden (6-O10) | Vervalt: staat bij Organisatie zoeken en Aanmelding beoordelen (Organisatie C2, C10) |
| Signaal na activering (6-O11) | Signalen en voorstellen overzien (C18) |
| Hostingopties (7-O1, O2, O3, O4), Wie wat beheert (7-O5) | Hostingopties kiezen (C4) |
| Filter op hosting (7-O6, O7) | Filteren op leverbaarheid, licentie en hosting (C14) |
| Gebruik voorstellen (8-O1, O2), Werkvoorraad (8-O4), Niet meer leverbaar (8-O7) | Gebruik voorstellen (C24) |
| Bevestigen of afwijzen (8-O3, O5), Na een afwijzing (8-O6), Alleen bevestigd telt (8-O8) | Voorgesteld gebruik bevestigen of afwijzen (C25); O6 ook Gebruik voorstellen (C24) |
| Afnemers zien (8-O9, O10, O11) | Vervallen: dubbel met Afnemers van het eigen aanbod bekijken (Toegangsbeveiliging C17) |
| Koppeling voorstellen (8-O12) | Gebruik voorstellen (C24), Voorgesteld gebruik bevestigen of afwijzen (C25) |
| Waarschuwing bij een koppeling (8-O13) | Voorgesteld gebruik bevestigen of afwijzen (C25) |
| Overzicht (8-O14) | Signalen en voorstellen overzien (C18) |
| Overzicht voor de functioneel beheerder (9-O1, O4), Wijzigen (9-O2), Filter op registrator (9-O7) | Registraties van derden overzien (C21) |
| Samenvoegen (9-O3), Op verzoek van de aanbieder (9-O6) | Applicaties samenvoegen (C22); aanbieders samenvoegen staat bij Organisatie (C29 tot en met C33) |
| Wat er meegaat (9-O5) | Applicaties samenvoegen (C22), Samengevoegde applicatie bekijken (C23) |
| Ontbrekende applicatie (10-O1), Door een aanbieder (10-O2), Opnemen door anderen (10-O3), Vermelding (10-O4), Eerst zoeken (10-O5), Invullen (10-O7), Geen contactpersoon (10-O8) | Ontbrekende applicatie registreren (C15) |
| Aanbieder staat er niet in (10-O6) | Ontbrekende applicatie registreren (C15); het registreren zelf staat bij Organisatie (C18) |
| Signaal aan de aanbieder (10-O9) | Signalen en voorstellen overzien (C18), Registratie in beheer nemen (C19) |
| Aanbieder bestaat niet (10-O10), Geen reactie (10-O13) | Ontbrekende applicatie registreren (C15), Registraties van derden overzien (C21) |
| Uitnodigen (10-O11) | Ontbrekende aanbieder uitnodigen (C16) |
| Na vier weken (10-O12) | Aanbieder opvolgen die zich niet aanmeldt (C17) |
| Wie haar ziet (10-O14) | Vervalt: staat bij Aanbod bekijken (Toegangsbeveiliging C18) |
| Wie haar wijzigt (10-O15) | Ontbrekende applicatie registreren (C15) |
| Cloudprovider (14-O1, O2), Locatie en jurisdictie (14-O3), Minstens één bij SaaS (14-O4), Andere hostingopties (14-O5) | Hostingdiensten van software kiezen (C26); onvolledig na de migratie vervalt: staat bij Data-migratie 30 |
| Aantonen waar de data is (14-O6) | Hostingdiensten van software kiezen (C26): iedereen ziet het |
| Waar het gebruik draait (15-O1), Hostingoptie (15-O2), Bij SaaS (15-O3), Bij IaaS, PaaS en On-premises (15-O4), Afdwingen (15-O5) | Vastleggen waar een gebruik draait (C27); onvolledig na de migratie vervalt: staat bij Data-migratie 30 |
| Geen afgenomen dienst (15-O6) | Afgenomen dienst registreren (C32) |
| Inzicht in de cloudtransitie (15-O7) | Vervalt: geen handeling; de statistiek staat bij Gebruik 42 |
| Dienst vastleggen (16-O1), Voor een koppeling (16-O2), Wat een dienst heeft (16-O4), Geen prijs (16-O5), Soort dienst (16-O6, O7), Altijd ergens voor (16-O8), Contactpersonen (16-O9), Maakt gebruik van (16-O10) | Dienst registreren (C28); O10 ook Diensten bij software of een koppeling bekijken (C29) |
| Overzicht van diensten (16-O3) | Diensten bij software of een koppeling bekijken (C29) |
| Ontbrekende dienst (16-O11) | Ontbrekende dienst registreren (C30) |
| Beheer van diensttypen (16-O12) | Vervalt: staat bij Beheren content en configuratie 23 |
| Dienstverlener uitnodigen (16-O13) | Dienstverlener uitnodigen voor een koppeling (C31); wie een koppeling ziet: Toegangsbeveiliging C18 |
| Afgenomen diensten (17-O1), Anderen zien ze (17-O2), Eigen gebruik (17-O3), Vanuit beide kanten (17-O4), Minstens één (17-O5), Geen hostingdienst (17-O6) | Afgenomen dienst registreren (C32) |
| Beoordelen (18-O1, O2) | Blijft staan: na de eerste oplevering |
