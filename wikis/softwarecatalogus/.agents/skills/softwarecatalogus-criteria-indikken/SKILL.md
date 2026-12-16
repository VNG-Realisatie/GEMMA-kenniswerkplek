---
name: softwarecatalogus-criteria-indikken
description: Dik de acceptatiecriteria van een pakket samenhangende PvE-eisen van de softwarecatalogus (zoals Organisatie, PvE 63–71) in tot één kort document waar de bouwer op bouwt, de tester met zo min mogelijk stappen mee test en de product owner op beoordeelt, gelijkwaardig aan het origineel en getoetst op consistentie en compleetheid, met testgevallen, een tabel oud → nieuw en vragen. Gebruik wanneer de redacteur vraagt acceptatiecriteria van een pakket, onderwerp of eis in te dikken, samen te voegen, te ontdubbelen of testbaar te maken, of om een testopzet vraagt.
metadata:
  kind: capability
  scope: wiki
  requires-tools: "llmwiki python:tools/dekking.py python:tools/dossier.py python:tools/nummeren.py"
  reads: "specificaties, werkwijze/informatiemodel, werkwijze/indikken"
  writes: "werkwijze/indikken, todo"
---

# Acceptatiecriteria indikken

**Doel:** dezelfde eisen, zo kort mogelijk, in één document per pakket, zonder dubbeling.

| Wie | Doet | Heeft nodig |
|---|---|---|
| Bouwer | Realiseert de softwarecatalogus en zet de test klaar | Volledige criteria: wat de catalogus doet |
| Tester | Test op het scherm; is de bottleneck | Zo min mogelijk stappen, alles voorbereid |
| Product owner | Is verantwoordelijk voor een complete set eisen en criteria, en accepteert of niet op basis van de testuitslagen | Een logisch geordend geheel, te beoordelen zonder toelichting |

**Kern van de opzet:** een criterium is één handeling, met wat de catalogus dan doet of toont. Een cluster is een reeks handelingen van één rol over één onderwerp, en tegelijk één teststap: de tester loopt de criteria van boven naar beneden af. Wat de bouwer maakt en wat de tester controleert, staat er daardoor één keer.

