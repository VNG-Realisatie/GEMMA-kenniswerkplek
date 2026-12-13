# Plan: aansluiting van een koppeling

## Context

Bij het beoordelen van [Gebruik 41](../../specificaties/eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling) (blok 3 van het [plan impact GIV-Gemeenten](2026-12-12-impact-giv-gemeenten-op-de-eisen.md)) bleek dat een koppeling met hoogstens één standaardversie niet past: afnemers gebruiken op dezelfde koppeling verschillende standaarden en versies, een intermediair vertaalt tussen standaarden, versies en protocollen, of van een standaard naar maatwerk, en aanbieders voegen gegevens buiten de standaard toe. De redacteur koos (2026-12-13) voor één koppeling per kanten, richting en intermediair (R10 blijft), met per kant een aansluiting die zegt hoe die kant gegevens uitwisselt, en een gebruik dat zegt wat de afnemer zelf heeft gebouwd.

## Besluiten van de redacteur (2026-12-13)

- **Aansluiting.** Definitie: de manier waarop een applicatie of buitengemeentelijke voorziening aan één kant van een koppeling gegevens uitwisselt: met welk protocol, volgens welke standaardversies, en of daarbij ook gegevens buiten een standaard worden uitgewisseld (maatwerk). Zonder intermediair wisselen de twee kanten rechtstreeks uit en hebben ze één gezamenlijke aansluiting; met een intermediair heeft elke kant een eigen aansluiting op de intermediair, die tussen beide vertaalt (standaard, versie, protocol, of standaard naar maatwerk).
- **Vorm.** Aansluiting is een eigen objecttype: Koppeling *heeft aansluiting* Aansluiting, één (zonder intermediair, Kant *beide*) of twee (met intermediair, Kant *links* en *rechts*). Aansluiting heeft Kant, Protocol (0..\*), Maatwerk (ja/nee) en Beschrijving maatwerk (verplicht bij maatwerk), en *ondersteunt* Standaardversie (0..\*). Protocol verhuist van Koppeling naar Aansluiting; Koppeling houdt richting, intermediair, *wisselt uit* Bedrijfsobject en Toelichting.
- **Namen (keuze A).** Aansluiting *ondersteunt* Standaardversie (terug *wordt ondersteund door*), opvolger van Koppeling *implementeert* Standaardversie; Gebruik *implementeert* Standaardversie (terug *wordt geïmplementeerd door*), nieuw.
- **Meer standaardversies** bij een aansluiting: zij werkt met elk ervan, als alternatief (StUF-ZKN 3.10 of 3.20) of samen (StUF-BG en StUF-ZKN). Welke een afnemer gebruikt, staat bij haar gebruik.
- **Gebruik.** Een gebruik van een koppeling heeft dezelfde vorm als een aansluiting, zonder kant: *implementeert* Standaardversie (0..\*), Protocol (0..\*) en Maatwerk (ja/nee); niets ingevuld is *onbekend*. Alleen bij een gebruik van een koppeling. De afnemer houdt dat zelf bij, ook als een aanbieder registratiebeheerder is. Zij kiest vrij, ook een versie of protocol dat de koppeling niet ondersteunt.
- **Wie de aansluitingen vastlegt (R3).** Alleen een betrokken aanbieder die zekerheid geeft (links, rechts of intermediair); bij een buitengemeentelijke voorziening de aanbieder aan de andere kant of van de intermediair. Een afnemer legt geen aansluiting vast. Voordat een aanbieder dat doet, toont de koppeling de standaardversies en protocollen van de gebruiken als *alleen in gebruik*, met het aantal afnemers.
- **Zekerheidsniveau.** Geldt voor de koppeling met haar aansluitingen, niet per standaardversie. Een aanbieder die een verouderde versie niet meer ondersteunt, haalt haar weg uit de aansluiting; elke aanbieder die zekerheid geeft, mag versies toevoegen en verwijderen, zonder conflict: een versie werkt alleen als alle kanten haar ondersteunen. De afnemers die de versie implementeren en de andere betrokken aanbieders krijgen een signaal; het gebruik blijft staan, de versie wordt *alleen in gebruik*.
- **Maatwerk.** Een aanbieder kan een maatwerkkoppeling aanbieden (aansluiting zonder standaardversie, met maatwerk), wat bij intermediairs veel voorkomt; maatwerk kan ook een uitbreiding op een standaard zijn, waarbij een koppeling met een andere applicatie terugvalt op de standaard (een andere koppeling).
- **Formulieren.** De afnemer registreert zo eenvoudig mogelijk (kanten, richting, intermediair, haar standaard of *weet ik niet*, gebruiksstatus; de rest optioneel); de aanbieder vult de aansluitingen aan als hij zekerheid geeft, met de versies uit de gebruiken klaar om over te nemen; een aanbieder kan een koppeling opvoeren met zekerheidsniveau en aansluitingen. De schetsen staan in de chat van 2026-12-13 en worden criteria in Gebruik 40 en 41.
- **Migratie.** Het transportprotocol en de standaardversie uit de registratie van een afnemer gaan naar haar gebruik, met Maatwerk ja als er geen standaardversie is; het type (`norm`, `custom`, `unknown`) wordt niet gemigreerd, omdat het daaruit volgt; niets wordt samengevoegd. Gemigreerde koppelingen hebben geen aansluiting tot een aanbieder zekerheid geeft.

