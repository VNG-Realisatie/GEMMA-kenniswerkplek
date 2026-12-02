# Issues beoordelen

Onderdeel van [AGENTS.md](../AGENTS.md).

Besluiten van de redacteur, 2026-11-26; de proef staat in het plan, sectie Blok 2. De categorie zegt hoe sterk een issue als historische bron is.

**Scope** — Alleen de inhoud telt: functionele en niet-functionele eisen, uitwerkingen van PvE-eisen, toegevoegde eisen en acceptatiecriteria. Wat over de realisatie gaat, valt buiten scope: bugs, testbevindingen, deploys, testomgevingen, technische keuzes van de leverancier en ontwikkelaarsverhalen. De gerealiseerde software wordt niet hergebruikt; de herstart realiseert opnieuw, op een andere stack.

**Besluitnemers** — `Makkmetp` (Peter Makkes) en `markbacker` (Mark Backer), VNG Realisatie. Geen besluitnemer: de leverancier Conduction (`rubenvdlinde`, `remko48`, `WilcoLouwerse`, `Rem-Dam`, `SudoThijn`, `rjzondervan`), `matthiasoliveiro`, `jderuig1968` en de automatisering (`github-project-automation`, `github-actions`). Een besluit dat een ander meldt ("besloten", "afgesproken", "zoals besproken"), telt alleen als een besluitnemer het bevestigt.

**Signalen** (`tools/signalen.py`) — Een label, een projectstatus of een gesloten issue bewijst geen goedkeuring. `Accepted` is alleen een signaal als een besluitnemer de status zette, en ook dan geen bewijs zonder een reactie van een besluitnemer over de inhoud. Zette de leverancier of de automatisering de status (de automatisering doet dat bij elk gesloten issue), dan zegt hij niets. Volgens een afspraak tussen VNG en Conduction ([#110](../bronnen/github/2026-11-26/issues/110.md), reactie 5) test Conduction zelf de *Als ontwikkelaar*-verhalen en sub-issues; dat is realisatie.

Per issue één categorie, met citaten als onderbouwing:

- **goedgekeurd** — een besluitnemer stelt in een reactie of in een issue dat hij schreef de inhoud vast: een besluit, een akkoord of een uitwerking van de gewenste werking, zonder latere tegenspraak van een besluitnemer. De specificatie neemt over wat de besluitnemer vaststelde, voor zover een document het niet anders regelt; andere voorstellen uit hetzelfde issue staan in `achtergrond/issues.md`. Een besluitnemer die de gewenste werking stellig beschrijft, ook zonder het woord besluit of akkoord, stelt de inhoud vast; een voorzichtige formulering ("het lijkt me", "zal wel") is *twijfel*, en een opmerking bij een test telt alleen voor zover zij zegt hoe het moet werken, niet wat er gebeurt (besluit van de redacteur, 2026-12-01).
- **vervallen** — een besluitnemer besluit dat de eis niet nodig is of opgaat in een ander issue. De specificatiepagina noemt de eis als vervallen, met het besluit als bron.
- **twijfel** — er is inhoud (een uitwerking, een voorbeeld, een voorstel), maar de besluitnemer stelde die niet vast, of signalen spreken elkaar tegen.
- **niet-goedgekeurd** — een vraag, een discussie of een voorstel zonder besluit van een besluitnemer; `wontfix`, `duplicate`, `invalid`, *not planned*, `Buiten scope oplevering`.
- **geen-specificatie** — het issue gaat alleen over de realisatie (zie Scope) en voegt niets toe aan de eis.

Een PvE-eis die geen document uitwerkt en waarvan het issue niet *goedgekeurd* of *vervallen* is, blijft als *bestaand* op de specificatiepagina, met de tekst uit het PvE en status *baseline*.
