# Handoff

Overdracht naar de volgende Sessie (2026-12-01, na blok 3 partij Aanbod). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van een bronduiding en een specificatie staan in [AGENTS.md](AGENTS.md); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md).
- Blok 3: partij Organisatie (commit 80302f2b) en partij Aanbod (PvE 1–10: #3 al eerder, nu #4–#12; geen sub-issues) zijn af. Aanbod: goedgekeurd #4, #5, #6, #7, #8, #9, #12; twijfel #10, #11. Nieuwe begrippen voor Aanbod staan in [specificaties/begrippen.md](specificaties/begrippen.md), sectie Aanbod. Links in bronduidingen naar de ruwe issues 4–12 wijzen nu naar de bronduidingen.
- Blok 4, proef functiegebied Organisatie: [specificaties/organisatie.md](specificaties/organisatie.md), [begrippen](specificaties/begrippen.md) en [achtergrond/issues.md](achtergrond/issues.md). Status: voorgesteld 63, 64, 66, 68, 71; baseline 65, 67, 69, 70.
- Het Archi-model is leidend voor begrippen, objecten, gegevens en waardenlijsten; afwijkingen van het document staan in [todo.md](todo.md). Bij Aanbod is geen document; er kwamen geen todo's bij.
- `tools/signalen.py` schrijft naar `.work/softwarecatalogus/2026-11-26/` (niet in Git; opnieuw draaien in een nieuwe werkplek).

## Ter beoordeling door de redacteur

Nog open uit de proef (Organisatie):

1. **De proef zelf**: de BPMN-swimlane, de begrippenlijst, de achtergrondpagina over issues, de vorm van een eis en de todo's.
2. **Citaat in de bronduiding** van een document: de criteria letterlijk in de bronduiding, of de regel aanpassen.
3. **PvE zonder bronduiding**: criteria uit de PvE-tekst linken naar de bronduiding van het issue, of een eigen bronduiding voor het PvE.
4. **Een besluitnemer beschrijft de gewenste werking = goedgekeurd.** [#447](bronduidingen/issues/447.md) kreeg zo *goedgekeurd*; [#8](bronduidingen/issues/8.md) (PvE 6) en [#12](bronduidingen/issues/12.md) (PvE 10) volgen dezelfde lijn. Wordt het *twijfel*, dan ook voor deze twee.
5. **Open conflicten**: zelfregistratie van samenwerkingen (63), een gemeente registreert een ontbrekende aanbieder (67 en nu ook 10, zie [#12](bronduidingen/issues/12.md) Conflicten), stap 7 van §6 tegen §8 (64), aanspreekpunt tegen contactpersoon (70).

Nieuw uit Aanbod:

6. **Meerdere sectoren (PvE 2).** [#4](bronduidingen/issues/4.md) r12 zette classificeren op meerdere sectorale referentiearchitecturen "voor nu buiten scope". Voorstel: dat is planning van de oplevering van toen; PvE 2 en het GIV houden meerdere sectoren. Bevestigen of de herstart dat in scope heeft.
7. **Statussen die het Archi-model mist.** Een concept-status van een pakket (PvE 10, [#12](bronduidingen/issues/12.md)) en een bevestigingsstatus van een gebruik dat een aanbieder voorstelt (PvE 8, [#10](bronduidingen/issues/10.md)). Voorstel: het model aanvullen, zoals de registratiestatus van een organisatie in [todo.md](todo.md). Beslissen of dit todo's worden.
8. **Hosting en licentie volgen het model.** De hostingwaarden van de leverancier ([#9](bronduidingen/issues/9.md) r4) en de indeling van gesloten licenties ([#7](bronduidingen/issues/7.md) r3) wijken af van het Archi-model; de bronduidingen stellen voor het model te volgen.

## Volgende klus

Blok 3 verder, per functionaliteitgroep een partij met een commit `add:`: **Gebruik** (PvE 31–42, met sub-issues), daarna Referentiearchitectuur (72–77), Toegangsbeveiliging (78–84) en de rest, met de wensen-groepen bij hun groep. Blok 4 voor Aanbod volgt na de beoordeling van de proef, in de vorm van de proef. Nieuwe documenten van de redacteur krijgen direct een momentopname en een bronduiding.

## Modeladvies

Denkniveau hoog: elk oordeel werkt door in de specificaties. Gebruik een sterk model. Een nieuwe Sessie is verstandig: deze context is vol.

## Startprompt blok 3 (partij Gebruik)

```text
Lees wikis/softwarecatalogus/handoff.md, AGENTS.md van die wiki (Bronnen wegen, Issues beoordelen, Bronduiding, Specificaties), todo.md en het plan. Volg de vorm van de bronduidingen in bronduidingen/issues/ (partijen Organisatie en Aanbod). Verwerk eerst wat de redacteur besliste over de punten onder "Ter beoordeling" in de handoff. Voer daarna blok 3 uit voor functionaliteitgroep Gebruik (PvE 31–42, met sub-issues). Het Archi-model is leidend voor begrippen, objecten, gegevens en waardenlijsten; nieuwe afwijkingen van een document komen in todo.md, nieuwe termen in specificaties/begrippen.md. Besluiten in het plan en in AGENTS.md gelden en worden niet opnieuw gevraagd. Commit de partij met prefix add: en commit-check.
```
