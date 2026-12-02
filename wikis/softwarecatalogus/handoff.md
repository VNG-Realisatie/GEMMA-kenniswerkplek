# Handoff

Overdracht (2026-12-02, specifiekere namen in het informatiemodel). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Blok 1–5 van het plan zijn af. Daarna: de pagina [Informatiemodel](specificaties/informatiemodel.md) met de begrippen, gegevens, waarden en kardinaliteiten, en nu specifiekere namen.
- Naamregel in [docs/specificaties.md](docs/specificaties.md), Informatiemodel. Hernoemd (besluiten van de redacteur, 2026-12-02): Accountkoppeling (was organisatiekoppeling) met gebruikersrollen uit de waardenlijst Gebruikersrol (Rol vervalt), Organisatierol (was deelname), Contactgegevens organisatie, Aanbodstatus en Gebruiksstatus, Overnamestatus (was concept-status), bevestigingsstatus Voorgesteld, Bronsysteem, Referentiearchitectuurrelease, GEMMA-domein, Document en Documenttype (was Verklaring; de bijlage bij een gebruik is een document), Programma (was label), en opdrachtnemer voor de bouwer. De registratiestatus kent geen Concept meer: een niet ingestuurde registratie wordt niet bewaard.
- Elke hernoeming in het Archi-model staat in [todo.md](todo.md), sectie *Archi-model aanpassen*; de registratiestatus zonder Concept in de sectie van het document Registratie van organisaties.
- Controles: `tools/dekking.py` 0 fouten (de vier bekende meldingen), `llmwiki validate --schema page` foutloos op de gewijzigde pagina's, `llmwiki lint` groen.

## Volgende klus

Eindreview door de redacteur: de steekproef uit het plan, en daarna de todo's afhandelen per opsteller, onder meer de hernoemingen in het Archi-model en de vraag aan de modelleur over Overeenkomsttype Contract. Nieuw werk volgt de todo's: de bijlage met omzettingstabellen voor Data-migratie, de autorisatiematrix, en het uitwerken van de overgeslagen groepen.

## Modeladvies

Denkniveau hoog voor het verwerken van antwoorden van de product owner, de architect of de modelleur in de specificaties (afwegen); middel voor het bijwerken van het Archi-model-overzicht en scripts. Een nieuwe Sessie is verstandig, met deze handoff als start.
