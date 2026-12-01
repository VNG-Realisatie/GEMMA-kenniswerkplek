# Handoff

Overdracht naar de volgende Sessie (2026-12-01, na de proef van blok 4). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van een bronduiding en een specificatie staan in [AGENTS.md](AGENTS.md); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md).
- Alle bronnen hebben een bronduiding (commit 31ace8bb). Blok 3, partij Organisatie is af (commit 80302f2b).
- Blok 4, proef functiegebied Organisatie: [specificaties/organisatie.md](specificaties/organisatie.md) (PvE 63–71, met een BPMN-swimlane van het proces bovenaan; geen nieuwe eisen) en [begrippen](specificaties/begrippen.md). De issues die geen specificatie bepalen staan, buiten de specificaties, in [achtergrond/issues.md](achtergrond/issues.md). Status: voorgesteld 63, 64, 66, 68, 71; baseline 65, 67, 69, 70.
- Het Archi-model is leidend voor begrippen, objecten, gegevens en waardenlijsten; afwijkingen van het document staan in [todo.md](todo.md) (zes punten, waaronder *Vereniging of stichting* als rechtsvorm in plaats van organisatietype).
- `tools/signalen.py` schrijft naar `.work/softwarecatalogus/2026-11-26/` (niet in Git; opnieuw draaien in een nieuwe werkplek).

## Ter beoordeling door de redacteur

1. **De proef zelf** via `git diff`: de BPMN-swimlane (bron `specificaties/platen/organisatie-proces.bpmn`, SVG via `tools/bpmn_svg.py`), de begrippenlijst, de achtergrondpagina over issues, de vorm van een eis en de todo's.
2. **Citaat in de bronduiding.** De criteria uit §9 van het document staan letterlijk in de specificatie, maar de bronduiding van het document vat ze samen. De verificatie in het plan eist dat de bronduiding het citaat bevat. Keuze: de 23 criteria letterlijk in de bronduiding opnemen, of de regel aanpassen (de bronduiding wijst de paragraaf aan, het citaat staat in het document).
3. **PvE zonder bronduiding.** Criteria uit de PvE-tekst linken naar de bronduiding van het issue bij die eis, waar de PvE-tekst geciteerd staat. Een eigen bronduiding voor het PvE is een alternatief.
4. **#447** is *goedgekeurd*, waar de proef in het plan *geen-specificatie* gaf; de zichtbaarheid in 64 steunt erop. Reden in de Verantwoording van [447](bronduidingen/issues/447.md).
5. **Rechtsvorm van Dimpact**: vereniging, of coöperatie (juridisch een bijzondere vereniging)? Alleen voor de toelichting in [Begrippen](specificaties/begrippen.md).
6. **Open conflicten** die een besluit vragen: zelfregistratie van samenwerkingen (63), een gemeente registreert een ontbrekende aanbieder (67, botst met het document), stap 7 van §6 tegen §8 (64), aanspreekpunt tegen contactpersoon (70).

## Volgende klus

Na de beoordeling van de proef: blok 3 verder, per functionaliteitgroep een partij met een commit `add:`: Aanbod (PvE 1–10), daarna Gebruik, Referentiearchitectuur, Toegangsbeveiliging en de rest. Blok 4 per functiegebied volgt op elke afgeronde partij, in de vorm van de proef (met wat de redacteur eraan verandert). Nieuwe documenten van de redacteur krijgen direct een momentopname en een bronduiding.

## Modeladvies

Denkniveau hoog: elk oordeel werkt door in de specificaties. Gebruik een sterk model. Een nieuwe Sessie is verstandig: deze context is vol.

## Startprompt blok 3 (partij Aanbod)

```text
Lees wikis/softwarecatalogus/handoff.md, AGENTS.md van die wiki (Bronnen wegen, Issues beoordelen, Bronduiding, Specificaties), todo.md en het plan. Volg de vorm van de bronduidingen in bronduidingen/issues/ (partij Organisatie) en van specificaties/organisatie.md, specificaties/begrippen.md en achtergrond/issues.md. Verwerk eerst wat de redacteur besliste over de punten onder "Ter beoordeling" in de handoff. Voer daarna blok 3 uit voor functionaliteitgroep Aanbod (PvE 1–10, met sub-issues; #3 heeft al een bronduiding). Het Archi-model is leidend voor begrippen, objecten, gegevens en waardenlijsten; nieuwe afwijkingen van een document komen in todo.md, nieuwe termen in specificaties/begrippen.md. Besluiten in het plan en in AGENTS.md gelden en worden niet opnieuw gevraagd. Commit de partij met prefix add: en commit-check.
```
