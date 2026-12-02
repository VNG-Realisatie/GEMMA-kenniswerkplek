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
bijgewerkt: 2026-12-02
---

# Gebruik

Specificaties voor de functionaliteitgroepen *Gebruik* (eisen 31–42) en *Gebruik wensen* (43–46) van het PvE. Wat de bronnen toevoegen, is voortschrijdend inzicht op deze eisen en staat bij de eis die het uitwerkt; er zijn geen nieuwe eisen. De termen staan in [Begrippen](begrippen.md); organisaties en hun deelname als afnemer staan in [Organisatie](organisatie.md), het aanbod waaruit een afnemer kiest in [Aanbod](aanbod.md).

## Proces

High-level swimlane (BPMN) van het proces rond het gebruik: wie welke stap uitvoert, en in welke volgorde, met de PvE-eis bij elke taak. De details staan bij de eisen. Bron van de plaat: [gebruik-proces.bpmn](platen/gebruik-proces.bpmn) (BPMN 2.0, te openen in een BPMN-editor); de SVG wordt daaruit gemaakt met `tools/bpmn_svg.py`. De taken *Gebruik voorstellen* en *Pakket opvoeren namens de aanbieder* horen bij [Aanbod](aanbod.md) (8 en 10).

![Swimlane: gebruik](platen/gebruik-proces.svg)

## Bronnen

