# Handoff

Overdracht (2026-12-03, bijlage met omzettingstabellen geschreven). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); de plannen zijn [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md) en [plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Blok 4 (toets) is verwerkt: de verschillen tussen criteria, API's, AMEFF-export en model, met de besluiten, staan in het plan, sectie *Blok 4: toets*. Nieuw in het model: Bedrijfsobject met *beheerd of geraadpleegd* en *gegevensuitwisseling van*, *Standaard van referentiecomponent* met Verbindingsrol, Mutatiedatum en Object ID voor alle objecten (ook geëxporteerde relaties), Eigen gebruik en *registreert voor deelnemer* per deelnemer, Accountstatus, de overnamestatus geweigerd en één gebruik per afnemer en pakket. Data-migratie 30 voegt de gebruiken van één afnemer en pakket samen. Criterium 93 noemt wat buiten het model valt.
- Nog open in het model: de herkomst van de bedrijfsobjecten, het telefoonnummer van een organisatie, de beginwaarden van Prijsmodel en de bevestiging van BIV-niveau (vragen aan de product owner in [todo.md](todo.md)); Programma (wens 28). In het Archi-model nog te doen: *Standaard van referentiecomponent* en de namen in de AMEFF-export (todo, *Archi-model aanpassen*).
- Ongewijzigd open: de overige vragen aan de product owner in [todo.md](todo.md), de steekproef uit het eerste plan, en *wat een grote view is* in [#160](bronduidingen/issues/160.md).

- De [omzettingstabellen](specificaties/data-migratie-omzetting.md) voor Data-migratie zijn geschreven, met [bronduiding van de SQL-scripts](bronduidingen/documenten/datamigratie-sql-2026-12-03.md) en een momentopname zonder gegevens (commit 6a69ce8). De status *historisch* van die bron is een voorstel.

## Volgende klus

1. De redacteur: de bijlage nalezen en beslissen over V1–V22 in [Open vragen](specificaties/data-migratie-omzetting.md#open-vragen); eerst V8, V11 en V16, die raken het meest aan gegevensverlies en model.
2. De redacteur, los daarvan: de vragen aan de product owner voorleggen.
3. Daarna de stand vaststellen bij de gunning ([todo](todo.md)).

## Modeladvies

De beslisronde is hoog (afwegen in samenhang): een sterker model of hogere redeneerinspanning. Nieuwe Sessie verstandig, startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en specificaties/data-migratie-omzetting.md; doe de beslisronde over de open vragen V1–V22, te beginnen met V8, V11 en V16."
