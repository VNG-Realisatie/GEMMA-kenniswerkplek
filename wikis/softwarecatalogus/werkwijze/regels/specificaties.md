# Specificaties

Onderdeel van [AGENTS.md](../../AGENTS.md).

Per functiegebied één pagina, ingedeeld naar de functionaliteitgroepen van het PvE: de eisen in `specificaties/eisen/<functiegebied>.md`, de data-migratie in `specificaties/data-migratie/`, het informatiemodel, de begrippen en API en informatiemodel in `specificaties/informatiemodel en begrippen/`, de swimlanes en het procesoverzicht in `specificaties/processen/`.

## Opbouw van een eis

- ID en titel in de kop, een tabel met PvE-nummer en PvE-tekst, omschrijving, informatiemodel, type (functioneel of niet-functioneel, met subtype), prioriteit (Eis of Wens, uit het PvE), herkomst, status (zie Voorrang) en bronnen (links naar bronduidingen); daarna acceptatiecriteria, conflicten en open vragen.
- Herkomst: *bestaand* (zoals in het PvE), *gewijzigd*, *aanvullend* of *vervallen*.
- De eerste rij van de tabel is `PvE <nr>` met de PvE-tekst (baseline); een nieuwe eis krijgt een ID gemarkeerd als *nieuw*.
- Geen onderbouwing: de verwijzingen in de criteria en de conflicten dragen haar (besluiten van de redacteur, 2026-12-01).
- Verzin geen functionaliteit en geen besluiten: wat geen bron uitwerkt, komt in *Open vragen*.
- Uitzondering: de uitwerking van PvE 88 (gebruikersvriendelijkheid) staat op een eigen pagina, [UX](../../specificaties/eisen/ux.md): één eis 88 met één kenmerkentabel, en de criteria in onderdelen 88a–88h (koppen `####`), zonder swimlane; zij geldt voor alle functiegebieden, die ernaar verwijzen (besluit van de redacteur, 2026-12-10).
- Voortschrijdend inzicht op een bestaande eis, ook detaillering, wordt onderdeel van die eis. Een eis is alleen nieuw als hij functioneel nieuw is: de bestaande eisen zijn zonder hem te realiseren (besluit van de redacteur, 2026-12-01). Detaillering die meerdere eisen raakt, staat bij één eis; de andere verwijzen ernaar.
- Een specificatie gebruikt de termen uit `specificaties/informatiemodel en begrippen/begrippen.md`; daar staat per begrip de definitie, de bron en de term die andere bronnen gebruiken (bijvoorbeeld *aanbod-beheerder* in het PvE als rol van een persoon, *aanbieder* als deelname van een organisatie). Het woord van een bron blijft alleen in citaten, in veldnamen van de huidige catalogus en in de namen van functionaliteitgroepen; elders geldt het begrip, ook als de tekst een bron navertelt, zoals *applicatie* voor het PvE-woord *pakket* (zie Begrippen, Applicatie; besluit van de redacteur, 2026-12-03).

## Informatiemodel