Het PvE is de baseline. Het [Archi-model Softwarecatalogus](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) is leidend voor begrippen, objecten, gegevens en waardenlijsten: een gebruik *van* een module, dienst of koppeling, met de versie als optie, een status met datum, de referentieconcepten waarvoor het *gebruikt* wordt, een contactpersoon en overeenkomsten; koppelingen tussen modules of met een buitengemeentelijke voorziening; en *registreert voor deelnemer* voor een samenwerking. Het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) geeft wat de catalogus minstens moet kennen; dat gebruik en koppelingen over een module gaan en niet over een versie, is een *bewuste afwijking van het GIV*, met PvE 40 als reden. Het [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (referentie) levert de referentiecomponenten, standaarden en buitengemeentelijke voorzieningen. Geen uitwerkingsdocument gaat over het gebruik zelf; het [document Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (concept) regelt wie het gebruik van anderen ziet (§6) en wie wat mag (autorisatiematrix, §12). De issues vullen aan waar het model en de documenten zwijgen. Gegevens en waardenlijsten staan in het informatiemodel (het Archi-model), niet in de specificaties: de rij *Informatiemodel* van een eis noemt de entiteiten die zij uitvraagt, en waar de specificatie van het model afwijkt.

Lezen: de tabel van een eis begint met het PvE-nummer en de PvE-tekst (baseline), daarna de omschrijving en de entiteiten uit het informatiemodel. Elk acceptatiecriterium eindigt met de verwijzing naar de bronduiding die het citaat bevat, of met *(afgeleid: …)* en de redenering. Criteria uit een document staan letterlijk tussen aanhalingstekens, met de paragraaf. Een criterium dat uit de PvE-tekst volgt, eindigt met *(PvE <nr>)* als link naar de [bronduiding van het PvE](../bronduidingen/documenten/pve-bijlage-1-2.md). Een criterium zonder verwijzing is een besluit van de redacteur. Conflicten noemen elke bron; een *voorstel* is het oordeel van de AI en blijft een open vraag tot de redacteur beslist.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [31](#31-het-eigen-pakketoverzicht-filteren) | Het eigen pakketoverzicht filteren | Filteren pakketoverzicht | Eis | bestaand | baseline |
| [32](#32-zoeken-en-filteren-in-al-het-gebruik) | Zoeken en filteren in al het gebruik | Raadplegen gebruik | Eis | aanvullend | voorgesteld |
| [33](#33-gluren-bij-de-buren) | Gluren bij de buren | Raadplegen gebruik | Eis | aanvullend | voorgesteld |
| [34](#34-afnemers-en-vergelijkbare-pakketten-bij-een-pakket) | Afnemers en vergelijkbare pakketten bij een pakket | Raadplegen gebruik | Eis | aanvullend | voorgesteld |
| [35](#35-pakketten-toevoegen-aan-het-pakketoverzicht) | Pakketten toevoegen aan het pakketoverzicht | Registreren gebruikte pakketten | Eis | aanvullend | voorgesteld |
| [36](#36-contractinformatie) | Contractinformatie | Registreren gebruikte pakketten | Eis | bestaand | baseline |
| [37](#37-alle-informatie-over-de-eigen-applicaties) | Alle informatie over de eigen applicaties | Registreren gebruikte pakketten | Eis | aanvullend | voorgesteld |
| [38](#38-voorgestelde-gebruiken-bevestigen) | Voorgestelde gebruiken bevestigen | Registreren gebruikte pakketten | Eis | aanvullend | voorgesteld |
| [39](#39-een-samenwerking-registreert-voor-haar-gemeenten) | Een samenwerking registreert voor haar gemeenten | Registreren gebruikte pakketten | Eis | aanvullend | voorgesteld |
| [40](#40-koppelingen-registreren) | Koppelingen registreren | Registreren koppelingen | Eis | aanvullend | voorgesteld |
| [41](#41-standaard-en-toelichting-bij-een-koppeling) | Standaard en toelichting bij een koppeling | Registreren koppelingen | Eis | aanvullend | voorgesteld |
| [42](#42-statistieken-over-het-eigen-pakketoverzicht) | Statistieken over het eigen pakketoverzicht | Tonen statistieken gebruik | Eis | aanvullend | voorgesteld |
| [43](#43-advies-met-ai-over-het-eigen-landschap) | Advies met AI over het eigen landschap | AI advisering | Wens | bestaand | baseline |
| [44](#44-gegevens-uitwisselen-met-externe-bronnen) | Gegevens uitwisselen met externe bronnen | Exporteren en importeren externe bronnen (CMDB) | Wens | bestaand | baseline |
| [45](#45-koppelingendiagram) | Koppelingendiagram | Tonen koppelingendiagram | Wens | bestaand | baseline |
| [46](#46-pakketten-beoordelen) | Pakketten beoordelen | Review-score pakketten | Wens | bestaand | baseline |

Hoe de issues van deze functionaliteitgroepen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../achtergrond/issues.md); die pagina is geen onderdeel van de specificatie.

## Gebruik

### 31 Het eigen pakketoverzicht filteren

| Kenmerk | Waarde |
|---|---|
| PvE 31 | "Als gebruik-raadpleger wil ik mijn pakketoverzicht kunnen filteren op meerdere eigenschappen, zodat ik een overzichtelijk lijst heb die ik kan plotten op architectuurplaten of kan exporteren. Het filteren van producten die tot een samenwerkingsverband behoren is een expliciete wens van gemeenten." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking filtert het pakketoverzicht van zijn organisatie op meerdere eigenschappen, ook op wat een samenwerking voor de gemeente registreerde, en krijgt een lijst die hij kan plotten op een architectuurplaat of exporteren. Het pakketoverzicht is al het gebruik van één afnemer; het gebruik van alle afnemers staat bij [32](#32-zoeken-en-filteren-in-al-het-gebruik). |
| Informatiemodel | Gebruik van een Module, Dienst of Koppeling, door een Afnemer; *registreert voor deelnemer* ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#22](../bronduidingen/issues/22.md) (twijfel); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- Een gebruik-raadpleger kan zijn pakketoverzicht filteren op meerdere eigenschappen ([PvE 31](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het gefilterde overzicht is een overzichtelijke lijst die hij kan plotten op architectuurplaten of kan exporteren ([PvE 31](../bronduidingen/documenten/pve-bijlage-1-2.md)). Exporteren naar een spreadsheet: zie [Aanbod 12a](aanbod.md#12a-exporteren-naar-een-spreadsheet) (de export bevat wat op dat moment is gefilterd); plotten op een view en de AMEFF-export horen bij Referentiearchitectuur (PvE 72, 77).
- Hij kan producten filteren die tot een samenwerkingsverband behoren ([PvE 31](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het pakketoverzicht bevat het gebruik van één gemeente of samenwerking; het gebruik van alle afnemers is [32](#32-zoeken-en-filteren-in-al-het-gebruik) *(afgeleid: PvE 31 spreekt van "mijn pakketoverzicht", PvE 32 van "alle gebruikte pakketten")*.
- Het pakketoverzicht van een gemeente bevat ook het gebruik dat een samenwerking voor haar registreerde ([39](#39-een-samenwerking-registreert-voor-haar-gemeenten)) *(afgeleid: PvE 39 laat een samenwerking pakketten opvoeren "zodat deze gemeenten een volledig applicatieportfolio hebben")*.
- De autorisatiematrix geeft bij "Filteren pakketoverzicht" de gebruik-beheerder "Ja (eigen pakketoverzicht)" en de functioneel beheerder "Ja" ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).

**Conflicten**

- **De gebruik-raadpleger in de autorisatiematrix.** PvE 31 (baseline) geeft het filteren aan de gebruik-raadpleger; de autorisatiematrix (§12, versie 2025) geeft hem bij "Filteren pakketoverzicht" "Nee" ([document](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md), Conflicten 4). Gevolg: volgens de matrix kan de rol die de eis stelt, haar niet gebruiken. *Voorstel:* het PvE gaat voor, zoals bij Aanbod beslist voor het raadplegen van het aanbod; de matrix in het document bijwerken.

**Open vragen**

- **Welke eigenschappen.** "meerdere eigenschappen" noemt geen bron. *Voorstel ([#22](../bronduidingen/issues/22.md), Ontbrekend):* minstens de gegevens van een gebruik en zijn module: referentiecomponent (*gebruikt voor*), aanbieder, status van het gebruik, cloud dienstverleningsmodel en hostinglocatie, status van de moduleversie (einde ondersteuning), soort gebruik (module, dienst, koppeling) en wie het gebruik registreerde (de eigen organisatie of een samenwerking, en welke).
- **Wat "behoren tot een samenwerkingsverband" is.** Een gebruik dat een samenwerking voor de gemeente registreerde ([39](#39-een-samenwerking-registreert-voor-haar-gemeenten)), of een pakket dat een samenwerking aanbiedt, zoals Dimpact? *Voorstel:* beide als filter, omdat het informatiemodel beide kent (*registreert voor deelnemer* en *is eigenaar van*).

### 32 Zoeken en filteren in al het gebruik

| Kenmerk | Waarde |
|---|---|
| PvE 32 | "Als gebruik-raadpleger wil ik kunnen zoeken en filteren in alle gebruikte pakketten, zodat ik inzicht krijg in wat andere gemeenten gebruiken en ik referenties kan vinden voor het stellen van vragen" Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband, VNGR. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking zoekt en filtert in het gebruik van alle afnemers, om te zien wat andere gemeenten gebruiken en afnemers te vinden aan wie hij vragen kan stellen. Gemeenten en samenwerkingen zien alles van elkaar; daarvoor heeft de gebruiker een gebruiksrol bij een gemeente of samenwerking. Een aanbieder ziet alleen welke afnemers zijn eigen aanbod gebruiken, een bezoeker alleen aantallen. Hier staan de regels voor de inzage in het gebruik; de andere eisen verwijzen ernaar. |
| Informatiemodel | Gebruik van een Module, Dienst of Koppeling, door een Afnemer ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)); Organisatietype ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#organisatie-view-informatiedomein-organisatie)). |
| Type | Functioneel — raadplegen; niet-functioneel — beveiliging (inzage) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.2, §12; [#105](../bronduidingen/issues/105.md) (goedgekeurd); [#20](../bronduidingen/issues/20.md) (goedgekeurd); [#21](../bronduidingen/issues/21.md) (twijfel) |

**Acceptatiecriteria**

- Een gebruik-raadpleger kan zoeken en filteren in alle gebruikte pakketten, zodat hij inzicht krijgt in wat andere gemeenten gebruiken en referenties kan vinden voor het stellen van vragen ([PvE 32](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Bij een gevonden pakket ziet hij welke afnemers het gebruiken, met hun contactpersoon ([34](#34-afnemers-en-vergelijkbare-pakketten-bij-een-pakket)) *(afgeleid: "referenties ... voor het stellen van vragen" zijn afnemers die hij kan benaderen)*.

*Wie het gebruik van anderen ziet*

- "Gebruikers met de juiste gebruiksrechten kunnen het applicatielandschap van de eigen organisatie en dat van andere gemeenten en samenwerkingen raadplegen." ([document §6.2](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))
- "Samenwerkingen en gemeenten mogen alles van elkaar zien." ([#105](../bronduidingen/issues/105.md) r5); de uitzonderingen staan bij [36](#36-contractinformatie) en [37](#37-alle-informatie-over-de-eigen-applicaties).
- Het organisatietype bepaalt de inzage: een gebruiker ziet het gebruik van andere afnemers alleen via een koppeling met een organisatie van type Gemeente of Samenwerking; een koppeling met een Leverancier of Community geeft die inzage niet, ook niet als de organisatie aanbieder is ([Begrippen](begrippen.md), besluit van de redacteur 2026-12-01). Het document spreekt hier van een *leveranciersrol* (§6.1, §6.2); dat wordt herschreven naar het organisatietype ([todo](../todo.md), *Inzage naar organisatietype*).
- Binnen zo'n organisatie bepaalt de gebruikersrol of hij het gebruik raadpleegt: in §6.2 "Raadplegen met bevoegde gebruiksrol", in de autorisatiematrix bij "Raadplegen gebruik" "Ja" voor de gebruik-beheerder en de gebruik-raadpleger ([document §6.2, §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- De functioneel beheerder raadpleegt al het gebruik: "Raadplegen gebruik" "Ja" ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- Een aanbieder ziet per eigen module, dienst en koppeling welke afnemers die gebruiken, en verder niets van hun gebruik: zie [Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren).
- Een bezoeker, ook met een account zonder organisatiekoppeling, ziet het gebruik niet; bij een pakket ziet hij het aantal afnemers ([Aanbod 21](aanbod.md#21-pakketten-vergelijken)). De autorisatiematrix geeft de bezoeker bij "Raadplegen gebruik" "Nee" ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- Andere overheden dan gemeenten en samenwerkingen hebben geen eigen inzage: "Overige overheden kunnen via de beheerders van afnemers de gewenste informatie opvragen." ([#20](../bronduidingen/issues/20.md) r3)
- De inzage geldt ook voor exports en API's: "De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten." ([document §6.3](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))

**Conflicten**

- **De VNG-raadpleger.** PvE 32 (baseline) noemt als organisatie ook "VNGR", en PvE 36 laat contractinformatie zien aan "gemeenten, samenwerkingsverbanden en VNG"; de autorisatiematrix (§12, versie 2025) geeft de VNG-raadpleger bij "Raadplegen gebruik" "Nee" ([document](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md), Conflicten 4). Gevolg: VNG ziet volgens de matrix geen gebruik, ook niet het overzicht van afnemers. *Voorstel:* het PvE gaat voor, zoals bij Aanbod beslist voor de statistieken: de VNG-raadpleger raadpleegt al het gebruik, inclusief contractinformatie; de matrix in het document bijwerken. Dit beantwoordt ook de doorgeschoven vraag *Overzicht van afnemers voor VNG* ([todo](../todo.md), Doorgeschoven uit Organisatie).

**Open vragen**

- **Zoek- en filtereigenschappen** noemt geen bron. *Voorstel ([#21](../bronduidingen/issues/21.md), Ontbrekend):* dezelfde als voor het eigen pakketoverzicht ([31](#31-het-eigen-pakketoverzicht-filteren)), met de afnemer, haar organisatietype en de samenwerkingen waarvan zij deelnemer is als extra filters.
- **Organisatie of gebruik als ingang** (doorgeschoven uit Organisatie). Is dit één overzicht van gebruik met een filter op organisatie, of een overzicht van organisaties met per organisatie haar gebruik? *Voorstel:* beide ingangen op dezelfde gegevens: het overzicht van afnemers ([Organisatie 69](organisatie.md#69-overzicht-van-afnemers)) leidt naar het pakketoverzicht van één afnemer ([33](#33-gluren-bij-de-buren)); deze eis is het zoeken in al het gebruik, met de pakketten als resultaat en de afnemer als filter.
- **Afnemers uit andere sectoren.** Meerdere sectoren zijn in scope (besluit van de redacteur, 2026-12-02, [Aanbod 2](aanbod.md#2-pakketten-registreren-en-classificeren)), maar alleen Gemeente en Samenwerking kunnen afnemer zijn ([Begrippen](begrippen.md)), en "Mochten er straks andere overheidslagen met de softwarecatalogus aan de slag gaan, dan kunnen we dit verder uitwerken" ([#20](../bronduidingen/issues/20.md) r3). Kunnen organisaties uit andere sectoren afnemer zijn, en zien zij elkaars gebruik of dat van gemeenten? *Voorstel:* vraag aan de product owner, samen met *Andere referentiearchitecturen* ([todo](../todo.md)); tot dan gelden de regels hierboven alleen voor gemeenten en samenwerkingen.

### 33 Gluren bij de buren

| Kenmerk | Waarde |
|---|---|
| PvE 33 | "Als gebruik-raadpleger wil ik kunnen "gluren bij de buren" om te bekijken welke pakketten bij een andere gemeente in gebruik zijn, zodat ik contact kan opnemen om kennis te delen." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking kiest een andere gemeente of samenwerking en bekijkt haar pakketoverzicht, met dezelfde filters als het eigen overzicht, zodat hij contact kan opnemen om kennis te delen. Het scherm laat zien van welke organisatie de gegevens zijn. Wie wat ziet, staat bij [32](#32-zoeken-en-filteren-in-al-het-gebruik). |
| Informatiemodel | Gebruik door een Afnemer, met Contactpersoon ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)); Organisatie met Contactgegevens ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#organisatie-view-informatiedomein-organisatie)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#20](../bronduidingen/issues/20.md) (goedgekeurd); [#105](../bronduidingen/issues/105.md) (goedgekeurd); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §5, §6.2 |

**Acceptatiecriteria**

- Een gebruik-raadpleger kan bekijken welke pakketten bij een andere gemeente in gebruik zijn, zodat hij contact kan opnemen om kennis te delen ([PvE 33](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- "Gemeenten en samenwerkingen mogen bij elkaar kijken." ([#20](../bronduidingen/issues/20.md) r3); de regels voor de inzage staan bij [32](#32-zoeken-en-filteren-in-al-het-gebruik).
- Hij kiest de gemeente of samenwerking in het overzicht van afnemers ([Organisatie 69](organisatie.md#69-overzicht-van-afnemers)), of bij een pakket in de lijst van afnemers ([34](#34-afnemers-en-vergelijkbare-pakketten-bij-een-pakket)), en ziet dan haar pakketoverzicht *(afgeleid: PvE 69 laat een afnemer selecteren "opdat ik ... het gebruik kan bekijken")*.
- Het pakketoverzicht van een andere afnemer heeft dezelfde filters als het eigen pakketoverzicht ([31](#31-het-eigen-pakketoverzicht-filteren)) *(afgeleid: het is hetzelfde overzicht van een andere organisatie)*.
- Voorgestelde UX-uitwerking: "Toon bij het raadplegen van een andere gemeente duidelijk van welke organisatie de gegevens zijn en dat deze niet namens die gemeente worden bewerkt." ([document §5](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md))
- Om contact op te nemen ziet hij bij een gebruik de contactpersoon ([37](#37-alle-informatie-over-de-eigen-applicaties)), en bij de organisatie haar contactgegevens ([Organisatie 68](organisatie.md#68-overzicht-van-aanbieders)) *(afgeleid: een gebruik heeft in het [informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik) een contactpersoon)*.

**Conflicten**

Geen.

**Open vragen**

- **Vergelijkbare gemeenten vinden** (doorgeschoven uit Aanbod). Om pakketten te vinden die goed samenwerken met de eigen pakketten, kan een gebruiker vergelijkbare gemeenten vinden en daar ervaringen opvragen ([Aanbod 1](aanbod.md#1-zoeken-en-filteren-op-standaarden)). Wat is vergelijkbaar? Het PvE noemt "pakketoverzichten die op het mijne lijken" (42) en "welke gemeente lijkt op mijn gemeente" (43). *Voorstel:* een gemeente is vergelijkbaar als haar pakketoverzicht veel dezelfde modules heeft, gemeten als overlap; de catalogus toont de meest vergelijkbare gemeenten met het percentage, met een filter op samenwerking. Inwonertal of grootte staat niet in het informatiemodel. Deze uitwerking geldt ook voor [42](#42-statistieken-over-het-eigen-pakketoverzicht) en [43](#43-advies-met-ai-over-het-eigen-landschap).
- **Geen contactpersoon bij een gebruik.** Wie benadert de gebruiker als een gebruik geen contactpersoon heeft? *Voorstel:* het aanspreekpunt van de organisatie ([Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)).

### 34 Afnemers en vergelijkbare pakketten bij een pakket

| Kenmerk | Waarde |
|---|---|
| PvE 34 | "Als gebruik-raadpleger wil ik bij het bekijken van een pakket kunnen zien welke gemeenten het gebruiken en welke andere pakketten vergelijkbaar zijn." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking ziet bij een pakket hoeveel gemeenten en samenwerkingen het gebruiken, en welke, en klikt door naar hun namen en contactgegevens, zodat hij ervaringen kan opvragen. Daarnaast ziet hij welke andere pakketten vergelijkbaar zijn. |
| Informatiemodel | Module; Gebruik van de Module door een Afnemer, met Contactpersoon ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)); Referentiecomponent waarvoor een Module *geschikt* is ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#19](../bronduidingen/issues/19.md) (goedgekeurd) |

**Acceptatiecriteria**

- Een gebruik-raadpleger ziet bij het bekijken van een pakket welke gemeenten het gebruiken en welke andere pakketten vergelijkbaar zijn ([PvE 34](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het doel: "zodat ik als gemeente contact kan zoeken met andere afnemers en ervaringen kan opvragen" ([#19](../bronduidingen/issues/19.md) r3).
- Wie als gemeente een applicatie opent, ziet "het aantal gemeentelijke afnemers ... en welke dit zijn", zodat hij "snel gluren bij de buren en contact opnemen" kan ([#19](../bronduidingen/issues/19.md) r6).
- Een klik op het aantal opent de lijst van afnemers met hun namen en contactgegevens ([#19](../bronduidingen/issues/19.md) r6); per afnemer is dat de contactpersoon van haar gebruik ([33](#33-gluren-bij-de-buren)).
- Alleen bevestigd gebruik telt mee als afnemer: zie [Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren).
- Wie de afnemers ziet: een gebruiker van een gemeente of samenwerking ([32](#32-zoeken-en-filteren-in-al-het-gebruik)); een aanbieder bij zijn eigen pakketten ([Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren)); een bezoeker alleen het aantal ([Aanbod 21](aanbod.md#21-pakketten-vergelijken)).

**Conflicten**

Geen.

**Open vragen**

- **Wat vergelijkbaar is.** Geen besluitnemer zegt het. *Voorstel:* pakketten die voor dezelfde referentiecomponenten *geschikt* zijn, gesorteerd op de mate van overlap; dat volgt het voorstel van de leverancier ([#19](../bronduidingen/issues/19.md) r5). Vanuit de lijst kan de gebruiker pakketten naast elkaar zetten ([Aanbod 21](aanbod.md#21-pakketten-vergelijken)).
- **Welk gebruik telt.** Telt een gebruik met status gepland of uitgefaseerd mee als afnemer? *Voorstel:* het aantal telt gebruik met status in productie of uit te faseren; de lijst toont gepland en uitgefaseerd apart.
- **Afnemers via een samenwerking.** Toont de lijst bij gebruik dat een samenwerking voor haar deelnemers registreerde ([39](#39-een-samenwerking-registreert-voor-haar-gemeenten)) de samenwerking, de deelnemende gemeenten of beide? *Voorstel:* elke deelnemende gemeente, met de vermelding van de samenwerking; de samenwerking zelf alleen als zij aangeeft het pakket ook zelf te gebruiken ([#105](../bronduidingen/issues/105.md) r5).
- **"Suggesties vanuit leveranciers".** "Het kan ook interessant zijn om de suggesties vanuit leveranciers te zien" ([#19](../bronduidingen/issues/19.md) r3). Wat zijn dat: gebruiken die een aanbieder voorstelde ([Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren)), of pakketten die een aanbieder als alternatief noemt? *Voorstel:* de voorgestelde gebruiken, apart getoond en niet meegeteld zolang de afnemer ze niet bevestigde.

### 35 Pakketten toevoegen aan het pakketoverzicht

| Kenmerk | Waarde |
|---|---|
| PvE 35 | "Als gebruik-beheerder wil ik geregistreerde pakketten kunnen selecteren en toevoegen aan mijn pakketoverzicht, opdat ik inzicht heb en dit kan delen met andere afnemers" Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder van een gemeente of samenwerking selecteert een geregistreerd pakket en voegt het toe aan het pakketoverzicht van zijn organisatie: hij registreert een gebruik van de module, met de versie als optie, en vult de gebruiksinformatie in ([37](#37-alle-informatie-over-de-eigen-applicaties)). Een dienst of koppeling voegt hij op dezelfde manier toe. Vindt hij het pakket niet, dan voert hij het op namens de aanbieder ([Aanbod 10](aanbod.md#10-ontbrekende-pakketten-opvoeren-namens-een-aanbieder)). |
| Informatiemodel | Afnemer *registreert* Gebruik *van* een Module, Dienst of Koppeling, optioneel *met versie* een Moduleversie ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)); wizard applicatie ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud)). Gebruik op moduleniveau is een *bewuste afwijking van het GIV* ([GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), Conflicten 2). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#18](../bronduidingen/issues/18.md) (twijfel) |

**Acceptatiecriteria**

- Een gebruik-beheerder kan geregistreerde pakketten selecteren en toevoegen aan zijn pakketoverzicht ([PvE 35](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Andere afnemers zien het pakketoverzicht volgens de regels van [32](#32-zoeken-en-filteren-in-al-het-gebruik) ([PvE 35](../bronduidingen/documenten/pve-bijlage-1-2.md): "dit kan delen met andere afnemers").
- Toevoegen is een gebruik registreren: een afnemer registreert een gebruik van een module, een dienst of een koppeling, en kan er een moduleversie bij opgeven ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)).
- Een gebruik gaat over de module; de versie is optioneel, zodat een afnemer bij een upgrade niets hoeft te wijzigen *(afgeleid: PvE 40 "registreren op versies geeft veel beheer en weinig extra inzicht"; [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#inzichten))*.
- Alleen een gemeente of samenwerking registreert gebruik: alleen zij kunnen afnemer zijn ([Begrippen](begrippen.md), Deelname).
- De autorisatiematrix geeft bij "Registreren gebruikte pakketten" de gebruik-beheerder en de functioneel beheerder "Ja", en de aanbod-beheerder en de gebruik-raadpleger "Nee" ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- De gebruik-beheerder voegt een pakket toe in stappen: applicatie selecteren of toevoegen, leverancier selecteren of nieuw toevoegen, gebruiksinformatie, deelnemers (alleen voor samenwerkingen), controleren en publiceren; de wizard begint op zijn dashboard ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud), wizard applicatie).
- Vindt hij het pakket niet, dan voert hij het op namens de aanbieder: zie [Aanbod 10](aanbod.md#10-ontbrekende-pakketten-opvoeren-namens-een-aanbieder).
- Een afgenomen dienst bij een pakket: zie [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren); een koppeling: zie [40](#40-koppelingen-registreren).

**Conflicten**

Geen.

**Open vragen**

- **Toevoegen vanuit zoekresultaten en de pakketpagina.** Een besluitnemer beschreef de huidige catalogus (een plus-icoon in het pakket- en leveranciersoverzicht, [#18](../bronduidingen/issues/18.md) r3) en wenste hetzelfde vanuit de zoekresultaten ("Het zou mooi zijn", [#58](../bronduidingen/issues/58.md) r3); beide zijn niet vastgesteld. *Voorstel:* bij elk pakket in een zoekresultaat, een overzicht of op de pakketpagina kan een ingelogde gebruik-beheerder met één handeling een gebruik aanmaken; module en aanbieder zijn dan ingevuld, en de wizard gaat verder bij de gebruiksinformatie.
- **Hetzelfde pakket twee keer.** Mag een afnemer een module meer dan eens gebruiken, bijvoorbeeld een andere versie of een ander onderdeel van de organisatie? *Voorstel ([#18](../bronduidingen/issues/18.md), Ontbrekend):* één gebruik per module per afnemer; de catalogus waarschuwt als de module al in het pakketoverzicht staat.

### 36 Contractinformatie

| Kenmerk | Waarde |
|---|---|
| PvE 36 | "Als gebruik-beheerder wil ik contractinformatie zoals looptijd, prijs en verlengingsopties kunnen toevoegen, zodat er meer markttransparantie is en gezamenlijke inkooptrajecten makkelijker te organiseren zijn. Deze informatie is alleen zichtbaar voor gemeenten, samenwerkingsverbanden en VNG." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder legt bij een gebruik de overeenkomst met de aanbieder vast, met contractinformatie zoals looptijd, prijs en verlengingsopties, zodat er meer markttransparantie is en gezamenlijke inkoop makkelijker wordt. Alleen gemeenten, samenwerkingen en VNG zien die informatie; aanbieders niet. |
| Informatiemodel | Overeenkomst met Overeenkomsttype, die een Gebruik *betreft* en die Aanbieder en Afnemer *sluiten* ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). Uitzondering: looptijd, prijs en verlengingsopties ontbreken in het model ([todo](../todo.md)). |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (inzage) |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#17](../bronduidingen/issues/17.md) (niet-goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- Een gebruik-beheerder kan contractinformatie toevoegen, zoals looptijd, prijs en verlengingsopties ([PvE 36](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Deze informatie is alleen zichtbaar voor gemeenten, samenwerkingsverbanden en VNG ([PvE 36](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een aanbieder ziet de contractinformatie niet, ook niet van een overeenkomst waarbij hij partij is *(afgeleid: PvE 36 "alleen zichtbaar voor gemeenten, samenwerkingsverbanden en VNG")*.
- Contractinformatie hoort bij een overeenkomst die het gebruik betreft, met een overeenkomsttype (contract, gebruiksrecht, abonnement, verwerkersovereenkomst), gesloten tussen aanbieder en afnemer ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)).
- De looptijd is een ingangsdatum en een afloopdatum *(afgeleid: het Contract in het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) heeft contractnummer, titel, ingangsdatum en afloopdatum)*.
- De VNG-raadpleger: zie [32](#32-zoeken-en-filteren-in-al-het-gebruik), Conflicten.

**Conflicten**

Geen.

**Open vragen**

- **Eis of wens.** Een besluitnemer gaf [#17](../bronduidingen/issues/17.md) het label `Buiten scope oplevering`, en de leverancier stelde voor er een wens van te maken; geen besluitnemer liet de eis vervallen. *Voorstel:* het label is planning van de oplevering van toen, zoals bij de besluiten over meerdere sectoren en de cloudprovider; PvE 36 blijft een eis.
- **Wat prijs is.** "Het vergelijken op contractwaarde is inderdaad lastig" ([#17](../bronduidingen/issues/17.md) r3). *Voorstel:* een bedrag met een eenheid (eenmalig, per jaar) en een toelichting, zodat gemeenten kunnen vergelijken zonder één definitie op te leggen.
- **Een overeenkomst voor meer gebruiken of afnemers.** Kan één overeenkomst meer gebruiken of meer afnemers betreffen, zoals bij gezamenlijke inkoop, het doel van PvE 36? Het GIV laat een contract precies één gebruik betreffen. *Voorstel:* één overeenkomst kan meer gebruiken van dezelfde afnemer betreffen; een raamovereenkomst voor meer afnemers registreert elke afnemer bij zijn eigen gebruik.

### 37 Alle informatie over de eigen applicaties

| Kenmerk | Waarde |
|---|---|
| PvE 37 | "Als gebruik-beheerder wil ik alle informatie over mijn applicaties in de softwarecatalogus kunnen invoeren, zodat ik een volledig overzicht heb van mijn applicatielandschap, dat ik kan gebruiken voor marktoriëntatie, architectuur, inkoop en leveranciersvraagstukken." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder legt bij elk gebruik de gegevens van het informatiemodel vast: status met datum, versie, de referentiecomponenten waarvoor zijn organisatie het pakket gebruikt, BIV-classificatie, risico's en maatregelen, contactpersoon, overeenkomsten en verklaringen. Wat daarin niet past, schrijft hij in een interne notitie, die alleen zijn eigen organisatie ziet. |
| Informatiemodel | Gebruik met status, Moduleversie, *gebruikt voor* Referentieconcept, BIV-classificatie, IBP-risicoanalyse, Contactpersoon ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)); Overeenkomst en Verklaring bij een Gebruik ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). Uitzondering: de interne notitie ontbreekt in het model ([todo](../todo.md)). |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (inzage) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#59](../bronduidingen/issues/59.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.2, §6.3 |

**Acceptatiecriteria**

- Een gebruik-beheerder kan alle informatie over zijn applicaties invoeren, zodat hij een volledig overzicht heeft van zijn applicatielandschap voor marktoriëntatie, architectuur, inkoop en leveranciersvraagstukken ([PvE 37](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Bij een gebruik legt hij de gegevens van het informatiemodel vast: een status met datum (gepland, in productie, uit te faseren, uitgefaseerd), optioneel de moduleversie, de referentieconcepten waarvoor het gebruikt wordt, een BIV-classificatie, een IBP-risicoanalyse (risico en maatregel) en een contactpersoon ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)).
- Hij geeft aan voor welke referentiecomponenten zijn organisatie het pakket gebruikt, gekozen uit die waarvoor de aanbieder het pakket *geschikt* opgaf ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik): *gebruikt voor*; [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md): "bij het gebruik geeft een organisatie aan welke daarvan zij werkelijk gebruikt").
- Hij kan bij een gebruik een overeenkomst ([36](#36-contractinformatie)) en verklaringen vastleggen ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik): een verklaring kan over een gebruik gaan).
- De contactpersoon van een gebruik hoort bij een account van de eigen organisatie *(afgeleid: in het [informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#organisatie-view-informatiedomein-organisatie) hoort een contactpersoon bij een account, dat tot een organisatie behoort; zo ook bij een pakket, [Aanbod 3](aanbod.md#3-contactpersoon-per-pakket))*.

*Interne notitie*

- Bij een gebruik kan de gebruik-beheerder een notitie vastleggen voor wat niet in de gegevens past: "een veld waarin gemeenten notities kwijt kunnen, welke niet voor anderen zichtbaar zijn" ([#59](../bronduidingen/issues/59.md) r3).
- De notitie is alleen zichtbaar voor de eigen organisatie ([#59](../bronduidingen/issues/59.md) r3).
- "De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten." ([document §6.3](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))

**Conflicten**

- **"Alles" of de notitie afgeschermd.** "Samenwerkingen en gemeenten mogen alles van elkaar zien" ([#105](../bronduidingen/issues/105.md) r5, besluit); de interne notitie is "niet voor anderen zichtbaar" ([#59](../bronduidingen/issues/59.md) r3, besluit, later); het document laat open of "detailgegevens, zoals interne notities, afgeschermd" worden: "Over die beperking is nog geen besluit genomen" (§6.2). Gevolg: zonder keuze is niet te bouwen wat een andere gemeente ziet. *Voorstel:* "alles" is de regel, de interne notitie de uitzondering, en contractinformatie volgt [36](#36-contractinformatie); vast te leggen in §6.2 van het document.

**Open vragen**

- **Risico's en maatregelen.** Een IBP-risicoanalyse en een BIV-classificatie zijn gevoelige gegevens over de informatiebeveiliging van een gemeente; volgens "alles" ([#105](../bronduidingen/issues/105.md) r5) ziet elke andere gemeente ze. *Voorstel:* de IBP-risicoanalyse is, net als de notitie, alleen zichtbaar voor de eigen organisatie; de BIV-classificatie zien andere gemeenten en samenwerkingen wel. Raakt de IBD-wensen (PvE 50, 51), die nu zijn overgeslagen.
- **Bijlagen.** De leverancier vroeg naar het toevoegen van bijlagen ([#59](../bronduidingen/issues/59.md) r2); geen besluitnemer antwoordde. Het informatiemodel kent een verklaring met documentgegevens bij een gebruik. *Voorstel:* geen interne bijlagen; wie een document wil delen, legt een verklaring vast.
- **Notitie bij gebruik dat een samenwerking registreerde.** Wie ziet de notitie: de samenwerking, de deelnemende gemeente of beide ([39](#39-een-samenwerking-registreert-voor-haar-gemeenten))? *Voorstel:* de organisatie die het gebruik registreerde; de deelnemende gemeente kan bij haar eigen deelname een eigen notitie vastleggen.

### 38 Voorgestelde gebruiken bevestigen

| Kenmerk | Waarde |
|---|---|
| PvE 38 | "Als gebruik-beheerder wil ik ingevoerde pakketten door aanbod-beheerders eenvoudig kunnen koppelen aan mijn applicatielandschap, zodat ik niet veel tijd kwijt ben aan registratie." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder kan registreren dat een afnemer zijn pakket gebruikt ([Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren)). Zo'n voorgesteld gebruik komt in de werkvoorraad van de gebruik-beheerder van de afnemer, die het met één handeling bevestigt of afwijst. Bij bevestigen zijn module en aanbieder al ingevuld, en vult hij alleen de gebruiksinformatie aan. |
| Informatiemodel | Gebruik van een Module door een Afnemer ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)). Uitzondering: een bevestigingsstatus en *geregistreerd door* bij een gebruik ontbreken in het model ([todo](../todo.md), Aanbod). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren); [#58](../bronduidingen/issues/58.md) (twijfel) |

**Acceptatiecriteria**

- Een gebruik-beheerder kan pakketten die aanbod-beheerders invoerden, eenvoudig koppelen aan zijn applicatielandschap, zodat hij niet veel tijd kwijt is aan registratie ([PvE 38](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het bevestigen of afwijzen van een gebruik dat een aanbieder voorstelde (PvE 8), is hier uitgewerkt ([Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren)).
- Een voorgesteld gebruik staat als concept in het pakketoverzicht van de afnemer, en in een werkvoorraad van haar gebruik-beheerder ([Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren); [PvE 8](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De organisatie bij wie het gebruik is voorgesteld, bevestigt of wijst af; een samenwerking kan dat ook voor haar deelnemers ([Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren)).
- Na bevestigen is het een gewoon gebruik van de afnemer en telt het mee als afnemer van het pakket; na afwijzen kan de aanbieder het niet opnieuw voorstellen, en kan de afnemer het later zelf registreren ([Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren)).
- Bij bevestigen zijn module en aanbieder al ingevuld; de gebruik-beheerder vult alleen de gebruiksinformatie aan ([37](#37-alle-informatie-over-de-eigen-applicaties)) *(afgeleid: PvE 38 "zodat ik niet veel tijd kwijt ben aan registratie"; de wizard heeft een eigen stap gebruiksinformatie, [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud))*.

**Conflicten**

Geen.

**Open vragen**

- **Snel toevoegen vanuit zoekresultaten** (doorgeschoven uit Aanbod). Een besluitnemer las PvE 38 als een pakket direct vanuit de zoekresultaten toevoegen ([#58](../bronduidingen/issues/58.md) r3), de leverancier als het accepteren van voorgestelde gebruiken (r2, r4); de redacteur legde het accepteren hier. *Voorstel:* snel toevoegen hoort bij het selecteren en toevoegen van [35](#35-pakketten-toevoegen-aan-het-pakketoverzicht) (zie daar, Open vragen); deze eis is het bevestigen van voorstellen.
- **Melding.** Hoe merkt de gebruik-beheerder een nieuw voorstel op? *Voorstel:* de werkvoorraad is een blok op zijn beginscherm (PvE 26, [#26](../bronduidingen/issues/26.md)), zonder e-mail.

### 39 Een samenwerking registreert voor haar gemeenten

| Kenmerk | Waarde |
|---|---|
| PvE 39 | "Als gebruik-beheerder van een samenwerkingsverband wil ik softwarepakketten kunnen opvoeren voor de gemeenten waarvoor we werken, zodat deze gemeenten een volledig applicatieportfolio hebben, inclusief de uitbestede diensten." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder van een samenwerking registreert een pakket in het pakketoverzicht van de samenwerking en geeft aan welke deelnemende gemeenten het gebruiken, en of de samenwerking het zelf gebruikt. Het gebruik verschijnt in het pakketoverzicht van elke gekozen gemeente, herkenbaar als geregistreerd door de samenwerking. Zo heeft een gemeente een volledig pakketoverzicht, ook met de diensten die zij aan de samenwerking uitbesteedde. Een gemeente kan deelnemer van meerdere samenwerkingen zijn. |
| Informatiemodel | Afnemer *registreert voor deelnemer* Gebruik; Organisatie *is deelnemer van* Organisatie; Gebruik *van* een Dienst ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik); [organisatie](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#organisatie-view-informatiedomein-organisatie)); wizard applicatie, stap deelnemers ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#105](../bronduidingen/issues/105.md) (goedgekeurd); [#57](../bronduidingen/issues/57.md) (niet-goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- Een gebruik-beheerder van een samenwerking kan softwarepakketten opvoeren voor de gemeenten waarvoor de samenwerking werkt, zodat deze gemeenten een volledig applicatieportfolio hebben, inclusief de uitbestede diensten ([PvE 39](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- "Pakketten die samenwerkingen registreren worden getoond in het pakketoverzicht van de samenwerking. De samenwerking kan aangeven of en zo ja welke deelnemende gemeenten een pakket gebruiken [...]. De samenwerking kan ook aangeven het pakket zelf te gebruiken" ([#105](../bronduidingen/issues/105.md) r5).
- "Gemeenten kunnen deelnemer zijn van meerdere samenwerkingsverbanden." ([#105](../bronduidingen/issues/105.md) r3)
- De samenwerking kiest de deelnemers uit de organisaties die deelnemer van haar zijn; in de wizard is dat de stap "Deelnemers (alleen tonen voor Samenwerkingen)" ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud); *registreert voor deelnemer* en *is deelnemer van*, [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)).
- Het gebruik verschijnt in het pakketoverzicht van elke gekozen gemeente, met de vermelding van de samenwerking die het registreerde *(afgeleid: PvE 39 "zodat deze gemeenten een volledig applicatieportfolio hebben"; het filter van [31](#31-het-eigen-pakketoverzicht-filteren))*.
- Een uitbestede dienst, zoals applicatiebeheer door de samenwerking, registreert zij als een gebruik van die dienst *(afgeleid: in het [informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik) kan een gebruik van een dienst zijn; [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*.
- Een samenwerking kan een voorgesteld gebruik voor haar deelnemers bevestigen of afwijzen ([38](#38-voorgestelde-gebruiken-bevestigen)).

**Conflicten**

Geen.

**Open vragen**

- **Wie de deelname vastlegt.** Wie registreert dat een gemeente deelnemer van een samenwerking is: de samenwerking, de gemeente, of de samenwerking met bevestiging door de gemeente? De leverancier stelde voor dat de deelnemer zich aanmeldt ([#57](../bronduidingen/issues/57.md) r3); het document Registratie van organisaties noemt deelnemers alleen als aanvullende vraag ([todo](../todo.md), *Deelnemers en onderdelen*). *Voorstel:* de samenwerking registreert haar deelnemers en de gemeente bevestigt, zodat geen samenwerking ongevraagd gebruik in het overzicht van een gemeente zet.
- **Wie het gebruik beheert.** Mag een gemeente een gebruik dat een samenwerking voor haar registreerde, wijzigen of verwijderen? *Voorstel:* de samenwerking beheert het; de gemeente kan haar deelname eraan beëindigen, en de samenwerking ziet dat.
- **Eén gebruik of één per deelnemer.** Registreert de samenwerking één gebruik met deelnemers, of per gemeente een gebruik? *Voorstel:* één gebruik met deelnemers, zoals het informatiemodel (*registreert voor deelnemer*) en het GIV (een gebruik van één of meer gebruikersorganisaties samen) het leggen; voor het tellen van afnemers zie [34](#34-afnemers-en-vergelijkbare-pakketten-bij-een-pakket).

### 40 Koppelingen registreren

| Kenmerk | Waarde |
|---|---|
| PvE 40 | "Als gebruik-beheerder wil ik koppelingen kunnen registreren tussen applicaties en/of buitengemeentelijke voorzieningen, zodat ik kan zien over welke koppelingen data wordt gedeeld en de kennis over bestaande koppelingen kan worden gedeeld. Let op! Op dit moment worden koppelingen geregistreerd tussen pakketversie, registreren op versies geeft veel beheer en weinig extra inzicht" Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder registreert koppelingen tussen modules, of tussen een module en een buitengemeentelijke voorziening uit de GEMMA, niet tussen versies. Per koppeling legt hij vast in welke richting gegevens gaan, met welk protocol, via welke intermediair en welke gegevens (bedrijfsobjecten). Een koppeling is één object dat meer afnemers gebruiken, zodat de kennis erover wordt gedeeld. |
| Informatiemodel | Koppeling (intern, extern) met Richting gegevensuitwisseling, Protocol, status, *gerealiseerd met intermediair* een Module, Bedrijfsobject als *gegevensuitwisseling van*; Buitengemeentelijke voorziening; Gebruik *van* een Koppeling ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#koppelingen)). Een koppeling tussen modules is een *bewuste afwijking van het GIV* ([GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), Conflicten 2). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#56](../bronduidingen/issues/56.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- Een gebruik-beheerder kan koppelingen registreren tussen applicaties en/of buitengemeentelijke voorzieningen, zodat hij kan zien over welke koppelingen data wordt gedeeld en de kennis over bestaande koppelingen kan worden gedeeld ([PvE 40](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een koppeling verbindt modules, niet versies: "registreren op versies geeft veel beheer en weinig extra inzicht" ([PvE 40](../bronduidingen/documenten/pve-bijlage-1-2.md); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#koppelingen)).
- Een koppeling is intern, tussen twee modules, of extern, tussen een module en een buitengemeentelijke voorziening zoals BAG of BRP ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#koppelingen)).
- De buitengemeentelijke voorzieningen "komen uit de GEMMA" ([#56](../bronduidingen/issues/56.md) r4).
- Bij een koppeling legt hij de richting van de gegevensuitwisseling vast, het protocol, de status met datum, een eventuele intermediair en de bedrijfsobjecten die worden uitgewisseld ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#koppelingen)).
- Een intermediair is een module met een applicatie die geschikt is voor een intermediaire referentiecomponent, zoals een gemeentelijke servicebus of een gegevensdistributiecomponent ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#koppelingen)).
- Een koppeling is een eigen object; een afnemer registreert haar gebruik ervan, en een andere afnemer kan dezelfde koppeling gebruiken *(afgeleid: in het [informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#inzichten) kan een gebruik van een koppeling zijn; PvE 40 "de kennis over bestaande koppelingen kan worden gedeeld")*.
- De autorisatiematrix geeft bij "Registreren koppelingen" de gebruik-beheerder en de functioneel beheerder "Ja" ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- Een aanbieder ziet de koppelingen van afnemers niet: zie [Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren).

**Conflicten**

Geen.

**Open vragen**

- **Eigenaar van een koppeling die een gemeente laat bouwen.** In het informatiemodel is een aanbieder eigenaar van een koppeling; een koppeling die een gemeente zelf bouwde of liet bouwen, heeft misschien geen aanbieder ([#56](../bronduidingen/issues/56.md), Ontbrekend). *Voorstel:* een koppeling heeft altijd *geregistreerd door*; een eigenaar alleen als een aanbieder haar aanbiedt. Een koppeling zonder eigenaar wijzigt alleen de afnemer die haar registreerde.

### 41 Standaard en toelichting bij een koppeling

| Kenmerk | Waarde |
|---|---|
| PvE 41 | "Als gebruik-beheerder wil ik bij een koppeling kunnen aangeven of er gebruik wordt gemaakt van een standaard en een toelichting kunnen toevoegen, zodat ik kennis over de koppeling kan delen met collega's en andere gemeenten." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder geeft bij een koppeling aan of zij een standaard gebruikt, en welke standaardversie, gekozen uit de standaarden die de gekoppelde applicaties ondersteunen; hij kan een toelichting toevoegen. Collega's en andere gemeenten zien die kennis. |
| Informatiemodel | Standaardversie *implementeert* Koppeling; Compliancy van een Module met een Standaardversie ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#koppelingen); [aanbod](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). Uitzondering: een toelichting bij een koppeling ontbreekt in het model ([todo](../todo.md)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#55](../bronduidingen/issues/55.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- Een gebruik-beheerder kan bij een koppeling aangeven of er gebruik wordt gemaakt van een standaard, en een toelichting toevoegen ([PvE 41](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Collega's en andere gemeenten zien deze kennis over de koppeling ([PvE 41](../bronduidingen/documenten/pve-bijlage-1-2.md)); wie wat ziet: [32](#32-zoeken-en-filteren-in-al-het-gebruik).
- Hij kiest uit "de standaarden (o.a. StUF of API) gekoppeld ... aan de applicaties waar tussen de koppeling gemaakt wordt" ([#55](../bronduidingen/issues/55.md) r3).
- Hij legt de standaardversie vast; de standaard volgt uit de versie ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#koppelingen): een standaardversie *implementeert* een koppeling).
- De keuzelijst bevat de standaardversies waarmee de gekoppelde modules compliant zijn *(afgeleid: de ondersteunde standaarden van een applicatie zijn haar compliancy met standaardversies, [Aanbod 4](aanbod.md#4-ondersteunde-standaarden-en-testrapporten))*.

**Conflicten**

- **Wie de standaard registreert.** Het Archi-model (leidend) documenteert de relatie Standaardversie *implementeert* Koppeling als "Leverancier registreert op welke standaard een koppeling is gerealiseerd"; PvE 41 (baseline) laat de gebruik-beheerder het aangeven. Gevolg: volgens de documentatie kan een gemeente bij een koppeling die zij registreert, geen standaard vastleggen. *Voorstel ([#55](../bronduidingen/issues/55.md), Conflicten):* wie de koppeling registreerde (*geregistreerd door*) of er eigenaar van is, legt de standaardversie vast; de documentatie in het model aanpassen.

**Open vragen**

- **Standaard of maatwerk.** "of er gebruik wordt gemaakt van een standaard" is een ja-of-nee-vraag; de huidige export kent bij een koppeling het type norm, custom of unknown ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#ameff-export-van-de-huidige-catalogus-pve-72)), en de statistiek van [42](#42-statistieken-over-het-eigen-pakketoverzicht) telt koppelingen "met Maatwerk versus ... met standaarden" ([#54](../bronduidingen/issues/54.md) r6). Het nieuwe model kent alleen de relatie met een standaardversie. *Voorstel:* een koppeling heeft de waarde standaard, maatwerk of onbekend; een standaardversie is alleen nodig bij standaard. In het model opnemen.
- **Doorsnede of vereniging.** Bevat de keuzelijst de standaardversies die beide modules ondersteunen, of die van een van beide? *Voorstel:* die van beide (doorsnede), met een melding als de doorsnede leeg is; de gebruik-beheerder kan dan ook een andere standaardversie uit de GEMMA kiezen.
- **Koppeling met een buitengemeentelijke voorziening.** Een buitengemeentelijke voorziening heeft geen compliancy. *Voorstel:* kiezen uit de standaardversies van de module.

### 42 Statistieken over het eigen pakketoverzicht

| Kenmerk | Waarde |
|---|---|
| PvE 42 | "Als gebruik-raadpleger wil ik statistieken kunnen zien over mijn pakketoverzicht en hoe dit zich verhoudt tot andere gemeenten, zodat ik mijn informatievoorziening kan verbeteren. Suggesties voor statistieken zijn: aantal pakketten met einde ondersteuning, pakketoverzichten die op het mijne lijken, voortgang van de cloudtransitie, aantal sterren, etc." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking ziet statistieken over het pakketoverzicht van zijn organisatie en hoe het zich verhoudt tot andere gemeenten: onder meer het aantal gebruikte versies met einde ondersteuning, koppelingen met maatwerk tegenover standaarden, het aantal applicaties, diensten en koppelingen, en hosting in de VS tegenover Europa. Statistieken over de hele catalogus en voor aanbieders staan bij [Aanbod 20](aanbod.md#20-statistieken). |
| Informatiemodel | Gebruik met Moduleversie en haar status; Koppeling met Standaardversie; Module met Hostinglocatie en Cloud dienstverleningsmodel ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik); [aanbod](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#54](../bronduidingen/issues/54.md) (goedgekeurd); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- Een gebruik-raadpleger ziet statistieken over zijn pakketoverzicht en hoe dit zich verhoudt tot andere gemeenten ([PvE 42](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een gebruiker van een gemeente of samenwerking ziet minstens: "Het aantal opgevoerde applicatie versies waarvoor een leverancier heeft aangegeven, dat deze de status "Einde ondersteuning" hebben"; "Het aantal koppelingen met Maatwerk versus het aantal koppelingen met standaarden"; "Het aantal applicaties, diensten en koppelingen welke opgevoerd zijn in mijn softwarecatalogus"; "Het aantal applicaties waarvan de hosting in USA is versus in Europa" ([#54](../bronduidingen/issues/54.md) r6).
- Einde ondersteuning is de status van de moduleversie die de aanbieder opgaf, bij een gebruik met die versie; standaard of maatwerk volgt uit de koppeling ([41](#41-standaard-en-toelichting-bij-een-koppeling)); de hosting is de hostinglocatie van de module ([Aanbod 14](aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie)) *(afgeleid: dat zijn de plekken van deze gegevens in het [informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik))*.
- De voortgang van de cloudtransitie volgt uit het cloud dienstverleningsmodel dat de afnemer bij haar gebruik koos ([Aanbod 15](aanbod.md#15-waar-een-gebruikt-pakket-draait)) *(afgeleid: PvE 15 registreert dat "opdat er inzicht is in de cloud-transitie")*.
- De autorisatiematrix geeft bij "Tonen statistieken gebruik" de gebruik-beheerder en de gebruik-raadpleger "Ja", en de functioneel beheerder "Ja (alles)" ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)); de VNG-raadpleger ziet statistieken ([Aanbod 20](aanbod.md#20-statistieken)).
- Andere statistieken voor gemeenten en samenwerkingen, en die voor aanbieders: zie [Aanbod 20](aanbod.md#20-statistieken).

**Conflicten**

Geen.

**Open vragen**

- **Hoe vergelijken met andere gemeenten.** Geen bron zegt hoe de eigen cijfers zich verhouden tot andere gemeenten. *Voorstel:* per statistiek de eigen waarde naast het landelijk gemiddelde en naast het gemiddelde van de vergelijkbare gemeenten ([33](#33-gluren-bij-de-buren)).
- **Einde ondersteuning zonder versie.** De versie bij een gebruik is optioneel ([35](#35-pakketten-toevoegen-aan-het-pakketoverzicht)). Telt een gebruik zonder versie mee? *Voorstel:* nee; de statistiek toont daarnaast het aantal gebruiken zonder versie, zodat de gemeente ziet waar zij het niet weet.
- **Pakketoverzichten die op het mijne lijken:** zie [33](#33-gluren-bij-de-buren). **Sterren:** vraag aan de product owner ([todo](../todo.md), Aanbod).

## Gebruik wensen

### 43 Advies met AI over het eigen landschap

| Kenmerk | Waarde |
|---|---|
| PvE 43 | "Als gebruik-raadpleger wil ik middels AI advisering op mijn applicatielandschap, opdat ik wordt geadviseerd in welke vervolgacties ik kan ondernemen (bijvoorbeeld een gezamenlijke inkoopactie,welke gemeente lijkt op mijn gemeente, advisering op passende pakketten voor onze organisatie, voor welke referentiecomponenten of functionaliteit ik nog geen pakketten heb , ..)" Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking krijgt met AI advies over het pakketoverzicht van zijn organisatie en mogelijke vervolgacties, binnen wat hij in de catalogus mag zien. |
| Informatiemodel | Gebruik, *gebruikt voor* Referentieconcept, Module, Overeenkomst ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#53](../bronduidingen/issues/53.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- Een gebruik-raadpleger krijgt met AI advies over zijn applicatielandschap en de vervolgacties die hij kan ondernemen, zoals een gezamenlijke inkoopactie, welke gemeente op de zijne lijkt, passende pakketten voor zijn organisatie en voor welke referentiecomponenten of functionaliteit hij nog geen pakketten heeft ([PvE 43](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het advies toont nooit meer dan de vrager in de catalogus mag zien: zie [Aanbod 11](aanbod.md#11-advies-met-ai) en [32](#32-zoeken-en-filteren-in-al-het-gebruik).
- De referentiecomponenten zonder pakketten zijn die waarvoor de organisatie geen gebruik heeft dat ervoor *gebruikt* wordt; welke gemeente op de zijne lijkt, volgt [33](#33-gluren-bij-de-buren) *(afgeleid: [#53](../bronduidingen/issues/53.md), Inzichten)*.

**Conflicten**

Geen.

**Open vragen**

Geen.

### 44 Gegevens uitwisselen met externe bronnen

| Kenmerk | Waarde |
|---|---|
| PvE 44 | "Als gebruik-beheerder wil ik data over en weer kunnen bijwerken tussen de Softwarecatalogus en externe bronnen, zodat ik deze gegevens efficiënt kan beheren (bijvoorbeeld vanuit een CMDB)" Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder werkt de gegevens van het gebruik van zijn organisatie over en weer bij tussen de catalogus en een externe bron, zoals een CMDB. |
| Informatiemodel | Gebruik en Koppeling van een Afnemer ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)). |
| Type | Functioneel — integratie |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#52](../bronduidingen/issues/52.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- Een gebruik-beheerder kan gegevens over en weer bijwerken tussen de catalogus en externe bronnen, zoals een CMDB ([PvE 44](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De uitwisseling loopt via de besloten API's voor het raadplegen (PvE 105) en registreren (PvE 107) van gebruiksinformatie, met de rechten van de gebruik-beheerder; een spreadsheet heen en terug is [Aanbod 12a](aanbod.md#12a-exporteren-naar-een-spreadsheet) en [13](aanbod.md#13-importeren-uit-een-spreadsheet) *(afgeleid: [#52](../bronduidingen/issues/52.md), Inzichten)*.

**Conflicten**

Geen.

**Open vragen**

- **Welke kant leidt.** "Over en weer" zegt niet welke bron wint als beide zijn gewijzigd. *Voorstel ([#151](../bronduidingen/issues/151.md), Ontbrekend):* per gebruik vastleggen of het via de API wordt bijgehouden; zo ja, dan toont het scherm dat, en overschrijft een volgende levering een handmatige wijziging. Uit te werken met PvE 105 en 107.

### 45 Koppelingendiagram

| Kenmerk | Waarde |
|---|---|
| PvE 45 | "Als gebruik-raadpleger wil ik een diagram kunnen zien van informatiestromen tussen applicaties, inclusief gegevenskenmerken, zodat ik inzicht heb in deze stromen." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking ziet een diagram van de koppelingen in een pakketoverzicht: de modules en buitengemeentelijke voorzieningen, de richting van de gegevens en welke gegevens worden uitgewisseld. |
| Informatiemodel | Koppeling met Richting gegevensuitwisseling, Protocol, intermediair en Bedrijfsobject ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#koppelingen)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#51](../bronduidingen/issues/51.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- Een gebruik-raadpleger kan een diagram zien van informatiestromen tussen applicaties, inclusief gegevenskenmerken ([PvE 45](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een informatiestroom is een koppeling ([40](#40-koppelingen-registreren)) met haar richting; de gegevenskenmerken zijn de uitgewisselde bedrijfsobjecten en het protocol *(afgeleid: [#51](../bronduidingen/issues/51.md), Inzichten)*.
- Het diagram is er voor het eigen pakketoverzicht, en voor dat van een andere gemeente of samenwerking als de gebruiker dat mag zien ([33](#33-gluren-bij-de-buren)) *(afgeleid: het diagram toont gegevens die hij daar al ziet)*.

**Conflicten**

Geen.

**Open vragen**

- **Intermediairs.** Tekent het diagram een koppeling via een intermediair (een servicebus) als twee stromen via die module, of als één stroom met een label? *Voorstel:* via de intermediair als eigen knoop, omdat dat laat zien waar de gegevens langs gaan.

### 46 Pakketten beoordelen

| Kenmerk | Waarde |
|---|---|
| PvE 46 | "Als gebruik-beheerder wil ik aan pakketten een rating en/of testimonial (score) kunnen geven,  zodat andere (potentiele) gebruiker deze kunnen meenemen bij het maken van een keuze" Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder geeft een pakket een rating of testimonial, die andere en toekomstige gebruikers meewegen bij hun keuze. |
| Informatiemodel | Geen: het Archi-model kent geen beoordeling (zie Conflicten). Het GIV heeft een Review ([GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md)). |
| Type | Functioneel — registratie en raadplegen |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#49](../bronduidingen/issues/49.md) (niet-goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- Een gebruik-beheerder kan aan pakketten een rating en/of testimonial geven ([PvE 46](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Andere en potentiële gebruikers zien de ratings en testimonials bij het maken van een keuze ([PvE 46](../bronduidingen/documenten/pve-bijlage-1-2.md)).

**Conflicten**

- **Beoordelingen in de catalogus of extern.** Zie [Aanbod 18](aanbod.md#18-dienstverleners-beoordelen): het Archi-model (leidend) kent geen beoordeling en noemt haar iets om extern te organiseren, het GIV (baseline) heeft een Review. Of beoordelingen in scope zijn, en wat een beoordeling is, is een *vraag aan de product owner* ([todo](../todo.md), Aanbod).

**Open vragen**

Geen.
