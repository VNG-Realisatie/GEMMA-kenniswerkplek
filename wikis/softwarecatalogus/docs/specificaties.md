# Specificaties

Onderdeel van [AGENTS.md](../AGENTS.md).

Per functiegebied één pagina `specificaties/<functiegebied>.md`, ingedeeld naar de functionaliteitgroepen van het PvE.

## Opbouw van een eis

- ID en titel in de kop, een tabel met PvE-nummer en PvE-tekst, omschrijving, informatiemodel, type (functioneel of niet-functioneel, met subtype), prioriteit (Eis of Wens, uit het PvE), herkomst, status (zie [bronnen wegen](bronnen-wegen.md)) en bronnen (links naar bronduidingen); daarna acceptatiecriteria, conflicten en open vragen.
- Herkomst: *bestaand* (zoals in het PvE), *gewijzigd*, *aanvullend* of *vervallen*.
- De eerste rij van de tabel is `PvE <nr>` met de PvE-tekst (baseline); een nieuwe eis krijgt een ID gemarkeerd als *nieuw*.
- Geen onderbouwing: de verwijzingen in de criteria en de conflicten dragen haar (besluiten van de redacteur, 2026-12-01).
- Verzin geen functionaliteit en geen besluiten: wat niet in een bron staat, komt in een open vraag.
- Voortschrijdend inzicht op een bestaande eis, ook detaillering, wordt onderdeel van die eis. Een eis is alleen nieuw als hij functioneel nieuw is: de bestaande eisen zijn zonder hem te realiseren (besluit van de redacteur, 2026-12-01). Detaillering die meerdere eisen raakt, staat bij één eis; de andere verwijzen ernaar.
- Een specificatie gebruikt de termen uit `specificaties/begrippen.md`; daar staat per begrip de definitie, de bron en de term die andere bronnen gebruiken (bijvoorbeeld *aanbod-beheerder* in het PvE als rol van een persoon, *aanbieder* als deelname van een organisatie).

## Informatiemodel

- Een specificatie bevat geen onderdelen van het informatiemodel (gegevenstabellen, waardenlijsten).
- De rij *Informatiemodel* noemt de entiteiten die de eis uitvraagt, met een link naar de bronduiding van het Archi-model, en waar relevant de uitzonderingen op het model.
- Een verschil tussen een document en het model dat alleen gegevens betreft, staat in de todo, niet bij Conflicten.

## Acceptatiecriteria

- Elk criterium eindigt met de verwijzing naar de bronduiding met het citaat, of met *(afgeleid: …)* en de redenering.
- Bij een document staat het citaat letterlijk in het criterium, met de paragraaf, en bevat de bronduiding het niet: zij duidt, en linkt onder de titel naar het document (besluit van de redacteur, 2026-12-01).
- Een criterium uit de PvE-tekst eindigt met *(PvE <nr>)* als link naar de bronduiding van het PvE, `bronduidingen/documenten/pve-bijlage-1-2.md`, niet naar die van een issue; een label ervoor is niet nodig (besluiten van de redacteur, 2026-12-01).
- Acceptatiecriteria uit een document worden letterlijk overgenomen, tussen aanhalingstekens, behalve waar het document afwijkt van het Archi-model: dan volgt het criterium het model, zonder aanhalingstekens, en staat de afwijking als todo.

## Swimlane

- Bovenaan een specificatiepagina staat een high-level BPMN-swimlane van het proces, die de volgorde en de verantwoordelijkheden laat zien, geen details: een baan per actor, de taken in volgorde, met het PvE-ID bij elke taak.
- De bron is BPMN 2.0 XML in `specificaties/platen/<functiegebied>-proces.bpmn` (te openen in een BPMN-editor); de pagina toont de SVG die `tools/bpmn_svg.py` daaruit maakt (besluiten van de redacteur, 2026-12-01).

## Beslisronde en wijzigingen

- Na een specificatiepagina volgt een beslisronde (plan, Blok 4).
- In de eerste ronde wordt een besluit direct een acceptatiecriterium, zonder verwijzing (een criterium zonder verwijzing is een besluit van de redacteur), en verdwijnt het conflict of de open vraag; er komt geen log van wat wanneer is besloten: de pagina blijft compact zolang zij geen status heeft.
- Een vraag voor de opsteller van een document staat in `todo.md` en op de pagina alleen als korte open vraag; een vraag voor een ander functiegebied gaat naar `todo.md`, sectie Doorgeschoven.
- Vanaf de volgende review- en bijstelronde krijgt elke wijziging een regel in de sectie *Wijzigingen* onderaan de pagina: datum, eis, wat er veranderde en waarom (besluiten van de redacteur, 2026-12-01).

## Issues die geen specificatie bepalen

Issues die geen specificatie bepalen (*twijfel*, *niet-goedgekeurd* en de niet-vastgestelde voorstellen uit *goedgekeurde* issues) zijn geen onderdeel van de specificaties: ze staan per functiegebied in `achtergrond/issues.md`, dat ook uitlegt hoe issues als achtergrond worden gebruikt (besluit van de redacteur, 2026-12-01).