- `specificaties/informatiemodel en begrippen/informatiemodel.md` is het **GIV-Gemeenten**: het conceptueel informatiemodel (MIM niveau 2) van hoe gemeenten de Softwarecatalogus gebruiken, in objecttypen, specialisaties, relaties, attributen, waardenlijsten en regels, in de termen van de gebruiker; die termen zijn de labels en teksten van de catalogus. Per attribuut: betekenis, type, kardinaliteit als code zoals `0..1` of `1..*` met `?` voor wat niet beslist is, en waardenlijst. Een attribuut dat alleen het GIV kent en geen bron verder gebruikt, staat erin met *Open: overnemen?* (besluiten van de redacteur, 2026-12-03 en 2026-12-10).
- Het **GIV** is het vastgestelde alliantiemodel, grotendeels logisch; het verandert niet. Per element legt het GIV-Gemeenten de afbeelding op het GIV vast (veld `giv`): het GIV-element, *ontbreekt in het GIV*, of *bewuste afwijking* met de reden. Een verschil in vorm, zoals een specialisatie in het GIV-Gemeenten en een codelijst in het GIV, is een afbeelding, geen afwijking. Het logisch model maakt de leverancier, die het GIV-Gemeenten omzet naar het GIV ([93](../../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel)) (afspraak met de opdrachtnemer, 2026-12-10).
- Conceptueel, niet logisch: een soort die een gebruiker als zelfstandig naamwoord gebruikt (een gemeente, een aanbieder), of waarvan de waarden eigen gegevens, relaties of regels hebben, en die vast ligt, is een specialisatie, geen attribuut met een waardenlijst. De generalisatie heeft een naam voor de keuze (soort organisatie, deelname) en is disjunct of overlappend. Een toestand (een status) en een lijst die de functioneel beheerder aanvult, blijven een waardenlijst. Een attribuut of relatie staat bij de specifiekste soort waarvoor het geldt; wat dan nog niet in de structuur past, is een regel (MIM: constraint) bij het objecttype. Identificatie, historie, formaat, lengte, opmaak, codes en technische gegevens horen er niet in (besluit van de redacteur, 2026-12-10).
- Vastlegging: wat eisen, de migratie of de API nodig hebben over vorm en opslag en wat het GIV niet al vastlegt, staat in het veld `vastlegging` van het element, met een link naar de eis die het vraagt; een gegeven zonder tegenhanger in het GIV-Gemeenten (zoals Object ID of Mutatiedatum) staat in `werkwijze/informatiemodel/alle-objecten.yaml`. Samen de pagina *Logische aanvullingen*, met bij een soort referentieconcept het paar ArchiMate-type en GEMMA type; de afbeelding op het GIV is een eigen pagina; geen volledig logisch model (besluit van de redacteur, 2026-12-11). De data-migratie beschrijft de doelkant met het element van het GIV-Gemeenten en zijn vastlegging, zonder tabel- of veldnamen van het doel (besluit van de redacteur, 2026-12-10).
- Grens met de eisen: wat geldt voor de gegevens zelf, ongeacht wie kijkt, wanneer en via welk kanaal, staat in het informatiemodel; wat afhangt van een rol, een moment, een handeling of een kanaal, is een eis. In het model: betekenis, waarden, verplicht in de eindtoestand, één of meer, regels over welke gegevens samen kunnen bestaan (een CBS-nummer alleen bij een gemeente), statuswaarden, afgeleide gegevens (wat en waaruit) en zichtbaarheid die een gebruiker zelf kiest (een document gedeeld of intern). In de eisen: wanneer een verplichting wordt afgedwongen (bij invoer, via de API, bij migratie), statusovergangen en wie ze maakt, waar een afgeleid gegeven wordt getoond, zichtbaarheid per gebruikersrol of soort organisatie (de matrix van [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)), logging en prestaties. Een regel staat op één plek: heeft een regel in het model ook gedrag, dan verwijst het model naar de eis (besluit van de redacteur, 2026-12-03).
- De YAML is leidend voor alle elementen, ook objecttypen en relaties; een relatie heeft haar uiteinden en kardinaliteiten. Een plaat per domein, gegenereerd uit de YAML, toont de structuur; een relatie met attributen staat erop als relatieklasse. De secties van de pagina volgen de indeling van de specificaties: Aanbod, Gebruik, Organisatie, Toegangsbeveiliging, Referentiearchitectuur. Bovenaan staat een praatplaat met een vaste selectie (`praatplaat` in `pagina.yaml`), achteraan het overzicht van alle domeinen (besluiten van de redacteur, 2026-12-11). Het Archi-model is een bron en wordt niet meer bijgehouden. Het veld `archi` houdt de id van het element in het Archi-model vast, ook bij een element dat een Archi-element opvolgt, zodat een export naar Archi bestaande elementen terugvindt; een element zonder Archi-tegenhanger krijgt geen verzonnen id (besluit van de redacteur, 2026-12-10; vervangt het besluit van 2026-12-02).
- `specificaties/informatiemodel en begrippen/informatiemodel.md`, `afbeelding-op-het-giv.md`, `logische-aanvullingen.md` en de platen in `platen/` zijn gegenereerd uit `werkwijze/informatiemodel/*.yaml` (`tools/informatiemodel.py render`) en worden nooit met de hand bewerkt: wijzig de YAML en render opnieuw. `tools/informatiemodel.py dekking` controleert of elk `archi`-id nog in het Archi-model staat; `render --controleer` toont of de pagina's en platen nog bij de YAML horen.
- Een specificatie bevat geen onderdelen van het informatiemodel (gegevenstabellen, waardenlijsten). Gegevens, waarden en kardinaliteiten die een bron of besluit vraagt, staan per element in de YAML.
- De rij *Informatiemodel* noemt de elementen van het GIV-Gemeenten die de eis uitvraagt, met een link naar `informatiemodel.md`.
- Een verschil tussen een document en het model dat alleen gegevens betreft, staat in `informatiemodel.md`, niet bij Conflicten.
- Namen zijn de termen van de gebruiker: een objecttype is een zelfstandig naamwoord (Aanbieder), een relatie leest als zin in beide richtingen (Aanbieder *is eigenaar van* Software), een definitie noemt soort en onderscheid. Attribuutnamen zo expliciet mogelijk (Organisatienaam, niet Naam); een scherm mag binnen een context inkorten. Bij voorkeur de term die PvE, GIV of de specificaties al gebruiken; andere namen staan onder *Andere termen*, de GIV-naam in het veld `giv` (besluit van de redacteur, 2026-12-10; vervangt het besluit van 2026-12-02 over korte namen).

## Voorrang

