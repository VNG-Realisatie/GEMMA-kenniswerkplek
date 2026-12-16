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
| Omschrijving | Een gebruiker exporteert een applicatieoverzicht dat hij mag inzien, of een aanbieder het portfolio van zijn organisatie, met de koppelingen, als AMEFF-bestand of als Archi-model: het GEMMA-model van de release in de catalogus, met de applicaties en koppelingen ingevoegd in eigen mappen en geplot op de Softwarecatalogus-views. De export bevat wat op dat moment in het applicatieoverzicht is gefilterd; Archi leest haar zonder fouten in, en een architect kan er zijn eigen model telkens mee bijwerken. De export gaat over het GEMMA-model, de gemeentelijke referentiearchitectuur; het Archi-model Softwarecatalogus specificeert de catalogus en is voor de export niet leidend. Deze export is niet de export naar een spreadsheet ([Aanbod 12a](aanbod.md#12a-exporteren-naar-een-spreadsheet)). |
| Informatiemodel | Gebruik van een Softwareproduct door een Afnemer, *wordt gebruikt voor* een Referentieconcept ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)); Koppeling ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)); Referentieconcept, Standaardversie en Buitengemeentelijke voorziening ([GIV-Gemeenten, Referentiearchitectuur](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur)); Afnemer *behoort tot* Sector ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — export |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) rij 72; [#72](../../bronduidingen/issues/72.md) (goedgekeurd); [#114](../../bronduidingen/issues/114.md) (vervallen, r6 als uitleg); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3, §12 |

**Acceptatiecriteria**

- [C10 Geplotte software bekijken](#c10-geplotte-software-bekijken)
- [C16 Overzicht exporteren](#c16-overzicht-exporteren)
- [C17 Export openen in Archi](#c17-export-openen-in-archi)
- [C18 Geëxporteerde software, koppelingen en views bekijken](#c18-geëxporteerde-software-koppelingen-en-views-bekijken)
- [C19 Eigen architectuurmodel bijwerken](#c19-eigen-architectuurmodel-bijwerken)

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

- [C20 Release importeren](#c20-release-importeren)
- [C21 Resultaat van de import bekijken](#c21-resultaat-van-de-import-bekijken)
- [C22 Mislukte import herstellen](#c22-mislukte-import-herstellen)
- [C23 Gewijzigd concept bekijken](#c23-gewijzigd-concept-bekijken)
- [C24 Verdwenen concept bekijken](#c24-verdwenen-concept-bekijken)
- [C25 Tweede model inlezen](#c25-tweede-model-inlezen)
- [C26 Standaarden van een voorziening afleiden](#c26-standaarden-van-een-voorziening-afleiden)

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

- [C1 Filteren op concepten](#c1-filteren-op-concepten)
- [C2 Zoeken op een concept](#c2-zoeken-op-een-concept)
- [C5 Concept kiezen in een formulier](#c5-concept-kiezen-in-een-formulier)
- [C6 Alle concepten bekijken](#c6-alle-concepten-bekijken)
- [C9 Applicatieoverzicht of portfolio plotten](#c9-applicatieoverzicht-of-portfolio-plotten)
- [C23 Gewijzigd concept bekijken](#c23-gewijzigd-concept-bekijken)
- [C25 Tweede model inlezen](#c25-tweede-model-inlezen)
- [C27 Concepten en views opvragen](#c27-concepten-en-views-opvragen)
- [C28 API uitproberen](#c28-api-uitproberen)

**Conflicten**

Geen.

**Open vragen**

- **Concepten zonder of met een voorlopige status.** In de release van 2026-10-02 hebben alle bedrijfsobjecten en enkele andere concepten geen GEMMA status, en zijn alle technologiecomponenten *in ontwikkeling*; volgens [C1 Filteren op concepten](#c1-filteren-op-concepten) toont de catalogus ze niet. De GEMMA moet ze een status geven ([todo](../../todo.md), voor de beheerder van de GEMMA; besluit van de redacteur, 2026-12-13).
- **Andere referentiearchitecturen.** Welke volgen na de GEMMA ([C25](#c25-tweede-model-inlezen))? *Vraag aan de product owner* ([todo](../../todo.md#referentiearchitectuur)).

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

- [C3 Uitleg bij een concept bekijken](#c3-uitleg-bij-een-concept-bekijken)
- [C5 Concept kiezen in een formulier](#c5-concept-kiezen-in-een-formulier)
- [C13 Element op de view bekijken](#c13-element-op-de-view-bekijken)
- [C27 Concepten en views opvragen](#c27-concepten-en-views-opvragen)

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

- [C4 Doorklikken naar GEMMA Online](#c4-doorklikken-naar-gemma-online)
- [C7 Basis-URL instellen](#c7-basis-url-instellen)
- [C13 Element op de view bekijken](#c13-element-op-de-view-bekijken)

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

- [C8 View kiezen](#c8-view-kiezen)
- [C9 Applicatieoverzicht of portfolio plotten](#c9-applicatieoverzicht-of-portfolio-plotten)
- [C10 Geplotte software bekijken](#c10-geplotte-software-bekijken)
- [C11 View weergeven zoals op GEMMA Online](#c11-view-weergeven-zoals-op-gemma-online)
- [C12 Zoomen en verschuiven](#c12-zoomen-en-verschuiven)
- [C13 Element op de view bekijken](#c13-element-op-de-view-bekijken)
- [C14 Grote view openen](#c14-grote-view-openen)
- [C15 View downloaden](#c15-view-downloaden)
- [C25 Tweede model inlezen](#c25-tweede-model-inlezen)
- [C29 Applicaties vinden op de plaat (wens)](#c29-applicaties-vinden-op-de-plaat-wens)
- [C30 Referentiecomponent kiezen op de plaat (wens)](#c30-referentiecomponent-kiezen-op-de-plaat-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

## Acceptatiecriteria

De eisen hierboven noemen elk hun criteria; hoe je een criterium leest, staat in de [Leeswijzer](../leeswijzer.md#criteria-in-clusters). De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../testdatabase/testdatabase.md) en de labels uit [UX-teksten](ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

Een *concept* is een onderdeel van de GEMMA, zoals een referentiecomponent, standaard of bedrijfsfunctie. Een *view* is een architectuurplaat uit de GEMMA. *Software* is een applicatie of systeemsoftware. De testbestanden staan in de [testdatabase](../testdatabase/testdatabase.md#testbestanden).

### 1. Concepten vinden en begrijpen (iedereen; PvE 74, 75, 76)

Dekt: [GEMMA-concepten ontsluiten (74)](#74-gemma-concepten-ontsluiten), [Uitleg bij GEMMA-concepten (75)](#75-uitleg-bij-gemma-concepten), [Doorverwijzen naar GEMMA Online (76)](#76-doorverwijzen-naar-gemma-online).

Bronnen: [Acceptatiecriteria SWC component referentiearchitectuur (2024-12-17)](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md); [#69](../../bronduidingen/issues/69.md) r5, r8; [#106](../../bronduidingen/issues/106.md); [#122](../../bronduidingen/issues/122.md) r14; [#146](../../bronduidingen/issues/146.md) r3, r4; [GEMMA-architectuurmodel, release 2026-10-02](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md).

#### C1 Filteren op concepten

Iedereen, ook zonder account, filtert het aanbod op concepten uit de GEMMA:

- referentiecomponenten, technologiecomponenten en standaarden;
- applicatieservices, alleen de bovenste van hun hiërarchie, per doelgroep;
- bedrijfsfuncties, als hiërarchie onder de GEMMA-domeinen, tot en met de elementen met `GEMMA type=Bedrijfsfunctie`;
- doelgroepen en GEMMA-domeinen, elk ook als eigen filter.

Het resultaat is de software die geschikt is voor een component die bij de keuze hoort:

- bij een applicatieservice: de componenten die haar, of een service eronder, realiseren *(automatisch)*;
- bij een bedrijfsfunctie: de componenten met een applicatieservice die haar, of een functie eronder, ondersteunt *(automatisch)*;
- bij een doelgroep of domein: de componenten met een applicatieservice uit een groep van die doelgroep of dat domein, en bij een domein ook die van zijn bedrijfsfuncties *(automatisch)*.

Filters, zoekresultaten en keuzelijsten tonen alleen concepten met de architectuurstatus In gebruik of Einde ondersteuning:

- een concept In ontwikkeling of zonder status is er niet te zien;
- voor een standaardversie telt de architectuurstatus van haar standaard; haar eigen beheerstatus staat erbij;
- voor applicatieservices, bedrijfsfuncties, doelgroepen en domeinen geldt dit niet: die staan er altijd.

De catalogus herkent een concept aan zijn ArchiMate-type en GEMMA type ([Eisen aan het logisch model](../informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md)) *(automatisch)*. Een applicatieservice is een `ApplicationService` en een bedrijfsfunctie een `BusinessFunction`. Een doelgroep is een `BusinessRole` met `GEMMA subtype=Doelgroep` en een domein een `Grouping` met `GEMMA subtype=Domein`; zodra de GEMMA het subtype niet meer gebruikt, geldt daar het GEMMA type.

<dl><dd><small><em>Test</em>

- Bezoeker: filter op de applicatieservice Beheren van zaken → Zaaksysteem.
- Bezoeker: filter op de bedrijfsfunctie Waardering en heffing → Belastingsysteem.
- Bezoeker: filter bij *GEMMA-domeinen* op Publieksdiensten → Belastingsysteem, niet Zaaksysteem.
- Pieter: filter bij *Doelgroep* op Inwoners en ondernemers → Servicebus, Burgerloket en Afsprakenmodule, niet Zaaksysteem.
- Bezoeker: zoek in het filter op referentiecomponenten Notificatierouteringcomponent → Niet gevonden: zij is in ontwikkeling.

</small>
</dd></dl>

#### C2 Zoeken op een concept

Wie vrij zoekt op de naam van een referentiecomponent, technologiecomponent of standaard, vindt ook de software die eraan gekoppeld is.

<dl><dd><small><em>Test</em>

- Bezoeker: zoek Belastingencomponent → Onder meer Belastingsysteem.
- Bezoeker: zoek StUF ZKN → Onder meer Zaaksysteem.

</small>
</dd></dl>

#### C3 Uitleg bij een concept bekijken

Iedereen opent de uitleg bij een concept, overal waar de catalogus het toont: in filters, lijsten, keuzelijsten en bij software.

- de uitleg is de definitie en, als de GEMMA die heeft, de toelichting;
- bij een standaard staan ook de beheerder en een link naar de standaard;
- de teksten komen uit de ingelezen release en veranderen mee met een nieuwe *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: open Zaaksysteem en daar de uitleg bij Generiek zaakafhandelcomponent → *Definitie*: Component voor het afhandelen van zaken van alle typen. Ook een *Toelichting*.
- Bezoeker: open in het filter de uitleg bij Baliecomponent → Alleen een *Definitie*.

</small>
</dd></dl>

#### C4 Doorklikken naar GEMMA Online

Bij elk concept staat een link naar zijn pagina op GEMMA Online:

- de pagina opent in een nieuw tabblad;
- het adres is de basis-URL met `/wiki/GEMMA/id-` en het Object ID van het concept, niet zijn ArchiMate-ID;
- een concept zonder Object ID heeft geen link en geen icoon.

<dl><dd><small><em>Test</em>

- Bezoeker: klik bij Zaaksysteem op de link van Generiek zaakafhandelcomponent → Een nieuw tabblad, met een adres dat eindigt op `/wiki/GEMMA/id-f2dfbd0b-9d36-405c-bdbe-827f3296de29`.
- Bezoeker: klik bij Zaaksysteem op de link van StUF ZKN 3.10 → Haar pagina op GEMMA Online.

</small>
</dd></dl>

#### C5 Concept kiezen in een formulier

De gebruiker kiest een concept in een keuzelijst, bijvoorbeeld een referentiecomponent bij een applicatie of een gebruik:

- hij zoekt op naam en definitie;
- bij elke optie staat de definitie;
- een concept met de architectuurstatus Einde ondersteuning is niet meer te kiezen, maar blijft staan waar het al gekozen was;
- een concept zonder Object ID is niet te kiezen: de catalogus legt elke keuze vast op het Object ID.

<dl><dd><small><em>Test</em>

- Sanne: open bij Zaaksysteem de keuzelijst van *Referentiecomponenten* en typ balie → Onder meer Baliecomponent, met haar definitie.
- Sanne: typ subsidieaanvragen → Subsidiecomponent, gevonden op haar definitie.
- Sanne: open bij Archiefpakket de keuzelijst van *Ondersteunde standaarden* en typ TMLO → Niet te kiezen: TMLO heeft Einde ondersteuning. Annuleer.

</small>
</dd></dl>

### 2. Concepten en links beheren (functioneel beheerder; PvE 74, 76)

Dekt: [GEMMA-concepten ontsluiten (74)](#74-gemma-concepten-ontsluiten), [Doorverwijzen naar GEMMA Online (76)](#76-doorverwijzen-naar-gemma-online).

Bronnen: [Acceptatiecriteria SWC component referentiearchitectuur (2024-12-17)](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md); [#71](../../bronduidingen/issues/71.md) r13.

#### C6 Alle concepten bekijken

De functioneel beheerder bekijkt in de beheerschermen alle concepten van de release:

- met elke architectuurstatus, ook In ontwikkeling en zonder status;
- hij kan ze niet wijzigen: dat gaat met een nieuwe release.

<dl><dd><small><em>Test</em>

- Fatima: zoek in de beheerschermen Notificatierouteringcomponent → Gevonden, met *Status in de GEMMA* In ontwikkeling.
- Fatima: wijzig haar *Definitie* → Dat kan niet.

</small>
</dd></dl>

#### C7 Basis-URL instellen

De functioneel beheerder stelt de basis-URL van GEMMA Online in:

- in de configuratie, los van het importeren van een release;
- de acceptatieomgeving en de productieomgeving hebben elk een eigen basis-URL, naar de testversie en de productieversie van GEMMA Online.

<dl><dd><small><em>Test</em>

- Fatima: noteer de basis-URL en wijzig haar in `https://gemma.example` → Opgeslagen.
- Bezoeker: klik bij Zaaksysteem op de link van Generiek zaakafhandelcomponent → Een adres dat begint met `https://gemma.example/wiki/GEMMA/id-`.
- Fatima: zet de oude basis-URL terug → Opgeslagen.

</small>
</dd></dl>

### 3. Plotten op een view (iedereen; PvE 75, 76, 77)

Dekt: [Uitleg bij GEMMA-concepten (75)](#75-uitleg-bij-gemma-concepten), [Doorverwijzen naar GEMMA Online (76)](#76-doorverwijzen-naar-gemma-online), [Applicatieoverzichten plotten op een view (77)](#77-applicatieoverzichten-plotten-op-een-view).

Bronnen: [Acceptatiecriteria SWC component referentiearchitectuur (2024-12-17)](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md); [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#68](../../bronduidingen/issues/68.md) r4, r10, r11, r16, r23; [#69](../../bronduidingen/issues/69.md) r5, r12; [#72](../../bronduidingen/issues/72.md) r21; [#106](../../bronduidingen/issues/106.md); [#122](../../bronduidingen/issues/122.md) r8, r14; [#123](../../bronduidingen/issues/123.md) r11, r12; [#146](../../bronduidingen/issues/146.md); [#160](../../bronduidingen/issues/160.md) r9, r11, r12, r13; [Archi-model Softwarecatalogus, werkbestand 2026-12-03 (tweede stand)](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md).

#### C8 View kiezen

De gebruiker kiest eerst de view waarop hij wil plotten:

- minstens uit alle Softwarecatalogus-views: de views met `Publiceren=Softwarecatalogus en GEMMA Online en redactie`, die altijd goed worden weergegeven;
- andere views van de GEMMA kan hij ook gebruiken;
- elke view heeft als titel haar korte titel (`Titel view SWC`), of haar naam als zij die niet heeft, met daaronder haar toelichting.

<dl><dd><small><em>Test</em>

- Pieter: kies in het applicatieoverzicht van Gemeente Oost voor plotten → Een keuze uit views, met onder meer Applicatieservices publieksdiensten, Bedrijfsfuncties bestuur en Referentiecomponentenlandschap.
- Pieter: kies Applicatieservices publieksdiensten → De view, met die titel en een toelichting die begint met Overzicht van referentiecomponenten.

</small>
</dd></dl>

#### C9 Applicatieoverzicht of portfolio plotten

De gebruiker plot software op de gekozen view:

- iedereen plot het portfolio van een aanbieder, met de software die hij mag zien;
- gebruikers van gemeenten, samenwerkingen en VNG plotten ook de applicatieoverzichten die zij mogen inzien;
- de view toont wat in het overzicht op dat moment is gefilterd;
- software uit een applicatieoverzicht staat bij de referentiecomponenten en technologiecomponenten waarvoor de afnemer haar gebruikt, software uit een portfolio bij die waarvoor zij geschikt is;
- een voorgesteld gebruik staat er pas op als de afnemer het heeft bevestigd;
- later zijn ook andere soorten concepten te plotten, zoals applicatieservices, zonder nieuwe functionaliteit *(automatisch)*.

<dl><dd><small><em>Test</em>

- Pieter: bekijk de geplotte view → Zaaksysteem in Generiek zaakafhandelcomponent, en Belastingsysteem in Belastingencomponent.
- Pieter: filter het applicatieoverzicht op *Status van het gebruik* In productie en plot het op dezelfde view → Alleen Zaaksysteem.
- Ria: plot het applicatieoverzicht van Gemeente West op dezelfde view → Zaaksysteem, Burgerloket in Mijngemeentecomponent, en Belastingsysteem, dat Samenwerking Ring voor West registreerde.
- Bezoeker: plot het portfolio van Leverancier Zuid op dezelfde view → Belastingsysteem in Belastingencomponent.
- Bezoeker: zoek een manier om een applicatieoverzicht te plotten → Die is er niet.

</small>
</dd></dl>

#### C10 Geplotte software bekijken

De gebruiker ziet op de view waar zijn software staat:

- in elk voorkomen van het concept op de view;
- de namen zijn leesbaar, ook bij veel applicaties in één referentiecomponent; hoe, ontwerpt de bouwer, bijvoorbeeld met grotere nodes, of boven een aantal applicaties het aantal in de node en de namen in de tooltip;
- bij de view staat welke software er niet op staat, omdat haar concept niet op deze view voorkomt of niet bekend is.

<dl><dd><small><em>Test</em>

- Pieter: plot het hele applicatieoverzicht van Gemeente Oost op Applicatieservices publieksdiensten → Belastingsysteem staat er drie keer, steeds in Belastingencomponent.
- Pieter: plot het op Bedrijfsfuncties bestuur → Een view zonder applicaties, met de melding dat Zaaksysteem en Belastingsysteem er niet op staan.
- Testrapport: tien applicaties in één referentiecomponent, waarvan alle namen te lezen zijn.

</small>
</dd></dl>

#### C11 View weergeven zoals op GEMMA Online

De gebruiker ziet dezelfde plaat als op GEMMA Online, met zijn software erin:

- met de ArchiMate-symbolen, de stijl en de structuur van GEMMA Online, en dezelfde elementen, ook die in ontwikkeling zijn;
- tekst van elementen en relaties in Segoe UI 9 regular;
- een note, zoals een legenda, is links uitgelijnd en heeft geen tooltip.

De toets is een set testviews met nesting, relaties met knikpunten en labels, kruisende relaties, een grouping als achtergrond, elementen uit de motivatielaag en een legenda.

<dl><dd><small><em>Test</em>

- Bezoeker: open Applicatieservices publieksdiensten in de catalogus en op GEMMA Online → Dezelfde elementen, symbolen, kleuren en indeling.
- Testrapport: de testviews naast dezelfde views op GEMMA Online.

</small>
</dd></dl>

#### C12 Zoomen en verschuiven

De gebruiker zoomt in op een deel van de view en verschuift haar:

- met het muiswiel en slepen, met knoppen voor plus, min en de beginstand, en met een touchscreen;
- zoomen, verschuiven, de beginstand en de links gaan ook met het toetsenbord;
- de weergave is scherp bij elke zoom;
- een knop opent de view op het volledige scherm;
- bij de view staat een korte uitleg over zoomen en navigeren.

<dl><dd><small><em>Test</em>

- Pieter: zoom met het muiswiel ver in op Belastingencomponent en versleep de view → Zij beweegt soepel mee en de tekst blijft scherp.
- Pieter: kies de knop voor de beginstand → De hele view, zoals bij het openen.
- Pieter: zoom, verschuif en open een link met alleen het toetsenbord → Alles werkt.
- Pieter: open de view op het volledige scherm → Zij vult het scherm.
- Testrapport: zoomen en verschuiven op een touchscreen.

</small>
</dd></dl>

#### C13 Element op de view bekijken

De gebruiker bekijkt een element van de GEMMA op de view:

- wie het element aanwijst, ziet de uitleg van Uitleg bij een concept bekijken ([C3](#c3-uitleg-bij-een-concept-bekijken));
- achter de naam staat een icoon dat doorklikt naar GEMMA Online (C4); alleen het icoon is aanklikbaar, de rest van het element niet;
- boven het icoon is de muisaanwijzer een klikvinger, boven het element een sleephand.

<dl><dd><small><em>Test</em>

- Pieter: wijs Belastingencomponent aan → Een sleephand, en de tekst Component voor het heffen van gemeentelijke belastingen, leges en retributies.
- Pieter: wijs het icoon aan en klik erop → Een klikvinger; daarna opent de pagina van Belastingencomponent op GEMMA Online in een nieuw tabblad.

</small>
</dd></dl>

#### C14 Grote view openen

De gebruiker hoeft niet lang op een view te wachten:

- een view met hoogstens 388 nodes is binnen 3 seconden na de opdracht zichtbaar en bedienbaar: de software staat erop, en tooltips, zoomen en links werken;
- bij een grotere view ziet hij tijdens het laden dat het even kan duren.

De norm geldt in de actuele versies van Edge, Chrome en Firefox, zonder extensies, op een laptop met een Intel Core i5 of gelijkwaardig, 16 GB werkgeheugen en een SSD. De toets plot het applicatieoverzicht met de meeste applicaties in de catalogus op de view Poster basisbeveiligingsniveau van referentiecomponenten (388 nodes in de release van 2026-10-02).

<dl><dd><small><em>Test</em>

- Pieter: plot het applicatieoverzicht op Poster betrouwbaarheidscriteria van referentiecomponenten (568 nodes) → Eerst de melding dat het even kan duren, daarna de view met Zaaksysteem en Belastingsysteem.
- Testrapport: de laadtijd in de drie browsers, volgens de toets hierboven.

</small>
</dd></dl>

#### C15 View downloaden

De gebruiker downloadt de view als SVG-bestand, met de geplotte software, de tooltips en de links erin.

<dl><dd><small><em>Test</em>

- Pieter: plot het applicatieoverzicht op Applicatieservices publieksdiensten, download de view en open het bestand in de browser → Dezelfde plaat, met Zaaksysteem en Belastingsysteem.
- Pieter: wijs in het bestand Belastingencomponent aan → De definitie.

</small>
</dd></dl>

### 4. Exporteren naar een architectuurtool (PvE 72)

Dekt: [Applicatieoverzicht exporteren als AMEFF-bestand (72)](#72-applicatieoverzicht-exporteren-als-ameff-bestand).

Bronnen: [Acceptatiecriteria SWC component referentiearchitectuur (2024-12-17)](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md); [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3, §12; [#72](../../bronduidingen/issues/72.md) r34; [#114](../../bronduidingen/issues/114.md) r6; [Archi-model Softwarecatalogus, werkbestand 2026-12-03 (tweede stand)](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md).

#### C16 Overzicht exporteren

De gebruiker exporteert een overzicht als architectuurmodel, met een knop bij het overzicht, naast de andere exports:

- een gebruik-beheerder, gebruik-raadpleger en VNG-raadpleger: elk applicatieoverzicht dat zij mogen inzien; een aanbod-beheerder: het portfolio van de eigen organisatie; een functioneel beheerder: beide, van elke organisatie; een bezoeker: niets;
- hij kiest AMEFF of het eigen formaat van Archi (`.archimate`);
- de export bevat de software en koppelingen die op dat moment zijn gefilterd; software die alleen als kant of intermediair bij zo'n koppeling hoort, gaat mee zonder relatie met een concept;
- een voorgesteld gebruik gaat pas mee als de afnemer het heeft bevestigd;
- interne gegevens van een gebruik gaan nooit mee;
- de bestandsnaam bevat de datum en de naam van de organisatie zonder haar soort, zoals `01-05-2025_Softwarecatalogus_AMEFF_export_Zeist.xml`.

<dl><dd><small><em>Test</em>

- Pieter: exporteer het applicatieoverzicht van Gemeente Oost, zonder filter, als AMEFF → Een bestand met de datum van vandaag, dat eindigt op `_Softwarecatalogus_AMEFF_export_Oost.xml`.
- Pieter: exporteer het ook als `.archimate` → Een tweede bestand.
- Ria: exporteer het applicatieoverzicht van Gemeente West → Een bestand dat eindigt op `_West.xml`.
- Sanne: exporteer het portfolio van Leverancier Noord → Een bestand dat eindigt op `_Noord.xml`.
- Sanne: open het portfolio van Leverancier Zuid en zoek de export → Die is er niet.
- Bezoeker: open het portfolio van Leverancier Noord en zoek de export → Die is er niet.

</small>
</dd></dl>

#### C17 Export openen in Archi

De gebruiker opent het bestand in de architectuurtool Archi, zonder foutmelding:

- het model is de referentiearchitectuur van de sector van de organisatie, in de release van de catalogus, met de software en koppelingen erin; voor een gemeente de GEMMA;
- het model heet naar de organisatie, zonder haar soort, en heeft als eigenschappen de exportdatum en de GEMMA-release;
- alles wat de catalogus toevoegt, ook een relatie of view, heeft de eigenschap `Bron=Softwarecatalogus` en een eigen Object ID, en staat in een eigen map: *Applicaties (Softwarecatalogus)*, *Relaties (Softwarecatalogus)* of *Views (Softwarecatalogus)*.

<dl><dd><small><em>Test</em>

- Pieter: open het AMEFF-bestand van Oost in Archi → Geen foutmelding; het model heet Oost, met de datum van vandaag en release 2026-10-02.
- Pieter: open de map Applicaties (Softwarecatalogus) → Zaaksysteem en Belastingsysteem, elk met `Bron=Softwarecatalogus` en een Object ID.
- Pieter: zoek in het model de interne notitie Contract loopt tot eind volgend jaar → Niet gevonden.
- Pieter: open het `.archimate`-bestand in Archi → Hetzelfde model.

</small>
</dd></dl>

#### C18 Geëxporteerde software, koppelingen en views bekijken

De gebruiker vindt in het model terug wat de catalogus toont:

- elk softwareproduct is een element met zijn omschrijving, aanbieder en leverbaarheid, en bij een applicatieoverzicht de gebruiksstatus en de gebruikte versies;
- per concept heeft het een specialisatierelatie: *wordt gebruikt voor* bij een applicatieoverzicht, *is geschikt voor* bij een portfolio;
- elke koppeling is een flow-relatie in de richting van de gegevens, tussen twee applicaties of met een buitengemeentelijke voorziening, en bij twee richtingen twee flow-relaties; met relaties naar de intermediair en naar de standaardversies die de afnemer bij haar gebruik opgaf;
- bij een applicatieoverzicht gaat elke koppeling mee waarvan de afnemer een gebruik heeft, wie haar gegevens ook bijhoudt; bij een portfolio de aangeboden koppelingen van de eigen organisatie, met de standaardversies van hun aansluitingen;
- van elke Softwarecatalogus-view is er een kopie met de software erop, geplot zoals in de catalogus, met als naam de korte titel en de naam van de organisatie.

<dl><dd><small><em>Test</em>

- Pieter: bekijk in Archi de relaties van Zaaksysteem in het model Oost → *Wordt gebruikt voor* naar Generiek zaakafhandelcomponent, een flow-relatie naar Belastingsysteem en een van LV-BAG naar Zaaksysteem.
- Pieter: bekijk de eigenschappen van Belastingsysteem → Leverancier Zuid, Gepland en versie 1.0.
- Pieter: open de view Applicatieservices publieksdiensten Oost → Zaaksysteem en Belastingsysteem op dezelfde plek als in de catalogus.
- Sanne: open de export van Noord in Archi en bekijk de relaties van Zaaksysteem → *Is geschikt voor* naar Generiek zaakafhandelcomponent, en koppeling 2 met Servicebus als intermediair.

</small>
</dd></dl>

#### C19 Eigen architectuurmodel bijwerken

Een architect werkt zijn eigen model telkens bij met een nieuwe export: elk object dat de catalogus toevoegt, houdt bij elke export hetzelfde Object ID en ArchiMate-ID, zodat Archi het bijwerkt en niet verdubbelt.

<dl><dd><small><em>Test</em>

- Pieter: wijzig bij het gebruik van Belastingsysteem *Status van het gebruik* in In productie en exporteer opnieuw als `.archimate` → Een nieuw bestand.
- Pieter: importeer dat bestand in Archi in het model van de vorige export → Belastingsysteem staat er één keer in, met In productie.

</small>
</dd></dl>

### 5. Nieuwe release inlezen (functioneel beheerder; PvE 73, 74, 77)

Dekt: [Een nieuwe GEMMA-release importeren (73)](#73-een-nieuwe-gemma-release-importeren), [GEMMA-concepten ontsluiten (74)](#74-gemma-concepten-ontsluiten), [Applicatieoverzichten plotten op een view (77)](#77-applicatieoverzichten-plotten-op-een-view).

Bronnen: [Acceptatiecriteria SWC component referentiearchitectuur (2024-12-17)](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md); [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#68](../../bronduidingen/issues/68.md) r10; [#71](../../bronduidingen/issues/71.md) r7, r13; [#72](../../bronduidingen/issues/72.md) r27; [#122](../../bronduidingen/issues/122.md) r14; [#146](../../bronduidingen/issues/146.md); [#148](../../bronduidingen/issues/148.md); [GEMMA-architectuurmodel, release 2026-10-02](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md).

#### C20 Release importeren

De functioneel beheerder importeert zelf een nieuwe release van de GEMMA, met alleen de documentatie:

- hij kiest een bestand in AMEFF of het formaat van Archi (`.archimate`);
- de import werkt alle elementen, relaties en views bij, en verwijdert wat er niet meer in staat;
- de import duurt hoogstens 2 minuten per 14 MB;
- daarna gebruikt de hele catalogus deze ene release, en iedereen ziet de versie en de datum.

Alleen de functioneel beheerder kan importeren. Of het zonder hulp lukt, blijkt uit een gebruikerstest.

<dl><dd><small><em>Test</em>

- Fatima: importeer de Testrelease, met alleen de documentatie → Binnen 2 minuten klaar, met een overzicht van het resultaat.
- Bezoeker: bekijk welke release de catalogus gebruikt → *Release: Versie* Testrelease.
- Pieter: zoek een manier om een release te importeren → Die is er niet.
- Testrapport: de gebruikerstest, waarin een functioneel beheerder zonder hulp een release importeert.

</small>
</dd></dl>

#### C21 Resultaat van de import bekijken

De functioneel beheerder ziet na de import:

- hoeveel views, elementen en relaties zijn toegevoegd, gewijzigd en verwijderd;
- waarschuwingen, zoals een element zonder Object ID en een korte titel die twee views hebben;
- welke software, gebruiken en koppelingen een relatie hebben met een concept dat niet meer in de release staat.

De catalogus stuurt aanbieders en afnemers daarover geen signaal; de functioneel beheerder benadert hen zo nodig zelf.

<dl><dd><small><em>Test</em>

- Fatima: bekijk het resultaat → Elementen: 1 toegevoegd, 2 gewijzigd, 1 verwijderd. Relaties: 32 verwijderd. Views: 34 gewijzigd.
- Fatima: bekijk de waarschuwingen → Testcomponent heeft geen Object ID, en twee views heten Bedrijfsfuncties bestuur.
- Fatima: bekijk welke relaties niet meer worden getoond → Mijngemeentecomponent bij Burgerloket en Afsprakenmodule, en bij het gebruik van Burgerloket door Gemeente West.
- Wim: open de werkvoorraad → Geen signaal over Mijngemeentecomponent.

</small>
</dd></dl>

#### C22 Mislukte import herstellen

De functioneel beheerder krijgt bij een ongeldig bestand of een mislukte import een foutmelding:

- zij noemt het element of de regel, wat er mis is en wat hij moet corrigeren;
- een AMEFF-bestand is geldig als het voldoet aan het XML-schema van het ArchiMate Exchange Format;
- de catalogus houdt of herstelt vanzelf de vorige release, zonder verlies van gegevens.

<dl><dd><small><em>Test</em>

- Fatima: importeer het Ongeldige bestand → Een foutmelding die Baliecomponent noemt, en zegt dat het type niet bestaat.
- Bezoeker: bekijk welke release de catalogus gebruikt → Nog steeds Testrelease.
- Testrapport: een import die halverwege stopt, laat de vorige release en alle relaties staan.

</small>
</dd></dl>

#### C23 Gewijzigd concept bekijken

Wijzigt een concept in een nieuwe release, dan houdt het zijn relaties met software, gebruiken en koppelingen:

- het Object ID bepaalt of het hetzelfde concept is, niet de naam of het ArchiMate-ID *(automatisch)*;
- krijgt het de architectuurstatus Einde ondersteuning, dan blijft het staan waar het gekozen was, en is het niet meer nieuw te kiezen;
- eigenschappen herkent de catalogus aan hun naam, niet aan hun technische sleutel *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: open Belastingsysteem → Bij *Referentiecomponenten* staat Component gemeentelijke belastingen, de nieuwe naam van Belastingencomponent.
- Sanne: open Archiefpakket → Archiefbeheercomponent staat er nog, met *Status in de GEMMA* Einde ondersteuning.
- Sanne: open bij Zaaksysteem de keuzelijst van *Referentiecomponenten* en typ archiefbeheer → Archiefbeheercomponent is niet te kiezen.
- Sanne: typ Testcomponent → Niet te kiezen: zij heeft geen Object ID. Annuleer.
- Bezoeker: zoek in het filter op referentiecomponenten Testcomponent → Gevonden, zonder icoon naar GEMMA Online.

</small>
</dd></dl>

#### C24 Verdwenen concept bekijken

Staat een concept niet meer in de nieuwe release, dan toont de catalogus het nergens meer, ook niet bij software, op een view en in een export:

- de software, het gebruik en de koppeling blijven bestaan en zijn te wijzigen, ook zonder ander concept;
- de catalogus bewaart de relatie *(automatisch)*;
- komt het concept met hetzelfde Object ID terug in een latere release, dan is de relatie er weer.

<dl><dd><small><em>Test</em>

- Wim: open het gebruik van Burgerloket door Gemeente West → Het gebruik staat er nog; bij *Gebruikt voor* staat niets.
- Wim: plot het applicatieoverzicht van Gemeente West op Applicatieservices publieksdiensten → Burgerloket staat er niet op, en de melding noemt het.
- Fatima: importeer de Release 2026-10-02, als `.archimate` → Geïmporteerd; *Release: Versie* is weer 2026-10-02.
- Wim: open het gebruik van Burgerloket → Bij *Gebruikt voor* weer Mijngemeentecomponent.

</small>
</dd></dl>

#### C25 Tweede model inlezen

De functioneel beheerder leest naast de GEMMA een ander model in, bijvoorbeeld de referentiearchitectuur van een andere sector:

- elk model heeft een eigen model-ID, en overschrijft een ander model niet;
- van elke referentiearchitectuur is er één actuele release;
- de views van elk model zijn te gebruiken om op te plotten;
- een nieuwe soort concept vraagt geen nieuwe functionaliteit *(automatisch)*.

<dl><dd><small><em>Test</em>

- Testrapport: een tweede model naast de GEMMA, met een view waarop is geplot; de concepten, views en relaties van de GEMMA zijn niet veranderd.

</small>
</dd></dl>

#### C26 Standaarden van een voorziening afleiden

De import bepaalt welke standaarden bij een buitengemeentelijke voorziening horen, uit de applicatieservices die zij in de GEMMA realiseert *(automatisch)*. Wie bij een koppeling de standaard aan de kant van de voorziening kiest, krijgt die standaarden.

<dl><dd><small><em>Test:</em> bij het registreren van een koppeling ([Gebruik 41](gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)).</small></dd></dl>

### 6. GEMMA-API (iedereen; PvE 74, 75)

Dekt: [GEMMA-concepten ontsluiten (74)](#74-gemma-concepten-ontsluiten), [Uitleg bij GEMMA-concepten (75)](#75-uitleg-bij-gemma-concepten).

Bronnen: [Acceptatiecriteria SWC component referentiearchitectuur (2024-12-17)](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md); [#70](../../bronduidingen/issues/70.md) r14, r18; [#106](../../bronduidingen/issues/106.md); [#146](../../bronduidingen/issues/146.md) r3; [#148](../../bronduidingen/issues/148.md).

#### C27 Concepten en views opvragen

Iedereen, ook zonder account, leest de ingelezen modellen via een API, die niets kan wijzigen:

- `/models` geeft de lijst van modellen, elk met zijn release, Object ID, `Publiceren` en `Type model`, zonder de inhoud; elke andere vraag noemt het `model-id`, niet de naam;
- een element en een relatie hebben hun ArchiMate-type en hun eigenschappen, met de naam van de eigenschap; lege eigenschappen ontbreken;
- elementen zijn te filteren op ArchiMate-type en eigenschap, relaties op type;
- zonder ID geeft de API een lijst van views, met een ID de definitie van die view;
- elk concept heeft een vaste URI met zijn Object ID, dat ook als zoekparameter werkt; in een model zonder Object ID's werkt het ArchiMate-ID;
- de API geeft alle concepten, met hun definitie en architectuurstatus, ook die in ontwikkeling zijn; wie haar gebruikt, filtert zelf.

Een formaat voor linked data, zoals JSON-LD, komt er pas als een afnemer erom vraagt.

<dl><dd><small><em>Test</em>

- Bezoeker: vraag `/models` op → De GEMMA, met release 2026-10-02.
- Bezoeker: vraag in de GEMMA het element met Object ID `f2dfbd0b-9d36-405c-bdbe-827f3296de29` op → Generiek zaakafhandelcomponent, met haar definitie en de status In gebruik.
- Bezoeker: vraag de elementen op met `GEMMA type` Referentiecomponent → Ook Notificatierouteringcomponent, met In ontwikkeling.
- Testrapport: een wijziging via de API wordt geweigerd; een model zonder Object ID's; filteren van relaties op type; een view met haar definitie.

</small>
</dd></dl>

#### C28 API uitproberen

Een ontwikkelaar probeert de API uit met alleen haar documentatie. Die legt elke operatie, elke parameter en elk ID uit, en hoe je op een eigenschap filtert.

<dl><dd><small><em>Test</em>

- Bezoeker: volg de documentatie om alle standaarden op te vragen → Een lijst met onder meer RGBZ en StUF ZKN.

</small>
</dd></dl>

### 7. Plaat als menu (iedereen; PvE 77 (wens))

Dekt: [Applicatieoverzichten plotten op een view (77)](#77-applicatieoverzichten-plotten-op-een-view), onderdeel plaat als menu (wens).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C29 Applicaties vinden op de plaat (wens)

De startpagina toont de applicatiearchitectuur van de GEMMA, weergegeven zoals bij plotten. Wie op een referentiecomponent klikt, ziet de applicaties die ervoor geschikt zijn.

<dl><dd><small><em>Test</em>

- Bezoeker: klik op de startpagina op Belastingencomponent → Belastingsysteem.

</small>
</dd></dl>

#### C30 Referentiecomponent kiezen op de plaat (wens)

Wie in een formulier referentiecomponenten kiest, kan ze ook op die plaat aanklikken, naast Concept kiezen in een formulier ([C5](#c5-concept-kiezen-in-een-formulier)).

<dl><dd><small><em>Test</em>

- Sanne: kies bij Zaaksysteem *Referentiecomponenten*, open de plaat en klik op Baliecomponent → Zij staat bij *Referentiecomponenten*. Annuleer.

</small>
</dd></dl>
