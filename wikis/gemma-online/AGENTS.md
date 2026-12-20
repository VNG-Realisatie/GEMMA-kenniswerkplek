# gemma-online-wiki (sync)

Deze wiki valt onder de repository-Rules in `../../AGENTS.md`. Als die niet al in de Context staan: lees dat bestand voordat je iets wijzigt.

## Domein

- Bron: GEMMA Online (`redactie.gemmaonline.nl`), de landelijke architectuur- en standaardenwiki voor gemeenten (VNG Realisatie). Taal: Nederlands. Doelgroep: informatiearchitecten en beleidsmedewerkers bij gemeenten en VNG.
- Twee kopieën van GEMMA Online, elk met een eigen doel (ARCHITECTURE.md van de repository, *Soorten wiki's*): `content/` is een gedeeltelijke werkkopie van de redactieomgeving, die je bewerkt en na akkoord publiceert; een volledige momentopname van de site hoort in `sources/` (laag 1, nooit bewerkt) en is voor andere wiki's bron of matchdoel. Andere wiki's lezen nooit `content/`; wat zij over GEMMA Online te melden hebben, komt als terugmelding, en die verwerk je hier in `content/`.
- Naamruimtes in scope: hoofdnaamruimte (0), `MediaWiki:` (8, o.a. zijbalk) en `Sjabloon:`/`Template:` (10) — zie `wiki.yaml` → `content.namespaces`. Namespace-aliassen: `Categorie:` = `Category:` (beide naamruimte 14), `Sjabloon:` = `Template:` (beide naamruimte 10) — steeds dezelfde pagina, twee namen.
- Alleen actuele pagina's overnemen bij een bulk-import: controleer de `{{Publicatie|...|Redactiestatus=...}}`-header; alleen `Actueel` bijwerken, `Gearchiveerd` overslaan. Dit is GEMMA-specifieke kennis, dus geen ingebouwd gedrag van `llmwiki pull` (dat kent geen Redactiestatus-veld) — geef het mee als generiek content-filter: `--skip-if-match 'Redactiestatus\s*=\s*Gearchiveerd'`. Een los aangehaalde `--titel` haalt altijd op, ongeacht status — dat is een expliciet verzoek, geen landingspagina-crawl.
- Categorie-lay-out (`content.layout: category` in `wiki.yaml`): nest de categoriemap ónder de naamruimte-map, bv. `content/main/Landingspagina/Wat is GEMMA.wiki`. `llmwiki pull --titel <naam>` plaatst automatisch bij precies één categorie, vraagt om `--categorie` bij meer dan één (nooit gokken — "Wat is GEMMA" heeft er bv. vier, waarvan twee statustracking zijn: `Actueel`, `SmartPublish-Watched`). `content/.categorie-voorrang.json` (git-getrackt, tool-beheerd, naast de naamruimte-mappen omdat het over de indeling van `content/` zelf gaat) onthoudt elke zo gekozen categorie; heeft een volgende, zelf ook ambigue pagina precies één categorie die al voorrang heeft, dan wordt die automatisch gebruikt zonder opnieuw te vragen — pas bij ≥2 voorrangscategorieën in dezelfde pagina wordt het weer een vraag. `llmwiki pull --categorieboom <naam>` haalt een hele (sub)categorieboom in één keer op, inclusief subpagina's (harde link: altijd mee, ongeacht hun eigen status/categorie) — plaatst puur op de crawl-tak, gebruikt `content/.categorie-voorrang.json` niet (geen ambiguïteit daar: de tak bepaalt de map), maar dupliceert nooit een titel die al elders bekend is (bv. via een eerdere `--titel`- of `--categorieboom`-pull) — die wordt overgeslagen en gemeld ("elders bekend"), niet verplaatst. Nog niet gebouwd: automatisch verplaatsen van een al bekende titel bij hercategorisatie op de site (bekende beperking).
- Staging (`gemma2-redactie.staging.wikixl.nl`, `wiki.yaml` → `doelen.staging`) is een periodiek ververste testkopie van productie, geen aparte bron: alleen gebruiken om de `wiki-sync-edit`-workflow te oefenen vóór publicatie naar het hoofddoel; niet zelf inhoudelijk bewerken alsof het de bron van waarheid is. `llmwiki pull --doel staging` schrijft daarom naar `.work/sync/staging/` en laat de werkkopie `content/` ongemoeid.
- Achtergrond: een oudere, los van deze monorepo werkende implementatie met dezelfde categoriehiërarchie-mapstructuur en bulk-pull-aanpak staat in `~/Documents/GitHub/GEMMA-wiki beheren/CLAUDE.md` — geen onderdeel van deze repository en niet als afhankelijkheid te gebruiken, puur ter referentie.

## Publiceren: push/pull of MCP

De AI kiest zelf de weg en noemt in één regel welke. De redacteur hoeft niet te kiezen. De eerste regel die past, geldt:

| Situatie | Weg |
|---|---|
| Verkennen, zoeken, geschiedenis, verschillen | MCP lezen; werkt MCP niet, dan `llmwiki pull` |
| Testen op staging | `pull` en publiceren met `--doel staging` |
| Verplaatsen, verwijderen, terugzetten, beveiligen, uploaden | MCP schrijven |
| De pagina staat in `content/`, of het gaat om meer dan één pagina, een sjabloon of de naamruimte `MediaWiki:` | `pull` en publiceren |
| Een kleine correctie (enkele regels) op één pagina die niet in `content/` staat | MCP schrijven |
| Al het andere | `pull` en publiceren |

**AKKOORD geldt voor beide wegen.** Vóór elke schrijfactie via MCP:

1. Toon wiki, paginatitel, actie en de verschillen (bij verwijderen of verplaatsen: wat er verdwijnt of waarheen het gaat).
2. Wacht op het letterlijke woord `AKKOORD` van de redacteur. Een ander antwoord is geen akkoord, en één akkoord geldt alleen voor wat getoond is.
3. Controleer dat de laatste revisie nog dezelfde is als die je toonde; anders opnieuw vanaf 1.
4. Voer uit, en leg vast: `uv run python -m llmwiki log-mcp --titel "<titel>" --actie <wijzigen|maken|verplaatsen|verwijderen|terugzetten|beveiligen|uploaden> --revisie <revisie-id, of - als die er niet is> --akkoord-woord AKKOORD`.
5. Stond de pagina in `content/` (kan alleen bij verplaatsen of verwijderen), haal haar dan opnieuw op of verwijder het bestand, en meld dat.

## Standaard Workflow

Gebruik skill `wiki-sync-edit` voor het bijwerken van pagina's (PULL → BEWERK → VALIDATE → PLAN → AKKOORD → PUBLISH). Dit is een sync-wiki: `content/` is een directe werkkopie van de externe site, geen curatiepijplijn.
