# softwarecatalogus-wiki (knowledge-base)

Deze wiki valt onder de repository-Rules in `../../AGENTS.md`. Als die niet al in de Context staan: lees dat bestand voordat je iets wijzigt. Het lopende werk staat in [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md), de overdracht in [handoff.md](handoff.md).

## Domein

- De vernieuwing van de Softwarecatalogus van VNG. De wiki werkt het programma van eisen (PvE, Bijlage 1.2 van de aanbesteding) uit tot een volledige, bouwbare set requirements, op basis van bronnen die de redacteur verzamelt: uitwerkingen, aanvullingen en de GitHub-omgeving `VNG-Realisatie/Softwarecatalogus`. Er volgen meer bronnen (besluit van de redacteur, 2026-12-01).
- De wiki maakt zichtbaar waar bronnen elkaar tegenspreken en wat nog ontbreekt.
- Doelgroep: de opdrachtgever, de inkopers en de bouwers van de vernieuwing. Een specificatie moet zonder de bronnen te begrijpen en objectief toetsbaar zijn.
- Taal: Nederlands; namen uit het PvE (rollen, functionaliteitgroepen) letterlijk.

## Bronnen

- **In de wiki** — Op verzoek van de redacteur staan de bronnen in deze wiki, niet in de gedeelde `sources/`: ze zijn alleen voor deze wiki. `llmwiki source add` en `sources/index/` worden niet gebruikt; pagina's hebben daarom geen `bronnen:`-veld. Een momentopname wordt nooit gewijzigd; een nieuwe stand is een nieuwe map.
- **Documenten** — Een uitwerkingsdocument staat in `bronnen/documenten/<naam>-<versie>/`: het bestand zoals de redacteur het aanlevert (Markdown-export van een Word-document) en een `manifest.json` met titel, versie, status (zie Bronnen wegen), opstellers, vindplaats, datum van ontvangst en de PvE-ID's die het document noemt. Een nieuwe versie is een nieuwe map; de bronduidingen gaan dan over naar de nieuwe versie.
- **GEMMA-model** — Het GEMMA-architectuurmodel uit de gedeelde bronnen (`sources/modellen/`, de nieuwste release; nu `2026-vng-gemma-2026-10-02`) is de referentie voor referentiecomponenten, standaarden en standaardversies (besluit van de redacteur, 2026-12-01). De bronduiding staat in `bronduidingen/modellen/<bron-id>.md`, met een `bronnen:`-veld en de bronregel van `llmwiki source bronregel --schrijf`; een vindplaats is een eigenschap of type in de omzetting (json). Andere gedeelde bronnen alleen op aanwijzing van de redacteur.
- **GIV** — Het Gemeenschappelijk Informatiemodel voor Voorzieningen (CIM SWC 0.99 van de Alliantie, vaststellingspakket van 2022-10-11) staat in de gedeelde bronnen, omdat het niet alleen voor gemeenten geldt: het model als MIM-serialisatie (`sources/modellen/2022-alliantie-giv-cim-swc-0-99-mim`, de bron voor objecttypen, attributen en relaties), de leesbare ReSpec-publicatie (`sources/raw/2022-alliantie-giv-cim-swc-0-99`, ook voor de relatieklassen die de MIM-export mist) en het Overzicht bronnen (`sources/modellen/2022-alliantie-giv-cim-swc-0-99-overzicht-bronnen`). Eén bronduiding voor de drie: `bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md`.
- **Archi-model Softwarecatalogus** — Momentopname in `bronnen/modellen/softwarecatalogus-archi-<datum>/`: het `.archimate`-bestand zoals de redacteur het aanwijst, een omzetting naar JSON met `llmwiki.modellen.archimate` (op `model.xml` uit het archief) en een `manifest.json`. Een nieuwe stand is een nieuwe datummap. Bronduiding in `bronduidingen/modellen/softwarecatalogus-archi-<datum>.md`.
- **GitHub** — Een momentopname `bronnen/github/<datum>/`, gemaakt met `tools/ophalen.py`: het PvE (xlsx met Markdown-omzetting), de geselecteerde issues met hun projectvelden en statusgeschiedenis (wie welke status zette) en de gekoppelde PR's (`manifest.json` zegt welke commit en wat er is opgehaald).
- **Keten** — Specificatie → bronduiding (`bronduidingen/issues/<nr>.md` of `bronduidingen/documenten/<naam>-<versie>.md`, `bronduidingen/modellen/<bron-id>.md`) → bestand in de momentopname of in `sources/modellen/` → vindplaats (GitHub- of SharePoint-URL). Een verwijzing op een specificatiepagina is altijd een relatieve link naar een bronduiding.
- **Selectie** — De issues met een PvE-nummer (veld `PvE`) in project 17 *Realisatie softwarecatalogus*, Eis en Wens, plus hun sub-issues (besluit van de redacteur, 2026-11-26). Het veld `PvE` koppelt een issue aan een eis. Een ander issue komt alleen in beeld als een geselecteerd issue ernaar verwijst, en dan als context, niet als zelfstandige bron.
- **Repository-inhoud** — Veel inhoud van de repository (docs, website) is achterhaald en wordt genegeerd. Alleen bestanden die de redacteur aanwijst, worden opgehaald (`tools/ophalen.py` uitbreiden) en gebruikt.

