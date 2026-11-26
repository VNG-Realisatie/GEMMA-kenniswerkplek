# softwarecatalogus-wiki (knowledge-base)

Deze wiki valt onder de repository-Rules in `../../AGENTS.md`. Als die niet al in de Context staan: lees dat bestand voordat je iets wijzigt. Het lopende werk staat in [plannen/2026-11-25-specificaties-uit-github.md](plannen/2026-11-25-specificaties-uit-github.md), de overdracht in [handoff.md](handoff.md).

## Domein

- De vernieuwing van de Softwarecatalogus van VNG. De wiki leidt uit de GitHub-omgeving `VNG-Realisatie/Softwarecatalogus` de aantoonbaar goedgekeurde specificaties af, om het programma van eisen (PvE, Bijlage 1.2 van de aanbesteding) te actualiseren en aan te vullen.
- Doelgroep: de opdrachtgever en de inkopers van de vernieuwing. Een specificatie moet zonder de GitHub-discussie te begrijpen en objectief toetsbaar zijn.
- Taal: Nederlands; namen uit het PvE (rollen, functionaliteitgroepen) letterlijk.

## Bronnen

- **In de wiki** — Op verzoek van de redacteur staan de bronnen in deze wiki, niet in de gedeelde `sources/`: ze zijn alleen voor deze wiki. Laag 1 is een momentopname `bronnen/github/<datum>/`, gemaakt met `tools/ophalen.py`: het PvE (xlsx met Markdown-omzetting), de geselecteerde issues met hun projectvelden en statusgeschiedenis (wie welke status zette) en de gekoppelde PR's (`manifest.json` zegt welke commit en wat er is opgehaald). Een momentopname wordt nooit gewijzigd; een nieuwe stand is een nieuwe datummap. `llmwiki source add` en `sources/index/` worden niet gebruikt; pagina's hebben daarom geen `bronnen:`-veld.
- **Keten** — Specificatie → bronduiding (`bronduidingen/issues/<nr>.md`) → bestand in de momentopname → GitHub-URL. Een verwijzing op een specificatiepagina is altijd een relatieve link naar een bronduiding.
- **Selectie** — De issues met een PvE-nummer (veld `PvE`) in project 17 *Realisatie softwarecatalogus*, Eis en Wens, plus hun sub-issues (besluit van de redacteur, 2026-11-26). Het veld `PvE` koppelt een issue aan een eis. Een ander issue komt alleen in beeld als een geselecteerd issue ernaar verwijst, en dan als context, niet als zelfstandige bron.
- **Repository-inhoud** — Veel inhoud van de repository (docs, website) is achterhaald en wordt genegeerd. Alleen bestanden die de redacteur aanwijst, worden opgehaald (`tools/ophalen.py` uitbreiden) en gebruikt.

## Goedkeuring

Besluiten van de redacteur, 2026-11-26; de proef staat in het plan, sectie Blok 2.

**Scope** — Alleen de inhoud telt: functionele en niet-functionele eisen, uitwerkingen van PvE-eisen, toegevoegde eisen en acceptatiecriteria. Wat over de realisatie gaat, valt buiten scope: bugs, testbevindingen (ook als ze verwacht gedrag beschrijven), deploys, testomgevingen, technische keuzes van de leverancier en ontwikkelaarsverhalen. De gerealiseerde software wordt niet hergebruikt; de herstart realiseert opnieuw, op een andere stack.

**Besluitnemers** — `Makkmetp` (Peter Makkes) en `markbacker` (Mark Backer), VNG Realisatie. Geen besluitnemer: de leverancier Conduction (`rubenvdlinde`, `remko48`, `WilcoLouwerse`, `Rem-Dam`, `SudoThijn`, `rjzondervan`), `matthiasoliveiro`, `jderuig1968` en de automatisering (`github-project-automation`, `github-actions`). Een besluit dat een ander meldt ("besloten", "afgesproken", "zoals besproken"), telt alleen als een besluitnemer het bevestigt.

**Signalen** (`tools/signalen.py`) — Een label, een projectstatus of een gesloten issue bewijst geen goedkeuring. `Accepted` is alleen een signaal als een besluitnemer de status zette, en ook dan geen bewijs zonder een reactie van een besluitnemer over de inhoud. Zette de leverancier of de automatisering de status (de automatisering doet dat bij elk gesloten issue), dan zegt hij niets. Volgens een afspraak tussen VNG en Conduction ([#110](bronnen/github/2026-11-26/issues/110.md), reactie 5) test Conduction zelf de *Als ontwikkelaar*-verhalen en sub-issues; dat is realisatie.

Per issue één categorie, met citaten als onderbouwing:

- **goedgekeurd** — een besluitnemer stelt in een reactie of in een issue dat hij schreef de inhoud vast: een besluit, een akkoord of een uitwerking van de gewenste werking, zonder latere tegenspraak van een besluitnemer. De specificatie neemt alleen over wat de besluitnemer vaststelde; andere voorstellen uit hetzelfde issue gaan naar de twijfelgevallen.
- **vervallen** — een besluitnemer besluit dat de eis niet nodig is of opgaat in een ander issue. De specificatiepagina noemt de eis als vervallen, met het besluit als bron.
- **twijfel** — er is inhoud (een uitwerking, een voorbeeld, een voorstel), maar de besluitnemer stelde die niet vast, of signalen spreken elkaar tegen.
- **niet-goedgekeurd** — een vraag, een discussie of een voorstel zonder besluit van een besluitnemer; `wontfix`, `duplicate`, `invalid`, *not planned*, `Buiten scope oplevering`.
- **geen-specificatie** — het issue gaat alleen over de realisatie (zie Scope) en voegt niets toe aan de eis.

Een PvE-eis waarvan het issue niet *goedgekeurd* of *vervallen* is, blijft als *bestaand* op de specificatiepagina, met de tekst uit het PvE: het PvE is een vastgesteld aanbestedingsdocument.

## Specificaties

Per functiegebied één pagina `specificaties/<functiegebied>.md`, ingedeeld naar de functionaliteitgroepen van het PvE. Elke specificatie heeft: ID (het PvE-ID; een nieuwe eis, bijvoorbeeld uit een sub-issue, krijgt een ID gemarkeerd als *nieuw*), titel, omschrijving, type (functioneel of niet-functioneel, met subtype), prioriteit (Eis of Wens, uit het PvE), herkomst (*bestaand*: zoals in het PvE; *gewijzigd*; *aanvullend*; *vervallen*), onderbouwing van de goedkeuring, bronnen (links naar bronduidingen) en acceptatiecriteria. Elk criterium is **[bron]**, met een link naar de bronduiding met het citaat, of **[afgeleid]**, met de redenering. Verzin geen functionaliteit en geen besluiten: wat niet in een bron staat, komt in een open vraag. Daarnaast komen er `specificaties/twijfelgevallen.md` en `specificaties/niet-goedgekeurd.md`.

## Standaard Workflow

Er is nog geen skill. Werk volgens het plan, met skill `wiki-kennis-ingest` als basis. Een pagina wordt gecontroleerd met `uv run python -m llmwiki validate --schema page <bestand>`. De redacteur beoordeelt via `git diff`.
