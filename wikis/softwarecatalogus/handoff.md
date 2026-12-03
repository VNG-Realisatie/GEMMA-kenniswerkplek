# Handoff

Overdracht (2026-12-03, blok 1 van het informatiemodel klaar). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); de plannen zijn [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md) en [plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Besluiten van de redacteur (2026-12-03): VNG levert het conceptueel informatiemodel gemeenten (hoe gemeenten het GIV gebruiken: entiteiten, relaties, attributen, waardenlijsten), zonder MIM, datatypes, identificatie of historie; de leverancier zet het om naar het GIV, breidt het GIV uit voor de sector gemeenten en maakt het logische en technische model. Het Archi-model blijft leidend voor entiteiten en relaties; de attributen en waardenlijsten komen in YAML. Verwerkt in [API en informatiemodel 93](specificaties/api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel), [Informatiemodel](specificaties/informatiemodel.md), [Begrippen](specificaties/begrippen.md) (*Conceptueel informatiemodel gemeenten*), [#96](bronduidingen/issues/96.md) en de todo *Stand vaststellen bij de gunning*.
- De grens tussen informatiemodel en eisen staat in [docs/specificaties.md](docs/specificaties.md#informatiemodel).
- Ongewijzigd open: de vragen aan de product owner in [todo.md](todo.md), de steekproef uit het eerste plan, en *wat een grote view is* in [#160](bronduidingen/issues/160.md).

## Volgende klus

1. Blok 2 van [het plan voor het informatiemodel](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md): attributen aanvullen uit de vijf bronnen, met de bron per attribuut; wat geen bron uitwerkt, is *open*. Eerst een voorstel voor de velden van een attribuut (de gegevens die nu als begrip staan, zoals CBS-nummer, worden attributen onder hun entiteit) en voor de tabel op de pagina; de redacteur keurt dat.
2. De redacteur, los daarvan: de vragen aan de product owner voorleggen.

## Blok 1 (klaar, 2026-12-03)

- `informatiemodel/*.yaml` (een bestand per sectie plus `pagina.yaml`) is de bron; `tools/informatiemodel.py` heeft `render`, `dekking` en `skelet`, met tests. De pagina is inhoudelijk gelijk aan de vorige.
- Dekking: 0 fouten; meldingen voor Organisatierol, Programma en Prijsmodel (geen Archi-object). Relaties hebben nog geen Archi-id.
- Een begrip heeft `soort`, `archi` (één id of een lijst), `definitie`, `bron` en `andere_termen` als tekst met links; een waarde heeft `van`.

## Modeladvies

Blok 2 is middel. Nieuwe Sessie verstandig, startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md; voer blok 2 uit en leg eerst het formaat van een attribuut en de tabel voor."
