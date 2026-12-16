# Handoff

Overdracht van 2026-12-14; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de release note en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08 (tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`).

## Stand

- Op `development`: het GIV-Gemeenten is het informatiemodel; alle eisen, de data-migratie, de UX-pagina's en de UX-teksten volgen het. De [leeswijzer](specificaties/leeswijzer.md) legt de opbouw uit. De sectie *Wijzigingen* geeft de wijzigingen ten opzichte van de vrijgave van 2026-12-08, zonder tussenstappen.
- Controles zijn schoon: `llmwiki lint`, pytest, `informatiemodel.py render --controleer`, `dekking.py`.
- [Eisen aan het logisch model](specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md) noemt de codes van het GIV (Softwaretype, Koppelingtype, Organisatierol); dat is bedoeld, de eisen gebruiken de termen van het GIV-Gemeenten.

## Volgende stappen

1. De vragen aan de product owner voorleggen ([todo](todo.md)) en de antwoorden verwerken.
2. De besluiten over de testbevindingen van Organisatie verwerken (zie hieronder).
3. Vrijgeven: na akkoord van de redacteur `development` naar `main` mergen, met een tag.
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

## Acceptatiecriteria indikken (2026-12-16)

Volgens het [plan](werkwijze/plannen/2026-12-16-acceptatiecriteria-indikken.md). Stap 1 van pakket 1 (organisatie) is klaar, stap 2 op één vraag na; de specificatie is nog niet gewijzigd.

- Per bevinding het criterium: [organisatie-testbevindingen.md](werkwijze/indikken/organisatie-testbevindingen.md). De besluiten, voor de product owner: [feedback](testbevindingen/organisatie-testronde-1-feedback.md).
- Bij de product owner: de werkwijze bij een herindeling (A of B, zelfde feedback), een aanmelding samenvoegen met een bestaande organisatie ([todo](todo.md)) en de vragen bij [pve-65.md](werkwijze/indikken/pve-65.md). Dat bestand dateert van vóór het besluit over wat overal geldt, en het testgeval Herindeling moet beginnen met een vooraf opgevoerde gemeente.
- Het GIV-Gemeenten wijzigt: een contactpersoon heeft per organisatie een functie (niet verplicht; zichtbaar voor wie ook het e-mailadres ziet), en een organisatie krijgt een ingangsdatum. De ingangsdatum wacht op de keuze bij de herindeling.
- Niet schoon, buiten dit werk: `dekking.py` meldt `testbevindingen/data`, `llmwiki lint` de drie testexports in `testbevindingen/` (daardoor faalt ook `tests/test_lint.py`), `tests/test_modellen.py` heeft één falende test, `informatiemodel.py render --controleer` meldt drie platen, en `test_sc_dekking.py` heeft op Windows `-X utf8` nodig. De exports van 2026-12-14 hebben nog geen map met manifest en bronduiding ([Bronnen](docs/bronnen.md)).

Volgende stap: stap 3, de besluiten verwerken. Denkniveau middel (Opus 5.5). Nieuwe Sessie: ja.

> Wiki softwarecatalogus, branch development: lees wikis/softwarecatalogus/AGENTS.md, handoff.md, testbevindingen/organisatie-testronde-1-feedback.md en werkwijze/indikken/organisatie-testbevindingen.md. Voer stap 3 van pakket 1 (organisatie) uit: verwerk elk punt met de status Besloten in de eisen die erbij staan (Organisatie 63–65 en 70, Toegangsbeveiliging 78–80, Aanbod 10) en de functie van een contactpersoon in het GIV-Gemeenten (bron: werkwijze/informatiemodel/*.yaml). Wat op de product owner wacht (herindeling, met de ingangsdatum), blijft staan. Zet bij elk gewijzigd criterium het besluit, nummer nieuwe criteria met nummeren.py, en werk de punten in todo.md onder Testbevindingen verwerken bij. Nog niet indikken. Commit niet; leg het resultaat eerst voor, met vragen één voor één, kort, met opties en advies.

## Advies en startprompt

Werkwijze van de redacteur (2026-12-13): hij leest de pagina's niet zelf; leg de vragen per drie voor in de chat, zo dat ze zonder de pagina te beantwoorden zijn.

Archi-export: sinds de laatste export kwamen Buitengemeentelijke voorziening *realiseert* Standaard en Organisatie *heeft contactpersoon* (was *heeft aanspreekpunt*) erbij. Opnieuw exporteren als de redacteur Archi wil bijwerken; importeren is zijn stap.

Volgende stap: punt 1. Denkniveau middel (Opus 5.5 of Sonnet 5.5). Nieuwe Sessie: niet nodig, wel verstandig als de context vol is.

> Wiki softwarecatalogus, branch development: lees wikis/softwarecatalogus/AGENTS.md en handoff.md. Zet de vragen aan de product owner uit todo.md klaar, per drie in de chat, zo dat ze zonder de pagina te beantwoorden zijn; verwerk de antwoorden. Controles: informatiemodel.py render --controleer, pytest, llmwiki lint, validate --schema page. Commit met prefix update:.
