# softwarecatalogus-wiki (knowledge-base)

Deze wiki valt onder de repository-Rules in `../../AGENTS.md`. Als die niet al in de Context staan: lees dat bestand voordat je iets wijzigt. Het lopende werk staat in [plannen/2026-11-25-specificaties-uit-github.md](plannen/2026-11-25-specificaties-uit-github.md), de overdracht in [handoff.md](handoff.md).

## Domein

- De vernieuwing van de Softwarecatalogus van VNG. De wiki leidt uit de GitHub-omgeving `VNG-Realisatie/Softwarecatalogus` de aantoonbaar goedgekeurde specificaties af, om het programma van eisen (PvE, Bijlage 1.2 van de aanbesteding) te actualiseren en aan te vullen.
- Doelgroep: de opdrachtgever en de inkopers van de vernieuwing. Een specificatie moet zonder de GitHub-discussie te begrijpen en objectief toetsbaar zijn.
- Taal: Nederlands; namen uit het PvE (rollen, functionaliteitgroepen) letterlijk.

## Bronnen

- **In de wiki** — Op verzoek van de redacteur staan de bronnen in deze wiki, niet in de gedeelde `sources/`: ze zijn alleen voor deze wiki. Laag 1 is een momentopname `bronnen/github/<datum>/`, gemaakt met `tools/ophalen.py`: het PvE (xlsx met Markdown-omzetting), de geselecteerde issues met hun projectvelden en de gekoppelde PR's (`manifest.json` zegt welke commit en wat er is opgehaald). Een momentopname wordt nooit gewijzigd; een nieuwe stand is een nieuwe datummap. `llmwiki source add` en `sources/index/` worden niet gebruikt; pagina's hebben daarom geen `bronnen:`-veld.
- **Keten** — Specificatie → bronduiding (`bronduidingen/issues/<nr>.md`) → bestand in de momentopname → GitHub-URL. Een verwijzing op een specificatiepagina is altijd een relatieve link naar een bronduiding.
- **Selectie** — De issues met een PvE-nummer (veld `PvE`) in project 17 *Realisatie softwarecatalogus*, Eis en Wens, plus hun sub-issues (besluit van de redacteur, 2026-11-26). Het veld `PvE` koppelt een issue aan een eis. Een ander issue komt alleen in beeld als een geselecteerd issue ernaar verwijst, en dan als context, niet als zelfstandige bron.
- **Repository-inhoud** — Veel inhoud van de repository (docs, website) is achterhaald en wordt genegeerd. Alleen bestanden die de redacteur aanwijst, worden opgehaald (`tools/ophalen.py` uitbreiden) en gebruikt.

## Goedkeuring

Een label of een gesloten issue bewijst geen goedkeuring. Per issue één categorie, met citaten als onderbouwing:

- **goedgekeurd** — een expliciet besluit of akkoord van een besluitnemer in een reactie; of de projectstatus `Accepted` of een realisatie (gemergde PR, of gesloten als *completed*), telkens bevestigd door een reactie of een PR en zonder latere tegenspraak. `Accepted` alleen is een sterk signaal, geen bewijs (besluit van de redacteur, 2026-11-26).
- **twijfel** — signalen spreken elkaar tegen, er is geen besluitnemer aan te wijzen, `Accepted` zonder bevestiging, of het issue is gesloten zonder PR en zonder besluit.
- **niet-goedgekeurd** — een vraag, een discussie of een voorstel zonder besluit; `wontfix`, `duplicate`, `invalid`, *not planned*, `Buiten scope oplevering`.
- **geen-specificatie** — een bug, een testverslag of een interne taak zonder nieuwe of gewijzigde eis. Legt zo'n issue gedrag vast, dan mag het een bron zijn voor een acceptatiecriterium.

Wie besluitnemer is, wordt vastgesteld met de redacteur (plan, blok 2) en hier vastgelegd. Tot die tijd: geen issue op *goedgekeurd* op grond van een besluitnemer.

## Specificaties

Per functiegebied één pagina `specificaties/<functiegebied>.md`, ingedeeld naar de functionaliteitgroepen van het PvE. Elke specificatie heeft: ID (het PvE-ID; een nieuwe eis, bijvoorbeeld uit een sub-issue, krijgt een ID gemarkeerd als *nieuw*), titel, omschrijving, type (functioneel of niet-functioneel, met subtype), prioriteit (Eis of Wens, uit het PvE), herkomst (*bestaand*: zoals in het PvE; *gewijzigd*; *aanvullend*), onderbouwing van de goedkeuring, bronnen (links naar bronduidingen) en acceptatiecriteria. Elk criterium is **[bron]**, met een link naar de bronduiding met het citaat, of **[afgeleid]**, met de redenering. Verzin geen functionaliteit en geen besluiten: wat niet in een bron staat, komt in een open vraag. Daarnaast komen er `specificaties/twijfelgevallen.md` en `specificaties/niet-goedgekeurd.md`.

## Standaard Workflow

Er is nog geen skill. Werk volgens het plan, met skill `wiki-kennis-ingest` als basis. Een pagina wordt gecontroleerd met `uv run python -m llmwiki validate --schema page <bestand>`. De redacteur beoordeelt via `git diff`.
