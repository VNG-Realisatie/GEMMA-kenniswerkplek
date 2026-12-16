# Handoff

Overdracht van 2026-12-14; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de release note en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08 (tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`).

## Stand

- Op `development`: het GIV-Gemeenten is het informatiemodel; alle eisen, de data-migratie, de UX-pagina's en de UX-teksten volgen het. De [leeswijzer](specificaties/leeswijzer.md) legt de opbouw uit. De sectie *Wijzigingen* geeft de wijzigingen ten opzichte van de vrijgave van 2026-12-08, zonder tussenstappen.
- Controles zijn schoon: `llmwiki lint`, pytest, `informatiemodel.py render --controleer`, `dekking.py`.
- [Eisen aan het logisch model](specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md) noemt de codes van het GIV (Softwaretype, Koppelingtype, Organisatierol); dat is bedoeld, de eisen gebruiken de termen van het GIV-Gemeenten.

## Volgende stappen

1. De vragen aan de product owner voorleggen ([todo](todo.md)) en de antwoorden verwerken.
2. Organisatie 63 bijstellen met de functionele testbevindingen ([todo](todo.md#testbevindingen-verwerken)).
3. Vrijgeven: na akkoord van de redacteur `development` naar `main` mergen, met een tag.
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

## Acceptatiecriteria indikken (2026-12-16)

Het [plan](werkwijze/plannen/2026-12-16-acceptatiecriteria-indikken.md) is goedgekeurd en de voorbereiding is uitgevoerd en gecommit. De vragen bij de proef met Organisatie 65 liggen nog bij de product owner. Op te letten bij pakket 1: [pve-65.md](werkwijze/indikken/pve-65.md) dateert van vóór het besluit over wat overal geldt (*Samenvoegen bevestigen (A4)* volgt al uit [Vormgeving en componenten](specificaties/eisen/ux-vormgeving.md#meldingen-en-bevestigen)). Niet schoon, buiten dit werk: `dekking.py` meldt `testbevindingen/data`, `llmwiki lint` de drie testexports in `testbevindingen/` (daardoor faalt ook `tests/test_lint.py`), `tests/test_modellen.py` heeft één falende test, `informatiemodel.py render --controleer` meldt drie platen, en `test_sc_dekking.py` heeft op Windows `-X utf8` nodig.

Denkniveau: hoog (Opus 5.5). Nieuwe Sessie: ja.

> Wiki softwarecatalogus, branch development: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en werkwijze/plannen/2026-12-16-acceptatiecriteria-indikken.md. Voer stap 1 van pakket 1 (organisatie) uit: houd de testbevindingen in testbevindingen/ (testexports van 2026-12-14 en testronde 1) tegen de acceptatiecriteria van eis 63–71, per bevinding welk criterium zij raakt of dat er een ontbreekt, en leg de vragen die een besluit vragen per drie voor in de chat. Nog niet indikken. Commit niet; leg het resultaat eerst voor.

## Advies en startprompt

Werkwijze van de redacteur (2026-12-13): hij leest de pagina's niet zelf; leg de vragen per drie voor in de chat, zo dat ze zonder de pagina te beantwoorden zijn.

Archi-export: sinds de laatste export kwamen Buitengemeentelijke voorziening *realiseert* Standaard en Organisatie *heeft contactpersoon* (was *heeft aanspreekpunt*) erbij. Opnieuw exporteren als de redacteur Archi wil bijwerken; importeren is zijn stap.

Volgende stap: punt 1. Denkniveau middel (Opus 5.5 of Sonnet 5.5). Nieuwe Sessie: niet nodig, wel verstandig als de context vol is.

> Wiki softwarecatalogus, branch development: lees wikis/softwarecatalogus/AGENTS.md en handoff.md. Zet de vragen aan de product owner uit todo.md klaar, per drie in de chat, zo dat ze zonder de pagina te beantwoorden zijn; verwerk de antwoorden. Controles: informatiemodel.py render --controleer, pytest, llmwiki lint, validate --schema page. Commit met prefix update:.
