# Handoff

Overdracht (2026-12-03, conceptueel informatiemodel gemeenten besloten). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); de plannen zijn [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md) en [plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Besluiten van de redacteur (2026-12-03): VNG levert het conceptueel informatiemodel gemeenten (hoe gemeenten het GIV gebruiken: entiteiten, relaties, attributen, waardenlijsten), zonder MIM, datatypes, identificatie of historie; de leverancier zet het om naar het GIV, breidt het GIV uit voor de sector gemeenten en maakt het logische en technische model. Het Archi-model blijft leidend voor entiteiten en relaties; de attributen en waardenlijsten komen in YAML. Verwerkt in [API en informatiemodel 93](specificaties/api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel), [Informatiemodel](specificaties/informatiemodel.md), [Begrippen](specificaties/begrippen.md) (*Conceptueel informatiemodel gemeenten*), [#96](bronduidingen/issues/96.md) en de todo *Stand vaststellen bij de gunning*.
- De grens tussen informatiemodel en eisen staat in [docs/specificaties.md](docs/specificaties.md#informatiemodel).
- Ongewijzigd open: de vragen aan de product owner in [todo.md](todo.md), de steekproef uit het eerste plan, en *wat een grote view is* in [#160](bronduidingen/issues/160.md).

## Volgende klus

1. Blok 1 van [het plan voor het informatiemodel](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md): YAML-formaat, `tools/informatiemodel.py` (skelet, renderen, dekking), de huidige inhoud zonder verlies overzetten. De redacteur keurt het formaat en de gerenderde pagina.
2. De redacteur, los daarvan: de vragen aan de product owner voorleggen; de antwoorden gaan in de specificaties (en de verplichte gegevens in blok 3).

## Modeladvies

Blok 1 is middel (formaat en script, nauwkeurig overzetten). Een nieuwe Sessie is verstandig, met deze startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md; voer blok 1 uit en leg het YAML-formaat voor voordat je de inhoud overzet."
