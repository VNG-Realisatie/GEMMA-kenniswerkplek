# Wiki Softwarecatalogus

Deze wiki werkt het programma van eisen (PvE, Bijlage 1.2 van de aanbesteding) voor de vernieuwing van de Softwarecatalogus van VNG uit tot een volledige, toetsbare set requirements. Ze is bedoeld voor de opdrachtgever, de inkopers en de bouwers van de vernieuwing, en laat ook zien waar bronnen elkaar tegenspreken en wat nog open staat.

## Begin hier

- [Procesoverzicht](specificaties/processen/procesoverzicht.md): alle processen van de catalogus in één plaat, met per functiegebied de swimlane en een korte toelichting.
- [Bronnen](docs/bronnen.md): welke bronnen er zijn, hoe zwaar ze tellen en welke voorgaat.
- [Begrippen](specificaties/informatiemodel%20en%20begrippen/begrippen.md): de termen die de specificaties gebruiken.
- [Informatiemodel](specificaties/informatiemodel%20en%20begrippen/informatiemodel.md): de gegevens van de catalogus, met hun betekenis en waardenlijsten.

## Specificaties

Per functiegebied staat er één pagina, ingedeeld zoals het PvE: [Aanbod](specificaties/eisen/aanbod.md), [Gebruik](specificaties/eisen/gebruik.md), [Organisatie](specificaties/eisen/organisatie.md), [Toegangsbeveiliging](specificaties/eisen/toegangsbeveiliging.md), [Beheren content en configuratie](specificaties/eisen/beheren-content-en-configuratie.md), [Referentiearchitectuur](specificaties/eisen/referentiearchitectuur.md), [API en informatiemodel](specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md), [Data-migratie](specificaties/data-migratie/data-migratie.md) en [Niet-functionele eisen](specificaties/eisen/niet-functioneel.md). Bovenaan staat een swimlane van het proces. Daarna volgt per PvE-eis de oorspronkelijke tekst, de uitwerking en de toetsbare acceptatiecriteria. Elk criterium verwijst naar zijn bron. Waar bronnen elkaar tegenspreken of iets nog niet beslist is, staat dat bij de eis onder *Conflicten* of *Open vragen*.

## Mappen

| Map of bestand | Voor wie | Wat erin staat |
|---|---|---|
| `specificaties/` | lezers | Het resultaat: de eisen per functiegebied, het procesoverzicht, de begrippen en het informatiemodel. |
| `docs/` | lezers | Achtergrond: [bronnen](docs/bronnen.md) en [issues als achtergrond](docs/issues.md) (GitHub-issues die geen specificatie bepalen, maar wel context geven), en de [release note](docs/release-note.md) met de wijzigingen in de specificaties. |
| [todo.md](todo.md) | lezers | Vragen aan de product owner en wat in een bron moet worden aangepast. |
| `bronduidingen/` | lezers | Wat elke bron betekent voor de eisen; de specificaties verwijzen hierheen. |
| `bronnen/` | herleiding | De bronnen zelf, als momentopname. Wijzigt nooit. |
| `werkwijze/` | redactie | De werkregels in `werkwijze/regels/`, de `werkwijze/plannen/`, het [logboek](werkwijze/logboek.md) en de bron van het informatiemodel in `werkwijze/informatiemodel/` (YAML; de leesbare pagina staat in specificaties). |
| [handoff.md](handoff.md), `tools/`, [AGENTS.md](AGENTS.md) | redactie | Lopend werk, overdracht, scripts en de regels voor de AI-assistent. |
