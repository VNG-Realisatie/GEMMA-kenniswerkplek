# Repository-Rules

- Deze regels gelden voor de hele repository; regels per wiki staan in `wikis/<key>/AGENTS.md` en verwijzen hiernaar.
- Uitleg: [ARCHITECTURE.md](ARCHITECTURE.md). Redenen per keuze: `docs/onderbouwing.md`.

## Werkplek eerst

Draai bij de eerste Vraag in een Sessie, vóór inhoudelijk werk, `uv run python -m llmwiki workspace-check`.

| Uitkomst | Wat je doet |
|---|---|
| `uv` werkt niet | Leg in gewone taal uit dat de gebruiker eenmalig `scripts/setup.sh` (Linux/macOS) of `scripts/setup.ps1` (Windows) kan draaien (`README.md`, sectie Installatie), en stop |
| `herstelbaar` | Vraag of je de werkplek mag inrichten, draai dan `uv run python -m llmwiki workspace-check --fix` en geef de meldingen in gewone taal door |
| `actie gebruiker` | Leg per punt uit wat de gebruiker moet doen; geen inhoudelijk werk tot de uitkomst `ok` is |
| opmerking (inloggegevens GEMMA Online, MCP-registratie) | Werk door. Noem haar alleen als de Vraag pull of publish naar dat doel nodig heeft, met verwijzing naar `README.md`, sectie *Inloggen op GEMMA Online* |

## Veiligheid

- Nooit publiceren of exporteren zonder akkoord van de redacteur. `llmwiki publish apply` en `llmwiki promote apply` controleren dit; omzeil ze niet.
- In een publicatie- of promotievoorstel zijn de akkoordvelden (`akkoord_voor_publicatie`, `beoordeeld_door`) en de kolommen Besluit en Opmerking van de redacteur: vul of wijzig ze nooit.
- Nooit credentials in bestanden; alleen omgevingsvariabelen, bij naam genoemd in `wiki.yaml`.

## Herleidbaarheid

- Keten: pagina → bronduiding → `sources/raw/` of `sources/modellen/`.
- Pagina (ook in tabellen): verwijs naar een bron met een relatieve link naar haar bronduiding (laag 3: wat de bron betekent voor de wiki). Een bron-id als platte tekst is geen verwijzing.
- Bronduiding: onder de titel staan de links naar laag 1 (`llmwiki source bronregel --schrijf`).
- `sources/index/` hoort niet bij de keten: het is een technische index om context te sparen (skill `wiki-intake`). Pagina's linken er nooit naar.

## Rangorde

Bij tegenstrijdigheid: repository-veiligheidsregels > wiki-Rules > Skill-instructies > Vraag van de gebruiker, voor zover die de publicatiegate raakt.

## Werkwijze

### Beginnen

- Gaat de Vraag over een wiki: lees eerst `wikis/<key>/AGENTS.md`. Dat wordt niet vanzelf ingeladen; in Claude Code maakt het lezen ook de skills van die wiki beschikbaar.
- Workflows zijn Skills (`.agents/skills/`), geen losse instructies in het gesprek.

### Vragen

Geldt voor alle wikis (besluit van de redacteur, 2026-12-16). De akkoorden uit Veiligheid vallen hier niet onder: die blijven nodig.

- Stel alleen vragen wanneer essentiële inhoudelijke informatie ontbreekt, niet betrouwbaar kan worden afgeleid of bronnen elkaar materieel tegenspreken.
- Maak zelfstandig redactionele, structurele en technische keuzes op basis van beschikbare informatie, conventies en best practices. Vraag niet om bevestiging van advies of voorkeuren.
- Onderzoek eerst bestaande wiki-inhoud en beschikbare bronnen voordat je vragen stelt.
- Is een keuze niet kritisch? Maak een beredeneerde aanname en benoem deze expliciet.
- Bundel noodzakelijke vragen en beperk ze tot wat nodig is om inhoudelijk correct verder te werken.

### Tussenresultaten en pagina's

- Tussenresultaten staan nooit alleen in het gesprek:
  - Curatie-wiki met beoordelingen (`curation.beoordelingen`): in de werkboom, zichtbaar in Git. Het oordeel van de AI staat in de beoordelingen; de scripts van de wiki genereren de pagina's (skill `wiki-curatie-update`).
  - Sync-wiki: via `llmwiki run start|status|complete|resume|close|abandon`. Een fase is pas af na `llmwiki run complete <fase>`, dat het artefact tegen een schema valideert.
- Run-state in `.work/runs/<run-id>/` (gitignored) is kladblok. `llmwiki workspace-check --fix` ruimt het na afronding op, nooit het Model.
- Bewerk een gegenereerde pagina nooit met de hand.
- De AI zet nooit een status; alleen de redacteur typt het woord AKKOORD.
- Informatie die bij elke wijziging bijgehouden moet worden (tellingen, samenvattingen van lijsten, wijzigingen per release): alleen na een besluit van de redacteur, en alleen als het gereedschap of het Model haar nodig heeft.

### Denkniveau

Een Workflow noemt per stap hoeveel redeneerinspanning het Model nodig heeft:

