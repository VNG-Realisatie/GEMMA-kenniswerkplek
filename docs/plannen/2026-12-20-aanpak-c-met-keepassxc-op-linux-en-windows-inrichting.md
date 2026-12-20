# Aanpak C met KeePassXC op Linux en Windows: inrichting

Status (20 december 2026): blok 1 en 2 gebouwd en gecommit. `git-credential-keepassxc` is op de desktop gekoppeld; inloggen op redactie vanuit KeePassXC werkt, en `llmwiki mcp` haalt de inloggegevens daar vandaan.

Afgerond:

1. Gedaan: de items in KeePassXC kloppen; inloggen op staging werkt.
2. Gedaan: `whoami`, en een testpagina op redactie gemaakt en verwijderd via `llmwiki mcp`, met AKKOORD en `log-mcp`. Nog: de MCP-server eenmalig goedkeuren in een sessie in `wikis/gemma-online`.
3. Gedaan: gecommit op `development`, niet gepusht.
4. Gedaan: blok 3 (Windows-laptop) en blok 4 (opruimen op de desktop). De botwachtwoorden blijven ongewijzigd (besluit van de gebruiker, 20 december 2026).

## Doel

- Toegang tot GEMMA Online (redactie en staging) voor pywikibot en MCP op één plek: `wikis/gemma-online/wiki.yaml`.
- Geen inloggegevens in omgevingsvariabelen voor wie KeePassXC gebruikt; werkt op Linux en Windows zonder extra configuratiebestanden.
- Collega's zonder KeePassXC blijven met omgevingsvariabelen werken.

## Keuzes