De rangorde van de bronnen staat in de plaat in [Bronnen, Voorrang](../../docs/bronnen.md#voorrang).

- Status van een specificatie: *baseline* als alleen het PvE de inhoud bepaalt, *voorgesteld* als een concept-document of issue haar bepaalt, *vastgesteld* als een vastgesteld document haar bepaalt (naar het gangbare baseline, proposed, approved).
- Een besluit van de redacteur beslist een conflict of open vraag (zie Beslisronde).
- Een *voorstel* in een bronduiding of specificatie is het oordeel van de AI en blijft een open vraag tot de redacteur beslist.
- Archi-model en document verschillen: het criterium volgt het model, zonder aanhalingstekens; de afwijking en elk begrip dat het model mist, zijn een todo; het conflict verwijst naar die todo.
- Bewuste afwijking van het GIV door het Archi-model of een document (gemeentelijke blik): geen conflict; specificatie en bronduiding noemen haar *bewuste afwijking van het GIV*, met de reden. Zonder reden: open vraag.
- Tegenspraak tussen PvE, documenten en modellen: bij *Conflicten*, met beide bronnen, ook als de voorrang haar oplost.
- Issue dat ongelijk krijgt of niet wordt overgenomen: niet noemen; bevat het verder niets voor de eis, dan ook niet bij de bronnen van de eis. Het blijft in zijn bronduiding en in `achtergrond/issues.md`.

## Acceptatiecriteria

- Elk criterium eindigt met de verwijzing (relatieve link) naar de bronduiding met het citaat, of met *(afgeleid: …)* en de redenering.
- Uit een document: letterlijk, tussen aanhalingstekens, met de paragraaf; de bronduiding van het document duidt en bevat het citaat niet (besluit van de redacteur, 2026-12-01). Uitzondering: afwijking van het Archi-model (zie Voorrang).
- Uit de PvE-tekst: eindigt met *(PvE <nr>)* als link naar `bronduidingen/documenten/pve-bijlage-1-2.md`, niet naar de bronduiding van een issue; geen label ervoor (besluiten van de redacteur, 2026-12-01).
- Zonder verwijzing: een besluit van de redacteur.

## Swimlane

- Bovenaan een specificatiepagina staat een high-level BPMN-swimlane van het proces, die de volgorde en de verantwoordelijkheden laat zien, geen details: een baan per actor, de taken in volgorde, met het PvE-ID bij elke taak. Uitzondering: [Niet-functionele eisen](../../specificaties/eisen/niet-functioneel.md) beschrijft geen proces en heeft geen swimlane (besluit van de redacteur, 2026-12-03).
- De bron is BPMN 2.0 XML in `specificaties/processen/<functiegebied>-proces.bpmn` (te openen in een BPMN-editor); de pagina toont de SVG die `tools/bpmn_svg.py` daaruit maakt (besluiten van de redacteur, 2026-12-01).
- Elk functiegebied heeft een eigen kleur (`KLEUREN` in `tools/bpmn_svg.py`), vastgelegd per vorm in het BPMN-bestand (BPMN in Color). Een taak, gebeurtenis of keuze krijgt de kleur van het functiegebied waar zij hoort, ook op de plaat van een ander functiegebied (*Gebruik voorstellen* op de plaat van Gebruik is Aanbod); een plaat met meer dan één kleur krijgt een legenda.
- [Procesoverzicht](../../specificaties/processen/procesoverzicht.md) is de overkoepelende plaat (`specificaties/processen/procesoverzicht.bpmn`): per functiegebied de processen als ingeklapte subprocessen in hun kleur, met de PvE-eisen, zonder zijpaden; daaronder staan alle swimlanes, elk met een kop en een korte toelichting. Een wijziging in een swimlane die de hoofdlijn raakt, gaat ook in het overzicht.

## Beslisronde en wijzigingen

- Na een specificatiepagina volgt een beslisronde (plan, Blok 4).
- In de eerste ronde wordt een besluit direct een acceptatiecriterium, zonder verwijzing, en verdwijnt het conflict of de open vraag; er komt geen log van wat wanneer is besloten: de pagina blijft compact zolang zij geen status heeft.
- Een vraag voor de opsteller van een document staat in `todo.md` en op de pagina alleen als korte open vraag; een vraag voor een ander functiegebied gaat naar `todo.md`, sectie Doorgeschoven.
- Vanaf de volgende review- en bijstelronde krijgt elke wijziging een regel in de sectie *Wijzigingen* onderaan de pagina: datum, eis, wat er veranderde en waarom (besluiten van de redacteur, 2026-12-01).

## Issues die geen specificatie bepalen

Issues die geen specificatie bepalen (*twijfel*, *niet-goedgekeurd* en de niet-vastgestelde voorstellen uit *goedgekeurde* issues) zijn geen onderdeel van de specificaties: ze staan per functiegebied in `achtergrond/issues.md`, dat ook uitlegt hoe issues als achtergrond worden gebruikt (besluit van de redacteur, 2026-12-01).
