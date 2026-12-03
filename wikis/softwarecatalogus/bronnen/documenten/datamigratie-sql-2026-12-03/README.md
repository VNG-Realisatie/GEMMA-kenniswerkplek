# Softwarecatalogus – Data Export & Conversie


[verwijderd: persoonsgegevens]


## Overzicht

Deze private repository bevat hulpmiddelen voor het exporteren, bewerken en converteren van data uit de bestaande **Softwarecatalogus (SWC)** ten behoeve van import in het **Open Register** van de nieuwe Softwarecatalogus.

In deze repository vind je:
- SQL-querybestanden voor het exporteren van gegevens uit de huidige SWC
- CSV-bestanden met geëxporteerde data (let op: sommige bevatten privacygevoelige gegevens)

De exports worden uitgevoerd met behulp van **dBeaver**.

---

## Structuur van de repository

- `data/` — CSV-bestanden geëxporteerd uit de Softwarecatalogus-database.
- `sql/` — SQL-bestanden voor het ophalen van gegevens.
- `Informatiemodel en Open Register.ods` — Spreadsheet met verschil-analyse tussen de Softwarecatalogus en het Open Register, en mapping naar het [Informatiemodel Softwarecatalogus](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/?view=id-baf1da1d324f4ed48cb3d104e7b8f1e8).

---

## Stappenplan

### 1. Voorbereiding

Zorg voor:
- Toegang tot de exportdatabase van de huidige Softwarecatalogus.
- Toegang tot de backend van het Open Register van de nieuwe Softwarecatalogus.
- Installatie van **dBeaver** (of vergelijkbare SQL-client).

### 2. Data exporteren uit Softwarecatalogus

1. Open dBeaver en maak verbinding met de exportdatabase.
2. Kies de gewenste SQL-query uit de map `sql/` en voer deze uit.
3. Exporteer het resultaat als **CSV-bestand** naar de map `data/`.

### 3. Importeren in het Open Register

#### Optie A: CSV-bestanden één voor één importeren

1. Ga in het Open Register naar het register `voorzieningen`.
2. Klik op `actions > import`.
3. Selecteer het juiste CSV-bestand.
4. Kies het bijbehorende schema (de bestandsnaam komt overeen met de schema-naam).

#### Optie B: Alle data tegelijk importeren via Excel

1. Exporteer een Excel-sjabloon vanuit het Voorzieningenregister.
2. Kopieer de inhoud van de CSV-bestanden naar de bijbehorende tabbladen in de Excel.
3. Sla het bestand op.
4. Importeer de aangepaste Excel in het Voorzieningenregister.