## Bronduiding

Inhoud eerst, status daarna (besluit van de redacteur, 2026-12-01). Een bronduiding van een document of een issue heeft deze secties, in deze volgorde:

1. **Kern** — wat de bron betekent voor de requirements, in een paar zinnen.
2. **Inhoud** — per PvE-eis of onderwerp de eisen die uit de bron volgen, concreet en toetsbaar, met de vindplaats (sectie of reactienummer) en waar nodig een citaat; per onderwerp de herkomst (*gewijzigd*, *aanvullend*, *vervallen*).
3. **Inzichten** — wat de bron toevoegt aan het begrip: begrippen, onderscheidingen, keuzes en hun reden, en wat dat betekent voor de bouw (gemarkeerd als *afgeleid*).
4. **Conflicten** — per conflict wat elke bron zegt, het gevolg en een voorstel.
5. **Ontbrekend en verbeteringen** — wat de bron openlaat of tegenstrijdig zegt, met een voorstel om de bron of de eisen te verbeteren.
6. **Verantwoording** — status van de bron, bij een issue de categorie en de signalen, de rangorde, en wat niet is overgenomen en waarom.

Een voorstel is het oordeel van de AI, geen besluit: het blijft een open vraag tot de redacteur beslist.

Alleen inhoud (2026-12-01): geen namen van personen of accounts, alleen het reactienummer; een besluit heet *besluit*, zonder naam van de besluitnemer. De realisatie van toen (testbevindingen, fouten in software of gegevens, de werking van de opgeleverde software, technische keuzes en planning) komt niet in een bronduiding; de Verantwoording zegt alleen dat die reacties niet zijn overgenomen.

## Bronnen wegen

Besluiten van de redacteur, 2026-12-01. Elke bron heeft een status; de status zegt hoe de bron telt.

| Bron | Status | Hoe hij telt |
|---|---|---|
| PvE | **baseline** | Vastgesteld aanbestedingsdocument; wijzigt nooit, maar is niet volledig. Elke specificatie gaat ervan uit, en de PvE-tekst blijft zichtbaar, ook als een andere bron hem wijzigt of aanvult. |
| Uitwerkingsdocument van product owner en architect | **concept** (later **vastgesteld**) | Voortschrijdend inzicht bovenop het PvE. Wordt volledig overgenomen, maar kan nog wijzigen. De nieuwste versie geldt. |
| GIV (CIM SWC) | **baseline** | Gemeenschappelijk informatiemodel van de Alliantie voor alle sectoren; begrippen en gegevens die de catalogus minstens moet kennen. Conceptueel, niet volledig en niet bouwbaar. |
| Archi-model Softwarecatalogus | **leidend** (concept) | Informatiemodel met de gemeentelijke blik bovenop het GIV. Leidend voor begrippen, objecten, gegevens en waardenlijsten (besluit van de redacteur, 2026-12-01): een specificatie volgt het model, ook waar een document afwijkt. Het model kan nog wijzigen. |
| GEMMA-model | **referentie** | Vastgesteld referentiekader voor referentiecomponenten, standaarden en versies; requirements daarover volgen het model. |
| GitHub-issues | **historisch** | Gezichtspunten, ideeën en eerdere besluiten uit het vorige traject. Ze vullen aan waar een document zwijgt, maar gaan niet boven een document. |

**Bewuste afwijking** — Een concept met de gemeentelijke blik (een document of het Archi-model) mag bewust afwijken van het GIV: de baseline geldt voor alle sectoren, gemeenten maken eigen keuzes. Zo'n afwijking is geen conflict; de bronduiding en de specificatie noemen haar *bewuste afwijking van het GIV*, met de reden (voorbeeld: geen KvK-nummer, besluit van de redacteur 2026-12-01). Alleen een afwijking zonder reden is een open vraag.

