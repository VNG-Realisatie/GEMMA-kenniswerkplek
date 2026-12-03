# Handoff

Overdracht (2026-12-03, blok 3 van het informatiemodel klaar). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); de plannen zijn [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md) en [plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Blok 3 (beslisronde) is verwerkt: de besluiten staan in het plan, sectie *Blok 3: beslisronde*, en in `informatiemodel/*.yaml`, [Informatiemodel](specificaties/informatiemodel.md), [Toegangsbeveiliging 78](specificaties/toegangsbeveiliging.md#78-collegas-toegang-geven), [Aanbod 5](specificaties/aanbod.md#5-licentievorm) en [todo.md](todo.md). Elke waardenlijst heeft een veld `beheer` (vast, functioneel beheerder, GEMMA), gecontroleerd door `tools/informatiemodel.py`.
- Nog open in het model: het telefoonnummer van een organisatie, de beginwaarden van Prijsmodel en de bevestiging van BIV-niveau (vragen aan de product owner in [todo.md](todo.md)); Programma (wens 28).
- Ongewijzigd open: de overige vragen aan de product owner in [todo.md](todo.md), de steekproef uit het eerste plan, en *wat een grote view is* in [#160](bronduidingen/issues/160.md).

## Volgende klus

1. Blok 4 van [het plan voor het informatiemodel](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md): de toets. Elk gegeven in een acceptatiecriterium, in de API's 104–107 en in de AMEFF-export heeft een tegenhanger met dezelfde naam in het model; leg de verschillen gegroepeerd voor, met een voorstel.
2. De redacteur, los daarvan: de vragen aan de product owner voorleggen.

## Modeladvies

Blok 4 is hoog (oordelen over de samenhang van model en eisen): kies een sterker model of een hogere redeneerinspanning. Nieuwe Sessie verstandig, startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md; voer blok 4 uit en leg de verschillen gegroepeerd voor met een voorstel."
