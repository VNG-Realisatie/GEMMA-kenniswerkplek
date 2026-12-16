# Referentiearchitectuur (PvE 72–77)

De catalogus gebruikt de concepten en views van de GEMMA: iedereen vindt er software mee en ziet een applicatieoverzicht of portfolio op een architectuurplaat. Een architect neemt het mee naar zijn eigen architectuurtool, en de functioneel beheerder leest elke nieuwe release in.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen waarop een criterium steunt. Het advies geldt voor de hele specificatie, zoals in [Organisatie](organisatie.md#pve-eisen-en-wensen).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 72 | Applicatieoverzicht exporteren als AMEFF-bestand | Eis | 4 | |
| 73 | Een nieuwe GEMMA-release importeren | Eis | 5 | |
| 74 | GEMMA-concepten ontsluiten | Eis | 1, 2, 5, 6 | |
| 75 | Uitleg bij GEMMA-concepten | Eis | 1, 3, 6 | |
| 76 | Doorverwijzen naar GEMMA Online | Eis | 1, 2, 3 | |
| 77 | Applicatieoverzichten plotten op een view | Eis | 3, 5 | |
| 77 (deel) | Plaat als menu | Wens | 7 | Los te trekken: niets steunt erop |

De overige wensen zijn los te trekken: geen criterium van dit pakket steunt erop.

## Acceptatiecriteria

Een criterium is de eis, voor bouwer en product owner. De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../../specificaties/testdatabase/testdatabase.md) en de labels uit [UX-teksten](../../specificaties/eisen/ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

Een *concept* is een onderdeel van de GEMMA, zoals een referentiecomponent, standaard of bedrijfsfunctie. Een *view* is een architectuurplaat uit de GEMMA. *Software* is een applicatie of systeemsoftware. De testbestanden staan in de [testdatabase](../../specificaties/testdatabase/testdatabase.md#testbestanden).

### 1. Concepten vinden en begrijpen (iedereen; PvE 74, 75, 76)

Dekt: GEMMA-concepten ontsluiten (PvE 74), Uitleg bij GEMMA-concepten (PvE 75), Doorverwijzen naar GEMMA Online (PvE 76).

#### C1 Filteren op concepten

Iedereen, ook zonder account, filtert het aanbod op concepten uit de GEMMA:

- referentiecomponenten, technologiecomponenten en standaarden;
- applicatieservices, alleen de bovenste van hun hiërarchie, per doelgroep;
- bedrijfsfuncties, als hiërarchie onder de GEMMA-domeinen, tot en met de elementen met `GEMMA type=Bedrijfsfunctie`;
- doelgroepen en GEMMA-domeinen, elk ook als eigen filter.

Het resultaat is de software die geschikt is voor een component die bij de keuze hoort:

- bij een applicatieservice: de componenten die haar, of een service eronder, realiseren *(automatisch)*;
- bij een bedrijfsfunctie: de componenten met een applicatieservice die haar, of een functie eronder, ondersteunt *(automatisch)*;
- bij een doelgroep of domein: de componenten met een applicatieservice uit een groep van die doelgroep of dat domein, en bij een domein ook die van zijn bedrijfsfuncties *(automatisch)*.

Filters, zoekresultaten en keuzelijsten tonen alleen concepten met de architectuurstatus In gebruik of Einde ondersteuning:

- een concept In ontwikkeling of zonder status is er niet te zien;
- voor een standaardversie telt de architectuurstatus van haar standaard; haar eigen beheerstatus staat erbij;
- voor applicatieservices, bedrijfsfuncties, doelgroepen en domeinen geldt dit niet: die staan er altijd.

De catalogus herkent een concept aan zijn ArchiMate-type en GEMMA type ([Eisen aan het logisch model](../../specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md)) *(automatisch)*. Een applicatieservice is een `ApplicationService` en een bedrijfsfunctie een `BusinessFunction`. Een doelgroep is een `BusinessRole` met `GEMMA subtype=Doelgroep` en een domein een `Grouping` met `GEMMA subtype=Domein`; zodra de GEMMA het subtype niet meer gebruikt, geldt daar het GEMMA type.

<dl><dd><small><em>Test</em>

- Bezoeker: filter op de applicatieservice Beheren van zaken → Zaaksysteem.
- Bezoeker: filter op de bedrijfsfunctie Waardering en heffing → Belastingsysteem.
- Bezoeker: filter bij *GEMMA-domeinen* op Publieksdiensten → Belastingsysteem, niet Zaaksysteem.
- Pieter: filter bij *Doelgroep* op Inwoners en ondernemers → Servicebus, Burgerloket en Afsprakenmodule, niet Zaaksysteem.
- Bezoeker: zoek in het filter op referentiecomponenten Notificatierouteringcomponent → Niet gevonden: zij is in ontwikkeling.

</small>
</dd></dl>

#### C2 Zoeken op een concept

Wie vrij zoekt op de naam van een referentiecomponent, technologiecomponent of standaard, vindt ook de software die eraan gekoppeld is.

<dl><dd><small><em>Test</em>

- Bezoeker: zoek Belastingencomponent → Onder meer Belastingsysteem.
- Bezoeker: zoek StUF ZKN → Onder meer Zaaksysteem.

</small>
</dd></dl>

#### C3 Uitleg bij een concept bekijken

Iedereen opent de uitleg bij een concept, overal waar de catalogus het toont: in filters, lijsten, keuzelijsten en bij software.

- de uitleg is de definitie en, als de GEMMA die heeft, de toelichting;
- bij een standaard staan ook de beheerder en een link naar de standaard;
- de teksten komen uit de ingelezen release en veranderen mee met een nieuwe *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: open Zaaksysteem en daar de uitleg bij Generiek zaakafhandelcomponent → *Definitie*: Component voor het afhandelen van zaken van alle typen. Ook een *Toelichting*.
- Bezoeker: open in het filter de uitleg bij Baliecomponent → Alleen een *Definitie*.

</small>
</dd></dl>

#### C4 Doorklikken naar GEMMA Online

Bij elk concept staat een link naar zijn pagina op GEMMA Online:

- de pagina opent in een nieuw tabblad;
- het adres is de basis-URL met `/wiki/GEMMA/id-` en het Object ID van het concept, niet zijn ArchiMate-ID;
- een concept zonder Object ID heeft geen link en geen icoon.

<dl><dd><small><em>Test</em>

- Bezoeker: klik bij Zaaksysteem op de link van Generiek zaakafhandelcomponent → Een nieuw tabblad, met een adres dat eindigt op `/wiki/GEMMA/id-f2dfbd0b-9d36-405c-bdbe-827f3296de29`.
- Bezoeker: klik bij Zaaksysteem op de link van StUF ZKN 3.10 → Haar pagina op GEMMA Online.

</small>
</dd></dl>

#### C5 Concept kiezen in een formulier

De gebruiker kiest een concept in een keuzelijst, bijvoorbeeld een referentiecomponent bij een applicatie of een gebruik:

- hij zoekt op naam en definitie;
- bij elke optie staat de definitie;
- een concept met de architectuurstatus Einde ondersteuning is niet meer te kiezen, maar blijft staan waar het al gekozen was;
- een concept zonder Object ID is niet te kiezen: de catalogus legt elke keuze vast op het Object ID.

<dl><dd><small><em>Test</em>

- Sanne: open bij Zaaksysteem de keuzelijst van *Referentiecomponenten* en typ balie → Onder meer Baliecomponent, met haar definitie.
- Sanne: typ subsidieaanvragen → Subsidiecomponent, gevonden op haar definitie.
- Sanne: open bij Archiefpakket de keuzelijst van *Ondersteunde standaarden* en typ TMLO → Niet te kiezen: TMLO heeft Einde ondersteuning. Annuleer.

</small>
</dd></dl>

### 2. Concepten en links beheren (functioneel beheerder; PvE 74, 76)

Dekt: GEMMA-concepten ontsluiten (PvE 74), Doorverwijzen naar GEMMA Online (PvE 76).

#### C6 Alle concepten bekijken

De functioneel beheerder bekijkt in de beheerschermen alle concepten van de release:

- met elke architectuurstatus, ook In ontwikkeling en zonder status;
- hij kan ze niet wijzigen: dat gaat met een nieuwe release.

<dl><dd><small><em>Test</em>

- Fatima: zoek in de beheerschermen Notificatierouteringcomponent → Gevonden, met *Status in de GEMMA* In ontwikkeling.
- Fatima: wijzig haar *Definitie* → Dat kan niet.

</small>
</dd></dl>

#### C7 Basis-URL instellen

De functioneel beheerder stelt de basis-URL van GEMMA Online in:

- in de configuratie, los van het importeren van een release;
- de acceptatieomgeving en de productieomgeving hebben elk een eigen basis-URL, naar de testversie en de productieversie van GEMMA Online.

<dl><dd><small><em>Test</em>

- Fatima: noteer de basis-URL en wijzig haar in `https://gemma.example` → Opgeslagen.
- Bezoeker: klik bij Zaaksysteem op de link van Generiek zaakafhandelcomponent → Een adres dat begint met `https://gemma.example/wiki/GEMMA/id-`.
- Fatima: zet de oude basis-URL terug → Opgeslagen.

</small>
</dd></dl>

### 3. Plotten op een view (iedereen; PvE 75, 76, 77)

Dekt: Uitleg bij GEMMA-concepten (PvE 75), Doorverwijzen naar GEMMA Online (PvE 76), Applicatieoverzichten plotten op een view (PvE 77).

#### C8 View kiezen

De gebruiker kiest eerst de view waarop hij wil plotten:

- minstens uit alle Softwarecatalogus-views: de views met `Publiceren=Softwarecatalogus en GEMMA Online en redactie`, die altijd goed worden weergegeven;
- andere views van de GEMMA kan hij ook gebruiken;
- elke view heeft als titel haar korte titel (`Titel view SWC`), of haar naam als zij die niet heeft, met daaronder haar toelichting.

<dl><dd><small><em>Test</em>

- Pieter: kies in het applicatieoverzicht van Gemeente Oost voor plotten → Een keuze uit views, met onder meer Applicatieservices publieksdiensten, Bedrijfsfuncties bestuur en Referentiecomponentenlandschap.
- Pieter: kies Applicatieservices publieksdiensten → De view, met die titel en een toelichting die begint met Overzicht van referentiecomponenten.

</small>
</dd></dl>

#### C9 Applicatieoverzicht of portfolio plotten

De gebruiker plot software op de gekozen view:

- iedereen plot het portfolio van een aanbieder, met de software die hij mag zien;
- gebruikers van gemeenten, samenwerkingen en VNG plotten ook de applicatieoverzichten die zij mogen inzien;
- de view toont wat in het overzicht op dat moment is gefilterd;
- software uit een applicatieoverzicht staat bij de referentiecomponenten en technologiecomponenten waarvoor de afnemer haar gebruikt, software uit een portfolio bij die waarvoor zij geschikt is;
- een voorgesteld gebruik staat er pas op als de afnemer het heeft bevestigd;
- later zijn ook andere soorten concepten te plotten, zoals applicatieservices, zonder nieuwe functionaliteit *(automatisch)*.

<dl><dd><small><em>Test</em>

- Pieter: bekijk de geplotte view → Zaaksysteem in Generiek zaakafhandelcomponent, en Belastingsysteem in Belastingencomponent.
- Pieter: filter het applicatieoverzicht op *Status van het gebruik* In productie en plot het op dezelfde view → Alleen Zaaksysteem.
- Ria: plot het applicatieoverzicht van Gemeente West op dezelfde view → Zaaksysteem, Burgerloket in Mijngemeentecomponent, en Belastingsysteem, dat Samenwerking Ring voor West registreerde.
- Bezoeker: plot het portfolio van Leverancier Zuid op dezelfde view → Belastingsysteem in Belastingencomponent.
- Bezoeker: zoek een manier om een applicatieoverzicht te plotten → Die is er niet.

</small>
</dd></dl>

#### C10 Geplotte software bekijken

De gebruiker ziet op de view waar zijn software staat:

- in elk voorkomen van het concept op de view;
- de namen zijn leesbaar, ook bij veel applicaties in één referentiecomponent; hoe, ontwerpt de bouwer, bijvoorbeeld met grotere nodes, of boven een aantal applicaties het aantal in de node en de namen in de tooltip;
- bij de view staat welke software er niet op staat, omdat haar concept niet op deze view voorkomt of niet bekend is.

<dl><dd><small><em>Test</em>

- Pieter: plot het hele applicatieoverzicht van Gemeente Oost op Applicatieservices publieksdiensten → Belastingsysteem staat er drie keer, steeds in Belastingencomponent.
- Pieter: plot het op Bedrijfsfuncties bestuur → Een view zonder applicaties, met de melding dat Zaaksysteem en Belastingsysteem er niet op staan.
- Testrapport: tien applicaties in één referentiecomponent, waarvan alle namen te lezen zijn.

</small>
</dd></dl>

#### C11 View weergeven zoals op GEMMA Online

De gebruiker ziet dezelfde plaat als op GEMMA Online, met zijn software erin:

- met de ArchiMate-symbolen, de stijl en de structuur van GEMMA Online, en dezelfde elementen, ook die in ontwikkeling zijn;
- tekst van elementen en relaties in Segoe UI 9 regular;
- een note, zoals een legenda, is links uitgelijnd en heeft geen tooltip.

De toets is een set testviews met nesting, relaties met knikpunten en labels, kruisende relaties, een grouping als achtergrond, elementen uit de motivatielaag en een legenda.

<dl><dd><small><em>Test</em>

- Bezoeker: open Applicatieservices publieksdiensten in de catalogus en op GEMMA Online → Dezelfde elementen, symbolen, kleuren en indeling.
- Testrapport: de testviews naast dezelfde views op GEMMA Online.

</small>
</dd></dl>

#### C12 Zoomen en verschuiven

De gebruiker zoomt in op een deel van de view en verschuift haar:

- met het muiswiel en slepen, met knoppen voor plus, min en de beginstand, en met een touchscreen;
- zoomen, verschuiven, de beginstand en de links gaan ook met het toetsenbord;
- de weergave is scherp bij elke zoom;
- een knop opent de view op het volledige scherm;
- bij de view staat een korte uitleg over zoomen en navigeren.

<dl><dd><small><em>Test</em>

- Pieter: zoom met het muiswiel ver in op Belastingencomponent en versleep de view → Zij beweegt soepel mee en de tekst blijft scherp.
- Pieter: kies de knop voor de beginstand → De hele view, zoals bij het openen.
- Pieter: zoom, verschuif en open een link met alleen het toetsenbord → Alles werkt.
- Pieter: open de view op het volledige scherm → Zij vult het scherm.
- Testrapport: zoomen en verschuiven op een touchscreen.

</small>
</dd></dl>

#### C13 Element op de view bekijken

De gebruiker bekijkt een element van de GEMMA op de view:

- wie het element aanwijst, ziet de uitleg van Uitleg bij een concept bekijken (C3);
- achter de naam staat een icoon dat doorklikt naar GEMMA Online (C4); alleen het icoon is aanklikbaar, de rest van het element niet;
- boven het icoon is de muisaanwijzer een klikvinger, boven het element een sleephand.

<dl><dd><small><em>Test</em>

- Pieter: wijs Belastingencomponent aan → Een sleephand, en de tekst Component voor het heffen van gemeentelijke belastingen, leges en retributies.
- Pieter: wijs het icoon aan en klik erop → Een klikvinger; daarna opent de pagina van Belastingencomponent op GEMMA Online in een nieuw tabblad.

</small>
</dd></dl>

#### C14 Grote view openen

De gebruiker hoeft niet lang op een view te wachten:

- een view met hoogstens 388 nodes is binnen 3 seconden na de opdracht zichtbaar en bedienbaar: de software staat erop, en tooltips, zoomen en links werken;
- bij een grotere view ziet hij tijdens het laden dat het even kan duren.

De norm geldt in de actuele versies van Edge, Chrome en Firefox, zonder extensies, op een laptop met een Intel Core i5 of gelijkwaardig, 16 GB werkgeheugen en een SSD. De toets plot het applicatieoverzicht met de meeste applicaties in de catalogus op de view Poster basisbeveiligingsniveau van referentiecomponenten (388 nodes in de release van 2026-10-02).

<dl><dd><small><em>Test</em>

- Pieter: plot het applicatieoverzicht op Poster betrouwbaarheidscriteria van referentiecomponenten (568 nodes) → Eerst de melding dat het even kan duren, daarna de view met Zaaksysteem en Belastingsysteem.
- Testrapport: de laadtijd in de drie browsers, volgens de toets hierboven.

</small>
</dd></dl>

#### C15 View downloaden

De gebruiker downloadt de view als SVG-bestand, met de geplotte software, de tooltips en de links erin.

<dl><dd><small><em>Test</em>

- Pieter: plot het applicatieoverzicht op Applicatieservices publieksdiensten, download de view en open het bestand in de browser → Dezelfde plaat, met Zaaksysteem en Belastingsysteem.
- Pieter: wijs in het bestand Belastingencomponent aan → De definitie.

</small>
</dd></dl>

### 4. Exporteren naar een architectuurtool (PvE 72)

Dekt: Applicatieoverzicht exporteren als AMEFF-bestand (PvE 72).

#### C16 Overzicht exporteren

De gebruiker exporteert een overzicht als architectuurmodel, met een knop bij het overzicht, naast de andere exports:

- een gebruik-beheerder, gebruik-raadpleger en VNG-raadpleger: elk applicatieoverzicht dat zij mogen inzien; een aanbod-beheerder: het portfolio van de eigen organisatie; een functioneel beheerder: beide, van elke organisatie; een bezoeker: niets;
- hij kiest AMEFF of het eigen formaat van Archi (`.archimate`);
- de export bevat de software en koppelingen die op dat moment zijn gefilterd; software die alleen als kant of intermediair bij zo'n koppeling hoort, gaat mee zonder relatie met een concept;
- een voorgesteld gebruik gaat pas mee als de afnemer het heeft bevestigd;
- interne gegevens van een gebruik gaan nooit mee;
- de bestandsnaam bevat de datum en de naam van de organisatie zonder haar soort, zoals `01-05-2025_Softwarecatalogus_AMEFF_export_Zeist.xml`.

<dl><dd><small><em>Test</em>

- Pieter: exporteer het applicatieoverzicht van Gemeente Oost, zonder filter, als AMEFF → Een bestand met de datum van vandaag, dat eindigt op `_Softwarecatalogus_AMEFF_export_Oost.xml`.
- Pieter: exporteer het ook als `.archimate` → Een tweede bestand.
- Ria: exporteer het applicatieoverzicht van Gemeente West → Een bestand dat eindigt op `_West.xml`.
- Sanne: exporteer het portfolio van Leverancier Noord → Een bestand dat eindigt op `_Noord.xml`.
- Sanne: open het portfolio van Leverancier Zuid en zoek de export → Die is er niet.
- Bezoeker: open het portfolio van Leverancier Noord en zoek de export → Die is er niet.

</small>
</dd></dl>

#### C17 Export openen in Archi

De gebruiker opent het bestand in de architectuurtool Archi, zonder foutmelding:

- het model is de referentiearchitectuur van de sector van de organisatie, in de release van de catalogus, met de software en koppelingen erin; voor een gemeente de GEMMA;
- het model heet naar de organisatie, zonder haar soort, en heeft als eigenschappen de exportdatum en de GEMMA-release;
- alles wat de catalogus toevoegt, ook een relatie of view, heeft de eigenschap `Bron=Softwarecatalogus` en een eigen Object ID, en staat in een eigen map: *Applicaties (Softwarecatalogus)*, *Relaties (Softwarecatalogus)* of *Views (Softwarecatalogus)*.

<dl><dd><small><em>Test</em>

- Pieter: open het AMEFF-bestand van Oost in Archi → Geen foutmelding; het model heet Oost, met de datum van vandaag en release 2026-10-02.
- Pieter: open de map Applicaties (Softwarecatalogus) → Zaaksysteem en Belastingsysteem, elk met `Bron=Softwarecatalogus` en een Object ID.
- Pieter: zoek in het model de interne notitie Contract loopt tot eind volgend jaar → Niet gevonden.
- Pieter: open het `.archimate`-bestand in Archi → Hetzelfde model.

</small>
</dd></dl>

#### C18 Geëxporteerde software, koppelingen en views bekijken

De gebruiker vindt in het model terug wat de catalogus toont:

- elk softwareproduct is een element met zijn omschrijving, aanbieder en leverbaarheid, en bij een applicatieoverzicht de gebruiksstatus en de gebruikte versies;
- per concept heeft het een specialisatierelatie: *wordt gebruikt voor* bij een applicatieoverzicht, *is geschikt voor* bij een portfolio;
- elke koppeling is een flow-relatie in de richting van de gegevens, tussen twee applicaties of met een buitengemeentelijke voorziening, en bij twee richtingen twee flow-relaties; met relaties naar de intermediair en naar de standaardversies die de afnemer bij haar gebruik opgaf;
- bij een applicatieoverzicht gaat elke koppeling mee waarvan de afnemer een gebruik heeft, wie haar gegevens ook bijhoudt; bij een portfolio de aangeboden koppelingen van de eigen organisatie, met de standaardversies van hun aansluitingen;
- van elke Softwarecatalogus-view is er een kopie met de software erop, geplot zoals in de catalogus, met als naam de korte titel en de naam van de organisatie.

<dl><dd><small><em>Test</em>

- Pieter: bekijk in Archi de relaties van Zaaksysteem in het model Oost → *Wordt gebruikt voor* naar Generiek zaakafhandelcomponent, een flow-relatie naar Belastingsysteem en een van LV-BAG naar Zaaksysteem.
- Pieter: bekijk de eigenschappen van Belastingsysteem → Leverancier Zuid, Gepland en versie 1.0.
- Pieter: open de view Applicatieservices publieksdiensten Oost → Zaaksysteem en Belastingsysteem op dezelfde plek als in de catalogus.
- Sanne: open de export van Noord in Archi en bekijk de relaties van Zaaksysteem → *Is geschikt voor* naar Generiek zaakafhandelcomponent, en koppeling 2 met Servicebus als intermediair.

</small>
</dd></dl>

#### C19 Eigen architectuurmodel bijwerken

Een architect werkt zijn eigen model telkens bij met een nieuwe export: elk object dat de catalogus toevoegt, houdt bij elke export hetzelfde Object ID en ArchiMate-ID, zodat Archi het bijwerkt en niet verdubbelt.

<dl><dd><small><em>Test</em>

- Pieter: wijzig bij het gebruik van Belastingsysteem *Status van het gebruik* in In productie en exporteer opnieuw als `.archimate` → Een nieuw bestand.
- Pieter: importeer dat bestand in Archi in het model van de vorige export → Belastingsysteem staat er één keer in, met In productie.

</small>
</dd></dl>

### 5. Nieuwe release inlezen (functioneel beheerder; PvE 73, 74, 77)

Dekt: Een nieuwe GEMMA-release importeren (PvE 73), GEMMA-concepten ontsluiten (PvE 74), Applicatieoverzichten plotten op een view (PvE 77).

#### C20 Release importeren

De functioneel beheerder importeert zelf een nieuwe release van de GEMMA, met alleen de documentatie:

- hij kiest een bestand in AMEFF of het formaat van Archi (`.archimate`);
- de import werkt alle elementen, relaties en views bij, en verwijdert wat er niet meer in staat;
- de import duurt hoogstens 2 minuten per 14 MB;
- daarna gebruikt de hele catalogus deze ene release, en iedereen ziet de versie en de datum.

Alleen de functioneel beheerder kan importeren. Of het zonder hulp lukt, blijkt uit een gebruikerstest.

<dl><dd><small><em>Test</em>

- Fatima: importeer de Testrelease, met alleen de documentatie → Binnen 2 minuten klaar, met een overzicht van het resultaat.
- Bezoeker: bekijk welke release de catalogus gebruikt → *Release: Versie* Testrelease.
- Pieter: zoek een manier om een release te importeren → Die is er niet.
- Testrapport: de gebruikerstest, waarin een functioneel beheerder zonder hulp een release importeert.

</small>
</dd></dl>

#### C21 Resultaat van de import bekijken

De functioneel beheerder ziet na de import:

- hoeveel views, elementen en relaties zijn toegevoegd, gewijzigd en verwijderd;
- waarschuwingen, zoals een element zonder Object ID en een korte titel die twee views hebben;
- welke software, gebruiken en koppelingen een relatie hebben met een concept dat niet meer in de release staat.

De catalogus stuurt aanbieders en afnemers daarover geen signaal; de functioneel beheerder benadert hen zo nodig zelf.

<dl><dd><small><em>Test</em>

- Fatima: bekijk het resultaat → Elementen: 1 toegevoegd, 2 gewijzigd, 1 verwijderd. Relaties: 32 verwijderd. Views: 34 gewijzigd.
- Fatima: bekijk de waarschuwingen → Testcomponent heeft geen Object ID, en twee views heten Bedrijfsfuncties bestuur.
- Fatima: bekijk welke relaties niet meer worden getoond → Mijngemeentecomponent bij Burgerloket en Afsprakenmodule, en bij het gebruik van Burgerloket door Gemeente West.
- Wim: open de werkvoorraad → Geen signaal over Mijngemeentecomponent.

</small>
</dd></dl>

#### C22 Mislukte import herstellen

De functioneel beheerder krijgt bij een ongeldig bestand of een mislukte import een foutmelding:

- zij noemt het element of de regel, wat er mis is en wat hij moet corrigeren;
- een AMEFF-bestand is geldig als het voldoet aan het XML-schema van het ArchiMate Exchange Format;
- de catalogus houdt of herstelt vanzelf de vorige release, zonder verlies van gegevens.

<dl><dd><small><em>Test</em>

- Fatima: importeer het Ongeldige bestand → Een foutmelding die Baliecomponent noemt, en zegt dat het type niet bestaat.
- Bezoeker: bekijk welke release de catalogus gebruikt → Nog steeds Testrelease.
- Testrapport: een import die halverwege stopt, laat de vorige release en alle relaties staan.

</small>
</dd></dl>

#### C23 Gewijzigd concept bekijken

Wijzigt een concept in een nieuwe release, dan houdt het zijn relaties met software, gebruiken en koppelingen:

- het Object ID bepaalt of het hetzelfde concept is, niet de naam of het ArchiMate-ID *(automatisch)*;
- krijgt het de architectuurstatus Einde ondersteuning, dan blijft het staan waar het gekozen was, en is het niet meer nieuw te kiezen;
- eigenschappen herkent de catalogus aan hun naam, niet aan hun technische sleutel *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: open Belastingsysteem → Bij *Referentiecomponenten* staat Component gemeentelijke belastingen, de nieuwe naam van Belastingencomponent.
- Sanne: open Archiefpakket → Archiefbeheercomponent staat er nog, met *Status in de GEMMA* Einde ondersteuning.
- Sanne: open bij Zaaksysteem de keuzelijst van *Referentiecomponenten* en typ archiefbeheer → Archiefbeheercomponent is niet te kiezen.
- Sanne: typ Testcomponent → Niet te kiezen: zij heeft geen Object ID. Annuleer.
- Bezoeker: zoek in het filter op referentiecomponenten Testcomponent → Gevonden, zonder icoon naar GEMMA Online.

</small>
</dd></dl>

#### C24 Verdwenen concept bekijken

Staat een concept niet meer in de nieuwe release, dan toont de catalogus het nergens meer, ook niet bij software, op een view en in een export:

- de software, het gebruik en de koppeling blijven bestaan en zijn te wijzigen, ook zonder ander concept;
- de catalogus bewaart de relatie *(automatisch)*;
- komt het concept met hetzelfde Object ID terug in een latere release, dan is de relatie er weer.

<dl><dd><small><em>Test</em>

- Wim: open het gebruik van Burgerloket door Gemeente West → Het gebruik staat er nog; bij *Gebruikt voor* staat niets.
- Wim: plot het applicatieoverzicht van Gemeente West op Applicatieservices publieksdiensten → Burgerloket staat er niet op, en de melding noemt het.
- Fatima: importeer de Release 2026-10-02, als `.archimate` → Geïmporteerd; *Release: Versie* is weer 2026-10-02.
- Wim: open het gebruik van Burgerloket → Bij *Gebruikt voor* weer Mijngemeentecomponent.

</small>
</dd></dl>

#### C25 Tweede model inlezen

De functioneel beheerder leest naast de GEMMA een ander model in, bijvoorbeeld de referentiearchitectuur van een andere sector:

- elk model heeft een eigen model-ID, en overschrijft een ander model niet;
- van elke referentiearchitectuur is er één actuele release;
- de views van elk model zijn te gebruiken om op te plotten;
- een nieuwe soort concept vraagt geen nieuwe functionaliteit *(automatisch)*.

<dl><dd><small><em>Test</em>

- Testrapport: een tweede model naast de GEMMA, met een view waarop is geplot; de concepten, views en relaties van de GEMMA zijn niet veranderd.

</small>
</dd></dl>

#### C26 Standaarden van een voorziening afleiden

De import bepaalt welke standaarden bij een buitengemeentelijke voorziening horen, uit de applicatieservices die zij in de GEMMA realiseert *(automatisch)*. Wie bij een koppeling de standaard aan de kant van de voorziening kiest, krijgt die standaarden.

<dl><dd><small><em>Test:</em> bij het registreren van een koppeling ([Gebruik 41](../../specificaties/eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)).</small></dd></dl>

### 6. GEMMA-API (iedereen; PvE 74, 75)

Dekt: GEMMA-concepten ontsluiten (PvE 74), Uitleg bij GEMMA-concepten (PvE 75).

#### C27 Concepten en views opvragen

Iedereen, ook zonder account, leest de ingelezen modellen via een API, die niets kan wijzigen:

- `/models` geeft de lijst van modellen, elk met zijn release, Object ID, `Publiceren` en `Type model`, zonder de inhoud; elke andere vraag noemt het `model-id`, niet de naam;
- een element en een relatie hebben hun ArchiMate-type en hun eigenschappen, met de naam van de eigenschap; lege eigenschappen ontbreken;
- elementen zijn te filteren op ArchiMate-type en eigenschap, relaties op type;
- zonder ID geeft de API een lijst van views, met een ID de definitie van die view;
- elk concept heeft een vaste URI met zijn Object ID, dat ook als zoekparameter werkt; in een model zonder Object ID's werkt het ArchiMate-ID;
- de API geeft alle concepten, met hun definitie en architectuurstatus, ook die in ontwikkeling zijn; wie haar gebruikt, filtert zelf.

Een formaat voor linked data, zoals JSON-LD, komt er pas als een afnemer erom vraagt.

<dl><dd><small><em>Test</em>

- Bezoeker: vraag `/models` op → De GEMMA, met release 2026-10-02.
- Bezoeker: vraag in de GEMMA het element met Object ID `f2dfbd0b-9d36-405c-bdbe-827f3296de29` op → Generiek zaakafhandelcomponent, met haar definitie en de status In gebruik.
- Bezoeker: vraag de elementen op met `GEMMA type` Referentiecomponent → Ook Notificatierouteringcomponent, met In ontwikkeling.
- Testrapport: een wijziging via de API wordt geweigerd; een model zonder Object ID's; filteren van relaties op type; een view met haar definitie.

</small>
</dd></dl>

#### C28 API uitproberen

Een ontwikkelaar probeert de API uit met alleen haar documentatie. Die legt elke operatie, elke parameter en elk ID uit, en hoe je op een eigenschap filtert.

<dl><dd><small><em>Test</em>

- Bezoeker: volg de documentatie om alle standaarden op te vragen → Een lijst met onder meer RGBZ en StUF ZKN.

</small>
</dd></dl>

### 7. Plaat als menu (iedereen; PvE 77 (wens))

Dekt: Applicatieoverzichten plotten op een view (PvE 77), onderdeel plaat als menu (wens).

#### C29 Applicaties vinden op de plaat (wens)

De startpagina toont de applicatiearchitectuur van de GEMMA, weergegeven zoals bij plotten. Wie op een referentiecomponent klikt, ziet de applicaties die ervoor geschikt zijn.

<dl><dd><small><em>Test</em>

- Bezoeker: klik op de startpagina op Belastingencomponent → Belastingsysteem.

</small>
</dd></dl>

#### C30 Referentiecomponent kiezen op de plaat (wens)

Wie in een formulier referentiecomponenten kiest, kan ze ook op die plaat aanklikken, naast Concept kiezen in een formulier (C5).

<dl><dd><small><em>Test</em>

- Sanne: kies bij Zaaksysteem *Referentiecomponenten*, open de plaat en klik op Baliecomponent → Zij staat bij *Referentiecomponenten*. Annuleer.

</small>
</dd></dl>

## Bij dit voorstel

Voor de product owner; vervalt na akkoord. Voorstel van 2026-12-16 bij de [specificatie](../../specificaties/eisen/referentiearchitectuur.md): 6 eisen, van 123 naar 30 criteria in 7 clusters.

### Wacht op de product owner

- **Andere referentiearchitecturen (C25).** Welke volgen na de GEMMA; staat in de [todo](../../todo.md#referentiearchitectuur).

### Vragen die de bouw blokkeren

Geen.

### Vragen waarbij de bouw met het advies verder kan

Geen.

### Aangevuld uit andere eisen en het GIV-Gemeenten

Een *aanname* staat in geen bron; de redacteur kan haar wijzigen.

| Aanvulling | Bron |
|---|---|
| De route van een filter naar de software, uitgeschreven: Filteren op concepten (C1) | 74-O10 verwijst naar de view *Softwarecatalogus afgeleide relaties*, die niet in de release van 2026-10-02 staat. De route volgt de relaties in die release en 74-O12 |
| Voor een standaardversie telt de architectuurstatus van haar standaard: C1 | Aanname: geen van de 320 standaardversies heeft een GEMMA status. Letterlijk volgens 74-O13 zou er geen enkele te vinden of te kiezen zijn, in tegenspraak met [Aanbod 4](../../specificaties/eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten) (4-O17) |
| De statusregel geldt niet voor applicatieservices, bedrijfsfuncties, doelgroepen en domeinen: C1 | Aanname: in het [GIV-Gemeenten](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur) heeft alleen een referentieconcept een architectuurstatus, en dat zijn zij niet |
| Een view toont ook elementen die in ontwikkeling zijn: View weergeven zoals op GEMMA Online (C11) | Aanname: 77-O14 vraagt dezelfde plaat als op GEMMA Online; 74-O13 noemt alleen filters, zoeken en keuzelijsten |
| Een concept zonder Object ID is niet te kiezen: Concept kiezen in een formulier (C5) | Volgt uit 73-O18: de relatie staat op het Object ID |
| Concepten zijn niet te wijzigen in de catalogus: Alle concepten bekijken (C6) | 74-O19: alleen de import werkt het model bij |
| Een voorgesteld gebruik telt niet mee bij plotten en exporteren: C9, C16 | Aanname, gelijk aan Voorgesteld gebruik bevestigen of afwijzen (Aanbod vastleggen C25): het telt pas mee na de bevestiging |
| Melding welke software niet op de view staat: Geplotte software bekijken (C10) | Aanname: 77-O6 zegt dat elke applicatie een plek heeft, maar dat geldt alleen als haar referentiecomponent op de gekozen view staat. Gemigreerd gebruik kan ook geen referentiecomponent hebben ([Data-migratie 30](../../specificaties/data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)) |
| De norm van 3 seconden geldt tot en met 388 nodes, ook in de toets: Grote view openen (C14) | 77-O19; 77-O18 toetst op de view met de meeste nodes en noemt 388, maar in de release van 2026-10-02 heeft de grootste er 568 |
| Wie welk applicatieoverzicht exporteert: Overzicht exporteren (C16) | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), 79-O11: ieder wat hij mag inzien (besluit van de redacteur, 2026-12-03); vervangt 72-O5 |
| Interne gegevens gaan nooit mee, ook niet voor de eigen organisatie: C16 | Aanname, strenger dan 72-O8: een exportbestand wordt buiten de catalogus gedeeld |
| Software die alleen bij een koppeling hoort, gaat mee: C16 | Aanname: een flow-relatie heeft twee kanten nodig |
| Welke eigenschappen een softwareproduct in de export heeft, en twee flow-relaties bij twee richtingen: C18 | Aanname: 72-O12 verwijst naar een voorbeeld dat geen eigenschappen noemt ([Softwarecatalogus_AMEFF_export](https://www.gemmaonline.nl/wiki/Softwarecatalogus_AMEFF_export)) |
| Welke koppelingen met een portfolio meegaan: C18 | Aanname: 72-O14 noemt alleen die van een afnemer |
| Ook het ArchiMate-ID blijft gelijk: Eigen architectuurmodel bijwerken (C19) | Aanname: Archi herkent objecten bij het importeren aan dat ID; met alleen een vast Object ID (72-O24) verdubbelt het model |
| Software en gebruik zonder zichtbaar concept blijven te wijzigen: Verdwenen concept bekijken (C24) | Aanname: anders zet een nieuwe release een registratie vast; R11 geldt weer zodra de gebruiker een concept kiest |

### Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: R3, R6, R10, R11, R16, R18 en de relaties van Referentieconcept, Gebruik en Koppeling | Verwerkt. Bij het overnemen: 75-O7 noemt een bedrijfsfunctie als te kiezen concept, maar software en gebruik verwijzen alleen naar referentiecomponenten en technologiecomponenten |
| Autorisatiematrix (79) | Klopt met de criteria. Bij het overnemen: 72-O5 en de omschrijving van 72 aanpassen aan 79-O11 |
| Voorstel [Aanbod vastleggen](aanbod-vastleggen.md) | Dubbel, hier vervallen: 74-O4 (Software classificeren, C2) en 73-O23 (Ondersteunde standaarden bekijken, C8). Wat daar nog niet te testen is, een gewijzigde beheerstatus in een nieuwe release, blijft daar een testrapport |
| Voorstel [Toegangsbeveiliging](toegangsbeveiliging.md) | Geen tegenspraak: wie welk gebruik en aanbod ziet, staat daar (C16, C18) |
| Aanbod 1, 12 en 20 | Voor pakket 4: de filters op concepten en het zoeken op een concept staan hier (C1, C2); daar blijven verplicht en aanbevolen, versies, en hoe filters samenwerken |
| Gebruik 31, 37 en 41 | Voor pakket 5: plotten en exporteren staan hier (C9, C16), kiezen van een concept ook (C5). De keuzelijst van standaarden aan de kant van een voorziening wordt bij 41 getest |
| API 86 en 104 | Voor pakket 7: 74-O21 is deels dubbel met 86; wat voor elke API geldt, hoort daar |
| UX 88, [Vormgeving](../../specificaties/eisen/ux-vormgeving.md) en Niet-functioneel 89, 102 | Browsers staan bij Vormgeving; hier alleen bij de laadtijd. 89 en 102 verwijzen voor het toetsenbord en de laadtijd naar 77, dus die blijven hier (C12, C14) |
| Niet-functioneel 90 | Dat een import, een export en een geladen view worden vastgelegd, staat daar |
| Het GEMMA-model, release 2026-10-02 | Geen enkele Softwarecatalogus-view bevat technologiecomponenten, dus systeemsoftware is nu alleen op een andere view te plotten, en pas als de technologiecomponenten in gebruik zijn; punt voor de beheerder van de GEMMA in de [todo](../../todo.md#voor-de-beheerder-van-de-gemma) |
| De testdatabase | Aangevuld: Notificatierouteringcomponent, en drie testbestanden voor de import |

### Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Exporteren (72-O1, O2), Wat mee gaat (72-O3, O4), Knop (72-O6) | Overzicht exporteren (C16) |
| Alleen de eigen organisatie (72-O5) | Overzicht exporteren (C16), gewijzigd volgens 79-O11; *is geschikt voor*: Geëxporteerde software, koppelingen en views bekijken (C18) |
| Wie exporteert (72-O7) | Overzicht exporteren (C16) |
| Interne gegevens (72-O8) | Overzicht exporteren (C16) |
| Inhoud volgens GEMMA Online (72-O9) | Vervalt: beschrijft de export van de huidige catalogus; wat de nieuwe bevat, staat in C17 en C18 |
| Sector (72-O10), GEMMA met software erin (72-O11) | Export openen in Archi (C17) |
| Applicaties (72-O12), Relaties (72-O13), Koppelingen (72-O14) | Geëxporteerde software, koppelingen en views bekijken (C18); mappen en Object ID: Export openen in Archi (C17) |
| Geplot op de views (72-O15), Kopieën van de views (72-O16) | Geëxporteerde software, koppelingen en views bekijken (C18); hoe er wordt geplot: Geplotte software bekijken (C10) |
| Bron (72-O17), Naam van het model (72-O18), Metadata (72-O20), Archi zonder fouten (72-O22) | Export openen in Archi (C17) |
| Eigenschappen op naam (72-O19) | Vervalt: dubbel met Gewijzigd concept bekijken (C23) |
| Bestandsnaam (72-O21), Archi-formaat (72-O23) | Overzicht exporteren (C16) |
| Roundtrippen (72-O24) | Eigen architectuurmodel bijwerken (C19) |
| Release inlezen (73-O1), Met documentatie (73-O2), Bestand kiezen (73-O3), Archi-formaat (73-O4), Gebruikerstest (73-O6), Alleen de functioneel beheerder (73-O7), Duur (73-O8) | Release importeren (C20); relaties blijven: Gewijzigd concept bekijken (C23) |
| Geldig bestand (73-O5) | Mislukte import herstellen (C22); de waarschuwingen: Resultaat van de import bekijken (C21) |
| Eigenschappen op naam (73-O9) | Gewijzigd concept bekijken (C23) |
| Resultaat (73-O10), Niet meer getoonde relaties (73-O22) | Resultaat van de import bekijken (C21) |
| Foutmelding (73-O11), Terug naar de vorige release (73-O12) | Mislukte import herstellen (C22) |
| Release zichtbaar (73-O13), Eén actuele release (73-O14), Alles bijgewerkt (73-O15) | Release importeren (C20); per referentiearchitectuur: Tweede model inlezen (C25) |
| Relaties blijven (73-O16), Op het Object ID (73-O18), Wijziging (73-O21) | Gewijzigd concept bekijken (C23) |
| Relaties te herstellen (73-O17), Verdwenen concept (73-O19) | Verdwenen concept bekijken (C24) |
| Standaarden van een voorziening (73-O20) | Standaarden van een voorziening afleiden (C26) |
| Beheerstatus wijzigt (73-O23) | Vervalt: staat bij Ondersteunde standaarden bekijken (Aanbod vastleggen C8) |
| Eigen model-ID (73-O24) | Tweede model inlezen (C25) |
| Meer soorten concepten (74-O1, O2) | Tweede model inlezen (C25), Applicatieoverzicht of portfolio plotten (C9); welke soorten er zijn, vervalt: staat in het GIV-Gemeenten |
| Concepten gebruiken (74-O3), Zoeken en filteren (74-O5), Filters (74-O6, O7, O8), Hiërarchie (74-O10), Subtype (74-O11), Resultaat (74-O12) | Filteren op concepten (C1) |
| Meta-dateren (74-O4) | Vervalt: staat bij Software classificeren (Aanbod vastleggen C2) |
| Vrij zoeken (74-O9) | Zoeken op een concept (C2) |
| Welke concepten te zien zijn (74-O13) | Filteren op concepten (C1) |
| Einde ondersteuning (74-O14, O15) | Concept kiezen in een formulier (C5), Gewijzigd concept bekijken (C23) |
| Functioneel beheerder ziet alles (74-O16) | Alle concepten bekijken (C6) |
| API (74-O17), Elke status (74-O18), Alleen lezen (74-O19), Openbaar (74-O20), Meer modellen (74-O22), Model-object (74-O23), Object ID (74-O24), Typen (74-O25), Eigenschappen (74-O26), Views (74-O27) | Concepten en views opvragen (C27); testbaar: API uitproberen (C28) |
| Gedocumenteerd (74-O21) | API uitproberen (C28) |
| Iedereen raadpleegt (74-O28) | Filteren op concepten (C1), Concepten en views opvragen (C27) |
| Uitleg (75-O1), Interactief (75-O3), Overal (75-O4), Definitie en toelichting (75-O6) | Uitleg bij een concept bekijken (C3); op de view: Element op de view bekijken (C13) |
| Via de API (75-O2), Linked data (75-O5) | Concepten en views opvragen (C27) |
| Concept kiezen (75-O7) | Concept kiezen in een formulier (C5); op de plaat: C30 |
| Uitleg bij velden (75-O8) | Vervalt: staat bij Beheren content en configuratie 23 |
| Doorverwijzen (76-O1), Nieuw tabblad (76-O5), Adres (76-O6), Waar de links staan (76-O7) | Doorklikken naar GEMMA Online (C4) |
| Basis-URL (76-O2, O3, O4) | Basis-URL instellen (C7) |
| Zonder Object ID (76-O8) | Doorklikken naar GEMMA Online (C4); dat andere sectoren zelf kiezen, vervalt: buiten scope |
| Icoon (76-O9) | Element op de view bekijken (C13) |
| Plotten (77-O1, O2), Wat hij mag inzien (77-O3), Portfolio (77-O4), Soorten concepten (77-O5), Waar een applicatie staat (77-O6) | Applicatieoverzicht of portfolio plotten (C9); dat elke applicatie een plek heeft, klopt niet per view: Geplotte software bekijken (C10) |
| Alle voorkomens (77-O7), Leesbaar (77-O8) | Geplotte software bekijken (C10) |
| View kiezen (77-O9), Welke views (77-O10), Titel en toelichting (77-O11) | View kiezen (C8) |
| View uit een ander model (77-O12) | Tweede model inlezen (C25) |
| Symbolen (77-O13), Stijl (77-O14, O15) | View weergeven zoals op GEMMA Online (C11) |
| Browsers (77-O16) | Vervalt: staat bij UX, Vormgeving en componenten; voor de laadtijd: Grote view openen (C14) |
| Laadtijd (77-O17), Toets (77-O18), Grens (77-O19) | Grote view openen (C14); de toets en de uitspraken van de besluitnemer zijn ingekort |
| Definities op de view (77-O20) | Element op de view bekijken (C13), View downloaden (C15) |
| Inzoomen (77-O21, O22), Uitleg over zoomen (77-O23), Toetsenbord (77-O24), Volledig scherm (77-O25) | Zoomen en verschuiven (C12) |
| Downloaden (77-O26) | View downloaden (C15) |
| Wie plot (77-O27), Bezoeker (77-O28) | Applicatieoverzicht of portfolio plotten (C9) |
| Klikbare referentiecomponenten (77-O29, wens) | Applicaties vinden op de plaat (C29, wens) |
| Kiezen op de plaat (77-O30, wens) | Referentiecomponent kiezen op de plaat (C30, wens) |
