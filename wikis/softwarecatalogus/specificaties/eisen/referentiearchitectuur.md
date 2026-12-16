---
id: referentiearchitectuur
type: specificaties
functiegebied: Referentiearchitectuur
pve:
- '72'
- '73'
- '74'
- '75'
- '76'
- '77'
bijgewerkt: 2026-12-12
---

# Referentiearchitectuur

Specificaties voor de functionaliteitgroep *Referentiearchitectuur* (eisen 72–77) van het PvE. Uitleg: [Leeswijzer](../leeswijzer.md). Het classificeren van applicaties aan referentieconcepten staat in [Aanbod 2](aanbod.md#2-software-registreren-en-classificeren), het applicatieoverzicht dat wordt geplot en geëxporteerd in [Gebruik 31](gebruik.md#31-het-eigen-applicatieoverzicht-filteren).

## Proces

Swimlane van het proces rond de referentiearchitectuur, met per taak de PvE-eis. Bron van de plaat: [referentiearchitectuur-proces.bpmn](../processen/referentiearchitectuur-proces.bpmn). De taak *Applicatieoverzicht of portfolio kiezen en filteren* hoort bij [Gebruik 31](gebruik.md#31-het-eigen-applicatieoverzicht-filteren); de gebruik-raadpleger is ook een gebruiker.

![Swimlane: referentiearchitectuur](../processen/referentiearchitectuur-proces.svg)

## Bronnen

Wat elke bron hier levert (zie de [Leeswijzer](../leeswijzer.md#bronnen)):

- [Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) (vastgesteld): bepaalt de inhoud van alle zes eisen, die daarom de status *vastgesteld* hebben. Een criterium uit dit document noemt de rij van zijn tabel in plaats van een paragraaf.
- [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur): een referentieconcept uit een referentiearchitectuur bij een sector, met zes soorten, en het gebruik dat *wordt gebruikt voor* een referentieconcept.
- [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md): beschrijft ook de AMEFF-export van de huidige catalogus.
- [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md): het model dat wordt ingelezen, ontsloten en waarop wordt geplot.
- [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md): de rechten per rol (§12).
- De issues vullen aan waar het document zwijgt: welke views, hoe de API eruitziet, hoe de export is opgebouwd.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [72](#72-applicatieoverzicht-exporteren-als-ameff-bestand) | Applicatieoverzicht exporteren als AMEFF-bestand | Exporteren ArchiMate | Eis | aanvullend | vastgesteld |
| [73](#73-een-nieuwe-gemma-release-importeren) | Een nieuwe GEMMA-release importeren | Importeren ArchiMate | Eis | aanvullend | vastgesteld |
| [74](#74-gemma-concepten-ontsluiten) | GEMMA-concepten ontsluiten | Ontsluiten architectuur concepten | Eis | aanvullend | vastgesteld |
| [75](#75-uitleg-bij-gemma-concepten) | Uitleg bij GEMMA-concepten | Ontsluiten architectuur concepten | Eis | aanvullend | vastgesteld |
| [76](#76-doorverwijzen-naar-gemma-online) | Doorverwijzen naar GEMMA Online | Ontsluiten architectuur concepten | Eis | aanvullend | vastgesteld |
| [77](#77-applicatieoverzichten-plotten-op-een-view) | Applicatieoverzichten plotten op een view | Plotten op views | Eis | aanvullend | vastgesteld |

Hoe de issues van deze functionaliteitgroep zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../../docs/issues.md); die pagina is geen onderdeel van de specificatie.

## Referentiearchitectuur

### 72 Applicatieoverzicht exporteren als AMEFF-bestand

| Kenmerk | Waarde |
|---|---|
| PvE 72 | "Als gebruik-raadpleger wil ik mijn gebruiksdata (pakketoverzicht en koppelingen gelinkt aan de referentiearchitectuur) als AMEFF-bestand exporteren, opdat ik deze kan inlezen in een architectuurtool en kan gebruiken voor mijn gemeentelijke architectuur. Op GEMMA online wordt in een ArchiMate view weergegeven wat nu de relaties zijn tussen de pakketten en het GEMMA model. Zie hiervoor de pagina https://www.gemmaonline.nl/wiki/Softwarecatalogus_AMEFF_export" Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking exporteert het applicatieoverzicht van zijn organisatie, met de koppelingen, als AMEFF-bestand of als Archi-model: het GEMMA-model van de release in de catalogus, met de applicaties en koppelingen ingevoegd in eigen mappen en geplot op de Softwarecatalogus-views. De export bevat wat op dat moment in het applicatieoverzicht is gefilterd; Archi leest haar zonder fouten in, en een architect kan er zijn eigen model telkens mee bijwerken. De export gaat over het GEMMA-model, de gemeentelijke referentiearchitectuur; het Archi-model Softwarecatalogus specificeert de catalogus en is voor de export niet leidend. Deze export is niet de export naar een spreadsheet ([Aanbod 12a](aanbod.md#12a-exporteren-naar-een-spreadsheet)). |
| Informatiemodel | Gebruik van een Softwareproduct door een Afnemer, *wordt gebruikt voor* een Referentieconcept ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)); Koppeling ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)); Referentieconcept, Standaardversie en Buitengemeentelijke voorziening ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)); Afnemer *behoort tot* Sector ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — export |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) rij 72; [#72](../../bronduidingen/issues/72.md) (goedgekeurd); [#114](../../bronduidingen/issues/114.md) (vervallen, r6 als uitleg); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3, §12 |

**Acceptatiecriteria**

*Exporteren*

- **O1** Een gebruik-raadpleger kan zijn gebruiksdata, het applicatieoverzicht en de koppelingen gelinkt aan de referentiearchitectuur, als AMEFF-bestand exporteren, om het in te lezen in een architectuurtool en te gebruiken voor de architectuur van zijn organisatie ([PvE 72](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** "Gebruiker kunnen hun pakketoverzicht en koppelingen exporteren als een AMEFF-bestand via een duidelijke call-to-action." ([document, rij 72](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-72-exporteren-archimate-aanvullend))
- **O3** "De exportfunctionaliteit kan worden aangeroepen met als parameter een lijst van in te voegen pakketten en koppelingen" ([document, rij 72](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-72-exporteren-archimate-aanvullend)).
- **O4** De lijst is het applicatieoverzicht zoals de gebruiker het op dat moment heeft gefilterd ([Gebruik 31](gebruik.md#31-het-eigen-applicatieoverzicht-filteren)): "Uit een pakket overzicht maak je een export. Die export bevat dan de op dat moment gefilterde pakketten en koppelingen." ([#114](../../bronduidingen/issues/114.md) r6). Zonder filter is het het hele applicatieoverzicht.
- **O5** Een gebruiker exporteert alleen het applicatieoverzicht van zijn eigen organisatie; een aanbod-beheerder het portfolio van zijn eigen organisatie, met *is geschikt voor* in plaats van *wordt gebruikt voor*.
- **O6** De knop voor de export staat bij het applicatieoverzicht, naast de andere exports; zo is "duidelijke call-to-action" getoetst.
- **O7** De autorisatiematrix geeft bij "Exporteren ArchiMate" "Ja" aan de aanbod-beheerder, de gebruik-beheerder, de gebruik-raadpleger, de functioneel beheerder en de VNG-raadpleger, en "Nee" aan de bezoeker ([document §12](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- **O8** "De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten." ([document §6.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd)); wat intern is, staat bij [Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties).

*Inhoud van het bestand*

- **O9** "Het exportbestand bevat de elementen en relaties zoals beschreven op de pagina Softwarecatalogus_AMEFF_export." ([document, rij 72](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-72-exporteren-archimate-aanvullend)); die pagina beschrijft de export van de huidige catalogus. Voor de nieuwe catalogus gelden de criteria hieronder; de views in de map *AMEFF export* van het Archi-model zijn niet leidend: het Archi-model specificeert de catalogus, niet de gemeentelijke referentiearchitectuur die gemeenten exporteren.
- **O10** De export voor een organisatie bevat alleen de referentiearchitectuur van de sector waartoe zij behoort (Afnemer *behoort tot* Sector, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-organisatie)).
- **O11** Het bestand is het GEMMA-model van de release in de catalogus, met de applicaties en koppelingen erin gevoegd *(afgeleid: [#72](../../bronduidingen/issues/72.md) voegt elementen en relaties in mappen van het model in en plot ze op de views ervan, en het document eist dat Archi "de toegevoegde views met geplotte pakketten" toont)*.
- **O12** Elke applicatie is een applicatie-element "met properties uit AMEFF export voorbeeld (waaronder een door de SWC gegenereerd uniek Object ID)", in de map "Applications > Applicaties (Softwarecatalogus)" ([#72](../../bronduidingen/issues/72.md), beschrijving, r25).
- **O13** Per referentiecomponent waarvoor de applicatie wordt gebruikt, is er een specialisatierelatie met een eigen uniek Object ID, in de map "Relations > Relaties (Softwarecatalogus)" ([#72](../../bronduidingen/issues/72.md), beschrijving, r25); de relatie heet *wordt gebruikt voor*, de opgave van de afnemer ([Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#ameff-export-van-de-huidige-catalogus-pve-72); [Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties): *gebruikt voor*).
- **O14** De export bevat ook de koppelingen van het applicatieoverzicht *(afgeleid: PvE 72 noemt "pakketoverzicht en koppelingen"; fase 1 van [#72](../../bronduidingen/issues/72.md) leverde alleen applicaties, als stap in de oplevering van toen)*, als flow-relatie tussen twee applicaties (interne koppeling) of met een buitengemeentelijke voorziening (externe koppeling), met de intermediair en de standaardversies die de afnemer bij haar gebruik opgaf (*implementeert*, [Gebruik 41](gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)), zoals de relaties met intermediair en standaard in de export van de huidige catalogus ([Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#ameff-export-van-de-huidige-catalogus-pve-72)). Alle koppelingen met een gebruik van de afnemer gaan mee, wie hun registratie ook beheert: ze staan in haar applicatieoverzicht, dus ook in de export (besluit van de redacteur, 2026-12-12; [Gebruik 40](gebruik.md#40-koppelingen-registreren)).
- **O15** De applicaties worden geplot "in alle occurences van de referentiecomponent op alle Softwarecatalogus views", met de nodes kleiner naarmate er meer applicaties in één referentiecomponent staan ([#72](../../bronduidingen/issues/72.md), beschrijving, r21); zo plot ook de plaat ([77](#77-applicatieoverzichten-plotten-op-een-view)).
- **O16** Het exportbestand bevat "gemeentespecifieke views met daarop geplot de pakketten van de gemeente", en "gemeentespecifieke elementen, relaties en views zijn in apart folders geplaatst" ([#72](../../bronduidingen/issues/72.md), Acceptatiecriteria): kopieën van de Softwarecatalogus-views in de map *Views (Softwarecatalogus)*, met als naam de korte titel (`Titel view SWC`) en de naam van de organisatie ([#72](../../bronduidingen/issues/72.md), fase 2).
- **O17** "Alle vanuit de SWC ingevoegde objecten hebben een property `Bron=Softwarecatalogus`", ook de relaties ([#72](../../bronduidingen/issues/72.md) r34).
- **O18** Het model heet naar de organisatie die exporteert, zonder de soort organisatie ervoor (ook een samenwerking exporteert).
- **O19** Eigenschappen worden op naam herkend, niet op hun technische sleutel: zie [73](#73-een-nieuwe-gemma-release-importeren).
- **O20** "Het exportbestand bevat metadata zoals datum en GEMMA-versie" ([document, rij 72](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-72-exporteren-archimate-aanvullend)).
- **O21** De bestandsnaam bevat de exportdatum en de naam van de organisatie, "bijvoorbeeld `01-05-2025_Softwarecatalogus_AMEFF_export_Zeist.xml`" ([#72](../../bronduidingen/issues/72.md), beschrijving).
- **O22** "De architectuurtool Archi importeert het AMEFF-exportbestand zonder foutmeldingen en toont de toegevoegde views met geplotte pakketten correct." ([document, rij 72](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-72-exporteren-archimate-aanvullend))

*Roundtrippen met Archi*

- **O23** De export is er ook in het eigen opslagformaat van Archi (`.archimate`), naast AMEFF.
- **O24** Een architect kan zijn eigen architectuurmodel telkens opnieuw bijwerken met een nieuwe export uit de catalogus (roundtrippen): een ingevoegd object houdt bij een volgende export hetzelfde Object ID, en is herkenbaar aan `Bron=Softwarecatalogus`, zodat het wordt bijgewerkt en niet verdubbeld.

**Conflicten**

Geen.

**Open vragen**

Geen.

### 73 Een nieuwe GEMMA-release importeren

| Kenmerk | Waarde |
|---|---|
| PvE 73 | "Als functioneel beheerder wil ik dat een nieuwe release van het GEMMA ArchiMate-model gebruiksvriendelijk ingelezen kan worden in de softwarecatalogus, waarbij de relaties die al zijn gemaakt tussen pakketten en de GEMMA blijven bestaan, opdat gemeenten overal dezelfde GEMMA versie zien. Ga naar https://www.gemmaonline.nl/wiki/Download_GEMMA_ArchiMate-repository voor meer informatie over het AMEFF bestand." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder leest een nieuwe release van het GEMMA-model in als AMEFF-bestand of Archi-model dat hij zelf kiest. De catalogus valideert het bestand, werkt alle elementen, relaties en views bij, ook verwijderingen, en houdt de relaties van applicaties, gebruik en koppelingen met de GEMMA vast op het Object ID. Na afloop ziet hij wat er is gewijzigd; mislukt de import, dan blijft de vorige release staan. Iedereen ziet dezelfde release, met haar versie. |
| Informatiemodel | Referentieconcept uit een referentiearchitectuur, met Referentiecomponent en Technologiecomponent; Standaard, Standaardversie en Buitengemeentelijke voorziening ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)); Cloud dienstverleningsmodel ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)); de elementen van het [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud). |
| Type | Functioneel — import (beheer); niet-functioneel — performance |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) rij 73; [#71](../../bronduidingen/issues/71.md) (goedgekeurd); [#72](../../bronduidingen/issues/72.md) (goedgekeurd, r27); [#148](../../bronduidingen/issues/148.md) (goedgekeurd); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

*Importeren*

- **O1** Een functioneel beheerder kan een nieuwe release van het GEMMA ArchiMate-model gebruiksvriendelijk inlezen; de relaties die al zijn gemaakt tussen applicaties en de GEMMA blijven bestaan, zodat gemeenten overal dezelfde GEMMA-versie zien ([PvE 73](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** "De functioneel beheerder kan met behulp van documentatie zelfstandig een nieuwe versie van het GEMMA AMEFF-bestand importeren" ([document, rij 73](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend)).
- **O3** Hij selecteert zelf het bestand om te importeren, en alleen geldige AMEFF-bestanden kunnen worden geïmporteerd ([#71](../../bronduidingen/issues/71.md) r7).
- **O4** Naast AMEFF leest de import ook het eigen opslagformaat van Archi (`.archimate`), zoals de export het levert ([72](#72-applicatieoverzicht-exporteren-als-ameff-bestand), roundtrippen).
- **O5** Geldig is: valide tegen het XML-schema van het ArchiMate Exchange Format (bij AMEFF). Een element zonder Object ID en een dubbele korte titel van een view ([#122](../../bronduidingen/issues/122.md) r14) meldt de import als waarschuwing.
- **O6** Gebruiksvriendelijk is getoetst met een gebruikerstest: de functioneel beheerder importeert een release met alleen de documentatie.
- **O7** De autorisatiematrix geeft "Importeren ArchiMate" alleen aan de functioneel beheerder ([document §12](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- **O8** "Het importeren van het GEMMA AMEFF-bestand duurt niet langer dan 2 minuten (grootte nu 14MB)" ([document, rij 73](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend)); de norm groeit mee met het bestand: 2 minuten per 14 MB.
- **O9** Eigenschappen worden op naam herkend (`Object ID`, `GEMMA type`, `Publiceren`, `Titel view SWC`), niet op de `propertyDefinition identifier`, want die "is de technische sleutel en is dynamisch" ([#72](../../bronduidingen/issues/72.md) r27); dat geldt ook voor de export ([72](#72-applicatieoverzicht-exporteren-als-ameff-bestand)).

*Resultaat en fouten*

- **O10** Na een import toont de catalogus het resultaat: wat er is gebeurd ([#71](../../bronduidingen/issues/71.md) r7), met per soort (views, elementen, relaties) het aantal toegevoegd, gewijzigd en verwijderd ([#71](../../bronduidingen/issues/71.md) r13).
- **O11** "Bij fouten krijgt de functioneel een duidelijke foutmelding, inclusief aanwijzingen wat gecorrigeerd moet worden." ([document, rij 73](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend)); een foutmelding is duidelijk als zij het element of de regel noemt en zegt wat er mis is.
- **O12** "Bij een mislukte import wordt automatisch teruggeschakeld naar de vorige GEMMA-versie zonder gegevensverlies." ([document, rij 73](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend))
- **O13** "De GEMMA versie van een succesvol ingelezen AMEFF-bestand is zichtbaar" ([document, rij 73](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend)); de versie is de eigenschap *Release* van het model ([#148](../../bronduidingen/issues/148.md): "om versie te tonen").
- **O14** Er is per referentiearchitectuur één actuele referentiearchitectuurrelease in de catalogus; zoeken, filteren, uitleg, links, plaat en export gebruiken haar *(afgeleid: PvE 73 "opdat gemeenten overal dezelfde GEMMA versie zien")*.

*Wijzigingen en relaties*

- **O15** "Alle elementen, relaties en views uit het GEMMA AMEFF-bestand worden bijgewerkt, dus ook verwijderingen" ([document, rij 73](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend)).
- **O16** "De bestaande relaties tussen pakketten, koppelingen en de GEMMA blijven behouden." ([document, rij 73](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend))
- **O17** "Uitzondering is het verwijderen van relaties tussen pakketten, koppelingen en de GEMMA-architectuur. Deze zijn altijd te herstellen door dezelfde referentiecomponent (met hetzelfde Object ID) opnieuw aan te bieden." ([document, rij 73](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend))
- **O18** De catalogus legt de relatie van een applicatie, gebruik of koppeling met een referentieconcept, standaard of standaardversie vast op het Object ID, niet op het ArchiMate-ID van het bestand ([#148](../../bronduidingen/issues/148.md): het Object ID is stabiel, "onder controle van VNGR"; het ArchiMate-ID genereert Archi).
- **O19** Verdwijnt een referentieconcept uit de GEMMA, dan wordt de relatie ermee niet verwijderd maar niet meer getoond in zoeken, filteren, plaat en export; komt het concept met hetzelfde Object ID terug, dan is de relatie er weer *(afgeleid: het document laat de import alles bijwerken, behalve het verwijderen van deze relaties, die "altijd te herstellen" zijn)*.
- **O20** De import leidt uit de route buitengemeentelijke voorziening *realiseert* applicatieservice *realiseert* standaard de relatie Buitengemeentelijke voorziening *realiseert* Standaard af; een koppeling verwijst niet naar een applicatieservice, die de catalogus alleen als filter gebruikt ([74](#74-gemma-concepten-ontsluiten)). Daaruit komt de keuzelijst voor de aansluiting aan de kant van een voorziening ([Gebruik 41](gebruik.md#41-standaard-en-toelichting-bij-een-koppeling); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud); besluit van de redacteur, 2026-12-13).
- **O21** Een element met hetzelfde Object ID en andere eigenschappen is een wijziging, geen nieuw element; de relaties met applicaties volgen *(afgeleid: [#71](../../bronduidingen/issues/71.md), Inzichten)*.
- **O22** Het resultaat van de import noemt de applicaties en gebruiken waarvan een relatie met een referentieconcept, standaard of standaardversie niet meer wordt getoond. De catalogus stuurt aanbieders en afnemers daarover geen signaal; de functioneel beheerder benadert zo nodig zelf de beheerders.
- **O23** Een standaardversie die in de nieuwe release de status Einde ondersteuning of Teruggetrokken krijgt, blijft bij de applicaties die haar ondersteunen, met die status: zie [Aanbod 1](aanbod.md#1-zoeken-en-filteren-op-standaarden).

*Meerdere modellen*

- **O24** De import leest een model in met een eigen model-ID, zodat een tweede referentiearchitectuur of een tweede model de GEMMA niet overschrijft *(afgeleid: de catalogus ondersteunt de referentiearchitecturen van meerdere sectoren, [Aanbod 2](aanbod.md#2-software-registreren-en-classificeren); [#148](../../bronduidingen/issues/148.md) vraagt een `model-id` "geschikt voor opvragen meerdere ArchiMate-modellen")*.

**Conflicten**

Geen.

**Open vragen**

Geen.

### 74 GEMMA-concepten ontsluiten

| Kenmerk | Waarde |
|---|---|
| PvE 74 | "Als gebruiker van de Softwarecatalogus wil ik beschikken over de GEMMA architectuurconcepten (referentiecomponenten, standaarden, applicatieservices, etc), opdat deze beschikbaar zijn voor het meta-dateren, zoeken en filteren van pakketten en diensten" Rol: Alle; organisatie: Alle. |
| Omschrijving | De catalogus stelt de concepten van de ingelezen referentiearchitectuur beschikbaar om applicaties en diensten te classificeren, te zoeken en te filteren: in de schermen als filters en in het vrij zoeken, en via een openbare API die de ArchiMate-modellen leest. Iedereen gebruikt ze, ook zonder account. Hier staat ook de eis die voor de hele functionaliteitgroep geldt: de catalogus is voorbereid op meer soorten referentieconcept dan de referentiecomponent. |
| Informatiemodel | Referentieconcept uit een referentiearchitectuur bij een Sector, met Referentiecomponent, Technologiecomponent en Bedrijfsobject; Standaard en Standaardversie; GEMMA-domein, waarin een referentieconcept *is ingedeeld* ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)); de elementen van het [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud). |
| Type | Functioneel — raadplegen; API |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) inleiding, rij 74; [#70](../../bronduidingen/issues/70.md) (goedgekeurd); [#146](../../bronduidingen/issues/146.md) (goedgekeurd); [#148](../../bronduidingen/issues/148.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

*Voor de hele functionaliteitgroep*

- **O1** "Voor de acceptatiecriteria geldt dat de oplossing voorbereid moet zijn op meerdere invullingen van Referentieconcept, met als startpunt de referentiecomponent." ([document, inleiding van de tabel](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#alle-eisen-voorbereid-op-meerdere-referentieconcepten-aanvullend)); dat geldt voor 72–77.
- **O2** Een referentieconcept komt uit een referentiearchitectuur bij een sector; de soorten zijn referentiecomponent, technologiecomponent, bedrijfsobject, standaard, standaardversie en buitengemeentelijke voorziening ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentieconcept)). Een nieuwe soort vraagt geen nieuwe functionaliteit *(afgeleid: import, filters, plaat en export werken op referentieconcepten; een filter is een selectie op ArchiMate-type en `GEMMA type`, [#146](../../bronduidingen/issues/146.md), Inzichten)*.

*Beschikbaar voor classificeren, zoeken en filteren*

- **O3** Een gebruiker beschikt over de GEMMA-architectuurconcepten (referentiecomponenten, standaarden, applicatieservices en andere), voor het meta-dateren, zoeken en filteren van applicaties en diensten ([PvE 74](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O4** Meta-dateren is het classificeren van een applicatie bij het registreren: zie [Aanbod 2](aanbod.md#2-software-registreren-en-classificeren) *(afgeleid: [#70](../../bronduidingen/issues/70.md), Ontbrekend)*.
- **O5** "Gebruikers kunnen zoeken en filteren op basis van GEMMA-architectuur, zoals referentiecomponenten, standaarden, applicatieservices en/of domeinen." ([document, rij 74](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-74-ontsluiten-architectuurconcepten-aanvullend))
- **O6** De filters, en hoe hun concepten in het model te herkennen zijn: referentiecomponenten (`application-component`, `GEMMA type=Referentiecomponent`), standaarden (`Constraint`, `GEMMA type=Standaard`), doelgroepen (`BusinessRole`, `GEMMA subtype=Doelgroep`), applicatieservices (`ApplicationService`, alleen de bovenste in de hiërarchie, met de doelgroepen als wortel) GEMMA-domeinen (`Grouping`, `GEMMA subtype=Domein`) en bedrijfsfuncties (`BusinessFunction`, de hiërarchie tot en met `GEMMA type=Bedrijfsfunctie`, met de GEMMA-domeinen als wortel) ([#146](../../bronduidingen/issues/146.md) r3).
- **O7** Technologiecomponenten (`GEMMA type=Technologiecomponent`) zijn een eigen filter, voor systeemsoftware, zoals referentiecomponenten voor applicaties ([Aanbod 2](aanbod.md#2-software-registreren-en-classificeren)).
- **O8** Het GEMMA-domein is een eigen filter en de top van de hiërarchie van bedrijfsfuncties ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gemma-domein)).
- **O9** Vrij zoeken vindt applicaties ook op de naam van een referentiecomponent of standaard waaraan ze gekoppeld zijn.
- **O10** De hiërarchieën volgen de relaties in de view *Softwarecatalogus afgeleide relaties* ([#146](../../bronduidingen/issues/146.md) r3).
- **O11** Zolang de GEMMA `GEMMA subtype` gebruikt (in de release van 2026-10-02 voor Doelgroep en Domein), herkent de catalogus doelgroepen daaraan; daarna aan `GEMMA type` ([#146](../../bronduidingen/issues/146.md) r4: "We gaan GEMMA subtype specifiek voor de nieuwe SWC al uitfaseren"; [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md)).
- **O12** Filteren op een applicatieservice, doelgroep of bedrijfsfunctie toont de applicaties die gekoppeld zijn aan een referentiecomponent die daarbij hoort *(afgeleid: een applicatie is gekoppeld aan referentiecomponenten, [Aanbod 2](aanbod.md#2-software-registreren-en-classificeren); de andere concepten hangen daar in de GEMMA aan, [#146](../../bronduidingen/issues/146.md), Inzichten)*.

*Architectuurstatus*

- **O13** De catalogus toont in filters, zoeken en keuzelijsten alleen concepten met de [architectuurstatus](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentieconcept) *in gebruik* of *einde ondersteuning*; een concept *in ontwikkeling* ziet een gebruiker niet.
- **O14** Een concept met de architectuurstatus *einde ondersteuning* blijft getoond waar het eerder is gekozen (een classificatie, een gebruik, een compliancy), maar is niet meer te kiezen voor een nieuwe toekenning.
- **O15** Krijgt een gekozen concept in een nieuwe release de architectuurstatus *einde ondersteuning*, dan blijft de toekenning staan *(afgeleid: het vorige criterium; zo ook de beheerstatus van een standaardversie, [Aanbod 4](aanbod.md#4-ondersteunde-standaarden-en-testrapporten))*.
- **O16** De functioneel beheerder ziet in de beheerschermen de concepten met elke architectuurstatus.

*API*

- **O17** "De GEMMA-architectuur is opvraagbaar met een API" en "De API is testbaar" ([document, rij 74](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-74-ontsluiten-architectuurconcepten-aanvullend)).
- **O18** De API levert de concepten met elke architectuurstatus, met de status erbij; wie de API gebruikt, filtert zelf. Zo blijft de API gelijk aan het ingelezen model, en verwijst geen relatie naar een concept dat ontbreekt (besluit van de redacteur, 2026-12-13).
- **O19** De API leest alleen: "update is geen eis, update van gehele model via de import" ([#70](../../bronduidingen/issues/70.md) r14).
- **O20** De API is openbaar: iedereen leest de modellen, ook zonder account.
- **O21** Testbaar betekent gedocumenteerd: "De AMEFF API kan ik niet testen zolang deze niet gedocumenteerd is." ([#70](../../bronduidingen/issues/70.md) r18); de documentatie legt elke operatie, elke queryparameter en de betekenis van elk ID uit, ook hoe je filtert op een eigenschap ([#70](../../bronduidingen/issues/70.md) r14; [#148](../../bronduidingen/issues/148.md)).
- **O22** De API is "geschikt voor opvragen meerdere ArchiMate-modellen": `/models` levert de lijst van modellen, en elke vraag noemt het model met zijn `model-id`, niet met zijn naam, want "namen veranderen" ([#148](../../bronduidingen/issues/148.md)).
- **O23** Het model-object levert de eigenschappen *Release*, *Object ID*, *Publiceren* en *Type model*, niet het hele model ([#148](../../bronduidingen/issues/148.md)).
- **O24** Het Object ID is te gebruiken als queryparameter en als deel van een stabiele URI; de API werkt ook voor een model zonder Object ID ([#148](../../bronduidingen/issues/148.md)).
- **O25** Elementen en relaties hebben hun ArchiMate-type; relaties zijn te filteren op type, elementen op de eigenschappen van de filters hierboven ([#148](../../bronduidingen/issues/148.md); [#146](../../bronduidingen/issues/146.md) r3).
- **O26** Eigenschappen staan overal met hun naam; lege eigenschappen worden weggelaten ([#148](../../bronduidingen/issues/148.md)).
- **O27** Views: "Zonder id een lijst van view-id's ophalen, met id de viewdefinitie ophalen" ([#148](../../bronduidingen/issues/148.md)).

*Wie*

- **O28** Iedereen, ook zonder account, raadpleegt de GEMMA-concepten: filters, zoeken, uitleg ([75](#75-uitleg-bij-gemma-concepten)), links ([76](#76-doorverwijzen-naar-gemma-online)) en de API ([PvE 74](../../bronduidingen/documenten/pve-bijlage-1-2.md): rol en organisatie "Alle"). De autorisatiematrix, die "Ontsluiten architectuur concepten" alleen aan de functioneel beheerder geeft (§12), is daarop bijgewerkt in [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten).

**Conflicten**

Geen.

**Open vragen**

- **Concepten zonder of met een voorlopige status.** In de release van 2026-10-02 hebben alle bedrijfsobjecten en enkele andere concepten geen GEMMA status, en zijn alle technologiecomponenten *in ontwikkeling*; met het eerste criterium van *Architectuurstatus* toont de catalogus ze niet. De GEMMA moet ze een status geven ([todo](../../todo.md), voor de beheerder van de GEMMA; besluit van de redacteur, 2026-12-13).

### 75 Uitleg bij GEMMA-concepten

| Kenmerk | Waarde |
|---|---|
| PvE 75 | "Als gebruiker van de Softwarecatalogus wil ik waar GEMMA-concepten worden getoond, wil ik dat GEMMA-concepten worden uitgelegd of verklaard, zodat ik in één keer kan zien wat deze inhoud. (Glossary)" Rol: Alle; organisatie: Alle. |
| Omschrijving | Overal waar de catalogus een GEMMA-concept toont (filter, lijst, applicatiepagina, plaat), kan de gebruiker de definitie zien zonder de pagina te verlaten. De definitie komt uit het ingelezen model en is ook via de API op te vragen. |
| Informatiemodel | Referentieconcept met Definitie en Toelichting, Standaard met Beheerder en URL, en Standaardversie (*documentation* en de eigenschappen Toelichting, Beheerder en URL in het [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud); [GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) rij 75; [#106](../../bronduidingen/issues/106.md) (goedgekeurd) |

**Acceptatiecriteria**

- **O1** Waar GEMMA-concepten worden getoond, worden ze uitgelegd, zodat de gebruiker in één keer ziet wat ze inhouden ([PvE 75](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** "Onderdelen van de GEMMA-architectuur en de definitie zijn met een (linked data) API opvraagbaar." ([document, rij 75](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-75-uitleg-bij-gemma-concepten-glossary-aanvullend)); de API is die van [74](#74-gemma-concepten-ontsluiten), ook in de views ([#106](../../bronduidingen/issues/106.md)).
- **O3** "Definities worden weergegeven via een interactieve optie binnen de softwarecatalogus" ([document, rij 75](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-75-uitleg-bij-gemma-concepten-glossary-aanvullend)).
- **O4** De uitleg staat bij elk GEMMA-concept in filters, lijsten en op applicatiepagina's, niet alleen in de plaat *(afgeleid: PvE 75 "waar GEMMA-concepten worden getoond")*; in de plaat is het de tooltip van [77](#77-applicatieoverzichten-plotten-op-een-view).
- **O5** De API is *linked data* doordat elk concept een stabiele URI heeft met zijn Object ID ([74](#74-gemma-concepten-ontsluiten)); een linked-data-formaat (JSON-LD, RDF) komt er alleen als een afnemer erom vraagt.
- **O6** De definitie is de documentatie van het element in het ingelezen model, en verandert mee met een nieuwe release *(afgeleid: de catalogus heeft geen eigen lijst; [#106](../../bronduidingen/issues/106.md), Inzichten)*. Naast de definitie toont de uitleg de toelichting van het concept, als het model die heeft, en bij een standaard de beheerder en een link naar de standaard bij de beheerder ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentieconcept): Toelichting; [Standaard](../informatiemodel%20en%20begrippen/giv-gemeenten.md#standaard): Beheerder, URL).
- **O7** In een formulier kiest de gebruiker een referentieconcept, zoals een referentiecomponent of een bedrijfsfunctie (*is geschikt voor*, [Aanbod 2](aanbod.md#2-software-registreren-en-classificeren); *wordt gebruikt voor*, [Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties)), in een zoekbare keuzelijst op naam en definitie, met de definitie bij elke optie; kiezen op de plaat is een wens ([77](#77-applicatieoverzichten-plotten-op-een-view)).
- **O8** De uitleg bij velden en knoppen van de catalogus zelf is iets anders: de toelichtende teksten van de functioneel beheerder (PvE 23, [Begrippen](../informatiemodel%20en%20begrippen/begrippen.md)).

**Conflicten**

Geen.

**Open vragen**

Geen.

### 76 Doorverwijzen naar GEMMA Online

| Kenmerk | Waarde |
|---|---|
| PvE 76 | "Als gebruiker van de Softwarecatalogus wil ik vanuit de GEMMA architectuurconcepten (referentiecomponenten, standaarden, etc) worden doorverwezen naar GEMMA online, opdat ik direct toegang heb tot de detail architectuurinformatie" Rol: Alle; organisatie: Alle. |
| Omschrijving | Elk GEMMA-concept dat de catalogus toont, linkt naar zijn pagina op GEMMA Online, die opent in een nieuw tabblad. De link is de basis-URL van GEMMA Online, die de functioneel beheerder per omgeving instelt, met het Object ID van het concept. In een plaat zit de link op een icoon, zodat slepen en klikken elkaar niet hinderen. |
| Informatiemodel | Referentieconcept, Standaard en Standaardversie ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)), met het Object ID uit het [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud). |
| Type | Functioneel — raadplegen; configuratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) rij 76; [#69](../../bronduidingen/issues/69.md) (goedgekeurd); [#71](../../bronduidingen/issues/71.md) (goedgekeurd, r13); [#122](../../bronduidingen/issues/122.md) (goedgekeurd, r14) |

**Acceptatiecriteria**

- **O1** Vanuit de GEMMA-architectuurconcepten (referentiecomponenten, standaarden en andere) wordt de gebruiker doorverwezen naar GEMMA Online, voor de detailinformatie over de architectuur ([PvE 76](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** "De basis-URL naar GEMMA online is door functioneel beheerder te definiëren." ([document, rij 76](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-76-doorverwijzen-naar-gemma-online-aanvullend))
- **O3** "De acceptatieomgeving en de productieomgeving hebben ieder een eigen basis-URL die respectievelijk naar de staging- en productieomgeving van GEMMA online verwijst" ([document, rij 76](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-76-doorverwijzen-naar-gemma-online-aanvullend)).
- **O4** De basis-URL staat in de configuratie, niet bij de import: "deze URL wijzigt zeer zelden, niet bij iedere import" ([#71](../../bronduidingen/issues/71.md) r13).
- **O5** "Elk element uit de GEMMA-architectuur bevat een link naar de relevante detailpagina op GEMMA online. Wanneer men op de link klikt opent in een nieuw tabblad de gekoppelde detailpagina." ([document, rij 76](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-76-doorverwijzen-naar-gemma-online-aanvullend))
- **O6** De link is de basis-URL met het pad `/wiki/GEMMA/id-{Object ID}`, "Waarbij je het Object ID vervangt met de waarde van de property Object ID" ([#69](../../bronduidingen/issues/69.md) r8), niet met het ArchiMate-ID ([#122](../../bronduidingen/issues/122.md) r14).
- **O7** Links staan onder meer bij de standaarden van een applicatie en bij de elementen in views ([#69](../../bronduidingen/issues/69.md) r5), en bij elk ander GEMMA-concept dat de catalogus toont, in lijsten en filters *(afgeleid: het document zegt "Elk element uit de GEMMA-architectuur")*.
- **O8** De doorverwijzing geldt voor de GEMMA, de referentiearchitectuur van de sector gemeenten: een element uit het GEMMA-model zonder Object ID krijgt geen link en geen icoon. Hoe andere sectoren naar hun referentiearchitectuur verwijzen, kiezen zij zelf; dat valt buiten de scope van deze eis.
- **O9** In een view is niet het hele element aanklikbaar, maar een icoon achter de naam ([#69](../../bronduidingen/issues/69.md) r5): "hooveren boven icoon toont een 'klik'-vingertje, hooveren boven een element toont een 'sleep'-handje" ([#69](../../bronduidingen/issues/69.md) r12).

**Conflicten**

Geen.

**Open vragen**

Geen.

### 77 Applicatieoverzichten plotten op een view

| Kenmerk | Waarde |
|---|---|
| PvE 77 | "Als gebruiker wil ik de pakketoverzichten of portfolio's die ik mag inzien, kunnen plotten op een GEMMA-view waarop ik kan inzoomen en die ik kan downloaden als SVG, zodat ik een duidelijk overzicht heb en deze kan gebruiken ter ondersteuning van gesprekken." Rol: Alle; organisatie: Alle. |
| Omschrijving | Een gebruiker kiest een applicatieoverzicht dat hij mag inzien, of het portfolio van een aanbieder, en een view uit de GEMMA, en ziet de applicaties in de referentiecomponenten waarvoor ze worden gebruikt (of waarvoor ze geschikt zijn). De view ziet eruit als op GEMMA Online, toont de definitie van een element als hij erover beweegt, is in te zoomen en te downloaden als SVG. |
| Informatiemodel | Gebruik van een Softwareproduct, *wordt gebruikt voor* een Referentieconcept ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)); Applicatie *is geschikt voor* een Referentiecomponent ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)); de views van het [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md). |
| Type | Functioneel — raadplegen; niet-functioneel — weergave, toegankelijkheid, performance; plaat als menu: functioneel — navigatie |
| Prioriteit | Eis; plaat als menu: Wens |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) rij 77; [#68](../../bronduidingen/issues/68.md) (goedgekeurd); [#122](../../bronduidingen/issues/122.md) (goedgekeurd); [#123](../../bronduidingen/issues/123.md) (goedgekeurd); [#72](../../bronduidingen/issues/72.md) (goedgekeurd, r21); [#160](../../bronduidingen/issues/160.md) (goedgekeurd, r7, r9, r11–r13); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

*Wat wordt geplot*

- **O1** Een gebruiker kan de applicatieoverzichten of portfolio's die hij mag inzien, plotten op een GEMMA-view waarop hij kan inzoomen en die hij kan downloaden als SVG ([PvE 77](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** "Gebruikers kunnen de pakketoverzichten of portfolio's die zij mogen inzien, visualiseren op een GEMMA-view." ([document, rij 77](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend))
- **O3** Welke applicatieoverzichten een gebruiker mag inzien, staat bij [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik); hij plot een applicatieoverzicht zoals hij het heeft gefilterd ([Gebruik 31](gebruik.md#31-het-eigen-applicatieoverzicht-filteren): "een overzichtelijk lijst die ik kan plotten op architectuurplaten") *(afgeleid: PvE 77 "die ik mag inzien")*.
- **O4** Een portfolio is het aanbod van een aanbieder ([Begrippen](../informatiemodel%20en%20begrippen/begrippen.md)); iedereen raadpleegt het aanbod ([Aanbod 1](aanbod.md#1-zoeken-en-filteren-op-standaarden)), dus iedereen kan een portfolio plotten *(afgeleid)*.
- **O5** "De GEMMA-view toont de relaties tussen pakketten en referentiecomponenten. De oplossing is voorbereid op het tonen van de relaties met andere referentieconcepten zoals applicatieservices of diensten." ([document, rij 77](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend))
- **O6** Een applicatie uit een applicatieoverzicht staat in de nodes van de referentiecomponenten waarvoor het gebruik *wordt gebruikt voor* ([Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties)); een applicatie uit een portfolio in die waarvoor de applicatie *is geschikt voor* ([Aanbod 2](aanbod.md#2-software-registreren-en-classificeren)) *(afgeleid: de opgave van de afnemer en die van de aanbieder, zoals in de huidige export, [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#ameff-export-van-de-huidige-catalogus-pve-72))*. Elk gebruik *wordt gebruikt voor* minstens één referentieconcept ([Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties)), dus elke applicatie uit een applicatieoverzicht heeft een plek op de view.
- **O7** De applicaties worden geplot in de nodes van de referentiecomponenten, in alle voorkomens op de view, met kleinere nodes naarmate er meer applicaties zijn ([#72](../../bronduidingen/issues/72.md) r21); zo plot ook de export ([72](#72-applicatieoverzicht-exporteren-als-ameff-bestand)).
- **O8** Ook bij veel applicaties in één referentiecomponent zijn de namen van de applicaties leesbaar ([#72](../../bronduidingen/issues/72.md) r21: kleinere nodes zijn "lelijk bij meer dan 2 applicaties"). Hoe, ontwerpt de leverancier; suggesties zijn een layout-algoritme (zoals tiling) dat de nodes van referentiecomponenten groter maakt, en boven een aantal applicaties (bijvoorbeeld 6) het aantal in de node, met de namen in de tooltip.

*Welke views*

- **O9** "Gebruikers selecteren eerst de GEMMA-view waarop ze het pakketoverzicht geplot willen hebben." ([document, rij 77](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend))
- **O10** De keuze bestaat minimaal uit de Softwarecatalogus-views: de views met `Publiceren=Softwarecatalogus en GEMMA Online en redactie`, met referentiecomponenten die groot genoeg zijn om in te plotten. "Het goed weergeven van deze views is minimale eis. Wel moet het mogelijk zijn om ook andere views in de Softwarecatalogus te gebruiken." ([#68](../../bronduidingen/issues/68.md) r4)
- **O11** Een view toont als titel de korte titel uit `Titel view SWC` als die er is, anders de naam, en daaronder de toelichting (*documentation*) ([#122](../../bronduidingen/issues/122.md) r8; [#68](../../bronduidingen/issues/68.md) r4). Een dubbele korte titel is een fout in de GEMMA, die de GEMMA herstelt ([#122](../../bronduidingen/issues/122.md) r14).
- **O12** Ook een view uit een ander ingelezen model is te gebruiken; de API vraagt dan views en elementen op uit dat model ([#68](../../bronduidingen/issues/68.md) r10).

*Weergave*

- **O13** "De GEMMA-views maken gebruik van de ArchiMate-symbolen, zoals beschreven op DisplayArchiMateGlossary" ([document, rij 77](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend)).
- **O14** "De SVG moet consistent zijn met de visuele stijl en structuur van GEMMA Online." ([document, rij 77](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend))
- **O15** Consistent betekent onder meer: elementen en relaties in "`Segoe UI 9 regular`" ([#68](../../bronduidingen/issues/68.md) r16), en een note (legenda) "default links uitlijnen en geen tooltip tonen" ([#68](../../bronduidingen/issues/68.md) r23). De toets is een set testviews met nesting, relaties met bendpoints en labels, kruisende relaties, groupings als achtergrond, elementen uit de motivatielaag en notes met een legenda ([#68](../../bronduidingen/issues/68.md) r4, r10), vergeleken met dezelfde views op GEMMA Online *(afgeleid: [#68](../../bronduidingen/issues/68.md), Inzichten)*.
- **O16** De weergave werkt in de actuele versies van Edge, Chrome en Firefox, de browsers die bezoekers het meest gebruiken ([#68](../../bronduidingen/issues/68.md) r19; [#160](../../bronduidingen/issues/160.md) r7). Dit geldt voor de hele interface: zie [UX, Vormgeving en componenten](ux-vormgeving.md#breedtes-en-schermformaten).
- **O17** Een view met het grootste applicatieoverzicht in de catalogus is binnen 3 seconden na de opdracht tot plotten zichtbaar en bedienbaar: de applicaties staan op de view, en tooltips, zoomen en de links werken. Een besluitnemer vond 30 seconden "te lang" en noemde 3 seconden "heel mooi" ([#68](../../bronduidingen/issues/68.md) r11); een grote view kon zichtbaar zijn en pas 20 seconden later bedienbaar ([#160](../../bronduidingen/issues/160.md) r12).
- **O18** De toets van de laadtijd plot het applicatieoverzicht met de meeste applicaties op de view met de meeste nodes, beide in de catalogus op het moment van de toets (begin 2026: de view *Poster basisbeveiligingsniveau van referentiecomponenten* in het GEMMA-model, map *Views › 6. Thema-architecturen › Privacy en informatiebeveiliging › Informatiebeveiliging* (id-50685fee30484963a4050ea10e6d5e25), 388 nodes, [#160](../../bronduidingen/issues/160.md) r13). De norm geldt in elk van de actuele versies van Edge, Chrome en Firefox, zonder extensies, op een laptop met een Intel Core i5 of gelijkwaardig, 16 GB werkgeheugen en een SSD ([#160](../../bronduidingen/issues/160.md) r9).
- **O19** De poster in 3 seconden is de grens: een view met niet meer nodes dan die poster is zichtbaar en bedienbaar binnen de norm; een view met meer nodes is een grote view, en tijdens het laden ziet de gebruiker dat het even kan duren (besluit van de redacteur, 2026-12-03; [#160](../../bronduidingen/issues/160.md) r11, r12).
- **O20** "De SVG bevat de definities van de getoonde elementen en toont deze als over een element wordt gehovered." ([document, rij 77](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend)); dat is de uitleg van [75](#75-uitleg-bij-gemma-concepten). Elk element in de view linkt via een icoon naar GEMMA Online ([76](#76-doorverwijzen-naar-gemma-online)).

*Inzoomen en downloaden*

- **O21** "Gebruikers kunnen inzoomen op specifieke delen." ([document, rij 77](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend))
- **O22** Zoomen is soepel, met verschuiven, een knop om terug te gaan naar de beginstand, ondersteuning van touchscreens en een scherpe weergave bij elke zoom ([#123](../../bronduidingen/issues/123.md), beschrijving); zoomen met het muiswiel en slepen, met knoppen voor plus, min en reset ([#123](../../bronduidingen/issues/123.md) r11, r12).
- **O23** Bij de plaat staat een korte uitleg over zoomen en navigeren ([#123](../../bronduidingen/issues/123.md) r11: "In het definitieve ontwerp zal er nog een uitleg nodig zijn").
- **O24** Zoomen, verschuiven, reset en de links in de view zijn ook met het toetsenbord te bedienen *(afgeleid: "De softwarecatalogus voldoet aan de eisen van digitoegankelijk", PvE 89, wettelijke eis; WCAG eist dat alle functionaliteit met het toetsenbord bedienbaar is)*.
- **O25** Een knop opent de view op volledige schermgrootte.
- **O26** "De GEMMA-view kan worden gedownload als SVG-bestand." en "De gedownloade SVG bevat duidelijke en correcte informatie." ([document, rij 77](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend)); duidelijk en correct, en consistent met GEMMA Online, is getoetst met de vergelijking van de testviews hierboven.

*Wie*

- **O27** De autorisatiematrix geeft bij "Plotten op views" "Ja" aan de aanbod-beheerder, de gebruik-beheerder, de gebruik-raadpleger, de functioneel beheerder en de VNG-raadpleger ([document §12](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- **O28** Ook een bezoeker, met of zonder account, plot: portfolio's, geen applicatieoverzichten, want die mag hij niet inzien ([Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik)). De autorisatiematrix, die de bezoeker bij "Plotten op views" "Nee" geeft (§12), is daarop bijgewerkt in [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten).

*Plaat als menu (wens)*

- **O29** Wens: de startpagina toont de GEMMA-applicatiearchitectuur met klikbare referentiecomponenten; een klik toont de geschikte applicaties. De weergave is die van deze eis; beginschermen per rol staan in [Beheren content en configuratie 26](beheren-content-en-configuratie.md#26-beginschermen-per-rol).
- **O30** Wens: in een formulier kiest de gebruiker referentiecomponenten ook door ze op die plaat aan te klikken, naast de keuzelijst van [75](#75-uitleg-bij-gemma-concepten).

**Conflicten**

Geen.

**Open vragen**

Geen.
