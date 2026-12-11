# Plan: GIV-Gemeenten als zuiver conceptueel model (MIM niveau 2), met een plaat en een plek voor vastleggingsafspraken

## Context

Het model in `werkwijze/informatiemodel/*.yaml` (gerenderd naar `specificaties/informatiemodel en begrippen/giv-gemeenten.md`) mengt twee MIM-niveaus. Naast de begrippen van het domein bevat het keuzes over vastlegging: een soort als attribuut met een waardenlijst (organisatietype, organisatierol, softwaretype), voorwaardelijke regels die daaruit volgen ("Precies één bij organisatietype Samenwerking"), technische gegevens (Object ID, Mutatiedatum, laatste inlog, bronsysteem) en opmaakregels ("ten hoogste 300 tekens"). Doel: een zuiver conceptueel model waarvan de termen direct bruikbaar zijn als labels en teksten, met een eigen plaat in plaats van het Archi-model.

MIM in het kort (gedocumenteerd, MIM 1.2): niveau 1 begrippen, niveau 2 conceptueel informatiemodel (de werkelijkheid in termen van het domein), niveau 3 logisch informatiemodel (vastlegging en uitwisseling: datatypes, identificatie, historie, codelijsten), niveau 4 technisch. Dezelfde metaklassen (objecttype, attribuutsoort, gegevensgroep, relatiesoort, generalisatie, enumeratie, constraint); het verschil zit in wat je ermee uitdrukt.

Herziet twee besluiten in `werkwijze/regels/specificaties.md#informatiemodel`: "geen metamodel zoals MIM" (2026-12-03) en "het Archi-model is leidend voor entiteiten en relaties" (2026-12-02). Blijft: het logisch model maakt de leverancier.

## Besluiten van de redacteur (2026-12-10)