## Open

- Besloten (2026-12-13): wie zekerheid geeft (opvoeren of aanvullen), legt per kant minstens één standaardversie of maatwerk vast: de aanbieder legt uit hoe de koppeling werkt. Bij een buitengemeentelijke voorziening, die geen aanbieder of account heeft, legt de aanbieder aan de andere kant of van de intermediair haar aansluiting vast (R17).
- Besloten (2026-12-13): de keuzelijst aan de kant van een buitengemeentelijke voorziening komt uit de GEMMA, waar de voorziening een applicatieservice realiseert die een standaard realiseert (32 van de 52 voorzieningen); de import vat dat samen tot Buitengemeentelijke voorziening *realiseert* Standaard. Een koppeling die naar een applicatieservice verwijst, kan later, als wens; als filter gebruikt de catalogus applicatieservices al (Referentiearchitectuur 74).
- Besloten (2026-12-13): het filter op standaarden van Aanbod 1 toont ook applicaties die een standaard via een intermediair ondersteunen, expliciet gemarkeerd met de intermediair. Een afnemer en een aanbieder kunnen bij een koppeling een standaardversie kiezen die een kant niet als ondersteund opgaf, omdat applicaties die afnemers registreerden vaak onvolledig zijn.

## Gevolgen

| Plek | Wat |
|---|---|
| Model (`aanbod.yaml`, `gebruik.yaml`, `referentiearchitectuur.yaml`, `pagina.yaml`) | Aansluiting met attributen en relaties, waardenlijst Kant; Protocol weg bij Koppeling; *implementeert* van Koppeling wordt *ondersteunt* van Aansluiting; Gebruik *implementeert*, Protocol, Maatwerk; regels R3, R15 en Zekerheidsniveau bijgewerkt, nieuwe regels voor de aansluitingen en het gebruik van een koppeling; definitie Standaardversie; Wijzigingen-rij |
| `tools/informatiemodel.py`, `tools/archi_export.py`, tests | Render, platen, export |
| Eisen | Gebruik 40, 41, 42 (maatwerk telt per gebruik), 45; API 106, 107; Referentiearchitectuur 72 (export), 73 (import leidt *realiseert* af); Aanbod 1 (open) |
| Data-migratie | Data-migratie 30 en de omzetting (transportprotocol, standaardversie, type) |
| Overig | Begrippen, `docs/issues.md` (#55), procesplaat Gebruik |

## Werkwijze

| Blok | Wat | Denkniveau | Model |
|---|---|---|---|
| 1 | Model volgens de besluiten; `informatiemodel.py render`, `render --controleer`, pytest, Archi-export. Het open punt over verplichte aansluitingen voorleggen. | Hoog | Opus 5.5 |
| 2 | Eisen, data-migratie en overige plekken volgens *Gevolgen*; `llmwiki lint`, `validate --schema page`. | Middel | Opus 5.5 of Sonnet 5.5 |
| 3 | Redacteur leest Gebruik 40 en 41 en Data-migratie 30; handoff en commit. | Middel | Sonnet 5.5 |

Blok 1 en 2 in deze Sessie als de context het toelaat.

## Handoff

Gedaan (2026-12-13): besluiten hierboven; blok 1 (model, render, pytest, Archi-export in `.work/archi-export/`: Aansluiting nieuw, *heeft aansluiting*, *ondersteunt*, Gebruik *implementeert* en Buitengemeentelijke voorziening *realiseert* Standaard nieuw, Koppeling *implementeert* vervalt); blok 2 (Gebruik 40, 41, 42, 45; Referentiearchitectuur 72, 73; API 104, 106, 107; Toegangsbeveiliging 79 met Wijzigingen-rij; Data-migratie 30 en de omzetting; Begrippen). Blok 3 af (2026-12-13): vragen in de chat beantwoord; het type wordt niet gemigreerd, Maatwerk volgt uit het ontbreken van een standaardversie. Het plan is afgerond.
