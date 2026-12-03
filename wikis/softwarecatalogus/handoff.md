# Handoff

Overdracht (2026-12-03, informatiemodel klaar: blok 4 en de eindreview). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); de plannen zijn [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md) en [plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Blok 4 (toets) is verwerkt: de verschillen tussen criteria, API's, AMEFF-export en model, met de besluiten, staan in het plan, sectie *Blok 4: toets*. Nieuw in het model: Bedrijfsobject met *beheerd of geraadpleegd* en *gegevensuitwisseling van*, *Standaard van referentiecomponent* met Verbindingsrol, Mutatiedatum en Object ID voor alle objecten (ook geëxporteerde relaties), Eigen gebruik en *registreert voor deelnemer* per deelnemer, Accountstatus, de overnamestatus geweigerd en één gebruik per afnemer en pakket. Data-migratie 30 voegt de gebruiken van één afnemer en pakket samen. Criterium 93 noemt wat buiten het model valt.
- Nog open in het model: de herkomst van de bedrijfsobjecten, het telefoonnummer van een organisatie, de beginwaarden van Prijsmodel en de bevestiging van BIV-niveau (vragen aan de product owner in [todo.md](todo.md)); Programma (wens 28). In het Archi-model nog te doen: *Standaard van referentiecomponent* en de namen in de AMEFF-export (todo, *Archi-model aanpassen*).
- Ongewijzigd open: de overige vragen aan de product owner in [todo.md](todo.md), de steekproef uit het eerste plan, en *wat een grote view is* in [#160](bronduidingen/issues/160.md).

## Volgende klus

1. De redacteur, los daarvan: de vragen aan de product owner voorleggen. De eindreview van [Informatiemodel](specificaties/informatiemodel.md) is akkoord (2026-12-03).
2. De bijlage met omzettingstabellen voor Data-migratie ([todo.md](todo.md)): omzetting per gegeven en per waarde, en de opvolgers van verouderde GEMMA-concepten; de samenvoegtabel is vervallen, het ontdubbelen staat in [Data-migratie 30](specificaties/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren). Daarna de stand vaststellen bij de gunning.

## Modeladvies

De bijlage met omzettingstabellen is middel (nauwkeurig vastleggen per gegeven en waarde): een sneller model of een gemiddelde redeneerinspanning volstaat. Nieuwe Sessie verstandig, startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en todo.md, sectie *Data-migratie: bijlage met omzettingstabellen*; maak de bijlage."