- Het model heet GIV-Gemeenten, zonder afkorting; het GIV blijft ongewijzigd (afspraak met de opdrachtnemer).
- Feature branch `GIV-gemeenten`; de regel *Branches* in `AGENTS.md` staat een feature branch toe op besluit van de redacteur.
- "Alleen een gemeente of samenwerking kan afnemer zijn" blijft een regel bij Organisatie; geen tussenbegrip.
- Referentieconcept is het gemeenschappelijke begrip voor wat de catalogus uit een referentiearchitectuur inleest, verbreed (zie 1b).
- De regels staan in [specificaties.md](../regels/specificaties.md#informatiemodel).

## GIV-Gemeenten en GIV

Afspraak met de opdrachtnemer:

- **GIV-Gemeenten** is dit model en wordt een zuiver CIM. Het vervangt de werknaam "conceptueel informatiemodel gemeenten" in de regels, op de pagina en in de eisen.
- **GIV** is het vastgestelde alliantiemodel. Het is grotendeels logisch, met codelijsten, `organisatienaam`, `mutatiedatum` en subtypen als Leveranciersorganisatie. Het verandert niet.

Gevolgen voor dit plan:

- **De afbeelding GIV-Gemeenten → GIV is de ruggengraat van de vastlegging.** Wat het GIV al logisch vastlegt, hoeft *Vastlegging* niet te herhalen; daar volstaat een verwijzing naar het GIV-element. *Vastlegging* bevat alleen wat het GIV niet heeft of waar de catalogus afwijkt. Voorbeelden: CBS-nummer in plaats van `kvk-nummer`, korte beschrijving van ten hoogste 300 tekens, de codes van organisatietype (het GIV heeft de codelijst zonder waarden), Onvolledig.
- **Elk GIV-Gemeenten-element krijgt een gestructureerd veld `giv`** in plaats van proza in *Andere termen*: het GIV-element, *ontbreekt in het GIV*, of *bewuste afwijking* met de reden. Dan is de afbeelding een tabel die de leverancier kan gebruiken voor eis 93, en ziet de redacteur in één oogopslag waar GIV-Gemeenten afwijkt. Wat nu "GIV: …" in `andere_termen` is, verhuist daarheen; andere synoniemen blijven in *Andere termen*.
- **Een zuiver GIV-Gemeenten vergroot de afstand tot het GIV, maar alleen in de vorm.** Een voorbeeld: in het GIV-Gemeenten zijn Gemeente, Leverancier, Aanbieder en Afnemer specialisaties. In het GIV is het een Organisatie met codelijst Organisatietype, en zijn Leveranciersorganisatie en Gebruikersorganisatie subtypen. Dat is een afbeelding, geen afwijking: het veld `giv` maakt het onderscheid.
- **Expliciete attribuutnamen** (patroon 4) sluiten aan bij het GIV: "Organisatienaam" ↔ `organisatienaam`.

## Hoe het GIV-Gemeenten eruitziet

Een gegenereerde plaat per domein (Organisatie, Aanbod, Gebruik, Account, Referentiearchitectuur) en één overzichtsplaat zonder attributen. Schets van het domein Organisatie:

```
                    ┌─────────────────────────────────┐
                    │ Organisatie                     │
                    │ naam, website, e-mailadres,     │
                    │ logo, beschrijving,             │
                    │ registratiestatus               │
                    └───────────────┬─────────────────┘
      soort organisatie {disjunct, volledig}      │      deelname {overlappend}
  ┌──────────┬────────────┬────────────┬──────────┴─┐        ┌────────────┬────────────┐
Gemeente  Leverancier  Samenwerking  Community  Koepel-    Aanbieder     Afnemer
cbs-nummer             samenwerking-            organisatie registratie-
                       type                                 beheerder,
                                                            ondersteunende link

Gemeente    ── is deelnemer van (0..*) ──▶ Samenwerking
Organisatie ── is lid van (0..*)       ──▶ Community
Aanbieder   ── is eigenaar van         ──▶ Software, Dienst, Koppeling
Afnemer     ── registreert             ──▶ Gebruik
Afnemer     ── hoort bij (1)           ──▶ Sector

R1  Een afnemer is een gemeente of een samenwerking.
R2  Elke organisatie behalve een koepelorganisatie is aanbieder, afnemer of beide.
```

Leesbaarheid: een domeinplaat met 8–12 vakken is goed leesbaar. Het lastigste punt is een objecttype met twee hiërarchieën (soort en deelname); de plaat toont ze als twee gelabelde takken, en de overzichtsplaat toont van Organisatie alleen Aanbieder en Afnemer. Regels staan als genummerde noot op de plaat en als sectie *Regels* bij het objecttype.

Techniek: `tools/informatiemodel.py` genereert de platen met Graphviz (`dot` is aanwezig) als SVG naast de pagina, zoals de procesplaten in `specificaties/processen/`. Daarvoor moet een relatie in de YAML haar uiteinden en kardinaliteiten krijgen (`van`, `naar`, `kardinaliteit`); nu heeft een relatie alleen naam en definitie, en sommige zijn samengevoegd ("Is deelnemer van, is lid van").

## Patronen

### 1. Een soort die de gebruiker als zelfstandig naamwoord gebruikt, wordt een specialisatie

| Nu | Conceptueel |
|---|---|
| Organisatie.organisatierol ∈ {aanbieder, afnemer}, 1..2 | Aanbieder en Afnemer, overlappend; de pseudo-entiteit *Organisatierol* vervalt |
| Organisatie.organisatietype, vijf waarden | Vijf specialisaties, disjunct en volledig; de waardenlijst vervalt |
| Software.softwaretype ∈ {Applicatie, Systeemsoftware} | Applicatie en Systeemsoftware |

Toets: specialisatie als de gebruiker "een X" zegt, of de waarden eigen gegevens, relaties of regels hebben, en de lijst vast is. Te toetsen: diensttype, koppelingtype, documenttype. Blijft een waardenlijst: statussen, BIV-niveau, licentievorm, cloud-dienstverleningsmodel en elke lijst die de functioneel beheerder aanvult (samenwerkingtype). "Een actieve organisatie" is een toestand, geen soort.

De keuze zelf krijgt een naam op de generalisatie ("soort organisatie", "deelname"): dat is het label in het aanmeldformulier.

Impact van Softwaretype is klein. De gegevens blijven bij Software, met Softwareversie. Wat verandert: *Geschikt voor* is nu één relatie met een uitzondering in de definitie ("een applicatie voor referentiecomponenten, systeemsoftware voor technologiecomponenten"). Die relatie valt uiteen in Applicatie → Referentiecomponent en Systeemsoftware → Technologiecomponent. *Beheerd of geraadpleegd* (naar Bedrijfsobject) gaat naar Applicatie. In de eisen gaat het om een paar zinnen in `specificaties/eisen/aanbod.md` (2, 140–142) en één in `referentiearchitectuur.md` (186).

### 1b. ArchiMate-type en GEMMA type samen zijn de soorten uit de referentiearchitectuur

Nu staan ze als twee tekstgegevens bij elk element: *ArchiMate-type* in `alle-objecten.yaml` en *GEMMA type* bij Referentieconcept. Samen bepalen ze welk soort ding een element is, zoals ApplicationComponent + Referentiecomponent of Constraint + Standaard. Een deel daarvan heeft het model al als objecttype: Referentiecomponent, Technologiecomponent, Bedrijfsobject, Standaard, Standaardversie, Buitengemeentelijke voorziening. Conceptueel:

- De soorten die de catalogus gebruikt, worden objecttypen in één hiërarchie onder een gemeenschappelijk begrip voor wat uit de referentiearchitectuur wordt ingelezen. Wat ze delen: GUID uit de GEMMA, link naar GEMMA Online, hoort bij één release. De *Object ID* noemt die groep al.
- Het paar (ArchiMate-type, GEMMA type) per objecttype is de regel om elementen bij het inlezen en exporteren te herkennen. Het hoort op de pagina *Vastlegging*, als tabel objecttype → ArchiMate-type + GEMMA type.
- Soorten die de catalogus alleen toont of filtert, zonder eigen gegevens of relaties (zoals Bedrijfsfunctie en Applicatieservice als indeling): toetsen met de regel onder 1. Zijn het alleen filters, dan blijven het waardenlijsten.
- Het gemeenschappelijke begrip. Advies: **Referentieconcept**, verbreed tot "element uit een referentiearchitectuur dat de catalogus inleest". Specialisaties: Referentiecomponent, Technologiecomponent, Bedrijfsobject, Standaard, Standaardversie, Buitengemeentelijke voorziening.
  - Waarom geen apart niveau erboven: nu betekent Referentieconcept "waaraan software wordt gekoppeld", en Standaard en Buitengemeentelijke voorziening passen daar niet in. Maar met patroon 3 is die beperking geen begrip meer, wel een kenmerk van de relaties. *Geschikt voor* wijst al naar Referentiecomponent en Technologiecomponent, *beheerd of geraadpleegd* naar Bedrijfsobject. Een tussenniveau "koppelbaar concept" voegt voor de gebruiker niets toe.
  - De term bestaat al in het GIV en in het model; PvE 74 ("GEMMA architectuurconcepten") staat bij *Andere termen*.
  - Alternatief, als "referentieconcept" te smal klinkt voor een standaard: **Architectuurconcept**, de term van PvE 74 zonder "GEMMA", want er kunnen meer referentiearchitecturen zijn. Dan vervalt Referentieconcept als naam.

### 2. Voorwaardelijke regels worden structuur

- CBS-nummer: van Organisatie ("Precies één bij organisatietype Gemeente", 0..1) naar Gemeente, 1.
- Samenwerkingtype: naar Samenwerking, 1.
- Registratiebeheerder, Ondersteunende link ("bij een organisatie met organisatierol aanbieder"), *is eigenaar van*: naar Aanbieder.

### 3. Regels zoveel mogelijk als structuur; een losse regel alleen voor de rest

Nu staan deze regels niet expliciet in het model. Ze staan als gewone tekst in definities: "alleen Gemeente en Samenwerking kunnen afnemer zijn" bij *Organisatierol* en *Koepelorganisatie*, en "een applicatie voor referentiecomponenten, systeemsoftware voor technologiecomponenten" bij *Geschikt voor*.

Het meeste kan in het CIM met relaties en specialisaties. Het patroon: trek een relatie vanaf of naar de **specifiekste soort** waarvoor ze geldt, niet vanaf het algemene objecttype.

- *Geschikt voor*: twee relaties vanaf Applicatie en Systeemsoftware (zie 1). De regel verdwijnt.
- *registreert*, *registreert voor deelnemer*: vanaf Afnemer, niet vanaf Organisatie. *is deelnemer van*: van Gemeente naar Samenwerking. *is eigenaar van*: vanaf Aanbieder.
- "Alleen een gemeente of samenwerking kan afnemer zijn": dit gaat niet over een relatie maar over de combinatie van twee indelingen van Organisatie. Het wordt structuur met een tussenniveau: Afnemer als specialisatie van een begrip voor *gemeente of samenwerking* (werknaam "Gemeentelijke organisatie"), in plaats van direct van Organisatie. Dat werkt alleen als dat tussenbegrip voor gebruikers herkenbaar is; anders blijft het een regel.

Een losse regel blijft nodig waar het om "minstens één van" of om een combinatie van waarden gaat. Voorbeelden: "elke organisatie behalve een koepelorganisatie is aanbieder, afnemer of beide"; "minstens één hostinglocatie bij IaaS, PaaS of SaaS"; "precies één actuele release". Daarvoor krijgt het CIM een element `soort: regel` (MIM: constraint), genummerd, bij het objecttype. Naar verwachting zijn het er weinig.

### 4. Hoe het CIM de terminologie verbetert

Het CIM legt per begrip één naam vast in een vorm die je zo in een scherm kunt zetten:

- Objecttype is een zelfstandig naamwoord dat de gebruiker zegt. "Organisatie met organisatierol aanbieder" wordt "Aanbieder"; een lijst heet "Aanbieders", een filter "Gemeenten".
- Een relatie leest als zin in twee richtingen: "Aanbieder **is eigenaar van** Software" en "Software **is van** Aanbieder", met labels als "Aangeboden door" en "Mijn aanbod". Nu zijn relaties een mengeling van zelfstandige naamwoorden (*Hostingoptie*, *Overeenkomst*) en werkwoorden (*Geregistreerd door*), en zijn er twee samengevoegd.
- Attribuutnamen zo expliciet mogelijk: "Organisatienaam", "Softwarenaam", "Versienaam", niet overal "Naam". Dat herziet de regel van 2026-12-02 ("neem de korte naam, tenzij…") in `werkwijze/regels/specificaties.md`. Een logisch model kent geen tegenovergestelde regel. MIM schrijft alleen unieke namen binnen een objecttype voor. In logische modellen en API's zijn expliciete namen juist gebruikelijk, omdat de context daar wegvalt (exportkolom, JSON-veld, migratietabel); het GIV doet het al (`organisatienaam`, `voorzieningnaam`). Een scherm mag binnen een context inkorten; dat beslist de UX.
- Wat wél tegengesteld is: een *soort* is in het CIM een specialisatie en in de vastlegging een gegeven. "Organisatietype" verdwijnt uit het CIM en komt op de pagina *Vastlegging* terug als expliciet gegeven met codes.
- Definitie in de vorm soort + onderscheid: "Aanbieder: organisatie die software of diensten aanbiedt", niet "organisatie met organisatierol aanbieder".
- Toets bij elk element: lees het in een zin die een gebruiker zou zeggen. De specificaties nemen de namen letterlijk over (controle met `grep`).

## Vastleggingsafspraken: de LIM-informatie die andere specificaties nodig hebben

Geen logisch model, wel één plek voor wat eisen en migratie nu al vastleggen over vorm en opslag. Wat het GIV al vastlegt, staat er niet nog een keer; de kolom *GIV* van de afbeelding verwijst ernaar (zie *GIV-Gemeenten en GIV*).

- Bij het GIV-Gemeenten-element een veld `vastlegging` (formaat, lengte, opmaak, code van een waarde, identificerend, historie), met een link naar de eis die het vraagt. Voorbeeld: Korte beschrijving — platte tekst, ten hoogste 300 tekens (Organisatie 71). Aanbodstatus — datum per status bewaren (Aanbod 2).
- Gegevens zonder CIM-tegenhanger staan in `alle-objecten.yaml`, dat de rol krijgt van *alleen vastlegging*: Object ID, Mutatiedatum, Onvolledig, laatste inlog, laatste activiteit, bronsysteem.
- Afbeeldingstabellen: per specialisatie het gegeven en de code waarmee ze wordt vastgelegd (soort organisatie → `organisatietype`, deelname → `organisatierol` 1..2), en per objecttype uit de referentiearchitectuur het paar ArchiMate-type + GEMMA type (zie 1b).
- Gegenereerd als aparte pagina *Vastlegging* naast `giv-gemeenten.md` (sinds 2026-12-11 twee pagina's: *Afbeelding op het GIV* en *Logische aanvullingen*), zodat de CIM-pagina zuiver blijft en de leverancier één lijst heeft van wat haar LIM moet ondersteunen.
- Alleen opnemen wat een eis, de migratie of de API nodig heeft; geen volledig LIM.

## Data-migratie: op welk niveau

De redenering klopt, met één nuance. Een migratie zet opgeslagen gegevens om naar opgeslagen gegevens: ze gaat over velden, codes, formaten, identificatie en historie, en dat is logisch niveau. Op CIM-niveau wordt ze vaag waar het ertoe doet: een veld dat in twee gegevens uiteenvalt, HTML naar platte tekst inkorten tot 300 tekens, oude ID's behouden voor verwijzingen, datum per status.

De nuance: het doel-LIM is van de leverancier en bestaat nog niet. Advies: specificeer de migratie concreet aan de bronkant (velden van de huidige catalogus, zoals `pakketversie_naam`), en aan de doelkant tegen het CIM-element (betekenis) plus de vastleggingsafspraak (vorm), zonder tabel- of veldnamen te verzinnen. De migratie is daarmee de belangrijkste afnemer van de pagina *Vastlegging*; vorm-regels die nu in `data-migratie-omzetting.md` staan en ook voor invoer gelden, verhuizen daarheen.

## Archi-model

Advies: de YAML wordt leidend voor objecttypen en relaties, en de plaat vervangt het Archi-model als structuurbeeld. Het Archi-model blijft een bron (laag 1, met bronduiding) en wordt niet meer met de hand bijgehouden; de sectie *Archi-model aanpassen* in `todo.md` vervalt.

De YAML blijft wel de Archi-id's vasthouden, zodat een latere export naar Archi de bestaande elementen terugvindt in plaats van dubbel aanmaakt:

- Het veld `archi` blijft verplicht bij elk element dat in het Archi-model bestaat. Nu hebben 3 van de 17 relaties een id. Bij het toevoegen van `van`/`naar` (blok 4) neemt de omzetting de id van de Archi-relatie mee waar die bestaat.
- Een nieuw element zonder Archi-tegenhanger (zoals Gemeente of een gesplitste relatie) krijgt geen verzonnen id. De export maakt er een stabiel id voor, afgeleid van het YAML-id, en houdt dat bij elke volgende export gelijk.
- Samengevoegde of gesplitste elementen: de YAML noemt de oude Archi-id bij het element dat haar opvolgt. *Organisatierol* vervalt bijvoorbeeld, en de id's van Aanbieder en Afnemer blijven.
- `tools/informatiemodel.py dekking` wordt een controle de andere kant op: bestaat elke `archi`-id nog in het jongste Archi-model in de bronnen? De vergelijking "wat mist de YAML ten opzichte van Archi" vervalt.
- De export zelf (skill `archimate-export`) is blok 6: per domein een grouping en een view met dezelfde indeling als de platen (besluit van de redacteur, 2026-12-11). De posities kunnen uit Graphviz komen (`dot -Tjson` op dezelfde DOT-bron); de DOT-bron wordt nu niet bewaard, `plaat_dot` maakt haar bij elke render uit de YAML.

## Wat verloren gaat

Betekenis gaat niet verloren; wat verdwijnt is *hoe*, en dat landt op de pagina *Vastlegging*:

- De afbeelding van specialisaties op één Organisatie met kenmerken: keuze van de leverancier; de codes per soort staan in *Vastlegging* (nodig voor export en API).
- De kardinaliteit van de rol (1..2, 0..1 bij een koepelorganisatie): wordt regel R2.
- Technische gegevens en opmaakregels: naar *Vastlegging*.
- Zonder Archi-model: de koppeling met de ArchiMate-elementtypen in de AMEFF-export; die staat al bij *ArchiMate-type* en gaat mee naar *Vastlegging*.

## Wat een volledig logisch model daarna nog toevoegt

Het GIV dekt hiervan al veel; de leverancier vult aan wat het GIV niet heeft, en volgt *Vastlegging* waar de catalogus afwijkt. Per patroon één voorbeeld: afbeelding van elke specialisatie (enumeratie of apart object), unieke aanduiding per objecttype, datatypes met lengte en formaat voor álle gegevens, codelijst vs referentielijst met beheerder (GEMMA-referentiecomponenten, GGM-bedrijfsobjecten), materiële en formele historie, *mogelijk geen waarde* en alle `?`-kardinaliteiten beslist, relatieklassen (Accountkoppeling, Gebruik), keuze-constructies (gebruik van software óf van een buitengemeentelijke voorziening).

## Impact buiten het model

- Eisen en processen gebruiken "organisatietype" en "organisatierol" op ca. 60 plaatsen (vooral `specificaties/eisen/organisatie.md`, `toegangsbeveiliging.md`, `ux.md`): voortaan "een gemeente", "een aanbieder". De matrix van Toegangsbeveiliging 79 houdt dezelfde kolommen.
- `begrippen.md`: *organisatietype* en *organisatierol* worden namen van de keuze, geen gegevens.
- `data-migratie-omzetting.md`: doel uitgedrukt in CIM-element plus vastlegging.
- Rij *Informatiemodel* in de eisen: link naar `giv-gemeenten.md` in plaats van naar de bronduiding van het Archi-model.

## Werkwijze: blokken

| Blok | Inhoud | Denkniveau | Gebruiker |
|---|---|---|---|
| 1 | Besluiten vastleggen in `werkwijze/regels/specificaties.md`: naam GIV-Gemeenten, GIV-Gemeenten = MIM niveau 2, afbeelding op het GIV met veld `giv`, YAML leidend, Archi als bron, toets specialisatie/waardenlijst, relaties vanaf de specifiekste soort, expliciete attribuutnamen, pagina *Vastlegging*, migratie tegen CIM + vastlegging. Open beslissingen: tussenbegrip "Gemeentelijke organisatie"; Referentieconcept verbreden of Architectuurconcept | Hoog | Redacteur beslist |
| 2 | `tools/informatiemodel.py`: specialisatie met generalisatie (`van`, disjunct/overlappend, naam van de keuze), relatie met `van`/`naar`/kardinaliteit, `soort: regel`, velden `vastlegging` en `giv`, pagina *Vastlegging*, platen via Graphviz; `dekking` omgezet naar id-controle; tests | Middel | — |
| 3 | Domein Organisatie omzetten en de plaat beoordelen (proef op leesbaarheid) | Hoog | Redacteur beoordeelt plaat en pagina |
| 4 | Overige domeinen omzetten, relaties uit het Archi-model met uiteinden overnemen, technische gegevens naar *Vastlegging* | Hoog | Redacteur beoordeelt |
| 5 | Eisen, begrippen, migratie, processen: termen en verwijzingen; Begrippen alleen aanvullend op het GIV-Gemeenten (dubbele definities naar het model); `todo.md` opschonen | Middel | Redacteur beoordeelt de pagina's |
| 6 | Export naar Archi (skill `archimate-export`): elementen en relaties met hun Archi-id's, per domein een grouping en een view met de indeling van de plaat | Middel | Redacteur importeert in Archi en beoordeelt |

Overdracht na elk blok in `wikis/softwarecatalogus/handoff.md`, met commit (`rules:` blok 1, `tools:` blok 2, `update:` blok 3–5).

Branch: al het werk staat op de feature branch `GIV-gemeenten`, afgetakt van `development` (besluit van de redacteur, 2026-12-10). Na akkoord van de redacteur wordt de branch in `development` gemergd. De regel *Branches* in `AGENTS.md` staat dat sinds dit besluit toe.

Het oude plan voor het conceptueel informatiemodel verwijst ernaar als opvolger.

## Verificatie

- `uv run python tools/informatiemodel.py render --controleer`: pagina's en platen horen bij de YAML; elke relatie heeft twee uiteinden die bestaan.
- `grep -rn "organisatietype\|organisatierol" specificaties`: alleen nog als naam van de keuze of in *Andere termen*.
- `uv run python -m llmwiki lint` en `validate --schema page` op gewijzigde pagina's.
- Leesproef: aanmeldformulier (Organisatie 63) en rechtenmatrix (Toegangsbeveiliging 79) met alleen CIM-termen; plaat Organisatie door de redacteur.
