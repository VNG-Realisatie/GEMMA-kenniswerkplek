# Handoff

Overdracht (2026-12-03, documenten Registratie van organisaties en Gebruikers en autorisatie vervangen door de specificaties). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Besluit van de redacteur (2026-12-03): de documenten *Registratie van organisaties 0.1* en *Gebruikers en autorisatie 2026-11-26* worden niet meer aangepast; de specificaties [Organisatie](specificaties/organisatie.md) en [Toegangsbeveiliging](specificaties/toegangsbeveiliging.md) vervangen ze. Nieuwe bronstatus *vervangen* in [bronnen.md](bronnen.md): een criterium dat het document citeert, houdt het als herkomst; waar het afwijkt, geldt de specificatie. De twee todo-secties om de documenten aan te passen zijn vervallen; de verwijzingen ernaar zijn bijgewerkt.
- De autorisatiematrix staat nu bij [Toegangsbeveiliging 79](specificaties/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten): de matrix van §12, bijgewerkt met het PvE en de besluiten, met een reikwijdte per cel. Besluiten van de redacteur (2026-12-03): de aanbod-beheerder beheert de eigen organisatie; de functioneel beheerder heeft overal *alles*, zonder interne gegevens; bij *Exporteren ArchiMate* exporteert ieder wat hij mag inzien. Open blijft alleen de regel *Besloten API's* (todo *Autorisatie van een toepassing*).
- Het Archi-model staat als momentopname 2026-12-03 in de wiki. In Archi open (redacteur): de documentatie van Gebruik *van* Dienst ("softwarepakket"); het jArchi-script niet opnieuw draaien.
- Controles: dekking 0 fouten (de vier bekende meldingen), `llmwiki lint` groen, `llmwiki validate --schema page` foutloos op de gewijzigde pagina's.

## Volgende klus

1. De redacteur: de vragen aan de product owner in [todo.md](todo.md) voorleggen (Organisatie, Aanbod, Gebruik, Beheren content en configuratie, Toegangsbeveiliging, Data-migratie); de antwoorden gaan in de specificaties.
2. De redacteur: de steekproef uit het plan (10 goedgekeurde specificaties en 10 twijfelgevallen tegen GitHub).
3. Zonder antwoorden mogelijk: *#160 ophalen als context* (Bronnen aanvullen), en daarna de bijlage met omzettingstabellen voor Data-migratie.

## Modeladvies

Stap 3, #160 ophalen, is middel: `tools/ophalen.py` uitbreiden, een momentopname maken en een bronduiding schrijven; de toets van de norm van 3 seconden in Referentiearchitectuur 77 is hoog. Antwoorden van de product owner verwerken is hoog. Een nieuwe Sessie is verstandig, met deze startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md en handoff.md; de documenten Registratie van organisaties en Gebruikers en autorisatie zijn vervangen door de specificaties; voer stap 3 van de handoff uit (#160 ophalen als context)."
