# Handoff

Overdracht (2026-12-03, beslisronde over de omzettingstabellen gedaan). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); de plannen zijn [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md) en [plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Blok 4 (toets) is verwerkt: de verschillen tussen criteria, API's, AMEFF-export en model, met de besluiten, staan in het plan, sectie *Blok 4: toets*. Nieuw in het model: Bedrijfsobject met *beheerd of geraadpleegd* en *gegevensuitwisseling van*, *Standaard van referentiecomponent* met Verbindingsrol, Mutatiedatum en Object ID voor alle objecten (ook geëxporteerde relaties), Eigen gebruik en *registreert voor deelnemer* per deelnemer, Accountstatus, de overnamestatus geweigerd en één gebruik per afnemer en pakket. Data-migratie 30 voegt de gebruiken van één afnemer en pakket samen. Criterium 93 noemt wat buiten het model valt.
- Nog open in het model: de herkomst van de bedrijfsobjecten, het telefoonnummer van een organisatie, de beginwaarden van Prijsmodel en de bevestiging van BIV-niveau (vragen aan de product owner in [todo.md](todo.md)); Programma (wens 28). In het Archi-model nog te doen: *Standaard van referentiecomponent* en de namen in de AMEFF-export (todo, *Archi-model aanpassen*).
- Ongewijzigd open: de overige vragen aan de product owner in [todo.md](todo.md). De steekproef uit het eerste plan is afgesloten, en een grote view is de *Poster basisbeveiligingsniveau van referentiecomponenten* (2026-12-03).

- De [omzettingstabellen](specificaties/data-migratie-omzetting.md) voor Data-migratie zijn beslist: volgt een keuze van de SQL-scripts het model en de eisen, dan geldt zij; anders besliste de redacteur. Open: V4 (notificaties, vraag aan de product owner) en V18 (na te gaan in de exportdatabase). Waar de scripts afwijken: todo *SQL-scripts aanvullen*. De status *historisch* van de SQL-bron is een voorstel.
- Het model is aangepast aan de omzetting: Samenwerkingtype en Protocol nemen de huidige waarden op, en *geschikt voor* van een nog niet overgenomen extern pakket is de opgave van de afnemer (V2, V13, V20).

## Volgende klus

1. Nieuwe Sessie: de 74 secties *Open vragen* (één per eis, dus meer dan 74 vragen) in de [specificaties](specificaties/) doorlopen. Per vraag nagaan of ze al in de [todo](todo.md) staat, of de redacteur ze zelf kan beslissen, of ze dubbel of achterhaald is; beslissen met de redacteur, besloten vragen uit de specificatie halen, de rest in de todo (docs/specificaties.md, *Beslisronde en wijzigingen*).
2. De redacteur: de vragen aan de product owner voorleggen.
3. Daarna de stand vaststellen bij de gunning ([todo](todo.md)).

## Modeladvies

De doorloop is hoog (afwegen in samenhang, per vraag het besluit voorbereiden): een sterker model of hogere redeneerinspanning. Opus 5.5 past; Sonnet 5.5 volstaat alleen met hoge redeneerinspanning. Nieuwe Sessie, startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md en handoff.md; loop de open vragen in de specificaties door en leg per vraag voor wat de redacteur beslist."
