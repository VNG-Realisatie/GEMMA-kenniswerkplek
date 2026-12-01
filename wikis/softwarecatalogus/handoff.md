# Handoff

Overdracht naar de volgende Sessie (2026-12-01). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Het doel is verbreed (2026-12-01): het PvE uitwerken tot een bouwbare set requirements uit meerdere bronnen. Bronstatussen, rangorde, conflicten en open vragen staan in [AGENTS.md](AGENTS.md), sectie Bronnen wegen; het plan heet nu [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md).
- Eerste document opgenomen: `bronnen/documenten/registratie-van-organisaties-0.1/`, met de bronduiding [bronduidingen/documenten/registratie-van-organisaties-0.1.md](bronduidingen/documenten/registratie-van-organisaties-0.1.md) (conflicten met PvE 63, 64 en 67, open vragen). De redacteur beoordeelt die vorm nog.
- `bronduidingen/issues/3.md` is het voorbeeld van een issue-bronduiding, nog niet gecommit; de redacteur beoordeelt de vorm.
- Blok 1 en 2 zijn af. `tools/signalen.py` schrijft naar `.work/softwarecatalogus/2026-11-26/` (niet in Git; opnieuw draaien in een nieuwe werkplek).

## Volgende klus

Blok 3: na akkoord op de vorm van beide bronduidingen de 128 issues beoordelen, per functionaliteitgroep, met een commit `add:` per partij. Begin met *Organisatie* (#139–#143), zodat blok 4 daar als proef kan starten met het document. Nieuwe documenten van de redacteur krijgen direct een momentopname en een bronduiding.

## Modeladvies

Denkniveau hoog: elk oordeel werkt door in de specificaties. Gebruik een sterk model. Een nieuwe Sessie is verstandig.

## Startprompt

```text
Lees wikis/softwarecatalogus/handoff.md, AGENTS.md van die wiki (Bronnen wegen, Issues beoordelen) en het plan. Verwerk eerst het oordeel van de redacteur over de bronduidingen documenten/registratie-van-organisaties-0.1.md en issues/3.md. Voer dan blok 3 uit, te beginnen met functionaliteitgroep Organisatie. Besluiten in het plan en in AGENTS.md gelden en worden niet opnieuw gevraagd. Commit per partij met prefix add: en commit-check.
```
