---
id: api-en-informatiemodel
type: specificaties
functiegebied: API en informatiemodel
pve:
- '86'
- '93'
- '104'
- '105'
- '106'
- '107'
bijgewerkt: 2026-12-02
---

# API en informatiemodel

Specificaties voor de niet-functionele eisen *API* (eis 86) en *Informatiemodel* (93) en de functionaliteitgroep *API's* (104–107) van het PvE. Wat de bronnen toevoegen, is voortschrijdend inzicht op deze eisen en staat bij de eis die het uitwerkt; er zijn geen nieuwe eisen. De termen staan in [Begrippen](begrippen.md). Eis 86 is de technische norm voor elke API van de catalogus; 104–107 zeggen welke gegevens externe toepassingen via een API lezen of schrijven. De ArchiMate-API voor de referentiearchitectuur staat in [Referentiearchitectuur 74](referentiearchitectuur.md#74-gemma-concepten-ontsluiten), het uitwisselen met een CMDB in [Gebruik 44](gebruik.md#44-gegevens-uitwisselen-met-externe-bronnen); wat een gebruiker in het scherm mag zien en doen, staat bij [Aanbod](aanbod.md), [Gebruik](gebruik.md), [Organisatie](organisatie.md) en [Toegangsbeveiliging](toegangsbeveiliging.md).

## Proces

High-level swimlane (BPMN) van het werken met de API's: wie welke stap uitvoert, en in welke volgorde, met de PvE-eis bij elke taak. De details staan bij de eisen. Bron van de plaat: [api-en-informatiemodel-proces.bpmn](platen/api-en-informatiemodel-proces.bpmn) (BPMN 2.0, te openen in een BPMN-editor); de SVG wordt daaruit gemaakt met `tools/bpmn_svg.py`. De *Externe toepassing* is een toepassing buiten de catalogus, zoals een CMDB of de productcatalogus van een aanbieder.

![Swimlane: API en informatiemodel](platen/api-en-informatiemodel-proces.svg)

## Bronnen

