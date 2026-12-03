# Handoff

Overdracht (2026-12-03, #160 opgehaald als context). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- De documenten *Registratie van organisaties 0.1* en *Gebruikers en autorisatie 2026-11-26* hebben de status *vervangen*: de specificaties [Organisatie](specificaties/organisatie.md) en [Toegangsbeveiliging](specificaties/toegangsbeveiliging.md) nemen hun plaats in (besluit van de redacteur, 2026-12-03).
- `tools/ophalen.py` haalt contextissues op (`CONTEXT_ISSUES`, nu #160) en noemt de vorige momentopname in het manifest. De GitHub-momentopname 2026-12-03 is de nieuwe stand: de 128 issues en het PvE zijn ongewijzigd ten opzichte van 2026-11-26, #160 komt erbij. Alle bronduidingen linken naar de nieuwe map.
- Bronduiding [#160](bronduidingen/issues/160.md): goedgekeurd voor de melding bij grote views (r11, r12), nu een criterium in [Referentiearchitectuur 77](specificaties/referentiearchitectuur.md#77-pakketoverzichten-plotten-op-een-view). De norm van r14 (gemiddeld 3 seconden per stap, 11 seconden in totaal) is niet vastgesteld en ruimer dan het besluit van 3 seconden in 77. De toets staat in 77 als open vraag *Meting van de laadtijd*, met een voorstel.
- Controles: dekking 0 fouten (de vier bekende meldingen), `llmwiki lint` groen, `llmwiki validate --schema page` foutloos op de gewijzigde pagina's, tests van de wiki groen.

## Volgende klus

1. De redacteur: de open vraag *Meting van de laadtijd* in 77 beslissen (zichtbaar of bedienbaar, testgeval, browser, hardware).
2. De redacteur: de vragen aan de product owner in [todo.md](todo.md) voorleggen (Organisatie, Aanbod, Gebruik, Beheren content en configuratie, Toegangsbeveiliging, Data-migratie); de antwoorden gaan in de specificaties.
3. De redacteur: de steekproef uit het plan (10 goedgekeurde specificaties en 10 twijfelgevallen tegen GitHub).
4. Zonder antwoorden mogelijk: de bijlage met omzettingstabellen voor Data-migratie ([todo.md](todo.md), *Data-migratie: bijlage met omzettingstabellen*).

## Modeladvies

Een besluit van de redacteur verwerken, en antwoorden van de product owner, is hoog. De bijlage voor Data-migratie is eerst middel (Bijlage 1.1 en de SQL van de privérepository lezen en waarden vastleggen) en daarna hoog (de omzetting per gegeven en per waarde). Een nieuwe Sessie is verstandig, met deze startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md en handoff.md; #160 is als context opgehaald; voer stap 4 van de handoff uit (bijlage met omzettingstabellen voor Data-migratie), of verwerk eerst mijn besluit over de meting van de laadtijd in 77."
