# Handoff

Overdracht naar de volgende Sessie (2026-12-01, bijgewerkt). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van een bronduiding staan in [AGENTS.md](AGENTS.md); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md).
- Alle bronnen hebben een bronduiding: het document [Registratie van organisaties 0.1](bronduidingen/documenten/registratie-van-organisaties-0.1.md), het [GEMMA-model](bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), het [GIV](bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) en het [Archi-model Softwarecatalogus](bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) (commit 31ace8bb).
- Blok 3, partij Organisatie is af: tien issues (#66, #73, #74, #139–#144, #447). Goedgekeurd: #66, #139, #144, #447; twijfel: #73, #74, #140, #141, #142; niet-goedgekeurd: #143.
- Ter beoordeling: #447 is *goedgekeurd*, waar de proef in het plan *geen-specificatie* gaf; de reden staat in de Verantwoording van [447](bronduidingen/issues/447.md).
- `tools/signalen.py` schrijft naar `.work/softwarecatalogus/2026-11-26/` (niet in Git; opnieuw draaien in een nieuwe werkplek).

## Volgende klus

Blok 3 verder, per functionaliteitgroep een partij met een commit `add:`: Aanbod (PvE 1–10), daarna Gebruik, Referentiearchitectuur, Toegangsbeveiliging en de rest. Of eerst blok 4, de proef met functiegebied *Organisatie*: alle bronnen daarvoor hebben nu een bronduiding. Nieuwe documenten van de redacteur krijgen direct een momentopname en een bronduiding.

## Modeladvies

Denkniveau hoog: elk oordeel werkt door in de specificaties. Gebruik een sterk model. Een nieuwe Sessie is verstandig: deze context is vol.

## Startprompt blok 4 (proef Organisatie)

```text
Lees wikis/softwarecatalogus/handoff.md, AGENTS.md van die wiki (Bronnen wegen, Specificaties) en het plan (Werkwijze, blok 4). Voer blok 4 uit als proef voor functiegebied Organisatie (PvE 63–71): schrijf specificaties/organisatie.md met PvE als baseline, daarop het document Registratie van organisaties 0.1, aangevuld met de bronduidingen van de issues (partij Organisatie) en de modellen (GIV, Archi-model, GEMMA); vul specificaties/twijfelgevallen.md en specificaties/niet-goedgekeurd.md voor deze partij. Besluiten in het plan en in AGENTS.md gelden en worden niet opnieuw gevraagd. Valideer met llmwiki validate --schema page en lint; commit met prefix add: en commit-check.
```

## Startprompt blok 3 (partij Aanbod)

```text
Lees wikis/softwarecatalogus/handoff.md, AGENTS.md van die wiki (Bronnen wegen, Issues beoordelen, Bronduiding) en het plan. Volg de vorm van de bronduidingen in bronduidingen/issues/ (partij Organisatie). Voer blok 3 uit voor functionaliteitgroep Aanbod (PvE 1–10, met sub-issues; #3 heeft al een bronduiding). Besluiten in het plan en in AGENTS.md gelden en worden niet opnieuw gevraagd. Commit de partij met prefix add: en commit-check.
```