Het PvE is de baseline. Het [Archi-model Softwarecatalogus](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) is leidend voor begrippen, objecten, gegevens en waardenlijsten, en dus ook voor wat de API's leveren en ontvangen: het heeft de vier API's van 104–107 als interfaces van de catalogus naast de schermen, met een *Externe toepassing* van een *Ontwikkelaar*, en de eisen 86 en 93, maar niet de eisen 104–107 ([API's](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#apis)). Het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) is het informatiemodel waarop PvE 93 de catalogus baseert; het Archi-model is erop gebaseerd en wijkt er bewust van af waar gemeenten eigen keuzes maken. Het [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (referentie voor standaarden) kent de standaarden van PvE 86 niet. Het [document Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (concept) laat de afscherming van gegevens ook voor API's gelden (§6.3); zijn autorisatiematrix (§12, voorlopig) heeft één regel voor de API's. Geen document werkt de API's uit; de issues vullen aan waar het model zwijgt.

Lezen: de tabel van een eis begint met het PvE-nummer en de PvE-tekst (baseline), daarna de omschrijving en de entiteiten uit het informatiemodel. Elk acceptatiecriterium eindigt met de verwijzing naar de bronduiding die het citaat bevat, of met *(afgeleid: …)* en de redenering. Criteria uit een document staan letterlijk tussen aanhalingstekens, met de paragraaf. Een criterium dat uit de PvE-tekst volgt, eindigt met *(PvE <nr>)* als link naar de [bronduiding van het PvE](../bronduidingen/documenten/pve-bijlage-1-2.md). Een criterium zonder verwijzing is een besluit van de redacteur. Conflicten noemen elke bron; een *voorstel* is het oordeel van de AI en blijft een open vraag tot de redacteur beslist.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [86](#86-api-first-volgens-de-nl-api-strategie) | API-first volgens de NL API-strategie | Standaarden | Eis | bestaand | baseline |
| [93](#93-gebaseerd-op-het-informatiemodel) | Gebaseerd op het informatiemodel | — | Eis | aanvullend | voorgesteld |
| [104](#104-het-aanbod-lezen-via-een-publieke-api) | Het aanbod lezen via een publieke API | Raadplegen aanbod API | Eis | bestaand | baseline |
| [105](#105-het-gebruik-lezen-via-een-besloten-api) | Het gebruik lezen via een besloten API | Raadplegen gebruik API | Wens | bestaand | baseline |
| [106](#106-aanbod-registreren-via-een-besloten-api) | Aanbod registreren via een besloten API | Registreren aanbod API | Could have | bestaand | voorgesteld |
| [107](#107-gebruik-registreren-via-een-besloten-api) | Gebruik registreren via een besloten API | Registreren gebruik API | Could have | bestaand | baseline |

Hoe de issues van deze eisen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../achtergrond/issues.md); die pagina is geen onderdeel van de specificatie.

## API

### 86 API-first volgens de NL API-strategie

| Kenmerk | Waarde |
|---|---|
| PvE 86 | "We ontwikkelen API-first in lijn met de NL API strategie en de recent gepubliceerde API standaarden bij het forum standaardisatie. - Dit zijn de OpenAPI Specification (https://www.forumstandaardisatie.nl/open-standaarden/openapi-specification) en - de REST-API Design Rules (https://www.forumstandaardisatie.nl/open-standaarden/rest-api-design-rules)." Rol en organisatie: geen. |
| Omschrijving | De catalogus wordt API-first ontwikkeld, in lijn met de NL API-strategie. Elke API van de catalogus, de ArchiMate-API en de API's voor aanbod en gebruik, is beschreven volgens de OpenAPI Specification en volgt de REST-API Design Rules; die beschrijving maakt de API toetsbaar. |
| Informatiemodel | Geen objecten; de beperking *Open API standaard*, die de Softwarecatalogus API en de ArchiMate API realiseren ([API's](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#apis)). |
| Type | Niet-functioneel — standaarden (API) |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 86](../bronduidingen/documenten/pve-bijlage-1-2.md); [#103](../bronduidingen/issues/103.md) (niet-goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) |

**Acceptatiecriteria**

- De catalogus wordt API-first ontwikkeld, in lijn met de NL API-strategie ([PvE 86](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De API's volgen de OpenAPI Specification en de REST-API Design Rules van de lijst van het Forum Standaardisatie ([PvE 86](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De eis geldt voor elke API van de catalogus: de ArchiMate-API ([Referentiearchitectuur 74](referentiearchitectuur.md#74-gemma-concepten-ontsluiten)) en de API's voor aanbod en gebruik ([104](#104-het-aanbod-lezen-via-een-publieke-api)–[107](#107-gebruik-registreren-via-een-besloten-api)) *(afgeleid: in het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#apis) realiseren de Softwarecatalogus API en de ArchiMate API beide de beperking *Open API standaard*; [#103](../bronduidingen/issues/103.md), Inzichten)*.
- Een API is pas toetsbaar als zij gedocumenteerd is: "De AMEFF API kan ik niet testen zolang deze niet gedocumenteerd is." ([#70](../bronduidingen/issues/70.md) r18); de OpenAPI-beschrijving van een API is die documentatie *(afgeleid: [#103](../bronduidingen/issues/103.md), Inzichten)*.
- De rechten en de afscherming van gegevens gelden voor een API zoals voor het scherm: "De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten." ([document §6.3](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))

**Conflicten**

Geen.

**Open vragen**

- **Welke versies.** Het [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), de referentie voor standaarden, kent de OpenAPI Specification en de REST-API Design Rules niet als standaard ([#103](../bronduidingen/issues/103.md), Ontbrekend). Op de lijst van het Forum Standaardisatie staan nu OpenAPI Specification 3.0 (3.1 per 1 januari 2027) en REST-API Design Rules 2.2. *Voorstel:* de versie op de lijst bij de start van de bouw.
- **Wat API-first betekent.** *Voorstel ([#103](../bronduidingen/issues/103.md), Inzichten):* alles wat de catalogus in het scherm kan, kan ook via een gedocumenteerde API, met dezelfde rechten. Open is of dat ook betekent dat externe toepassingen al die API's mogen gebruiken, of alleen die van 74 en 104–107.
- **Toetsbare criteria.** "In lijn met" is niet objectief te toetsen. *Voorstel ([#103](../bronduidingen/issues/103.md), Ontbrekend):* elke API heeft een openbare OpenAPI-beschrijving in de versie van de lijst, ook een besloten API, en voldoet aantoonbaar aan de REST-API Design Rules, met de toetsing die de beheerder van de standaard aanbiedt.

## Informatiemodel

### 93 Gebaseerd op het informatiemodel

| Kenmerk | Waarde |
|---|---|
| PvE 93 | "De Softwarecatalogus en de Softwarecatalogus API worden gebaseerd op het informatiemodel voorzieningencatalogus" Rol en organisatie: geen. |
| Omschrijving | De catalogus, zijn formulieren en zijn API's gebruiken de objecten, gegevens en waardenlijsten van het Archi-model Softwarecatalogus, dat op het GIV (het informatiemodel voorzieningencatalogus) is gebaseerd. Waar het Archi-model van het GIV afwijkt, is dat een bewuste keuze met een reden. |
| Informatiemodel | Het hele [informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#inhoud), met de [wijzigingen ten opzichte van het GIV](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#wijzigingen-ten-opzichte-van-het-giv-aanvullend). |
| Type | Niet-functioneel — informatiemodel |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 93](../bronduidingen/documenten/pve-bijlage-1-2.md); [#96](../bronduidingen/issues/96.md) (goedgekeurd); [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- De catalogus en zijn API worden gebaseerd op het informatiemodel voorzieningencatalogus, het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) ([PvE 93](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het ontwerp volgt het Archi-model dat op het GIV is gebaseerd, "met daarin de gewenste terminologie en een aanzet van waardenlijsten", "ook van de formulieren en API's" ([#96](../bronduidingen/issues/96.md) r6); het Archi-model is leidend voor begrippen, objecten, gegevens en waardenlijsten ([AGENTS.md van de wiki](../AGENTS.md), Bronnen wegen).
- Formulieren en API's gebruiken dezelfde objecten, gegevens en waardenlijsten, met dezelfde namen *(afgeleid: [#96](../bronduidingen/issues/96.md), Inzichten)*.
- Een afwijking van het GIV is een *bewuste afwijking*, met een reden; zo zijn het ontbreken van een KvK-nummer en het registreren van gebruik en koppelingen op het niveau van de module bewuste afwijkingen ([GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md#conflicten), Conflicten 1 en 2).

**Conflicten**

- **Afwijkingen van het GIV zonder reden.** Het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) heeft Kwetsbaarheid, Review en de rol van een aanbieder (producent, leverancier, beheerder); het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#ontbrekend-en-verbeteringen) (leidend) heeft ze niet, en legt geen reden vast. Gevolg: op die punten voldoet de catalogus niet aantoonbaar aan PvE 93 ([#96](../bronduidingen/issues/96.md), Conflicten). Reviews zijn al een vraag aan de product owner ([Aanbod 18](aanbod.md#18-dienstverleners-beoordelen), [todo](../todo.md)); Kwetsbaarheid hoort bij de IBD-wensen (PvE 59–61, overgeslagen).

**Open vragen**

- **Een logisch informatiemodel.** Het GIV is conceptueel, en het Archi-model noemt zelden attributen, verplichtheid of kardinaliteit; een API-beschrijving (86) vraagt per object de gegevens, hun type en verplichtheid. *Voorstel ([#96](../bronduidingen/issues/96.md), Ontbrekend):* uit het Archi-model een logisch informatiemodel afleiden, met per object de attributen, en daaruit de schema's van de API's.
- **Toetsbaar maken.** "Gebaseerd op" is niet objectief te toetsen. *Voorstel ([#96](../bronduidingen/issues/96.md), Ontbrekend):* elk object, gegeven en elke waardenlijst van API en formulieren heeft een tegenhanger in het Archi-model, met dezelfde naam; elk objecttype van het GIV komt terug in het Archi-model, of het model legt een bewuste afwijking met reden vast.
- **Welke stand van het Archi-model.** Het model is "zeker niet definitief" ([#96](../bronduidingen/issues/96.md) r6) en de momentopname is concept. Welke stand geldt voor de bouw, en hoe bereikt een latere wijziging de specificaties?

## API's

### 104 Het aanbod lezen via een publieke API

| Kenmerk | Waarde |
|---|---|
| PvE 104 | "Als ontwikkelaar wil ik via een veilige, publieke API toegang hebben tot aanbodinformatie uit de Softwarecatalogus—zoals aanbiedende organisaties, aangeboden softwarepakketten, ondersteunde standaarden en andere relevante eigenschappen—zodat ik deze informatie in mijn eigen toepassingen kan integreren en benutten." Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie. |
| Omschrijving | Een ontwikkelaar leest via een publieke API het aanbod uit de catalogus, om het in een eigen toepassing te gebruiken: de aanbieders, hun modules met versies, diensten en aangeboden koppelingen, de ondersteunde standaardversies en de overige eigenschappen van het aanbod. De API levert wat een bezoeker in de catalogus ziet, niet meer, en leest alleen. |
| Informatiemodel | Organisatie met deelname als Aanbieder; Module met Moduleversie, Licentie, Cloud dienstverleningsmodel, Hostinglocatie, Jurisdictie, *geschikt voor* en Compliancy; Dienst met Diensttype; Koppeling; Contactpersoon ([aanbod](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)); in het model de *Raadplegen aanbod API* en de *Organisatie API* ([API's](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#apis)). |
| Type | Functioneel — raadplegen; API |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 104](../bronduidingen/documenten/pve-bijlage-1-2.md); [#85](../bronduidingen/issues/85.md) (geen-specificatie); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- Een ontwikkelaar heeft via een veilige, publieke API toegang tot de aanbodinformatie uit de catalogus: aanbiedende organisaties, aangeboden softwarepakketten, ondersteunde standaarden en andere relevante eigenschappen ([PvE 104](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- In de termen van het informatiemodel zijn dat de aanbieders, hun modules met versies, diensten en aangeboden koppelingen, de compliancy met standaardversies, en eigenschappen als licentie, cloud dienstverleningsmodel, hostinglocatie, jurisdictie en de referentieconcepten waarvoor een module geschikt is *(afgeleid: [#85](../bronduidingen/issues/85.md), Inzichten)*.
- Iedereen gebruikt de API, ook zonder account: het aanbod is openbaar ([Aanbod 1](aanbod.md#1-zoeken-en-filteren-op-standaarden)) en de API is publiek ([PvE 104](../bronduidingen/documenten/pve-bijlage-1-2.md)). De autorisatiematrix, die "Raadplegen aanbod API" alleen aan de functioneel beheerder geeft (§12), is voorlopig, en het PvE gaat voor ([Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)); zij wordt daarop bijgewerkt ([todo](../todo.md)).
- De API levert wat een bezoeker in de catalogus ziet, niet meer: geen organisatie of aanbod dat nog niet is beoordeeld ([Organisatie 64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)) en geen gegevens van het gebruik; die horen bij de besloten API van [105](#105-het-gebruik-lezen-via-een-besloten-api) *(afgeleid: [#85](../bronduidingen/issues/85.md), Inzichten)*.
- De contactgegevens van een aanbieder en de contactpersoon bij een pakket zijn openbaar, ook in de API ([Organisatie 68](organisatie.md#68-overzicht-van-aanbieders) en [70](organisatie.md#70-contactpersonen-per-pakket)).
- De API leest alleen; registreren via een API is [106](#106-aanbod-registreren-via-een-besloten-api) *(afgeleid: [#85](../bronduidingen/issues/85.md), Inzichten)*.
- De GEMMA-concepten zelf komen uit de ArchiMate-API ([Referentiearchitectuur 74](referentiearchitectuur.md#74-gemma-concepten-ontsluiten)); de API van het aanbod verwijst ernaar *(afgeleid: het Archi-model kent een *Raadplegen aanbod API* naast de *ArchiMate API*, [#85](../bronduidingen/issues/85.md), Inzichten)*.

**Conflicten**

- **Wie de API mag gebruiken.** PvE 104 (baseline) vraagt een "publieke API"; de autorisatiematrix in het [document Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (concept, §12) geeft "Raadplegen aanbod API" alleen aan de functioneel beheerder ([#85](../bronduidingen/issues/85.md), Conflicten). De matrix is voorlopig en het PvE gaat voor (besluit bij [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)); de criteria volgen het PvE.

**Open vragen**

- **Wat "veilig" is.** Lezen, alleen wat een bezoeker ziet, en de normen voor beschikbaarheid en beveiliging van de catalogus zelf volgen uit de criteria. Open: komt er een grens aan het aantal verzoeken, en moet een toepassing zich daarvoor aanmelden ([#85](../bronduidingen/issues/85.md), Ontbrekend)?

### 105 Het gebruik lezen via een besloten API

| Kenmerk | Waarde |
|---|---|
| PvE 105 | "Als ontwikkelaar wil ik via een beveiligde, besloten API toegang hebben tot gebruiksinformatie uit de Softwarecatalogus - zoals organisaties die de software gebruiken, gebruikte softwarepakketten, koppelingen en andere relevante eigenschappen - zodat ik deze informatie in mijn eigen toepassingen kan integreren en benutten." Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie. Gerelateerde story: 8. |
| Omschrijving | Een externe toepassing leest via een besloten API het gebruik uit de catalogus: de afnemers, hun gebruik van modules, diensten en koppelingen, en de koppelingen tussen modules. Alleen met een geldige autorisatie, en met precies de inzage die de organisatie namens welke de toepassing werkt ook in het scherm heeft. |
| Informatiemodel | Organisatie met deelname als Afnemer; Gebruik met status, BIV-classificatie, IBP-risicoanalyse, contactpersoon en *gebruikt voor*; Koppeling ([gebruik](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik), [koppelingen](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#koppelingen)); in het model de *Raadplegen gebruik API* ([API's](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#apis)). Uitzondering: een autorisatie voor een toepassing ontbreekt in het model. |
| Type | Functioneel — raadplegen; API |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 105](../bronduidingen/documenten/pve-bijlage-1-2.md); [#84](../bronduidingen/issues/84.md) (twijfel); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3, §12 |

**Acceptatiecriteria**

- Een ontwikkelaar heeft via een beveiligde, besloten API toegang tot gebruiksinformatie uit de catalogus: organisaties die de software gebruiken, gebruikte softwarepakketten, koppelingen en andere relevante eigenschappen ([PvE 105](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- In de termen van het informatiemodel zijn dat de afnemers, hun gebruik van modules, diensten en koppelingen (met status, BIV-classificatie, IBP-risicoanalyse en contactpersoon) en de koppelingen tussen modules *(afgeleid: [#84](../bronduidingen/issues/84.md), Inzichten)*.
- Zonder geldige autorisatie geeft de API geen gebruiksinformatie ([PvE 105](../bronduidingen/documenten/pve-bijlage-1-2.md): "beveiligde, besloten").
- "De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten." ([document §6.3](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd)) Via de API ziet een toepassing dus wat de organisatie namens welke zij werkt in het scherm ziet: de regels van [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik), [36](gebruik.md#36-contractinformatie) en [37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties) en [Toegangsbeveiliging 84](toegangsbeveiliging.md#84-afscherming-voor-aanbieders).
- De wens is pas vervuld als een externe toepassing de API met een eigen autorisatie gebruikt; dat de schermen van de catalogus zelf een besloten API gebruiken, telt niet *(afgeleid: [#84](../bronduidingen/issues/84.md), Inzichten)*.

**Conflicten**

Geen.

**Open vragen**

- **Autorisatie van een toepassing.** Wie geeft een toepassing toegang, namens welke organisatie en met welke rechten, en hoe authenticeert een toepassing zich, nu elk account met twee factoren inlogt ([Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven))? De matrix heeft geen regel voor deze API. *Voorstel ([#84](../bronduidingen/issues/84.md), Ontbrekend):* een toepassing werkt namens één organisatie, met de rechten van een gebruikersrol; de beheerder van de organisatie geeft en trekt die toegang in; de authenticatie volgt een standaard van het Forum Standaardisatie, en elke bevraging wordt vastgelegd. Dit geldt ook voor [106](#106-aanbod-registreren-via-een-besloten-api) en [107](#107-gebruik-registreren-via-een-besloten-api).
- **Gerelateerde story 8.** Het PvE noemt bij 105, 107 en 44 story 8 (een aanbieder registreert welke organisaties zijn pakket gebruiken), zonder uitleg ([#84](../bronduidingen/issues/84.md), Ontbrekend).

### 106 Aanbod registreren via een besloten API

| Kenmerk | Waarde |
|---|---|
| PvE 106 | "Als ontwikkelaar wil ik via een beveiligde, besloten API aanbodinformatie in de Softwarecatalogus kunnen registreren, zodat ik deze informatie vanuit bestaande bronnen kan repliceren of bijwerken" Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie. |
| Omschrijving | Een aanbieder die zijn productinformatie al elders bijhoudt, laat een externe toepassing via een besloten API het eigen aanbod in de catalogus bijwerken, zodat hij het niet twee keer invoert. |
| Informatiemodel | Module met Moduleversie, Dienst, Koppeling en Compliancy van een Aanbieder ([aanbod](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)); in het model de *Registreren aanbod API* ([API's](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#apis)). |
| Type | Functioneel — registreren; API |
| Prioriteit | Could have |
| Herkomst | bestaand |
| Status | voorgesteld |
| Bronnen | [PvE 106](../bronduidingen/documenten/pve-bijlage-1-2.md); [#83](../bronduidingen/issues/83.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- Een ontwikkelaar kan via een beveiligde, besloten API aanbodinformatie in de catalogus registreren, om haar vanuit bestaande bronnen te repliceren of bij te werken ([PvE 106](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- "Het betreft hier overigens updaten van aanbod informatie via API. Dit is een could have, geen eis." ([#83](../bronduidingen/issues/83.md) r6)
- De API schrijft alleen in het eigen aanbod van de aanbieder namens welke de toepassing werkt, met de rechten van de aanbod-beheerder *(afgeleid: de wens gaat over een aanbieder die zijn informatie al elders bijhoudt; [#83](../bronduidingen/issues/83.md), Inzichten; matrix §12, "Registreren aangeboden pakketten")*.
- Voor wat via de API binnenkomt, gelden dezelfde controles als in het formulier: verplichte gegevens en de waardenlijsten van het informatiemodel *(afgeleid: formulier en API gebruiken hetzelfde model, [93](#93-gebaseerd-op-het-informatiemodel))*.

**Conflicten**

Geen.

**Open vragen**

- **Prioriteit.** Het PvE geeft *Could have*, naast Eis en Wens; een besluitnemer noemde het "een could have, geen eis" en gaf het issue het label `PvE wens` ([#83](../bronduidingen/issues/83.md), Inzichten). *Voorstel:* prioriteit Wens, met *Could have* uit het PvE zichtbaar.
- **Bijwerken of ook toevoegen.** r6 spreekt van "updaten", het PvE van "registreren" en "repliceren". *Voorstel ([#83](../bronduidingen/issues/83.md), Ontbrekend):* een aanbieder kan via de API modules, versies, diensten en koppelingen van het eigen aanbod toevoegen, wijzigen en beëindigen.
- **Wat de API niet mag.** *Voorstel ([#83](../bronduidingen/issues/83.md), Ontbrekend):* via de API registreert een aanbieder geen gebruik bij afnemers ([Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren)) en niets namens een ander ([Aanbod 10](aanbod.md#10-ontbrekende-pakketten-opvoeren-namens-een-aanbieder)).
- **Autorisatie.** Zie [105](#105-het-gebruik-lezen-via-een-besloten-api).

### 107 Gebruik registreren via een besloten API

| Kenmerk | Waarde |
|---|---|
| PvE 107 | "Als ontwikkelaar wil ik via een beveiligde, besloten API gebruiksinformatie in de Softwarecatalogus kunnen registreren, zodat ik deze informatie vanuit bestaande bronnen kan repliceren of bijwerken" Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie. Gerelateerde story: 8. |
| Omschrijving | Een gemeente of samenwerking laat een externe toepassing, zoals haar CMDB, via een besloten API het eigen gebruik in de catalogus bijwerken, zodat zij het niet twee keer invoert. Met de API van [105](#105-het-gebruik-lezen-via-een-besloten-api) is dit de weg naar het uitwisselen van gegevens met een CMDB ([Gebruik 44](gebruik.md#44-gegevens-uitwisselen-met-externe-bronnen)). |
| Informatiemodel | Gebruik en Koppeling van een Afnemer, *registreert voor deelnemer* ([gebruik](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)); in het model de *Registreren gebruik API* ([API's](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#apis)). |
| Type | Functioneel — registreren; API |
| Prioriteit | Could have |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 107](../bronduidingen/documenten/pve-bijlage-1-2.md); [#151](../bronduidingen/issues/151.md) (niet-goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- Een ontwikkelaar kan via een beveiligde, besloten API gebruiksinformatie in de catalogus registreren, om haar vanuit bestaande bronnen te repliceren of bij te werken ([PvE 107](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De API schrijft alleen in het gebruik en de koppelingen van de afnemer namens welke de toepassing werkt, met de rechten van de gebruik-beheerder *(afgeleid: [#151](../bronduidingen/issues/151.md), Inzichten; matrix §12, "Registreren gebruikte pakketten", "Registreren koppelingen")*.
- Een samenwerking kan via de API ook gebruik registreren voor haar deelnemers, zoals in het scherm ([Gebruik 39](gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten)) *(afgeleid: [#151](../bronduidingen/issues/151.md), Inzichten)*.
- Voor wat via de API binnenkomt, gelden dezelfde controles als in het formulier *(afgeleid: formulier en API gebruiken hetzelfde model, [93](#93-gebaseerd-op-het-informatiemodel))*.

**Conflicten**

Geen.

**Open vragen**

- **Prioriteit.** Als bij [106](#106-aanbod-registreren-via-een-besloten-api).
- **Welke kant leidt.** Wat de API schrijft, kan een gebruik-beheerder ook in het scherm wijzigen; "repliceren" suggereert dat de externe bron leidt, PvE 44 vraagt bijwerken "over en weer". *Voorstel ([#151](../bronduidingen/issues/151.md), Ontbrekend):* per gebruik vastleggen of het via de API wordt bijgehouden; zo ja, dan toont het scherm dat, en overschrijft een volgende levering een handmatige wijziging. Doorgeschoven uit [Gebruik 44](gebruik.md#44-gegevens-uitwisselen-met-externe-bronnen) ([todo](../todo.md)).
- **Gegevens die de bron niet kent.** Een CMDB kent meestal geen referentiecomponenten, BIV-classificatie of koppelingen in de termen van de catalogus, terwijl een gebruik minstens één *gebruikt voor* heeft ([Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties)). Wat gebeurt er met een gebruik dat zonder verplicht gegeven binnenkomt?
- **Autorisatie.** Zie [105](#105-het-gebruik-lezen-via-een-besloten-api).