- Gedeeld (adres, paden, MCP aan of uit) staat in git; persoonlijk (botaccount, toegangslaag) in KeePassXC.
- Ophalen met [`git-credential-keepassxc`](https://github.com/Frederick888/git-credential-keepassxc) (`get --raw`), dat de browserkoppeling van KeePassXC gebruikt. Eén koppeling per computer voor llmwiki, Git, RDP en eigen scripts; geen eigen implementatie van het protocol in llmwiki.
- Niet `secret-tool`: dat bestaat niet op Windows. Niet `keepassxc-cli`: die vraagt bij elke aanroep het hoofdwachtwoord.
- Afweging: het onderhoud van `git-credential-keepassxc` hangt aan één persoon (v0.14.4, oktober 2026), en het staat niet in de Fedora-pakketbron; installeren gaat met de kant-en-klare programma's van de releasepagina (*experimental*) of `cargo install`.

## Bron van de inloggegevens

1. KeePassXC via `git-credential-keepassxc`, als dat geïnstalleerd en gekoppeld is.
2. Anders de omgevingsvariabelen `GEMMA_<DOEL>_BOTUSER` enzovoort.
3. `LLMWIKI_GEHEIMEN=keepass` of `=omgeving` dwingt een bron af; dan volgt een fout in plaats van overstappen.

## `wiki.yaml`

`doelen` vervangt `site` en `test_targets`; `family` en `code` vervallen.

```yaml
key: gemma-online
type: sync
geheimen_voorvoegsel: GEMMA        # alleen voor omgevingsvariabelen
hoofddoel: redactie

doelen:
  redactie:                        # bron van waarheid
    server: https://redactie.gemmaonline.nl
    articlepath: /wiki
    scriptpath: ""
    mcp: schrijven                 # uit | lezen | schrijven
  staging:
    server: https://gemma2-redactie.staging.wikixl.nl
    articlepath: /wiki
    scriptpath: ""
    http_toegang: true             # extra inlogvraag vóór de wiki
    mcp: uit

content:
  layout: category
  namespaces: [0, 8, 10]
publish:
  approval: chat
```

## Items in KeePassXC

llmwiki zoekt op URL.

| Titel | URL | Inhoud |
|---|---|---|
| GEMMA redactie bot | `https://redactie.gemmaonline.nl` | botgebruiker en botwachtwoord |
| GEMMA staging bot | `https://gemma2-redactie.staging.wikixl.nl` | botgebruiker en botwachtwoord |
| GEMMA staging toegang server | `https://gemma2-redactie.staging.wikixl.nl` | gebruiker en wachtwoord van de toegangslaag |

- Botaccount: het item met `@` in de gebruikersnaam.
- Toegangslaag: het item met "toegang server" in de titel; zet bij dat item niet aan dat het alleen voor HTTP Basic Auth geldt, anders krijgt llmwiki het niet.
- Bij twijfel stopt llmwiki met de titels in de melding.
- llmwiki gebruikt `get --raw`: `get --json` geeft bij meer items op een adres alleen het eerste (gezien in de broncode van v0.14.4).

## MCP

`llmwiki mcp` leest `doelen`, haalt de inloggegevens op en start de MCP-server met de waarden alleen voor dat proces.

MCP is gelijkwaardig aan push/pull: elke schrijfactie vraagt AKKOORD en komt in `log.md`. De voorrangsregels staan in `wikis/gemma-online/AGENTS.md`.

Het setup-script vraagt wie GEMMA Online gebruikt ook naar KeePassXC, en installeert dan na een tweede vraag `git-credential-keepassxc` (vaste versie met controlegetal, `llmwiki keepass-instellen`).

## Wat verandert in de repo

| Bestand | Wordt |
|---|---|
| `families/gemmaonline_family.py` | vervalt; llmwiki maakt het bij het starten in `.work/` |
| `mediawiki-mcp.config.json` | vervalt; `llmwiki mcp` maakt het in `.work/` met alleen `${VAR}`-verwijzingen |
| `.mcp.json`, `.vscode/mcp.json`, `.cursor/mcp.json` | bevatten alleen nog de start van `llmwiki mcp` |

`wikis/_template` krijgt hetzelfde formaat en dezelfde MCP-bestanden. `workspace-check` stelt de registratie met `llmwiki mcp` voor.

## Per werkplek

- *Tools → Settings → Browser Integration → Enable browser integration* aan; een browser is niet nodig.
- `git-credential-keepassxc` installeren en eenmalig `git-credential-keepassxc configure` draaien; de koppeling in KeePassXC een naam geven en goedkeuren.
- Bouw kiezen: *minimal* of *full*. *Full* dwingt `strict-caller` af: dan moet je de aanroepers vóór `configure` toevoegen, en de Python van llmwiki wisselt van pad bij een Python-update. Daarom *minimal*, tenzij je de koppelsleutel met een YubiKey wilt versleutelen.

## Veiligheid

- Zonder bevestigingsvraag (*Browser Integration → Advanced → Never ask before accessing credentials*) kan elk gekoppeld programma de items voor een opgevraagd adres ophalen. Uitzetten geeft één vraag per item, met "Remember" daarna niet meer. De instelling geldt per computer.
- Een AI-agent met een shell kan de waarden via llmwiki opvragen; ze staan alleen niet meer in elke shell.
- KeePassXC op slot: llmwiki vraagt om ontgrendelen en wacht maximaal 60 seconden.

## Geheimen buiten KeePassXC

Twee afgeleide geheimen staan noodgedwongen als bestand op elke computer, niet in git:

| Wat | Waar | Intrekken |
|---|---|---|
| Koppelsleutel van `git-credential-keepassxc` met KeePassXC, onversleuteld (behalve met de YubiKey-optie) | configuratiemap in de gebruikersmap | de koppeling verwijderen in KeePassXC |
| Sessiecookie van pywikibot | `.work/pywikibot/` | bestand verwijderen of het botwachtwoord intrekken |

## Oude toegang opruimen

Na het opruimen staan de instellingen in `wiki.yaml` en de wachtwoorden in KeePassXC.

| Wat | Stand op 20 december 2026 | Actie |
|---|---|---|
| MCP-registratie voor `~/Documents/GitHub/GEMMA-sjablonen` in `~/.claude.json` | map bestaat niet meer | gedaan |
| MCP-registratie voor `~/Sync/AI-context` in `~/.claude.json` | map bestaat niet meer | gedaan |
| `~/.config/mediawiki-mcp/config.json` | gebruikt door die twee registraties en door `GEMMA-wiki beheren` | gedaan |
| `~/.pywikibot/` (`user-config.py`, `pywikibot.pwd`, sessiecookie) | llmwiki gebruikt het niet | gedaan |
| Exports `GEMMA_*` in `~/.bashrc` | gewone tekst, in elk proces zichtbaar | gedaan |
| MCP-registratie `mediawiki` voor `second-brain` in `~/.claude.json` | vervangen door `llmwiki mcp` | gedaan |
| Windows-laptop: `GEMMA_*` als omgevingsvariabelen van het account, `.pywikibot` en `.config\mediawiki-mcp` in de gebruikersmap | niet gecontroleerd | controleren en verwijderen |
| De huidige botwachtwoorden | stonden als gewone tekst op schijf | niet: besluit van de gebruiker, 20 december 2026 |

`GEMMA-wiki beheren` is de voorganger van `second-brain` (laatste commit 21 september 2026). De MCP- en pywikibot-scripts daarin werken na het opruimen niet meer. Dat is akkoord. Een deel van die map wordt later in `second-brain` samengevoegd; dat is een aparte klus, buiten dit plan. Overgenomen scripts gebruiken dan de toegang uit dit plan. Het opruimen raakt de map zelf niet.

## Blokken

| Blok | Model | Werk | Gebruiker | Handoff |
|---|---|---|---|---|
| 1 | Sonnet | Nieuw `wiki.yaml`-formaat, ophalen via `git-credential-keepassxc` en uit de omgeving, familiebestand bij het starten; `sync.py`, `workspace-check`, README, setup-scripts, tests | `git-credential-keepassxc` installeren en koppelen, nieuwe botwachtwoorden aanmaken, items in KeePassXC zetten | Ophalen van redactie en staging getest op de desktop |
| 2 | Sonnet | `llmwiki mcp`; `harness sync` laat de MCP-bestanden daarnaar wijzen | Claude Code herstarten | Lezen en schrijven via MCP getest |
| 3 | Sonnet | Controle op de Windows-laptop | Repo bijwerken, `uv sync`, `git-credential-keepassxc` installeren en koppelen, uitvoer van `llmwiki workspace-check` geven | Werkt op beide computers |
| 4 | Sonnet | Opruimen volgens *Oude toegang opruimen* | Elke verwijdering bevestigen; oude botwachtwoorden intrekken | Klaar |

## Naslag: toegang tot GitHub

Valt buiten dit plan. `git` is het programma en protocol voor de repository, GitHub de samenwerkdienst (pull requests, issues), en `gh` een apart programma om GitHub vanaf de terminal te bedienen.

| Toegang | Inloggen met |
|---|---|
| GitHub in de browser | browserlogin |
| `git pull` en `push` via `git@github.com:…` | SSH-sleutel |
| `gh` in de terminal | eigen token, ook als het inloggen via de browser ging; nooit de SSH-sleutel |

- De regels `credential.https://github.com.helper` in `~/.gitconfig` zet `gh` zelf. Ze gelden alleen als `git` een `https://`-adres gebruikt.
- `git-credential-keepassxc` werkt voor Git alleen via HTTPS. Met SSH kan de sleutel in KeePassXC via de ingebouwde SSH-agent; dat heeft de voorkeur.
- Stand op 20 december 2026: het token van `gh` is ongeldig. AI-assistenten gebruiken `gh` voor pull requests en issues; opnieuw inloggen met `gh auth login -h github.com`. Wie `gh` niet gebruikt, kan uitloggen en de twee regels verwijderen.
