---
name: softwarecatalogus-bron-toevoegen
description: Voeg een bron toe aan de wiki softwarecatalogus — een uitwerkingsdocument, een model (Archi, GIV, GEMMA) of een nieuwe GitHub-momentopname — met manifest, status, bronduiding en todo's voor afwijkingen. Gebruik wanneer de redacteur een nieuwe bron of een nieuwe versie aanlevert.
metadata:
  kind: capability
  scope: wiki
  requires-tools: "python:tools/ophalen.py python:tools/dekking.py llmwiki"
  reads: "bron"
  writes: "bronnen, bronduiding, todo"
---

# Bron toevoegen

Regels: [Bronnen](../../../docs/bronnen.md) (ook de [opslag](../../../docs/bronnen.md#opslag)), [bronduiding](../../../werkwijze/regels/bronduiding.md). Een momentopname wordt nooit gewijzigd; een nieuwe stand is een nieuwe map. Gebruik `llmwiki source add` en `sources/index/` niet.

## Stappen

1. **Brontype en versie vaststellen** (laag). Nieuw, of een nieuwe versie van een bestaande bron? Bij een nieuwe versie gaan de bronduidingen over naar de nieuwe map. Is de status of de vindplaats onduidelijk, vraag het de redacteur.
2. **Bron neerzetten** (laag).
   - Document: `bronnen/documenten/<naam>-<versie>/` met het bestand zoals aangeleverd en een `manifest.json` (titel, versie, status, opstellers, vindplaats, gemaakt, ontvangen, `pve`, `raakt_ook`, opmerking); een voorbeeld is een bestaand manifest in die map.
   - Archi-model: `bronnen/modellen/softwarecatalogus-archi-<datum>/` met het `.archimate`-bestand, de omzetting met `llmwiki.modellen.archimate` en een `manifest.json`.
   - GIV of GEMMA: bestaande bron in `sources/modellen/`; alleen de bronduiding en de bronregel (`llmwiki source bronregel --schrijf`).
   - GitHub: `tools/ophalen.py`; breid het uit voor bestanden die de redacteur aanwijst.
3. **Status kiezen** (middel): volgens [Bronnen, Gebruikte bronnen](../../../docs/bronnen.md#gebruikte-bronnen); voeg de bron daar aan de tabel toe. Nieuw brontype of twijfel: vraag de redacteur.
4. **Bronduiding schrijven** (hoog): `bronduidingen/<documenten|modellen|issues>/<id>.md` met de zes secties en de links naar de bron onder de titel. Alleen inhoud, geen personen; realisatie van toen komt er niet in.
5. **Afwijkingen vastleggen** (hoog), bij een document of model: elke afwijking van het GIV-Gemeenten en elk begrip dat het model mist wordt een todo in `todo.md` (kop *Document … tegen het GIV-Gemeenten*, bronduidingen en specificaties linken); een vraag voor de opsteller ook; bij een conflict in een specificatie verwijst die naar de todo. Geef een besluit nooit zelf.
6. **Controleren** (laag): `uv run python -m llmwiki validate --schema page <bronduiding>`, `uv run python -m llmwiki lint` en `uv run python tools/dekking.py`; los de meldingen op.
7. **Afsluiten**: commit met prefix `add:` (nieuwe bron) of `update:` (nieuwe versie), controle met `uv run python -m llmwiki commit-check`; werk `handoff.md` bij en geef advies voor de volgende stap (zie repository-Rules, Werkwijze).
