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
bijgewerkt: 2026-12-08
---

# API en informatiemodel

Specificaties voor de niet-functionele eisen *API* (eis 86) en *Informatiemodel* (93) en de functionaliteitgroep *API's* (104–107) van het PvE. Wat de bronnen toevoegen, is voortschrijdend inzicht op deze eisen en staat bij de eis die het uitwerkt; er zijn geen nieuwe eisen. De termen staan in [Begrippen](begrippen.md) en [Informatiemodel](informatiemodel.md). Eis 86 is de technische norm voor elke API van de catalogus; 104–107 zeggen welke gegevens externe toepassingen via een API lezen of schrijven. De ArchiMate-API voor de referentiearchitectuur staat in [Referentiearchitectuur 74](../eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten), het uitwisselen met een CMDB in [Gebruik 44](../eisen/gebruik.md#44-gegevens-uitwisselen-met-externe-bronnen); wat een gebruiker in het scherm mag zien en doen, staat bij [Aanbod](../eisen/aanbod.md), [Gebruik](../eisen/gebruik.md), [Organisatie](../eisen/organisatie.md) en [Toegangsbeveiliging](../eisen/toegangsbeveiliging.md).

## Proces

High-level swimlane (BPMN) van het werken met de API's: wie welke stap uitvoert, en in welke volgorde, met de PvE-eis bij elke taak. De details staan bij de eisen. Bron van de plaat: [api-en-informatiemodel-proces.bpmn](../processen/api-en-informatiemodel-proces.bpmn) (BPMN 2.0, te openen in een BPMN-editor); de SVG wordt daaruit gemaakt met `tools/bpmn_svg.py`. De *Externe toepassing* is een toepassing buiten de catalogus, zoals een CMDB of de productcatalogus van een aanbieder; hoe zij een autorisatie krijgt, is nog niet beslist ([105](#105-het-gebruik-lezen-via-een-besloten-api)). De applicatie Softwarecatalogus gebruikt dezelfde API's ([86](#86-api-first-volgens-de-nl-api-strategie)).

![Swimlane: API en informatiemodel](../processen/api-en-informatiemodel-proces.svg)

## Bronnen

Welke bronnen er zijn, welke status ze hebben, welke voorgaat en hoe een criterium naar een bron verwijst, staat in [Bronnen](../../docs/bronnen.md). Voor dit functiegebied:

Het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) is leidend voor wat de API's leveren en ontvangen: het heeft de vier API's van 104–107 als interfaces van de catalogus naast de schermen, met een *Externe toepassing* van een *Ontwikkelaar*, en de eisen 86 en 93, maar niet de eisen 104–107 ([API's](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis)). Het [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) is het informatiemodel waarop PvE 93 de catalogus baseert; het Archi-model is erop gebaseerd en wijkt er bewust van af waar gemeenten eigen keuzes maken. Het [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (referentie voor standaarden) kent de standaarden van PvE 86 niet. Het [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (concept) laat de afscherming van gegevens ook voor API's gelden (§6.3); zijn autorisatiematrix (§12, voorlopig) heeft één regel voor de API's. Geen document werkt de API's uit; de issues vullen aan waar het model zwijgt. De API's zijn alle vier een eis: ze scheiden de datalaag van de serviceslaag, en de applicatie Softwarecatalogus gebruikt ze zelf ([86](#86-api-first-volgens-de-nl-api-strategie)); het PvE gaf 105 als Wens en 106 en 107 als *Could have*.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [86](#86-api-first-volgens-de-nl-api-strategie) | API-first volgens de NL API-strategie | Standaarden | Eis | aanvullend | voorgesteld |
| [93](#93-gebaseerd-op-het-informatiemodel) | Gebaseerd op het informatiemodel | — | Eis | aanvullend | voorgesteld |
| [104](#104-het-aanbod-lezen-via-een-publieke-api) | Het aanbod lezen via een publieke API | Raadplegen aanbod API | Eis | aanvullend | voorgesteld |
| [105](#105-het-gebruik-lezen-via-een-besloten-api) | Het gebruik lezen via een besloten API | Raadplegen gebruik API | Eis | gewijzigd | voorgesteld |
| [106](#106-aanbod-registreren-via-een-besloten-api) | Aanbod registreren via een besloten API | Registreren aanbod API | Eis | gewijzigd | voorgesteld |
| [107](#107-gebruik-registreren-via-een-besloten-api) | Gebruik registreren via een besloten API | Registreren gebruik API | Eis | gewijzigd | voorgesteld |

Hoe de issues van deze eisen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../../docs/issues.md); die pagina is geen onderdeel van de specificatie.

## API

### 86 API-first volgens de NL API-strategie

| Kenmerk | Waarde |
|---|---|
| PvE 86 | "We ontwikkelen API-first in lijn met de NL API strategie en de recent gepubliceerde API standaarden bij het forum standaardisatie. - Dit zijn de OpenAPI Specification (https://www.forumstandaardisatie.nl/open-standaarden/openapi-specification) en - de REST-API Design Rules (https://www.forumstandaardisatie.nl/open-standaarden/rest-api-design-rules)." Rol en organisatie: geen. |
| Omschrijving | De catalogus wordt API-first ontwikkeld, in lijn met de NL API-strategie: API's scheiden de datalaag van de serviceslaag, en de applicatie Softwarecatalogus doet alles via die API's, net als eventueel andere toepassingen. Elke API, ook de ArchiMate-API en de API's voor aanbod en gebruik, heeft een openbare beschrijving volgens de OpenAPI Specification en volgt de REST-API Design Rules, in de actuele versie op de lijst van het Forum Standaardisatie. |
| Informatiemodel | Geen objecten; de beperking *Open API standaard*, die de Softwarecatalogus API en de ArchiMate API realiseren ([API's](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis)). |
| Type | Niet-functioneel — standaarden (API), architectuur |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 86](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#103](../../bronduidingen/issues/103.md) (niet-goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) |

**Acceptatiecriteria**

- De catalogus wordt API-first ontwikkeld, in lijn met de NL API-strategie ([PvE 86](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De API's volgen de OpenAPI Specification en de REST-API Design Rules van de lijst van het Forum Standaardisatie ([PvE 86](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Geldend is steeds de actuele versie op die lijst, ook na de start van de bouw; komt er een nieuwe versie op de lijst, dan voert de opdrachtnemer die binnen een afgesproken termijn door. De standaarden staan niet in het [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), de referentie voor standaarden ([#103](../../bronduidingen/issues/103.md), Ontbrekend): hier geldt de lijst.
- De catalogus heeft een datalaag en een serviceslaag, door API's van elkaar gescheiden; de applicatie Softwarecatalogus gebruikt die API's, en eventueel ook andere toepassingen.
- Alles wat de applicatie in het scherm doet, loopt via die API's, met dezelfde rechten, afscherming en controles *(afgeleid: de applicatie gebruikt de API's zelf; [#103](../../bronduidingen/issues/103.md), Inzichten)*.
- De eis geldt voor elke API van de catalogus: de ArchiMate-API ([Referentiearchitectuur 74](../eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten)) en de API's voor aanbod en gebruik ([104](#104-het-aanbod-lezen-via-een-publieke-api)–[107](#107-gebruik-registreren-via-een-besloten-api)) *(afgeleid: in het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis) realiseren de Softwarecatalogus API en de ArchiMate API beide de beperking *Open API standaard*; [#103](../../bronduidingen/issues/103.md), Inzichten)*.
- Een API is pas toetsbaar als zij gedocumenteerd is: "De AMEFF API kan ik niet testen zolang deze niet gedocumenteerd is." ([#70](../../bronduidingen/issues/70.md) r18); de OpenAPI-beschrijving van een API is die documentatie *(afgeleid: [#103](../../bronduidingen/issues/103.md), Inzichten)*.
- Elke API heeft een openbare OpenAPI-beschrijving, ook een besloten API: de beschrijving is openbaar, de gegevens niet.
- Elke API voldoet aantoonbaar aan de REST-API Design Rules, getoetst met de toetsing die de beheerder van de standaard aanbiedt.
- De rechten en de afscherming van gegevens gelden voor een API zoals voor het scherm: "De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten." ([document §6.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))

**Conflicten**

Geen.

**Open vragen**

- **Welke toepassingen.** Welke API's een externe toepassing mag gebruiken, en met welke autorisatie, is een vraag aan de product owner; zie [105](#105-het-gebruik-lezen-via-een-besloten-api).

## Informatiemodel

### 93 Gebaseerd op het informatiemodel

| Kenmerk | Waarde |
|---|---|
| PvE 93 | "De Softwarecatalogus en de Softwarecatalogus API worden gebaseerd op het informatiemodel voorzieningencatalogus" Rol en organisatie: geen. |
| Omschrijving | De catalogus, zijn formulieren, datalaag en API's gebruiken de entiteiten, relaties, attributen en waardenlijsten van het conceptueel informatiemodel gemeenten: hoe gemeenten het GIV (het informatiemodel voorzieningencatalogus) gebruiken. Waar het van het GIV afwijkt, is dat een bewuste keuze met een reden. De leverancier zet het om naar het GIV, breidt het GIV waar nodig uit en neemt er voor de sector gemeenten de termen, attributen en waardenlijsten in op; VNG keurt de omzetting goed. |
| Informatiemodel | Het hele [informatiemodel](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#inhoud), met de [wijzigingen ten opzichte van het GIV](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#wijzigingen-ten-opzichte-van-het-giv-aanvullend). |
| Type | Niet-functioneel — informatiemodel |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 93](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#96](../../bronduidingen/issues/96.md) (goedgekeurd); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- De catalogus en zijn API worden gebaseerd op het informatiemodel voorzieningencatalogus, het [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) ([PvE 93](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het ontwerp volgt het Archi-model dat op het GIV is gebaseerd, "met daarin de gewenste terminologie en een aanzet van waardenlijsten", "ook van de formulieren en API's" ([#96](../../bronduidingen/issues/96.md) r6); het Archi-model is leidend voor entiteiten en relaties, [Informatiemodel](informatiemodel.md) voor attributen en waardenlijsten ([Specificaties, Informatiemodel](../../werkwijze/regels/specificaties.md#informatiemodel)).
- VNG levert het conceptueel informatiemodel gemeenten: het Archi-model met de entiteiten en relaties (leidend), en [Informatiemodel](informatiemodel.md) met per entiteit de definitie, de attributen en de waardenlijsten.
- Elk object, elk gegeven en elke waardenlijst van de API's, de datalaag en de formulieren heeft een tegenhanger in het conceptueel informatiemodel gemeenten, met dezelfde naam. Buiten het model vallen het ingelezen ArchiMate-model zelf (views en hun eigenschappen, [Referentiearchitectuur 73](../eisen/referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren)), content en configuratie ([Beheren content en configuratie](../eisen/beheren-content-en-configuratie.md)), logging en gebeurtenissen, authenticatie, identificatie en historie, en de vaste eigenschappen van een exportbestand: die staan in de eisen of zijn van de opdrachtnemer.
- Elk objecttype van het GIV komt terug in het Archi-model, of het model legt een bewuste afwijking met reden vast.
- De leverancier zet het conceptueel informatiemodel gemeenten om naar het GIV: per entiteit, relatie, attribuut en waardenlijst de tegenhanger in het GIV of een uitbreiding van het GIV, en de termen, attributen en waardenlijsten voor de sector gemeenten in het GIV. VNG keurt de omzetting goed. Het logische en technische model (datatypes, identificatie, historie, API-schema's, datalaag) zijn van de leverancier en volgen de omzetting.
- De leverancier gaat uit van een stand van het conceptueel informatiemodel gemeenten die VNG vaststelt en bij de gunning meelevert. Een latere wijziging is een nieuwe stand met een wijzigingslijst, die via het wijzigingsbeheer van het contract de bouw bereikt.
- Een afwijking van het GIV is een *bewuste afwijking*, met een reden; zo zijn het ontbreken van een KvK-nummer en het registreren van gebruik en koppelingen op het niveau van de applicatie bewuste afwijkingen ([GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md#conflicten), Conflicten 1 en 2).

**Conflicten**

- **Afwijkingen van het GIV zonder reden.** Het [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) heeft Kwetsbaarheid, Review en de rol van een aanbieder (producent, leverancier, beheerder); het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#ontbrekend-en-verbeteringen) (leidend) heeft ze niet, en legt alleen voor de rol van een aanbieder een reden vast. Gevolg: op die punten voldoet de catalogus niet aantoonbaar aan PvE 93 ([#96](../../bronduidingen/issues/96.md), Conflicten). Reviews zijn een vraag aan de product owner ([Aanbod 18](../eisen/aanbod.md#18-dienstverleners-beoordelen)); Kwetsbaarheid komt bij de IBD-wensen (PvE 59–61, overgeslagen); de rol van een aanbieder is een bewuste afwijking van het GIV: zij volgt uit *is eigenaar van* en uit het diensttype van de diensten die de aanbieder aanbiedt ([informatiemodel](informatiemodel.md#organisatie), Aanbieder; besluit van de redacteur, 2026-12-03), en het Archi-model zegt dat bij Aanbieder.

**Open vragen**

Geen.

## API's

### 104 Het aanbod lezen via een publieke API

| Kenmerk | Waarde |
|---|---|
| PvE 104 | "Als ontwikkelaar wil ik via een veilige, publieke API toegang hebben tot aanbodinformatie uit de Softwarecatalogus—zoals aanbiedende organisaties, aangeboden softwarepakketten, ondersteunde standaarden en andere relevante eigenschappen—zodat ik deze informatie in mijn eigen toepassingen kan integreren en benutten." Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie. |
| Omschrijving | Een ontwikkelaar leest via een publieke API het aanbod uit de catalogus, om het in een eigen toepassing te gebruiken: de aanbieders, hun applicaties met versies, diensten en aangeboden koppelingen, de ondersteunde standaardversies en de overige eigenschappen van het aanbod. De API levert wat een bezoeker in de catalogus ziet, niet meer, en leest alleen; iedereen gebruikt haar zonder aanmelding, met een grens aan het aantal verzoeken. |
| Informatiemodel | Organisatie met organisatierol Aanbieder; Software met Softwareversie, Licentie, Cloud dienstverleningsmodel, Hostinglocatie, Jurisdictie, *geschikt voor* en Compliancy; Dienst met Diensttype; Koppeling; Contactpersoon ([aanbod](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik)); in het model de eis, gerealiseerd door de *Raadplegen aanbod API*, en de *Organisatie API* ([API's](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis)). |
| Type | Functioneel — raadplegen; API |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 104](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#85](../../bronduidingen/issues/85.md) (geen-specificatie); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- Een ontwikkelaar heeft via een veilige, publieke API toegang tot de aanbodinformatie uit de catalogus: aanbiedende organisaties, aangeboden applicaties, ondersteunde standaarden en andere relevante eigenschappen ([PvE 104](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- In de termen van het informatiemodel zijn dat de aanbieders, hun applicaties met versies, diensten en aangeboden koppelingen, de compliancy met standaardversies, en eigenschappen als licentie, cloud dienstverleningsmodel, hostinglocatie, jurisdictie en de referentieconcepten waarvoor een applicatie geschikt is *(afgeleid: [#85](../../bronduidingen/issues/85.md), Inzichten)*.
- Iedereen gebruikt de API, ook zonder account: het aanbod dat een bezoeker ziet, is openbaar ([Aanbod 1](../eisen/aanbod.md#1-zoeken-en-filteren-op-standaarden)) en de API is publiek ([PvE 104](../../bronduidingen/documenten/pve-bijlage-1-2.md)). De autorisatiematrix van het document, die "Raadplegen aanbod API" alleen aan de functioneel beheerder gaf (§12), is daarop bijgewerkt in [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten).
- De API levert wat een bezoeker in de catalogus ziet, niet meer: geen organisatie of aanbod dat nog niet is beoordeeld ([Organisatie 64](../eisen/organisatie.md#64-aanmeldingen-beoordelen-en-activeren)), geen aanbod waarvan een derde of VNG de gegevens bijhoudt ([Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)) en geen gegevens van het gebruik; die horen bij de besloten API van [105](#105-het-gebruik-lezen-via-een-besloten-api) *(afgeleid: [#85](../../bronduidingen/issues/85.md), Inzichten)*.
- Een toepassing gebruikt de API zonder aanmelding of sleutel. Er is een grens aan het aantal verzoeken per afzender, die de OpenAPI-beschrijving noemt; boven de grens geeft de API een duidelijke foutmelding (HTTP 429).
- De contactgegevens van een aanbieder en de contactpersoon bij een applicatie zijn openbaar, ook in de API ([Organisatie 68](../eisen/organisatie.md#68-overzicht-van-aanbieders) en [70](../eisen/organisatie.md#70-contactpersonen-per-applicatie)).
- De API leest alleen; registreren via een API is [106](#106-aanbod-registreren-via-een-besloten-api) *(afgeleid: [#85](../../bronduidingen/issues/85.md), Inzichten)*.
- De GEMMA-concepten zelf komen uit de ArchiMate-API ([Referentiearchitectuur 74](../eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten)); de API van het aanbod verwijst ernaar *(afgeleid: het Archi-model kent een *Raadplegen aanbod API* naast de *ArchiMate API*, [#85](../../bronduidingen/issues/85.md), Inzichten)*.

**Conflicten**

- **Wie de API mag gebruiken.** PvE 104 (baseline) vraagt een "publieke API"; de autorisatiematrix in het [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (§12) geeft "Raadplegen aanbod API" alleen aan de functioneel beheerder ([#85](../../bronduidingen/issues/85.md), Conflicten). Het PvE gaat voor (besluit van de redacteur, 2026-12-02); de criteria en de matrix in [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) volgen het PvE.

**Open vragen**

Geen.

### 105 Het gebruik lezen via een besloten API

| Kenmerk | Waarde |
|---|---|
| PvE 105 | "Als ontwikkelaar wil ik via een beveiligde, besloten API toegang hebben tot gebruiksinformatie uit de Softwarecatalogus - zoals organisaties die de software gebruiken, gebruikte softwarepakketten, koppelingen en andere relevante eigenschappen - zodat ik deze informatie in mijn eigen toepassingen kan integreren en benutten." Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie. Gerelateerde story: 8. |
| Omschrijving | Een externe toepassing leest via een besloten API het gebruik uit de catalogus: de afnemers, hun gebruik van applicaties, diensten en koppelingen, en de koppelingen tussen applicaties. Alleen met een geldige autorisatie, en met precies de inzage die de organisatie namens welke de toepassing werkt ook in het scherm heeft. Het PvE gaf deze eis als Wens; zij is een eis, omdat de API's de datalaag van de serviceslaag scheiden ([86](#86-api-first-volgens-de-nl-api-strategie)). |
| Informatiemodel | Organisatie met organisatierol Afnemer; Gebruik met gebruiksstatus, BIV-classificatie, IBP-risicoanalyse, contactpersoon en *gebruikt voor*; Koppeling ([gebruik](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), [koppelingen](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen)); in het model de eis, gerealiseerd door de *Raadplegen gebruik API* ([API's](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis)). Uitzondering: een autorisatie voor een toepassing is nog niet beslist. |
| Type | Functioneel — raadplegen; API |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 105](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#84](../../bronduidingen/issues/84.md) (twijfel); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3, §12 |

**Acceptatiecriteria**

- Een ontwikkelaar heeft via een beveiligde, besloten API toegang tot gebruiksinformatie uit de catalogus: organisaties die de software gebruiken, gebruikte applicaties, koppelingen en andere relevante eigenschappen ([PvE 105](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De eis heeft prioriteit Eis, niet Wens zoals in het PvE.
- In de termen van het informatiemodel zijn dat de afnemers, hun gebruik van applicaties, diensten en koppelingen (met status, BIV-classificatie, IBP-risicoanalyse en contactpersoon) en de koppelingen tussen applicaties *(afgeleid: [#84](../../bronduidingen/issues/84.md), Inzichten)*.
- Zonder geldige autorisatie geeft de API geen gebruiksinformatie ([PvE 105](../../bronduidingen/documenten/pve-bijlage-1-2.md): "beveiligde, besloten").
- "De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten." ([document §6.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd)) Via de API ziet een toepassing dus wat de organisatie namens welke zij werkt in het scherm ziet: de regels van [Gebruik 32](../eisen/gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik), [36](../eisen/gebruik.md#36-contractinformatie) en [37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties) en [Toegangsbeveiliging 84](../eisen/toegangsbeveiliging.md#84-afscherming-voor-aanbieders).
- De eis is pas vervuld als een externe toepassing de API met een eigen autorisatie gebruikt; dat de applicatie Softwarecatalogus zelf de API gebruikt ([86](#86-api-first-volgens-de-nl-api-strategie)), telt niet *(afgeleid: [#84](../../bronduidingen/issues/84.md), Inzichten)*.
- Een gebruik en een koppeling hebben in de API een mutatiedatum, zodat een bronsysteem de wijzigingen in de catalogus kan ophalen ([107](#107-gebruik-registreren-via-een-besloten-api)).

**Conflicten**

Geen.

**Open vragen**

- **Autorisatie van een toepassing.** Wie geeft een externe toepassing toegang, namens welke organisatie en met welke rechten, en hoe authenticeert een toepassing zich, nu elk account met twee factoren inlogt ([Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven))? De matrix in [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) geeft een toepassing de rechten van de gebruikersrol waarmee zij toegang kreeg; die toekenning is open. *Vraag aan de product owner* ([todo](../../todo.md)). Dit geldt ook voor [106](#106-aanbod-registreren-via-een-besloten-api) en [107](#107-gebruik-registreren-via-een-besloten-api): zij bepaalt ook wat een externe toepassing mag registreren.

### 106 Aanbod registreren via een besloten API

| Kenmerk | Waarde |
|---|---|
| PvE 106 | "Als ontwikkelaar wil ik via een beveiligde, besloten API aanbodinformatie in de Softwarecatalogus kunnen registreren, zodat ik deze informatie vanuit bestaande bronnen kan repliceren of bijwerken" Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie; prioriteit: Could have. |
| Omschrijving | Een aanbieder die zijn productinformatie al elders bijhoudt, laat een externe toepassing via een besloten API het aanbod in de catalogus registreren en bijwerken, zodat hij het niet twee keer invoert. Via de API kan alles wat in het scherm kan, met dezelfde controles. Het PvE gaf deze eis als *Could have*; zij is een eis, omdat de API's de datalaag van de serviceslaag scheiden ([86](#86-api-first-volgens-de-nl-api-strategie)). |
| Informatiemodel | Software met Softwareversie, Dienst, Koppeling en Compliancy van een Aanbieder ([aanbod](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik)); in het model de eis, gerealiseerd door de *Registreren aanbod API*, die de *Externe toepassing* bedient ([API's](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis)). |
| Type | Functioneel — registreren; API |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 106](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- Een ontwikkelaar kan via een beveiligde, besloten API aanbodinformatie in de catalogus registreren, om haar vanuit bestaande bronnen te repliceren of bij te werken ([PvE 106](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De eis heeft prioriteit Eis, niet *Could have* zoals in het PvE.
- Registreren is toevoegen, wijzigen en beëindigen van applicaties, versies, diensten en koppelingen, zoals in het scherm ([Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren)–[17](../eisen/aanbod.md#17-afgenomen-diensten-registreren)) *(afgeleid: de applicatie gebruikt dezelfde API's, [86](#86-api-first-volgens-de-nl-api-strategie))*.
- Voor wat via de API binnenkomt, gelden dezelfde controles als in het formulier: verplichte gegevens en de waardenlijsten van het informatiemodel *(afgeleid: formulier en API gebruiken hetzelfde model en dezelfde API's, [86](#86-api-first-volgens-de-nl-api-strategie), [93](#93-gebaseerd-op-het-informatiemodel))*.
- Wat een externe toepassing mag registreren, volgt uit haar autorisatie ([105](#105-het-gebruik-lezen-via-een-besloten-api)).

**Conflicten**

Geen.

**Open vragen**

- **Autorisatie.** Vraag aan de product owner; zie [105](#105-het-gebruik-lezen-via-een-besloten-api).

### 107 Gebruik registreren via een besloten API

| Kenmerk | Waarde |
|---|---|
| PvE 107 | "Als ontwikkelaar wil ik via een beveiligde, besloten API gebruiksinformatie in de Softwarecatalogus kunnen registreren, zodat ik deze informatie vanuit bestaande bronnen kan repliceren of bijwerken" Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie; prioriteit: Could have. Gerelateerde story: 8. |
| Omschrijving | Een gemeente of samenwerking laat een externe toepassing, zoals haar CMDB, via een besloten API het eigen gebruik in de catalogus bijwerken, zodat zij het niet twee keer invoert. Met de API van [105](#105-het-gebruik-lezen-via-een-besloten-api) is dit het uitwisselen van gegevens met een CMDB ([Gebruik 44](../eisen/gebruik.md#44-gegevens-uitwisselen-met-externe-bronnen)): het bronsysteem leidt voor de gegevens die het levert, de catalogus voor de rest. Een gebruik zonder verplicht gegeven komt binnen als onvolledig. Het PvE gaf deze eis als *Could have*; zij is een eis, omdat de API's de datalaag van de serviceslaag scheiden ([86](#86-api-first-volgens-de-nl-api-strategie)). |
| Informatiemodel | Gebruik en Koppeling van een Afnemer, *registreert voor deelnemer* ([gebruik](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik)); in het model de eis, gerealiseerd door de *Registreren gebruik API*, die de *Externe toepassing* bedient ([API's](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis)). |
| Type | Functioneel — registreren; API |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 107](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#151](../../bronduidingen/issues/151.md) (niet-goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- Een ontwikkelaar kan via een beveiligde, besloten API gebruiksinformatie in de catalogus registreren, om haar vanuit bestaande bronnen te repliceren of bij te werken ([PvE 107](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De eis heeft prioriteit Eis, niet *Could have* zoals in het PvE.
- Registreren is toevoegen, wijzigen en beëindigen van gebruik en koppelingen, zoals in het scherm ([Gebruik 35](../eisen/gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht)–[41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)), ook door een samenwerking voor haar deelnemers ([Gebruik 39](../eisen/gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten)) *(afgeleid: de applicatie gebruikt dezelfde API's, [86](#86-api-first-volgens-de-nl-api-strategie); [#151](../../bronduidingen/issues/151.md), Inzichten)*.
- Wat een externe toepassing mag registreren, volgt uit haar autorisatie ([105](#105-het-gebruik-lezen-via-een-besloten-api)).

*Uitwisselen met een bronsysteem*

- Een gebruik dat via de API wordt bijgehouden, toont dat in het scherm, met de naam van het bronsysteem.
- Een levering overschrijft alleen de gegevens die zij meelevert. Gegevens die het bronsysteem niet levert, zoals *gebruikt voor*, beheert de gebruik-beheerder in de catalogus.
- Wijzigt een gebruik-beheerder in het scherm een gegeven dat het bronsysteem levert, dan waarschuwt het scherm dat de volgende levering het overschrijft.
- Het bronsysteem haalt de wijzigingen in de catalogus op via de API van [105](#105-het-gebruik-lezen-via-een-besloten-api), met de mutatiedatum; zo werkt het bijwerken "over en weer" ([PvE 44](../../bronduidingen/documenten/pve-bijlage-1-2.md), [Gebruik 44](../eisen/gebruik.md#44-gegevens-uitwisselen-met-externe-bronnen)).

*Controles en onvolledige gegevens*

- Voor wat via de API binnenkomt, gelden dezelfde controles als in het formulier, zoals de waardenlijsten van het informatiemodel *(afgeleid: formulier en API gebruiken hetzelfde model en dezelfde API's, [86](#86-api-first-volgens-de-nl-api-strategie), [93](#93-gebaseerd-op-het-informatiemodel))*, met één uitzondering: een gebruik zonder een verplicht gegeven wordt niet geweigerd.
- Een gebruik dat zonder een verplicht gegeven binnenkomt, zoals *gebruikt voor* ([Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties)), wordt opgeslagen en gemarkeerd als onvolledig, zoals een gemigreerd object ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)); de API meldt welke gegevens ontbreken.
- Een onvolledig gebruik staat in het blok *Aan te vullen* op het dashboard ([Beheren content en configuratie 26](../eisen/beheren-content-en-configuratie.md#26-beginschermen-per-rol)).

**Conflicten**

Geen.

**Open vragen**

- **Autorisatie.** Vraag aan de product owner; zie [105](#105-het-gebruik-lezen-via-een-besloten-api).
