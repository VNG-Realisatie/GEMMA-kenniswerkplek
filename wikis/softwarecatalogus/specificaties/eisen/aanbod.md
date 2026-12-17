---
id: aanbod
type: specificaties
functiegebied: Aanbod
pve:
- '1'
- '2'
- '3'
- '4'
- '5'
- '6'
- '7'
- '8'
- '9'
- '10'
- '11'
- '12'
- 12a
- '13'
- '14'
- '15'
- '16'
- '17'
- '18'
- '19'
- '20'
- '21'
bijgewerkt: 2026-12-16
---

# Aanbod

Specificaties voor de functionaliteitgroepen *Aanbod* (eisen 1–10), *Aanbod en gebruik wensen* (11–20, met 12a) en *Aanbod wensen* (21) van het PvE. Uitleg: [Leeswijzer](../leeswijzer.md). Organisaties en hun deelname (aanbieder, afnemer) staan in [Organisatie](organisatie.md).

## Proces

Swimlane van het proces rond het aanbod, met per taak de PvE-eis. Bron van de plaat: [aanbod-proces.bpmn](../processen/aanbod-proces.bpmn). De taak *Ontbrekende aanbieder registreren* hoort bij [Organisatie](organisatie.md#67-een-ontbrekende-aanbieder-registreren) (67). Weigert een aanbieder een registratie in beheer te nemen, dan gaat die naar de functioneel beheerder ([6](#6-registraties-van-derden-in-beheer-nemen)); een aanbieder die niet in de catalogus staat, nodigt eerst de gemeente uit en daarna VNG ([10](#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder)). Het bevestigen van een voorgesteld gebruik (8) is uitgewerkt bij PvE 38 (Gebruik).

![Swimlane: aanbod](../processen/aanbod-proces.svg)

## Bronnen

Wat elke bron hier levert (zie de [Leeswijzer](../leeswijzer.md#bronnen)):

- [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod): softwareproducten (applicaties en systeemsoftware) met versies, licentie, cloud dienstverleningsmodel, hostingdiensten met hostinglocatie en jurisdictie, diensten, compliancy met een standaardversie, en *is geregistreerd door* naast *is eigenaar van*.
- [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md): welke referentiecomponenten, standaarden en standaardversies er zijn, en of een standaard verplicht of aanbevolen is.
- [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md): wat aanbieders van hun afnemers zien (§6) en wie wat mag (§12).
- Geen uitwerkingsdocument gaat over het aanbod zelf.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [1](#1-zoeken-en-filteren-op-standaarden) | Zoeken en filteren op standaarden | Raadplegen aanbod | Eis | gewijzigd | voorgesteld |
| [2](#2-software-registreren-en-classificeren) | Software registreren en classificeren | Registreren aangeboden pakketten | Eis | gewijzigd | voorgesteld |
| [3](#3-contactpersoon-per-applicatie) | Contactpersoon per applicatie | Registreren aangeboden pakketten | Eis | aanvullend | voorgesteld |
| [4](#4-ondersteunde-standaarden-en-testrapporten) | Ondersteunde standaarden en testrapporten | Registreren aangeboden pakketten | Eis | gewijzigd | voorgesteld |
| [5](#5-licentievorm) | Licentievorm | Registreren aangeboden pakketten | Eis | aanvullend | voorgesteld |
| [6](#6-registraties-van-derden-in-beheer-nemen) | Registraties van derden in beheer nemen | Registreren aangeboden pakketten | Eis | aanvullend | voorgesteld |
| [7](#7-on-premise-of-cloud) | On-premise of cloud | Registreren aangeboden pakketten | Eis | aanvullend | voorgesteld |
| [8](#8-afnemers-van-een-applicatie-registreren) | Afnemers van een applicatie registreren | Registreren aangeboden pakketten | Eis | aanvullend | voorgesteld |
| [9](#9-overzicht-van-door-derden-geregistreerde-applicaties-en-aanbieders) | Overzicht van door derden geregistreerde applicaties en aanbieders | Registreren aangeboden pakketten | Eis | aanvullend | voorgesteld |
| [10](#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder) | Ontbrekende applicaties opvoeren namens een aanbieder | Registreren aangeboden pakketten | Eis | gewijzigd | voorgesteld |
| [11](#11-advies-met-ai) | Advies met AI | Advisering op basis van AI | Wens | gewijzigd | voorgesteld |
| [12](#12-zoeken-en-filteren-op-diensten) | Zoeken en filteren op diensten | Dienstverleners | Wens | aanvullend | voorgesteld |
| [12a](#12a-exporteren-naar-een-spreadsheet) | Exporteren naar een spreadsheet | Exporteren | Eis | aanvullend | voorgesteld |
| [13](#13-importeren-uit-een-spreadsheet) | Importeren uit een spreadsheet | Exporteren en importeren | Wens | aanvullend | voorgesteld |
| [14](#14-cloudprovider-hostinglocatie-en-jurisdictie) | Cloudprovider, hostinglocatie en jurisdictie | Registreren cloud-provider | Wens | aanvullend | voorgesteld |
| [15](#15-waar-een-gebruikte-applicatie-draait) | Waar een gebruikte applicatie draait | Registreren cloud-provider | Wens | aanvullend | voorgesteld |
| [16](#16-diensten-bij-een-applicatie) | Diensten bij een applicatie | Registreren en raadplegen diensten | Wens | aanvullend | voorgesteld |
| [17](#17-afgenomen-diensten-registreren) | Afgenomen diensten registreren | Registreren en raadplegen diensten | Wens | aanvullend | voorgesteld |
| [18](#18-dienstverleners-beoordelen) | Dienstverleners beoordelen | Registreren en raadplegen diensten | Wens | bestaand | baseline |
| [19](#19-beheren-in-een-tabel) | Beheren in een tabel | Registreren met tabel | Wens | aanvullend | voorgesteld |
| [20](#20-statistieken) | Statistieken | Tonen statistieken | Wens | aanvullend | voorgesteld |
| [21](#21-applicaties-vergelijken) | Applicaties vergelijken | Vergelijken pakketten | Wens | aanvullend | voorgesteld |

Hoe de issues van deze functionaliteitgroepen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../../docs/issues.md); die pagina is geen onderdeel van de specificatie.

## Aanbod

### 1 Zoeken en filteren op standaarden

| Kenmerk | Waarde |
|---|---|
| PvE 1 | "Als aanbod-raadpleger wil ik pakketten kunnen zoeken en filteren op ondersteuning van verplichte en aanbevolen standaarden, zodat ik pakketten kan selecteren die goed samenwerken met de door mij gebruikte pakketten en voorzieningen." Rol: Aanbod-raadpleger; organisatie: Gemeenten, publiek. |
| Omschrijving | Elke bezoeker (in het PvE: aanbod-raadpleger) zoekt en filtert applicaties op de standaarden die zij ondersteunen. Welke standaarden verplicht of aanbevolen zijn, komt uit de GEMMA: daar zijn standaarden aan referentiecomponenten gekoppeld, en is dezelfde standaard bij de ene referentiecomponent verplicht en bij de andere aanbevolen. Het filter werkt op wat aanbieders bij hun applicaties opgeven ([4](#4-ondersteunde-standaarden-en-testrapporten)), per standaardversie. Aanbod is daarbij altijd te vinden op naam en aanbieder, en te filteren op aanbod waarvan de aanbieder de gegevens zelf bijhoudt. |
| Informatiemodel | Softwareproduct, Compliancy met een Standaardversie, Koppeling *loopt via* Softwareproduct en *heeft aansluiting* Aansluiting, die *ondersteunt* Standaardversie ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)); Referentiecomponent, Standaard met Beheerder en URL, en Standaardversie met Beheerstatus uit de GEMMA ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#3](../../bronduidingen/issues/3.md) (goedgekeurd); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §2, §12 |

**Acceptatiecriteria**

- [C1 Zoeken en filteren in het aanbod](#c1-zoeken-en-filteren-in-het-aanbod)
- [C2 Filteren op standaarden](#c2-filteren-op-standaarden)
- [C3 Ondersteuning via een intermediair bekijken](#c3-ondersteuning-via-een-intermediair-bekijken)
- [C4 Filteren op koppelingen](#c4-filteren-op-koppelingen)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 2 Software registreren en classificeren

| Kenmerk | Waarde |
|---|---|
| PvE 2 | "Als aanbod-beheerder wil ik mijn pakketten eenmalig registreren en classificeren op basis van de referentiearchitecturen van de voor mij relevante sector(en), opdat mijn pakket vindbaar is voor afnemers uit meerdere sectoren met hun eigen filteringangen" Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder van een aanbieder, van elke soort organisatie, registreert software eenmalig, met de aanbieder als eigenaar, en classificeert haar door haar te koppelen aan referentieconcepten uit de referentiearchitectuur van een sector: een applicatie aan referentiecomponenten, systeemsoftware aan technologiecomponenten; voor gemeenten komen die uit de GEMMA. Een applicatie is aan minstens één referentiecomponent gekoppeld, en kan er meer hebben. De catalogus ondersteunt de referentiearchitecturen van meerdere sectoren; de GEMMA is de eerste. Een applicatie heeft minimaal één versie; meerdere versies heeft zij alleen als de afnemer haar zelf kan hosten. De aanbieder houdt twee dingen bij: of de applicatie nog leverbaar is, en per versie of hij haar ondersteunt. Is een applicatie niet meer leverbaar, dan blijft zij in de catalogus en kunnen bestaande afnemers haar blijven gebruiken; verwijderen kan alleen als er geen gebruik, koppeling of dienst naar verwijst. De standaarden, de licentie, de hosting en de contactpersoon staan bij [3](#3-contactpersoon-per-applicatie), [4](#4-ondersteunde-standaarden-en-testrapporten), [5](#5-licentievorm), [7](#7-on-premise-of-cloud) en [14](#14-cloudprovider-hostinglocatie-en-jurisdictie). |
| Informatiemodel | Softwareproduct met Leverbaarheid, in de soorten Applicatie en Systeemsoftware (*soort softwareproduct*), met Softwareversie met Ondersteuningsstatus; Aanbieder *is eigenaar van* Softwareproduct ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)); Referentieconcept uit een referentiearchitectuur bij een Sector, met Referentiecomponent (Applicatie *is geschikt voor*) en Technologiecomponent (Systeemsoftware *is geschikt voor*) ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#4](../../bronduidingen/issues/4.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- [C1 Softwaregegevens invullen](#c1-softwaregegevens-invullen)
- [C2 Software classificeren](#c2-software-classificeren)
- [C5 Versies bijhouden](#c5-versies-bijhouden)
- [C10 Software niet meer leverbaar maken](#c10-software-niet-meer-leverbaar-maken)
- [C11 Ondersteuning van een versie beëindigen](#c11-ondersteuning-van-een-versie-beëindigen)
- [C12 Signaal over levering of ondersteuning bekijken](#c12-signaal-over-levering-of-ondersteuning-bekijken)
- [C13 Software verwijderen](#c13-software-verwijderen)
- [C14 Filteren op leverbaarheid, licentie en hosting](#c14-filteren-op-leverbaarheid-licentie-en-hosting)

**Conflicten**

Geen.

**Open vragen**

- **Welke referentiearchitecturen** naast de GEMMA, en hoe een aanbieder kiest welke sectoren voor hem relevant zijn. *Vraag aan ArchiXL* ([todo](../../todo.md)).

### 3 Contactpersoon per applicatie

| Kenmerk | Waarde |
|---|---|
| PvE 3 | "Als aanbod-beheerder wil ik voor elk pakket een contactpersoon kunnen aanwijzen, zodat gemeenten direct in contact kunnen komen met de verantwoordelijke persoon voor dat pakket." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder wijst voor elke applicatie een contactpersoon aan, zodat gemeenten direct contact kunnen opnemen met de verantwoordelijke persoon. Een contactpersoon is een gebruiker met een account, zodat hij de gegevens waarvoor hij verantwoordelijk is zelf bijwerkt. Meerdere contactpersonen per aanbieder en hun koppeling aan applicaties staan bij [Organisatie 70](organisatie.md#70-contactpersonen-per-applicatie). |
| Informatiemodel | Softwareproduct *heeft contactpersoon* Gebruikersaccount, gekoppeld aan de Aanbieder (R9) ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#5](../../bronduidingen/issues/5.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- [C1 Softwaregegevens invullen](#c1-softwaregegevens-invullen)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 4 Ondersteunde standaarden en testrapporten

| Kenmerk | Waarde |
|---|---|
| PvE 4 | "Als aanbod-beheerder wil ik kunnen registreren welke standaarden door mijn pakket worden ondersteund en eventueel testrapporten beschikbaar stellen, zodat gebruikers deze informatie kunnen inzien en erop kunnen zoeken en filteren." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder legt per applicatie vast welke standaardversies zij ondersteunt, en kan per standaardversie een testrapport beschikbaar stellen. Hij kiest uit de standaarden die in de GEMMA gekoppeld zijn aan de referentiecomponenten waarop hij de applicatie classificeerde ([2](#2-software-registreren-en-classificeren)). Bezoekers zien de ondersteunde standaarden bij de applicatie en zoeken en filteren erop ([1](#1-zoeken-en-filteren-op-standaarden)). |
| Informatiemodel | Compliancy van een Softwareproduct met een Standaardversie ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)); Standaard met Beheerder, URL, Toetsing en Toetsing-URL ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#standaard)); Document met Documenttype testrapport *gaat over* de Compliancy ([GIV-Gemeenten, Documentatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#6](../../bronduidingen/issues/6.md) (goedgekeurd); [#284](../../bronduidingen/issues/284.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) |

**Acceptatiecriteria**

- [C6 Ondersteunde standaardversies kiezen](#c6-ondersteunde-standaardversies-kiezen)
- [C7 Testrapport toevoegen](#c7-testrapport-toevoegen)
- [C8 Ondersteunde standaarden bekijken](#c8-ondersteunde-standaarden-bekijken)
- [C9 Signaal over een standaardversie afhandelen](#c9-signaal-over-een-standaardversie-afhandelen)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 5 Licentievorm

| Kenmerk | Waarde |
|---|---|
| PvE 5 | "Als aanbod-beheerder wil ik per pakket de licentievorm kunnen registreren, inclusief open-source licenties, zodat gebruikers de voorwaarden kennen en daarop kunnen zoeken en filteren." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder registreert per applicatie precies één licentie: open source of gesloten, bij open source met de naam van de licentie, en eventueel een verwijzing. De licenties komen uit een lijst van de catalogus, niet uit de GEMMA, die de functioneel beheerder beheert, met de meest voorkomende bovenaan. Gebruikers zoeken en filteren op de licentie. |
| Informatiemodel | Licentie van een Softwareproduct ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#7](../../bronduidingen/issues/7.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- [C3 Licentie kiezen](#c3-licentie-kiezen)
- [C14 Filteren op leverbaarheid, licentie en hosting](#c14-filteren-op-leverbaarheid-licentie-en-hosting)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 6 Registraties van derden in beheer nemen

| Kenmerk | Waarde |
|---|---|
| PvE 6 | "Als aanbod-beheerder zie ik de door gebruik-beheerders onder mijn organisatie toegevoegde pakketten, opdat ik het beheer van deze registratie kan overnemen, aanvullen en verbeteren." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder ziet de applicaties en diensten die een derde onder zijn organisatie registreerde ([10](#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder), [16](#16-diensten-bij-een-applicatie)), krijgt daarvan een signaal, bijvoorbeeld op zijn dashboard, en kan de registratie in beheer nemen; daarna is de aanbieder registratiebeheerder. Wie de registrator is, blijft vastgelegd, los van wie eigenaar is. |
| Informatiemodel | Softwareproduct *is geregistreerd door* Organisatie; Aanbieder *is eigenaar van* Softwareproduct ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#8](../../bronduidingen/issues/8.md) (goedgekeurd); [#54](../../bronduidingen/issues/54.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- [C18 Signalen en voorstellen overzien](#c18-signalen-en-voorstellen-overzien)
- [C19 Registratie in beheer nemen](#c19-registratie-in-beheer-nemen)
- [C20 Registratie weigeren](#c20-registratie-weigeren)
- [C21 Registraties van derden overzien](#c21-registraties-van-derden-overzien)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 7 On-premise of cloud

| Kenmerk | Waarde |
|---|---|
| PvE 7 | "Als aanbod-beheerder  wil ik bij een applicatie kunnen aangeven of deze on-premise of in de Cloud wordt aangeboden, zodat afnemers hierop kunnen zoeken en filteren" Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder geeft bij een applicatie aan hoe zij wordt geleverd: On-premises/self managed, IaaS, PaaS of SaaS, één of meer tegelijk. De waarden en hun definities komen uit de GEMMA. Afnemers zoeken en filteren hierop. Waar de applicatie wordt gehost, staat bij [14](#14-cloudprovider-hostinglocatie-en-jurisdictie); welke optie een afnemer gebruikt, bij [15](#15-waar-een-gebruikte-applicatie-draait). |
| Informatiemodel | Softwareproduct met Cloud dienstverleningsmodel ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#9](../../bronduidingen/issues/9.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- [C4 Hostingopties kiezen](#c4-hostingopties-kiezen)
- [C14 Filteren op leverbaarheid, licentie en hosting](#c14-filteren-op-leverbaarheid-licentie-en-hosting)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 8 Afnemers van een applicatie registreren

| Kenmerk | Waarde |
|---|---|
| PvE 8 | "Als aanbod-beheerder wil ik kunnen registreren welke organisaties mijn pakket gebruiken, zodat het pakket als concept verschijnt in hun pakketoverzicht. Dit stelt hen in staat om het gebruik te bevestigen of af te wijzen, waardoor inzichtelijk wordt hoeveel gemeenten daadwerkelijk gebruikmaken van mijn pakket." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder registreert welke afnemers zijn applicatie gebruiken. Het gebruik verschijnt dan met bevestigingsstatus Voorgesteld in hun applicatieoverzicht; de afnemer bevestigt of wijst het gebruik af. Alleen bevestigd gebruik telt. Zo stelt een betrokken aanbieder ook het gebruik van een koppeling voor. Een aanbieder ziet per eigen applicatie en dienst hoeveel en welke afnemers die gebruiken, en verder niets van hun landschap; van een koppeling ziet hij niet wie haar gebruikt, behalve de afnemers aan wie hij het gebruik zelf voorstelde. |
| Informatiemodel | Gebruik van een Softwareproduct door een Afnemer; Gebruik *is geregistreerd door* een Organisatie ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (inzage van aanbieders) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.1, §6.3; [#10](../../bronduidingen/issues/10.md) (twijfel); [#54](../../bronduidingen/issues/54.md) (goedgekeurd) |

**Acceptatiecriteria**

- [C18 Signalen en voorstellen overzien](#c18-signalen-en-voorstellen-overzien)
- [C24 Gebruik voorstellen](#c24-gebruik-voorstellen)
- [C25 Voorgesteld gebruik bevestigen of afwijzen](#c25-voorgesteld-gebruik-bevestigen-of-afwijzen)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 9 Overzicht van door derden geregistreerde applicaties en aanbieders

| Kenmerk | Waarde |
|---|---|
| PvE 9 | "Als functioneel beheerder wil ik een overzicht kunnen opvragen van alle door gebruik-beheerders geregistreerde pakketten en/of aanbieders, opdat ik deze kan wijzigen en eventueel samenvoegen met een andere concept-pakket of bestaand leveranciers pakket." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder heeft een overzicht van alle applicaties en aanbieders die derden registreerden ([10](#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder), [Organisatie 67](organisatie.md#67-een-ontbrekende-aanbieder-registreren)), en kan ze wijzigen en samenvoegen met een andere applicatie met registratiebeheerder derde of met een bestaande applicatie van de aanbieder. |
| Informatiemodel | Softwareproduct *is geregistreerd door* Organisatie ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)). |
| Type | Functioneel — beheer |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#11](../../bronduidingen/issues/11.md) (twijfel) |

**Acceptatiecriteria**

- [C21 Registraties van derden overzien](#c21-registraties-van-derden-overzien)
- [C22 Applicaties samenvoegen](#c22-applicaties-samenvoegen)
- [C23 Samengevoegde applicatie bekijken](#c23-samengevoegde-applicatie-bekijken)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 10 Ontbrekende applicaties opvoeren namens een aanbieder

| Kenmerk | Waarde |
|---|---|
| PvE 10 | "Als gebruik-beheerder wil ik namens een geregistreerde aanbieder pakketten kunnen opvoeren die ontbreken, opdat ik en andere gemeenten en samenwerkingen deze kunnen opnemen in ons landschap. Door gebruik-beheerders toegevoegde pakketten (en organisaties) krijgen een 'concept-status' en een vermelding wie het pakket geregistreerd heeft. Dit kan later door de echte aanbieder worden overgenomen. Dat een pakket een 'concept-status' heeft is altijd expliciet zichtbaar." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband, VNGR. |
| Omschrijving | Een gebruik-beheerder van een afnemer, of een aanbod-beheerder van een andere aanbieder, registreert een applicatie die ontbreekt namens de aanbieder, zodat afnemers haar in hun applicatieoverzicht kunnen opnemen en aanbieders er een koppeling mee kunnen registreren. Hij zoekt eerst of de applicatie al bestaat. Staat de aanbieder niet in de catalogus, dan registreert hij haar eerst ([Organisatie 67](organisatie.md#67-een-ontbrekende-aanbieder-registreren)). De applicatie heeft de vermelding *Gegevens bijgehouden door derde* tot de aanbieder de registratie in beheer neemt ([6](#6-registraties-van-derden-in-beheer-nemen)); tot dan is zij niet publiek. Het doel is één registratie per applicatie, zonder vervuiling en dubbelen. |
| Informatiemodel | Softwareproduct met Softwareversie; Aanbieder *is eigenaar van* Softwareproduct; Softwareproduct *is geregistreerd door* Organisatie ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (zichtbaarheid) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#12](../../bronduidingen/issues/12.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- [C15 Ontbrekende applicatie registreren](#c15-ontbrekende-applicatie-registreren)
- [C16 Ontbrekende aanbieder uitnodigen](#c16-ontbrekende-aanbieder-uitnodigen)
- [C17 Aanbieder opvolgen die zich niet aanmeldt](#c17-aanbieder-opvolgen-die-zich-niet-aanmeldt)
- [C18 Signalen en voorstellen overzien](#c18-signalen-en-voorstellen-overzien)
- [C19 Registratie in beheer nemen](#c19-registratie-in-beheer-nemen)
- [C21 Registraties van derden overzien](#c21-registraties-van-derden-overzien)

**Conflicten**

Geen.

**Open vragen**

Geen.

## Aanbod en gebruik wensen

### 11 Advies met AI

| Kenmerk | Waarde |
|---|---|
| PvE 11 | "Als raadpleger wil ik middels AI inzicht krijgen in leveranciers en pakketten, zodat ik advies krijg over ondersteunde standaarden, vaak gebruikte pakketten, en andere relevante inzichten. Voorwaarde is dat er geen inzicht wordt gegeven in het specifieke gebruik van pakketten door gemeenten en samenwerkingsverbanden." Rol: Aanbod- en gebruik-raadpleger; organisatie: Leverancier, Gemeente, Samenwerkingsverband, VNGR. |
| Omschrijving | Een raadpleger krijgt met AI inzicht in aanbieders en applicaties, met advies over ondersteunde standaarden, vaak gebruikte applicaties en andere inzichten. Het advies geeft nooit meer inzicht in het specifieke gebruik van applicaties door gemeenten en samenwerkingen dan de vrager in de catalogus mag zien. |
| Informatiemodel | Aanbieder, Softwareproduct, Compliancy, Gebruik ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); [GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — raadplegen; niet-functioneel — beveiliging (afscherming van gebruik) |
| Prioriteit | Wens |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#13](../../bronduidingen/issues/13.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- [C19 Advies vragen (wens)](#c19-advies-vragen-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 12 Zoeken en filteren op diensten

| Kenmerk | Waarde |
|---|---|
| PvE 12 | "Als aanbod-raadpleger wil ik kunnen zoeken en filteren op aangeboden diensten, zodat ik dienstverleners kan selecteren die passen bij mijn wensen" Rol: Aanbod-raadpleger; organisatie: Gemeenten, publiek. |
| Omschrijving | Elke bezoeker zoekt en filtert op aangeboden diensten, zodat hij dienstverleners kan kiezen die passen bij zijn wensen. Een dienst heeft een diensttype en wordt aangeboden voor een applicatie of een koppeling, ook door een andere organisatie dan de eigenaar van de applicatie of een betrokken aanbieder van de koppeling ([16](#16-diensten-bij-een-applicatie)). Een dienst is altijd te vinden op naam, aanbieder en soort, en te filteren op diensten waarvan de aanbieder de gegevens zelf bijhoudt. |
| Informatiemodel | Dienst met Diensttype, *is aangeboden voor* Softwareproduct of Koppeling; Aanbieder *is eigenaar van* Dienst ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#14](../../bronduidingen/issues/14.md) (twijfel); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- [C5 Zoeken en filteren op diensten (wens)](#c5-zoeken-en-filteren-op-diensten-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 12a Exporteren naar een spreadsheet

| Kenmerk | Waarde |
|---|---|
| PvE 12a | "Als aanbod- en gebruik-beheerder wil ik data vanuit de softwarecatalogus kunnen exporteren , zodat ik deze in een spreadsheet kan bewerken en/of kan gebruiken voor een andere toepassing." Rol: Aanbod- en gebruik-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder, een gebruik-beheerder en een gebruik-raadpleger exporteren de gegevens van hun eigen organisatie, over aanbod en gebruik, en de functioneel beheerder die van alle organisaties, naar een spreadsheet (Excel, en als extra formaat CSV), om ze te bewerken of elders te gebruiken. De export bevat per object de naam en het Object ID, zodat hij weer is in te lezen ([13](#13-importeren-uit-een-spreadsheet)), en niets wat de gebruiker in de catalogus niet mag zien. Deze export is niet de AMEFF-export voor een ArchiMate-tool (PvE 72). |
| Informatiemodel | De objecten van aanbod en gebruik met hun relaties: Softwareproduct, Softwareversie, Dienst, Koppeling, Gebruik ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — export; niet-functioneel — beveiliging (afscherming) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#15](../../bronduidingen/issues/15.md) (goedgekeurd); [#16](../../bronduidingen/issues/16.md) (goedgekeurd); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3, §12 |

**Acceptatiecriteria**

- [C11 Overzicht naar een spreadsheet exporteren](#c11-overzicht-naar-een-spreadsheet-exporteren)
- [C12 Geëxporteerde gegevens bekijken](#c12-geëxporteerde-gegevens-bekijken)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 13 Importeren uit een spreadsheet

| Kenmerk | Waarde |
|---|---|
| PvE 13 | "Als aanbod- en gebruik-beheerder wil ik uit de Softwarecatalogus geëxporteerde- en door mij aangepaste gegevens weer kunnen importeren, zodat ik wijzigingen efficiënt kan doorvoeren." Rol: Aanbod- en gebruik-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder of gebruik-beheerder leest een geëxporteerde en bewerkte spreadsheet weer in; de id's bepalen welk object wordt bijgewerkt. |
| Informatiemodel | Als bij [12a](#12a-exporteren-naar-een-spreadsheet). |
| Type | Functioneel — import |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#16](../../bronduidingen/issues/16.md) (goedgekeurd); [#15](../../bronduidingen/issues/15.md) (goedgekeurd) |

**Acceptatiecriteria**

- [C13 Spreadsheet importeren (wens)](#c13-spreadsheet-importeren-wens)
- [C14 Geïmporteerde gegevens bekijken (wens)](#c14-geïmporteerde-gegevens-bekijken-wens)
- [C15 Kiezen bij een tussentijdse wijziging (wens)](#c15-kiezen-bij-een-tussentijdse-wijziging-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 14 Cloudprovider, hostinglocatie en jurisdictie

| Kenmerk | Waarde |
|---|---|
| PvE 14 | "Als aanbod-beheerder wil ik bij SaaS voorzieningen kunnen aangeven bij  welke cloud-provider (Microsoft, Azure, de Gemeente,etc.) deze draait, zodat ik kan aantonen waar de data van mijn pakketten is opgeslagen en kan aantonen dat we voldoen aan de wetgeving." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder legt bij een applicatie die als SaaS wordt aangeboden vast op welke hostingdiensten zij draait, bij welke cloudproviders dus, en per hostingdienst waar en onder welk recht zij wordt gehost (hostinglocatie en jurisdictie), gekozen uit wat de hostingdienst beschikbaar heeft, zodat hij kan aantonen waar de data staat en dat aan de wetgeving wordt voldaan. Bij IaaS, PaaS en On-premises installeert de afnemer de applicatie zelf, en legt zij de hostingdienst vast bij haar gebruik ([15](#15-waar-een-gebruikte-applicatie-draait)). |
| Informatiemodel | Hostingdienst (een Dienst) met Hostinglocatie en Jurisdictie; Softwareproduct *draait op* Hostingdienst, met Hostinglocatie en Jurisdictie (Hosting van softwareproduct); regel R12 ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)). |
| Type | Functioneel — registratie |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#38](../../bronduidingen/issues/38.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- [C26 Hostingdiensten van software kiezen (wens)](#c26-hostingdiensten-van-software-kiezen-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 15 Waar een gebruikte applicatie draait

| Kenmerk | Waarde |
|---|---|
| PvE 15 | "Als gebruik-beheerder wil ik kunnen registreren waar mijn pakketten draaien (on-premise, bij gecontracteerde cloud-providers), opdat er inzicht is in de cloud-transitie van gemeenten en samenwerkingen en de Ciso kan aantonen dat we voldoen aan wetgeving" Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder registreert bij zijn gebruik van een applicatie waar het draait: hij kiest de hostingoptie uit de opties die de aanbieder voor de applicatie opgaf, en bij een cloudoptie de hostingdienst, met hostinglocatie en jurisdictie. Zo is er inzicht in de cloudtransitie van gemeenten en samenwerkingen en kan de CISO aantonen dat aan de wetgeving wordt voldaan. |
| Informatiemodel | Gebruik van een Softwareproduct, met Hostingoptie, *draait op* Hostingdienst, met Hostinglocatie en Jurisdictie (Hosting van gebruik); regel R13 ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — registratie |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#37](../../bronduidingen/issues/37.md) (twijfel) |

**Acceptatiecriteria**

- [C27 Vastleggen waar een gebruik draait (wens)](#c27-vastleggen-waar-een-gebruik-draait-wens)
- [C32 Afgenomen dienst registreren (wens)](#c32-afgenomen-dienst-registreren-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 16 Diensten bij een applicatie

| Kenmerk | Waarde |
|---|---|
| PvE 16 | "Als aanbod-beheerder wil ik voor een pakket, van mezelf of een andere aanbieder, kunnen vastleggen welke diensten ik bied voor dit pakket, zodat aan gebruikers per pakket een overzicht kan worden getoond van beschikbare diensten en dienstverleners" Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder legt voor een applicatie of een koppeling, van zijn eigen organisatie of van een andere, vast welke diensten hij ervoor biedt, met per dienst het diensttype, een omschrijving, contactpersonen, de diensten waarvan zij gebruikmaakt en of hij de dienst nog aan nieuwe afnemers levert. Een hostingdienst registreert hij op dezelfde manier; welke software erop draait, staat bij [14](#14-cloudprovider-hostinglocatie-en-jurisdictie) en [15](#15-waar-een-gebruikte-applicatie-draait). Bij elke applicatie en elke koppeling ziet de gebruiker de beschikbare diensten en dienstverleners. De functioneel beheerder beheert de lijst van diensttypen. |
| Informatiemodel | Dienst met Diensttype, Omschrijving, Leverbaarheid en Registratiebeheerder, *heeft contactpersoon* Gebruikersaccount, *is aangeboden voor* Softwareproduct of Koppeling, *maakt gebruik van* Dienst; Aanbieder *is eigenaar van* Dienst ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)). |
| Type | Functioneel — registratie en raadplegen |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#36](../../bronduidingen/issues/36.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- [C28 Dienst registreren (wens)](#c28-dienst-registreren-wens)
- [C29 Diensten bij software of een koppeling bekijken (wens)](#c29-diensten-bij-software-of-een-koppeling-bekijken-wens)
- [C30 Ontbrekende dienst registreren (wens)](#c30-ontbrekende-dienst-registreren-wens)
- [C31 Dienstverlener uitnodigen voor een koppeling (wens)](#c31-dienstverlener-uitnodigen-voor-een-koppeling-wens)
- [C33 Dienst niet meer leverbaar maken (wens)](#c33-dienst-niet-meer-leverbaar-maken-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 17 Afgenomen diensten registreren

| Kenmerk | Waarde |
|---|---|
| PvE 17 | "Als gebruik-beheerder wil ik kunnen registreren welke diensten ik afneem voor de pakketten in mijn pakketoverzicht, zodat ik overzicht heb en kennis over dienstverlening kan delen met andere afnemers." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder registreert welke diensten zijn organisatie afneemt voor de applicaties in haar applicatieoverzicht, zodat zij overzicht heeft en andere afnemers kunnen zien welke dienstverleners zij gebruikt. |
| Informatiemodel | Gebruik *betreft* een Dienst en *is afgenomen voor* het Gebruik van een Softwareproduct of Koppeling; regel R14 ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — registratie |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#35](../../bronduidingen/issues/35.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- [C32 Afgenomen dienst registreren (wens)](#c32-afgenomen-dienst-registreren-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 18 Dienstverleners beoordelen

| Kenmerk | Waarde |
|---|---|
| PvE 18 | "Als gebruik-beheerder wil ik mijn dienstverleners een rating of testimonial kunnen geven, zodat andere gebruikers dit kunnen meenemen bij het kiezen van een leverancier." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder geeft zijn dienstverleners een rating of testimonial, die andere gebruikers meewegen bij het kiezen van een leverancier. |
| Informatiemodel | Geen: het GIV-Gemeenten kent geen beoordeling (zie Conflicten). Het GIV heeft een Review ([GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md)). |
| Type | Functioneel — registratie en raadplegen |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#34](../../bronduidingen/issues/34.md) (niet-goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- **O1** Een gebruik-beheerder kan zijn dienstverleners een rating of testimonial geven ([PvE 18](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Andere gebruikers zien de ratings en testimonials bij het kiezen van een leverancier ([PvE 18](../../bronduidingen/documenten/pve-bijlage-1-2.md)).

**Conflicten**

- **Beoordelingen in de catalogus of extern.** PvE 18 en 46 (Wens) vragen ratings en testimonials, en het GIV (baseline) heeft een Review; het GIV-Gemeenten niet, zoals het Archi-model, dat de aantekening heeft "Een review (of recensie) kan extern gemodelleerd worden, waarmee we aangeven dat dit geen functionaliteit is om zelf in te voozien" ([Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#conflicten), Conflicten 4). Besluit: de wens blijft staan en wordt na de eerste oplevering uitgewerkt; tot dan wordt er niets voor gebouwd (besluit van de product owner, 2026-12-15; [todo](../../todo.md)).

**Open vragen**

Geen.

### 19 Beheren in een tabel

| Kenmerk | Waarde |
|---|---|
| PvE 19 | "Als aanbod- en gebruik-beheerder wil ik mijn pakketoverzicht, koppelingen, en portfolio kunnen beheren in een overzichtelijke tabel, zodat ik met minimale inspanning en goed overzicht wijzigingen kan aanbrengen." Rol: Aanbod- en gebruik-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder en een gebruik-beheerder beheren hun gegevens in een overzichtelijke tabel in de catalogus: de gebruik-beheerder het applicatieoverzicht en de koppelingen, de aanbod-beheerder het portfolio, het aanbod van zijn organisatie. |
| Informatiemodel | Gebruik van een Afnemer, ook van een Koppeling; Softwareproduct en Dienst waarvan de Aanbieder eigenaar is, Koppeling waaraan zij ondersteuning geeft ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — registratie |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#33](../../bronduidingen/issues/33.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- [C9 Gegeven wijzigen in de tabel (wens)](#c9-gegeven-wijzigen-in-de-tabel-wens)
- [C10 Meer regels tegelijk wijzigen (wens)](#c10-meer-regels-tegelijk-wijzigen-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 20 Statistieken

| Kenmerk | Waarde |
|---|---|
| PvE 20 | "Als raadpleger wil ik statistieken zien over de inhoud van de Softwarecatalogus, opdat ik inzicht krijg in het aanbod en het gebruik van pakketten. Gebruik-raadplegers mogen gemeente-specifieke informatie zien, aanbod-raadplegers niet. Denk aan aantal bezoekers (per pakket), aantal leveranciers, aantal gemeenten/samenwerking, voortgang gemeenten (sterren), marktverdeling leveranciers, adoptie van standaarden, etc." Rol: Aanbod- en gebruik-raadpleger; organisatie: Leverancier, Gemeente, Samenwerkingsverband, VNGR. |
| Omschrijving | Raadplegers zien statistieken over het aanbod en het gebruik in de catalogus. Gebruikers van gemeenten en samenwerkingen zien statistieken over hun eigen gebruik en dat van andere gemeenten; een aanbieder ziet statistieken over haar eigen aanbod, met de afnemers ([8](#8-afnemers-van-een-applicatie-registreren)); de VNG-raadpleger ziet statistieken; een bezoeker ziet landelijke aantallen zonder gemeente-specifieke informatie. De catalogus legt de gebeurtenissen vast die de statistieken vragen. |
| Informatiemodel | Softwareproduct, Dienst, Koppeling, Gebruik, Organisatie, Compliancy ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — raadplegen; niet-functioneel — beveiliging (inzage) |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#54](../../bronduidingen/issues/54.md) (goedgekeurd); [#32](../../bronduidingen/issues/32.md) (twijfel, overgenomen door de redacteur); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- [C16 Statistieken over de catalogus bekijken (wens)](#c16-statistieken-over-de-catalogus-bekijken-wens)
- [C17 Statistieken over het eigen aanbod bekijken (wens)](#c17-statistieken-over-het-eigen-aanbod-bekijken-wens)
- [C18 Landelijke aantallen bekijken (wens)](#c18-landelijke-aantallen-bekijken-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

## Aanbod wensen

### 21 Applicaties vergelijken

| Kenmerk | Waarde |
|---|---|
| PvE 21 | "Als aanbod-raadpleger wil ik meerdere pakketten kunnen selecteren en deze in een overzichtelijke tabel naast elkaar vergelijken op basis van eigenschappen en statistieken, zodat ik eenvoudig een goed geïnformeerde keuze kan maken, vergelijkbaar met platforms zoals kieskeurig.nl." Rol: Aanbod-raadpleger; organisatie: Gemeenten, publiek. |
| Omschrijving | Een bezoeker selecteert twee tot vier applicaties uit de zoekresultaten en vergelijkt ze naast elkaar in een tabel, op eigenschappen (onder meer referentiecomponenten, standaarden, cloud dienstverleningsmodellen, hosting, licentie en bedrijfsobjecten) en op de statistieken aantal afnemers en aantal aanbieders van diensten voor de applicatie. Diensten vergelijkt hij op dezelfde manier, in een eigen vergelijking, op soort dienst en op aantal afnemers en aantal aanbieders van een dienst van dezelfde soort. |
| Informatiemodel | Softwareproduct met de Referentiecomponenten waarvoor het geschikt is, Compliancy, Licentie, Cloud dienstverleningsmodel, *draait op* Hostingdienst met Hostinglocatie en Jurisdictie, en de Bedrijfsobjecten die het beheert of raadpleegt; Dienst met soort dienst, *is aangeboden voor* Softwareproduct of Koppeling; het aantal Gebruiken ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur); [GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#31](../../bronduidingen/issues/31.md) (goedgekeurd) |

**Acceptatiecriteria**

- [C6 Kiezen wat je vergelijkt (wens)](#c6-kiezen-wat-je-vergelijkt-wens)
- [C7 Applicaties vergelijken (wens)](#c7-applicaties-vergelijken-wens)
- [C8 Diensten vergelijken (wens)](#c8-diensten-vergelijken-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

## Acceptatiecriteria: aanbod vinden en in bulk bijwerken

De eisen hierboven noemen elk hun criteria; hoe je een criterium leest, staat in de [Leeswijzer](../leeswijzer.md#criteria-in-clusters). De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../testdatabase/testdatabase.md) en de labels uit [UX-teksten](ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

*Software* is een applicatie of systeemsoftware. Het *applicatieoverzicht* is al het gebruik van één gemeente of samenwerking; het *portfolio* is het aanbod van één aanbieder: zijn software en diensten, en de koppelingen waarvoor hij een ondersteuningsniveau geeft.

### 1. Software vinden (iedereen; PvE 1)

Dekt: [Zoeken en filteren op standaarden (1)](#1-zoeken-en-filteren-op-standaarden).

Bronnen: [#3](../../bronduidingen/issues/3.md) r3; [GEMMA-architectuurmodel, release 2026-10-02](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md).

#### C1 Zoeken en filteren in het aanbod

Iedereen, ook zonder account, zoekt en filtert in het aanbod:

- software is altijd te vinden op haar naam en op haar aanbieder, met een zoekterm en zonder eerst iets anders te kiezen; op aanbieder kan hij ook filteren;
- wie ook aanbod ziet waarvan een derde of VNG de gegevens bijhoudt, kan filteren op aanbod waarvan de aanbieder de gegevens zelf bijhoudt; een bezoeker ziet alleen zulk aanbod;
- het resultaat voldoet aan alles wat hij koos: de zoekterm, elk filter en elke waarde binnen een filter;
- van een gegeven dat maar één waarde heeft, zoals de aanbieder, kiest hij één waarde tegelijk;
- het aanbod van een aanbieder die niet Actief is, staat niet in het resultaat en niet in de overzichten van het aanbod.

<dl><dd><small><em>Test</em>

- Bezoeker: filter bij *Referentiecomponenten* op Generiek zaakafhandelcomponent en Belastingencomponent → Geen software: geen enkele is voor beide geschikt.
- Bezoeker: haal Belastingencomponent weg → Zaaksysteem.
- Bezoeker: haal alle filters weg, filter bij *Aanbieder* op Leverancier Noord en kies daarna Leverancier Zuid → Alleen Belastingsysteem; Leverancier Noord is niet meer gekozen.
- Bezoeker: haal het filter weg en zoek op Leverancier Zuid → Onder meer Belastingsysteem.
- Ria: filter bij *Aanbieder* op Leverancier Ver → Burgerloket en Afsprakenmodule.
- Ria: filter ook bij *Gegevens bijgehouden door* op Aanbieder → Geen software: een derde houdt de gegevens van beide bij.
- Ria: haal het filter bij *Aanbieder* weg → Onder meer Zaaksysteem en Belastingsysteem, niet Burgerloket.
- Fatima: zet Leverancier Zuid op Inactief, met een reden → Opgeslagen.
- Bezoeker: zoek Belastingsysteem → Niet gevonden.
- Fatima: zet Leverancier Zuid weer op Actief → Opgeslagen.

</small>
</dd></dl>

#### C2 Filteren op standaarden

Iedereen filtert software op de standaarden die de aanbieder als ondersteund opgaf:

- op een standaard, waarbij elke versie meetelt, of op één standaardversie;
- kiest hij een referentiecomponent, dan toont het filter meteen de standaarden die de GEMMA daarbij vraagt, elk met verplicht of aanbevolen; bij meer referentiecomponenten staat dat er per referentiecomponent bij;
- ondersteunt software van een standaard alleen versies met de beheerstatus Einde ondersteuning of Teruggetrokken, dan staat die beheerstatus bij de software en in het filter.

<dl><dd><small><em>Test</em>

- Bezoeker: filter bij *Referentiecomponenten* op Generiek zaakafhandelcomponent → Het filter op standaarden toont onder meer RGBZ (verplicht) en StUF ZKN (aanbevolen).
- Bezoeker: kies in plaats daarvan Belastingencomponent → RGBZ is nu aanbevolen.
- Bezoeker: haal de referentiecomponent weg en filter op de standaard StUF ZKN → Onder meer Zaaksysteem.
- Bezoeker: filter op de versie StUF ZKN 2.01 → Geen software: Zaaksysteem ondersteunt alleen 3.10.
- Bezoeker: filter op de standaard Digikoppeling WUS → Servicebus; bij de software en in het filter staat Teruggetrokken bij versie 3.0.

</small>
</dd></dl>

#### C3 Ondersteuning via een intermediair bekijken

Het filter op standaarden toont ook software die een standaardversie via een intermediair ondersteunt: een koppeling met die software loopt via een intermediair, en de aansluiting aan de andere kant ondersteunt de standaardversie.

- bij de software staat dat het via een intermediair is, met de naam van de intermediair en een link naar de koppeling;
- alleen een koppeling die de gebruiker mag zien, telt mee.

<dl><dd><small><em>Test</em>

- Bezoeker: filter op de standaard Betalen en invorderen services → Belastingsysteem, en Zaaksysteem met de vermelding dat het via een intermediair is, Servicebus.
- Bezoeker: klik bij Zaaksysteem op de link → Koppeling 2 opent.
- Testrapport: een koppeling die alleen in gebruik is, telt niet mee voor een bezoeker, en wel voor een gemeente.

</small>
</dd></dl>

#### C4 Filteren op koppelingen

De gebruiker vindt software die samenwerkt met wat hij al heeft:

- hij kiest een of meer applicaties of buitengemeentelijke voorzieningen, en ziet de software met een koppeling waarvan een gekozen applicatie of voorziening de andere kant is;
- hij kan kiezen of de koppeling aangeboden wordt, in gebruik is, of beide;
- alleen koppelingen die hij mag zien, tellen mee.

<dl><dd><small><em>Test</em>

- Bezoeker: filter op een koppeling met Belastingsysteem → Zaaksysteem.
- Bezoeker: filter op een koppeling met LV-BAG → Geen software.
- Ria: filter op een koppeling met LV-BAG → Zaaksysteem.
- Ria: kies ook *Status van de koppeling* Aangeboden → Geen software: koppeling 3 is alleen in gebruik.

</small>
</dd></dl>

### 2. Diensten vinden (iedereen; PvE 12 (wens))

Dekt: [Zoeken en filteren op diensten (12, wens)](#12-zoeken-en-filteren-op-diensten).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C5 Zoeken en filteren op diensten (wens)

Iedereen, ook zonder account, zoekt en filtert de aangeboden diensten, en opent vanuit het resultaat een dienst en haar dienstverlener. Een dienst is altijd te vinden op haar naam, haar soort en haar aanbieder, zonder eerst software te kiezen. Een dienst die niet meer leverbaar is, staat na de datum standaard niet in het resultaat ([C33](#c33-dienst-niet-meer-leverbaar-maken-wens)). Hij zoekt op naam en aanbieder, en filtert op:

- soort dienst: de diensttypen en Hostingdienst;
- aanbieder, van elke soort organisatie;
- diensten waarvan de aanbieder de gegevens zelf bijhoudt, zoals bij software ([C1](#c1-zoeken-en-filteren-in-het-aanbod));
- software waarvoor de dienst wordt aangeboden, bij een hostingdienst de software die erop draait *(wens: 14)*;
- referentiecomponent van die software;
- koppeling.

<dl><dd><small><em>Test</em>

- Bezoeker: zoek in de diensten op Hosting Noord → Hosting Noord, van Leverancier Noord.
- Bezoeker: haal de zoekterm weg en filter de diensten bij *Aanbieder* op Leverancier Zuid → Implementatie Zuid.
- Bezoeker: haal dat filter weg en filter de diensten bij *Soort dienst* op Implementatieondersteuning → Implementatie Zuid, van Leverancier Zuid.
- Bezoeker: filter in plaats daarvan op de software Zaaksysteem → Implementatie Zuid en Hosting Noord.
- Bezoeker: filter in plaats daarvan op Generiek zaakafhandelcomponent → Dezelfde twee diensten.
- Bezoeker: filter in plaats daarvan op koppeling 2 → Koppelbeheer Dal.
- Bezoeker: open Koppelbeheer Dal en klik op de dienstverlener → Gemeente Dal.
- Testrapport: een dienst waarvan een derde de gegevens bijhoudt, valt weg bij het filter op wat de aanbieder zelf bijhoudt.

</small>
</dd></dl>

### 3. Vergelijken (iedereen; PvE 21 (wens))

Dekt: [Applicaties vergelijken (21, wens)](#21-applicaties-vergelijken).

Bronnen: [#31](../../bronduidingen/issues/31.md) r3.

#### C6 Kiezen wat je vergelijkt (wens)

Iedereen, ook zonder account, kiest in de zoekresultaten wat hij wil vergelijken:

- minstens twee en hoogstens vier applicaties, of minstens twee en hoogstens vier diensten *(wens: 12)*;
- applicaties en diensten staan nooit in dezelfde vergelijking.

<dl><dd><small><em>Test</em>

- Ria: kies in de zoekresultaten Zaaksysteem, Belastingsysteem, Servicebus, Burgerloket en Afsprakenmodule → De vijfde is niet te kiezen.
- Bezoeker: kies in de zoekresultaten alleen Zaaksysteem → Vergelijken kan nog niet: kies er minstens twee.
- Bezoeker: kies ook Belastingsysteem en Servicebus → Vergelijken kan.

</small>
</dd></dl>

#### C7 Applicaties vergelijken (wens)

De gebruiker ziet de gekozen applicaties naast elkaar in een tabel, met minstens:

- de referentiecomponenten, de ondersteunde standaarden, de hostingopties en de licentie;
- de bedrijfsobjecten die de applicatie beheert of raadpleegt, als de aanbieder ze opgaf;
- de hostingdiensten waarop zij draait, met hostinglocatie en jurisdictie *(wens: 14)*;
- de diensten die ervoor worden aangeboden, met hun soort en aanbieder *(wens: 16)*;
- het aantal afnemers, zonder hun namen;
- het aantal aanbieders dat er een dienst voor aanbiedt; een hostingdienst telt daarbij niet mee *(wens: 16)*.

<dl><dd><small><em>Test</em>

- Bezoeker: vergelijk Zaaksysteem, Belastingsysteem en Servicebus → Ze staan naast elkaar, met onder meer *Referentiecomponenten*, *Ondersteunde standaarden* en *Hostingopties*; alleen bij Servicebus Open source, met de EUPL.
- Bezoeker: bekijk het aantal afnemers → 2 bij Zaaksysteem, 1 bij Belastingsysteem en 0 bij Servicebus, zonder namen.
- Bezoeker: bekijk bij Zaaksysteem de diensten en de hosting → Implementatieondersteuning van Leverancier Zuid, 1 aanbieder; Hosting Noord, met Nederland en Nederlands recht.
- Bedrijfsobjecten zijn nog niet te testen: ze hebben in de GEMMA-release van 2026-10-02 geen status, en zulke concepten toont de catalogus niet.

</small>
</dd></dl>

#### C8 Diensten vergelijken (wens)

De gebruiker ziet de gekozen diensten *(wens: 12, 16)* naast elkaar in een tabel, met:

- de soort dienst, de naam, de omschrijving en de aanbieder;
- de software en koppelingen waarvoor de dienst wordt aangeboden;
- het aantal afnemers, zonder hun namen;
- het aantal aanbieders van een dienst van dezelfde soort voor dezelfde software of koppelingen.

<dl><dd><small><em>Test</em>

- Bezoeker: vergelijk Implementatie Zuid en Koppelbeheer Dal → Implementatieondersteuning van Leverancier Zuid voor Zaaksysteem, naast Technisch beheer van Gemeente Dal voor koppeling 2.
- Bezoeker: bekijk de aantallen → Bij beide 0 afnemers en 1 aanbieder.
- Testrapport: twee aanbieders met dezelfde soort dienst voor dezelfde applicatie geven 2 aanbieders.

</small>
</dd></dl>

### 4. Beheren in een tabel (aanbod-beheerder en gebruik-beheerder; PvE 19 (wens))

Dekt: [Beheren in een tabel (19, wens)](#19-beheren-in-een-tabel).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C9 Gegeven wijzigen in de tabel (wens)

De beheerder bekijkt de gegevens van de eigen organisatie in een tabel en wijzigt een gegeven in de cel:

- een gebruik-beheerder in het applicatieoverzicht, met de koppelingen; een aanbod-beheerder in het portfolio, met de koppelingen en de diensten *(wens: 16)*;
- de tabel toont per regel de belangrijkste gegevens;
- dezelfde rechten, controles en waarschuwingen gelden als in het formulier.

<dl><dd><small><em>Test</em>

- Pieter: open het applicatieoverzicht van Gemeente Oost als tabel → Zaaksysteem, Belastingsysteem, koppeling 1 en koppeling 3, met onder meer *Status van het gebruik*.
- Pieter: wijzig in de cel bij koppeling 3 *Status van het gebruik* in Niet meer in gebruik → Opgeslagen.
- Pieter: maak in de cel bij Zaaksysteem *Gebruikt voor* leeg → Een foutmelding: kies er minstens één.
- Wim: open het applicatieoverzicht van Gemeente West als tabel en wijzig *Status van het gebruik* van Belastingsysteem → Dat kan niet: Samenwerking Ring registreerde dit gebruik.
- Ria: open het applicatieoverzicht van Gemeente Oost en wijzig een gegeven → Dat kan niet.
- Sanne: open het portfolio van Leverancier Noord als tabel → Zaaksysteem, Hosting Noord, en koppelingen 1 en 2.

</small>
</dd></dl>

#### C10 Meer regels tegelijk wijzigen (wens)

De beheerder past dezelfde wijziging in één keer toe op meer regels van de tabel. Is de wijziging bij één regel niet toegestaan, dan wijzigt er niets, en ziet hij bij welke regel het misgaat.

<dl><dd><small><em>Test</em>

- Pieter: kies Belastingsysteem en koppeling 1, en zet *Status van het gebruik* in één keer op In gebruik → Beide zijn In gebruik.
- Wim: kies in het applicatieoverzicht van Gemeente West Burgerloket en Belastingsysteem, en zet *Status van het gebruik* op Niet meer in gebruik → Een foutmelding bij Belastingsysteem; Burgerloket is nog In gebruik.

</small>
</dd></dl>

### 5. Exporteren en importeren (aanbod-beheerder en gebruik-beheerder; PvE 12a, 13 (wens))

Dekt: [Exporteren naar een spreadsheet (12a)](#12a-exporteren-naar-een-spreadsheet), [Importeren uit een spreadsheet (13, wens)](#13-importeren-uit-een-spreadsheet).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3, §12; [#15](../../bronduidingen/issues/15.md) r6, r11, r13, r16; [#16](../../bronduidingen/issues/16.md) r3.

Deze export is om gegevens te bewerken of elders te gebruiken. De export naar een architectuurtool staat bij Overzicht exporteren (Referentiearchitectuur C16).

#### C11 Overzicht naar een spreadsheet exporteren

De gebruiker exporteert de gegevens van de eigen organisatie:

- een gebruik-beheerder het applicatieoverzicht, met de gegevens van de software, koppelingen en diensten daarin *(wens: 16)*;
- een gebruik-raadpleger het applicatieoverzicht, zonder die gegevens van het aanbod;
- een aanbod-beheerder het portfolio;
- een functioneel beheerder beide, van elke organisatie;
- een VNG-raadpleger en een bezoeker niets; ook wat een gebruiker van een andere organisatie mag inzien, exporteert hij hier niet.

Hij kiest Excel, of CSV als extra formaat. De export bevat wat het overzicht op dat moment toont: met een filter wat is gefilterd, zonder filter alles.

<dl><dd><small><em>Test</em>

- Pieter: filter het applicatieoverzicht op *Status van het gebruik* In gebruik en exporteer naar Excel → Zaaksysteem, Belastingsysteem en koppeling 1, niet koppeling 3.
- Pieter: haal het filter weg en exporteer naar Excel en naar CSV → Twee bestanden, ook met koppeling 3.
- Ria: exporteer het applicatieoverzicht van Gemeente Oost → Een bestand met dezelfde gebruiken.
- Ria: open het applicatieoverzicht van Gemeente West en zoek de export naar een spreadsheet → Die is er niet.
- Sanne: exporteer het portfolio van Leverancier Noord → Niet Archiefpakket: het overzicht toont standaard alleen wat leverbaar is.
- Bezoeker: open het portfolio van Leverancier Noord en zoek de export → Die is er niet.

</small>
</dd></dl>

#### C12 Geëxporteerde gegevens bekijken

De gebruiker vindt in het bestand software met haar versies, koppelingen, gebruik en diensten *(wens: 16)*, elk met de gegevens uit het GIV-Gemeenten:

- elk object, en elk object waarnaar het verwijst, heeft een kolom met de naam en een kolom met het Object ID; ook een relatie heeft een Object ID;
- er staan geen gegevens en geen kolommen in die hij in de catalogus niet mag zien;
- de interne gegevens van een gebruik staan alleen in de export van de eigen organisatie, niet in die van de functioneel beheerder;
- een aanbieder ziet bij zijn software en diensten de namen van de afnemers; bij een koppeling alleen het aantal, en de namen van de afnemers aan wie hij het gebruik voorstelde.

<dl><dd><small><em>Test</em>

- Pieter: open het Excel-bestand zonder filter → Bij elk gebruik het Object ID, en de naam en het Object ID van de software of koppeling; bij Zaaksysteem de *Interne notitie* Contract loopt tot eind volgend jaar.
- Fatima: exporteer het applicatieoverzicht van Gemeente Oost en open het → Geen kolom *Interne notitie*.
- Joost: exporteer het portfolio van Leverancier Zuid en open het → Bij Belastingsysteem Gemeente Oost en Gemeente West; bij koppeling 1 alleen 1 afnemer, zonder naam.

</small>
</dd></dl>

#### C13 Spreadsheet importeren (wens)

Een aanbod-beheerder of gebruik-beheerder importeert een Excel-bestand dat hij exporteerde en aanpaste:

- vóór het verwerken ziet hij wat er verandert;
- per regel gelden dezelfde rechten, controles en waarschuwingen als in het formulier;
- bevat één regel een fout, dan verwerkt de import niets, en ziet hij per regel wat er mis is; ook een Object ID dat de catalogus niet kent, is een fout.

<dl><dd><small><em>Test</em>

- Ria: zoek een manier om te importeren → Die is er niet.
- Pieter: wijzig in het Excel-bestand de *Omschrijving* van Zaaksysteem en importeer het → Een foutmelding bij die regel: je mag Zaaksysteem niet wijzigen.
- Sanne: toon in het portfolio ook wat niet meer leverbaar is, en exporteer het naar Excel → Ook Archiefpakket.
- Sanne: maak in het bestand de *Omschrijving* van Zaaksysteem leeg en importeer het → Een foutmelding bij die regel; er is niets geïmporteerd.
- Sanne: vul een nieuwe *Omschrijving* van Zaaksysteem in, verwijder de regel van Hosting Noord, en voeg zonder Object ID de dienst Implementatie Noord toe, met Implementatieondersteuning, een *Omschrijving* en het Object ID van Zaaksysteem; importeer het → Vooraf zie je 1 wijziging, bij Zaaksysteem, en 1 nieuwe dienst; Hosting Noord staat er niet bij.

</small>
</dd></dl>

#### C14 Geïmporteerde gegevens bekijken (wens)

Na het bevestigen staan de wijzigingen in de catalogus:

- een regel met een Object ID werkt dat object bij; een regel zonder maakt een nieuw object, behalve bij een gebruik dat er al is: dat herkent de catalogus zoals bij Gegevens uitwisselen via een bestand (Gebruik C33);
- een object waarvan de regel ontbreekt, blijft zoals het was;
- het Object ID bepaalt om welk object het gaat, ook bij een verwijzing; staat daar een andere naam bij, dan telt die niet.

<dl><dd><small><em>Test</em>

- Sanne: bevestig de import → Zaaksysteem heeft de nieuwe *Omschrijving*.
- Bezoeker: bekijk *Diensten* van Leverancier Noord → Hosting Noord en Implementatie Noord.
- Testrapport: een verwijzing met het Object ID van het ene object en de naam van een ander.

</small>
</dd></dl>

#### C15 Kiezen bij een tussentijdse wijziging (wens)

Wijzigde een ander een object na de export, dan meldt de import dat, ook als de beheerder die regel zelf niet aanpaste. Hij kiest per object welke versie blijft.

<dl><dd><small><em>Test</em>

- Sanne: exporteer het portfolio opnieuw, ook met wat niet meer leverbaar is → Een nieuw bestand.
- Bas: wijzig de *Omschrijving* van Archiefpakket → Opgeslagen.
- Sanne: wijzig in het nieuwe bestand de *Omschrijving* van Archiefpakket en importeer het → Een melding dat Archiefpakket na de export is gewijzigd, met beide versies.
- Sanne: kies de versie in de catalogus en bevestig → Archiefpakket heeft de *Omschrijving* van Bas.

</small>
</dd></dl>

### 6. Statistieken (PvE 20 (wens))

Dekt: [Statistieken (20, wens)](#20-statistieken).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#32](../../bronduidingen/issues/32.md) r3; [#54](../../bronduidingen/issues/54.md) r6.

Statistieken over het eigen applicatieoverzicht van een gemeente staan bij [Gebruik 42](gebruik.md#42-statistieken-over-het-eigen-applicatieoverzicht). Het aantal afnemers telt overal hetzelfde: bevestigd gebruik dat In gebruik is ([Gebruik, cluster 6](gebruik.md#6-gebruik-vinden-en-vergelijken-gebruikers-van-gemeenten-samenwerkingen-en-vng-pve-31-32-33-34)), en elke deelnemer voor wie een samenwerking het registreerde.

#### C16 Statistieken over de catalogus bekijken (wens)

Gebruikers van gemeenten, samenwerkingen en VNG zien statistieken over de hele catalogus, ook per gemeente en samenwerking:

- inhoud: het aantal applicaties, diensten *(wens: 16)* en koppelingen, gebruikte referentiecomponenten en standaarden, en aanbieders waarvan applicaties zijn afgenomen; en het percentage ondersteunde standaardversies zonder testrapport;
- ontwikkeling: hoeveel gemeenten een applicatie opvoerden, in de laatste drie maanden of in een tijdlijn;
- activiteit: het aantal exports en geladen views, het aantal bewerkingen door gemeenten en door leveranciers in de laatste drie maanden, en per organisatie de datum waarop er het laatst iemand inlogde, zonder naam;
- belangstelling: welke applicaties het meest met elkaar zijn vergeleken *(wens: 21)*, en welke in de laatste drie maanden het meest zijn gezocht.

De cijfers over activiteit en belangstelling komen uit de audit-logging en de gebruiksgebeurtenissen, niet uit het webstatistiekenpakket *(automatisch; wens: [Niet-functioneel 90](niet-functioneel.md#90-logging-van-activiteiten))*.

<dl><dd><small><em>Test</em>

- Ria: bekijk van hoeveel aanbieders applicaties zijn afgenomen → 3: Leverancier Noord, Leverancier Zuid en Leverancier Ver.
- Ria: bekijk het percentage standaardversies zonder testrapport → 67%: 2 van de 3.
- Ria: bekijk de cijfers van Gemeente Oost → 2 applicaties en 2 koppelingen.
- Ria: bekijk welke applicaties het meest met elkaar zijn vergeleken → Zaaksysteem, Belastingsysteem en Servicebus.
- Vera: bekijk dezelfde statistieken → Dezelfde cijfers.
- Testrapport: de cijfers over drie maanden en in een tijdlijn, en de bron van elk cijfer.

</small>
</dd></dl>

#### C17 Statistieken over het eigen aanbod bekijken (wens)

De aanbod-beheerder ziet statistieken over het aanbod van de eigen organisatie, en niet over dat van een ander:

- het aantal afnemers per applicatie, dienst *(wens: 16)* en koppeling;
- het aantal koppelingen met en diensten *(wens: 16)* voor zijn applicaties;
- het aantal referentiecomponenten dat hij bij zijn applicaties opgaf, naast het aantal waarvoor afnemers ze gebruiken;
- het aantal ondersteunde standaardversies zonder testrapport;
- per applicatie hoe volledig zij is ingevuld, als percentage van de velden met een balk, en per applicatie en dienst de datum van de laatste bewerking;
- welke applicaties onlangs zijn bekeken, zonder door wie *(wens: [Niet-functioneel 90](niet-functioneel.md#90-logging-van-activiteiten))*;
- hoe vaak een applicatie in een vergelijking stond, en met welke andere *(wens: 21, [Niet-functioneel 90](niet-functioneel.md#90-logging-van-activiteiten))*;
- de datum waarop de gebruikers van de eigen organisatie het laatst inlogden;
- hoeveel andere aanbieders een applicatie opvoerden, in de laatste drie maanden of in een tijdlijn.

<dl><dd><small><em>Test</em>

- Joost: bekijk de statistieken van Leverancier Zuid → Belastingsysteem met 2 afnemers en 2 koppelingen, en 1 standaardversie zonder testrapport.
- Joost: bekijk hoe vaak Belastingsysteem is vergeleken → 1 keer, met Zaaksysteem en Servicebus.
- Joost: noteer hoe volledig Belastingsysteem is ingevuld, en vul een *Productpagina* in → Het percentage is hoger, en de laatste bewerking is van vandaag.
- Joost: zoek de statistieken van Zaaksysteem → Die zijn er niet.

</small>
</dd></dl>

#### C18 Landelijke aantallen bekijken (wens)

Iedereen, ook zonder account, ziet landelijke aantallen, zonder namen van afnemers en zonder cijfers per gemeente:

- het aantal aanbieders, gemeenten, samenwerkingen, applicaties, koppelingen en diensten *(wens: 16)*;
- per standaard het aantal applicaties dat haar ondersteunt;
- de marktverdeling: per referentiecomponent het aantal afnemers van elke aanbieder.

Een aanbieder die de gebruiker niet mag zien, telt mee als *overig*, zonder naam.

<dl><dd><small><em>Test</em>

- Bezoeker: bekijk de marktverdeling bij Belastingencomponent → Leverancier Zuid, 2.
- Bezoeker: bekijk de marktverdeling bij Mijngemeentecomponent → Overig, 1.
- Ria: bekijk de marktverdeling bij Mijngemeentecomponent → Leverancier Ver, 1.
- Bezoeker: zoek de cijfers van Gemeente Oost → Die zijn er niet.

</small>
</dd></dl>

### 7. Advies met AI (iedereen; PvE 11 (wens))

Dekt: [Advies met AI (11, wens)](#11-advies-met-ai).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C19 Advies vragen (wens)

De gebruiker vraagt AI om inzicht in aanbieders en applicaties, en krijgt advies over ondersteunde standaarden, vaak gebruikte applicaties en andere relevante inzichten. Het advies toont nooit meer dan hij in de catalogus mag zien:

- een bezoeker en een aanbieder krijgen geen inzicht in het gebruik door een bepaalde gemeente of samenwerking, behalve een aanbieder in wie zijn eigen software en diensten gebruikt;
- een gebruiker van een gemeente, samenwerking of VNG krijgt advies binnen zijn eigen inzage.

<dl><dd><small><em>Test</em>

- Bezoeker: vraag welke applicaties voor zaakafhandeling StUF ZKN ondersteunen → Onder meer Zaaksysteem van Leverancier Noord.
- Bezoeker: vraag welke gemeenten Zaaksysteem gebruiken → Hoogstens het aantal, 2, zonder namen.
- Joost: vraag welke applicaties Gemeente Oost gebruikt → Alleen Belastingsysteem, niet Zaaksysteem.
- Ria: vraag welke gemeenten Zaaksysteem gebruiken → Gemeente Oost en Gemeente West.

</small>
</dd></dl>

## Acceptatiecriteria: aanbod vastleggen

De eisen hierboven noemen elk hun criteria; hoe je een criterium leest, staat in de [Leeswijzer](../leeswijzer.md#criteria-in-clusters). De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../testdatabase/testdatabase.md) en de labels uit [UX-teksten](ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

*Software* is een applicatie of systeemsoftware. Een *derde* is een organisatie die aanbod registreert namens een andere aanbieder.

### 1. Software registreren (aanbod-beheerder; PvE 2, 3, 5, 7)

Dekt: [Software registreren en classificeren (2)](#2-software-registreren-en-classificeren), [Contactpersoon per applicatie (3)](#3-contactpersoon-per-applicatie), [Licentievorm (5)](#5-licentievorm), [On-premise of cloud (7)](#7-on-premise-of-cloud).

Bronnen: [#4](../../bronduidingen/issues/4.md) r5, r10; [#7](../../bronduidingen/issues/7.md) r3, r8; [#9](../../bronduidingen/issues/9.md) r11; [Archi-model Softwarecatalogus, werkbestand 2026-12-03 (tweede stand)](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md).

Elke soort organisatie kan aanbieder zijn, ook een gemeente, samenwerking of community.

#### C1 Softwaregegevens invullen

De aanbod-beheerder registreert software van de eigen organisatie, één keer voor afnemers uit alle sectoren:

- hij kiest of het een applicatie of systeemsoftware is;
- hij vult de productnaam en een omschrijving in, en kiest of hij de software nog aan nieuwe afnemers levert;
- als hij wil, vult hij de productpagina en een logo in, en kiest hij contactpersonen uit de accounts van de eigen organisatie;
- als hij wil, kiest hij de software die er onderdeel van is (een suite), en bij een applicatie de bedrijfsobjecten die zij beheert of raadpleegt;
- de eigen organisatie is de aanbieder *(automatisch)*.

<dl><dd><small><em>Test</em>

- Sanne: registreer software voor Leverancier Noord en kies bij *Soort software* Systeemsoftware → Het veld *Technologiecomponenten* verschijnt, *Referentiecomponenten* en *Bedrijfsobjecten* niet.
- Sanne: kies in plaats daarvan Applicatie → De velden *Referentiecomponenten* en *Bedrijfsobjecten* verschijnen.
- Sanne: vul in: *Productnaam* Subsidiesysteem, een *Omschrijving* en bij *Leverbaarheid* Leverbaar → Alles is ingevuld; *Contactpersonen aanbieder* mag leeg blijven.

</small>
</dd></dl>

#### C2 Software classificeren

De aanbod-beheerder kiest waarvoor de software geschikt is:

- bij een applicatie een of meer referentiecomponenten; minstens één is verplicht;
- bij systeemsoftware een of meer technologiecomponenten;
- de concepten komen uit de referentiearchitectuur van een sector; de catalogus ondersteunt er meer naast elkaar, en de GEMMA is de eerste *(automatisch)*;
- afnemers vinden de software met de filters van de referentiearchitectuur van hun eigen sector *(automatisch)*.

<dl><dd><small><em>Test</em>

- Sanne: ga verder zonder keuze bij *Referentiecomponenten* → Een foutmelding: kies er minstens één.
- Sanne: kies Subsidiecomponent en Baliecomponent → Beide staan bij *Referentiecomponenten*.
- Het kiezen van technologiecomponenten is nog niet te testen: in de GEMMA-release van 2026-10-02 zijn ze in ontwikkeling, en zulke concepten toont de catalogus niet.
- Testrapport: een tweede referentiearchitectuur naast de GEMMA, met eigen filters.

</small>
</dd></dl>

#### C3 Licentie kiezen

De aanbod-beheerder kiest één licentievorm, open source of gesloten:

- bij open source kiest hij ook de licentie uit de lijst; dat is verplicht;
- de lijst bevat minstens MIT, GPL, Apache, BSD en EUPL, zonder versienummer, met de meest voorkomende bovenaan;
- als hij wil, legt hij een link naar de licentievoorwaarden vast.

<dl><dd><small><em>Test</em>

- Sanne: kies bij *Licentievorm* Open source en ga verder zonder *Licentie* → Een foutmelding: kies een licentie.
- Sanne: open *Licentie* → Onder meer MIT, GPL, Apache, BSD en EUPL, zonder versienummer.
- Sanne: kies EUPL en vul bij *Licentievoorwaarden* `www.noord.example/licentie` in → Beide zijn ingevuld.

</small>
</dd></dl>

#### C4 Hostingopties kiezen

De aanbod-beheerder kiest alle manieren waarop hij de software levert:

- On-premises (self managed), IaaS, PaaS en SaaS, een of meer tegelijk;
- bij elke waarde staat welke lagen de aanbieder beheert en welke de afnemer.

<dl><dd><small><em>Test</em>

- Sanne: open *Hostingopties* → Vier waarden, elk met uitleg over wie wat beheert.
- Sanne: kies alleen SaaS → SaaS is gekozen.

</small>
</dd></dl>

#### C5 Versies bijhouden

De aanbod-beheerder houdt de versies van de software bij:

- software heeft minstens één versie; voert hij er geen op, dan maakt de catalogus er één, de actuele versie, met de ondersteuningsstatus Ondersteund;
- kan de afnemer de software zelf hosten (On-premises, IaaS of PaaS), dan voert hij zo veel versies op als hij wil, elk met een ondersteuningsstatus;
- is de software er alleen als SaaS, dan blijft het bij die ene versie.

Na het opslaan is de software publiek, en ziet iedereen deze gegevens.

<dl><dd><small><em>Test</em>

- Sanne: bekijk *Versies* terwijl alleen SaaS is gekozen → Eén versie, zonder mogelijkheid er een toe te voegen.
- Sanne: kies bij *Hostingopties* in plaats van SaaS On-premises (self managed) en PaaS → Je kunt versies toevoegen.
- Sanne: voeg de versies 1.0 en 2.0 toe, met *Ondersteuning van de versie* Ondersteund, en sla op → Subsidiesysteem staat bij *Applicaties en systeemsoftware* van Leverancier Noord, met beide versies.
- Bezoeker: zoek Subsidiesysteem → Gevonden, met Leverancier Noord, de EUPL en de hostingopties.
- Bezoeker: filter het aanbod op Subsidiecomponent → Subsidiesysteem.
- Ria: zoek een manier om software te registreren → Die is er niet.

</small>
</dd></dl>

### 2. Ondersteunde standaarden (aanbod-beheerder en iedereen; PvE 4)

Dekt: [Ondersteunde standaarden en testrapporten (4)](#4-ondersteunde-standaarden-en-testrapporten).

Bronnen: [#6](../../bronduidingen/issues/6.md) r3, r13; [#284](../../bronduidingen/issues/284.md) r5; [GEMMA-architectuurmodel, release 2026-10-02](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md).

#### C6 Ondersteunde standaardversies kiezen

De aanbod-beheerder kiest welke standaardversies de software ondersteunt:

- de keuzelijst toont de standaarden die in de GEMMA bij de gekozen referentiecomponenten horen, met per referentiecomponent of de standaard verplicht of aanbevolen is;
- de lijst verandert mee met de gekozen referentiecomponenten;
- hij kan ook een andere standaard uit de GEMMA kiezen;
- hij kiest altijd een versie, niet alleen een standaard; ook een versie met de beheerstatus Einde ondersteuning of Teruggetrokken;
- als aanvullende uitleg staat bij een standaard haar beheerder, hoe een aanbieder de ondersteuning aantoont, en een link naar beide.

<dl><dd><small><em>Test</em>

- Sanne: open bij Zaaksysteem de keuzelijst van *Ondersteunde standaarden* → Onder meer RGBZ (verplicht) en StUF ZKN (aanbevolen).
- Sanne: voeg bij *Referentiecomponenten* Subsidiecomponent toe, zonder op te slaan → Ook Catalogi API-standaard (verplicht); bij Zaak- en documentservices staat verplicht voor het Generiek zaakafhandelcomponent en aanbevolen voor het Subsidiecomponent.
- Sanne: haal Subsidiecomponent weer weg → Catalogi API-standaard staat niet meer in de lijst.
- Sanne: open de uitleg bij StUF ZKN → VNG Realisatie, een link naar de standaard en een link naar StUF Testplatform.
- Sanne: kies RGBZ 1.0 en StUF ZKN 2.01 en sla op → Beide staan erbij, naast StUF ZKN 3.10.

</small>
</dd></dl>

#### C7 Testrapport toevoegen

De aanbod-beheerder voegt bij een ondersteunde standaardversie een of meer testrapporten toe:

- als link of als bestand;
- de aanbieder is verantwoordelijk voor het rapport; niemand controleert het.

<dl><dd><small><em>Test</em>

- Sanne: voeg bij RGBZ 1.0 een testrapport toe, met *Link* `www.noord.example/rgbz` en *Datum van het document* vandaag → Het staat bij RGBZ 1.0.

</small>
</dd></dl>

#### C8 Ondersteunde standaarden bekijken

Iedereen ziet bij software de ondersteunde standaardversies, in drie groepen:

- *verplicht* en *aanbevolen*: de versies met de beheerstatus In ontwikkeling of In gebruik, van standaarden die bij haar referentiecomponenten horen; een standaard die bij één referentiecomponent verplicht is, staat onder *verplicht*;
- *overige standaardversies*: de versies met een andere beheerstatus en die van andere standaarden, elk met haar beheerstatus.

Verder:

- bij een standaardversie staan de testrapporten, met de datum en de aanbieder, en de uitleg over de standaard;
- voor de groep telt de beheerstatus van de versie, niet de status van de standaard *(automatisch)*;
- wijzigt een nieuwe GEMMA-release de beheerstatus, dan blijft de ondersteuning staan en verschuift de versie naar de juiste groep *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: open Zaaksysteem → Onder verplicht RGBZ 1.0, onder aanbevolen StUF ZKN 3.10, onder overige standaardversies StUF ZKN 2.01 met Teruggetrokken.
- Bezoeker: bekijk StUF ZKN 3.10 → Testrapport Zaaksysteem, van 2 maanden geleden, van Leverancier Noord.
- Testrapport: een gewijzigde beheerstatus in een nieuwe GEMMA-release, en een standaard met een andere status dan haar versie.

</small>
</dd></dl>

#### C9 Signaal over een standaardversie afhandelen

Gebruikt een afnemer bij een koppeling met de software een standaardversie die de aanbieder niet als ondersteund opgaf, of ondersteunt een aansluiting van de koppeling haar:

- dan krijgt de aanbod-beheerder een signaal in zijn werkvoorraad, met die standaardversie en zonder de naam van de afnemer;
- hij beslist zelf of hij haar als ondersteund opgeeft.

Neemt hij een registratie in beheer, dan ziet hij ook daar die standaardversies.

<dl><dd><small><em>Test</em>

- Pieter: kies bij je gebruik van koppeling 1 bij *Standaarden* StUF BG 3.10 en sla op → Zij staat bij het gebruik.
- Joost: open de werkvoorraad → Een signaal over StUF BG 3.10 bij Belastingsysteem; Gemeente Oost staat er niet bij.
- Sanne: open het signaal over StUF BG 3.10 bij Zaaksysteem en geef haar op als ondersteund → Bij Zaaksysteem staat zij onder overige standaardversies, met In gebruik.

</small>
</dd></dl>

### 3. Levering en ondersteuning beëindigen (aanbod-beheerder en gebruik-beheerder; PvE 2)

Dekt: [Software registreren en classificeren (2)](#2-software-registreren-en-classificeren).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

Of de software *leverbaar* is en of een versie *ondersteund* is, staat los van elkaar: wie niet meer levert, kan nog wel ondersteunen.

#### C10 Software niet meer leverbaar maken

De aanbod-beheerder levert de software niet meer aan nieuwe afnemers:

- hij vult een datum in, die verplicht is en in de toekomst mag liggen;
- vooraf ziet hij welke gebruiken en koppelingen naar de software verwijzen, en welke diensten *(wens: 16)*; bij een koppeling ziet hij niet wie haar gebruikt;
- het gebruik, de koppelingen, de diensten en de overeenkomsten blijven staan, en de gebruiksstatus verandert niet;
- elke versie houdt haar ondersteuningsstatus; bij de software staat die per versie, met de datum;
- hij kan de datum wijzigen of de software weer leverbaar maken; dan krijgen de afnemers opnieuw een signaal.

<dl><dd><small><em>Test</em>

- Joost: kies bij Belastingsysteem Niet meer leverbaar, zonder datum → Een foutmelding bij *Datum niet meer leverbaar*.
- Joost: vul een datum over een maand in → Een waarschuwing met het gebruik van Gemeente Oost en Samenwerking Ring, en koppelingen 1 en 2 zonder afnemers.
- Joost: bevestig → Bij Belastingsysteem Niet meer leverbaar, met de datum; versie 1.0 is nog Ondersteund.

</small>
</dd></dl>

#### C11 Ondersteuning van een versie beëindigen

De aanbod-beheerder geeft een versie einde ondersteuning:

- hij vult een datum in, die verplicht is en in de toekomst mag liggen;
- het gebruik blijft staan, en de gebruiksstatus verandert niet.

Is het de laatste ondersteunde versie, dan:

- vraagt de catalogus bij het opslaan of de software niet meer leverbaar is, als zij dat nog wel is; antwoordt hij nee, dan blijft zij leverbaar;
- trekt de catalogus op die datum de ondersteuningsniveaus in die zijn organisatie gaf voor koppelingen met de software, behalve Niet ondersteund; vooraf ziet hij welke;
- blijven de ondersteuningsniveaus van andere aanbieders staan, en ook hun diensten *(wens: 16)*.

<dl><dd><small><em>Test</em>

- Sanne: geef bij Subsidiesysteem versie 1.0 Einde ondersteuning, met bij *Datum einde ondersteuning* vandaag → Opgeslagen, zonder vraag.
- Sanne: geef ook versie 2.0 Einde ondersteuning → De vraag of Subsidiesysteem niet meer leverbaar is.
- Sanne: antwoord nee → *Leverbaarheid* blijft Leverbaar.
- Joost: geef bij Belastingsysteem versie 1.0 Einde ondersteuning, met de datum van vandaag → Een waarschuwing dat je ondersteuningsniveaus voor koppelingen 1 en 2 vervallen.
- Joost: bevestig → Versie 1.0 heeft Einde ondersteuning.
- Bezoeker: open koppeling 1 → Leverancier Noord heeft Onderdeel van het product, Leverancier Zuid geen uitspraak.
- Testrapport: bij een datum in de toekomst vervallen de ondersteuningsniveaus pas op die datum.

</small>
</dd></dl>

#### C12 Signaal over levering of ondersteuning bekijken

Wie door het einde van levering of ondersteuning wordt geraakt, krijgt meteen een signaal in zijn werkvoorraad, ook bij een datum in de toekomst:

- bij software die niet meer leverbaar is: de gebruik-beheerders van alle afnemers, met de aanbieder, de datum, dat zij de software kunnen blijven gebruiken, en of hun versie nog wordt ondersteund;
- bij een versie met einde ondersteuning: de gebruik-beheerders van de afnemers die deze versie bij hun gebruik vastlegden, met de versie en de datum;
- is het de laatste ondersteunde versie: alle afnemers van de software, en die van de koppelingen waarvan het ondersteuningsniveau vervalt;
- bij niet meer leverbaar en bij de laatste ondersteunde versie ook de andere aanbieders die een koppeling met de software ondersteunen of er een dienst voor bieden *(dienst: wens: 16)*; zij beslissen zelf wat zij doen.

In het applicatieoverzicht van de afnemer staat bij het gebruik of de software leverbaar is en of de gebruikte versie wordt ondersteund. Heeft het gebruik geen versie, dan staat erbij dat de afnemer geen signalen over de ondersteuning van haar versie krijgt.

<dl><dd><small><em>Test</em>

- Pieter: open de werkvoorraad → Signalen dat Belastingsysteem over een maand niet meer leverbaar is en dat versie 1.0 vanaf vandaag niet meer wordt ondersteund.
- Pieter: open het applicatieoverzicht van Gemeente Oost → Bij Belastingsysteem Niet meer leverbaar en Einde ondersteuning; *Status van het gebruik* is nog Gepland.
- Sanne: open de werkvoorraad → Een signaal over Belastingsysteem, bij koppelingen 1 en 2; je eigen ondersteuningsniveaus zijn niet veranderd.
- Wim: kies Samenwerking Ring en haal bij het gebruik van Belastingsysteem versie 1.0 weg bij *Versies in gebruik* → Bij het gebruik staat dat je geen signalen over de ondersteuning van je versie krijgt.

</small>
</dd></dl>

#### C13 Software verwijderen

De aanbod-beheerder verwijdert software waar niets naar verwijst, bijvoorbeeld omdat zij per vergissing is geregistreerd:

- verwijst er een gebruik of koppeling naar, of een dienst *(wens: 16)*, dan kan hij haar niet verwijderen, alleen niet meer leverbaar maken;
- de catalogus toont dan wat ernaar verwijst; bij een koppeling niet wie haar gebruikt.

<dl><dd><small><em>Test</em>

- Joost: verwijder Belastingsysteem → Dat kan niet; je ziet de gebruiken en koppelingen die ernaar verwijzen.
- Sanne: verwijder Subsidiesysteem en bevestig → Het staat niet meer bij Leverancier Noord.

</small>
</dd></dl>

### 4. Aanbod filteren (iedereen; PvE 2, 5, 7)

Dekt: [Software registreren en classificeren (2)](#2-software-registreren-en-classificeren), [Licentievorm (5)](#5-licentievorm), [On-premise of cloud (7)](#7-on-premise-of-cloud).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C14 Filteren op leverbaarheid, licentie en hosting

Iedereen filtert het aanbod op:

- leverbaarheid: bij het zoeken in het aanbod, en in het eigen portfolio van een aanbieder *(wens: 19)*, staat dit filter standaard op leverbaar; software valt pas weg als de datum voorbij is, en het overzicht noemt hoeveel er daardoor niet is getoond en toont die met één handeling;
- licentie: open source of gesloten, en de naam van de licentie;
- hosting: on-premise of cloud, en onder cloud IaaS, PaaS en SaaS.

<dl><dd><small><em>Test</em>

- Bezoeker: zoek Archiefpakket → Niet in het resultaat, met de melding dat 1 applicatie niet is getoond.
- Bezoeker: toon wat niet is getoond → Archiefpakket, met Niet meer leverbaar.
- Bezoeker: zoek Belastingsysteem → Gevonden: de datum is nog niet voorbij.
- Bezoeker: filter op de licentie EUPL → Servicebus, niet Zaaksysteem.
- Bezoeker: filter op cloud en daarna op SaaS → Beide keren Zaaksysteem, niet Servicebus.
- Sanne: open het portfolio van Leverancier Noord → Zaaksysteem; Archiefpakket is niet getoond.

</small>
</dd></dl>

### 5. Ontbrekende applicaties opvoeren (gebruik-beheerder en functioneel beheerder; PvE 10)

Dekt: [Ontbrekende applicaties opvoeren namens een aanbieder (10)](#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder).

Bronnen: [#12](../../bronduidingen/issues/12.md) r8.

#### C15 Ontbrekende applicatie registreren

Een gebruik-beheerder registreert een applicatie die ontbreekt, namens haar aanbieder:

- hij zoekt eerst de applicatie; pas als hij haar niet vindt, registreert hij haar;
- hij kiest de aanbieder door te typen, of registreert eerst de ontbrekende aanbieder;
- hij vult de productnaam en de versie in als vrije tekst, en kiest de referentiecomponenten en de ondersteunde standaardversies;
- andere verplichte gegevens, zoals de omschrijving en de licentievorm, mag hij openlaten; de applicatie is dan onvolledig, tot de aanbieder haar in beheer neemt;
- het formulier vraagt geen contactpersoon.

De applicatie heeft daarna de vermelding *Gegevens bijgehouden door derde*, die altijd te zien is:

- hij en andere gemeenten en samenwerkingen kunnen haar opnemen in hun applicatieoverzicht, ook als de aanbieder nooit deelneemt;
- alleen de organisatie die haar registreerde en de functioneel beheerder wijzigen haar, tot de aanbieder haar in beheer neemt of weigert;
- welke organisatie haar registreerde, blijft vastgelegd.

Een aanbod-beheerder kan dat ook, maar alleen voor een applicatie waarmee hij een koppeling registreert.

<dl><dd><small><em>Test</em>

- Pieter: zoek Baliesysteem → Niet gevonden; je kunt haar registreren.
- Pieter: typ Zuid bij *Aanbieder* → Leverancier Zuid.
- Pieter: registreer Baliesysteem voor Leverancier Zuid, met versie 1.0 en Baliecomponent, zonder *Omschrijving* en *Licentievorm* → Opgeslagen, met *Gegevens bijgehouden door* Derde; er was geen veld voor een contactpersoon.
- Wim: kies Gemeente West en voeg Baliesysteem toe aan het applicatieoverzicht → Het staat erin, met *Gegevens bijgehouden door* Derde.
- Wim: wijzig de *Omschrijving* van Baliesysteem → Dat kan niet.
- Wim: registreer voor Leverancier Noord Zaaksysteem Online, met Generiek zaakafhandelcomponent, en voeg het toe aan het applicatieoverzicht met *Status van het gebruik* In gebruik → Gemeente West gebruikt Zaaksysteem en Zaaksysteem Online.
- Sanne: registreer een koppeling van Zaaksysteem met een applicatie die je niet vindt → Je kunt die applicatie registreren namens een andere aanbieder; annuleer.

</small>
</dd></dl>

#### C16 Ontbrekende aanbieder uitnodigen

De gemeente of samenwerking die een ontbrekende aanbieder registreerde, nodigt haar uit om deel te nemen:

- met een formulier in de catalogus, dat een standaardtekst verstuurt met een link naar het aanmeldformulier;
- de functioneel beheerder ziet de uitnodiging in zijn overzicht van verstuurde uitnodigingen.

<dl><dd><small><em>Test</em>

- Pieter: nodig Leverancier Ver uit → Een formulier met een standaardtekst en de link naar het aanmeldformulier; na het versturen een bevestiging.
- Fatima: open de verstuurde uitnodigingen → Leverancier Ver, met de datum van vandaag, zonder reactie.

</small>
</dd></dl>

#### C17 Aanbieder opvolgen die zich niet aanmeldt

Heeft een ontbrekende aanbieder zich vier weken na haar registratie niet aangemeld, ook als er geen uitnodiging is verstuurd:

- dan krijgt de functioneel beheerder een signaal in zijn werkvoorraad, en neemt VNG het contact over;
- de functioneel beheerder kan de termijn van vier weken aanpassen.

<dl><dd><small><em>Test</em>

- Fatima: wijzig de termijn in zes weken → Opgeslagen.
- Testrapport: na de termijn een signaal, met en zonder uitnodiging.

</small>
</dd></dl>

### 6. Registraties in beheer nemen (aanbod-beheerder; PvE 6, 8)

Dekt: [Registraties van derden in beheer nemen (6)](#6-registraties-van-derden-in-beheer-nemen), [Afnemers van een applicatie registreren (8)](#8-afnemers-van-een-applicatie-registreren).

Bronnen: [#8](../../bronduidingen/issues/8.md) r14; [#12](../../bronduidingen/issues/12.md) r8; [#54](../../bronduidingen/issues/54.md) r6.

#### C18 Signalen en voorstellen overzien

De aanbod-beheerder krijgt een signaal in zijn werkvoorraad van elke applicatie, en elke dienst *(wens: 16)*, die een derde voor zijn organisatie registreerde:

- een nieuwe aanbieder krijgt die signalen zodra zij is geactiveerd;
- hij ziet niet welke organisatie de registratie maakte;
- één overzicht toont de signalen en de gebruiken die hij zelf voorstelde, open en geaccepteerd.

<dl><dd><small><em>Test</em>

- Joost: open de werkvoorraad → Een signaal over Baliesysteem; Gemeente Oost staat er niet bij.
- Sanne: open het overzicht van signalen en voorstellen → Open: Zaaksysteem Online.
- Testrapport: na de activering van een aanbieder een signaal per applicatie die derden voor haar registreerden.

</small>
</dd></dl>

#### C19 Registratie in beheer nemen

De aanbod-beheerder neemt een registratie van zijn organisatie in beheer die een derde of VNG bijhoudt:

- eerst vult hij de verplichte gegevens in die ontbreken;
- de vermelding *Gegevens bijgehouden door* vervalt, en de registratie is publiek;
- vanaf dan wijzigt zijn organisatie haar, en de derde niet meer;
- het gebruik van afnemers blijft staan;
- welke organisatie haar registreerde, blijft vastgelegd *(automatisch)*.

<dl><dd><small><em>Test</em>

- Joost: neem Baliesysteem in beheer → Je moet eerst onder meer *Omschrijving*, *Hostingopties* en *Licentievorm* invullen.
- Joost: vul ze in, met On-premises (self managed) en PaaS, en bevestig → Baliesysteem staat bij Leverancier Zuid, zonder de vermelding Derde.
- Bezoeker: zoek Baliesysteem → Gevonden.
- Pieter: wijzig Baliesysteem → Dat kan niet meer.
- Wim: open het applicatieoverzicht van Gemeente West → Baliesysteem staat er nog.

</small>
</dd></dl>

#### C20 Registratie weigeren

De aanbod-beheerder weigert een registratie in beheer te nemen:

- met een reden, die verplicht is;
- VNG houdt haar dan bij, met de vermelding *Gegevens bijgehouden door VNG*, en de derde kan haar niet meer wijzigen;
- de functioneel beheerder handelt haar af;
- later kan de aanbod-beheerder haar alsnog in beheer nemen.

<dl><dd><small><em>Test</em>

- Sanne: weiger Zaaksysteem Online zonder reden → Dat kan niet: de reden is verplicht.
- Sanne: vul in dat het hetzelfde is als Zaaksysteem en bevestig → Het signaal is weg.
- Wim: open Zaaksysteem Online → *Gegevens bijgehouden door* VNG; je kunt het niet wijzigen.

</small>
</dd></dl>

### 7. Registraties van derden beheren (functioneel beheerder; PvE 9)

Dekt: [Overzicht van door derden geregistreerde applicaties en aanbieders (9)](#9-overzicht-van-door-derden-geregistreerde-applicaties-en-aanbieders).

Bronnen: [#12](../../bronduidingen/issues/12.md) r8.

#### C21 Registraties van derden overzien

De functioneel beheerder heeft een overzicht van alle applicaties en aanbieders die een derde bijhoudt, en alle diensten *(wens: 16)*:

- ook wat een aanbieder weigerde in beheer te nemen, met de reden;
- hij kan ze wijzigen.

Gebruikers van gemeenten, samenwerkingen en VNG kunnen het aanbod filteren op de organisatie die het registreerde; een bezoeker en een aanbieder hebben dat filter niet.

<dl><dd><small><em>Test</em>

- Fatima: open het overzicht → Leverancier Ver, Burgerloket en Afsprakenmodule, en Zaaksysteem Online met de reden van Leverancier Noord; Baliesysteem staat er niet in.
- Fatima: wijzig de *Omschrijving* van Afsprakenmodule → Opgeslagen.
- Ria: filter het aanbod bij *Geregistreerd door* op Gemeente Oost → Burgerloket, Afsprakenmodule en Baliesysteem.
- Joost: zoek het filter *Geregistreerd door* → Het is er niet.

</small>
</dd></dl>

#### C22 Applicaties samenvoegen

De functioneel beheerder voegt een applicatie samen met een andere:

- een applicatie die een derde of VNG bijhoudt, met een andere zulke applicatie of met een applicatie van de aanbieder;
- twee applicaties van dezelfde aanbieder alleen op verzoek van die aanbieder; een aanbod-beheerder kan zelf niet samenvoegen, omdat hij dan het gebruik van afnemers zou verplaatsen;
- hij kiest welke applicatie blijft, en welke gegevens en versies;
- gebruikt een afnemer beide applicaties, dan kiest hij per gegeven welk van de twee blijft;
- vooraf noemt een waarschuwing hoeveel gebruiken en koppelingen overgaan, en hoeveel diensten *(wens: 16)*.

<dl><dd><small><em>Test</em>

- Sanne: zoek bij Archiefpakket een manier om het samen te voegen → Die is er niet.
- Fatima: voeg Zaaksysteem Online samen met Zaaksysteem, en laat Zaaksysteem met zijn gegevens en versies blijven → De catalogus vraagt welke gegevens van het gebruik van Gemeente West blijven.
- Fatima: kies *Versies in gebruik* 1.0 van Zaaksysteem → Een waarschuwing: 1 gebruik, geen koppelingen en geen diensten.
- Fatima: bevestig → Zaaksysteem Online staat niet meer in het overzicht.

</small>
</dd></dl>

#### C23 Samengevoegde applicatie bekijken

Na het samenvoegen:

- horen het gebruik, de koppelingen, de contactpersonen en de diensten *(wens: 16)* van beide bij de applicatie die blijft;
- heeft een afnemer die beide gebruikte, één gebruik, met de interne notities, de risico's, de maatregelen en de documenten van beide;
- heeft een gebruik van een versie die niet bleef, geen versie meer;
- zijn twee koppelingen met dezelfde kanten, richting en intermediair één koppeling, met de gebruiken en ondersteuningsniveaus van beide;
- krijgen de betrokken afnemers een melding;
- opent de link van de vervallen applicatie de applicatie die blijft, en verwijst haar ID daarnaar *(ID: automatisch)*.

<dl><dd><small><em>Test</em>

- Wim: open de werkvoorraad → Een melding dat Zaaksysteem Online is samengevoegd met Zaaksysteem.
- Wim: open het applicatieoverzicht van Gemeente West → Zaaksysteem één keer, met In gebruik en versie 1.0.
- Wim: open de link naar Zaaksysteem Online die je vóór het samenvoegen bewaarde → Zaaksysteem opent.
- Testrapport: twee gelijke koppelingen worden er één; een gebruik van een vervallen versie heeft geen versie; het ID van de vervallen applicatie verwijst naar Zaaksysteem.

</small>
</dd></dl>

### 8. Gebruik voorstellen en bevestigen (aanbod-beheerder en gebruik-beheerder; PvE 8)

Dekt: [Afnemers van een applicatie registreren (8)](#8-afnemers-van-een-applicatie-registreren).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C24 Gebruik voorstellen

De aanbod-beheerder stelt voor dat een afnemer software van zijn organisatie gebruikt, of een koppeling waarvan zijn organisatie de applicatie links, de applicatie rechts of de intermediair aanbiedt:

- hij kiest alleen de afnemer; de gegevens van het gebruik vult de afnemer in;
- het gebruik krijgt de bevestigingsstatus Voorgesteld, en staat in het applicatieoverzicht van de afnemer en in de werkvoorraad van haar gebruik-beheerders, zonder e-mail.

Voorstellen kan niet:

- voor software die niet meer leverbaar is, vanaf die datum;
- als de afnemer de software of koppeling al gebruikt, als er al een voorstel openstaat, ook van een andere aanbieder, of als de afnemer een eerder voorstel van hem afwees.

Bij een koppeling zegt de melding alleen dat het voorstel niet kan, niet waarom: een aanbieder ziet niet wie een koppeling gebruikt.

<dl><dd><small><em>Test</em>

- Sanne: stel het gebruik van Archiefpakket voor aan Gemeente Oost → Dat kan niet: Archiefpakket is niet meer leverbaar.
- Daan: stel het gebruik van Servicebus voor aan Gemeente Oost → *Bevestiging* Voorgesteld.
- Daan: stel het gebruik van koppeling 2 voor aan Gemeente Oost → *Bevestiging* Voorgesteld.
- Joost: stel het gebruik van koppeling 2 voor aan Gemeente Oost → Dat kan niet, zonder reden.
- Joost: stel het gebruik van koppeling 1 voor aan Gemeente Oost → Dezelfde melding.

</small>
</dd></dl>

#### C25 Voorgesteld gebruik bevestigen of afwijzen

De gebruik-beheerder van de afnemer bevestigt een voorgesteld gebruik of wijst het af:

- bevestigt hij, dan zijn de software en de aanbieder, of de koppeling, al ingevuld, en vult hij de overige gegevens van het gebruik in;
- pas na de bevestiging telt het gebruik mee als afnemer van de software;
- bij een koppeling waarschuwt de catalogus hem eerst dat de aanbieder daarna ziet dat zijn organisatie ook de andere applicatie en de intermediair gebruikt;
- wijst hij af, dan kan de aanbieder het niet opnieuw voorstellen; de afnemer kan het gebruik later zelf registreren;
- een samenwerking kan ook voor haar deelnemers bevestigen of afwijzen;
- de aanbod-beheerder ziet of zijn voorstel is bevestigd, ook bij een koppeling.

<dl><dd><small><em>Test</em>

- Daan: open Servicebus → 0 afnemers.
- Pieter: open de werkvoorraad → Voorstellen voor Servicebus en koppeling 2, van Gemeente Dal.
- Pieter: bevestig Servicebus → *Applicatie of systeemsoftware* en *Aanbieder* zijn ingevuld; je vult *Status van het gebruik* en *Gebruikt voor* in.
- Pieter: kies In gebruik en Gemeentelijke servicebuscomponent en sla op → Servicebus staat in het applicatieoverzicht van Gemeente Oost.
- Pieter: bevestig koppeling 2 → Eerst een waarschuwing dat Gemeente Dal ziet dat je Zaaksysteem en Belastingsysteem gebruikt; annuleer.
- Pieter: wijs koppeling 2 af → Zij staat niet meer in je werkvoorraad.
- Daan: open het overzicht van signalen en voorstellen → Geaccepteerd: Servicebus bij Gemeente Oost; bij Servicebus staat 1 afnemer.
- Daan: stel koppeling 2 opnieuw voor aan Gemeente Oost → Dat kan niet.
- Testrapport: een samenwerking bevestigt een voorgesteld gebruik voor een deelnemer.

</small>
</dd></dl>

### 9. Vastleggen waar software draait (aanbod-beheerder en gebruik-beheerder; PvE 14 (wens), 15 (wens))

Dekt: [Cloudprovider, hostinglocatie en jurisdictie (14, wens)](#14-cloudprovider-hostinglocatie-en-jurisdictie), [Waar een gebruikte applicatie draait (15, wens)](#15-waar-een-gebruikte-applicatie-draait).

Bronnen: [#38](../../bronduidingen/issues/38.md) r13.

Een *hostingdienst* is een dienst waarop software draait, zoals Azure; de *cloudprovider* is de aanbieder ervan.

#### C26 Hostingdiensten van software kiezen (wens)

De aanbod-beheerder legt bij software die hij als SaaS levert vast waar zij draait:

- hij kiest minstens één hostingdienst, van de eigen of een andere organisatie; zonder kan hij de software niet opslaan;
- per hostingdienst kiest hij een of meer hostinglocaties en jurisdicties, uit die de hostingdienst beschikbaar heeft;
- is de software er niet als SaaS, dan vraagt het formulier geen hostingdienst: de afnemer legt die vast bij haar gebruik;
- iedereen ziet bij de software de hostingdiensten, met cloudprovider, hostinglocatie en jurisdictie.

<dl><dd><small><em>Test</em>

- Joost: kies bij Baliesysteem bij *Hostingopties* ook SaaS en sla op → Een foutmelding: kies een hostingdienst.
- Joost: kies bij *Hostingdiensten* Hosting Noord → Bij *Hostinglocatie* is alleen Nederland te kiezen, bij *Jurisdictie* alleen Nederlands recht.
- Joost: kies beide en sla op → Opgeslagen.
- Bezoeker: open Baliesysteem → Hosting Noord van Leverancier Noord, met Nederland en Nederlands recht.

</small>
</dd></dl>

#### C27 Vastleggen waar een gebruik draait (wens)

De gebruik-beheerder legt bij zijn gebruik van software vast waar zij voor zijn organisatie draait:

- hij kiest één hostingoptie, uit die de aanbieder voor de software opgaf;
- bij SaaS kiest hij een hostingdienst waarop de software draait, met de hostinglocaties en jurisdicties waarmee de aanbieder haar daar levert; is er één hostingdienst, dan vult de catalogus haar in;
- bij IaaS of PaaS kiest hij een hostingdienst uit de catalogus, met haar hostinglocaties en jurisdicties;
- bij On-premises kiest hij geen hostingdienst.

Bij IaaS, PaaS en SaaS kan hij zonder hostingdienst niet opslaan.

<dl><dd><small><em>Test</em>

- Wim: open het gebruik van Baliesysteem door Gemeente West en open *Hostingoptie* → On-premises (self managed), PaaS en SaaS.
- Wim: kies On-premises (self managed) → Er is geen veld *Hostingdienst*.
- Wim: kies PaaS en sla op zonder *Hostingdienst* → Een foutmelding: kies een hostingdienst.
- Wim: kies SaaS → Hosting Noord, Nederland en Nederlands recht zijn ingevuld.
- Wim: sla op → Bij het gebruik staat Hosting Noord.

</small>
</dd></dl>

### 10. Diensten (aanbod-beheerder, gebruik-beheerder en iedereen; PvE 16 (wens), 17 (wens))

Dekt: [Diensten bij een applicatie (16, wens)](#16-diensten-bij-een-applicatie), [Afgenomen diensten registreren (17, wens)](#17-afgenomen-diensten-registreren).

Bronnen: [#36](../../bronduidingen/issues/36.md) r3, r8.

#### C28 Dienst registreren (wens)

De aanbod-beheerder registreert een dienst van de eigen organisatie:

- hij kiest de soort dienst uit één keuzelijst, met de diensttypen en Hostingdienst; de API geeft soort en diensttype apart *(automatisch)*;
- hij vult een dienstnaam en omschrijving in;
- hij kiest minstens één applicatie, systeemsoftware of koppeling waarvoor hij de dienst aanbiedt, ook bij advies; die mag van een andere aanbieder zijn, en bij een koppeling hoeft zijn organisatie niet betrokken te zijn;
- bij een hostingdienst kiest hij in plaats daarvan de beschikbare hostinglocaties en jurisdicties *(wens: 14)*; welke software erop draait, leggen de aanbieders en afnemers van die software vast;
- als hij wil, kiest hij contactpersonen uit de accounts van de eigen organisatie, en de diensten waarvan zijn dienst gebruikmaakt, ook van een andere aanbieder;
- er is geen veld voor een prijs.

Verwijst er een gebruik, software of andere dienst naar de dienst, dan kan hij haar niet verwijderen, alleen niet meer leverbaar maken.

<dl><dd><small><em>Test</em>

- Daan: registreer een dienst voor Gemeente Dal en open *Soort dienst* → Eén lijst, met onder meer Hostingdienst, Advies en Opleidingen.
- Daan: kies Hostingdienst → De velden *Hostinglocatie* en *Jurisdictie* verschijnen; *Aangeboden voor* is er niet.
- Daan: kies Advies, vul *Dienstnaam* Zaakadvies Dal en een *Omschrijving* in en sla op → Een foutmelding bij *Aangeboden voor*; nergens een veld voor een prijs.
- Daan: kies Zaaksysteem en koppeling 1, en bij *Onderliggende diensten* Implementatie Zuid, en sla op → Zaakadvies Dal staat bij *Diensten* van Gemeente Dal.
- Joost: verwijder Implementatie Zuid → Dat kan niet: Zaakadvies Dal maakt er gebruik van.

</small>
</dd></dl>

#### C29 Diensten bij software of een koppeling bekijken (wens)

Iedereen ziet bij software en bij een koppeling de beschikbare diensten:

- per dienst de soort, de dienstnaam en de dienstverlener;
- bij een dienst ook de diensten waarvan zij gebruikmaakt.

<dl><dd><small><em>Test</em>

- Bezoeker: open Zaaksysteem → Bij *Diensten* Implementatie Zuid van Leverancier Zuid en Zaakadvies Dal van Gemeente Dal.
- Bezoeker: open koppeling 1 → Bij *Diensten* Zaakadvies Dal.
- Bezoeker: open Zaakadvies Dal → Bij *Onderliggende diensten* Implementatie Zuid.

</small>
</dd></dl>

#### C30 Ontbrekende dienst registreren (wens)

Een gebruik-beheerder, of een aanbod-beheerder van een andere organisatie, registreert een dienst die ontbreekt, namens haar aanbieder:

- dat gaat zoals bij Ontbrekende applicatie registreren ([C15](#c15-ontbrekende-applicatie-registreren)): de aanbieder kiezen of eerst registreren, en de vermelding *Gegevens bijgehouden door derde*;
- ook een hostingdienst waarop software of een gebruik draait *(wens: 14, 15)*;
- de aanbieder krijgt een signaal, en neemt de dienst in beheer of weigert dat, zoals in cluster 6.

<dl><dd><small><em>Test</em>

- Pieter: registreer voor Leverancier Noord de dienst Beheer Noord, met Applicatiebeheer, voor Zaaksysteem → *Gegevens bijgehouden door* Derde.
- Sanne: open het signaal over Beheer Noord en neem de dienst in beheer → Zij staat bij *Diensten* van Leverancier Noord, zonder de vermelding Derde.

</small>
</dd></dl>

#### C31 Dienstverlener uitnodigen voor een koppeling (wens)

Een gebruik-beheerder nodigt een aanbieder uit om een dienst te registreren voor een koppeling die zijn organisatie gebruikt:

- vóór het versturen ziet hij wat de dienstverlener te zien krijgt;
- de aanbod-beheerders van de dienstverlener krijgen de uitnodiging in hun werkvoorraad;
- de dienstverlener ziet dan de koppeling, met de applicaties aan beide kanten, ook als zij alleen in gebruik is, en verder niets van het applicatielandschap van de afnemer.

<dl><dd><small><em>Test</em>

- Joost: zoek koppeling 3 → Niet gevonden.
- Pieter: nodig Leverancier Zuid uit voor koppeling 3 → Vóór het versturen zie je dat Zuid de koppeling ziet, met Zaaksysteem en LV-BAG, en niets anders van Gemeente Oost.
- Pieter: verstuur de uitnodiging → Een bevestiging.
- Joost: open de uitnodiging in de werkvoorraad → Koppeling 3, met Zaaksysteem en LV-BAG.
- Joost: voeg koppeling 3 toe bij *Aangeboden voor* van Implementatie Zuid → Bij koppeling 3 staat Implementatie Zuid.

</small>
</dd></dl>

#### C32 Afgenomen dienst registreren (wens)

De gebruik-beheerder registreert welke diensten zijn organisatie afneemt:

- een afgenomen dienst is een eigen gebruik, met een eigen gebruiksstatus en overeenkomst;
- hij kiest minstens één gebruik van software of een koppeling uit het eigen applicatieoverzicht waarvoor hij de dienst afneemt, ook bij advies;
- hij kan beginnen bij de dienst en bij het gebruik van de software of koppeling; beide tonen de relatie;
- een hostingdienst kiest hij hier niet: die staat bij Vastleggen waar een gebruik draait ([C27](#c27-vastleggen-waar-een-gebruik-draait-wens));
- andere gemeenten en samenwerkingen zien welke diensten hij afneemt.

<dl><dd><small><em>Test</em>

- Pieter: open het gebruik van Zaaksysteem en zoek bij *Afgenomen diensten* Hosting Noord → Zij is niet te kiezen.
- Pieter: voeg Implementatie Zuid toe, met *Status van het gebruik* In gebruik → Zij staat bij *Afgenomen diensten*.
- Pieter: open het gebruik van Implementatie Zuid → Bij *Afgenomen voor* Zaaksysteem.
- Pieter: haal Zaaksysteem daar weg en sla op → Een foutmelding: kies minstens één applicatie of koppeling.
- Wim: open het applicatieoverzicht van Gemeente Oost → Implementatie Zuid, bij Zaaksysteem.

</small>
</dd></dl>

#### C33 Dienst niet meer leverbaar maken (wens)

De aanbod-beheerder levert de dienst niet meer aan nieuwe afnemers, zoals bij software:

- een nieuwe dienst is leverbaar; maakt hij haar niet meer leverbaar, dan vult hij een datum in, die verplicht is en in de toekomst mag liggen;
- vooraf ziet hij welke gebruiken en diensten naar de dienst verwijzen, en bij een hostingdienst ook welke software erop draait *(wens: 14, 15)*;
- het gebruik en de overeenkomsten blijven staan, en de gebruiksstatus verandert niet;
- de gebruik-beheerders van de afnemers, ook die met een gebruik dat op de hostingdienst draait *(wens: 15)*, krijgen meteen een signaal in hun werkvoorraad, met de dienstverlener en de datum; ook de aanbieders van een dienst die er gebruik van maakt, en van software die erop draait *(software: wens: 14)*;
- in het applicatieoverzicht van de afnemer staat bij het gebruik dat de dienst niet meer leverbaar is;
- na de datum is de dienst standaard niet te zien bij het zoeken en bij software of een koppeling; er staat hoeveel er niet zijn getoond, en die zijn met één handeling te zien;
- een afnemer kan haar daarna nog als afgenomen dienst registreren, na een waarschuwing;
- hij kan de datum wijzigen of de dienst weer leverbaar maken; dan krijgen dezelfde ontvangers opnieuw een signaal.

<dl><dd><small><em>Test</em>

- Joost: kies bij Implementatie Zuid Niet meer leverbaar, zonder datum → Een foutmelding bij *Datum niet meer leverbaar*.
- Joost: vul de datum van vandaag in → Een waarschuwing met het gebruik van Gemeente Oost en met Zaakadvies Dal.
- Joost: bevestig → Bij Implementatie Zuid Niet meer leverbaar, met de datum.
- Pieter: open de werkvoorraad → Een signaal dat Leverancier Zuid Implementatie Zuid vanaf vandaag niet meer levert.
- Pieter: open het applicatieoverzicht van Gemeente Oost → Implementatie Zuid staat er nog, met Niet meer leverbaar; *Status van het gebruik* is In gebruik.
- Daan: open de werkvoorraad → Een signaal over Implementatie Zuid, bij Zaakadvies Dal.
- Bezoeker: open Zaaksysteem → Bij *Diensten* staat Implementatie Zuid niet, met de melding dat 1 dienst niet is getoond.
- Sanne: maak Hosting Noord niet meer leverbaar over een maand → Een waarschuwing met onder meer Zaaksysteem en Baliesysteem.
- Sanne: bevestig → Bij Hosting Noord Niet meer leverbaar, met de datum.
- Joost: open de werkvoorraad → Een signaal over Hosting Noord, bij Baliesysteem.

</small>
</dd></dl>
