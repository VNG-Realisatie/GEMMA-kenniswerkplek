# softwarecatalogus-wiki (knowledge-base)

Deze wiki valt onder de repository-Rules in `../../AGENTS.md`. Als die niet al in de Context staan: lees dat bestand voordat je iets wijzigt. Het lopende werk staat in [plannen/2026-11-25-specificaties-uit-github.md](plannen/2026-11-25-specificaties-uit-github.md), de overdracht in [handoff.md](handoff.md).

## Domein

- De vernieuwing van de Softwarecatalogus van VNG. De wiki leidt uit de GitHub-omgeving `VNG-Realisatie/Softwarecatalogus` de aantoonbaar goedgekeurde specificaties af, om het programma van eisen (PvE, Bijlage 1.2 van de aanbesteding) te actualiseren en aan te vullen.
- Doelgroep: de opdrachtgever en de inkopers van de vernieuwing. Een specificatie moet zonder de GitHub-discussie te begrijpen en objectief toetsbaar zijn.
- Taal: Nederlands; namen uit het PvE en de documentatie (rollen, functionaliteitgroepen) letterlijk.

## Bronnen

- **In de wiki** — Op verzoek van de redacteur staan de bronnen in deze wiki, niet in de gedeelde `sources/`: ze zijn alleen voor deze wiki. Laag 1 is een momentopname `bronnen/github/<datum>/`, gemaakt met `tools/ophalen.py`: de docs van de branch `documentation`, het PvE (xlsx met Markdown-omzetting) en de issues met het label `PvE eis` met hun gekoppelde PR's (`manifest.json` zegt welke commit en wat er is opgehaald). Een momentopname wordt nooit gewijzigd; een nieuwe stand is een nieuwe datummap. `llmwiki source add` en `sources/index/` worden niet gebruikt; pagina's hebben daarom geen `bronnen:`-veld.
- **Keten** — Specificatie → bronduiding (`bronduidingen/issues/<nr>.md`, `bronduidingen/docs/<naam>.md`) → bestand in de momentopname → GitHub-URL. Een verwijzing op een specificatiepagina is altijd een relatieve link naar een bronduiding.
- **Selectie** — Alleen issues met het label `PvE eis` (besluit van de redacteur, 2026-11-26). Een ander issue komt alleen in beeld als een geselecteerd issue ernaar verwijst, en dan als context, niet als zelfstandige bron.

## Goedkeuring

Een label of een gesloten issue bewijst geen goedkeuring. Per issue één categorie, met citaten als onderbouwing:

- **goedgekeurd** — een expliciet besluit of akkoord van een besluitnemer in een reactie; of een realisatie (gemergde PR, of gesloten als *completed* met bevestiging) zonder latere tegenspraak; of de functionaliteit is vastgelegd in de documentatie.
- **twijfel** — signalen spreken elkaar tegen, er is geen besluitnemer aan te wijzen, of het issue is gesloten zonder PR en zonder besluit.
- **niet-goedgekeurd** — een vraag, een discussie of een voorstel zonder besluit; `wontfix`, `duplicate`, `invalid`, *not planned*, `Buiten scope oplevering`.
- **geen-specificatie** — een bug, een testverslag of een interne taak zonder nieuwe of gewijzigde eis. Legt zo'n issue gedrag vast, dan mag het een bron zijn voor een acceptatiecriterium.

Wie besluitnemer is, wordt vastgesteld met de redacteur (plan, blok 2) en hier vastgelegd. Tot die tijd: geen issue op *goedgekeurd* op grond van een besluitnemer.

## Specificaties

Per functiegebied één pagina `specificaties/<functiegebied>.md`, ingedeeld naar de functionaliteitgroepen van het PvE. Elke specificatie heeft: ID (het PvE-ID; een nieuwe eis krijgt een ID gemarkeerd als *nieuw*), titel, omschrijving, type (functioneel of niet-functioneel, met subtype), herkomst (*bestaand*, *gewijzigd* of *aanvullend*), onderbouwing van de goedkeuring, bronnen (links naar bronduidingen) en acceptatiecriteria. Elk criterium is **[bron]**, met een link naar de bronduiding met het citaat, of **[afgeleid]**, met de redenering. Verzin geen functionaliteit en geen besluiten: wat niet in een bron staat, komt in een open vraag. Daarnaast komen er `specificaties/twijfelgevallen.md` en `specificaties/niet-goedgekeurd.md`.

## Standaard Workflow

Er is nog geen skill. Werk volgens het plan, met skill `wiki-kennis-ingest` als basis. Een pagina wordt gecontroleerd met `uv run python -m llmwiki validate --schema page <bestand>`. De redacteur beoordeelt via `git diff`.