**Rangorde bij tegenspraak** — Het Archi-model gaat boven een document voor begrippen, objecten, gegevens en waardenlijsten; een document gaat boven een issue; een besluit in een issue (*goedgekeurd*, *vervallen*) gaat boven een ander issue. Een tegenspraak tussen PvE, documenten en modellen komt in de sectie *Conflicten* van de specificatie, met beide bronnen, ook als de rangorde haar oplost. Een issue draagt ideeën aan: krijgt het ongelijk (door de rangorde of een besluit) of wordt het niet overgenomen, dan noemt de specificatie het niet, en bevat het issue verder niets voor die eis, dan verdwijnt het ook uit de bronnen van de eis; de bronduiding en `achtergrond/issues.md` houden het (besluit van de redacteur, 2026-12-01). Een eis die geen bron uitwerkt of een vraag die een bron openlaat, komt in *Open vragen*. Documenten kunnen nog wijzigen: elke afwijking van een document ten opzichte van het Archi-model, en elk begrip dat een document toevoegt en het model mist, is een todo in [todo.md](todo.md), en het conflict in de specificatie verwijst ernaar.

**Status van een specificatie** — *baseline*: alleen het PvE; *voorgesteld*: een concept-document of een issue bepaalt de inhoud; *vastgesteld*: een vastgesteld document bepaalt de inhoud. Deze namen volgen het gangbare gebruik in requirementsbeheer (baseline, proposed, approved).

## Issues beoordelen

Besluiten van de redacteur, 2026-11-26; de proef staat in het plan, sectie Blok 2. De categorie zegt hoe sterk een issue als historische bron is.

**Scope** — Alleen de inhoud telt: functionele en niet-functionele eisen, uitwerkingen van PvE-eisen, toegevoegde eisen en acceptatiecriteria. Wat over de realisatie gaat, valt buiten scope: bugs, testbevindingen, deploys, testomgevingen, technische keuzes van de leverancier en ontwikkelaarsverhalen. De gerealiseerde software wordt niet hergebruikt; de herstart realiseert opnieuw, op een andere stack.

**Besluitnemers** — `Makkmetp` (Peter Makkes) en `markbacker` (Mark Backer), VNG Realisatie. Geen besluitnemer: de leverancier Conduction (`rubenvdlinde`, `remko48`, `WilcoLouwerse`, `Rem-Dam`, `SudoThijn`, `rjzondervan`), `matthiasoliveiro`, `jderuig1968` en de automatisering (`github-project-automation`, `github-actions`). Een besluit dat een ander meldt ("besloten", "afgesproken", "zoals besproken"), telt alleen als een besluitnemer het bevestigt.

