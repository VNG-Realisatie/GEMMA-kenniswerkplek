---
id: 2026-vng-gemma-online-koppeling-met-ggm
titel: Koppeling met GGM (GEMMA Online, revisie 505683)
uitgever: VNG
datum: ''
versie: ''
pad: sources/raw/2026-vng-gemma-online-koppeling-met-ggm.md
hash: 6bafaafed9e628da5cb127d1dd37a2e14fb88012edd28a08913febdfb1c51744
tags:
- ggm
- gemma
- bedrijfsobjecten
brontype: model
beschrijving: Handleiding van GEMMA Online over de koppeling GGM-GEMMA en het verwerken
  van een GGM-release (wikitekst, revisie 505683).
url_pagina: https://redactie.gemmaonline.nl/wiki/Koppeling_met_GGM
---

# Koppeling met GGM (GEMMA Online, revisie 505683)

## Samenvatting

Handleiding op GEMMA Online (redactieomgeving, wikitekst van revisie 505683) over de koppeling tussen GGM en GEMMA en de stappen na een GGM-release. Ze begint met de samenwerkingsafspraken tussen VNG Realisatie en gemeente Delft, en de uitgangspunten van de CSV-uitwisseling met stabiele id's (regel 3-26). Daarna volgen de werking (regel 28-65) en de jArchi-scripts 1 tot en met 5. Die importeren het GGM (regel 107-178), markeren beleidsdomeinen en data-objecten (regel 181-207), leiden bedrijfsobjecten af en maken views (regel 209-233), en publiceren op GitHub (regel 235-271). Tot slot: het importeren als projectmodel in GEMMA en het verwijderen van bedrijfsobjecten die niet zijn bijgewerkt (regel 273-299).

## Trefwoorden

GGM-release, koppeling, CSV-export, GEMMA-GGM Archi-repository, jArchi, importscript, Object ID, GGM-guid, beleidsdomein, Iv3-taakveld, ArchiMate-type, te bepalen, Business object, afleiden bedrijfsobjecten, views per beleidsdomein, createProjectModel, GGM-datum-tijd-export, verwijderen, [Deleted], mergeElement

## Inhoud

Tekst: `sources/raw/2026-vng-gemma-online-koppeling-met-ggm.md`, 2755 woorden. Regel = regelnummer in die tekst.

| Kop | Regel | Woorden |
|---|---|---|
| Archi met de plugins (zie [[Archi installeren]]) | 70 | 18 |
| Toegang tot de GEMMA repositories (Zie [[Werken met Archi]]) | 74 | 8 |
| LibreOffice Calc | 76 | 0 |
| Teksteditor, bijvoorbeeld VScode | 77 | 11 |
| Folder voor de GGM CSV-bestanden | 82 | 3 |
| Folder voor controlebestanden | 84 | 11 |
| Opzoeken root-folder van de lokale git-repository | 89 | 62 |
| Haal de scripts op van https://github.com/VNG-Realisatie/archi-scripts | 95 | 6 |
| Configureer locatie in een Tekst editor | 97 | 37 |
| <s>definiëer de ggm_export bestanden</s> | 103 | 45 |
| Klaarzetten GGM CSV's: | 111 | 35 |
| Optioneel: Config.js aanpassen wanneer je dit vaker moet doen. | 116 | 17 |
| Importeren in Archi: | 118 | 826 |
| '''beoordeel of een (toegevoegde) groep een GEMMA beleidsdomein is'''. | 197 | 39 |
| '''beoordeel of een (toegevoegd) data-object een GEMMA bedrijfsobject is'''. | 201 | 71 |
| Afleiden bedrijfsobjecten | 211 | 68 |
| verwerken inhoudelijke updates GGM, zoals naamswijzigingen en definities | 218 | 139 |
| bijwerken bedrijfsobjectenmodellen | 231 | 99 |
| bijwerken releasedatum in model | 243 | 20 |
| maken [https://vng-realisatie.github.io/GGM-Archi-repository Archi HTML report] | 246 | 48 |
| maak [https://github.com/VNG-Realisatie/GEMMA-GGM-Archi-repository/tree/develop/exports AMEFF export] (link naar develop-branch) | 250 | 35 |
| maak de [https://github.com/VNG-Realisatie/GEMMA-GGM-Archi-repository/tree/develop/exports CSV-bestanden] met bedrijfsobjecten en relaties | 254 | 85 |
| publiceer de GEMMA-GGM repository met Archi. | 266 | 125 |
| importeren van het GEMMA-GGM model in de GEMMA | 280 | 49 |
| verwijder de niet bijgewerkte bedrijfsobjectenmodellen uit de GEMMA | 289 | 151 |
