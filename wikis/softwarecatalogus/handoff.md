# Handoff

Overdracht van 2026-12-16; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de release note en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08 (tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`).

## Stand

- Op `development`: het GIV-Gemeenten is het informatiemodel; alle eisen, de data-migratie, de UX-pagina's en de UX-teksten volgen het. De [leeswijzer](specificaties/leeswijzer.md) legt de opbouw uit. De sectie *Wijzigingen* geeft de wijzigingen ten opzichte van de vrijgave van 2026-12-08, zonder tussenstappen.
- Controles zijn schoon: `llmwiki lint`, pytest, `informatiemodel.py render --controleer`, `dekking.py`.
- [Eisen aan het logisch model](specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md) noemt de codes van het GIV (Softwaretype, Koppelingtype, Organisatierol); dat is bedoeld, de eisen gebruiken de termen van het GIV-Gemeenten.

## Volgende stappen

1. De vragen aan de product owner voorleggen ([todo](todo.md)) en de antwoorden verwerken.
2. Pakket 1 (organisatie) indikken (zie hieronder).
3. Vrijgeven: na akkoord van de redacteur `development` naar `main` mergen, met een tag.
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

## Acceptatiecriteria indikken (2026-12-16)

Volgens het [plan](werkwijze/plannen/2026-12-16-acceptatiecriteria-indikken.md). Stap 1 tot en met 3 van pakket 1 (organisatie) zijn klaar, behalve wat op de product owner wacht.

- Verwerkt: Organisatie 63, 64, 65, 67 en 70, Toegangsbeveiliging 78, 79 en 80, Aanbod 10, en in het GIV-Gemeenten Functie bij de accountkoppeling, Reden van Inactief bij de organisatie en geen contactpersoon bij registratiebeheerder Derde. Per bevinding: [feedback](testbevindingen/organisatie-testronde-1-feedback.md) en [organisatie-testbevindingen.md](werkwijze/indikken/organisatie-testbevindingen.md).
- Aangehouden door de redacteur (2026-12-16): alle vragen over samenvoegen (PvE 65), ook de herindeling; hij denkt na over een simpelere oplossing. Leg ze nog niet voor aan de product owner.
- Voor de product owner: de werkwijze bij een herindeling (A of B, zelfde feedback), met de ingangsdatum van een organisatie en de tellingen; een aanmelding samenvoegen met een bestaande organisatie ([todo](todo.md)); de vragen bij [pve-65.md](werkwijze/indikken/pve-65.md). Dat voorstel is op 2026-12-16 opnieuw gemaakt, met de besluiten van die dag; C3 en het testgeval Herindeling wijzigen nog na de keuze over samenvoegen.
- Vorm (akkoord van de redacteur, 2026-12-16): testregels per criterium op één [testdatabase](werkwijze/indikken/testdatabase.md) voor alle pakketten, die de testset vervangt; vastgelegd in de skill, controle met `tools/testdatabase.py`. De skill heeft het sjabloon; [pve-65.md](werkwijze/indikken/pve-65.md) gaat bij stap 4 op in `organisatie.md`.
- Niet schoon, buiten dit werk: `dekking.py` meldt `testbevindingen/data`, `llmwiki lint` de drie testexports in `testbevindingen/` (daardoor faalt ook `tests/test_lint.py`), en `tests/test_modellen.py` heeft één falende test. De exports van 2026-12-14 hebben nog geen map met manifest en bronduiding ([Bronnen](docs/bronnen.md)).

Volgende stap: stap 4 (indikken). Denkniveau hoog (Opus 5.5). Nieuwe Sessie voor stap 4: ja.

> Wiki softwarecatalogus, branch development: lees wikis/softwarecatalogus/AGENTS.md en handoff.md. Voer stap 4 van pakket 1 (organisatie) uit met skill softwarecatalogus-criteria-indikken, met werkwijze/indikken/pve-65.md als basis. De herindeling wacht op de product owner: laat PvE 65-O10 en 66-O12 staan en noem de vraag. Commit niet; leg het voorstel eerst voor, met vragen één voor één, kort, met opties en advies.

## Advies en startprompt

Werkwijze van de redacteur (2026-12-13): hij leest de pagina's niet zelf; leg de vragen per drie voor in de chat, zo dat ze zonder de pagina te beantwoorden zijn.

Archi-export: sinds de laatste export kwamen Buitengemeentelijke voorziening *realiseert* Standaard en Organisatie *heeft contactpersoon* (was *heeft aanspreekpunt*) erbij. Opnieuw exporteren als de redacteur Archi wil bijwerken; importeren is zijn stap.

Volgende stap: punt 1. Denkniveau middel (Opus 5.5 of Sonnet 5.5). Nieuwe Sessie: niet nodig, wel verstandig als de context vol is.

> Wiki softwarecatalogus, branch development: lees wikis/softwarecatalogus/AGENTS.md en handoff.md. Zet de vragen aan de product owner uit todo.md klaar, per drie in de chat, zo dat ze zonder de pagina te beantwoorden zijn; verwerk de antwoorden. Controles: informatiemodel.py render --controleer, pytest, llmwiki lint, validate --schema page. Commit met prefix update:.