**Signalen** (`tools/signalen.py`) — Een label, een projectstatus of een gesloten issue bewijst geen goedkeuring. `Accepted` is alleen een signaal als een besluitnemer de status zette, en ook dan geen bewijs zonder een reactie van een besluitnemer over de inhoud. Zette de leverancier of de automatisering de status (de automatisering doet dat bij elk gesloten issue), dan zegt hij niets. Volgens een afspraak tussen VNG en Conduction ([#110](bronnen/github/2026-11-26/issues/110.md), reactie 5) test Conduction zelf de *Als ontwikkelaar*-verhalen en sub-issues; dat is realisatie.

Per issue één categorie, met citaten als onderbouwing:

- **goedgekeurd** — een besluitnemer stelt in een reactie of in een issue dat hij schreef de inhoud vast: een besluit, een akkoord of een uitwerking van de gewenste werking, zonder latere tegenspraak van een besluitnemer. De specificatie neemt over wat de besluitnemer vaststelde, voor zover een document het niet anders regelt; andere voorstellen uit hetzelfde issue staan in `achtergrond/issues.md`. Een besluitnemer die de gewenste werking stellig beschrijft, ook zonder het woord besluit of akkoord, stelt de inhoud vast; een voorzichtige formulering ("het lijkt me", "zal wel") is *twijfel*, en een opmerking bij een test telt alleen voor zover zij zegt hoe het moet werken, niet wat er gebeurt (besluit van de redacteur, 2026-12-01).
- **vervallen** — een besluitnemer besluit dat de eis niet nodig is of opgaat in een ander issue. De specificatiepagina noemt de eis als vervallen, met het besluit als bron.
- **twijfel** — er is inhoud (een uitwerking, een voorbeeld, een voorstel), maar de besluitnemer stelde die niet vast, of signalen spreken elkaar tegen.
- **niet-goedgekeurd** — een vraag, een discussie of een voorstel zonder besluit van een besluitnemer; `wontfix`, `duplicate`, `invalid`, *not planned*, `Buiten scope oplevering`.
- **geen-specificatie** — het issue gaat alleen over de realisatie (zie Scope) en voegt niets toe aan de eis.

Een PvE-eis die geen document uitwerkt en waarvan het issue niet *goedgekeurd* of *vervallen* is, blijft als *bestaand* op de specificatiepagina, met de tekst uit het PvE en status *baseline*.

## Specificaties

Per functiegebied één pagina `specificaties/<functiegebied>.md`, ingedeeld naar de functionaliteitgroepen van het PvE. Elke specificatie heeft: ID en titel in de kop, een tabel met PvE-nummer en PvE-tekst, omschrijving, informatiemodel, type (functioneel of niet-functioneel, met subtype), prioriteit (Eis of Wens, uit het PvE), herkomst (*bestaand*: zoals in het PvE; *gewijzigd*; *aanvullend*; *vervallen*), status (zie Bronnen wegen) en bronnen (links naar bronduidingen), en daarna acceptatiecriteria, conflicten en open vragen. De eerste rij van de tabel is `PvE <nr>` met de PvE-tekst (baseline); een nieuwe eis krijgt een ID gemarkeerd als *nieuw*. Geen onderbouwing: de verwijzingen in de criteria en de conflicten dragen haar (besluiten van de redacteur, 2026-12-01). Een specificatie bevat geen onderdelen van het informatiemodel (gegevenstabellen, waardenlijsten): de rij *Informatiemodel* noemt de entiteiten die de eis uitvraagt, met een link naar de bronduiding van het Archi-model, en waar relevant de uitzonderingen op het model; een verschil tussen een document en het model dat alleen gegevens betreft, staat in de todo, niet bij Conflicten. Elk criterium eindigt met de verwijzing naar de bronduiding met het citaat, of met *(afgeleid: …)* en de redenering; bij een document staat het citaat letterlijk in het criterium, met de paragraaf, en bevat de bronduiding het niet: zij duidt, en linkt onder de titel naar het document (besluit van de redacteur, 2026-12-01); een criterium uit de PvE-tekst eindigt met *(PvE <nr>)* als link naar de bronduiding van het PvE, `bronduidingen/documenten/pve-bijlage-1-2.md`, niet naar die van een issue (besluit van de redacteur, 2026-12-01); een label ervoor is niet nodig (besluit van de redacteur, 2026-12-01). Verzin geen functionaliteit en geen besluiten: wat niet in een bron staat, komt in een open vraag. Acceptatiecriteria uit een document worden letterlijk overgenomen, tussen aanhalingstekens, behalve waar het document afwijkt van het Archi-model: dan volgt het criterium het model, zonder aanhalingstekens, en staat de afwijking als todo. Voortschrijdend inzicht op een bestaande eis, ook detaillering, wordt onderdeel van die eis. Een eis is alleen nieuw als hij functioneel nieuw is: de bestaande eisen zijn zonder hem te realiseren (besluit van de redacteur, 2026-12-01). Detaillering die meerdere eisen raakt, staat bij één eis; de andere verwijzen ernaar. Een specificatie gebruikt de termen uit `specificaties/begrippen.md`; daar staat per begrip de definitie, de bron en de term die andere bronnen gebruiken (bijvoorbeeld *aanbod-beheerder* in het PvE als rol van een persoon, *aanbieder* als deelname van een organisatie). Bovenaan een specificatiepagina staat een high-level BPMN-swimlane van het proces, die de volgorde en de verantwoordelijkheden laat zien, geen details: een baan per actor, de taken in volgorde, met het PvE-ID bij elke taak. De bron is BPMN 2.0 XML in `specificaties/platen/<functiegebied>-proces.bpmn` (te openen in een BPMN-editor); de pagina toont de SVG die `tools/bpmn_svg.py` daaruit maakt (besluiten van de redacteur, 2026-12-01). Issues die geen specificatie bepalen (*twijfel*, *niet-goedgekeurd* en de niet-vastgestelde voorstellen uit *goedgekeurde* issues) zijn geen onderdeel van de specificaties: ze staan per functiegebied in `achtergrond/issues.md`, dat ook uitlegt hoe issues als achtergrond worden gebruikt (besluit van de redacteur, 2026-12-01).

## Standaard Workflow

Er is nog geen skill. Werk volgens het plan, met skill `wiki-kennis-ingest` als basis. Een pagina wordt gecontroleerd met `uv run python -m llmwiki validate --schema page <bestand>`. De redacteur beoordeelt de pagina's zelf, niet via `git diff` (2026-12-01).
