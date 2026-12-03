# Handoff

Overdracht (2026-12-03, beslisronde over de omzettingstabellen gedaan). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); de plannen zijn [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md) en [plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Blok 4 (toets) is verwerkt: de verschillen tussen criteria, API's, AMEFF-export en model, met de besluiten, staan in het plan, sectie *Blok 4: toets*. Nieuw in het model: Bedrijfsobject met *beheerd of geraadpleegd* en *gegevensuitwisseling van*, *Standaard van referentiecomponent* met Verbindingsrol, Mutatiedatum en Object ID voor alle objecten (ook geëxporteerde relaties), Eigen gebruik en *registreert voor deelnemer* per deelnemer, Accountstatus, de overnamestatus geweigerd en één gebruik per afnemer en pakket. Data-migratie 30 voegt de gebruiken van één afnemer en pakket samen. Criterium 93 noemt wat buiten het model valt.
- Nog open in het model: de herkomst van de bedrijfsobjecten, het telefoonnummer van een organisatie, de beginwaarden van Prijsmodel en de bevestiging van BIV-niveau (vragen aan de product owner in [todo.md](todo.md)); Programma (wens 28). In het Archi-model nog te doen: *Standaard van referentiecomponent* en de namen in de AMEFF-export (todo, *Archi-model aanpassen*).
- Ongewijzigd open: de overige vragen aan de product owner in [todo.md](todo.md), de steekproef uit het eerste plan, en *wat een grote view is* in [#160](bronduidingen/issues/160.md).

- De [omzettingstabellen](specificaties/data-migratie-omzetting.md) voor Data-migratie zijn beslist: volgt een keuze van de SQL-scripts het model en de eisen, dan geldt zij; anders besliste de redacteur. Open: V4 (notificaties, vraag aan de product owner) en V18 (na te gaan in de exportdatabase). Waar de scripts afwijken: todo *SQL-scripts aanvullen*. De status *historisch* van de SQL-bron is een voorstel.
- Gevolg voor het model, nog niet verwerkt: de beginlijsten van Samenwerkingtype en Protocol krijgen de huidige waarden erbij (V2, V20), en de definitie van Protocol zegt nog dat elke huidige waarde een tegenhanger heeft; bij een extern pakket komt *geschikt voor* van de afnemer, niet van de aanbieder (V13).

## Volgende klus

1. De redacteur: beslissen of het model de gevolgen van V2, V13 en V20 overneemt (definities van Samenwerkingtype, Protocol en *geschikt voor*).
2. De redacteur: de vragen aan de product owner voorleggen, nu met *Notificaties*.
3. Daarna de stand vaststellen bij de gunning ([todo](todo.md)).

## Modeladvies

De modelaanpassing is middel (nauwkeurig vastleggen, `informatiemodel/*.yaml` en `tools/informatiemodel.py render`); kan in dezelfde Sessie. Nieuwe Sessie alleen bij een volle context, startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md en handoff.md; verwerk de gevolgen van V2, V13 en V20 in het informatiemodel na besluit van de redacteur."
