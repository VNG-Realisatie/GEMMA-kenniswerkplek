---
id: gebruik
type: specificaties
functiegebied: Gebruik
pve:
- '31'
- '32'
- '33'
- '34'
- '35'
- '36'
- '37'
- '38'
- '39'
- '40'
- '41'
- '42'
- '43'
- '44'
- '45'
- '46'
bijgewerkt: 2026-12-17
---

# Gebruik

Specificaties voor de functionaliteitgroepen *Gebruik* (eisen 31–42) en *Gebruik wensen* (43–46) van het PvE. Uitleg: [Leeswijzer](../leeswijzer.md). Organisaties en hun deelname staan in [Organisatie](organisatie.md), het aanbod waaruit een afnemer kiest in [Aanbod](aanbod.md).

## Proces

Swimlane van het proces rond het gebruik, met per taak de PvE-eis. Bron van de plaat: [gebruik-proces.bpmn](../processen/gebruik-proces.bpmn). De taken *Gebruik voorstellen* en *Applicatie opvoeren namens de aanbieder* horen bij [Aanbod](aanbod.md) (8 en 10).

![Swimlane: gebruik](../processen/gebruik-proces.svg)

## Bronnen

Wat elke bron hier levert (zie de [Leeswijzer](../leeswijzer.md#bronnen)):

- [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik): een gebruik dat een applicatie, dienst of koppeling *betreft*, met de versies als optie, elk met een eigen status, een gebruiksstatus, de referentieconcepten waarvoor het *wordt gebruikt*, een contactpersoon en overeenkomsten; koppelingen tussen applicaties of met een buitengemeentelijke voorziening; gebruik dat *is voor deelnemer* van een samenwerking.
- [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md): dat gebruik en koppelingen over een applicatie gaan en niet over een versie, is een *bewuste afwijking* met PvE 40 als reden.
- [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md): de referentiecomponenten, standaarden en buitengemeentelijke voorzieningen.
- [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md): wie het gebruik van anderen ziet (§6) en wie wat mag (§12).
- Geen uitwerkingsdocument gaat over het gebruik zelf.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [31](#31-het-eigen-applicatieoverzicht-filteren) | Het eigen applicatieoverzicht filteren | Filteren pakketoverzicht | Eis | aanvullend | voorgesteld |
| [32](#32-zoeken-en-filteren-in-al-het-gebruik) | Zoeken en filteren in al het gebruik | Raadplegen gebruik | Eis | aanvullend | voorgesteld |
| [33](#33-gluren-bij-de-buren) | Gluren bij de buren | Raadplegen gebruik | Eis | aanvullend | voorgesteld |
| [34](#34-afnemers-en-vergelijkbare-applicaties-bij-een-applicatie) | Afnemers en vergelijkbare applicaties bij een applicatie | Raadplegen gebruik | Eis | aanvullend | voorgesteld |
| [35](#35-applicaties-toevoegen-aan-het-applicatieoverzicht) | Applicaties toevoegen aan het applicatieoverzicht | Registreren gebruikte pakketten | Eis | aanvullend | voorgesteld |
| [36](#36-contractinformatie) | Contractinformatie | Registreren gebruikte pakketten | Eis | aanvullend | voorgesteld |
| [37](#37-alle-informatie-over-de-eigen-applicaties) | Alle informatie over de eigen applicaties | Registreren gebruikte pakketten | Eis | aanvullend | voorgesteld |
| [38](#38-voorgestelde-gebruiken-bevestigen) | Voorgestelde gebruiken bevestigen | Registreren gebruikte pakketten | Eis | aanvullend | voorgesteld |
| [39](#39-een-samenwerking-registreert-voor-haar-gemeenten) | Een samenwerking registreert voor haar gemeenten | Registreren gebruikte pakketten | Eis | aanvullend | voorgesteld |
| [40](#40-koppelingen-registreren) | Koppelingen registreren | Registreren koppelingen | Eis | aanvullend | voorgesteld |
| [41](#41-standaard-en-toelichting-bij-een-koppeling) | Standaard en toelichting bij een koppeling | Registreren koppelingen | Eis | aanvullend | voorgesteld |
| [42](#42-statistieken-over-het-eigen-applicatieoverzicht) | Statistieken over het eigen applicatieoverzicht | Tonen statistieken gebruik | Eis | aanvullend | voorgesteld |
| [43](#43-advies-met-ai-over-het-eigen-landschap) | Advies met AI over het eigen landschap | AI advisering | Wens | bestaand | baseline |
| [44](#44-gegevens-uitwisselen-met-externe-bronnen) | Gegevens uitwisselen met externe bronnen | Exporteren en importeren externe bronnen (CMDB) | Wens | aanvullend | voorgesteld |
| [45](#45-koppelingendiagram) | Koppelingendiagram | Tonen koppelingendiagram | Wens | aanvullend | voorgesteld |
| [46](#46-applicaties-beoordelen) | Applicaties beoordelen | Review-score pakketten | Wens | bestaand | baseline |

Hoe de issues van deze functionaliteitgroepen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../../docs/issues.md); die pagina is geen onderdeel van de specificatie.

## Gebruik

### 31 Het eigen applicatieoverzicht filteren

| Kenmerk | Waarde |
|---|---|
| PvE 31 | "Als gebruik-raadpleger wil ik mijn pakketoverzicht kunnen filteren op meerdere eigenschappen, zodat ik een overzichtelijk lijst heb die ik kan plotten op architectuurplaten of kan exporteren. Het filteren van producten die tot een samenwerkingsverband behoren is een expliciete wens van gemeenten." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking filtert het applicatieoverzicht van zijn organisatie op meerdere eigenschappen, ook op wat een samenwerking voor de gemeente registreerde, en krijgt een lijst die hij kan plotten op een architectuurplaat of exporteren. Het applicatieoverzicht is al het gebruik van één afnemer; het gebruik van alle afnemers staat bij [32](#32-zoeken-en-filteren-in-al-het-gebruik). |
| Informatiemodel | Gebruik van een Softwareproduct, Dienst of Koppeling door een Afnemer; Gebruik *is voor deelnemer* Gemeente ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#22](../../bronduidingen/issues/22.md) (twijfel); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- [C10 Gebruik van een samenwerking bekijken](#c10-gebruik-van-een-samenwerking-bekijken)
- [C24 Applicatieoverzicht filteren](#c24-applicatieoverzicht-filteren)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 32 Zoeken en filteren in al het gebruik

| Kenmerk | Waarde |
|---|---|
| PvE 32 | "Als gebruik-raadpleger wil ik kunnen zoeken en filteren in alle gebruikte pakketten, zodat ik inzicht krijg in wat andere gemeenten gebruiken en ik referenties kan vinden voor het stellen van vragen" Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband, VNGR. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking zoekt en filtert in het gebruik van alle afnemers, om te zien wat andere gemeenten gebruiken en afnemers te vinden aan wie hij vragen kan stellen. Gemeenten en samenwerkingen zien alles van elkaar; daarvoor heeft de gebruiker een gebruiksrol bij een gemeente of samenwerking. Een aanbieder ziet alleen welke afnemers zijn eigen aanbod gebruiken, een bezoeker alleen aantallen. Hier staan de regels voor de inzage in het gebruik; de andere eisen verwijzen ernaar. |
| Informatiemodel | Gebruik van een Softwareproduct, Dienst of Koppeling door een Afnemer ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)); de soort organisatie van die Afnemer ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — raadplegen; niet-functioneel — beveiliging (inzage) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.2, §12; [#105](../../bronduidingen/issues/105.md) (goedgekeurd); [#20](../../bronduidingen/issues/20.md) (goedgekeurd) |

**Acceptatiecriteria**

- [C4 Interne gegevens en documenten vastleggen](#c4-interne-gegevens-en-documenten-vastleggen)
- [C6 Contractinformatie bekijken](#c6-contractinformatie-bekijken)
- [C25 Zoeken in al het gebruik](#c25-zoeken-in-al-het-gebruik)
- [C26 Applicatieoverzicht van een andere organisatie bekijken](#c26-applicatieoverzicht-van-een-andere-organisatie-bekijken)
- [C28 Afnemers van een applicatie bekijken](#c28-afnemers-van-een-applicatie-bekijken)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 33 Gluren bij de buren

| Kenmerk | Waarde |
|---|---|
| PvE 33 | "Als gebruik-raadpleger wil ik kunnen "gluren bij de buren" om te bekijken welke pakketten bij een andere gemeente in gebruik zijn, zodat ik contact kan opnemen om kennis te delen." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking kiest een andere gemeente of samenwerking en bekijkt haar applicatieoverzicht, met dezelfde filters als het eigen overzicht, zodat hij contact kan opnemen om kennis te delen. Het scherm laat zien van welke organisatie de gegevens zijn. Wie wat ziet, staat bij [32](#32-zoeken-en-filteren-in-al-het-gebruik). |
| Informatiemodel | Gebruik door een Afnemer, *heeft contactpersoon* Gebruikersaccount ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)); Organisatie met Contactgegevens, *heeft contactpersoon* Gebruikersaccount ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#20](../../bronduidingen/issues/20.md) (goedgekeurd); [#105](../../bronduidingen/issues/105.md) (goedgekeurd); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §5, §6.2 |

**Acceptatiecriteria**

- [C26 Applicatieoverzicht van een andere organisatie bekijken](#c26-applicatieoverzicht-van-een-andere-organisatie-bekijken)
- [C27 Vergelijkbare gemeenten vinden](#c27-vergelijkbare-gemeenten-vinden)
- [C30 Statistieken over het eigen applicatieoverzicht bekijken](#c30-statistieken-over-het-eigen-applicatieoverzicht-bekijken)
- [C31 Advies over het eigen applicatielandschap vragen (wens)](#c31-advies-over-het-eigen-applicatielandschap-vragen-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 34 Afnemers en vergelijkbare applicaties bij een applicatie

| Kenmerk | Waarde |
|---|---|
| PvE 34 | "Als gebruik-raadpleger wil ik bij het bekijken van een pakket kunnen zien welke gemeenten haar gebruiken en welke andere pakketten vergelijkbaar zijn." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking ziet bij een applicatie hoeveel gemeenten en samenwerkingen haar gebruiken, en welke, en klikt door naar hun namen en de contactpersonen van hun gebruik, zodat hij ervaringen kan opvragen. Daarnaast ziet hij welke andere applicaties vergelijkbaar zijn. |
| Informatiemodel | Softwareproduct; Gebruik van een Softwareproduct door een Afnemer, *heeft contactpersoon* Gebruikersaccount ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik); [GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)); Referentiecomponent waarvoor een Applicatie geschikt is (*is geschikt voor*) ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#19](../../bronduidingen/issues/19.md) (goedgekeurd); [#105](../../bronduidingen/issues/105.md) (goedgekeurd) |

**Acceptatiecriteria**

- [C28 Afnemers van een applicatie bekijken](#c28-afnemers-van-een-applicatie-bekijken)
- [C29 Vergelijkbare applicaties bekijken](#c29-vergelijkbare-applicaties-bekijken)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 35 Applicaties toevoegen aan het applicatieoverzicht

| Kenmerk | Waarde |
|---|---|
| PvE 35 | "Als gebruik-beheerder wil ik geregistreerde pakketten kunnen selecteren en toevoegen aan mijn pakketoverzicht, opdat ik inzicht heb en dit kan delen met andere afnemers" Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder van een gemeente of samenwerking selecteert een geregistreerde applicatie en voegt haar toe aan het applicatieoverzicht van zijn organisatie: hij registreert een gebruik van de applicatie, met de versie als optie, en vult de gebruiksinformatie in ([37](#37-alle-informatie-over-de-eigen-applicaties)). Een dienst of koppeling voegt hij op dezelfde manier toe. Vindt hij de applicatie niet, dan voert hij haar op namens de aanbieder ([Aanbod 10](aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder)). |
| Informatiemodel | Afnemer *registreert* Gebruik; Gebruik *betreft* een Softwareproduct, Dienst of Koppeling, en *betreft versie* nul of meer Softwareversies ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). Gebruik op applicatieniveau is een *bewuste afwijking van het GIV* ([GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), Conflicten 2). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#58](../../bronduidingen/issues/58.md) (twijfel, overgenomen door de redacteur) |

**Acceptatiecriteria**

- [C1 Applicatie toevoegen](#c1-applicatie-toevoegen)
- [C2 Gebruik beschrijven](#c2-gebruik-beschrijven)
- [C4 Interne gegevens en documenten vastleggen](#c4-interne-gegevens-en-documenten-vastleggen)
- [C7 Gebruik verwijderen](#c7-gebruik-verwijderen)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 36 Contractinformatie

| Kenmerk | Waarde |
|---|---|
| PvE 36 | "Als gebruik-beheerder wil ik contractinformatie zoals looptijd, prijs en verlengingsopties kunnen toevoegen, zodat er meer markttransparantie is en gezamenlijke inkooptrajecten makkelijker te organiseren zijn. Deze informatie is alleen zichtbaar voor gemeenten, samenwerkingsverbanden en VNG." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder kan bij een gebruik de overeenkomst met de aanbieder vastleggen, met contractinformatie zoals looptijd, prijs en verlengingsopties, zodat er meer markttransparantie is en gezamenlijke inkoop makkelijker wordt. In de eerste oplevering zijn dat de verwerkersovereenkomst en de dienstverleningsovereenkomst, zonder prijs en verlengingsopties. Hij kiest of hij de overeenkomst deelt met andere afnemers, binnen wat de functioneel beheerder per soort instelde. Alleen gemeenten, samenwerkingen en VNG zien die informatie; aanbieders niet. |
| Informatiemodel | Overeenkomst met Overeenkomsttype, Kenmerk, Overeenkomststatus, Looptijd, Datum ondertekening, Volgende beoordelingsdatum en Gedeeld, die een Gebruik *betreft* en die Aanbieder en Afnemer *sluiten* ([GIV-Gemeenten, Documentatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (inzage) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#17](../../bronduidingen/issues/17.md) (niet-goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- [C5 Overeenkomst vastleggen](#c5-overeenkomst-vastleggen)
- [C6 Contractinformatie bekijken](#c6-contractinformatie-bekijken)
- [C14 Delen per soort instellen](beheren-content-en-configuratie.md#c14-delen-per-soort-instellen)

**Conflicten**

Geen.

**Open vragen**

- **Contracten in een latere oplevering.** De soorten Gebruiksrecht en Abonnement, de prijs en de verlengingsopties, die PvE 36 vraagt, komen niet in de eerste oplevering (besluit van de redacteur, 2026-12-17). De opdrachtgever moet het uitstel nog bevestigen ([todo](../../todo.md)).
- **Kosten met of zonder btw.** Zijn de eenmalige en jaarlijkse kosten inclusief of exclusief btw? Pas nodig bij de latere oplevering ([todo](../../todo.md)).

### 37 Alle informatie over de eigen applicaties

| Kenmerk | Waarde |
|---|---|
| PvE 37 | "Als gebruik-beheerder wil ik alle informatie over mijn applicaties in de softwarecatalogus kunnen invoeren, zodat ik een volledig overzicht heb van mijn applicatielandschap, dat ik kan gebruiken voor marktoriëntatie, architectuur, inkoop en leveranciersvraagstukken." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder legt bij elk gebruik de gegevens van het informatiemodel vast: gebruiksstatus, versies met hun status en datum, de referentiecomponenten waarvoor zijn organisatie de applicatie gebruikt, BIV-classificatie, risico's en maatregelen, contactpersoon, overeenkomsten en documenten. Kennis die hij met andere gemeenten en samenwerkingen deelt, schrijft hij in een toelichting; wat intern blijft, in een interne notitie. Andere gemeenten en samenwerkingen zien alles, behalve de interne notitie, de risico's en maatregelen en de documenten die hij intern houdt. |
| Informatiemodel | Gebruik met Gebruiksstatus, *betreft versie* Softwareversie met Versiestatus, *wordt gebruikt voor* Referentieconcept, BIV-classificatie, IBP-risicoanalyse, Toelichting, Interne notitie en *heeft contactpersoon* Gebruikersaccount ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)); Overeenkomst en Document bij een Gebruik ([GIV-Gemeenten, Documentatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie)). |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (inzage) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#59](../../bronduidingen/issues/59.md) (goedgekeurd); [#105](../../bronduidingen/issues/105.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.2, §6.3 |

**Acceptatiecriteria**

- [C2 Gebruik beschrijven](#c2-gebruik-beschrijven)
- [C3 BIV-classificatie vastleggen](#c3-biv-classificatie-vastleggen)
- [C4 Interne gegevens en documenten vastleggen](#c4-interne-gegevens-en-documenten-vastleggen)
- [C5 Overeenkomst vastleggen](#c5-overeenkomst-vastleggen)
- [C10 Gebruik van een samenwerking bekijken](#c10-gebruik-van-een-samenwerking-bekijken)
- [C32 Toelichting bij het gebruik geven](#c32-toelichting-bij-het-gebruik-geven)
- [C14 Delen per soort instellen](beheren-content-en-configuratie.md#c14-delen-per-soort-instellen)

**Conflicten**

Geen.

**Open vragen**

- **BIV-referentie tonen.** De BIV-waarden uit de GEMMA bij het invullen tonen hoort bij de IBD-wensen ([todo](../../todo.md#doorgeschoven-naar-andere-functiegebieden)).

### 38 Voorgestelde gebruiken bevestigen

| Kenmerk | Waarde |
|---|---|
| PvE 38 | "Als gebruik-beheerder wil ik ingevoerde pakketten door aanbod-beheerders eenvoudig kunnen koppelen aan mijn applicatielandschap, zodat ik niet veel tijd kwijt ben aan registratie." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder kan registreren dat een afnemer zijn applicatie gebruikt ([Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren)). Zo'n voorgesteld gebruik komt in de werkvoorraad van de gebruik-beheerder van de afnemer, die het met één handeling bevestigt of afwijst. Bij bevestigen zijn applicatie en aanbieder al ingevuld, en vult hij alleen de gebruiksinformatie aan. |
| Informatiemodel | Gebruik van een Softwareproduct door een Afnemer; Gebruik *is geregistreerd door* een Organisatie ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren) (besluit van de redacteur); [#58](../../bronduidingen/issues/58.md) (twijfel, overgenomen door de redacteur) |

**Acceptatiecriteria**

- [C1 Applicatie toevoegen](#c1-applicatie-toevoegen)
- [Aanbod C24 Gebruik voorstellen](aanbod.md#c24-gebruik-voorstellen)
- [Aanbod C25 Voorgesteld gebruik bevestigen of afwijzen](aanbod.md#c25-voorgesteld-gebruik-bevestigen-of-afwijzen)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 39 Een samenwerking registreert voor haar gemeenten

| Kenmerk | Waarde |
|---|---|
| PvE 39 | "Als gebruik-beheerder van een samenwerkingsverband wil ik softwarepakketten kunnen opvoeren voor de gemeenten waarvoor we werken, zodat deze gemeenten een volledig applicatieportfolio hebben, inclusief de uitbestede diensten." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder van een samenwerking registreert een applicatie in het applicatieoverzicht van de samenwerking en geeft aan welke deelnemende gemeenten haar gebruiken, en of de samenwerking haar zelf gebruikt. Het gebruik verschijnt in het applicatieoverzicht van elke gekozen gemeente, herkenbaar als geregistreerd door de samenwerking. Zo heeft een gemeente een volledig applicatieoverzicht, ook met de diensten die zij aan de samenwerking uitbesteedde. Een gemeente kan deelnemer van meerdere samenwerkingen zijn. |
| Informatiemodel | Samenwerking *registreert* Gebruik; Gebruik *is voor deelnemer* Gemeente, met Eigen gebruik; Gemeente *is deelnemer van* Samenwerking; Gebruik *betreft* een Dienst ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#105](../../bronduidingen/issues/105.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- [C8 Deelnemers van een samenwerking beheren](#c8-deelnemers-van-een-samenwerking-beheren)
- [C9 Gebruik voor deelnemers registreren](#c9-gebruik-voor-deelnemers-registreren)
- [C10 Gebruik van een samenwerking bekijken](#c10-gebruik-van-een-samenwerking-bekijken)
- [C11 Deelname aan een samenwerking beëindigen](#c11-deelname-aan-een-samenwerking-beëindigen)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 40 Koppelingen registreren

| Kenmerk | Waarde |
|---|---|
| PvE 40 | "Als gebruik-beheerder wil ik koppelingen kunnen registreren tussen applicaties en/of buitengemeentelijke voorzieningen, zodat ik kan zien over welke koppelingen data wordt gedeeld en de kennis over bestaande koppelingen kan worden gedeeld. Let op! Op dit moment worden koppelingen geregistreerd tussen pakketversie, registreren op versies geeft veel beheer en weinig extra inzicht" Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder registreert koppelingen tussen applicaties, of tussen een applicatie en een buitengemeentelijke voorziening uit de GEMMA, niet tussen versies. Per koppeling legt hij vast in welke richting gegevens gaan, via welke intermediair en welke gegevens (bedrijfsobjecten), en bij zijn gebruik welke standaard en welk protocol hij gebruikt ([41](#41-standaard-en-toelichting-bij-een-koppeling)). Een koppeling is gedeelde kennis zonder eigenaar: één object per combinatie van kanten, richting en intermediair, dat meer afnemers gebruiken. Een gebruik bewijst dat zij bestaat; de aanbieders van de gekoppelde applicaties en van de intermediair geven elk aan hoe zij haar ondersteunen, en kunnen een koppeling opvoeren die nog niemand gebruikt. |
| Informatiemodel | Applicatie *heeft interne koppeling met* Applicatie en *heeft externe koppeling met* Buitengemeentelijke voorziening, met Koppeling als relatieklasse; Koppeling met Richting, Koppelingstatus en Registratiebeheerder, regels R3, R10, R15, R16 en R17, *heeft aansluiting* Aansluiting, *loopt via* Softwareproduct en *wisselt uit* Bedrijfsobject; waardenlijst Ondersteuningsniveau ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)); Gebruik *betreft* een Koppeling ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)); Aanbieder *geeft ondersteuning aan* Koppeling, met Ondersteuningsniveau, en Koppeling *is geregistreerd door* Organisatie ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). Een koppeling tussen applicaties is een *bewuste afwijking van het GIV* ([GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), Conflicten 2). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#56](../../bronduidingen/issues/56.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- [C12 Koppeling kiezen](#c12-koppeling-kiezen)
- [C14 Nieuwe koppeling beschrijven](#c14-nieuwe-koppeling-beschrijven)
- [C15 Verkeerde koppeling vervangen](#c15-verkeerde-koppeling-vervangen)
- [C16 Signaal over een nieuwe koppeling bekijken](#c16-signaal-over-een-nieuwe-koppeling-bekijken)
- [C17 Ondersteuningsniveau geven](#c17-ondersteuningsniveau-geven)
- [C19 Koppeling opvoeren als aanbieder](#c19-koppeling-opvoeren-als-aanbieder)
- [C20 Ondersteuning intrekken](#c20-ondersteuning-intrekken)
- [C21 Conflict over een koppeling afhandelen](#c21-conflict-over-een-koppeling-afhandelen)
- [C22 Koppeling bekijken](#c22-koppeling-bekijken)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 41 Standaard en toelichting bij een koppeling

| Kenmerk | Waarde |
|---|---|
| PvE 41 | "Als gebruik-beheerder wil ik bij een koppeling kunnen aangeven of er gebruik wordt gemaakt van een standaard en een toelichting kunnen toevoegen, zodat ik kennis over de koppeling kan delen met collega's en andere gemeenten." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder geeft bij zijn gebruik van een koppeling aan of hij een standaard gebruikt, en welke standaardversies, met welk protocol en of hij ook gegevens buiten een standaard uitwisselt (maatwerk). Hij kan een toelichting bij zijn gebruik geven, ook als een aanbieder of VNG de toelichting van de koppeling zelf bijhoudt. Een aanbieder die een koppeling ondersteunt, legt per kant de aansluiting vast: protocol, ondersteunde standaardversies en maatwerk met een beschrijving. Collega's en andere gemeenten zien die kennis, met wat alleen in gebruik is naast wat aanbieders ondersteunen. |
| Informatiemodel | Aansluiting met Kant, Protocol, Maatwerk en Beschrijving maatwerk, *ondersteunt* Standaardversie, regel R17; Koppeling met Toelichting; Compliancy van een Softwareproduct met een Standaardversie ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)); Gebruik met Toelichting, dat Standaardversie *implementeert*, met Protocol en Maatwerk, regel R18 ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)); Buitengemeentelijke voorziening *realiseert* Standaard ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#55](../../bronduidingen/issues/55.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- [C13 Standaard bij het gebruik kiezen](#c13-standaard-bij-het-gebruik-kiezen)
- [C14 Nieuwe koppeling beschrijven](#c14-nieuwe-koppeling-beschrijven)
- [C17 Ondersteuningsniveau geven](#c17-ondersteuningsniveau-geven)
- [C18 Aansluiting vastleggen](#c18-aansluiting-vastleggen)
- [C22 Koppeling bekijken](#c22-koppeling-bekijken)
- [C32 Toelichting bij het gebruik geven](#c32-toelichting-bij-het-gebruik-geven)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 42 Statistieken over het eigen applicatieoverzicht

| Kenmerk | Waarde |
|---|---|
| PvE 42 | "Als gebruik-raadpleger wil ik statistieken kunnen zien over mijn pakketoverzicht en hoe dit zich verhoudt tot andere gemeenten, zodat ik mijn informatievoorziening kan verbeteren. Suggesties voor statistieken zijn: aantal pakketten met einde ondersteuning, pakketoverzichten die op het mijne lijken, voortgang van de cloudtransitie, aantal sterren, etc." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking ziet statistieken over het applicatieoverzicht van zijn organisatie en hoe het zich verhoudt tot andere gemeenten: onder meer het aantal gebruikte versies met einde ondersteuning, het aantal gebruikte applicaties dat niet meer leverbaar is, koppelingen met maatwerk tegenover standaarden, het aantal applicaties, diensten en koppelingen, en hosting in de VS tegenover Europa. Statistieken over de hele catalogus en voor aanbieders staan bij [Aanbod 20](aanbod.md#20-statistieken). |
| Informatiemodel | Gebruik *betreft versie* Softwareversie, met haar Ondersteuningsstatus, en Softwareproduct, met zijn Leverbaarheid; Gebruik (van een koppeling) *implementeert* Standaardversie, met Maatwerk; Gebruik met Hostingoptie, *draait op* Hostingdienst met Hostinglocatie (Hosting van gebruik) ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik); [GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#54](../../bronduidingen/issues/54.md) (goedgekeurd); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- [C30 Statistieken over het eigen applicatieoverzicht bekijken](#c30-statistieken-over-het-eigen-applicatieoverzicht-bekijken)

**Conflicten**

Geen.

**Open vragen**

Geen.

## Gebruik wensen

### 43 Advies met AI over het eigen landschap

| Kenmerk | Waarde |
|---|---|
| PvE 43 | "Als gebruik-raadpleger wil ik middels AI advisering op mijn applicatielandschap, opdat ik wordt geadviseerd in welke vervolgacties ik kan ondernemen (bijvoorbeeld een gezamenlijke inkoopactie,welke gemeente lijkt op mijn gemeente, advisering op passende pakketten voor onze organisatie, voor welke referentiecomponenten of functionaliteit ik nog geen pakketten heb , ..)" Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking krijgt met AI advies over het applicatieoverzicht van zijn organisatie en mogelijke vervolgacties, binnen wat hij in de catalogus mag zien. |
| Informatiemodel | Gebruik *wordt gebruikt voor* Referentieconcept en *betreft* een Softwareproduct ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)); Overeenkomst ([GIV-Gemeenten, Documentatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#53](../../bronduidingen/issues/53.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- [C31 Advies over het eigen applicatielandschap vragen (wens)](#c31-advies-over-het-eigen-applicatielandschap-vragen-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 44 Gegevens uitwisselen met externe bronnen

| Kenmerk | Waarde |
|---|---|
| PvE 44 | "Als gebruik-beheerder wil ik data over en weer kunnen bijwerken tussen de Softwarecatalogus en externe bronnen, zodat ik deze gegevens efficiënt kan beheren (bijvoorbeeld vanuit een CMDB)" Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder werkt de gegevens van het gebruik van zijn organisatie over en weer bij tussen de catalogus en een bronsysteem, zoals een CMDB: op het scherm met een bestand, of met een toepassing via de API's ([API 105](api.md#105-het-gebruik-lezen-via-een-besloten-api), [107](api.md#107-gebruik-registreren-via-een-besloten-api)). |
| Informatiemodel | Gebruik van een Afnemer, ook van een Koppeling ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — integratie |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#52](../../bronduidingen/issues/52.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- [C33 Gegevens uitwisselen via een bestand (wens)](#c33-gegevens-uitwisselen-via-een-bestand-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 45 Koppelingendiagram

| Kenmerk | Waarde |
|---|---|
| PvE 45 | "Als gebruik-raadpleger wil ik een diagram kunnen zien van informatiestromen tussen applicaties, inclusief gegevenskenmerken, zodat ik inzicht heb in deze stromen." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking ziet een diagram van de koppelingen in een applicatieoverzicht: de applicaties en buitengemeentelijke voorzieningen, de richting van de gegevens en welke gegevens worden uitgewisseld. |
| Informatiemodel | Koppeling met Richting, *heeft aansluiting* Aansluiting met Protocol, *loopt via* Softwareproduct en *wisselt uit* Bedrijfsobject ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#51](../../bronduidingen/issues/51.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- [C23 Koppelingendiagram bekijken (wens)](#c23-koppelingendiagram-bekijken-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 46 Applicaties beoordelen

| Kenmerk | Waarde |
|---|---|
| PvE 46 | "Als gebruik-beheerder wil ik aan pakketten een rating en/of testimonial (score) kunnen geven,  zodat andere (potentiele) gebruiker deze kunnen meenemen bij het maken van een keuze" Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder geeft een applicatie een rating of testimonial, die andere en toekomstige gebruikers meewegen bij hun keuze. |
| Informatiemodel | Geen: het GIV-Gemeenten kent geen beoordeling (zie Conflicten). Het GIV heeft een Review ([GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md)). |
| Type | Functioneel — registratie en raadplegen |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#49](../../bronduidingen/issues/49.md) (niet-goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- **O1** Een gebruik-beheerder kan aan applicaties een rating en/of testimonial geven ([PvE 46](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Andere en potentiële gebruikers zien de ratings en testimonials bij het maken van een keuze ([PvE 46](../../bronduidingen/documenten/pve-bijlage-1-2.md)).

**Conflicten**

- **Beoordelingen in de catalogus of extern.** Zie [Aanbod 18](aanbod.md#18-dienstverleners-beoordelen): het GIV-Gemeenten kent geen beoordeling, en het Archi-model noemt haar iets om extern te organiseren, het GIV (baseline) heeft een Review. Besluit: de wens blijft staan en wordt na de eerste oplevering uitgewerkt (besluit van de product owner, 2026-12-15; [todo](../../todo.md)).

**Open vragen**

Geen.

## Acceptatiecriteria

De eisen hierboven noemen elk hun criteria; hoe je een criterium leest, staat in de [Leeswijzer](../leeswijzer.md#criteria-in-clusters). De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../testdatabase/testdatabase.md) en de labels uit [UX-teksten](ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

Het *applicatieoverzicht* is al het gebruik van één gemeente of samenwerking, ook wat een samenwerking voor een gemeente registreerde. Alleen een gemeente of samenwerking heeft gebruik. Wat een gebruik-beheerder voor de eigen organisatie doet, kan een functioneel beheerder voor elke gemeente en samenwerking, behalve bij interne gegevens: die ziet hij niet.

### 1. Het applicatieoverzicht bijhouden (gebruik-beheerder; PvE 35, 36, 37, 41)

Dekt: [Applicaties toevoegen aan het applicatieoverzicht (35)](#35-applicaties-toevoegen-aan-het-applicatieoverzicht), [Contractinformatie (36)](#36-contractinformatie), [Alle informatie over de eigen applicaties (37)](#37-alle-informatie-over-de-eigen-applicaties), [Standaard en toelichting bij een koppeling (41)](#41-standaard-en-toelichting-bij-een-koppeling).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.2, §6.3; [#58](../../bronduidingen/issues/58.md) r3; [#59](../../bronduidingen/issues/59.md) r3; [#105](../../bronduidingen/issues/105.md) r5; [Gemeenschappelijk Informatiemodel voor Voorzieningen (CIM SWC 0.99)](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Archi-model Softwarecatalogus, werkbestand 2026-12-03 (tweede stand)](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md).

#### C1 Applicatie toevoegen

De gebruik-beheerder voegt een applicatie toe aan het applicatieoverzicht van de eigen organisatie:

- dat begint met één handeling, bij elke applicatie in een zoekresultaat, in een overzicht en op haar eigen pagina; systeemsoftware en een dienst *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))* voegt hij net zo toe;
- de applicatie en de aanbieder zijn dan ingevuld;
- heeft zijn organisatie al een gebruik van de applicatie, dan meldt de catalogus dat, en opent hij dat gebruik; een tweede is er niet, behalve na een herindeling ([Organisatie, C39](organisatie.md#c39-gebruik-kiezen-voor-de-nieuwe-gemeente));
- registreerde een samenwerking het gebruik voor zijn gemeente, dan waarschuwt de catalogus, en kan hij doorgaan;
- is de applicatie niet meer leverbaar, dan waarschuwt de catalogus, met de aanbieder, de datum en dat hij het gebruik toch kan registreren.

<dl><dd><small><em>Test</em>

- Ria: zoek Servicebus en zoek een manier om haar toe te voegen → Die is er niet.
- Pieter: voeg vanuit de zoekresultaten Zaaksysteem toe → Een melding dat Gemeente Oost het al gebruikt; je kunt dat gebruik openen.
- Wim: kies Gemeente West en voeg Belastingsysteem toe → Een waarschuwing dat Samenwerking Ring het al voor West registreerde; annuleer.
- Pieter: zoek Archiefpakket, toon ook wat niet meer leverbaar is, en voeg het toe → Archiefpakket en Leverancier Noord zijn ingevuld, met een waarschuwing dat Leverancier Noord het sinds 1 jaar niet meer levert en dat je het toch kunt registreren.

</small>
</dd></dl>

#### C2 Gebruik beschrijven

De gebruik-beheerder legt vast hoe zijn organisatie de software gebruikt:

- verplicht zijn de gebruiksstatus en waarvoor zij de software gebruikt: minstens één referentiecomponent bij een applicatie, minstens één technologiecomponent bij systeemsoftware, uit die waarvoor de aanbieder haar geschikt opgaf;
- de gebruiksstatus zegt of zijn organisatie de software gebruikt: Gepland, In gebruik of Niet meer in gebruik; bij Gepland en Niet meer in gebruik vult hij, als hij wil, een datum in;
- bij Niet meer in gebruik met een datum in de toekomst geldt de software tot die datum als in gebruik;
- verstrijkt de datum bij Gepland, dan blijft de gebruiksstatus Gepland, tot de gebruik-beheerder hem wijzigt;
- als hij wil, kiest hij contactpersonen, en de versies, om een upgrade te plannen: elke versie heeft een eigen status, Gepland, In productie, Uit te faseren of Uitgefaseerd, en als hij wil een datum;
- is de software niet meer in gebruik, dan worden al haar versies Uitgefaseerd *(automatisch)*; verder vergelijkt de catalogus de twee statussen niet;
- over een versie die Uitgefaseerd is, krijgt hij geen signalen over de ondersteuning; in de cijfers over de ondersteuning telt een versie mee als zij In productie of Uit te faseren is;
- kiest hij een versie met einde ondersteuning, dan waarschuwt de catalogus; de gebruiksstatus bepaalt hij altijd zelf;
- zonder versie hoeft hij bij een upgrade niets te wijzigen.

De titel van het formulier en van de pagina zegt wat het gebruik betreft: een applicatie, een koppeling of een dienst *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*.

<dl><dd><small><em>Test</em>

- Pieter: open bij Archiefpakket de keuzelijst van *Gebruikt voor* → Alleen Archiefbeheercomponent.
- Pieter: kies *Status van het gebruik* In gebruik en sla op zonder *Gebruikt voor* → Een foutmelding: kies er minstens één.
- Pieter: kies Archiefbeheercomponent, en bij *Versies in gebruik* 1.0 met *Status van de versie* In productie → Een waarschuwing dat versie 1.0 niet meer wordt ondersteund.
- Pieter: sla op → Archiefpakket staat in het applicatieoverzicht van Gemeente Oost, met In gebruik.
- Pieter: wijzig bij Belastingsysteem *Status van het gebruik* in In gebruik → Opgeslagen; er is geen veld voor een datum.
- Testrapport: een applicatie met versie 1.0 Uit te faseren en versie 2.0 Gepland, elk met een datum, blijft In gebruik; op Niet meer in gebruik met een datum in de toekomst telt zij tot die datum mee, en daarna zijn beide versies Uitgefaseerd.
- Systeemsoftware is nog niet te testen: in de GEMMA-release van 2026-10-02 zijn de technologiecomponenten in ontwikkeling, en zulke concepten toont de catalogus niet.

</small>
</dd></dl>

#### C3 BIV-classificatie vastleggen

De gebruik-beheerder schat bij een gebruik de beschikbaarheid, de integriteit en de vertrouwelijkheid in, elk als laag, midden of hoog. Andere gemeenten en samenwerkingen en VNG zien de classificatie.

<dl><dd><small><em>Test</em>

- Pieter: kies bij het gebruik van Zaaksysteem bij *BIV-classificatie: Beschikbaarheid* Hoog en sla op → Opgeslagen; de andere twee mogen leeg blijven.
- Wim: open in het applicatieoverzicht van Gemeente Oost het gebruik van Zaaksysteem → *BIV-classificatie: Beschikbaarheid* Hoog.

</small>
</dd></dl>

#### C4 Interne gegevens en documenten vastleggen

De gebruik-beheerder legt bij een gebruik vast wat niet in de andere gegevens past:

- een interne notitie;
- risico's voor informatiebeveiliging en privacy, en maatregelen;
- documenten, als link of als bestand; per document kiest hij of het gedeeld wordt of intern is. De standaardkeuze, het advies daarbij en met wie delen mag, volgen uit de soort document ([Beheren content en configuratie, C14](beheren-content-en-configuratie.md#c14-delen-per-soort-instellen)).

De notitie, de risico's, de maatregelen en de interne documenten ziet alleen de eigen organisatie. Al het andere van een gebruik zien ook andere gemeenten en samenwerkingen en VNG; voor een overeenkomst geldt Contractinformatie bekijken ([C6](#c6-contractinformatie-bekijken)). Dat geldt ook voor exports en API's.

<dl><dd><small><em>Test</em>

- Pieter: voeg bij het gebruik van Zaaksysteem een document toe, met *Documentnaam* Beheerplan Oost, *Soort document* Overig, een *Link* en *Delen met andere afnemers?* Ja → Het staat bij *Documenten*, naast DPIA Oost.
- Ria: open het gebruik van Zaaksysteem → Beide documenten, de *Interne notitie* en het risico.
- Wim: open in het applicatieoverzicht van Gemeente Oost het gebruik van Zaaksysteem → Beheerplan Oost; geen DPIA Oost, *Interne notitie*, risico of maatregel.
- Fatima: open hetzelfde gebruik → Hetzelfde als Wim.

</small>
</dd></dl>

#### C32 Toelichting bij het gebruik geven

De gebruik-beheerder geeft bij een gebruik van de eigen organisatie, als hij wil, een toelichting om kennis te delen met andere gemeenten en samenwerkingen, zoals een ervaring of een tip:

- dat kan bij software, bij een koppeling en bij een dienst *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*;
- bij een koppeling kan het altijd, ook als een aanbieder of VNG de toelichting van de koppeling zelf bijhoudt;
- aanbieders en bezoekers zien haar niet.

<dl><dd><small><em>Test</em>

- Pieter: vul bij het gebruik van Zaaksysteem bij *Toelichting op het gebruik* Overstap duurde drie maanden in en sla op → Opgeslagen.
- Vera: open in het applicatieoverzicht van Gemeente Oost het gebruik van Zaaksysteem → De *Toelichting op het gebruik* Overstap duurde drie maanden; geen *Interne notitie*.
- Pieter: vul bij je gebruik van koppeling 1 bij *Toelichting op het gebruik* Eerst getest met tien aanslagen in en sla op → Opgeslagen; de *Toelichting* van koppeling 1 zelf kun je niet wijzigen.
- Wim: open in het applicatieoverzicht van Gemeente Oost het gebruik van koppeling 1 → De *Toelichting op het gebruik* Eerst getest met tien aanslagen.
- Joost: open koppeling 1 → Die toelichting staat er niet.

</small>
</dd></dl>

#### C5 Overeenkomst vastleggen

De gebruik-beheerder legt, als hij wil, een overeenkomst vast voor een of meer gebruiken van software of een dienst van de eigen organisatie:

- te kiezen zijn de verwerkersovereenkomst en de dienstverleningsovereenkomst; bij een verwerkersovereenkomst is zijn organisatie de verwerkingsverantwoordelijke en de aanbieder de verwerker;
- verplicht zijn de overeenkomstnaam, het kenmerk, de soort, de status, de ingangsdatum en de aanbieder, en behalve bij In voorbereiding de datum van ondertekening;
- het kenmerk is uniek binnen zijn organisatie;
- als hij wil, vult hij de einddatum en de volgende beoordelingsdatum in, en voegt hij de ondertekende overeenkomst toe, als link of als bestand;
- hij kiest of hij haar deelt; de standaardkeuze, het advies daarbij en met wie delen mag, volgen uit de soort overeenkomst ([Beheren content en configuratie, C14](beheren-content-en-configuratie.md#c14-delen-per-soort-instellen));
- bij een raamovereenkomst voor meer gemeenten legt elke gemeente haar eigen overeenkomst vast;
- *latere oplevering:* de soorten Gebruiksrecht en Abonnement, de eenmalige en jaarlijkse kosten en de verlengingsopties.

<dl><dd><small><em>Test</em>

- Pieter: registreer bij het gebruik van Archiefpakket een overeenkomst, met *Overeenkomstnaam* Verwerking Archief, *Soort overeenkomst* Verwerkersovereenkomst, *Status van de overeenkomst* Van kracht, *Looptijd: Ingangsdatum* vandaag, *Aanbieder* Leverancier Noord en bij *Kenmerk* VWO-001, en sla op → Foutmeldingen: *Datum ondertekening* ontbreekt, en het kenmerk is al gebruikt. Bij *Delen met andere afnemers?* staat Nee.
- Pieter: vul bij *Kenmerk* VWO-002 in, bij *Datum ondertekening* vandaag, kies bij *Delen met andere afnemers?* Ja en sla op → Verwerking Archief staat bij *Overeenkomsten*.

</small>
</dd></dl>

#### C6 Contractinformatie bekijken

Wie een overeenkomst ziet, hangt af van of zij gedeeld is:

- een gedeelde overeenkomst zien gemeenten, samenwerkingen en VNG, voor zover de functioneel beheerder delen met hen toestaat voor die soort overeenkomst;
- een overeenkomst die niet gedeeld is, ziet alleen de organisatie die haar vastlegde;
- een leverancier of community ziet geen enkele overeenkomst, ook niet een waarbij zij zelf partij is.

<dl><dd><small><em>Test</em>

- Wim: open in het applicatieoverzicht van Gemeente Oost het gebruik van Archiefpakket → Verwerking Archief, met status en looptijd.
- Wim: open daar het gebruik van Zaaksysteem → Geen overeenkomst.
- Vera: open in het applicatieoverzicht van Gemeente Oost beide gebruiken → Alleen Verwerking Archief.
- Sanne: open Archiefpakket en klik op het aantal afnemers → Gemeente Oost, zonder overeenkomst.

</small>
</dd></dl>

#### C7 Gebruik verwijderen

De gebruik-beheerder verwijdert een gebruik van de eigen organisatie, bijvoorbeeld omdat het per vergissing is geregistreerd; gebruikt zijn organisatie de software niet meer, dan kiest hij de gebruiksstatus Niet meer in gebruik:

- vooraf noemt een waarschuwing wat mee vervalt: de documenten bij het gebruik, en de overeenkomsten en afgenomen diensten *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))* die alleen bij dit gebruik horen;
- een gebruik dat een samenwerking registreerde, verwijdert alleen de samenwerking.

<dl><dd><small><em>Test</em>

- Pieter: verwijder het gebruik van Archiefpakket → Een waarschuwing dat Verwerking Archief vervalt; annuleer.
- Wim: kies Gemeente West en verwijder in het applicatieoverzicht Belastingsysteem → Dat kan niet: Samenwerking Ring registreerde dit gebruik.

</small>
</dd></dl>

### 2. Registreren voor deelnemende gemeenten (gebruik-beheerder; PvE 39)

Dekt: [Een samenwerking registreert voor haar gemeenten (39)](#39-een-samenwerking-registreert-voor-haar-gemeenten).

Bronnen: [#105](../../bronduidingen/issues/105.md) r3, r5.

#### C8 Deelnemers van een samenwerking beheren

De gebruik-beheerder van een samenwerking kiest welke gemeenten deelnemer zijn:

- de deelname geldt direct, zonder bevestiging door de gemeente;
- de gebruik-beheerders van de gemeente krijgen een signaal in hun werkvoorraad als de samenwerking haar toevoegt of weghaalt;
- een gemeente kan deelnemer zijn van meer samenwerkingen;
- de functioneel beheerder kan de deelnemers van elke samenwerking wijzigen.

<dl><dd><small><em>Test</em>

- Wim: kies Samenwerking Ring en voeg bij *Deelnemende gemeenten* Gemeente Dal toe → Gemeente Oost, Gemeente West en Gemeente Dal.
- Daan: open de werkvoorraad → Een signaal dat Samenwerking Ring Gemeente Dal als deelnemer toevoegde.
- Fatima: open Samenwerking Ring → Je kunt *Deelnemende gemeenten* wijzigen.

</small>
</dd></dl>

#### C9 Gebruik voor deelnemers registreren

De gebruik-beheerder van een samenwerking registreert één gebruik, en kiest voor wie het geldt:

- alle deelnemers tegelijk, of elke deelnemer apart; andere gemeenten kan hij niet kiezen;
- of de samenwerking het zelf ook gebruikt;
- het gebruik staat in het applicatieoverzicht van de samenwerking, en in dat van elke gekozen gemeente;
- dat geldt ook voor een koppeling, en voor een uitbestede dienst, zoals applicatiebeheer door de samenwerking *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*;
- wordt een gemeente later deelnemer, dan voegt hij haar zelf toe aan het gebruik.

<dl><dd><small><em>Test</em>

- Wim: voeg voor Samenwerking Ring Servicebus toe, met *Status van het gebruik* In gebruik, bij *Gebruikt voor* Gemeentelijke servicebuscomponent en *Interne notitie* Beheer door Ring → Bij *Deelnemende gemeenten* zijn alleen Oost, West en Dal te kiezen.
- Wim: kies alle deelnemers en haal Gemeente West weer weg → Oost en Dal zijn gekozen.
- Wim: kies bij *Gebruikt de samenwerking dit zelf ook?* Ja en sla op → Servicebus staat in het applicatieoverzicht van Samenwerking Ring.
- Wim: wissel naar Gemeente West en open het applicatieoverzicht → Servicebus staat er niet in.
- Testrapport: een uitbestede dienst van de samenwerking staat in het applicatieoverzicht van de gekozen gemeente.

</small>
</dd></dl>

#### C10 Gebruik van een samenwerking bekijken

Een gemeente ziet in haar applicatieoverzicht wat een samenwerking voor haar registreerde, met de naam van de samenwerking:

- zij ziet ook de interne gegevens van dat gebruik; andere organisaties dan de samenwerking en de gekozen gemeenten zien die niet;
- zij kan het niet wijzigen of verwijderen;
- haar gebruik-beheerder kan de deelname aan dit ene gebruik beëindigen; het verdwijnt dan uit haar applicatieoverzicht, en de samenwerking krijgt een signaal in haar werkvoorraad.

<dl><dd><small><em>Test</em>

- Pieter: open het applicatieoverzicht van Gemeente Oost → Servicebus, met bij *Geregistreerd door* Samenwerking Ring.
- Pieter: open het gebruik van Servicebus → De *Interne notitie* Beheer door Ring; je kunt niets wijzigen.
- Wim: kies Gemeente West en open in het applicatieoverzicht van Samenwerking Ring het gebruik van Servicebus → Geen *Interne notitie*.
- Pieter: beëindig de deelname van Gemeente Oost aan dit gebruik → Servicebus staat niet meer in het applicatieoverzicht van Oost.
- Wim: kies Samenwerking Ring en open de werkvoorraad → Een signaal over Gemeente Oost en Servicebus; bij het gebruik staat Oost niet meer bij *Deelnemende gemeenten*.

</small>
</dd></dl>

#### C11 Deelname aan een samenwerking beëindigen

De gebruik-beheerder van een gemeente beëindigt haar deelname aan een samenwerking:

- dat geldt direct, en de samenwerking krijgt een signaal in haar werkvoorraad;
- wat de samenwerking voor de gemeente registreerde, verdwijnt uit het applicatieoverzicht van de gemeente, ook als de samenwerking of de functioneel beheerder de gemeente als deelnemer weghaalt; het gebruik van de samenwerking zelf blijft.

<dl><dd><small><em>Test</em>

- Daan: open het applicatieoverzicht van Gemeente Dal → Servicebus.
- Daan: beëindig de deelname aan Samenwerking Ring → Servicebus staat niet meer in het applicatieoverzicht van Dal.
- Wim: kies Samenwerking Ring en open de werkvoorraad → Een signaal dat Gemeente Dal geen deelnemer meer is.
- Wim: open het applicatieoverzicht van Samenwerking Ring → Servicebus staat er nog.

</small>
</dd></dl>

### 3. Een koppeling registreren (gebruik-beheerder; PvE 40, 41)

Dekt: [Koppelingen registreren (40)](#40-koppelingen-registreren), [Standaard en toelichting bij een koppeling (41)](#41-standaard-en-toelichting-bij-een-koppeling).

Bronnen: [#55](../../bronduidingen/issues/55.md) r3; [#56](../../bronduidingen/issues/56.md) r4.

Een koppeling verbindt applicaties, geen versies, en heeft geen eigenaar: zij is gedeelde kennis. Een gebruik-beheerder registreert dat zijn organisatie haar gebruikt; *betrokken* zijn de aanbieders van de applicatie links, de applicatie rechts en de intermediair.

#### C12 Koppeling kiezen

De gebruik-beheerder kiest welke koppeling zijn organisatie gebruikt:

- eerst de applicatie links, daarna rechts een andere applicatie of een buitengemeentelijke voorziening uit de GEMMA; links blijft op elk scherm links;
- dan de richting van de gegevens, en als die er is één intermediair: software die geschikt is voor een referentiecomponent of technologiecomponent die de GEMMA als intermediair aanwijst, zoals de Gemeentelijke servicebuscomponent;
- vóór het opslaan ziet hij de koppelingen die er al zijn tussen deze twee kanten, met richting, intermediair en ondersteuningsniveaus;
- er is één koppeling per combinatie van kanten, richting en intermediair, ook als links en rechts zijn omgewisseld; bestaat zij al, dan registreert hij zijn gebruik van die koppeling;
- is een applicatie niet meer leverbaar, dan krijgt hij dezelfde waarschuwing als bij Applicatie toevoegen ([C1](#c1-applicatie-toevoegen)).

<dl><dd><small><em>Test</em>

- Wim: registreer voor Gemeente West een koppeling, met links Belastingsysteem en rechts Zaaksysteem → Koppelingen 1 en 2, bij 2 met *Intermediair* Servicebus, en bij beide de ondersteuningsniveaus van Leverancier Noord en Leverancier Zuid.
- Wim: kies bij *Richting van de gegevens* Links, zonder *Intermediair* → Dit is koppeling 1; je kunt alleen je gebruik ervan registreren.
- Wim: kies koppeling 1 → Het formulier voor je gebruik van koppeling 1.

</small>
</dd></dl>

#### C13 Standaard bij het gebruik kiezen

De gebruik-beheerder legt vast hoe zijn organisatie de koppeling bouwde:

- hij kiest een of meer standaardversies, geeft aan dat er ook gegevens buiten een standaard worden uitgewisseld (maatwerk), of kiest *weet ik niet*; minstens één van deze is verplicht;
- als hij wil, kiest hij de protocollen;
- de keuzelijst toont per standaard haar versies, en eerst de standaardversies die de aansluitingen van de koppeling ondersteunen;
- heeft de koppeling geen aansluiting, dan toont zij de standaardversies die beide kanten ondersteunen, en met een intermediair die van elke kant; bij een buitengemeentelijke voorziening zijn dat de versies van de standaarden die zij volgens de GEMMA gebruikt;
- zijn die er niet, dan meldt de catalogus dat;
- elke andere standaardversie uit de GEMMA kan hij ook kiezen.

Hij houdt dit altijd zelf bij, ook als een aanbieder of VNG de gegevens van de koppeling bijhoudt.

<dl><dd><small><em>Test</em>

- Wim: kies bij koppeling 1 *Status van het gebruik* In gebruik en sla op → Een foutmelding: kies een standaard, maatwerk of weet ik niet.
- Wim: open *Standaarden* → Bovenaan StUF ZKN 3.10.
- Wim: kies StUF ZKN 3.10 en StUF BG 3.10, bij *Wisselt de koppeling ook gegevens uit die niet in een standaard zijn beschreven?* Ja en bij *Protocol* Webservice, en sla op → Koppeling 1 staat in het applicatieoverzicht van Gemeente West, met deze gegevens.
- Pieter: open bij je gebruik van koppeling 3 *Standaarden* → Een melding dat er geen standaardversie is die beide kanten ondersteunen.
- Pieter: zoek en kies BAG Extract 2.1, kies bij *Protocol* File-transfer en sla op → Opgeslagen.

</small>
</dd></dl>

#### C14 Nieuwe koppeling beschrijven

Bestaat de koppeling nog niet, dan registreert de gebruik-beheerder haar samen met zijn gebruik:

- verplicht zijn de kanten, de richting, de standaard zoals bij Standaard bij het gebruik kiezen ([C13](#c13-standaard-bij-het-gebruik-kiezen)) en de gebruiksstatus;
- als hij wil, kiest hij de bedrijfsobjecten die worden uitgewisseld, en schrijft hij een toelichting bij de koppeling;
- zijn organisatie houdt de bedrijfsobjecten en de toelichting bij, tot een betrokken aanbieder de koppeling ondersteunt;
- andere gemeenten en samenwerkingen zien de koppeling met haar toelichting, en kunnen haar ook gebruiken;
- welke organisatie haar registreerde, blijft vastgelegd *(automatisch)*.

<dl><dd><small><em>Test</em>

- Wim: registreer voor Gemeente West een koppeling, met links Burgerloket en rechts Zaaksysteem → Geen bestaande koppelingen.
- Wim: kies *Richting van de gegevens* Links en rechts, en open *Intermediair* → Alleen Servicebus.
- Wim: kies Servicebus, weet ik niet en *Status van het gebruik* In gebruik, vul bij de *Toelichting* van de koppeling Statusberichten in, en sla op → De koppeling staat in het applicatieoverzicht van West, met *Gegevens bijgehouden door* Afnemer.
- Pieter: open de koppeling Burgerloket–Zaaksysteem → De *Toelichting* Statusberichten; je kunt haar niet wijzigen.
- Bedrijfsobjecten zijn nog niet te testen: ze hebben in de GEMMA-release van 2026-10-02 geen status, en zulke concepten toont de catalogus niet.

</small>
</dd></dl>

#### C15 Verkeerde koppeling vervangen

Kanten, richting en intermediair wijzigt niemand, want zij bepalen welke koppeling het is. Klopt er een niet, dan registreert de gebruik-beheerder het gebruik van de juiste koppeling, en verwijdert hij dat van de verkeerde:

- gebruikt niemand een koppeling meer en ondersteunt geen aanbieder haar, dan verwijdert de catalogus haar, na een waarschuwing; het ondersteuningsniveau Niet ondersteund houdt haar niet in stand;
- wordt een dienst alleen voor die koppeling aangeboden, dan krijgt de aanbod-beheerder van de dienst een signaal in zijn werkvoorraad *(wens: [Aanbod 16](aanbod.md#16-diensten-bij-een-applicatie))*.

<dl><dd><small><em>Test</em>

- Pieter: registreer een koppeling met links Zaaksysteem, rechts LV-BAG en *Richting van de gegevens* Rechts, met weet ik niet en *Status van het gebruik* Gepland → Eerst zie je koppeling 3; na het opslaan staan beide in het applicatieoverzicht van Gemeente Oost.
- Pieter: wijzig bij de nieuwe koppeling de richting → Dat kan niet.
- Pieter: verwijder je gebruik van de nieuwe koppeling → Een waarschuwing dat de koppeling ook verdwijnt.
- Pieter: bevestig → Bij Zaaksysteem staat met LV-BAG alleen nog koppeling 3.
- Testrapport: het signaal over een dienst zonder koppeling.

</small>
</dd></dl>

### 4. Een koppeling ondersteunen (aanbod-beheerder en functioneel beheerder; PvE 40, 41)

Dekt: [Koppelingen registreren (40)](#40-koppelingen-registreren), [Standaard en toelichting bij een koppeling (41)](#41-standaard-en-toelichting-bij-een-koppeling).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12.

Een *ondersteuningsniveau* zegt wat een aanbieder voor de koppeling doet. Het is geen garantie: afspraken over nakoming horen in de overeenkomst tussen afnemer en aanbieder.

#### C16 Signaal over een nieuwe koppeling bekijken

Registreert een afnemer een nieuwe koppeling, dan krijgen de aanbod-beheerders van elke betrokken aanbieder een signaal in hun werkvoorraad, zonder de naam van de afnemer.

<dl><dd><small><em>Test</em>

- Sanne: open de werkvoorraad → Een signaal over de koppeling Burgerloket–Zaaksysteem; Gemeente West staat er niet bij.
- Daan: open de werkvoorraad → Hetzelfde signaal: Servicebus is de intermediair.

</small>
</dd></dl>

#### C17 Ondersteuningsniveau geven

De aanbod-beheerder van een betrokken aanbieder geeft aan hoe zijn organisatie de koppeling ondersteunt:

- één niveau per koppeling, met als hij wil een toelichting: Niet ondersteund, Werkt nu of Onderdeel van het product; bij elke waarde staat wat zij betekent;
- bij Werkt nu legt de catalogus de datum van bevestiging vast; bevestigt hij het later opnieuw, dan wordt het die datum;
- met Werkt nu of Onderdeel van het product is de koppeling aangeboden en publiek; de aanbieders die zo'n niveau geven, houden dan samen de aansluitingen, de bedrijfsobjecten en de toelichting van de koppeling bij, en de afnemer die haar registreerde niet meer;
- Niet ondersteund blijft zichtbaar, en verandert niet wie de gegevens bijhoudt.

Een aanbieder die niet betrokken is, ook een dienstverlener voor de koppeling, geeft geen ondersteuningsniveau.

<dl><dd><small><em>Test</em>

- Daan: geef bij koppeling 1 een ondersteuningsniveau → Dat kan niet: Gemeente Dal is niet betrokken.
- Daan: kies bij koppeling 2 *Ondersteuningsniveau* Niet ondersteund → Opgeslagen; *Gegevens bijgehouden door* is nog Aanbieder.
- Joost: bevestig Werkt nu bij koppeling 2 opnieuw → De datum van bevestiging is vandaag.
- Sanne: open bij de koppeling Burgerloket–Zaaksysteem *Ondersteuningsniveau* → Drie waarden, elk met uitleg.
- Sanne: kies Werkt nu en sla op → Een foutmelding: leg voor elke kant de aansluiting vast.

</small>
</dd></dl>

#### C18 Aansluiting vastleggen

Wie een koppeling ondersteunt met Werkt nu of Onderdeel van het product, legt vast hoe zij aansluit:

- zonder intermediair één aansluiting voor beide kanten samen, met een intermediair één per kant, ook voor de kant van een buitengemeentelijke voorziening;
- per aansluiting minstens één standaardversie of maatwerk, en bij maatwerk een beschrijving; als hij wil ook de protocollen;
- de keuzelijst toont eerst de standaardversies die de software aan die kant ondersteunt, of bij een buitengemeentelijke voorziening die van haar standaarden; elke andere standaardversie uit de GEMMA kan ook;
- de standaardversies en protocollen die afnemers bij hun gebruik opgaven, kan hij overnemen;
- elke aanbieder die de koppeling ondersteunt, voegt een standaardversie toe of haalt haar weg, zonder akkoord van de andere;
- haalt hij er een weg, dan krijgen de afnemers die haar gebruiken en de andere betrokken aanbieders een signaal in hun werkvoorraad; het gebruik verandert niet.

Een andere aanbieder, en ook een afnemer of VNG, legt geen aansluiting vast.

<dl><dd><small><em>Test</em>

- Sanne: kies bij Burgerloket–Zaaksysteem voor de kant Links maatwerk, zonder beschrijving, en voor de kant Rechts StUF ZKN 3.10 → Een foutmelding bij *Beschrijving van het maatwerk*.
- Sanne: vul Statusberichten in eigen formaat in en sla op → *Status van de koppeling* ook Aangeboden, en *Gegevens bijgehouden door* Aanbieder.
- Wim: wijzig de *Toelichting* van Burgerloket–Zaaksysteem → Dat kan niet meer.
- Joost: open de aansluiting van koppeling 1 → StUF BG 3.10 en Webservice staan klaar om over te nemen, zonder de naam van een afnemer.
- Joost: voeg StUF BG 3.10 toe, haal StUF ZKN 3.10 weg en sla op → Opgeslagen.
- Wim: kies Gemeente West en open de werkvoorraad → Een signaal dat koppeling 1 StUF ZKN 3.10 niet meer ondersteunt; bij je gebruik staat zij nog.
- Sanne: open de werkvoorraad → Hetzelfde signaal, zonder de naam van een afnemer.

</small>
</dd></dl>

#### C19 Koppeling opvoeren als aanbieder

De aanbod-beheerder voert een koppeling op die nog niemand gebruikt:

- zijn organisatie is betrokken: zij is aanbieder van de applicatie links, de applicatie rechts of de intermediair;
- hij kiest haar zoals in Koppeling kiezen ([C12](#c12-koppeling-kiezen)); bestaat zij al, dan geeft hij daar zijn ondersteuningsniveau;
- hij geeft meteen Werkt nu of Onderdeel van het product, met de aansluitingen.

<dl><dd><small><em>Test</em>

- Joost: voer een koppeling op met links Zaaksysteem en rechts LV-BAG → Dat kan niet: geen van beide is van Leverancier Zuid.
- Joost: voer een koppeling op met links Belastingsysteem, rechts LV-BAG en *Richting van de gegevens* Links, en open *Ondersteuningsniveau* → Alleen Werkt nu en Onderdeel van het product.
- Joost: kies Onderdeel van het product en BAG Extract 2.1 en sla op → Opgeslagen.
- Bezoeker: open Belastingsysteem → Ook de koppeling met LV-BAG, met *Status van de koppeling* Aangeboden.

</small>
</dd></dl>

#### C20 Ondersteuning intrekken

De aanbod-beheerder trekt het ondersteuningsniveau van zijn organisatie in, of wijzigt het in Niet ondersteund. Ondersteunt daarna geen enkele aanbieder de koppeling nog:

- dan is zij niet meer aangeboden en niet meer publiek;
- registreerde een afnemer haar, dan houdt die afnemer de bedrijfsobjecten en de toelichting weer bij; anders VNG;
- de aansluitingen blijven te zien; niemand wijzigt ze, tot een aanbieder de koppeling weer ondersteunt;
- gebruikt ook niemand haar, dan verdwijnt zij, zoals bij Verkeerde koppeling vervangen ([C15](#c15-verkeerde-koppeling-vervangen)).

<dl><dd><small><em>Test</em>

- Joost: trek het ondersteuningsniveau bij Belastingsysteem–LV-BAG in → Een waarschuwing dat de koppeling verdwijnt.
- Joost: bevestig → Bij Belastingsysteem staat geen koppeling met LV-BAG meer.
- Sanne: kies bij Burgerloket–Zaaksysteem Niet ondersteund → *Gegevens bijgehouden door* Afnemer.
- Wim: kies Gemeente West en wijzig de *Toelichting* van Burgerloket–Zaaksysteem → Opgeslagen; de aansluitingen staan er nog.
- Bezoeker: open Zaaksysteem → Burgerloket–Zaaksysteem staat er niet bij.
- Testrapport: ondersteunt geen aanbieder meer een koppeling die een aanbieder opvoerde en een afnemer gebruikt, dan houdt VNG haar bij.

</small>
</dd></dl>

#### C21 Conflict over een koppeling afhandelen

Zijn betrokken aanbieders het oneens over de gegevens van een koppeling, of een aanbieder en de afnemers die haar gebruiken, dan neemt de functioneel beheerder haar over:

- VNG houdt dan de bedrijfsobjecten en de toelichting bij; de aansluitingen blijven bij de aanbieders die haar ondersteunen;
- na het afhandelen geeft hij de koppeling terug.

<dl><dd><small><em>Test</em>

- Fatima: kies bij koppeling 1 *Gegevens bijgehouden door* VNG, en wijzig de *Toelichting* → Opgeslagen.
- Sanne: open koppeling 1 → De *Toelichting* is niet te wijzigen, de aansluiting wel.
- Fatima: geef koppeling 1 terug → *Gegevens bijgehouden door* Aanbieder.

</small>
</dd></dl>

### 5. Koppelingen bekijken (iedereen; PvE 40, 41, 45 (wens))

Dekt: [Koppelingen registreren (40)](#40-koppelingen-registreren), [Standaard en toelichting bij een koppeling (41)](#41-standaard-en-toelichting-bij-een-koppeling), [Koppelingendiagram (45, wens)](#45-koppelingendiagram).

Bronnen: [#51](../../bronduidingen/issues/51.md).

#### C22 Koppeling bekijken

Iedereen die een koppeling mag zien, ziet hoe zij werkt en wie haar ondersteunt:

- per betrokken aanbieder het ondersteuningsniveau met de toelichting, en bij Werkt nu de datum; ook Niet ondersteund; zonder niveau staat er *geen uitspraak*;
- per kant de aansluiting: protocollen, standaardversies, en maatwerk met de beschrijving; zonder aansluiting staat er *niets bekend*;
- apart daarvan de standaardversies, de protocollen en het maatwerk die alleen in gebruik zijn, elk met het aantal afnemers; hun namen ziet alleen wie het gebruik van anderen mag zien.

<dl><dd><small><em>Test</em>

- Bezoeker: open koppeling 2 → Leverancier Noord Onderdeel van het product, Leverancier Zuid Werkt nu met de datum van vandaag, Gemeente Dal Niet ondersteund.
- Bezoeker: bekijk daar de aansluitingen → Links StUF ZKN 3.10, rechts Betalen en invorderen services 1.0, beide met Webservice.
- Bezoeker: open koppeling 1 → De aansluiting heeft API en StUF BG 3.10; alleen in gebruik zijn StUF ZKN 3.10, Webservice en maatwerk, elk met 1 afnemer, zonder naam.
- Ria: open koppeling 1 → Bij wat alleen in gebruik is, staat Gemeente West.
- Wim: open koppeling 3 → Leverancier Noord geen uitspraak, de aansluiting niets bekend, en alleen in gebruik BAG Extract 2.1 en File-transfer, door Gemeente Oost.

</small>
</dd></dl>

#### C23 Koppelingendiagram bekijken (wens)

Een gebruiker van een gemeente of samenwerking ziet de koppelingen van een applicatieoverzicht als diagram, van de eigen organisatie en van een andere:

- de applicaties en buitengemeentelijke voorzieningen, met een pijl in de richting van de gegevens;
- bij elke pijl de bedrijfsobjecten en de protocollen van de aansluitingen; is er geen aansluiting, dan de protocollen van het gebruik;
- een koppeling met een intermediair is één stroom tussen de twee kanten, met de intermediair als label.

<dl><dd><small><em>Test</em>

- Ria: open het koppelingendiagram van Gemeente Oost → Een pijl van Zaaksysteem naar Belastingsysteem met API, en een van LV-BAG naar Zaaksysteem met File-transfer.
- Ria: open het koppelingendiagram van Gemeente West → Onder meer één stroom in twee richtingen tussen Burgerloket en Zaaksysteem, met het label Servicebus.

</small>
</dd></dl>

### 6. Gebruik vinden en vergelijken (gebruikers van gemeenten, samenwerkingen en VNG; PvE 31, 32, 33, 34)

Dekt: [Het eigen applicatieoverzicht filteren (31)](#31-het-eigen-applicatieoverzicht-filteren), [Zoeken en filteren in al het gebruik (32)](#32-zoeken-en-filteren-in-al-het-gebruik), [Gluren bij de buren (33)](#33-gluren-bij-de-buren), [Afnemers en vergelijkbare applicaties bij een applicatie (34)](#34-afnemers-en-vergelijkbare-applicaties-bij-een-applicatie).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#19](../../bronduidingen/issues/19.md) r3, r6; [#20](../../bronduidingen/issues/20.md) r3; [#105](../../bronduidingen/issues/105.md) r5.

Een *afnemer* telt overal hetzelfde: zij heeft een bevestigd gebruik dat In gebruik is, of Niet meer in gebruik met een datum in de toekomst, of een samenwerking registreerde dat voor haar. De samenwerking telt zelf alleen mee als zij het ook zelf gebruikt, en een gemeente telt één keer.

#### C24 Applicatieoverzicht filteren

Wie een applicatieoverzicht ziet, filtert het tot de lijst die hij nodig heeft, ook om te plotten of te exporteren. Er zijn filters op:

- referentiecomponent waarvoor de software wordt gebruikt, en aanbieder;
- gebruiksstatus, en per gebruikte versie haar status en ondersteuningsstatus;
- soort gebruik: applicatie, koppeling of dienst *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*;
- samenwerking die het gebruik registreerde;
- hostingoptie en hostinglocatie *(wens: [Aanbod 15](aanbod.md#15-waar-een-gebruikte-applicatie-draait))*;
- afgenomen dienst: de applicaties waarvoor zij wordt afgenomen, en omgekeerd *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*.

<dl><dd><small><em>Test</em>

- Ria: open het applicatieoverzicht van Gemeente Oost → Zaaksysteem, Belastingsysteem, Archiefpakket, en koppelingen 1 en 3.
- Ria: filter bij de ondersteuning van de versie op Einde ondersteuning → Archiefpakket.
- Ria: haal dat filter weg en filter bij *Hostinglocatie* op Nederland → Zaaksysteem.
- Wim: open het applicatieoverzicht van Gemeente West en filter op Samenwerking Ring → Belastingsysteem.

</small>
</dd></dl>

#### C25 Zoeken in al het gebruik

Een gebruiker van een gemeente, samenwerking of VNG zoekt in het gebruik van alle gemeenten en samenwerkingen:

- het resultaat is de gebruikte software, met per applicatie de afnemers en hun contactpersoon;
- er zijn dezelfde filters als in het applicatieoverzicht, en ook op afnemer, op haar soort organisatie en op de samenwerking waarvan zij deelnemer is.

<dl><dd><small><em>Test</em>

- Ria: zoek in al het gebruik op Zaaksysteem → Gemeente Oost met Pieter Bakker, en Gemeente West met Wim Maas.
- Ria: haal de zoekterm weg en filter bij *Soort organisatie* op Samenwerking → Belastingsysteem en Servicebus, van Samenwerking Ring.
- Vera: zoek in al het gebruik op Burgerloket → Gemeente West.

</small>
</dd></dl>

#### C26 Applicatieoverzicht van een andere organisatie bekijken

Een gebruiker van een gemeente, samenwerking of VNG opent het applicatieoverzicht van een andere gemeente of samenwerking, vanuit het overzicht van afnemers of vanuit de afnemers van een applicatie:

- het heeft dezelfde filters als het eigen applicatieoverzicht;
- bij elk gebruik staat de contactpersoon, met zijn contactgegevens, om kennis te delen;
- heeft een gebruik geen contactpersoon, dan staan er de contactpersonen van de organisatie.

<dl><dd><small><em>Test</em>

- Ria: open het applicatieoverzicht van Gemeente West → Zaaksysteem, Burgerloket, Belastingsysteem, koppeling 1 en Burgerloket–Zaaksysteem.
- Ria: filter het op Mijngemeentecomponent → Burgerloket.
- Ria: open het gebruik van Burgerloket → Wim Maas, met `wim@test.example`.
- Wim: open in het applicatieoverzicht van Gemeente Oost het gebruik van koppeling 3 → Pieter Bakker, als contactpersoon van Gemeente Oost.

</small>
</dd></dl>

#### C27 Vergelijkbare gemeenten vinden

De gebruiker ziet welke gemeenten en samenwerkingen het meest op de eigen organisatie lijken:

- hij kiest waarop hij vergelijkt: al het gebruik, of alleen software, koppelingen of diensten *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*; zonder keuze is het al het gebruik;
- per organisatie staan er een percentage en de aantallen: wat in beide applicatieoverzichten staat, gedeeld door wat in minstens één van beide staat; alleen bevestigd gebruik dat In gebruik is, telt mee;
- de meest vergelijkbare staat bovenaan, en wie niets deelt, staat er niet bij;
- hij filtert op samenwerking, en opent vanuit de lijst een applicatieoverzicht.

<dl><dd><small><em>Test</em>

- Ria: open de vergelijkbare gemeenten van Gemeente Oost → Gemeente West met 29% (2 van 7) en Samenwerking Ring met 20% (1 van 5).
- Ria: vergelijk alleen op software → Gemeente West met 50% (2 van 4) en Samenwerking Ring met 25% (1 van 4).
- Ria: vergelijk alleen op koppelingen → Niemand: Gemeente Oost deelt geen koppeling die in gebruik is.
- Ria: vergelijk weer op al het gebruik en filter op deelnemers van Samenwerking Ring → Alleen Gemeente West.

</small>
</dd></dl>

#### C28 Afnemers van een applicatie bekijken

Bij een applicatie staat hoeveel afnemers zij heeft. Een gebruiker van een gemeente, samenwerking of VNG klikt door:

- hij ziet de namen van de afnemers, met de contactpersoon van hun gebruik;
- gebruikt een gemeente haar via een samenwerking, dan staat de naam van de samenwerking erbij;
- apart daarvan ziet hij, zonder dat zij meetellen: wie haar gepland heeft of niet meer gebruikt, en de gebruiken die een aanbieder voorstelde en die nog niet zijn bevestigd.

Een bezoeker ziet alleen het aantal.

<dl><dd><small><em>Test</em>

- Bezoeker: open Belastingsysteem → 2 afnemers, zonder namen.
- Ria: klik bij Belastingsysteem op het aantal → Gemeente Oost met Pieter Bakker, en Gemeente West via Samenwerking Ring; Samenwerking Ring telt zelf niet mee.
- Daan: stel het gebruik van Servicebus voor aan Gemeente Oost, en voeg Zaaksysteem toe aan het applicatieoverzicht van Gemeente Dal, met Generiek zaakafhandelcomponent en *Status van het gebruik* Gepland → Beide zijn opgeslagen.
- Ria: klik bij Servicebus op het aantal → 1 afnemer, Samenwerking Ring; apart het voorstel aan Gemeente Oost.
- Ria: klik bij Zaaksysteem op het aantal → 2 afnemers, Gemeente Oost en Gemeente West; apart Gemeente Dal, met Gepland.
- Testrapport: een gemeente met een eigen gebruik en een gebruik via een samenwerking telt één keer.

</small>
</dd></dl>

#### C29 Vergelijkbare applicaties bekijken

Een gebruiker van een gemeente, samenwerking of VNG ziet bij een applicatie welke andere voor dezelfde referentiecomponenten zijn:

- de applicatie met de meeste dezelfde referentiecomponenten staat bovenaan;
- het gaat om de referentiecomponenten waarvoor afnemers een applicatie gebruiken; heeft zij geen afnemer, dan om die waarvoor de aanbieder haar geschikt opgaf;
- hij kiest vanuit de lijst applicaties om naast elkaar te zetten *(wens: [Aanbod 21](aanbod.md#21-applicaties-vergelijken))*.

<dl><dd><small><em>Test</em>

- Ria: open Burgerloket → Bij de vergelijkbare applicaties Afsprakenmodule.
- Ria: kies Burgerloket en Afsprakenmodule om te vergelijken → Ze staan naast elkaar.
- Testrapport: de volgorde bij applicaties met een verschillend aantal gedeelde referentiecomponenten.

</small>
</dd></dl>

### 7. Inzicht in het eigen applicatieoverzicht (gebruikers van gemeenten en samenwerkingen; PvE 42, 43 (wens))

Dekt: [Statistieken over het eigen applicatieoverzicht (42)](#42-statistieken-over-het-eigen-applicatieoverzicht), [Advies met AI over het eigen landschap (43, wens)](#43-advies-met-ai-over-het-eigen-landschap).

Bronnen: [#53](../../bronduidingen/issues/53.md); [#54](../../bronduidingen/issues/54.md) r6.

#### C30 Statistieken over het eigen applicatieoverzicht bekijken

De gebruiker ziet cijfers over het applicatieoverzicht van de eigen organisatie, elk naast het landelijke gemiddelde en het gemiddelde van de vergelijkbare gemeenten:

- het aantal applicaties, koppelingen en diensten *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*;
- hoe vaak een gebruikte versie einde ondersteuning heeft, met daarnaast het aantal gebruiken zonder versie;
- hoeveel gebruikte applicaties niet meer leverbaar zijn, ook zonder versie;
- het aantal koppelingen met een standaard en het aantal met maatwerk; een koppeling met beide telt bij beide, en een koppeling met *weet ik niet* bij geen van beide;
- de overgang naar de cloud: het aantal applicaties per hostingoptie, en per hostinglocatie in de Verenigde Staten, in de EU en in een ander land buiten de EU; een hostinglocatie die de functioneel beheerder toevoegt, telt apart; met meer dan één hostinglocatie telt zij als *meerdere*, en on-premises telt apart *(wens: [Aanbod 15](aanbod.md#15-waar-een-gebruikte-applicatie-draait))*.

Een gebruik telt mee als het bevestigd en In gebruik is. Het landelijke gemiddelde is dat van alle gemeenten en samenwerkingen met minstens één zo'n gebruik, het andere dat van de tien meest vergelijkbare, gemeten over al het gebruik *(automatisch)*.

<dl><dd><small><em>Test</em>

- Ria: bekijk de aantallen van Gemeente Oost → 3 applicaties en 1 koppeling: koppeling 1 is gepland, en Servicebus is alleen voorgesteld.
- Ria: bekijk het aantal applicaties naast dat van anderen → Landelijk gemiddeld 2,7 en bij vergelijkbare gemeenten 2,5.
- Ria: bekijk de ondersteuning en de leverbaarheid → 1 keer einde ondersteuning en 1 applicatie die niet meer leverbaar is, beide Archiefpakket.
- Ria: bekijk de hosting → 1 applicatie met SaaS, in de EU.
- Wim: kies Gemeente West en bekijk de koppelingen → 1 met een standaard en 1 met maatwerk, beide koppeling 1; Burgerloket–Zaaksysteem telt bij geen van beide.

</small>
</dd></dl>

#### C31 Advies over het eigen applicatielandschap vragen (wens)

De gebruiker vraagt AI om advies over het applicatielandschap van de eigen organisatie en de stappen die hij kan zetten, zoals:

- een gezamenlijke inkoop, met wie en waarvoor;
- welke gemeente op de zijne lijkt, volgens Vergelijkbare gemeenten vinden ([C27](#c27-vergelijkbare-gemeenten-vinden));
- applicaties die bij zijn organisatie passen;
- de referentiecomponenten waarvoor zijn organisatie nog geen applicatie gebruikt.

<dl><dd><small><em>Test</em>

- Ria: vraag welke gemeente het meest op Gemeente Oost lijkt → Gemeente West.
- Ria: vraag voor welke referentiecomponenten Gemeente Oost nog geen applicatie heeft → Onder meer Mijngemeentecomponent, niet Archiefbeheercomponent.

</small>
</dd></dl>

### 8. Uitwisselen met een bronsysteem (gebruik-beheerder; PvE 44 (wens))

Dekt: [Gegevens uitwisselen met externe bronnen (44, wens)](#44-gegevens-uitwisselen-met-externe-bronnen).

Bronnen: [#52](../../bronduidingen/issues/52.md).

#### C33 Gegevens uitwisselen via een bestand (wens)

De gebruik-beheerder wisselt het applicatieoverzicht van de eigen organisatie uit met een bronsysteem, zoals een CMDB, door op het scherm een bestand te downloaden en te uploaden, zonder API:

- hij downloadt het applicatieoverzicht, en uploadt een bestand uit het bronsysteem met dezelfde kolomnamen, beide in Excel of CSV;
- het bestand hoeft niet alle kolommen en regels te hebben: wat er niet in staat, blijft in de catalogus zoals het was;
- een regel zonder Object ID herkent de catalogus aan de naam van de software en de aanbieder, of bij een koppeling aan de kanten, de richting en de intermediair; heeft zijn organisatie er nog geen gebruik van, dan wordt het een nieuw gebruik;
- kent de catalogus de software of koppeling niet, dan is dat een fout;
- een gebruik waarvan een verplicht gegeven ontbreekt, wordt opgeslagen als onvolledig, en vooraf ziet hij wat er ontbreekt.

Voor de rest gaat het uploaden zoals Spreadsheet importeren ([Aanbod vinden C13](aanbod.md#c13-spreadsheet-importeren-wens)): vooraf zien wat er verandert, en bij een fout wordt niets verwerkt.

<dl><dd><small><em>Test</em>

- Pieter: download het applicatieoverzicht van Gemeente Oost als CSV → Een bestand met onder meer Zaaksysteem, Belastingsysteem en koppeling 3.
- Pieter: maak een CSV-bestand met alleen de kolommen voor de software, de aanbieder en *Status van het gebruik*, met Belastingsysteem van Leverancier Zuid, In gebruik, en Applicatie Onbekend van Leverancier Zuid, In gebruik; upload het → Een foutmelding bij Applicatie Onbekend; er is niets verwerkt.
- Pieter: vervang in het bestand Applicatie Onbekend door Burgerloket van Leverancier Ver en upload het → Vooraf zie je 1 wijziging, bij Belastingsysteem, en 1 nieuw gebruik, waarbij *Gebruikt voor* ontbreekt.
- Pieter: bevestig → Belastingsysteem is In gebruik, met nog dezelfde versie; Burgerloket staat in het applicatieoverzicht, met de markering onvolledig; Zaaksysteem is niet gewijzigd.

</small>
</dd></dl>

## Wijzigingen

| Datum | Eis | Wijziging | Reden |
|---|---|---|---|
| 2026-12-17 | [31](#31-het-eigen-applicatieoverzicht-filteren)–[37](#37-alle-informatie-over-de-eigen-applicaties), [42](#42-statistieken-over-het-eigen-applicatieoverzicht) | Een gebruik is Gepland, In gebruik of Niet meer in gebruik; elke versie heeft een eigen status met datum, om een upgrade te plannen. Wie In gebruik is, telt als afnemer. | Besluit van de redacteur, 2026-12-17; zoals bij een aanbieder beantwoorden applicatie en versie elk een eigen vraag. |
| 2026-12-17 | [35](#35-applicaties-toevoegen-aan-het-applicatieoverzicht), [36](#36-contractinformatie), [37](#37-alle-informatie-over-de-eigen-applicaties) | De eerste oplevering kent de verwerkersovereenkomst en de dienstverleningsovereenkomst, met kenmerk, status, ondertekening en beoordelingsdatum; contracten en prijzen volgen later. Delen heeft een standaardkeuze en een advies per soort, die VNG instelt. Na een herindeling mag dezelfde applicatie dubbel in het overzicht staan. | Besluiten van de product owner en de redacteur, 2026-12-17. |
