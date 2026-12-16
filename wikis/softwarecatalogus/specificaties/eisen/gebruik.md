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
bijgewerkt: 2026-12-15
---

# Gebruik

Specificaties voor de functionaliteitgroepen *Gebruik* (eisen 31–42) en *Gebruik wensen* (43–46) van het PvE. Uitleg: [Leeswijzer](../leeswijzer.md). Organisaties en hun deelname staan in [Organisatie](organisatie.md), het aanbod waaruit een afnemer kiest in [Aanbod](aanbod.md).

## Proces

Swimlane van het proces rond het gebruik, met per taak de PvE-eis. Bron van de plaat: [gebruik-proces.bpmn](../processen/gebruik-proces.bpmn). De taken *Gebruik voorstellen* en *Applicatie opvoeren namens de aanbieder* horen bij [Aanbod](aanbod.md) (8 en 10).

![Swimlane: gebruik](../processen/gebruik-proces.svg)

## Bronnen

Wat elke bron hier levert (zie de [Leeswijzer](../leeswijzer.md#bronnen)):

- [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik): een gebruik dat een applicatie, dienst of koppeling *betreft*, met de versie als optie, een gebruiksstatus met datum, de referentieconcepten waarvoor het *wordt gebruikt*, een contactpersoon en overeenkomsten; koppelingen tussen applicaties of met een buitengemeentelijke voorziening; gebruik dat *is voor deelnemer* van een samenwerking.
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
| [44](#44-gegevens-uitwisselen-met-externe-bronnen) | Gegevens uitwisselen met externe bronnen | Exporteren en importeren externe bronnen (CMDB) | Wens | bestaand | baseline |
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

- **O1** Een gebruik-raadpleger kan zijn applicatieoverzicht filteren op meerdere eigenschappen ([PvE 31](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Het gefilterde overzicht is een overzichtelijke lijst die hij kan plotten op architectuurplaten of kan exporteren ([PvE 31](../../bronduidingen/documenten/pve-bijlage-1-2.md)). Exporteren naar een spreadsheet: zie [Aanbod 12a](aanbod.md#12a-exporteren-naar-een-spreadsheet) (de export bevat wat op dat moment is gefilterd); plotten op een view en de AMEFF-export horen bij Referentiearchitectuur (PvE 72, 77).
- **O3** Hij kan producten filteren die tot een samenwerkingsverband behoren ([PvE 31](../../bronduidingen/documenten/pve-bijlage-1-2.md)): het gebruik dat een samenwerking voor de gemeente registreerde ([39](#39-een-samenwerking-registreert-voor-haar-gemeenten)), per samenwerking.
- **O4** Er zijn filters op referentiecomponent (waarvoor de applicatie wordt gebruikt), aanbieder, status van het gebruik, hostingoptie en hostinglocatie (*draait op*, [Aanbod 15](aanbod.md#15-waar-een-gebruikte-applicatie-draait)), status van de softwareversie (einde ondersteuning), soort gebruik (applicatie, dienst, koppeling) en afgenomen diensten (*is afgenomen voor*, [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren): de applicaties waarvoor een dienst wordt afgenomen, of de diensten bij een applicatie; besluit van de redacteur, 2026-12-13). Het filter op samenwerking: zie hierboven.
- **O5** Het applicatieoverzicht bevat het gebruik van één gemeente of samenwerking; het gebruik van alle afnemers is [32](#32-zoeken-en-filteren-in-al-het-gebruik) *(afgeleid: PvE 31 spreekt van "mijn pakketoverzicht", PvE 32 van "alle gebruikte pakketten")*.
- **O6** Het applicatieoverzicht van een gemeente bevat ook het gebruik dat een samenwerking voor haar registreerde ([39](#39-een-samenwerking-registreert-voor-haar-gemeenten)) *(afgeleid: PvE 39 laat een samenwerking applicaties opvoeren "zodat deze gemeenten een volledig applicatieportfolio hebben")*.
- **O7** De gebruik-beheerder, de gebruik-raadpleger en de functioneel beheerder filteren het applicatieoverzicht van hun organisatie; de autorisatiematrix van het [document](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (§12) is daarop bijgewerkt in [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten).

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

- **O1** Een gebruik-raadpleger kan zoeken en filteren in alle gebruikte applicaties, zodat hij inzicht krijgt in wat andere gemeenten gebruiken en referenties kan vinden voor het stellen van vragen ([PvE 32](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Bij een gevonden applicatie ziet hij welke afnemers haar gebruiken, met hun contactpersoon ([34](#34-afnemers-en-vergelijkbare-applicaties-bij-een-applicatie)) *(afgeleid: "referenties ... voor het stellen van vragen" zijn afnemers die hij kan benaderen)*.
- **O3** Er zijn dezelfde filters als bij het eigen applicatieoverzicht ([31](#31-het-eigen-applicatieoverzicht-filteren)), en daarnaast op de afnemer, haar soort organisatie en de samenwerkingen waarvan zij deelnemer is.
- **O4** Er zijn twee ingangen op dezelfde gegevens: deze eis zoekt in al het gebruik, met de applicaties als resultaat en de afnemer als filter; het overzicht van afnemers ([Organisatie 69](organisatie.md#69-overzicht-van-afnemers)) leidt naar het applicatieoverzicht van één afnemer ([33](#33-gluren-bij-de-buren)).

*Wie het gebruik van anderen ziet*

- **O5** "Gebruikers met de juiste gebruiksrechten kunnen het applicatielandschap van de eigen organisatie en dat van andere gemeenten en samenwerkingen raadplegen." ([document §6.2](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))
- **O6** "Samenwerkingen en gemeenten mogen alles van elkaar zien." ([#105](../../bronduidingen/issues/105.md) r5)
- **O7** Uitzonderingen op "alles" (de interne notitie, de IBP-risicoanalyse, interne documenten): zie [37](#37-alle-informatie-over-de-eigen-applicaties); contractinformatie: zie [36](#36-contractinformatie).
- **O8** De soort organisatie bepaalt de inzage: een gebruiker ziet het gebruik van andere afnemers alleen via een accountkoppeling met een gemeente, samenwerking of koepelorganisatie (besluit van de redacteur, 2026-12-02); een koppeling met een leverancier of community geeft die inzage niet, ook niet als de organisatie aanbieder is ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie), besluit van de redacteur 2026-12-01). Het document spreekt hier van een *leveranciersrol* (§6.1, §6.2); deze specificatie volgt de soort organisatie. Het telt voor de actieve organisatie: zie [Toegangsbeveiliging 84](toegangsbeveiliging.md#84-afscherming-voor-aanbieders).
- **O9** Binnen zo'n organisatie bepaalt de gebruikersrol of hij het gebruik raadpleegt: in §6.2 "Raadplegen met bevoegde gebruiksrol", in de autorisatiematrix bij "Raadplegen gebruik" "Ja" voor de gebruik-beheerder en de gebruik-raadpleger ([document §6.2, §12](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- **O10** De functioneel beheerder raadpleegt al het gebruik: "Raadplegen gebruik" "Ja" ([document §12](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- **O11** Ook de VNG-raadpleger raadpleegt al het gebruik, met de gedeelde overeenkomsten ([PvE 32](../../bronduidingen/documenten/pve-bijlage-1-2.md): organisatie "VNGR"; [PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md)); de autorisatiematrix, die hem bij "Raadplegen gebruik" "Nee" geeft (§12), is daarop bijgewerkt in [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten).
- **O12** Een aanbieder ziet per eigen applicatie en dienst welke afnemers die gebruiken, en verder niets van hun gebruik: zie [Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren); van een koppeling ziet hij niet wie haar gebruikt ([40](#40-koppelingen-registreren)).
- **O13** Een bezoeker ziet het gebruik niet; bij een applicatie ziet hij het aantal afnemers ([Aanbod 21](aanbod.md#21-applicaties-vergelijken)). De autorisatiematrix geeft de bezoeker bij "Raadplegen gebruik" "Nee" ([document §12](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- **O14** Andere overheden dan gemeenten en samenwerkingen hebben geen eigen inzage: "Overige overheden kunnen via de beheerders van afnemers de gewenste informatie opvragen." ([#20](../../bronduidingen/issues/20.md) r3)
- **O15** De inzage geldt ook voor exports en API's: "De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten." ([document §6.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))

**Conflicten**

Geen.

**Open vragen**

- **Afnemers uit andere sectoren.** Meerdere sectoren zijn in scope (besluit van de redacteur, 2026-12-02, [Aanbod 2](aanbod.md#2-software-registreren-en-classificeren)), maar alleen Gemeente en Samenwerking kunnen afnemer zijn ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). Kunnen organisaties uit andere sectoren afnemer zijn, en zien zij elkaars gebruik of dat van gemeenten? *Vraag aan de product owner* ([todo](../../todo.md)).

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

- **O1** Een gebruik-raadpleger kan bekijken welke applicaties bij een andere gemeente in gebruik zijn, zodat hij contact kan opnemen om kennis te delen ([PvE 33](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** "Gemeenten en samenwerkingen mogen bij elkaar kijken." ([#20](../../bronduidingen/issues/20.md) r3); de regels voor de inzage staan bij [32](#32-zoeken-en-filteren-in-al-het-gebruik).
- **O3** Hij kiest de gemeente of samenwerking in het overzicht van afnemers ([Organisatie 69](organisatie.md#69-overzicht-van-afnemers)), of bij een applicatie in de lijst van afnemers ([34](#34-afnemers-en-vergelijkbare-applicaties-bij-een-applicatie)), en ziet dan haar applicatieoverzicht *(afgeleid: PvE 69 laat een afnemer selecteren "opdat ik ... het gebruik kan bekijken")*.
- **O4** Het applicatieoverzicht van een andere afnemer heeft dezelfde filters als het eigen applicatieoverzicht ([31](#31-het-eigen-applicatieoverzicht-filteren)) *(afgeleid: het is hetzelfde overzicht van een andere organisatie)*.
- **O5** Voorgestelde UX-uitwerking: "Toon bij het raadplegen van een andere gemeente duidelijk van welke organisatie de gegevens zijn en dat deze niet namens die gemeente worden bewerkt." ([document §5](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md))
- **O6** Om contact op te nemen ziet hij bij een gebruik de contactpersoon ([37](#37-alle-informatie-over-de-eigen-applicaties)), en bij de organisatie haar contactgegevens ([Organisatie 68](organisatie.md#68-overzicht-van-aanbieders)) *(afgeleid: een gebruik heeft in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik) een contactpersoon)*.
- **O7** Heeft een gebruik geen contactpersoon, dan toont de catalogus de contactpersonen van de organisatie ([Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)).

*Vergelijkbare gemeenten*

- **O8** Om applicaties te vinden die goed samenwerken met de eigen applicaties, kan een gebruiker vergelijkbare gemeenten vinden en daar ervaringen opvragen ([Aanbod 1](aanbod.md#1-zoeken-en-filteren-op-standaarden)).
- **O9** Een gemeente of samenwerking is vergelijkbaar als haar applicatieoverzicht veel dezelfde applicaties heeft als het eigen, gemeten als overlap. De catalogus toont de meest vergelijkbare gemeenten met het percentage, met een filter op samenwerking.
- **O10** Deze maat geldt ook voor de "pakketoverzichten die op het mijne lijken" ([42](#42-statistieken-over-het-eigen-applicatieoverzicht)) en voor "welke gemeente lijkt op mijn gemeente" ([43](#43-advies-met-ai-over-het-eigen-landschap)).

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

- **O1** Een gebruik-raadpleger ziet bij het bekijken van een applicatie welke gemeenten haar gebruiken en welke andere applicaties vergelijkbaar zijn ([PvE 34](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Het doel: "zodat ik als gemeente contact kan zoeken met andere afnemers en ervaringen kan opvragen" ([#19](../../bronduidingen/issues/19.md) r3).
- **O3** Wie als gemeente een applicatie opent, ziet "het aantal gemeentelijke afnemers ... en welke dit zijn", zodat hij "snel gluren bij de buren en contact opnemen" kan ([#19](../../bronduidingen/issues/19.md) r6).
- **O4** Een klik op het aantal opent de lijst van afnemers met hun namen en de contactpersoon van hun gebruik ([#19](../../bronduidingen/issues/19.md) r6: "contactgegevens" ([33](#33-gluren-bij-de-buren)).
- **O5** Alleen bevestigd gebruik telt mee als afnemer: zie [Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren).
- **O6** Het aantal afnemers telt gebruik met status in productie of uit te faseren; de lijst toont gebruik met status gepland of uitgefaseerd apart.
- **O7** Bij gebruik dat een samenwerking voor haar deelnemers registreerde ([39](#39-een-samenwerking-registreert-voor-haar-gemeenten)), telt elke deelnemende gemeente als afnemer en staat zij in de lijst, met de vermelding van de samenwerking; de samenwerking zelf alleen als zij aangeeft de applicatie ook zelf te gebruiken ([#105](../../bronduidingen/issues/105.md) r5).
- **O8** Bij een applicatie ziet hij ook "de suggesties vanuit leveranciers" ([#19](../../bronduidingen/issues/19.md) r3): de gebruiken die een aanbieder voorstelde ([Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren)), apart getoond en niet meegeteld zolang de afnemer ze niet bevestigde.
- **O9** Wie de afnemers ziet: een gebruiker van een gemeente of samenwerking ([32](#32-zoeken-en-filteren-in-al-het-gebruik)); een aanbieder bij zijn eigen applicaties ([Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren)); een bezoeker alleen het aantal ([Aanbod 21](aanbod.md#21-applicaties-vergelijken)).

*Vergelijkbare applicaties*

- **O10** Vergelijkbare applicaties zijn applicaties voor dezelfde referentiecomponenten, gesorteerd op de mate van overlap. De catalogus gebruikt de referentiecomponenten waarvoor afnemers de applicatie gebruiken (*wordt gebruikt voor*, [37](#37-alle-informatie-over-de-eigen-applicaties)); heeft geen afnemer die opgegeven, dan die waarvoor de aanbieder de applicatie geschikt opgaf (*is geschikt voor*, [Aanbod 2](aanbod.md#2-software-registreren-en-classificeren)).
- **O11** Vanuit de lijst kan de gebruiker applicaties naast elkaar zetten ([Aanbod 21](aanbod.md#21-applicaties-vergelijken)).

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

- **O1** Een gebruik-beheerder kan geregistreerde applicaties selecteren en toevoegen aan zijn applicatieoverzicht ([PvE 35](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Andere afnemers zien het applicatieoverzicht volgens de regels van [32](#32-zoeken-en-filteren-in-al-het-gebruik) ([PvE 35](../../bronduidingen/documenten/pve-bijlage-1-2.md): "dit kan delen met andere afnemers").
- **O3** Toevoegen is een gebruik registreren: een afnemer registreert een gebruik van een applicatie, een dienst of een koppeling, en kan er een of meer softwareversies bij opgeven ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)).
- **O4** Een gebruik gaat over de applicatie; de versie is optioneel, zodat een afnemer bij een upgrade niets hoeft te wijzigen *(afgeleid: PvE 40 "registreren op versies geeft veel beheer en weinig extra inzicht"; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#inzichten))*.
- **O5** Alleen een gemeente of samenwerking registreert gebruik: alleen zij kunnen afnemer zijn ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie), R1).
- **O6** De autorisatiematrix geeft bij "Registreren gebruikte pakketten" de gebruik-beheerder en de functioneel beheerder "Ja", en de aanbod-beheerder en de gebruik-raadpleger "Nee" ([document §12](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- **O7** Vindt hij de applicatie niet, dan voert hij haar op namens de aanbieder: zie [Aanbod 10](aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder).
- **O8** Een afgenomen dienst bij een applicatie of koppeling: zie [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren); een koppeling zelf: zie [40](#40-koppelingen-registreren).
- **O9** Bij elke applicatie in een zoekresultaat, een overzicht of op de applicatiepagina kan een ingelogde gebruik-beheerder met één handeling een gebruik aanmaken, zoals een besluitnemer wenste: "een applicatie/dienst direct te kunnen toevoegen aan je applicatielandschap. Bij voorkeur via een herkenbaar icoon zoals een +-teken" ([#58](../../bronduidingen/issues/58.md) r3); applicatie en aanbieder zijn dan ingevuld, en de gebruik-beheerder vult de gebruiksinformatie aan.
- **O10** Een afnemer heeft één gebruik per applicatie; staat de applicatie al in het applicatieoverzicht, dan waarschuwt de catalogus.
- **O11** Een gebruik-beheerder kan een applicatie die niet meer leverbaar is ([Aanbod 2](aanbod.md#2-software-registreren-en-classificeren)), toevoegen, na een waarschuwing in beeld: "Aanbieder X levert deze applicatie vanaf [datum] niet meer aan nieuwe klanten. U kunt het gebruik toch registreren, bijvoorbeeld omdat uw organisatie haar al gebruikt." Kiest hij een versie met einde ondersteuning, dan meldt de waarschuwing ook dat. Bij een import staat dezelfde melding in het importverslag. Het is een waarschuwing, geen signaal: hij registreert zelf, en de aanbieder ziet de afnemers van zijn aanbod al ([Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren)). De catalogus legt geen gebruiksstatus op. Argumenten: een bestaande afnemer kan de applicatie blijven gebruiken; een gebruik beschrijft wat bij de afnemer draait, niet wat de aanbieder nog levert; en zonder dit gebruik is het applicatieoverzicht onvolledig, juist voor wat voor informatiebeveiliging en statistieken het meest telt.

**Conflicten**

Geen.

**Open vragen**

Geen.

### 36 Contractinformatie

| Kenmerk | Waarde |
|---|---|
| PvE 36 | "Als gebruik-beheerder wil ik contractinformatie zoals looptijd, prijs en verlengingsopties kunnen toevoegen, zodat er meer markttransparantie is en gezamenlijke inkooptrajecten makkelijker te organiseren zijn. Deze informatie is alleen zichtbaar voor gemeenten, samenwerkingsverbanden en VNG." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder kan bij een gebruik de overeenkomst met de aanbieder vastleggen, met contractinformatie zoals looptijd, prijs en verlengingsopties, zodat er meer markttransparantie is en gezamenlijke inkoop makkelijker wordt. Hij kiest of hij de overeenkomst deelt met andere afnemers. Alleen gemeenten, samenwerkingen en VNG zien die informatie; aanbieders niet. |
| Informatiemodel | Overeenkomst met Overeenkomsttype en Gedeeld, die een Gebruik *betreft* en die Aanbieder en Afnemer *sluiten* ([GIV-Gemeenten, Documentatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (inzage) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#17](../../bronduidingen/issues/17.md) (niet-goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- **O1** Een gebruik-beheerder kan contractinformatie toevoegen, zoals looptijd, prijs en verlengingsopties ([PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Een overeenkomst is optioneel: de afnemer kiest of zij bij een gebruik een overeenkomst vastlegt, en of zij die deelt met andere afnemers; een overeenkomst die niet gedeeld is, ziet alleen de afnemer zelf (besluit van de redacteur, 2026-12-12).
- **O3** Een gedeelde overeenkomst is alleen zichtbaar voor gemeenten, samenwerkingsverbanden en VNG ([PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O4** Een aanbieder ziet de contractinformatie niet, ook niet van een overeenkomst waarbij hij partij is *(afgeleid: PvE 36 "alleen zichtbaar voor gemeenten, samenwerkingsverbanden en VNG")*.
- **O5** Contractinformatie is een overeenkomst die een of meer gebruiken van de afnemer betreft; haar gegevens (looptijd, prijs, verlengingsopties, overeenkomsttype) en relaties staan bij [Overeenkomst](../informatiemodel%20en%20begrippen/giv-gemeenten.md#overeenkomst) in het GIV-Gemeenten.
- **O6** De VNG-raadpleger ziet gedeelde overeenkomsten ([32](#32-zoeken-en-filteren-in-al-het-gebruik)); of VNG ook niet gedeelde ziet, hangt af van het antwoord van de product owner over delen (besluit van de redacteur, 2026-12-13).

**Conflicten**

Geen.

**Open vragen**

- **Eis of wens.** Een besluitnemer gaf [#17](../../bronduidingen/issues/17.md) het label `Buiten scope oplevering`, en de opdrachtnemer stelde voor er een wens van te maken. Blijft PvE 36 een eis, en komt de overeenkomst al in de eerste oplevering of later? *Vraag aan de product owner* ([todo](../../todo.md)).
- **Delen van overeenkomsten en documenten.** Wie bepaalt of een overeenkomst of document gedeeld wordt ([37](#37-alle-informatie-over-de-eigen-applicaties))? Suggestie: de functioneel beheerder stelt per documenttype en overeenkomsttype in of het standaard gedeeld wordt, of dat de gebruik-beheerder het kiest. *Vraag aan de product owner* ([todo](../../todo.md)).

### 37 Alle informatie over de eigen applicaties

| Kenmerk | Waarde |
|---|---|
| PvE 37 | "Als gebruik-beheerder wil ik alle informatie over mijn applicaties in de softwarecatalogus kunnen invoeren, zodat ik een volledig overzicht heb van mijn applicatielandschap, dat ik kan gebruiken voor marktoriëntatie, architectuur, inkoop en leveranciersvraagstukken." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder legt bij elk gebruik de gegevens van het informatiemodel vast: gebruiksstatus met datum, versie, de referentiecomponenten waarvoor zijn organisatie de applicatie gebruikt, BIV-classificatie, risico's en maatregelen, contactpersoon, overeenkomsten en documenten. Wat daarin niet past, schrijft hij in een interne notitie. Andere gemeenten en samenwerkingen zien alles, behalve de notitie, de risico's en maatregelen en de documenten die hij intern houdt. |
| Informatiemodel | Gebruik met Gebruiksstatus, *betreft versie* Softwareversie, *wordt gebruikt voor* Referentieconcept, BIV-classificatie, IBP-risicoanalyse en *heeft contactpersoon* Gebruikersaccount ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)); Overeenkomst en Document bij een Gebruik ([GIV-Gemeenten, Documentatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie)). |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (inzage) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#59](../../bronduidingen/issues/59.md) (goedgekeurd); [#105](../../bronduidingen/issues/105.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.2, §6.3 |

**Acceptatiecriteria**

- **O1** Een gebruik-beheerder kan alle informatie over zijn applicaties invoeren, zodat hij een volledig overzicht heeft van zijn applicatielandschap voor marktoriëntatie, architectuur, inkoop en leveranciersvraagstukken ([PvE 37](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Bij een gebruik legt hij de gegevens van [Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik) in het GIV-Gemeenten vast, met de statuswaarden daar.
- **O3** Hij geeft aan voor welke referentiecomponenten zijn organisatie de applicatie gebruikt, of voor welke technologiecomponenten de systeemsoftware, gekozen uit die waarvoor de aanbieder het softwareproduct geschikt opgaf (*is geschikt voor*, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-gebruik): *wordt gebruikt voor*; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md): "bij het gebruik geeft een organisatie aan welke daarvan zij werkelijk gebruikt"). Hij kiest ze zoals [Referentiearchitectuur 75](referentiearchitectuur.md#75-uitleg-bij-gemma-concepten) beschrijft.
- **O4** In menu's en overzichten met alle soorten heet een gebruik *Gebruik*; de titel van een formulier of detailpagina volgt wat het gebruik betreft: *Applicatie in gebruik*, *Afgenomen dienst* of *Koppeling in gebruik* (besluit van de redacteur, 2026-12-13).
- **O5** Een gebruik van een applicatie *wordt gebruikt voor* minstens één referentiecomponent, een gebruik van systeemsoftware voor minstens één technologiecomponent ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik), R11); zonder kan het niet worden opgeslagen, ook niet via de API ([API 107](api.md#107-gebruik-registreren-via-een-besloten-api)). Bij een gebruik van een dienst of een koppeling kiest hij geen referentieconcept. Zo heeft elke applicatie uit het applicatieoverzicht een plek op een view ([Referentiearchitectuur 77](referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view)) en in de export ([Referentiearchitectuur 72](referentiearchitectuur.md#72-applicatieoverzicht-exporteren-als-ameff-bestand)).
- **O6** Een gemigreerd gebruik zonder referentieconcept (*wordt gebruikt voor*) gaat mee als onvolledig en krijgt het bij de eerstvolgende wijziging: zie [Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren).
- **O7** Hij kan bij een gebruik een overeenkomst ([36](#36-contractinformatie)) en documenten vastleggen ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#document): een document kan over een gebruik gaan, R5).
- **O8** De contactpersoon van een gebruik is een account dat aan de afnemer gekoppeld is ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruikersaccount), R9); aanwijzen gaat zoals bij een applicatie ([Aanbod 3](aanbod.md#3-contactpersoon-per-applicatie)), met de regel voor de naam (R8) in [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven).
- **O9** Waar het gebruik draait: zie [Aanbod 15](aanbod.md#15-waar-een-gebruikte-applicatie-draait); welke diensten de afnemer ervoor afneemt: zie [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren).

*Interne notitie*

- **O10** Bij een gebruik kan de gebruik-beheerder een notitie vastleggen voor wat niet in de gegevens past: "een veld waarin gemeenten notities kwijt kunnen, welke niet voor anderen zichtbaar zijn" ([#59](../../bronduidingen/issues/59.md) r3).
- **O11** De notitie is alleen zichtbaar voor de eigen organisatie ([#59](../../bronduidingen/issues/59.md) r3).
- **O12** Bij een gebruik dat een samenwerking voor haar deelnemers registreerde ([39](#39-een-samenwerking-registreert-voor-haar-gemeenten)), zien de samenwerking en de deelnemende gemeenten van dat gebruik de notitie.

*Documenten*

- **O13** Bij een gebruik kan de gebruik-beheerder documenten toevoegen; per document geeft hij aan of die wordt gedeeld met andere afnemers of intern is. Een intern document is zichtbaar zoals de notitie.

*Wat andere organisaties zien*

- **O14** Andere gemeenten en samenwerkingen zien alle gegevens van een gebruik ([#105](../../bronduidingen/issues/105.md) r5: "Samenwerkingen en gemeenten mogen alles van elkaar zien"), behalve de interne notitie, de IBP-risicoanalyse en de interne documenten; contractinformatie volgt [36](#36-contractinformatie). De BIV-classificatie zien zij wel. Het document laat de afscherming van "detailgegevens, zoals interne notities" open (§6.2).
- **O15** "De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten." ([document §6.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))

**Conflicten**

Geen.

**Open vragen**

- **Delen van documenten.** Wie bepaalt of een document gedeeld wordt: zie [36](#36-contractinformatie). *Vraag aan de product owner* ([todo](../../todo.md)).
- **BIV-referentie als startpunt.** Een referentiecomponent heeft een BIV-referentie uit de GEMMA, het startpunt voor de eigen BIV-classificatie ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiecomponent)); hoe de gebruik-beheerder haar ziet en gebruikt, zegt geen eis. *Vraag aan de product owner* ([todo](../../todo.md)).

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

- **O1** Een gebruik-beheerder kan applicaties die aanbod-beheerders invoerden, eenvoudig koppelen aan zijn applicatielandschap, zodat hij niet veel tijd kwijt is aan registratie ([PvE 38](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Het bevestigen of afwijzen van een gebruik dat een aanbieder voorstelde (PvE 8), is hier uitgewerkt ([Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren)).
- **O3** Een voorgesteld gebruik staat met bevestigingsstatus Voorgesteld in het applicatieoverzicht van de afnemer, en in een werkvoorraad van haar gebruik-beheerder ([Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren); [PvE 8](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O4** De werkvoorraad is een blok op het dashboard van de gebruik-beheerder; bij een nieuw voorgesteld gebruik gaat er geen e-mail uit ([Beheren content en configuratie 26](beheren-content-en-configuratie.md#26-beginschermen-per-rol)).
- **O5** De organisatie bij wie het gebruik is voorgesteld, bevestigt of wijst af; een samenwerking kan dat ook voor haar deelnemers ([Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren)).
- **O6** Na bevestigen is het een gewoon gebruik van de afnemer en telt het mee als afnemer van de applicatie; na afwijzen kan de aanbieder het niet opnieuw voorstellen, en kan de afnemer het later zelf registreren ([Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren)).
- **O7** Bij bevestigen zijn applicatie en aanbieder, of de koppeling, al ingevuld; de gebruik-beheerder vult alleen de gebruiksinformatie aan ([37](#37-alle-informatie-over-de-eigen-applicaties)) *(afgeleid: PvE 38 "zodat ik niet veel tijd kwijt ben aan registratie")*.
- **O8** Een applicatie direct vanuit de zoekresultaten toevoegen: zie [35](#35-applicaties-toevoegen-aan-het-applicatieoverzicht).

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

- **O1** Een gebruik-beheerder van een samenwerking kan applicaties opvoeren voor de gemeenten waarvoor de samenwerking werkt, zodat deze gemeenten een volledig applicatieportfolio hebben, inclusief de uitbestede diensten ([PvE 39](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** "Pakketten die samenwerkingen registreren worden getoond in het pakketoverzicht van de samenwerking. De samenwerking kan aangeven of en zo ja welke deelnemende gemeenten een pakket gebruiken [...]. De samenwerking kan ook aangeven het pakket zelf te gebruiken" ([#105](../../bronduidingen/issues/105.md) r5).
- **O3** "Gemeenten kunnen deelnemer zijn van meerdere samenwerkingsverbanden." ([#105](../../bronduidingen/issues/105.md) r3)
- **O4** De samenwerking kiest de deelnemers uit de organisaties die deelnemer van haar zijn (Gebruik *is voor deelnemer* Gemeente en Gemeente *is deelnemer van* Samenwerking, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-gebruik)).
- **O5** De gebruik-beheerder van een samenwerking beheert welke gemeenten deelnemer van haar zijn; een vastgelegde deelname geldt direct, zonder bevestiging.
- **O6** De gebruik-beheerder van de gemeente krijgt een signaal in zijn werkvoorraad als een samenwerking haar als deelnemer vastlegt, en kan de deelname beëindigen.
- **O7** De functioneel beheerder kan de deelnemers van elke samenwerking beheren: op verzoek, of als een samenwerking het niet goed doet.
- **O8** De samenwerking registreert één gebruik en geeft aan welke deelnemers het gebruiken: alle deelnemers, of per deelnemer aangevinkt; en of zij het zelf gebruikt (*eigen gebruik*, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)).
- **O9** Het gebruik verschijnt in het applicatieoverzicht van elke gekozen gemeente, met de vermelding van de samenwerking die het registreerde *(afgeleid: PvE 39 "zodat deze gemeenten een volledig applicatieportfolio hebben"; het filter van [31](#31-het-eigen-applicatieoverzicht-filteren))*.
- **O10** De samenwerking beheert het gebruik; een deelnemende gemeente kan het niet wijzigen of verwijderen, maar kan haar deelname eraan beëindigen, en de samenwerking ziet dat.
- **O11** Een uitbestede dienst, zoals applicatiebeheer door de samenwerking, registreert zij als een gebruik van die dienst *(afgeleid: in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik) kan een gebruik van een dienst zijn; [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*.
- **O12** Een samenwerking kan een voorgesteld gebruik voor haar deelnemers bevestigen of afwijzen ([38](#38-voorgestelde-gebruiken-bevestigen)).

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

- **O1** Een gebruik-beheerder kan koppelingen registreren tussen applicaties en/of buitengemeentelijke voorzieningen, zodat hij kan zien over welke koppelingen data wordt gedeeld en de kennis over bestaande koppelingen kan worden gedeeld ([PvE 40](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Een koppeling verbindt applicaties, niet versies: "registreren op versies geeft veel beheer en weinig extra inzicht" ([PvE 40](../../bronduidingen/documenten/pve-bijlage-1-2.md); [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#koppeling)).
- **O3** Wat een interne en een externe koppeling is: zie [Koppeling](../informatiemodel%20en%20begrippen/giv-gemeenten.md#koppeling) in het GIV-Gemeenten.
- **O4** De buitengemeentelijke voorzieningen "komen uit de GEMMA" ([#56](../../bronduidingen/issues/56.md) r4).
- **O5** Bij een koppeling legt hij de richting van de gegevensuitwisseling vast, een eventuele intermediair en de bedrijfsobjecten die worden uitgewisseld ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#koppeling)); standaard, protocol en maatwerk legt hij vast bij zijn gebruik ([41](#41-standaard-en-toelichting-bij-een-koppeling)).
- **O6** Een intermediair (*loopt via*) is een softwareproduct met een applicatie die geschikt is voor een intermediaire referentiecomponent, zoals een gemeentelijke servicebus of een gegevensdistributiecomponent; een koppeling heeft er hoogstens één ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-aanbod)).
- **O7** Een koppeling is een eigen object; een afnemer registreert haar gebruik ervan, en een andere afnemer kan dezelfde koppeling gebruiken *(afgeleid: in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik) kan een gebruik van een koppeling zijn; PvE 40 "de kennis over bestaande koppelingen kan worden gedeeld")*.
- **O8** De autorisatiematrix geeft bij "Registreren koppelingen" de gebruik-beheerder en de functioneel beheerder "Ja" ([document §12](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)); de aanbod-beheerder geeft ondersteuningsniveaus ([Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)).

*Registreren*

- **O9** Een koppeling heeft geen eigenaar: zij is gedeelde kennis, een gebruik bewijst dat zij bestaat en geïmplementeerd is, en elke betrokken aanbieder geeft aan hoe hij haar ondersteunt (besluit van de redacteur, 2026-12-12; [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#koppeling)).
- **O10** De gebruik-beheerder kiest eerst de applicatie links, daarna wat zij ermee koppelt. Links blijft de eerst gekozen applicatie, ook op het scherm (R10).
- **O11** Vóór het opslaan toont de catalogus de koppelingen die er al zijn tussen dezelfde twee kanten, met hun richting, intermediair en ondersteuningsniveaus. Er is één koppeling per combinatie van kanten, richting en intermediair, zonder uitzondering; links en rechts omwisselen en de richting omkeren geeft dezelfde koppeling (R10). Bestaat de combinatie al, dan registreert hij zijn gebruik van de bestaande koppeling; een tweede registreert niemand.
- **O12** Een afnemer registreert zo eenvoudig mogelijk: verplicht zijn de kanten, de richting, haar standaard (of *weet ik niet*, [41](#41-standaard-en-toelichting-bij-een-koppeling)) en de gebruiksstatus; intermediair, bedrijfsobjecten, protocol en toelichting zijn optioneel. Hoe de koppeling aan elke kant werkt, vult een aanbieder aan als hij de koppeling ondersteunt (besluit van de redacteur, 2026-12-13).
- **O13** Met een nieuwe koppeling registreert hij zijn gebruik ervan. Zijn organisatie is registrator, en registratiebeheerder tot een betrokken aanbieder er een ondersteuningsniveau anders dan Niet ondersteund over geeft (R3).
- **O14** Kanten, richting en intermediair bepalen welke koppeling het is en wijzigt niemand. Klopt er een niet, dan registreert de afnemer haar gebruik van de juiste koppeling en verwijdert zij het gebruik van de verkeerde.

*Ondersteuningsniveau*

- **O15** Betrokken is de aanbieder van de applicatie links, van de applicatie rechts of van de intermediair (R15). Zijn aanbod-beheerder ziet de koppelingen met de applicaties van zijn organisatie, zodat hij een ondersteuningsniveau kan geven, maar niet welke afnemers ze gebruiken; hij kan een afnemer het gebruik van zo'n koppeling voorstellen ([PvE 40](../../bronduidingen/documenten/pve-bijlage-1-2.md), [84](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren)).
- **O16** Registreert een afnemer een nieuwe koppeling, dan krijgen de aanbod-beheerders van de betrokken aanbieders een signaal in hun werkvoorraad, zonder de naam van de afnemer *(afgeleid: zonder signaal weet een aanbieder niet dat er een koppeling is om een ondersteuningsniveau voor te geven; bij de migratie besloot de redacteur zo'n signaal)*.
- **O17** Hij geeft per koppeling hoogstens één ondersteuningsniveau, met een optionele toelichting, en kan het wijzigen of intrekken (R15). Geen ondersteuningsniveau is geen uitspraak. Een andere aanbieder, zoals een dienstverlener voor de koppeling, geeft geen ondersteuningsniveau.
- **O18** De waarden zijn vast: Niet ondersteund, Werkt nu en Onderdeel van het product (besluit van de redacteur, 2026-12-14). De catalogus toont bij elke waarde haar betekenis ([Ondersteuningsniveau](../informatiemodel%20en%20begrippen/giv-gemeenten.md#waardenlijsten-in-aanbod)) als aanvullende uitleg ([UX, Formulieren en invoer](ux-formulier-richtlijnen.md#teksten)).
- **O19** Bij Werkt nu legt de catalogus de datum van bevestiging vast en toont hij haar bij het niveau. De aanbieder kan Werkt nu opnieuw bevestigen; dan wordt de datum bijgewerkt (R15; besluit van de redacteur, 2026-12-14).
- **O20** Een aanbieder kan een koppeling opvoeren die nog niemand gebruikt, met een ondersteuningsniveau anders dan Niet ondersteund en de aansluitingen ([41](#41-standaard-en-toelichting-bij-een-koppeling)); zijn organisatie is dan registrator.
- **O21** Ondersteuningsniveaus zijn aanbod: iedereen die de koppeling ziet, ziet per betrokken aanbieder het niveau met de toelichting, ook Niet ondersteund; bij een betrokken aanbieder zonder niveau staat *geen uitspraak*.
- **O22** Geeft minstens één betrokken aanbieder Werkt nu of Onderdeel van het product, dan is de koppeling aangeboden en zijn die aanbieders registratiebeheerder: zij houden de aansluitingen ([41](#41-standaard-en-toelichting-bij-een-koppeling)), de bedrijfsobjecten en de toelichting bij, en de afnemer die haar registreerde, wijzigt die niet meer, zoals na het in beheer nemen van een registratie ([Aanbod 6](aanbod.md#6-registraties-van-derden-in-beheer-nemen); R3). Trekken zij hun niveau in of wordt het Niet ondersteund, dan volgt de registratiebeheerder weer uit R3.
- **O23** Niet ondersteund betekent dat de aanbieder de koppeling kent, maar er niet aan meewerkt en geen uitspraak doet over de werking. Het blijft zichtbaar, maar houdt de koppeling niet in stand en maakt de aanbieder geen registratiebeheerder; de aanbieders van beide kanten kunnen het elk geven (R3, R16).
- **O24** Elk niveau zegt wat de aanbieder doet, niet wat hij belooft: een afnemer ontleent er geen rechten aan. Er is geen niveau Garantie of Toezegging: de verantwoordelijkheid voor nakoming hoort in de overeenkomst tussen afnemer en aanbieder, niet in een openbaar register; daarin kan de afnemer het niveau vastleggen (besluit van de redacteur, 2026-12-14). Een dienst voor een koppeling is dienstverlening en staat los van het ondersteuningsniveau ([Aanbod 16](aanbod.md#16-diensten-bij-een-applicatie)).

*Conflict en einde*

- **O25** Bij een conflict over de gegevens van een koppeling, tussen betrokken aanbieders of tussen een aanbieder en de afnemers die haar gebruiken, of als geen betrokken aanbieder met een niveau anders dan Niet ondersteund meer deelneemt, wordt VNG registratiebeheerder en handelt de functioneel beheerder de koppeling af ([Aanbod 9](aanbod.md#9-overzicht-van-door-derden-geregistreerde-applicaties-en-aanbieders); R3).
- **O26** Een koppeling bestaat zolang minstens één gebruik haar betreft of minstens één betrokken aanbieder een niveau anders dan Niet ondersteund geeft; haar koppelingstatus is *in gebruik*, *aangeboden* of beide (R16). Vervalt de laatste reden, dan verwijdert de catalogus de koppeling; een dienst die alleen voor haar werd aangeboden, heeft dan geen koppeling meer, en haar aanbod-beheerder krijgt een signaal *(afgeleid: een dienst is aangeboden voor minstens één softwareproduct of koppeling, R4)*.
- **O27** Een koppeling met een applicatie die niet meer leverbaar is, kan hij registreren na dezelfde waarschuwing als bij een gebruik ([35](#35-applicaties-toevoegen-aan-het-applicatieoverzicht)). Bestaande koppelingen met zo'n applicatie blijven staan: zie [Aanbod 2](aanbod.md#2-software-registreren-en-classificeren).
- **O28** Een afnemer kan een dienstverlener uitnodigen om een dienst vast te leggen voor een koppeling die zij gebruikt: zie [Aanbod 16](aanbod.md#16-diensten-bij-een-applicatie).

**Conflicten**

Geen.

**Open vragen**

Geen.

### 41 Standaard en toelichting bij een koppeling

| Kenmerk | Waarde |
|---|---|
| PvE 41 | "Als gebruik-beheerder wil ik bij een koppeling kunnen aangeven of er gebruik wordt gemaakt van een standaard en een toelichting kunnen toevoegen, zodat ik kennis over de koppeling kan delen met collega's en andere gemeenten." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder geeft bij zijn gebruik van een koppeling aan of hij een standaard gebruikt, en welke standaardversies, met welk protocol en of hij ook gegevens buiten een standaard uitwisselt (maatwerk); hij kan een toelichting toevoegen. Een aanbieder die een koppeling ondersteunt, legt per kant de aansluiting vast: protocol, ondersteunde standaardversies en maatwerk met een beschrijving. Collega's en andere gemeenten zien die kennis, met wat alleen in gebruik is naast wat aanbieders ondersteunen. |
| Informatiemodel | Aansluiting met Kant, Protocol, Maatwerk en Beschrijving maatwerk, *ondersteunt* Standaardversie, regel R17; Koppeling met Toelichting; Compliancy van een Softwareproduct met een Standaardversie ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)); Gebruik *implementeert* Standaardversie, met Protocol en Maatwerk, regel R18 ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)); Buitengemeentelijke voorziening *realiseert* Standaard ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#55](../../bronduidingen/issues/55.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- **O1** Een gebruik-beheerder kan bij een koppeling aangeven of er gebruik wordt gemaakt van een standaard, en een toelichting toevoegen ([PvE 41](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Collega's en andere gemeenten zien deze kennis over de koppeling ([PvE 41](../../bronduidingen/documenten/pve-bijlage-1-2.md)); wie wat ziet: [32](#32-zoeken-en-filteren-in-al-het-gebruik).

*Het gebruik van de afnemer*

- **O3** Bij zijn gebruik van een koppeling kiest de gebruik-beheerder de standaardversies die hij gebruikt, of *weet ik niet*; hij kan aangeven dat hij ook gegevens buiten een standaard uitwisselt (maatwerk), en welk protocol hij gebruikt ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik), R18; besluit van de redacteur, 2026-12-13).
- **O4** Hij kiest uit "de standaarden (o.a. StUF of API) gekoppeld ... aan de applicaties waar tussen de koppeling gemaakt wordt" ([#55](../../bronduidingen/issues/55.md) r3): eerst de standaardversies die de aansluitingen van de koppeling ondersteunen; heeft de koppeling geen aansluiting, de standaardversies die beide kanten ondersteunen (bij een applicatie haar compliancy, [Aanbod 4](aanbod.md#4-ondersteunde-standaarden-en-testrapporten); bij een buitengemeentelijke voorziening de versies van de standaarden die zij *realiseert*), en met een intermediair die van elke kant. Is die lijst leeg, dan meldt de catalogus dat. Hij kan ook een andere standaardversie uit de GEMMA kiezen, ook als een kant haar niet als ondersteund opgaf, zoals bij een applicatie die een afnemer registreerde en die nog onvolledig is *(afgeleid: de afnemer kiest vrij, R18; besluit van de redacteur, 2026-12-13)*.
- **O5** Hij kiest een standaardversie; de standaard volgt uit de versie. De keuzelijst is die van [Aanbod 4](aanbod.md#4-ondersteunde-standaarden-en-testrapporten): standaarden op naam, met per standaard de versies.
- **O6** Een gebruik met een standaardversie gebruikt een standaard; een gebruik zonder standaardversie en met maatwerk is maatwerk; met beide een uitbreiding op de standaard; zonder beide is onbekend hoe de afnemer de koppeling gebruikt (R18).
- **O7** De afnemer houdt dit zelf bij, ook als een aanbieder of VNG registratiebeheerder van de koppeling is (R18, R3).

*De aansluiting van de aanbieder*

- **O8** Alleen een betrokken aanbieder die Werkt nu of Onderdeel van het product geeft, legt de aansluitingen vast: zonder intermediair één voor beide kanten, met een intermediair één per kant, ook voor de kant van een buitengemeentelijke voorziening, die geen aanbieder in de catalogus heeft ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aansluiting), R17, R3).
- **O9** Wie een koppeling opvoert of haar ondersteunt, legt per kant minstens één standaardversie of maatwerk vast: de aanbieder legt uit hoe de koppeling werkt. Bij maatwerk beschrijft hij wat buiten de standaard valt (besluit van de redacteur, 2026-12-13).
- **O10** Per kant kiest hij uit de standaardversies van die kant: bij een applicatie haar compliancy ([Aanbod 4](aanbod.md#4-ondersteunde-standaarden-en-testrapporten)), bij een buitengemeentelijke voorziening de versies van de standaarden die zij *realiseert* ([Referentiearchitectuur 73](referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren)); hij kan ook een andere standaardversie uit de GEMMA kiezen, ook als de applicatie aan die kant haar niet als ondersteund opgaf. De standaardversies en protocollen die afnemers bij hun gebruik opgaven, staan klaar om over te nemen (besluit van de redacteur, 2026-12-13).
- **O11** Elke aanbieder die de koppeling ondersteunt, kan een standaardversie toevoegen of verwijderen, zonder akkoord van de andere: een versie werkt alleen als alle kanten haar ondersteunen (R17). Verwijdert hij er een, dan krijgen de afnemers die haar implementeren en de andere betrokken aanbieders een signaal in hun werkvoorraad; het gebruik blijft staan (besluit van de redacteur, 2026-12-13).
- **O12** Een standaardversie bij een koppeling die de applicatie niet als ondersteund heeft, geeft haar aanbod-beheerder een signaal: zie [Aanbod 4](aanbod.md#4-ondersteunde-standaarden-en-testrapporten).
- **O13** Het ondersteuningsniveau geldt voor de koppeling met haar aansluitingen, niet per standaardversie ([Gebruik 40](#40-koppelingen-registreren); besluit van de redacteur, 2026-12-13).

*Tonen*

- **O14** Bij een koppeling toont de catalogus per kant de aansluiting: protocol, ondersteunde standaardversies en maatwerk met de beschrijving. Een kant zonder aansluiting heeft *niets bekend*.
- **O15** Daarnaast toont hij de standaardversies, protocollen en het maatwerk die alleen in gebruik zijn, niet in een aansluiting, met het aantal afnemers; de namen volgen de inzage van [32](#32-zoeken-en-filteren-in-al-het-gebruik) (besluit van de redacteur, 2026-12-13).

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

- **O1** Een gebruik-raadpleger ziet statistieken over zijn applicatieoverzicht en hoe dit zich verhoudt tot andere gemeenten ([PvE 42](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Een gebruiker van een gemeente of samenwerking ziet minstens: "Het aantal opgevoerde applicatie versies waarvoor een leverancier heeft aangegeven, dat deze de status "Einde ondersteuning" hebben"; "Het aantal koppelingen met Maatwerk versus het aantal koppelingen met standaarden"; "Het aantal applicaties, diensten en koppelingen welke opgevoerd zijn in mijn softwarecatalogus"; "Het aantal applicaties waarvan de hosting in USA is versus in Europa" ([#54](../../bronduidingen/issues/54.md) r6).
- **O3** Einde ondersteuning is de status van de softwareversie die de aanbieder opgaf, bij een gebruik met die versie; standaard of maatwerk volgt uit het gebruik van de koppeling: een gebruik met een standaardversie telt bij de standaarden, een gebruik met maatwerk bij het maatwerk, een gebruik met beide bij beide, en een onbekend gebruik niet ([41](#41-standaard-en-toelichting-bij-een-koppeling)) *(afgeleid: dat zijn de plekken van deze gegevens in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik), R18)*.
- **O4** De statistiek over hosting telt wat de afnemer afneemt: elk gebruik met een hostingoptie, dus ook On-premises: bij IaaS, PaaS en SaaS met de hostinglocatie bij *draait op* van het gebruik ([Aanbod 15](aanbod.md#15-waar-een-gebruikte-applicatie-draait)), een gebruik met meer dan één hostinglocatie telt als *meerdere*; On-premises heeft geen hostinglocatie en telt als aparte categorie *on-premises* (besluit van de redacteur, 2026-12-12).
- **O5** De voortgang van de cloudtransitie volgt uit de hostingoptie die de afnemer bij haar gebruik koos ([Aanbod 15](aanbod.md#15-waar-een-gebruikte-applicatie-draait)) *(afgeleid: PvE 15 registreert dat "opdat er inzicht is in de cloud-transitie")*.
- **O6** De autorisatiematrix geeft bij "Tonen statistieken gebruik" de gebruik-beheerder en de gebruik-raadpleger "Ja", en de functioneel beheerder "Ja (alles)" ([document §12](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)); de VNG-raadpleger ziet statistieken ([Aanbod 20](aanbod.md#20-statistieken)).
- **O7** Andere statistieken voor gemeenten en samenwerkingen, en die voor aanbieders: zie [Aanbod 20](aanbod.md#20-statistieken).
- **O8** Per statistiek toont de catalogus de eigen waarde naast het landelijk gemiddelde en naast het gemiddelde van de vergelijkbare gemeenten ([33](#33-gluren-bij-de-buren)); de applicatieoverzichten die op het eigen lijken, zijn die van de vergelijkbare gemeenten.
- **O9** Een gebruik zonder versie telt niet mee bij einde ondersteuning; de statistiek toont daarnaast het aantal gebruiken zonder versie.
- **O10** Naast einde ondersteuning toont de statistiek apart het aantal gebruiken van een applicatie die niet meer leverbaar is, ook zonder versie ([Aanbod 2](aanbod.md#2-software-registreren-en-classificeren)). Argument: de ondersteuning kan nog lopen, maar de gemeente moet op termijn een vervanger kiezen.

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

- **O1** Een gebruik-raadpleger krijgt met AI advies over zijn applicatielandschap en de vervolgacties die hij kan ondernemen, zoals een gezamenlijke inkoopactie, welke gemeente op de zijne lijkt, passende applicaties voor zijn organisatie en voor welke referentiecomponenten of functionaliteit hij nog geen applicaties heeft ([PvE 43](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Het advies toont nooit meer dan de vrager in de catalogus mag zien: zie [Aanbod 11](aanbod.md#11-advies-met-ai) en [32](#32-zoeken-en-filteren-in-al-het-gebruik).
- **O3** De referentiecomponenten zonder applicaties zijn die waarvoor de organisatie geen gebruik heeft dat voor die referentiecomponent *wordt gebruikt voor*; welke gemeente op de zijne lijkt, volgt [33](#33-gluren-bij-de-buren) *(afgeleid: [#53](../../bronduidingen/issues/53.md), Inzichten)*.

**Conflicten**

Geen.

**Open vragen**

Geen.

### 44 Gegevens uitwisselen met externe bronnen

| Kenmerk | Waarde |
|---|---|
| PvE 44 | "Als gebruik-beheerder wil ik data over en weer kunnen bijwerken tussen de Softwarecatalogus en externe bronnen, zodat ik deze gegevens efficiënt kan beheren (bijvoorbeeld vanuit een CMDB)" Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder werkt de gegevens van het gebruik van zijn organisatie over en weer bij tussen de catalogus en een bronsysteem, zoals een CMDB. |
| Informatiemodel | Gebruik van een Afnemer, ook van een Koppeling ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — integratie |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#52](../../bronduidingen/issues/52.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- **O1** Een gebruik-beheerder kan gegevens over en weer bijwerken tussen de catalogus en externe bronnen, zoals een CMDB ([PvE 44](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** De uitwisseling loopt via de besloten API's voor het raadplegen (PvE 105) en registreren (PvE 107) van gebruiksinformatie, met de rechten van de gebruik-beheerder; een spreadsheet heen en terug is [Aanbod 12a](aanbod.md#12a-exporteren-naar-een-spreadsheet) en [13](aanbod.md#13-importeren-uit-een-spreadsheet) *(afgeleid: [#52](../../bronduidingen/issues/52.md), Inzichten)*.
- **O3** Welke kant leidt: het bronsysteem voor de gegevens die het levert, de catalogus voor de rest; het bronsysteem haalt wijzigingen op met de mutatiedatum, en een gebruik zonder verplicht gegeven komt binnen als onvolledig ([API 107](api.md#107-gebruik-registreren-via-een-besloten-api)).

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

- **O1** Een gebruik-raadpleger kan een diagram zien van informatiestromen tussen applicaties, inclusief gegevenskenmerken ([PvE 45](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Een gegevensuitwisseling is een koppeling ([40](#40-koppelingen-registreren)) met haar richting; de gegevenskenmerken zijn de uitgewisselde bedrijfsobjecten en de protocollen van de aansluitingen, of anders van de gebruiken *(afgeleid: [#51](../../bronduidingen/issues/51.md), Inzichten)*.
- **O3** Het diagram is er voor het eigen applicatieoverzicht, en voor dat van een andere gemeente of samenwerking als de gebruiker dat mag zien ([33](#33-gluren-bij-de-buren)) *(afgeleid: het diagram toont gegevens die hij daar al ziet)*.

- **O4** Een koppeling via een intermediair, zoals een servicebus, tekent het diagram als één stroom tussen de twee applicaties, met de intermediair als label.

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