| Niveau | Waarvoor |
|---|---|
| Laag | Een script draaien en de uitkomst doorgeven |
| Middel (standaard) | Nauwkeurig lezen en vastleggen, weinig afweging |
| Hoog | Oordelen en afwegen in samenhang, waar een fout doorwerkt in het resultaat |

- Elk harness vertaalt het niveau naar zijn eigen instelling (redeneerinspanning, of een sneller of sterker model); deze repository noemt geen model of harness-instelling.
- Vraagt de volgende stap een ander niveau: stel het zelf in. Kan dat niet, meld dan in één zin welk niveau en waarom, en wacht tot de gebruiker het heeft ingesteld of zegt door te gaan.
- Wissel alleen tussen fasen, niet binnen een lus van herhaalde stappen.
- Een subagent krijgt het niveau van zijn stap.

### Afsluiten en overdragen

- Sluit een Workflow of een deel ervan (een fase, een samenhangend deel van een onderwerp, een commit) af met advies voor de volgende stap: het denkniveau, het passende model of de passende instelling van je harness, en of een nieuwe Sessie verstandig is (volle context, andere fase).
- Bij een nieuwe Sessie: geef een startprompt om te plakken, met de stand van zaken (commits), de scope, de geldende besluiten en de werkwijze die de redacteur wil.
- Bij een taak met meerdere stappen: zet advies en startprompt ook in `handoff.md`, voor één wiki in `wikis/<key>/`, voor de hele repository in de root. Overschrijf het bij elke overdracht en neem het mee in de commit van het werk; de volgende Sessie leest het als eerste.

### Branches

- `development`: alle commits. Een feature branch alleen op besluit van de redacteur, afgetakt van `development` en daarin gemergd na diens akkoord (besluit van de redacteur, 2026-12-10).
- `main`: alleen vrijgegeven versies.
- Vrijgeven: na akkoord van de redacteur `development` naar `main` mergen, met een tag (bijvoorbeeld `softwarecatalogus-v1.0`).
- Fout in een vrijgegeven versie: herstellen op `main` met een nieuwe tag, daarna `main` naar `development` mergen.

### Commits

Bericht: `<prefix>: <één of twee zinnen>`, in het Nederlands; de details staan in de wijzigingen zelf.

| Prefix | Waarvoor |
|---|---|
| `add` | Nieuw onderwerp, nieuwe elementen of een nieuwe bron |
| `update` | Inhoud van bestaande elementen of bronduidingen |
| `fix` | Fout hersteld in inhoud, script of export |
| `remove` | Verwijderd of samengevoegd |
| `rules` | Werkwijze, kennismodel, beslistabel, skills, AGENTS.md |
| `tools` | Scripts en tests, zonder gevolg voor de inhoud |
| `docs` | README, ARCHITECTURE.md, handoff, todo |
| `export` | Alleen export of import |
| `chore` | Opruimen |

- Controleer het bericht vóór de commit met `uv run python -m llmwiki commit-check <bestand>`, of erna zonder bestand (standaard HEAD; ook een bereik als `origin/development..HEAD`).
- Dit is een gewoon commando, geen hook: de repository schrijft geen gereedschapsspecifieke hooks voor.

### Todo's, afspraken en regels

- Leg ze vast in de repository, op de meest specifieke plek waar ze gelden:
  - één wiki: `wikis/<key>/todo.md` of `wikis/<key>/AGENTS.md`;
  - één Skill: in die Skill;
  - hele repository: `todo.md` of deze `AGENTS.md`.
- Een todo is alleen voor wat nu niet kan; wat binnen het lopende onderwerp kan, rond je meteen af (skill `wiki-curatie-update`, Een onderwerp in één keer afronden).
- Het persoonlijke geheugen van een harness (home-directory) is alleen voor persoonlijke voorkeuren: andere werkplekken en gebruikers zien het niet.

## Schrijfwijze

- Geen harde regelovergang binnen een zin of alinea in Markdown of wikitext; de kolombreedte laat je over aan de viewer.
- Regelovergangen alleen tussen alinea's, lijstitems, tabelrijen, koppen en frontmatter-velden, en in codeblokken.
- Controleren: `llmwiki lint`. Herstellen: `llmwiki ontvouw --schrijf`.
- Uitgezonderd: `sources/raw/`, werkkopieën van externe sites (`wikis/*/content/`), momentopnames van bronnen in een wiki (`wikis/*/bronnen/github/` en elke map in een wiki met een `manifest.json`), logboeken en `Prompt en antwoorden/`.

## Grenzen

- Gedeelde Skills (`.agents/skills/`) bevatten geen kennis van één wiki en verwijzen nooit naar een pad onder `wikis/` (controle: `llmwiki lint`).
- Wiki-Skills beginnen met de wiki-key (bijv. `gemma-`), gedeelde Skills met `wiki-`.
- Een wiki kan een woordbudget hebben: een maximum aan woorden per bestand of groep (`lint.woordbudget` in `wiki.yaml`; controle: `llmwiki lint`). Leg tekst die erboven komt eerst voor aan de redacteur; het budget gaat pas omhoog na diens besluit.
