# Handoff

Overdracht (2026-12-03, blok 2 van het informatiemodel klaar). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); de plannen zijn [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md) en [plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Besluiten van de redacteur (2026-12-03): VNG levert het conceptueel informatiemodel gemeenten (hoe gemeenten het GIV gebruiken: entiteiten, relaties, attributen, waardenlijsten), zonder MIM, datatypes, identificatie of historie; de leverancier zet het om naar het GIV, breidt het GIV uit voor de sector gemeenten en maakt het logische en technische model. Het Archi-model blijft leidend voor entiteiten en relaties; de attributen en waardenlijsten komen in YAML. Verwerkt in [API en informatiemodel 93](specificaties/api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel), [Informatiemodel](specificaties/informatiemodel.md), [Begrippen](specificaties/begrippen.md) (*Conceptueel informatiemodel gemeenten*), [#96](bronduidingen/issues/96.md) en de todo *Stand vaststellen bij de gunning*.
- De grens tussen informatiemodel en eisen staat in [docs/specificaties.md](docs/specificaties.md#informatiemodel).
- Ongewijzigd open: de vragen aan de product owner in [todo.md](todo.md), de steekproef uit het eerste plan, en *wat een grote view is* in [#160](bronduidingen/issues/160.md).

## Volgende klus

1. Blok 3 van [het plan voor het informatiemodel](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md): de beslisronde; de punten staan in de rij van blok 3. Leg ze gegroepeerd voor, met een voorstel; vragen voor de product owner in [todo.md](todo.md).
2. De redacteur, los daarvan: de vragen aan de product owner voorleggen.

## Blok 2 (klaar, 2026-12-03)

- Attributen staan onder `attributen` bij een begrip, of per sectie voor alle objecten; de pagina toont per entiteit een tabel. Formaat gekeurd door de redacteur: kardinaliteit als code (`1`, `0..1`, `1..*`, `0..*`, `?` voor wat niet beslist is, *open*), geen aparte kolommen verplicht en meer.
- De voormalige gegevens zijn attributen of waardenlijsten; Applicatieservice, Bedrijfsfunctie en Doelgroep zijn waardenlijsten met een attribuut bij Referentieconcept. Logging van rechten blijft een begrip van soort *gegeven*.
- Nog niet gekeurd door de redacteur: de gerenderde pagina met de attributen.

## Blok 1 (klaar, 2026-12-03)

- `informatiemodel/*.yaml` (een bestand per sectie plus `pagina.yaml`) is de bron; `tools/informatiemodel.py` heeft `render`, `dekking` en `skelet`, met tests.
- Dekking: 0 fouten; meldingen voor begrippen zonder Archi-object (Organisatierol, Programma en de waardenlijsten die niet in het model staan). Relaties hebben nog geen Archi-id.

## Modeladvies

Blok 3 is hoog (oordelen over open punten die doorwerken in de eisen): kies een sterker model of een hogere redeneerinspanning. Nieuwe Sessie verstandig, startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md; voer blok 3 uit en leg de beslispunten gegroepeerd voor met een voorstel."
