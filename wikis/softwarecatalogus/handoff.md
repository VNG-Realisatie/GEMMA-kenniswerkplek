# Handoff

Overdracht (2026-12-03, meting van de laadtijd in 77 beslist). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- De documenten *Registratie van organisaties 0.1* en *Gebruikers en autorisatie 2026-11-26* hebben de status *vervangen*: de specificaties [Organisatie](specificaties/organisatie.md) en [Toegangsbeveiliging](specificaties/toegangsbeveiliging.md) nemen hun plaats in (besluit van de redacteur, 2026-12-03).
- De GitHub-momentopname 2026-12-03 is de nieuwe stand, met #160 als contextissue.
- Besluit van de redacteur (2026-12-03) over de laadtijd in [Referentiearchitectuur 77](specificaties/referentiearchitectuur.md#77-pakketoverzichten-plotten-op-een-view): 3 seconden tot de view met het pakketoverzicht bedienbaar is; testgeval de grootste view en het grootste pakketoverzicht op het moment van de toets; in Edge, Chrome en Firefox zonder extensies; op een basislaptop (Intel Core i5, 16 GB, SSD). De open vraag is vervallen, de todo *Ondersteunde browsers* is afgevinkt, de bronduiding [#160](bronduidingen/issues/160.md) en [achtergrond/issues.md](achtergrond/issues.md) zijn bijgewerkt.
- De bijlage met omzettingstabellen voor Data-migratie wacht tot het informatiemodel definitief is (besluit van de redacteur, 2026-12-03, [todo.md](todo.md)).
- Nog open in [#160](bronduidingen/issues/160.md), Ontbrekend: *wat een grote view is* voor de melding bij het laden (voorstel: de melding zodra het laden langer duurt dan de norm).

## Volgende klus

1. De redacteur: de vragen aan de product owner in [todo.md](todo.md) voorleggen (Organisatie, Aanbod, Gebruik, Beheren content en configuratie, Toegangsbeveiliging, Data-migratie); de antwoorden gaan in de specificaties.
2. De redacteur: de steekproef uit het plan (10 goedgekeurde specificaties en 10 twijfelgevallen tegen GitHub).
3. Pas als het informatiemodel definitief is: de bijlage met omzettingstabellen voor Data-migratie ([todo.md](todo.md), *Data-migratie: bijlage met omzettingstabellen*).

## Modeladvies

Antwoorden van de product owner verwerken is hoog. De bijlage voor Data-migratie is eerst middel (Bijlage 1.1 en de SQL van de privérepository lezen en waarden vastleggen) en daarna hoog (de omzetting per gegeven en per waarde). Een nieuwe Sessie is verstandig zodra de antwoorden van de product owner er zijn, met deze startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md en handoff.md; verwerk de antwoorden van de product owner op de vragen in todo.md in de specificaties."
