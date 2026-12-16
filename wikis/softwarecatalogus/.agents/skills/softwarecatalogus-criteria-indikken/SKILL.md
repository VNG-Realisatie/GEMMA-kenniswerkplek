---
name: softwarecatalogus-criteria-indikken
description: Dik de acceptatiecriteria van een pakket PvE-eisen van de softwarecatalogus (zoals Organisatie, PvE 63–71) in tot één kort, gelijkwaardig voorstel, met testregels per criterium, vragen en een tabel oud → nieuw. Gebruik wanneer de redacteur vraagt acceptatiecriteria in te dikken, samen te voegen, te ontdubbelen of testbaar te maken, of om een testopzet vraagt.
metadata:
  kind: capability
  scope: wiki
  requires-tools: "llmwiki python:tools/dekking.py python:tools/dossier.py python:tools/nummeren.py python:tools/testdatabase.py"
  reads: "specificaties, werkwijze/informatiemodel, werkwijze/indikken"
  writes: "werkwijze/indikken, todo"
---

# Acceptatiecriteria indikken

**Doel:** dezelfde eisen, zo kort mogelijk en zonder dubbeling, in één voorstel per pakket. De bouwer bouwt op het criterium, de product owner beoordeelt het, de tester volgt de testregels eronder.

- **Invoer:** een pakket uit [pakketten.py](../../../tools/pakketten.py). Noemt de redacteur één eis, stel dan haar pakket voor. De testbevindingen zijn al verwerkt ([plan](../../../werkwijze/plannen/2026-12-16-acceptatiecriteria-indikken.md#stappen-per-pakket)); zo niet, meld dat en stop.
- **Uitvoer:** `werkwijze/indikken/<sleutel>.md`, volgens het [sjabloon](#sjabloon). De specificatie wijzigt niet.

## Stappen

1. **Voorbereiden** (laag): draai `uv run python tools/nummeren.py --controleer` (bij een fout: melden en stoppen) en `uv run python tools/dossier.py <sleutel>`. Lees het dossier helemaal, en in de eisen zelf de omschrijving, conflicten en open vragen. Noteer wat het dossier miste.
2. **Toetsen** (hoog), vóór het schrijven; zie Toetsen.
3. **Ordenen** (hoog): zet de handelingen in de volgorde van de gebruiker en cluster ze per rol en onderwerp, over de eisen heen. Een handeling die in meer eisen staat, wordt één criterium.
4. **Schrijven** (hoog): zet elk cluster meteen in het bestand, met zijn testregels, vragen en rijen oud → nieuw. Behoud antwoorden van de product owner die er al staan.
5. **Controleren** (hoog):
   - *Bouwer:* leg elk origineel criterium naast het nieuwe. Bouwt hij hetzelfde? Let op voorwaarden, uitzonderingen, rollen, aantallen en wat niet mag.
   - *Tester:* is elk punt dat niet automatisch is, te zien in een testregel? Klopt elk resultaat met de testdatabase en met wat eerdere testregels wijzigden?
   - *Product owner:* leest het als een eis, en kan er nog iets weg?
   - Draai `uv run python tools/testdatabase.py`, `uv run python -m llmwiki lint` en `uv run python tools/dekking.py`.
6. **Voorleggen** (laag): aantallen, wat vervalt, wat is aangevuld, en alle vragen, te beantwoorden zonder het bestand. Verwerk elk antwoord van de redacteur in de criteria en testregels, en haal de vraag weg uit *Bij dit voorstel*; wat op een ander wacht, staat onder *Wacht op de product owner*. Commit niet. Overnemen in de specificatie is een aparte stap, na besluit van de redacteur ([Specificaties](../../../werkwijze/regels/specificaties.md#acceptatiecriteria)).

## Toetsen

Zoek actief, in de bron zelf:

- **[GIV-Gemeenten](../../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md):** relaties, regels (R1, R2, …), verplichte gegevens, aantallen, waarden en "verandert nooit".
- **Andere eisen** over dezelfde handeling, ook buiten het pakket, en de andere voorstellen in `werkwijze/indikken/`: tegenspraak, dubbele of ontbrekende gevolgen.
- **[Autorisatiematrix](../../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten):** mag en ziet de rol alles wat de handeling vraagt?
- **Wat overal geldt:** UX 88 met zijn richtlijnen ([formulieren](../../../specificaties/eisen/ux-formulier-richtlijnen.md), [vormgeving](../../../specificaties/eisen/ux-vormgeving.md)), 89, 90, 92, 102, API (104–107) en data-migratie (30). Een criterium noemt alleen een afwijking.
- **Wensen:** welke eisen in en buiten het pakket prioriteit Wens hebben, en welke criteria daarop steunen. Geef per wens advies in de tabel *PvE-eisen en wensen*: *los te trekken* (niets steunt erop), *los te trekken met reparatie* (noem de reparatie) of *verweven* (eruit halen laat gaten in eisen of het GIV-Gemeenten; noem welke). Een verweven wens krijgt in de kolom Prioriteit *Wens (advies: Eis)*.
- **De handeling zelf:** wie, wanneer niet, wijzigen of annuleren, bericht, ontbrekende of dubbele gegevens.

Los niets stil op. Elk punt krijgt één uitkomst:

- **ligt al vast:** verwerk het, met de bron bij *Aangevuld*;
- **open of in tegenspraak:** een vraag met advies; stel een vraag uit een ander voorstel niet opnieuw;
- **hoort elders:** een todo in `todo.md`.

## Criterium

1. **Eén handeling** van één persoon op één moment; de naam is de handeling (*Ingangsdatum kiezen*). Daarna één zin die de handeling noemt, en waar het kan een lijst met wat de rol kan en wat de catalogus doet of toont. Elk lijstpunt voegt iets toe dat los van de andere te begrijpen is; een regel die voor het hele criterium geldt, staat als zin na de lijst. Geen gegeven / als / dan.
2. Een regel die altijd geldt, staat bij de handeling waar de gebruiker haar merkt.
3. Het staat op zichzelf (geen "zie 64") en elk gevolg staat er één keer. Noem een eigenschap met het ding waar zij bij hoort: *het ondersteuningsniveau van een koppeling*.
4. *(automatisch)* achter wat niet op een scherm te zien is; de bouwer toont het aan met een testrapport.
5. Van tekst op het scherm alleen de plaats en de [maximale lengte](../../../specificaties/eisen/ux-formulier-richtlijnen.md#teksten); de woorden past VNG zelf aan.
6. Code C1, C2, … over het hele pakket, na het voorleggen niet hernummeren. Verwijs met naam en code, *Inloggen (C7)*, ook bij originele criteria, *Ingangsdatum (65-O10)*; een vraag noemt alleen de codes, achter haar titel.
7. Termen uit [Begrippen](../../../specificaties/informatiemodel%20en%20begrippen/begrippen.md) en het GIV-Gemeenten. *Bouwer* realiseert de catalogus; *leverancier* is alleen een soort organisatie.
8. Markeer elke PvE-wens expliciet: *(wens)* achter het PvE-nummer in de kop van het cluster en bij *Dekt*, achter de naam van een criterium dat uit een wens komt, en achter een lijstpunt dat uit een wens komt of op een wens buiten het pakket steunt, met het nummer: *(wens: Aanbod 16)*. Zo blijft zichtbaar wat vervalt als de wensen eruit gaan.
9. Vervallen kan alleen wat dubbel is, bij een eis buiten het pakket staat of waarover een besluit bestaat; noem welke.

## Testregels

1. `<account>: <wat je doet> → <wat je ziet>`: één handeling en één resultaat per regel, ook voor wat niet mag. De rol staat in het criterium. Een testregel voegt nooit een eis toe.
2. Schermlabels schuingedrukt en letterlijk uit [UX-teksten](../../../specificaties/eisen/ux-teksten.md). Is een label los niet te begrijpen, stel dan voor het te wijzigen.
3. Accounts en gegevens uit de [testdatabase](../../../specificaties/testdatabase/testdatabase.md). Vul je haar aan in de bron, [testdatabase.yaml](../../../werkwijze/testdatabase/testdatabase.yaml), en draai `uv run python tools/testdatabase.py render`; die controleert haar tegen het GIV-Gemeenten en de testregels van alle voorstellen. Een nieuw account of persoon krijgt een voornaam, die nog niet in de testdatabase staat.
4. Weinig stappen: laat een realistisch geval (een overname) door zoveel mogelijk criteria lopen, met ingrijpende handelingen zo laat mogelijk. Van varianten die er hetzelfde uitzien, één. Wachttijd: controleer bij de volgende testronde.
5. Niet opnieuw testen wat een ander pakket al test of wat [overal geldt](../../../specificaties/testdatabase/testdatabase.md#tests-die-overal-gelden).
6. Niet op het scherm te zien en niet al *(automatisch)*: `Testrapport: <wat de bouwer aantoont>`. Nog niet te testen: één regel met de reden.

## Sjabloon

```markdown
# <Pakket> (PvE <nrs>)

<Wie doet wat en waarom, in één of twee zinnen.>

## PvE-eisen en wensen

De eisen van het pakket, en de wensen buiten het pakket waarop een criterium steunt.

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| <nr> | <titel> | Eis | <1, 2> | |
| <nr> | <titel> | Wens | <C3, C7> | <los te trekken / los te trekken met reparatie: …> |
| <nr> | <titel> | Wens (advies: Eis) | <C5> | <verweven: …> |

## Acceptatiecriteria

Een criterium is de eis, voor bouwer en product owner. De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../../specificaties/testdatabase/testdatabase.md) en de labels uit [UX-teksten](../../specificaties/eisen/ux-teksten.md).

### 1. <Onderwerp> (<rol>; PvE <nr>, <nr> (wens))

Dekt: <titel (PvE nr)>, <titel (PvE nr, wens)>.

#### C1 <Handeling>

<Eén zin die de handeling noemt:>

- <gevolg>;
- <gevolg> *(automatisch)*;
- <gevolg> *(wens: <eis>)*.

<Regel die voor het hele criterium geldt, als die er is.>

<dl><dd><small><em>Test</em>

- <Account>: <wat je doet> → <wat je ziet>
- <Account>: <wat je doet> → <wat je ziet>

</small>
</dd></dl>

#### C2 <Handeling>

<Eis.>

<dl><dd><small><em>Test:</em> <waarom dit nog niet te testen is>.</small></dd></dl>

## Bij dit voorstel

Voor de product owner; vervalt na akkoord. Voorstel van <datum> bij de [specificatie](<link>): <n> eisen, van <x> naar <y> criteria in <n> clusters.

### Wacht op de product owner

- **<Onderwerp> (C1).** <Wat open is, en waarop het wacht.>

### Vragen die de bouw blokkeren

1. **<Onderwerp> (C1).** <Vraag, met in één zin wat onduidelijk is.>
   - Advies: <advies, zo nodig met één zin waarom>.

### Vragen waarbij de bouw met het advies verder kan

2. <idem>

### Aangevuld uit andere eisen en het GIV-Gemeenten

| Aanvulling | Bron |
|---|---|

### Getoetst aan

| Waaraan | Uitkomst |
|---|---|

### Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| <naam (63-O1)>, <naam (64-O2)> | <naam (C1)>; <wat vervalt, met de reden> |
```
