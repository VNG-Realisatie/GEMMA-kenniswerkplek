# Handoff

Overdracht (2026-12-02, blok 5 af: dekking en verificatie). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Blok 1–5 zijn af. Alle acht specificatiepagina's (74 eisen, 741 criteria) hebben een swimlane, een beslisronde en een status; de bronduidingen dekken 98 van de 128 issues, de rest valt in de overgeslagen groepen.
- Blok 5: `tools/dekking.py` (tests in `tools/tests/test_sc_dekking.py`) controleert de keten van bron naar specificatie en alle relatieve links en ankers. Uitkomst op de wiki: 0 fouten. `llmwiki validate --schema page` is foutloos op alle 116 pagina's, `llmwiki lint` is groen, en `commit-check` is goed over de commits van blok 4 (`d2f5c7d2..HEAD`).
- Meldingen van `dekking.py` (geen fouten): vier criteria die een issue zonder besluit noemen, zonder *afgeleid* (Aanbod 20 en Gebruik 35, door de redacteur overgenomen; API 86, een verwijzing naar wat #103 ontbrekend noemt), en [#83](bronduidingen/issues/83.md) en [#154](bronduidingen/issues/154.md), goedgekeurd, maar niet meer in een specificatie genoemd (ongelijk gekregen of opgegaan in een ander issue; AGENTS.md, Bronnen wegen).
- Het criterium *zonder verwijzing* (238 van de 741) is een besluit van de redacteur (AGENTS.md, Specificaties); `dekking.py` telt ze, en geeft ze niet als fout.
- Overgeslagen (besluiten van de redacteur): IBD wensen (PvE 49–61), Management informatie (62), de overige niet-functionele eisen (87–103 zonder 93), GT inkoop wensen (47–48) en Commen Ground wensen (28–29).
- `tools/signalen.py` schrijft naar `.work/softwarecatalogus/2026-11-26/` (niet in Git; opnieuw draaien in een nieuwe werkplek).

## Volgende klus

Eindreview door de redacteur: de steekproef uit het plan (10 goedgekeurde specificaties en 10 twijfelgevallen tegen GitHub nagelopen), en daarna de todo's afhandelen per opsteller (zie het eindadvies in het gesprek, of [todo.md](todo.md)). Nieuw werk volgt de todo's: de bijlage met omzettingstabellen voor Data-migratie, de autorisatiematrix, en het uitwerken van de overgeslagen groepen.

## Modeladvies

Denkniveau hoog voor het verwerken van antwoorden van de product owner of de architect in de specificaties (afwegen); middel voor het bijwerken van het Archi-model-overzicht en scripts. Een nieuwe Sessie is verstandig, met deze handoff als start.