**Invoer:** een pakket uit [pakketten.py](../../../tools/pakketten.py), met zijn sleutel (`organisatie`, `gebruik`, …). Noemt de redacteur één eis, stel dan het pakket voor waar zij bij hoort. **Uitvoer:** één voorstel per pakket in `werkwijze/indikken/<sleutel>.md`. De specificatie wijzigt niet. De testbevindingen van het pakket zijn dan al tegen de criteria gehouden en verwerkt ([plan, Stappen per pakket](../../../werkwijze/plannen/2026-12-16-acceptatiecriteria-indikken.md#stappen-per-pakket)); is dat niet gebeurd, meld dat en stop.

**Vaste delen**, voor alle pakketten:

- Wat overal geldt: UX 88 met zijn richtlijnen ([formulieren](../../../specificaties/eisen/ux-formulier-richtlijnen.md), [vormgeving](../../../specificaties/eisen/ux-vormgeving.md)), 89, 90, 92 (publieke formulieren), 102 en de autorisatiematrix van 79. Een criterium herhaalt dat niet; het noemt alleen een afwijking.
- [Testset](../../../werkwijze/indikken/testset.md): organisaties, accounts en software.
- Vorm: [PvE 65](../../../werkwijze/indikken/pve-65.md) is het voorbeeld; het dateert van vóór de testset en de tests die overal gelden.

## Stappen

1. **Nummers controleren** (laag): `uv run python tools/nummeren.py --controleer`. De originele criteria heten in het voorstel *63-O1*. Ontbreekt een nummer of komt het dubbel voor, meld dat en stop.
2. **Dossier maken** (laag): `uv run python tools/dossier.py <sleutel>` schrijft in `.work/` de originele criteria, de elementen, relaties en regels van het GIV-Gemeenten, de verwijzingen van en naar andere eisen en de rijen van de autorisatiematrix. Lees het helemaal. Lees daarna in de eisen zelf wat het dossier niet heeft: omschrijving, conflicten en open vragen. Noteer wat het dossier miste, voor het beslismoment na pakket 1.
3. **Toetsen op consistentie en compleetheid** (hoog): zie Toetsen. Doe dit vóór het herschrijven.
4. **Ordenen** (hoog): bepaal de handelingen, zet ze in de volgorde waarin de gebruiker ze doet en cluster ze per rol en onderwerp, over de grenzen van de eisen heen. Komt een handeling in meer eisen voor, maak er één criterium van. Hang elk gevolg en elke regel uit het origineel bij de handeling waar de gebruiker het ziet.
5. **Schrijven** (hoog) volgens de schrijfregels en de opbouw. Zet elk cluster meteen in het bestand, met zijn vragen en zijn rijen in de tabel oud → nieuw. Bestaat het bestand al: lees het eerst en behoud de antwoorden van de product owner.
6. **Controleren** (hoog), over het hele pakket.
   - *Bouwer:* leg elk origineel criterium naast de nieuwe. Zou een bouwer met alleen de nieuwe criteria hetzelfde bouwen? Let op voorwaarden, uitzonderingen, rollen, aantallen en wat juist niet mag. Staat er iets alleen bij *Test*, zet het dan in het criterium.
   - *Tester:* is elk punt dat niet automatisch is, te zien in een van de testgevallen? Kan er nog een stap, sessie of wachttijd weg?
   - *Product owner:* leest het als een eis, niet als een testscript?
   - *Lengte:* schrap wat dubbel staat of niets toevoegt.
   - Draai `uv run python -m llmwiki lint` en `uv run python tools/dekking.py`.
7. **Voorleggen** (laag): de aantallen, wat automatisch wordt getest, wat vervalt, wat is aangevuld en de vragen, te beantwoorden zonder het bestand; alle vragen van het pakket in één keer. Overnemen in de specificatie is een aparte stap, na besluit van de redacteur, volgens [Specificaties](../../../werkwijze/regels/specificaties.md#acceptatiecriteria).

## Toetsen

Zoek actief, niet alleen wat tijdens het schrijven opvalt. Lees de bron zelf, niet alleen zoekresultaten.

| Waaraan | Waarop letten |
|---|---|
| [GIV-Gemeenten](../../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md): de elementen uit de rij *Informatiemodel* | Alle relaties en regels (R1, R2, …) van die elementen, verplichte gegevens, aantallen, waarden en "verandert nooit" |
| De eisen van het pakket onderling, en de eisen daarbuiten waarnaar zij verwijzen of die naar hen verwijzen; zoek ook op de handeling | Dezelfde handeling anders beschreven, dubbele of ontbrekende gevolgen |
| Autorisatiematrix ([Toegangsbeveiliging 79](../../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)) | Mag en ziet de rol alles wat de handeling vraagt? |
| Wat overal geldt (zie Vaste delen) | Wijkt de handeling af, of herhaalt een origineel criterium wat overal al geldt? |
| Algemene eisen: UX (88), logging (90), API (104–107), data-migratie (30) | Wat daar al geldt voor deze handeling |
| De handeling zelf | Wie mag het, wanneer niet, wijzigen of annuleren, wie krijgt bericht, wat als gegevens ontbreken of dubbel zijn? |

Per punt één uitkomst:

- **Ligt al vast** in een andere eis of het GIV-Gemeenten: verwerk het in het criterium en noem het met de bron bij *Aangevuld*.
- **Open of in tegenspraak**: een vraag met een advies. Eerst wat de bouw blokkeert, dan waar de bouw met het advies verder kan. Voeg vragen over hetzelfde onderwerp samen.
- **Hoort bij een andere eis, het GIV-Gemeenten of een ander functiegebied**: een todo in `todo.md`, niet oplossen.

Geldt een antwoord van de product owner voor meer eisen dan die van het pakket, noem dan de eis waar het thuishoort. Een origineel criterium dat onder iets valt dat overal geldt, staat in de tabel oud → nieuw met die eis.

Los niets stil op. Vergelijk ook met de voorstellen van andere pakketten in `werkwijze/indikken/`: stel een vraag die daar al staat niet opnieuw, maar verwijs ernaar.

## Schrijfregels

1. **Criterium = handeling:** een "kleinst mogelijke eenheid van werk, uitgevoerd door één persoon of machine op één plek op één moment" ([GEMMA](../../../../../sources/raw/2026-vng-gemma-proceshierarchie.md)), zoals kiezen, vastleggen, bekijken, opzoeken of inloggen.
2. **Vorm:** de naam is de handeling (*Ingangsdatum kiezen*). Daarna in gewone zinnen wat de rol kan en wat de catalogus doet of toont, met een lijstje bij meer dan twee gevolgen. Geen gegeven / als / dan: dat leest als een testgeval.
3. Een regel die altijd geldt, los van een handeling, is een punt bij de handeling waar de gebruiker haar merkt.
4. Elk criterium staat op zichzelf (geen "zie 64" of "deze beperking") en elk gevolg staat er één keer. Noem een eigenschap altijd met het ding waar zij bij hoort: *het ondersteuningsniveau van een koppeling*, niet *het ondersteuningsniveau*.
5. *(automatisch)* achter een punt dat niet op een scherm te zien is (ID, opslag, API, rechten buiten het scherm, "geen enkele …"). De bouwer toont het aan met een testrapport.
6. Tekst op het scherm: noem de plaats en de maximale lengte, niet de woorden; die past VNG zelf aan. Plaats en lengte: [Formulieren en invoer](../../../specificaties/eisen/ux-formulier-richtlijnen.md#teksten); ontbreekt de lengte, stel een vraag.
7. Code (A1, A2, …, doorgenummerd over het pakket) plus een korte, unieke naam. Na het voorleggen niet hernummeren. Verwijs altijd met naam en code: *E-mailadres al bekend (A3)*, ook bij originele criteria en andere eisen.
8. Eenvoudig Nederlands, met de termen uit [Begrippen](../../../specificaties/informatiemodel%20en%20begrippen/begrippen.md) en het GIV-Gemeenten. *Bouwer* is wie de catalogus realiseert; *leverancier* is alleen een soort organisatie in de catalogus.

Vervallen kan alleen wat dubbel is, bij een eis buiten het pakket staat (noem welke) of waarover een besluit bestaat (noem het). Verzin geen antwoord op een open punt.

## Testen met weinig stappen

- **Testgevallen:** zo min mogelijk, samen dekkend. Kies realistische gevallen die het PvE of de praktijk noemt (een overname van een leverancier, een gemeentelijke herindeling), geen kunstmatige combinatie om een stap te sparen.
- **Testgegevens:** gebruik de [testset](../../../werkwijze/indikken/testset.md) en noem alleen wat een geval extra nodig heeft; ontbreekt iets dat meer pakketten gebruiken, zet het dan in de testset. Wat overal geldt, wordt niet per pakket opnieuw getest ([Tests die overal gelden](../../../werkwijze/indikken/testset.md#tests-die-overal-gelden)), alleen een afwijking. Kies de gegevens zo dat een geval zoveel mogelijk criteria toont. De bouwer zet alles klaar en doorloopt de test eerst zelf; de tester voert alleen in wat hij test.
- **Niet herhalen** wat de tester moet zien: noem per geval de gegevens, de keuzes en de criteria die hij doorloopt.
- **Sessies:** één per rol, naast elkaar open in eigen browserprofielen, in plaats van in- en uitloggen. Combineer rollen in één account en laat een sessie weg als de test daardoor niet minder zegt.
- **Wachttijd** (een datum, een e-mail): controleer bij de volgende testsessie.
- **Varianten** die er op het scherm hetzelfde uitzien: de tester ziet er één, de rest is automatisch. Een variant met andere velden, keuzes of meldingen ziet hij wel.
- **Doorlopende gevallen:** laat een testgeval waar dat kan door meer clusters lopen, met dezelfde organisaties en accounts (aanmelden, beoordelen, inloggen). Wat in een ander pakket al wordt getest, niet nog eens.

## Opbouw van het bestand

```markdown
# <Pakket> (PvE <nrs>)

<Wie doet wat en waarom, in één of twee zinnen; alleen begrippen die nodig zijn.>

## Acceptatiecriteria

### 1. <Onderwerp> (<rol>)

Dekt: <titel (PvE nr)>, <titel (PvE nr)>.

**A1 <Handeling>.** <Wat de rol kan en wat de catalogus dan doet of toont.>

**A2 <Handeling>.** <Wat de catalogus toont:>

- <gevolg>;
- <gevolg> *(automatisch)*.

## Test

De bouwer zet klaar: de [testset](testset.md), en <wat de gevallen extra nodig hebben>.

<Eén tabel per reeks clusters die de tester achter elkaar doorloopt, met hoogstens drie gevallen; bij meer dan één reeks elk met een kop `### <Reeks>`.>

| | <Geval 1> | <Geval 2> |
|---|---|---|
| <Gegevens> | | |
| Kies | | |
| Doorloop | <sessie: criteria> | <sessie: criteria> |

## Bij dit voorstel

Voor de product owner; vervalt na akkoord. Voorstel van <datum> bij de [specificatie](<link>): <n> eisen, van <x> naar <y> criteria in <n> clusters, te testen met <n> gevallen en <n> sessies.

**Vragen die de bouw blokkeren**

1. **<Onderwerp>.** <Wat onduidelijk is, zich tegenspreekt of ontbreekt.> <Vraag.> Advies: <advies>. Raakt: <korte naam (A1)>.

**Vragen waarbij de bouw met het advies verder kan**

2. <idem>

**Aangevuld uit andere eisen en het GIV-Gemeenten**

| Aanvulling | Bron |
|---|---|

**Getoetst aan**

| Waaraan | Uitkomst |
|---|---|

**Van oud naar nieuw**

| Oud | Nieuw |
|---|---|
| <korte naam (63-O1)>, <korte naam (64-O2)> | <korte naam (A1)>; <wat vervalt, met de reden> |
```

## Afsluiten

Commit niet: de redacteur beoordeelt eerst het resultaat. Meld dat het voorstel nog niet is gecommit en geef advies voor de volgende stap (repository-Rules, Afsluiten en overdragen). Vraagt de redacteur daarna om een commit: prefix `add:` (nieuw) of `update:` (bijgesteld), controle met `uv run python -m llmwiki commit-check`.
