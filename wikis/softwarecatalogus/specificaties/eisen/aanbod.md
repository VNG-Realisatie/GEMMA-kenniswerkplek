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
| Omschrijving | Een aanbod-beheerder van een aanbieder, van elke soort organisatie, registreert software eenmalig, met de aanbieder als eigenaar, en classificeert haar door haar te koppelen aan referentieconcepten uit de referentiearchitectuur van een sector: een applicatie aan referentiecomponenten, systeemsoftware aan technologiecomponenten; voor gemeenten komen die uit de GEMMA. Een applicatie kan aan meerdere referentiecomponenten worden gekoppeld. De catalogus ondersteunt de referentiearchitecturen van meerdere sectoren; de GEMMA is de eerste. Een applicatie heeft minimaal één versie; meerdere versies heeft zij alleen als de afnemer haar zelf kan hosten. De aanbieder houdt twee dingen bij: of de applicatie nog leverbaar is, en per versie of hij haar ondersteunt. Is een applicatie niet meer leverbaar, dan blijft zij in de catalogus en kunnen bestaande afnemers haar blijven gebruiken; verwijderen kan alleen als er geen gebruik, koppeling of dienst naar verwijst. De standaarden, de licentie, de hosting en de contactpersoon staan bij [3](#3-contactpersoon-per-applicatie), [4](#4-ondersteunde-standaarden-en-testrapporten), [5](#5-licentievorm), [7](#7-on-premise-of-cloud) en [14](#14-cloudprovider-hostinglocatie-en-jurisdictie). |
| Informatiemodel | Softwareproduct met Leverbaarheid, in de soorten Applicatie en Systeemsoftware (*soort softwareproduct*), met Softwareversie met Ondersteuningsstatus; Aanbieder *is eigenaar van* Softwareproduct ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)); Referentieconcept uit een referentiearchitectuur bij een Sector, met Referentiecomponent (Applicatie *is geschikt voor*) en Technologiecomponent (Systeemsoftware *is geschikt voor*) ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#4](../../bronduidingen/issues/4.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- **O1** Een aanbod-beheerder kan de applicaties van zijn organisatie registreren en classificeren op basis van de referentiearchitecturen van de voor hem relevante sector(en) ([PvE 2](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Een applicatie wordt eenmalig geregistreerd en is daarna vindbaar voor afnemers uit meerdere sectoren, met hun eigen filteringangen ([PvE 2](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O3** Classificeren is de applicatie koppelen aan referentiecomponenten uit het GEMMA-model, met hun unieke ID's; een applicatie kan aan meerdere referentiecomponenten worden gekoppeld ([#4](../../bronduidingen/issues/4.md) r5). Hij kiest ze zoals [Referentiearchitectuur 75](referentiearchitectuur.md#75-uitleg-bij-gemma-concepten) beschrijft.
- **O4** Een applicatie wordt gekoppeld aan referentiecomponenten, systeemsoftware aan technologiecomponenten; elk referentieconcept komt uit een referentiearchitectuur bij een sector ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)).
- **O5** De catalogus ondersteunt de referentiearchitecturen van meerdere sectoren; de GEMMA is de eerste.
- **O6** Wat een softwareproduct is en heeft, staat in het GIV-Gemeenten: een applicatie of systeemsoftware, met de aanbieder als eigenaar, minstens één versie (standaard de actuele versie) en eventueel een logo ([Softwareproduct](../informatiemodel%20en%20begrippen/giv-gemeenten.md#softwareproduct), [Softwareversie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#softwareversie)); de catalogus dwingt het af bij het registreren en wijzigen, en via de API ([API 106](api.md#106-aanbod-registreren-via-een-besloten-api)).
- **O7** Kan de afnemer de applicatie zelf hosten, dan kan de aanbod-beheerder meerdere versies met elk een ondersteuningsstatus opvoeren, eventueel naast de actuele versie; anders heeft de applicatie één versie, de actuele, met de ondersteuningsstatus ondersteund ([#4](../../bronduidingen/issues/4.md) r10).
- **O8** De afnemer kan een applicatie zelf hosten als zij wordt geleverd als On-premises/self managed, IaaS of PaaS ([7](#7-on-premise-of-cloud)).
- **O9** De aanbod-beheerder houdt twee statussen bij, die los van elkaar staan: bij de applicatie of zij *leverbaar* of *niet meer leverbaar* is, en bij elke versie of zij *ondersteund* is of *einde ondersteuning* heeft. Bij niet meer leverbaar en bij einde ondersteuning hoort een datum, die in de toekomst mag liggen ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#waardenlijsten-in-aanbod), Leverbaarheid en Ondersteuningsstatus; besluit van de product owner, 2026-12-15).
- **O10** *Niet meer leverbaar* betekent dat de aanbieder de applicatie niet meer aan nieuwe afnemers levert. Voor een bestaande afnemer verandert er niets aan het gebruik: zij kan de applicatie blijven gebruiken volgens haar overeenkomst met de aanbieder, en haar gebruik, koppelingen, diensten en overeenkomsten blijven in de catalogus staan (besluit van de product owner, 2026-12-15).
- **O11** *Niet meer leverbaar* betekent niet dat de ondersteuning stopt: een versie blijft ondersteund tot de aanbieder haar einde ondersteuning geeft. De catalogus toont bij een applicatie die niet meer leverbaar is, daarom altijd per versie de ondersteuningsstatus met de datum (besluit van de product owner, 2026-12-15).
- **O12** Is de ondersteuning van alle versies geëindigd terwijl de applicatie nog leverbaar is, dan vraagt de catalogus de aanbod-beheerder bij het opslaan of zij niet meer leverbaar is. Het is een vraag, geen blokkade: antwoordt hij nee, dan blijft de applicatie leverbaar. Reden: de twee statussen staan los van elkaar, maar deze combinatie is meestal een vergissing (besluit van de product owner, 2026-12-15).
- **O13** Verwijst een gebruik, een koppeling of een dienst naar de applicatie, dan kan hij haar niet verwijderen, alleen niet meer leverbaar maken. Argumenten: gebruik, koppelingen en diensten van anderen verwijzen naar de applicatie, niet naar een versie, en zijn gegevens van afnemers en andere aanbieders (gebruiksstatus, BIV-classificatie, risico's, overeenkomst), die een aanbieder niet wijzigt; het applicatieoverzicht van een afnemer moet blijven kloppen; en de catalogus bewaart de geschiedenis, zoals versies met einde ondersteuning en uitgefaseerd gebruik ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)).
- **O14** Verwijst niets naar de applicatie, bijvoorbeeld omdat zij per vergissing is geregistreerd, dan kan hij haar verwijderen. Vóór het niet meer leverbaar maken of verwijderen toont de catalogus welke gebruiken, koppelingen en diensten naar de applicatie verwijzen.
- **O15** Koppelingen met een applicatie die niet meer leverbaar is, blijven staan, met de ondersteuningsniveaus die de aanbieder erover gaf: hij ondersteunt haar nog ([Gebruik 40](gebruik.md#40-koppelingen-registreren)). Heeft de laatste versie einde ondersteuning, dan trekt de catalogus op die datum de ondersteuningsniveaus in die zijn organisatie over de koppelingen gaf, behalve Niet ondersteund; hij ziet vooraf welke dat zijn (besluit van de product owner, 2026-12-15). Ondersteuningsniveaus en diensten van anderen blijven staan, omdat een aanbieder geen gegevens van anderen wijzigt; hun aanbieder krijgt een signaal en beslist zelf.
- **O16** Maakt de aanbieder een applicatie niet meer leverbaar, dan krijgen de gebruik-beheerders van alle afnemers van de applicatie meteen een signaal in hun werkvoorraad, ook bij een datum in de toekomst: "Aanbieder X levert applicatie Y vanaf [datum] niet meer aan nieuwe klanten. U kunt haar blijven gebruiken. De ondersteuning van uw versie: [ondersteund, of einde ondersteuning per datum]." (besluit van de product owner, 2026-12-15)
- **O17** Geeft de aanbieder een versie einde ondersteuning, dan krijgen de gebruik-beheerders van de afnemers die deze versie bij hun gebruik vastlegden, meteen een signaal, ook bij een datum in de toekomst: "Aanbieder X ondersteunt versie Z van applicatie Y niet meer vanaf [datum]. Uw gebruik blijft staan; pas zo nodig de versie of de gebruiksstatus aan." (besluit van de product owner, 2026-12-15) Krijgt de laatste ondersteunde versie einde ondersteuning, dan gaat het signaal naar alle afnemers van de applicatie, en van de koppelingen waarvan het ondersteuningsniveau wordt ingetrokken *(afgeleid: dan raakt het elke afnemer, ook zonder versie)*.
- **O18** Heeft een gebruik geen versie, dan toont de catalogus bij dat gebruik dat de afnemer geen signalen over de ondersteuning van haar versie krijgt (besluit van de product owner, 2026-12-15).
- **O19** Het gebruik zelf verandert bij geen van beide statussen; de afnemer beslist over de gebruiksstatus.
- **O20** Een gebruiker kan het aanbod filteren op leverbaarheid. In het portfolio van de aanbieder ([19](#19-beheren-in-een-tabel)) en bij het zoeken in het aanbod staat het filter standaard op *leverbaar*: een applicatie valt weg als zij niet meer leverbaar is en de datum voorbij is. Het overzicht noemt hoeveel applicaties daardoor niet zijn getoond, en toont ze met één handeling (besluit van de product owner, 2026-12-15).
- **O21** In het applicatieoverzicht van een afnemer blijft het gebruik van een applicatie die niet meer leverbaar is zichtbaar, met die status en de ondersteuningsstatus van de gebruikte versie. Gaat de applicatie op in een andere applicatie van de aanbieder: zie [9](#9-overzicht-van-door-derden-geregistreerde-applicaties-en-aanbieders). Een nieuw gebruik of een nieuwe koppeling met een applicatie die niet meer leverbaar is: zie [Gebruik 35](gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht); een voorgesteld gebruik: zie [8](#8-afnemers-van-een-applicatie-registreren).

**Conflicten**

Geen.

**Open vragen**

- **Welke referentiearchitecturen** naast de GEMMA, en hoe een aanbieder kiest welke sectoren voor hem relevant zijn. *Vraag aan de product owner* ([todo](../../todo.md)).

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

- **O1** Een aanbod-beheerder kan voor elke applicatie een contactpersoon aanwijzen ([PvE 3](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Een contactpersoon is een gebruikersaccount dat aan de aanbieder gekoppeld is ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruikersaccount), R9); de aanbod-beheerder kiest hem uit de accounts van de eigen organisatie. Een account zonder voornaam en achternaam is niet te kiezen (R8): zie [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven).
- **O3** Een contactpersoon is niet verplicht: een applicatie kan zonder contactpersoon worden geregistreerd.
- **O4** Meerdere contactpersonen, koppelen aan applicaties en wie de contactpersoon ziet: zie [Organisatie 70](organisatie.md#70-contactpersonen-per-applicatie); wat er gebeurt als de accountkoppeling wordt ingetrokken: zie [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven).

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

- **O1** Een aanbod-beheerder kan registreren welke standaarden zijn applicatie ondersteunt, en testrapporten beschikbaar stellen ([PvE 4](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Bij de gekozen referentiecomponenten haalt de catalogus de standaarden op die daaraan in de GEMMA gekoppeld zijn, en toont ze; de aanbod-beheerder geeft aan welke de applicatie ondersteunt ([#6](../../bronduidingen/issues/6.md) r3).
- **O3** De keuzelijst bevat de standaarden van alle gekozen referentiecomponenten samen, en verandert mee als de keuze van referentiecomponenten verandert *(afgeleid: [#6](../../bronduidingen/issues/6.md) r3 haalt de standaarden op bij het toevoegen van een referentiecomponent)*.
- **O4** De keuzelijst toont per standaard of zij bij de gekozen referentiecomponent verplicht of aanbevolen is *(afgeleid: verplicht of aanbevolen is een eigenschap van de koppeling met de referentiecomponent, [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud))*.
- **O5** De aanbod-beheerder kan ook een standaard opgeven die niet aan een gekozen referentiecomponent hangt, als zij in de GEMMA-release in de catalogus staat.
- **O6** De aanbod-beheerder legt de ondersteuning vast per standaardversie, niet per standaard ([#6](../../bronduidingen/issues/6.md) r13; [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#compliancy): compliancy met een standaardversie). Hij kiest in een zoekbare keuzelijst van standaarden op naam, met per standaard de versies, en kiest een versie.
- **O7** Bij een ondersteunde standaardversie kan de aanbod-beheerder een testrapport toevoegen om aan te tonen dat het applicatie eraan voldoet ([#6](../../bronduidingen/issues/6.md) r3).
- **O8** Wat een testrapport is: zie [Compliancy](../informatiemodel%20en%20begrippen/giv-gemeenten.md#compliancy) in het GIV-Gemeenten.
- **O9** Bij een ondersteunde standaardversie toont de catalogus de beheerder van de standaard, een link naar de standaard bij de beheerder, en hoe een aanbieder de ondersteuning aantoont, met een link daarnaar ([Standaard](../informatiemodel%20en%20begrippen/giv-gemeenten.md#standaard): Beheerder, URL, Toetsing, Toetsing-URL); in de keuzelijst van de aanbod-beheerder staat dat als aanvullende uitleg ([UX, Formulieren en invoer](ux-formulier-richtlijnen.md#teksten); besluit van de redacteur, 2026-12-12).
- **O10** Wordt bij een koppeling met de applicatie een standaardversie gebruikt of in een aansluiting ondersteund die de aanbieder niet als ondersteund opgaf, dan krijgt de aanbod-beheerder een signaal in zijn werkvoorraad, met die standaardversies, en ziet hij ze ook als hij een registratie in beheer neemt ([6](#6-registraties-van-derden-in-beheer-nemen)); hij beslist zelf of hij ze opgeeft ([Gebruik 41](gebruik.md#41-standaard-en-toelichting-bij-een-koppeling); besluit van de redacteur, 2026-12-13).
- **O11** Testrapporten worden niet gecontroleerd: de aanbieder is ervoor verantwoordelijk, en de catalogus toont het rapport met de datum en de aanbieder.
- **O12** Bezoekers zien bij een applicatie de ondersteunde standaardversies en de testrapporten ([PvE 4](../../bronduidingen/documenten/pve-bijlage-1-2.md)); zoeken en filteren: zie [1](#1-zoeken-en-filteren-op-standaarden).
- **O13** Onder verplicht en aanbevolen staat bij een applicatie alleen een ondersteunde standaardversie met de beheerstatus in ontwikkeling of in gebruik ([#284](../../bronduidingen/issues/284.md) r5).
- **O14** Een ondersteunde standaardversie met een andere beheerstatus staat apart, met haar beheerstatus ([#284](../../bronduidingen/issues/284.md) r5).
- **O15** Die aparte groep heet *overige standaardversies*; daarin staan ook de versies van standaarden die niet aan een referentiecomponent van de applicatie hangen.
- **O16** Telt voor de groep de beheerstatus van de standaardversie, niet de architectuurstatus van de standaard *(afgeleid: r5 noemt de status van de versie, en in de GEMMA verschillen ze, [#284](../../bronduidingen/issues/284.md), Inzichten)*.
- **O17** De aanbod-beheerder kan ook een standaardversie met de beheerstatus einde ondersteuning of teruggetrokken als ondersteund opgeven.
- **O18** Wijzigt de beheerstatus van een standaardversie in een nieuwe GEMMA-release, dan blijft de opgegeven ondersteuning staan en verschuift de versie naar de groep die bij de nieuwe beheerstatus hoort *(afgeleid: de groep volgt de status, [#284](../../bronduidingen/issues/284.md) r5; de ondersteuning blijft, [Referentiearchitectuur 73](referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren))*.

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

- **O1** Een aanbod-beheerder kan per applicatie de licentievorm registreren, ook een open source licentie ([PvE 5](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Wat een licentie is (precies één per applicatie, open source of gesloten, de licentienaam verplicht bij open source, een verwijzing optioneel): zie [Softwareproduct](../informatiemodel%20en%20begrippen/giv-gemeenten.md#softwareproduct) in het GIV-Gemeenten; de catalogus dwingt het af bij het registreren en wijzigen.
- **O3** De licenties komen niet uit de GEMMA, maar uit een waardenlijst van de catalogus ([#7](../../bronduidingen/issues/7.md) r3).
- **O4** Welke licenties de lijst minstens bevat, en dat zij licentiefamilies zonder versie noemt: zie de waardenlijst [Licentie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#waardenlijsten-in-aanbod) in het GIV-Gemeenten.
- **O5** De meest voorkomende licenties staan bovenaan de lijst ([#7](../../bronduidingen/issues/7.md) r8).
- **O6** De aanbod-beheerder kiest alleen uit de lijst; een nieuwe licentie voegt de functioneel beheerder toe.
- **O7** Gebruikers kunnen zoeken en filteren op de licentievorm ([PvE 5](../../bronduidingen/documenten/pve-bijlage-1-2.md)): op open source of gesloten, en op een licentienaam *(afgeleid: het informatiemodel kent beide niveaus)*.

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

- **O1** Een aanbod-beheerder ziet de applicaties die gebruik-beheerders onder zijn organisatie hebben toegevoegd ([PvE 6](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** De aanbod-beheerder krijgt een signaal, op zijn dashboard of iets dergelijks, van een applicatie die een derde voor zijn organisatie registreerde, en kan de registratie in beheer nemen en de applicatie toevoegen aan zijn lijst van applicaties ([#8](../../bronduidingen/issues/8.md) r14).
- **O3** De aanbieder is dan registratiebeheerder ([#8](../../bronduidingen/issues/8.md) r14): de vermelding *Gegevens bijgehouden door derde* vervalt, en de aanbod-beheerder kan de registratie aanvullen en verbeteren ([PvE 6](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O4** Zo neemt een aanbieder ook een registratie in beheer waarvan VNG de registratiebeheerder is.
- **O5** Een koppeling heeft geen eigenaar en geen derde als registratiebeheerder. Een betrokken aanbieder wordt registratiebeheerder door er een ondersteuningsniveau over te geven, met hetzelfde gevolg als in beheer nemen: de afnemer die haar registreerde, wijzigt haar niet meer ([Gebruik 40](gebruik.md#40-koppelingen-registreren); [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#koppeling), R3).
- **O6** Een applicatie houdt vast welke organisatie de registrator is, los van de aanbieder die er eigenaar van is ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-aanbod)); de registrator verandert alleen als zijn organisatie bij het samenvoegen opgaat in een andere ([Organisatie C32](organisatie.md#c32-resulterende-organisatie-bekijken)), en een aanbieder ziet hem niet, ook niet na het in beheer nemen ([Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)).
- **O7** Na het in beheer nemen wijzigt alleen de aanbieder de registratie; de derde die haar maakte, kan dat niet meer. Het gebruik van een afnemer blijft staan *(afgeleid: het gebruik is van de applicatie, niet van de registratie, [#8](../../bronduidingen/issues/8.md))*.
- **O8** De aanbod-beheerder kan weigeren een registratie in beheer te nemen, met een reden; VNG wordt dan registratiebeheerder en de functioneel beheerder handelt de registratie af ([9](#9-overzicht-van-door-derden-geregistreerde-applicaties-en-aanbieders)).
- **O9** Een aanbod-beheerder heeft een overzicht van de signalen en suggesties die openstaan of zijn geaccepteerd ([#54](../../bronduidingen/issues/54.md) r6); suggesties zijn de gebruiken die hij voorstelde ([8](#8-afnemers-van-een-applicatie-registreren)).

*Een aanbieder die zich later aanmeldt*

- **O10** Meldt een aanbieder zich aan die een derde registreerde, dan ziet de functioneel beheerder haar bij de beoordeling als mogelijke dubbele registratie, op naam en website ([Organisatie C10](organisatie.md#c10-aanmelding-beoordelen)); het aanmeldformulier toont haar niet, want zij is niet publiek ([Organisatie C2](organisatie.md#c2-organisatie-zoeken)) (besluit van de redacteur, 2026-12-16).
- **O11** Na activering krijgt de aanbieder een signaal per applicatie die derden voor haar registreerden, en neemt zij de registratie in beheer zoals hierboven.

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

- **O1** Een aanbod-beheerder kan bij een applicatie aangeven of deze on-premise of in de cloud wordt aangeboden ([PvE 7](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Hij kiest uit de waarden van het cloud dienstverleningsmodel: On-premises/self managed, IaaS, PaaS en SaaS; de waarden en hun definities komen uit de GEMMA ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#waardenlijsten-in-aanbod)).
- **O3** Een applicatie kan met meerdere cloud dienstverleningsmodellen tegelijk worden aangeboden; de aanbod-beheerder kan er meer dan één kiezen ([#9](../../bronduidingen/issues/9.md) r11).
- **O4** "On-premise" is On-premises/self managed; "cloud" is IaaS, PaaS of SaaS *(afgeleid: de waarden van het model verdelen het PvE-onderscheid, [#9](../../bronduidingen/issues/9.md), Inzichten)*.
- **O5** Bij het kiezen toont de catalogus per waarde welke lagen de aanbieder beheert en welke de afnemer, met de toelichting uit het GIV-Gemeenten *(afgeleid: de view Cloud dienstverleningsmodel van het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur) richt zich tot wie kiest: "Kies SaaS als je snel en efficiënt gebruik wilt maken van standaardoplossingen met minimale beheerlast")*.
- **O6** Afnemers kunnen zoeken en filteren op het cloud dienstverleningsmodel ([PvE 7](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O7** Het filter heeft twee niveaus: on-premise of cloud, en onder cloud IaaS, PaaS en SaaS.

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

- **O1** Een aanbod-beheerder kan registreren welke organisaties zijn applicatie gebruiken ([PvE 8](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Het gebruik verschijnt dan met bevestigingsstatus Voorgesteld (in het PvE: "als concept") in het applicatieoverzicht van die organisaties ([PvE 8](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O3** De afnemer kan het gebruik bevestigen of afwijzen ([PvE 8](../../bronduidingen/documenten/pve-bijlage-1-2.md)); dat is uitgewerkt bij PvE 38 (Gebruik, [todo](../../todo.md)).
- **O4** Een voorgesteld gebruik verschijnt in een werkvoorraad van de gebruik-beheerder van de afnemer.
- **O5** De organisatie bij wie het gebruik is voorgesteld, bevestigt of wijst af; een samenwerking kan dat ook doen voor haar deelnemers.
- **O6** Na een afwijzing kan de aanbieder hetzelfde gebruik niet opnieuw voorstellen; de afnemer kan het later zelf registreren.
- **O7** Voor een applicatie die niet meer leverbaar is ([2](#2-software-registreren-en-classificeren)), kan de aanbieder vanaf de datum geen gebruik voorstellen: hij heeft geen nieuwe afnemers te melden.
- **O8** Alleen bevestigd gebruik telt mee als afnemer van de applicatie *(afgeleid: PvE 8 wil zichtbaar maken hoeveel gemeenten de applicatie "daadwerkelijk" gebruiken)*.
- **O9** "Een aanbieder kan zien welke gemeenten en/of samenwerking zijn/haar applicaties heeft opgevoerd in haar applicatieoverzicht" ([document §6.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd)).
- **O10** "Aanbieders zien het totaal aantal gemeenten en/of samenwerkingen die de applicatie hebben opgevoerd en kunnen door erop te klikken de gemeenten/samenwerkingen zien." ([document §6.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))
- **O11** Dit geldt voor elke applicatie en elke dienst van de aanbieder; van het verdere landschap ziet de aanbieder niets. Een koppeling heeft geen eigenaar: een aanbieder ziet de koppelingen met zijn applicaties, met de ondersteuningsniveaus, maar niet welke afnemers ze gebruiken ([Gebruik 40](gebruik.md#40-koppelingen-registreren); besluit van de redacteur, 2026-12-12).
- **O12** Een betrokken aanbieder van een koppeling (links, rechts of intermediair, R15) kan een afnemer het gebruik ervan voorstellen, zoals bij een applicatie; voor die afnemer ziet hij het voorgestelde gebruik en of het is bevestigd. Gebruikt de afnemer de koppeling al, of staat er al een voorstel voor haar open, ook van een andere betrokken aanbieder, dan kan hij het niet voorstellen: een afnemer heeft één gebruik per koppeling (besluit van de redacteur, 2026-12-12).
- **O13** Bij een voorgesteld gebruik van een koppeling ziet de afnemer vóór het bevestigen een waarschuwing: de aanbieder ziet na de bevestiging dat zij ook de applicatie aan de andere kant, en de intermediair als die er is, gebruikt. Zij beslist dus zelf of de aanbieder dat te weten komt ([PvE 84](../../bronduidingen/documenten/pve-bijlage-1-2.md); besluit van de product owner, 2026-12-15).
- **O14** Het overzicht van de voorgestelde gebruiken die openstaan of zijn geaccepteerd: zie [6](#6-registraties-van-derden-in-beheer-nemen).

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

- **O1** De functioneel beheerder kan een overzicht opvragen van alle door gebruik-beheerders geregistreerde applicaties en aanbieders ([PvE 9](../../bronduidingen/documenten/pve-bijlage-1-2.md)), en van die van andere aanbieders.
- **O2** Hij kan die applicaties en aanbieders wijzigen ([PvE 9](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O3** Hij kan zo'n applicatie samenvoegen met een andere applicatie met registratiebeheerder derde of met een bestaande applicatie van de aanbieder ([PvE 9](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O4** Het overzicht toont de applicaties met registratiebeheerder derde, en die waarvan de aanbieder weigerde ze in beheer te nemen ([6](#6-registraties-van-derden-in-beheer-nemen)).
- **O5** Bij samenvoegen gaan het gebruik, de koppelingen, de diensten en de contactpersonen over naar de blijvende applicatie; de functioneel beheerder kiest de blijvende gegevens en versies; de opgeheven applicatie verwijst naar de blijvende, en de betrokken afnemers krijgen een melding. Ontstaan daarbij twee koppelingen met dezelfde kanten, richting en intermediair, dan voegt hij ze samen tot één, met de gebruiken en ondersteuningsniveaus van beide *(afgeleid: één koppeling per combinatie, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#koppeling), R10)*.
- **O6** Gaat een applicatie van een aanbieder op in een andere applicatie van dezelfde aanbieder, dan voegt de functioneel beheerder ze op haar verzoek samen, zoals hierboven. De aanbieder doet dat niet zelf, omdat hij dan het gebruik van afnemers naar een andere applicatie verplaatst zonder dat zij daarmee instemmen.
- **O7** Het filter *is geregistreerd door* is alleen beschikbaar voor gebruikers van afnemers en van VNG ([Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)).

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

- **O1** Een gebruik-beheerder kan namens een geregistreerde aanbieder applicaties opvoeren die ontbreken ([PvE 10](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Een aanbod-beheerder kan dat ook namens een andere aanbieder, om een koppeling met die applicatie te registreren ([Gebruik 40](gebruik.md#40-koppelingen-registreren)). Wat hieronder voor de gebruik-beheerder geldt, geldt dan voor hem.
- **O3** Hij en andere gemeenten en samenwerkingen kunnen zo'n applicatie opnemen in hun applicatieoverzicht ([PvE 10](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O4** Zo'n applicatie krijgt registratiebeheerder derde (in het PvE: concept-status) en daarmee de vermelding *Gegevens bijgehouden door derde*, die altijd zichtbaar is; de registrator wordt vastgelegd ([PvE 10](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O5** De gebruik-beheerder zoekt eerst de applicatie; alleen als hij haar niet vindt, kiest hij de aanbieder of voegt hij een nieuwe toe, en voert hij de applicatie op namens die aanbieder ([#12](../../bronduidingen/issues/12.md) r8).
- **O6** Staat de aanbieder niet in de catalogus, dan registreert de gebruik-beheerder haar eerst ([Organisatie 67](organisatie.md#67-een-ontbrekende-aanbieder-registreren)).
- **O7** De gebruik-beheerder kiest de aanbieder door te typen en te kiezen uit de bestaande organisaties, of maakt een nieuwe aan; hij vult de naam en de versie van de applicatie in als vrije tekst, en kiest de referentiecomponenten en de gekoppelde standaarden ([#12](../../bronduidingen/issues/12.md) r8).
- **O8** De gebruik-beheerder vult geen contactpersoon in; dat is aan de aanbieder ([#12](../../bronduidingen/issues/12.md) r8).
- **O9** Bestaat de aanbieder, dan krijgt zij een signaal en kan zij de registratie direct in beheer nemen ([#12](../../bronduidingen/issues/12.md) r8; [6](#6-registraties-van-derden-in-beheer-nemen)).
- **O10** Bestaat de aanbieder niet, dan komt de applicatie beschikbaar in een overzicht; ook als de aanbieder niet toetreedt, kunnen andere afnemers de applicatie gebruiken ([#12](../../bronduidingen/issues/12.md) r8).
- **O11** De gemeente of samenwerking die een ontbrekende aanbieder registreert, legt het eerste contact: zij nodigt de aanbieder uit met een standaardformulier in de catalogus, dat een standaardtekst verstuurt met een link naar het aanmeldformulier ([Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)) (besluit van de product owner, 2026-12-15). De functioneel beheerder ziet de verstuurde uitnodigingen in zijn overzicht ([Organisatie 64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)) (besluit van de redacteur, 2026-12-16).
- **O12** Heeft de aanbieder zich vier weken na de registratie nog niet aangemeld, ook als geen uitnodiging is verstuurd, dan krijgt de functioneel beheerder een signaal in zijn werkvoorraad en neemt VNG het contact over. De functioneel beheerder kan de termijn aanpassen (besluit van de product owner, 2026-12-15).
- **O13** Reageert de aanbieder ook dan niet, dan blijft de registratie bruikbaar, met de vermelding *Gegevens bijgehouden door derde* (besluit van de product owner, 2026-12-15).
- **O14** Wie zo'n applicatie ziet, en wie ziet welke organisatie de registrator is: zie de tabel in [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten). Dit geldt ook als de aanbieder actief is.
- **O15** Zolang de aanbieder de registratie niet in beheer heeft genomen, wijzigen alleen de registrator en de functioneel beheerder haar.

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

- **O1** Een aanbod-beheerder kan aangeven bij welke cloudprovider een applicatie draait ([PvE 14](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** De cloudprovider is de aanbieder van een hostingdienst, een organisatie van elke soort organisatie; de aanbod-beheerder legt vast dat de applicatie *draait op* die hostingdienst ([Hostingdienst](../informatiemodel%20en%20begrippen/giv-gemeenten.md#hostingdienst); besluit van de redacteur, 2026-12-03).
- **O3** Per hostingdienst kiest hij de hostinglocaties en jurisdicties waarmee hij de applicatie aanbiedt, uit die de hostingdienst beschikbaar heeft ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-aanbod), Hosting van softwareproduct; [#38](../../bronduidingen/issues/38.md) r13: "Verfijning op jurisdictie en locatie").
- **O4** Een applicatie met cloud dienstverleningsmodel SaaS draait op minstens één hostingdienst ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#softwareproduct), R12); de catalogus dwingt dat af bij het registreren en wijzigen, en via de API ([API 106](api.md#106-aanbod-registreren-via-een-besloten-api)). Dat geldt zodra deze wens is opgeleverd (besluit van de redacteur, 2026-12-12): tot dan is een SaaS-applicatie zonder hostingdienst niet onvolledig, ook niet na de migratie; daarna is ze dat, en vult de beheerder de hostingdienst aan ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)).
- **O5** Bij IaaS, PaaS en On-premises/self managed ([7](#7-on-premise-of-cloud)) installeert de afnemer de applicatie zelf; de hostingdienst legt zij vast bij haar gebruik ([15](#15-waar-een-gebruikte-applicatie-draait)).
- **O6** Daarmee kan de aanbieder aantonen waar de data van zijn applicaties is opgeslagen en dat aan de wetgeving wordt voldaan ([PvE 14](../../bronduidingen/documenten/pve-bijlage-1-2.md)).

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

- **O1** Een gebruik-beheerder kan registreren waar zijn applicaties draaien: on-premise of bij gecontracteerde cloudproviders ([PvE 15](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Bij een gebruik kiest de gebruik-beheerder één hostingoptie uit de cloud dienstverleningsmodellen die de aanbieder voor de applicatie opgaf ([7](#7-on-premise-of-cloud)); bij IaaS, PaaS of SaaS ook de hostingdienst waarop het gebruik *draait*, met de hostinglocaties en jurisdicties ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik), R13).
- **O3** Bij SaaS kiest hij uit de hostingdiensten waarop de applicatie draait ([14](#14-cloudprovider-hostinglocatie-en-jurisdictie)), en de locaties en jurisdicties uit die waarmee de aanbieder haar daar aanbiedt; is er één hostingdienst, dan vult de catalogus haar in *(afgeleid: R13, "is dat er één, dan op die")*.
- **O4** Bij IaaS of PaaS kiest hij de hostingdienst uit de catalogus, met locaties en jurisdicties uit die van de hostingdienst; bij On-premises/self managed kiest hij geen hostingdienst.
- **O5** De catalogus dwingt R13 af bij het registreren en wijzigen van een gebruik, en via de API ([API 107](api.md#107-gebruik-registreren-via-een-besloten-api)); dat geldt zodra deze wens is opgeleverd (besluit van de redacteur, 2026-12-12): tot dan is een gebruik met hostingoptie SaaS zonder hostingdienst niet onvolledig, ook niet na de migratie; daarna is het dat, en vult de beheerder de hostingdienst aan ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)).
- **O6** Een hostingdienst is geen afgenomen dienst ([17](#17-afgenomen-diensten-registreren)): waar een applicatie draait, zegt *draait op* ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik), R6).
- **O7** De registratie geeft inzicht in de cloudtransitie van gemeenten en samenwerkingen ([PvE 15](../../bronduidingen/documenten/pve-bijlage-1-2.md)).

**Conflicten**

Geen.

**Open vragen**

Geen.

### 16 Diensten bij een applicatie

| Kenmerk | Waarde |
|---|---|
| PvE 16 | "Als aanbod-beheerder wil ik voor een pakket, van mezelf of een andere aanbieder, kunnen vastleggen welke diensten ik bied voor dit pakket, zodat aan gebruikers per pakket een overzicht kan worden getoond van beschikbare diensten en dienstverleners" Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder legt voor een applicatie of een koppeling, van zijn eigen organisatie of van een andere, vast welke diensten hij ervoor biedt, met per dienst het diensttype, een omschrijving, contactpersonen en de diensten waarvan zij gebruikmaakt. Een hostingdienst legt hij vast bij [14](#14-cloudprovider-hostinglocatie-en-jurisdictie). Bij elke applicatie en elke koppeling ziet de gebruiker de beschikbare diensten en dienstverleners. De functioneel beheerder beheert de lijst van diensttypen. |
| Informatiemodel | Dienst met Diensttype, Omschrijving en Registratiebeheerder, *heeft contactpersoon* Gebruikersaccount, *is aangeboden voor* Softwareproduct of Koppeling, *maakt gebruik van* Dienst; Aanbieder *is eigenaar van* Dienst ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)). |
| Type | Functioneel — registratie en raadplegen |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#36](../../bronduidingen/issues/36.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- **O1** Een aanbod-beheerder kan voor een applicatie, van zijn eigen organisatie of van een andere aanbieder, vastleggen welke diensten hij ervoor biedt ([PvE 16](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Zo legt hij ook diensten vast voor een koppeling, of zijn organisatie er betrokken aanbieder van is of niet. Een dienst voor een koppeling is dienstverlening en staat los van het ondersteuningsniveau ([Gebruik 40](gebruik.md#40-koppelingen-registreren)).
- **O3** Bij een applicatie toont de catalogus een overzicht van de beschikbare diensten en dienstverleners ([PvE 16](../../bronduidingen/documenten/pve-bijlage-1-2.md)); bij een koppeling ook.
- **O4** Wat een dienst is en heeft (aangeboden voor een applicatie of koppeling, de aanbieder als eigenaar, dienstnaam, omschrijving): zie [Dienst](../informatiemodel%20en%20begrippen/giv-gemeenten.md#dienst) in het GIV-Gemeenten; de catalogus dwingt het af bij het registreren en wijzigen.
- **O5** De catalogus legt geen prijs of prijsvorm van een dienst vast; die bespreken afnemer en aanbieder onderling (besluit van de product owner, 2026-12-15).
- **O6** De aanbod-beheerder kiest het soort dienst uit een keuzelijst met de diensttypen uit het informatiemodel ([#36](../../bronduidingen/issues/36.md) r3, r8); hosting is geen diensttype maar een hostingdienst ([14](#14-cloudprovider-hostinglocatie-en-jurisdictie)).
- **O7** Soort dienst en diensttype zijn op het formulier één keuzelijst *Soort dienst*, met Hostingdienst en de diensttypen: twee vragen die voor een gebruiker gelijk zijn. Hostingdienst wordt de specialisatie, met geen diensttype; een diensttype wordt het diensttype van een dienst zonder specialisatie. De API geeft beide gegevens apart, zoals het model ze kent (besluit van de redacteur, 2026-12-13).
- **O8** Een dienst hoort altijd bij minstens één applicatie of koppeling, ook een dienst met het diensttype advies; een organisatie die alleen los advies geeft, zoals hulp bij de keuze van software, kan dat niet als dienst aanbieden ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod), R4; besluit van de product owner, 2026-12-15). Een hostingdienst hoort bij de software die erop draait ([14](#14-cloudprovider-hostinglocatie-en-jurisdictie)).
- **O9** Een dienst kan contactpersonen hebben: accounts die aan de aanbieder van de dienst gekoppeld zijn ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruikersaccount), R9); aanwijzen gaat zoals bij een applicatie ([3](#3-contactpersoon-per-applicatie)).
- **O10** De aanbod-beheerder kan vastleggen van welke andere diensten de dienst gebruikmaakt, ook van een andere aanbieder (*maakt gebruik van*); de catalogus toont ze bij de dienst.
- **O11** Een gebruik-beheerder, of een aanbod-beheerder van een andere aanbieder, kan een ontbrekende dienst als concept opvoeren namens de aanbieder die hij kiest, zoals een ontbrekende applicatie ([10](#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder)): de dienst krijgt registratiebeheerder derde, de registrator wordt vastgelegd, en de aanbieder kan de registratie in beheer nemen ([6](#6-registraties-van-derden-in-beheer-nemen)). Registratiebeheerder van een dienst is dus de aanbieder, een derde, of VNG als de aanbieder niet meer deelneemt ([Organisatie 64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)) (besluit van de redacteur, 2026-12-12).
- **O12** De functioneel beheerder beheert de lijst van diensttypen in de catalogus.
- **O13** Een koppeling die alleen in gebruik is, ziet een aanbieder alleen als zij een applicatie van hem raakt ([Gebruik 40](gebruik.md#40-koppelingen-registreren)). Een afnemer die de koppeling gebruikt, kan een andere dienstverlener uitnodigen om er een dienst voor vast te leggen. De dienstverlener ziet dan die koppeling, met de applicaties aan beide kanten, en verder niets van het landschap van de afnemer; de afnemer ziet dat vóór het versturen van de uitnodiging ([PvE 84](../../bronduidingen/documenten/pve-bijlage-1-2.md); besluit van de product owner, 2026-12-15).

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

- **O1** Een gebruik-beheerder kan registreren welke diensten hij afneemt voor de applicaties in zijn applicatieoverzicht ([PvE 17](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Andere afnemers zien welke diensten hij afneemt ([PvE 17](../../bronduidingen/documenten/pve-bijlage-1-2.md): "kennis over dienstverlening kan delen met andere afnemers").
- **O3** Een afgenomen dienst is een eigen gebruik van die dienst, met een eigen gebruiksstatus en overeenkomst, dat *is afgenomen voor* het gebruik van een applicatie of koppeling van dezelfde afnemer ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik), R14).
- **O4** De gebruik-beheerder legt dat vast vanuit beide kanten: bij het gebruik van de dienst kiest hij de gebruiken van applicaties en koppelingen uit het eigen applicatieoverzicht waarvoor hij haar afneemt, en bij het gebruik van een applicatie of koppeling kiest hij de afgenomen diensten, of registreert hij een nieuw gebruik van een dienst; beide tonen de relatie (besluit van de redacteur, 2026-12-12).
- **O5** De gebruik-beheerder kiest minstens één gebruik van een applicatie, systeemsoftware of koppeling waarvoor hij de dienst afneemt, ook bij advies ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik), R14; besluit van de product owner, 2026-12-15).
- **O6** Een hostingdienst is geen afgenomen dienst: zie [15](#15-waar-een-gebruikte-applicatie-draait).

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

Iedereen, ook zonder account, zoekt en filtert de aangeboden diensten, en opent vanuit het resultaat een dienst en haar dienstverlener. Een dienst is altijd te vinden op haar naam, haar soort en haar aanbieder, zonder eerst software te kiezen. Hij zoekt op naam en aanbieder, en filtert op:

- soort dienst: de diensttypen en Hostingdienst;
- aanbieder, van elke soort organisatie;
- diensten waarvan de aanbieder de gegevens zelf bijhoudt, zoals bij software (C1);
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
- Pieter: wijzig in de cel bij koppeling 3 *Status van het gebruik* in Uit te faseren → Opgeslagen.
- Pieter: maak in de cel bij Zaaksysteem *Gebruikt voor* leeg → Een foutmelding: kies er minstens één.
- Wim: open het applicatieoverzicht van Gemeente West als tabel en wijzig *Status van het gebruik* van Belastingsysteem → Dat kan niet: Samenwerking Ring registreerde dit gebruik.
- Ria: open het applicatieoverzicht van Gemeente Oost en wijzig een gegeven → Dat kan niet.
- Sanne: open het portfolio van Leverancier Noord als tabel → Zaaksysteem, Hosting Noord, en koppelingen 1 en 2.

</small>
</dd></dl>

#### C10 Meer regels tegelijk wijzigen (wens)

De beheerder past dezelfde wijziging in één keer toe op meer regels van de tabel. Is de wijziging bij één regel niet toegestaan, dan wijzigt er niets, en ziet hij bij welke regel het misgaat.

<dl><dd><small><em>Test</em>

- Pieter: kies Belastingsysteem en koppeling 1, en zet *Status van het gebruik* in één keer op In productie → Beide zijn In productie.
- Wim: kies in het applicatieoverzicht van Gemeente West Burgerloket en Belastingsysteem, en zet *Status van het gebruik* op Uitgefaseerd → Een foutmelding bij Belastingsysteem; Burgerloket is nog In productie.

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

- Pieter: filter het applicatieoverzicht op *Status van het gebruik* In productie en exporteer naar Excel → Zaaksysteem, Belastingsysteem en koppeling 1, niet koppeling 3.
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

Statistieken over het eigen applicatieoverzicht van een gemeente staan bij [Gebruik 42](gebruik.md#42-statistieken-over-het-eigen-applicatieoverzicht). Het aantal afnemers telt overal hetzelfde: bevestigd gebruik dat In productie of Uit te faseren is, en elke deelnemer voor wie een samenwerking het registreerde.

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
