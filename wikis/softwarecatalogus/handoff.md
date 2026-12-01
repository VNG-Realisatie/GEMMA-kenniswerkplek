# Handoff

Overdracht naar de volgende Sessie (2026-12-01, bijgewerkt). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Het doel is verbreed (2026-12-01): het PvE uitwerken tot een bouwbare set requirements uit meerdere bronnen. Bronstatussen, rangorde, conflicten en open vragen staan in [AGENTS.md](AGENTS.md), sectie Bronnen wegen; het plan heet nu [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md).
- De vorm van de bronduiding is goedgekeurd (2026-12-01): inhoud eerst, status daarna, geen namen, geen realisatie van toen; zie [AGENTS.md](AGENTS.md), sectie Bronduiding. Voorbeelden: [documenten/registratie-van-organisaties-0.1.md](bronduidingen/documenten/registratie-van-organisaties-0.1.md), [issues/3.md](bronduidingen/issues/3.md) en [modellen/2026-vng-gemma-2026-10-02.md](bronduidingen/modellen/2026-vng-gemma-2026-10-02.md).
- Het GEMMA-model uit de gedeelde bronnen is de referentie voor referentiecomponenten, standaarden en versies.
- Nieuwe bronnen, nog zonder bronduiding: het GIV (ReSpec, MIM-serialisatie en Overzicht bronnen, `2022-alliantie-giv-cim-swc-0-99*`, baseline; één bronduiding) en het Archi-model Softwarecatalogus (`bronnen/modellen/softwarecatalogus-archi-2026-11-26/`, concept). De redacteur voegt mogelijk nog meer bronnen toe.
- Blok 1 en 2 zijn af. `tools/signalen.py` schrijft naar `.work/softwarecatalogus/2026-11-26/` (niet in Git; opnieuw draaien in een nieuwe werkplek).

## Volgende klus

Eerst de bronduidingen van het GIV en het Archi-model, in de vorm van de voorbeelden. Daarna blok 3: de 128 issues beoordelen, per functionaliteitgroep, met een commit `add:` per partij. Begin met *Organisatie* (#139–#143), zodat blok 4 daar als proef kan starten met het document. Nieuwe documenten van de redacteur krijgen direct een momentopname en een bronduiding.

## Modeladvies

Denkniveau hoog: elk oordeel werkt door in de specificaties. Gebruik een sterk model. Een nieuwe Sessie is verstandig.

## Startprompt

```text
Lees wikis/softwarecatalogus/handoff.md, AGENTS.md van die wiki (Bronnen wegen, Issues beoordelen) en het plan. Volg de vorm van de voorbeeldbronduidingen. Schrijf eerst de bronduidingen van het GIV en het Archi-model Softwarecatalogus; voer daarna blok 3 uit, te beginnen met functionaliteitgroep Organisatie. Besluiten in het plan en in AGENTS.md gelden en worden niet opnieuw gevraagd. Commit per partij met prefix add: en commit-check.
```
