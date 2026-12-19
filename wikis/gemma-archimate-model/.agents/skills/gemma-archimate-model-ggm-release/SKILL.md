---
name: gemma-archimate-model-ggm-release
description: Verwerk een nieuwe GGM-release (XMI) in gemma-archimate-model — XMI als bron opnemen, parsen, leesbare GGM-pagina's genereren, de beoordelingen opnieuw laten beslissen, en het GEMMA-GGM-model (markering, groepen, BO-relaties, export) bijwerken. Gebruik alleen bij een nieuw GGM-XMI-bestand.
metadata:
  kind: capability
  scope: wiki
  requires-skills: "gemma-archimate-model-update"
  requires-tools: "llmwiki python:tools/ggm.py python:tools/beslissen.py python:tools/gemma_ggm.py python:tools/gemma_ggm_export.py"
---

# Nieuwe GGM-release

Het XMI is de bron van waarheid voor het GGM. Het model leest het alleen via `tools/ggm.py` (de JSON-omzetting in `sources/modellen/`).

1. **Bron-id kiezen** met de redacteur, bijv. `2026-vng-ggm-2-5-1`. Een nieuwe release is altijd een nieuwe bron.
2. **Release draaien:** `uv run python tools/ggm.py release --id <bron-id> --titel "<titel>"`. Zonder bestandsnaam haalt de tool het XMI op volgens `ggm.herkomst` in `wiki.yaml`. Een andere release: `--ref <branch of tag>` en zo nodig `--pad <pad>`, of pas `ggm.herkomst` aan in overleg met de redacteur; een lokaal bestand kan ook (`release <xmi> --id <bron-id>`). De tool neemt het XMI op in `sources/modellen/`, zet het om naar JSON in dezelfde map (formaat: `tools/llmwiki/modellen/FORMAAT.md`) en zet `ggm.bron`. Meld de aantallen (alleen objecttypen) aan de redacteur.
3. **Index en bronduiding:** vul de index van de nieuwe bron (skill `wiki-intake`). Verhuis de bronduiding: `git mv modellen/ggm/bronduidingen/model/<oud-id>.md modellen/ggm/bronduidingen/model/<nieuw-id>.md`, zet `id` en `bronnen` op het nieuwe id en `Bron:` opnieuw met `uv run python -m llmwiki source bronregel <nieuw-id> --van <pad> --schrijf`. De bronduiding bevat alleen wat over releases heen gelijk blijft; verandert de release daar iets in (de opbouw, de pakketten van Kern), werk haar dan bij en leg het voor. Die van de GGM-website (`2026-ggm-website`) hoort bij een momentopname van de website. Zonder bronduiding meldt `tools/beslissen.py` een fout.
4. **Beslissen:** `uv run python tools/beslissen.py`. Het script haalt de letterlijke GGM-velden van elke gekozen match opnieuw op en rendert de pagina's; de wijzigingen staan daarna in Source Control. Een verdwenen GUID is een fout: zoek met `tools/ggm.py kandidaten` de entiteit op betekenis opnieuw op en leg elk geval apart voor (een verplaatste entiteit of een homoniem), nooit blind vervangen.
5. **Status:** de letterlijke modelvelden horen niet bij het akkoord; goedgekeurde elementen blijven goedgekeurd zolang hun beoordeling niet verandert. Leidt de release tot een inhoudelijke wijziging (een andere match, een nieuwe terugmelding), pas dan de beoordeling aan en volg de gewone workflow (`gemma-archimate-model-update`, stap 11 tot en met 16).
6. Een bestand in `sources/modellen/` nooit met de hand bewerken; bij twijfel opnieuw omzetten met stap 2.
7. **GEMMA-GGM-model** (besluiten: `plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md`): draai `tools/gemma_ggm.py markeer`, `groepen` en `afleiden`; alleen nieuwe objecten staan open. De AI beoordeelt die volgens besluit 1 tot en met 3, de redacteur beslist bij twijfel, tot `check --export` niets meldt. Vraag de redacteur om een actuele kopie van het GEMMA-GGM-model als `.archimate` (en eventueel van GEMMA) en draai `tools/gemma_ggm_export.py --target <kopie> [--target-gemma <kopie>]`; `--concept` is om te bekijken. Het schrijft twee bestanden in `export/` en `export/rapport-gemma-ggm.md`: leg het rapport voor. Importeren, `archimate_sync.ajs`, `setObjectID.ajs` en script 5 doet de redacteur, per stap (plan, blok 6); exporteer daarna opnieuw tegen het bijgewerkte model.
