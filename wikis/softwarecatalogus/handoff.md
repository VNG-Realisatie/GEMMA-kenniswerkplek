# Handoff

Overdracht (2026-12-03, Archi-model aangepast en als momentopname 2026-12-03 verwerkt). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Het Archi-model is met [tools/archi/archi-model-aanpassen.ajs](tools/archi/archi-model-aanpassen.ajs) aangepast en in Archi afgerond (lokale coArchi-commit 7a97b49b, nog niet gepusht). Nieuwe momentopname: [bronnen/modellen/softwarecatalogus-archi-2026-12-03/](bronnen/modellen/softwarecatalogus-archi-2026-12-03/); de vergelijking met 2026-11-26 klopt met de besluiten. De bronduiding ging over naar [softwarecatalogus-archi-2026-12-03](bronduidingen/modellen/softwarecatalogus-archi-2026-12-03.md); alle links wijzen ernaar.
- Termen (besluiten van de redacteur, 2026-12-03): teksten over het informatiemodel zeggen *softwarepakket* (entiteit *Software*); de bronduidingen van issues en documenten gebruiken de namen van het model (software, softwareversie, Document), behalve in letterlijke weergaven van een bron. Specificaties buiten het informatiemodel houden *pakket* (PvE-term).
- Informatiemodel, Begrippen en de rijen *Informatiemodel* in de specificaties volgen de nieuwe stand: *Andere termen* noemt de oude namen als "Archi-model tot 2026-12-03", uitzonderingen die het model nu dekt zijn weg. Todo *Archi-model aanpassen*: verwerkte punten afgevinkt; open zijn *Eisen 104–107* (de view met de scheiding van datalaag en serviceslaag), *Documentatie van Gebruik van Dienst* ("pakket" wordt "softwarepakket"), *Stand vaststellen bij de gunning* en *Programma*.
- Het script niet opnieuw draaien: het zet GEMMA-domein terug onder het informatiedomein, waar de redacteur het onder Referentiearchitectuur hing.
- `tools/dekking.py` vraagt geen bronduiding bij een opgevolgde bronmap (veld `vorige` in het manifest, [docs/bronnen.md](docs/bronnen.md)). Controles: dekking 0 fouten (de vier bekende meldingen), `llmwiki lint` groen, `llmwiki validate --schema page` foutloos op de gewijzigde pagina's.

## Volgende klus

1. De redacteur, in Archi: de documentatie van Gebruik *van* Dienst aanpassen en de view met de scheiding van datalaag en serviceslaag maken (met de eisen 104–107), dan via coArchi committen en pushen. Dat kan samen met de volgende modelronde; een nieuwe momentopname is pas nodig als er meer verandert.
2. Daarna de overige todo-secties per opsteller (documenten Registratie van organisaties en Gebruikers en autorisatie, vragen aan de product owner) en de steekproef uit het plan.

## Modeladvies

Stap 2 is hoog: antwoorden van de product owner of de opsteller verwerken vraagt afwegen in samenhang. Een nieuwe Sessie is verstandig, met deze handoff als start: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md en handoff.md; het Archi-model staat als momentopname 2026-12-03 in de wiki; werk de volgende todo-sectie af."
