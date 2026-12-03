# Handoff

Overdracht (2026-12-03, todo *Archi-model aanpassen* besloten en als jArchi-script uitgewerkt). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Sectie *Archi-model aanpassen* van [todo.md](todo.md): elk punt besloten, met een uitvoerbare *Te doen* (commit 1b0fda60). Nieuw besloten (2026-12-03): cloudprovider is de aanbieder van een dienst met diensttype Hosting (bestaande relaties hergebruikt); Module heet Software (specialisaties Applicatie en Systeemsoftware; Softwaretype als gegeven in het logische model), Product vervalt; namen en definities hersteld; rol van een aanbieder is een bewuste afwijking van het GIV; Overeenkomsttype zonder Contract; AMEFF-variant met expliciete scheiding van aanbod en gebruik. Open in die sectie: Programma (wens 28) en Stand vaststellen bij de gunning.
- Verwerkt in specificaties, [Informatiemodel](specificaties/informatiemodel.md), Begrippen en de bronduiding van het Archi-model (commit 5ebb317c): in specificaties heet de entiteit *Software*, in teksten over het informatiemodel *softwarepakket*; bronduidingen houden de namen van de momentopname.
- [tools/archi/archi-model-aanpassen.ajs](tools/archi/archi-model-aanpassen.ajs) voert alle besloten punten uit; zonder venster getest op een kopie van de momentopname: 109 wijzigingen, een tweede run wijzigt niets, 28 controles tegen de todo kloppen. In Archi te vinden via de scriptmap `Softwarecatalogus` (link naar `tools/archi`).
- Controles: `tools/dekking.py` 0 fouten (de vier bekende meldingen), `llmwiki validate --schema page` foutloos op de gewijzigde pagina's, `llmwiki lint` groen.

## Volgende klus

1. De redacteur: in Archi het model Softwarecatalogus van de coArchi-repository bijwerken (refresh), selecteren en het script draaien (scriptmap `Softwarecatalogus`); daarna Accountkoppeling en GEMMA-domein netjes neerzetten, de view met de scheiding van datalaag en serviceslaag maken (punt *Eisen 104–107*), nakijken en via coArchi committen. Stopt het script met "Gestopt: …", dan wijkt het model af van de momentopname: geef de melding door.
2. Daarna het gewijzigde werkbestand als nieuwe momentopname toevoegen (skill `softwarecatalogus-bron-toevoegen`): bronduiding naar de nieuwe stand, *Andere termen* in Informatiemodel bijwerken, de punten in todo.md afvinken.
3. Daarna de overige todo-secties per opsteller, en de steekproef uit het plan.

## Modeladvies

Stap 2 is middel (een bron toevoegen en vergelijken); stap 3 hoog bij het verwerken van antwoorden van de product owner of de opsteller. Een nieuwe Sessie is verstandig na stap 1, met deze handoff als start: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md en handoff.md; het Archi-model is met het script aangepast en via coArchi gecommit; voeg het werkbestand toe als nieuwe momentopname."
