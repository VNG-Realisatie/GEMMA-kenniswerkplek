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
bijgewerkt: 2026-12-02
---

# Referentiearchitectuur

Specificaties voor de functionaliteitgroep *Referentiearchitectuur* (eisen 72–77) van het PvE. Wat de bronnen toevoegen, is voortschrijdend inzicht op deze eisen en staat bij de eis die het uitwerkt; er zijn geen nieuwe eisen. De termen staan in [Begrippen](begrippen.md); het classificeren van pakketten aan referentieconcepten staat in [Aanbod 2](aanbod.md#2-pakketten-registreren-en-classificeren), het pakketoverzicht dat wordt geplot en geëxporteerd in [Gebruik 31](gebruik.md#31-het-eigen-pakketoverzicht-filteren).

## Proces

High-level swimlane (BPMN) van het proces rond de referentiearchitectuur: wie welke stap uitvoert, en in welke volgorde, met de PvE-eis bij elke taak. De details staan bij de eisen. Bron van de plaat: [referentiearchitectuur-proces.bpmn](platen/referentiearchitectuur-proces.bpmn) (BPMN 2.0, te openen in een BPMN-editor); de SVG wordt daaruit gemaakt met `tools/bpmn_svg.py`. De taak *Pakketoverzicht of portfolio kiezen en filteren* hoort bij [Gebruik 31](gebruik.md#31-het-eigen-pakketoverzicht-filteren); de gebruik-raadpleger is ook een gebruiker.

![Swimlane: referentiearchitectuur](platen/referentiearchitectuur-proces.svg)

## Bronnen

Het PvE is de baseline. Het [document Acceptatiecriteria referentiearchitectuur](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) (vastgesteld) legt per eis de acceptatiecriteria vast; het bepaalt de inhoud van alle zes eisen, die daarom de status *vastgesteld* hebben. Het [Archi-model Softwarecatalogus](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) is leidend voor begrippen, objecten, gegevens en waardenlijsten: een referentieconcept uit een referentiearchitectuur bij een sector, met als specialisaties referentiecomponent, technologiecomponent en bedrijfsobject, en het gebruik dat *gebruikt voor* een referentieconcept is; het beschrijft ook de AMEFF-export van de huidige catalogus. Het [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (referentie) is het model dat wordt ingelezen, ontsloten en waarop wordt geplot. Het [document Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (concept) geeft in de autorisatiematrix (§12) per rol de rechten. De issues vullen aan waar het document zwijgt: welke views, hoe de API eruitziet, hoe de export is opgebouwd. Gegevens en waardenlijsten staan in het informatiemodel (het Archi-model), niet in de specificaties: de rij *Informatiemodel* van een eis noemt de entiteiten die zij uitvraagt, en waar de specificatie van het model afwijkt.

Lezen: de tabel van een eis begint met het PvE-nummer en de PvE-tekst (baseline), daarna de omschrijving en de entiteiten uit het informatiemodel. Elk acceptatiecriterium eindigt met de verwijzing naar de bronduiding die het citaat bevat, of met *(afgeleid: …)* en de redenering. Criteria uit een document staan letterlijk tussen aanhalingstekens, met de rij van de tabel in het document. Een criterium dat uit de PvE-tekst volgt, eindigt met *(PvE <nr>)* als link naar de [bronduiding van het PvE](../bronduidingen/documenten/pve-bijlage-1-2.md). Een criterium zonder verwijzing is een besluit van de redacteur. Conflicten noemen elke bron; een *voorstel* is het oordeel van de AI en blijft een open vraag tot de redacteur beslist.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [72](#72-pakketoverzicht-exporteren-als-ameff-bestand) | Pakketoverzicht exporteren als AMEFF-bestand | Exporteren ArchiMate | Eis | aanvullend | vastgesteld |
| [73](#73-een-nieuwe-gemma-release-importeren) | Een nieuwe GEMMA-release importeren | Importeren ArchiMate | Eis | aanvullend | vastgesteld |
| [74](#74-gemma-concepten-ontsluiten) | GEMMA-concepten ontsluiten | Ontsluiten architectuur concepten | Eis | aanvullend | vastgesteld |
| [75](#75-uitleg-bij-gemma-concepten) | Uitleg bij GEMMA-concepten | Ontsluiten architectuur concepten | Eis | aanvullend | vastgesteld |
| [76](#76-doorverwijzen-naar-gemma-online) | Doorverwijzen naar GEMMA Online | Ontsluiten architectuur concepten | Eis | aanvullend | vastgesteld |
| [77](#77-pakketoverzichten-plotten-op-een-view) | Pakketoverzichten plotten op een view | Plotten op views | Eis | aanvullend | vastgesteld |

Hoe de issues van deze functionaliteitgroep zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../achtergrond/issues.md); die pagina is geen onderdeel van de specificatie.

## Referentiearchitectuur

### 72 Pakketoverzicht exporteren als AMEFF-bestand

| Kenmerk | Waarde |
|---|---|
| PvE 72 | "Als gebruik-raadpleger wil ik mijn gebruiksdata (pakketoverzicht en koppelingen gelinkt aan de referentiearchitectuur) als AMEFF-bestand exporteren, opdat ik deze kan inlezen in een architectuurtool en kan gebruiken voor mijn gemeentelijke architectuur. Op GEMMA online wordt in een ArchiMate view weergegeven wat nu de relaties zijn tussen de pakketten en het GEMMA model. Zie hiervoor de pagina https://www.gemmaonline.nl/wiki/Softwarecatalogus_AMEFF_export" Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker van een gemeente of samenwerking exporteert het pakketoverzicht van zijn organisatie, met de koppelingen, als AMEFF-bestand: het GEMMA-model van de release in de catalogus, met de pakketten en koppelingen ingevoegd in eigen mappen en geplot op de Softwarecatalogus-views. De export bevat wat op dat moment in het pakketoverzicht is gefilterd, en Archi leest haar zonder fouten in. Deze export is niet de export naar een spreadsheet ([Aanbod 12a](aanbod.md#12a-exporteren-naar-een-spreadsheet)). |
| Informatiemodel | Gebruik van een Module door een Afnemer, *gebruikt voor* een Referentieconcept ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)); Koppeling ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#koppelingen)); Referentieconcept, Standaardversie en Buitengemeentelijke voorziening ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)); de huidige export ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#ameff-export-van-de-huidige-catalogus-pve-72)). |
| Type | Functioneel — export |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) rij 72; [#72](../bronduidingen/issues/72.md) (goedgekeurd); [#114](../bronduidingen/issues/114.md) (vervallen, r6 als uitleg); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3, §12 |

**Acceptatiecriteria**

*Exporteren*

- Een gebruik-raadpleger kan zijn gebruiksdata, het pakketoverzicht en de koppelingen gelinkt aan de referentiearchitectuur, als AMEFF-bestand exporteren, om het in te lezen in een architectuurtool en te gebruiken voor de architectuur van zijn organisatie ([PvE 72](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- "Gebruiker kunnen hun pakketoverzicht en koppelingen exporteren als een AMEFF-bestand via een duidelijke call-to-action." ([document, rij 72](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-72-exporteren-archimate-aanvullend))
- "De exportfunctionaliteit kan worden aangeroepen met als parameter een lijst van in te voegen pakketten en koppelingen" ([document, rij 72](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-72-exporteren-archimate-aanvullend)).
- De lijst is het pakketoverzicht zoals de gebruiker het op dat moment heeft gefilterd ([Gebruik 31](gebruik.md#31-het-eigen-pakketoverzicht-filteren)): "Uit een pakket overzicht maak je een export. Die export bevat dan de op dat moment gefilterde pakketten en koppelingen." ([#114](../bronduidingen/issues/114.md) r6). Zonder filter is het het hele pakketoverzicht.
- De autorisatiematrix geeft bij "Exporteren ArchiMate" "Ja" aan de aanbod-beheerder, de gebruik-beheerder, de gebruik-raadpleger, de functioneel beheerder en de VNG-raadpleger, en "Nee" aan de bezoeker ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- "De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten." ([document §6.3](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd)); wat intern is, staat bij [Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties).

*Inhoud van het bestand*

- "Het exportbestand bevat de elementen en relaties zoals beschreven op de pagina Softwarecatalogus_AMEFF_export." ([document, rij 72](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-72-exporteren-archimate-aanvullend)); die pagina staat niet in de bronnen (zie Open vragen).
- Het bestand is het GEMMA-model van de release in de catalogus, met de pakketten en koppelingen erin gevoegd *(afgeleid: [#72](../bronduidingen/issues/72.md) voegt elementen en relaties in mappen van het model in en plot ze op de views ervan, en het document eist dat Archi "de toegevoegde views met geplotte pakketten" toont)*.
- Elk pakket is een applicatie-element "met properties uit AMEFF export voorbeeld (waaronder een door de SWC gegenereerd uniek Object ID)", in de map "Applications > Applicaties (Softwarecatalogus)" ([#72](../bronduidingen/issues/72.md), beschrijving, r25).
- Per referentiecomponent waarvoor het pakket wordt gebruikt, is er een specialisatierelatie met een eigen uniek Object ID, in de map "Relations > Relaties (Softwarecatalogus)" ([#72](../bronduidingen/issues/72.md), beschrijving, r25); de relatie heet *wordt gebruikt voor*, de opgave van de afnemer ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#ameff-export-van-de-huidige-catalogus-pve-72); [Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties): *gebruikt voor*).
- De export bevat ook de koppelingen van het pakketoverzicht *(afgeleid: PvE 72 noemt "pakketoverzicht en koppelingen"; fase 1 van [#72](../bronduidingen/issues/72.md) leverde alleen pakketten, als stap in de oplevering van toen)*. Hoe koppelingen erin staan: zie Open vragen.
- De pakketten worden geplot "in alle occurences van de referentiecomponent op alle Softwarecatalogus views", met de nodes kleiner naarmate er meer pakketten in één referentiecomponent staan ([#72](../bronduidingen/issues/72.md), beschrijving, r21); zo plot ook de plaat ([77](#77-pakketoverzichten-plotten-op-een-view)).
- Het exportbestand bevat "gemeentespecifieke views met daarop geplot de pakketten van de gemeente", en "gemeentespecifieke elementen, relaties en views zijn in apart folders geplaatst" ([#72](../bronduidingen/issues/72.md), Acceptatiecriteria): kopieën van de Softwarecatalogus-views in de map *Views (Softwarecatalogus)*, met als naam de korte titel (`Titel view SWC`) en de naam van de organisatie ([#72](../bronduidingen/issues/72.md), fase 2).
- "Alle vanuit de SWC ingevoegde objecten hebben een property `Bron=Softwarecatalogus`", ook de relaties ([#72](../bronduidingen/issues/72.md) r34).
- Een ingevoegd object houdt bij een volgende export hetzelfde Object ID *(afgeleid: dan kan een architect een nieuwe export opnieuw inlezen zonder dubbele objecten, [#72](../bronduidingen/issues/72.md), Inzichten)*.
- Eigenschappen worden op naam herkend, niet op hun technische sleutel: zie [73](#73-een-nieuwe-gemma-release-importeren).
- "Het exportbestand bevat metadata zoals datum en GEMMA-versie" ([document, rij 72](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-72-exporteren-archimate-aanvullend)).
- De bestandsnaam bevat de exportdatum en de naam van de organisatie, "bijvoorbeeld `01-05-2025_Softwarecatalogus_AMEFF_export_Zeist.xml`" ([#72](../bronduidingen/issues/72.md), beschrijving).
- "De architectuurtool Archi importeert het AMEFF-exportbestand zonder foutmeldingen en toont de toegevoegde views met geplotte pakketten correct." ([document, rij 72](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-72-exporteren-archimate-aanvullend))

**Conflicten**

Geen.

**Open vragen**

- **Inhoud van de export voor aanbod en gebruik.** Het document verwijst voor de inhoud naar de pagina *Softwarecatalogus_AMEFF_export* op GEMMA Online, die niet in de bronnen staat; [#72](../bronduidingen/issues/72.md) werkte alleen fase 1 (pakketten) uit en kondigde de uitbreiding voor aanbod en gebruik aan (r24). Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#ameff-export-van-de-huidige-catalogus-pve-72) beschrijft de huidige export in de views *Softwarecatalogus modellering pakketten* en *koppelingen*: pakketten en pakketversies met *wordt gebruikt voor* en *is geschikt voor*, gemeenten, samenwerkingen en leveranciers als actor, en koppelingen als flow-relatie, binnengemeentelijk of naar een buitengemeentelijke component. De pagina op GEMMA Online toont de view *Softwarecatalogus modellering AMEFF-export* uit het model *Over GEMMA*, dat als gedeelde bron in de repository staat (`sources/modellen/2026-vng-over-gemma`). *Voorstel:* die view aanwijzen als bron, met een bronduiding; de export volgt haar, in de termen van het nieuwe model (module in plaats van pakketversie, gebruik en koppelingen op moduleniveau).
- **Naam van het model.** [#72](../bronduidingen/issues/72.md) noemt het model "Softwarecatalogus Zeist" (fase 1) en "Gemeente <naam>" (aanvullende criteria). *Voorstel:* de naam van de organisatie die exporteert, zonder het organisatietype, want ook een samenwerking heeft een pakketoverzicht.
- **Welke overzichten.** PvE 72 zegt "mijn gebruiksdata"; de autorisatiematrix geeft de export ook aan de aanbod-beheerder en de VNG-raadpleger, die geen eigen pakketoverzicht hebben. *Voorstel:* een gebruiker exporteert elk pakketoverzicht en elk portfolio dat hij mag plotten ([77](#77-pakketoverzichten-plotten-op-een-view)); een portfolio met *is geschikt voor*.
- **Niet toetsbare woorden.** "duidelijke call-to-action" (72), "gebruiksvriendelijk" en "duidelijke foutmelding" (73) en "duidelijke en correcte informatie" (77) zijn niet objectief te toetsen ([document](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md), Ontbrekend). *Voorstel:* per woord een toets: de knop staat bij het pakketoverzicht naast de andere exports; een gebruikerstest met de functioneel beheerder voor de import; een foutmelding noemt het element of de regel en wat er mis is; voor de plaat de vergelijking met GEMMA Online van [77](#77-pakketoverzichten-plotten-op-een-view).

### 73 Een nieuwe GEMMA-release importeren

| Kenmerk | Waarde |
|---|---|
| PvE 73 | "Als functioneel beheerder wil ik dat een nieuwe release van het GEMMA ArchiMate-model gebruiksvriendelijk ingelezen kan worden in de softwarecatalogus, waarbij de relaties die al zijn gemaakt tussen pakketten en de GEMMA blijven bestaan, opdat gemeenten overal dezelfde GEMMA versie zien. Ga naar https://www.gemmaonline.nl/wiki/Download_GEMMA_ArchiMate-repository voor meer informatie over het AMEFF bestand." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder leest een nieuwe release van het GEMMA-model in als AMEFF-bestand dat hij zelf kiest. De catalogus valideert het bestand, werkt alle elementen, relaties en views bij, ook verwijderingen, en houdt de relaties van pakketten, gebruik en koppelingen met de GEMMA vast op het Object ID. Na afloop ziet hij wat er is gewijzigd; mislukt de import, dan blijft de vorige release staan. Iedereen ziet dezelfde release, met haar versie. |
| Informatiemodel | Referentieconcept uit een referentiearchitectuur, met Referentiecomponent en Technologiecomponent; Standaard, Standaardversie, Cloud dienstverleningsmodel en Buitengemeentelijke voorziening ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)); de elementen van het [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud). Uitzondering: de release van een referentiearchitectuur en het Object ID van een referentieconcept ontbreken in het model ([todo](../todo.md)). |
| Type | Functioneel — import (beheer); niet-functioneel — performance |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) rij 73; [#71](../bronduidingen/issues/71.md) (goedgekeurd); [#72](../bronduidingen/issues/72.md) (goedgekeurd, r27); [#148](../bronduidingen/issues/148.md) (goedgekeurd); [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

*Importeren*

- Een functioneel beheerder kan een nieuwe release van het GEMMA ArchiMate-model gebruiksvriendelijk inlezen; de relaties die al zijn gemaakt tussen pakketten en de GEMMA blijven bestaan, zodat gemeenten overal dezelfde GEMMA-versie zien ([PvE 73](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- "De functioneel beheerder kan met behulp van documentatie zelfstandig een nieuwe versie van het GEMMA AMEFF-bestand importeren" ([document, rij 73](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend)).
- Hij selecteert zelf het bestand om te importeren, en alleen geldige AMEFF-bestanden kunnen worden geïmporteerd ([#71](../bronduidingen/issues/71.md) r7).
- De autorisatiematrix geeft "Importeren ArchiMate" alleen aan de functioneel beheerder ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- "Het importeren van het GEMMA AMEFF-bestand duurt niet langer dan 2 minuten (grootte nu 14MB)" ([document, rij 73](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend)).
- Eigenschappen worden op naam herkend (`Object ID`, `GEMMA type`, `Publiceren`, `Titel view SWC`), niet op de `propertyDefinition identifier`, want die "is de technische sleutel en is dynamisch" ([#72](../bronduidingen/issues/72.md) r27); dat geldt ook voor de export ([72](#72-pakketoverzicht-exporteren-als-ameff-bestand)).

*Resultaat en fouten*

- Na een import toont de catalogus het resultaat: wat er is gebeurd ([#71](../bronduidingen/issues/71.md) r7), met per soort (views, elementen, relaties) het aantal toegevoegd, gewijzigd en verwijderd ([#71](../bronduidingen/issues/71.md) r13).
- "Bij fouten krijgt de functioneel een duidelijke foutmelding, inclusief aanwijzingen wat gecorrigeerd moet worden." ([document, rij 73](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend))
- "Bij een mislukte import wordt automatisch teruggeschakeld naar de vorige GEMMA-versie zonder gegevensverlies." ([document, rij 73](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend))
- "De GEMMA versie van een succesvol ingelezen AMEFF-bestand is zichtbaar" ([document, rij 73](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend)); de versie is de eigenschap *Release* van het model ([#148](../bronduidingen/issues/148.md): "om versie te tonen").
- Er is per referentiearchitectuur één actuele release in de catalogus; zoeken, filteren, uitleg, links, plaat en export gebruiken haar *(afgeleid: PvE 73 "opdat gemeenten overal dezelfde GEMMA versie zien")*.

*Wijzigingen en relaties*

- "Alle elementen, relaties en views uit het GEMMA AMEFF-bestand worden bijgewerkt, dus ook verwijderingen" ([document, rij 73](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend)).
- "De bestaande relaties tussen pakketten, koppelingen en de GEMMA blijven behouden." ([document, rij 73](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend))
- "Uitzondering is het verwijderen van relaties tussen pakketten, koppelingen en de GEMMA-architectuur. Deze zijn altijd te herstellen door dezelfde referentiecomponent (met hetzelfde Object ID) opnieuw aan te bieden." ([document, rij 73](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-73-importeren-archimate-aanvullend))
- De catalogus legt de relatie van een pakket, gebruik of koppeling met een referentieconcept, standaard of standaardversie vast op het Object ID, niet op het ArchiMate-ID van het bestand ([#148](../bronduidingen/issues/148.md): het Object ID is stabiel, "onder controle van VNGR"; het ArchiMate-ID genereert Archi).
- Verdwijnt een referentieconcept uit de GEMMA, dan wordt de relatie ermee niet verwijderd maar niet meer getoond in zoeken, filteren, plaat en export; komt het concept met hetzelfde Object ID terug, dan is de relatie er weer *(afgeleid: het document laat de import alles bijwerken, behalve het verwijderen van deze relaties, die "altijd te herstellen" zijn)*.
- Een element met hetzelfde Object ID en andere eigenschappen is een wijziging, geen nieuw element; de relaties met pakketten volgen *(afgeleid: [#71](../bronduidingen/issues/71.md), Inzichten)*.
- Een standaardversie die in de nieuwe release de status Einde ondersteuning of Teruggetrokken krijgt, blijft bij de pakketten die haar ondersteunen, met die status: zie [Aanbod 1](aanbod.md#1-zoeken-en-filteren-op-standaarden).

*Meerdere modellen*

- De import leest een model in met een eigen model-ID, zodat een tweede referentiearchitectuur of een tweede model de GEMMA niet overschrijft *(afgeleid: de catalogus ondersteunt de referentiearchitecturen van meerdere sectoren, [Aanbod 2](aanbod.md#2-pakketten-registreren-en-classificeren); [#148](../bronduidingen/issues/148.md) vraagt een `model-id` "geschikt voor opvragen meerdere ArchiMate-modellen")*.

**Conflicten**

Geen.

**Open vragen**

- **Opgaven bij een verdwenen concept** (doorgeschoven uit Aanbod). Wat merken aanbieders en afnemers als een referentiecomponent, standaard of standaardversie waaraan hun pakket of gebruik hangt, uit de GEMMA verdwijnt? De relatie blijft bewaard, maar is niet meer zichtbaar. *Voorstel:* het resultaat van de import noemt de modules en gebruiken waarvan een relatie niet meer wordt getoond; de aanbod-beheerders en gebruik-beheerders die het betreft, krijgen een signaal in hun werkvoorraad om opnieuw te classificeren ([Begrippen](begrippen.md): signaal, werkvoorraad).
- **Wat geldig is.** [#71](../bronduidingen/issues/71.md) r7 vraagt "Alleen geldige ameff bestanden". *Voorstel ([#71](../bronduidingen/issues/71.md), Ontbrekend):* geldig is valide tegen het XML-schema van het ArchiMate Exchange Format; een element zonder Object ID en een dubbele korte titel van een view ([#122](../bronduidingen/issues/122.md) r14) meldt de import als waarschuwing.
- **De norm meegroeien.** De norm van 2 minuten gaat uit van 14 MB; het bestand van de GEMMA groeit. *Voorstel:* de norm per MB uitdrukken (2 minuten per 14 MB).

### 74 GEMMA-concepten ontsluiten

| Kenmerk | Waarde |
|---|---|
| PvE 74 | "Als gebruiker van de Softwarecatalogus wil ik beschikken over de GEMMA architectuurconcepten (referentiecomponenten, standaarden, applicatieservices, etc), opdat deze beschikbaar zijn voor het meta-dateren, zoeken en filteren van pakketten en diensten" Rol: Alle; organisatie: Alle. |
| Omschrijving | De catalogus stelt de concepten van de ingelezen referentiearchitectuur beschikbaar om pakketten en diensten te classificeren, te zoeken en te filteren: in de schermen als filters, en via een API die de ArchiMate-modellen leest. Hier staat ook de eis die voor de hele functionaliteitgroep geldt: de catalogus is voorbereid op meer soorten referentieconcept dan de referentiecomponent. |
| Informatiemodel | Referentieconcept uit een referentiearchitectuur bij een Sector, met Referentiecomponent, Technologiecomponent en Bedrijfsobject; Standaard en Standaardversie ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)); de elementen van het [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud). Uitzondering: domein, zie Conflicten. |
| Type | Functioneel — raadplegen; API |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) inleiding, rij 74; [#70](../bronduidingen/issues/70.md) (goedgekeurd); [#146](../bronduidingen/issues/146.md) (goedgekeurd); [#148](../bronduidingen/issues/148.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

*Voor de hele functionaliteitgroep*

- "Voor de acceptatiecriteria geldt dat de oplossing voorbereid moet zijn op meerdere invullingen van Referentieconcept, met als startpunt de referentiecomponent." ([document, inleiding van de tabel](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#alle-eisen-voorbereid-op-meerdere-referentieconcepten-aanvullend)); dat geldt voor 72–77.
- Een referentieconcept komt uit een referentiearchitectuur bij een sector; de soorten zijn referentiecomponent, technologiecomponent en bedrijfsobject ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)). Een nieuwe soort vraagt geen nieuwe functionaliteit *(afgeleid: import, filters, plaat en export werken op referentieconcepten; een filter is een selectie op ArchiMate-type en `GEMMA type`, [#146](../bronduidingen/issues/146.md), Inzichten)*.

*Beschikbaar voor classificeren, zoeken en filteren*

- Een gebruiker beschikt over de GEMMA-architectuurconcepten (referentiecomponenten, standaarden, applicatieservices en andere), voor het meta-dateren, zoeken en filteren van pakketten en diensten ([PvE 74](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Meta-dateren is het classificeren van een pakket bij het registreren: zie [Aanbod 2](aanbod.md#2-pakketten-registreren-en-classificeren) *(afgeleid: [#70](../bronduidingen/issues/70.md), Ontbrekend)*.
- Gebruikers kunnen zoeken en filteren op basis van de GEMMA-architectuur, zoals referentiecomponenten, standaarden, applicatieservices en bedrijfsfuncties ([document, rij 74](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-74-ontsluiten-architectuurconcepten-aanvullend), zonder domeinen: zie Conflicten).
- De filters, en hoe hun concepten in het model te herkennen zijn: referentiecomponenten (`application-component`, `GEMMA type=Referentiecomponent`), standaarden (`Constraint`, `GEMMA type=Standaard`), doelgroepen (`BusinessRole`, `GEMMA subtype=Doelgroep`), applicatieservices (`ApplicationService`, alleen de bovenste in de hiërarchie, met de doelgroepen als wortel) en bedrijfsfuncties (`BusinessFunction`, de hiërarchie tot en met `GEMMA type=Bedrijfsfunctie`) ([#146](../bronduidingen/issues/146.md) r3).
- De hiërarchieën volgen de relaties in de view *Softwarecatalogus afgeleide relaties* ([#146](../bronduidingen/issues/146.md) r3).
- Zolang de GEMMA `GEMMA subtype` gebruikt (in de release van 2026-10-02 voor Doelgroep en Domein), herkent de catalogus doelgroepen daaraan; daarna aan `GEMMA type` ([#146](../bronduidingen/issues/146.md) r4: "We gaan GEMMA subtype specifiek voor de nieuwe SWC al uitfaseren"; [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md)).
- Filteren op een applicatieservice, doelgroep of bedrijfsfunctie toont de pakketten die gekoppeld zijn aan een referentiecomponent die daarbij hoort *(afgeleid: een pakket is gekoppeld aan referentiecomponenten, [Aanbod 2](aanbod.md#2-pakketten-registreren-en-classificeren); de andere concepten hangen daar in de GEMMA aan, [#146](../bronduidingen/issues/146.md), Inzichten)*.

*API*

- "De GEMMA-architectuur is opvraagbaar met een API" en "De API is testbaar" ([document, rij 74](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-74-ontsluiten-architectuurconcepten-aanvullend)).
- De API leest alleen: "update is geen eis, update van gehele model via de import" ([#70](../bronduidingen/issues/70.md) r14).
- Testbaar betekent gedocumenteerd: "De AMEFF API kan ik niet testen zolang deze niet gedocumenteerd is." ([#70](../bronduidingen/issues/70.md) r18); de documentatie legt elke operatie, elke queryparameter en de betekenis van elk ID uit, ook hoe je filtert op een eigenschap ([#70](../bronduidingen/issues/70.md) r14; [#148](../bronduidingen/issues/148.md)).
- De API is "geschikt voor opvragen meerdere ArchiMate-modellen": `/models` levert de lijst van modellen, en elke vraag noemt het model met zijn `model-id`, niet met zijn naam, want "namen veranderen" ([#148](../bronduidingen/issues/148.md)).
- Het model-object levert de eigenschappen *Release*, *Object ID*, *Publiceren* en *Type model*, niet het hele model ([#148](../bronduidingen/issues/148.md)).
- Het Object ID is te gebruiken als queryparameter en als deel van een stabiele URI; de API werkt ook voor een model zonder Object ID ([#148](../bronduidingen/issues/148.md)).
- Elementen en relaties hebben hun ArchiMate-type; relaties zijn te filteren op type, elementen op de eigenschappen van de filters hierboven ([#148](../bronduidingen/issues/148.md); [#146](../bronduidingen/issues/146.md) r3).
- Eigenschappen staan overal met hun naam; lege eigenschappen worden weggelaten ([#148](../bronduidingen/issues/148.md)).
- Views: "Zonder id een lijst van view-id's ophalen, met id de viewdefinitie ophalen" ([#148](../bronduidingen/issues/148.md)).

*Wie*

- De autorisatiematrix geeft "Ontsluiten architectuur concepten" alleen aan de functioneel beheerder ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)); zie Conflicten.

**Conflicten**

- **Domeinen als filter.** Het document (vastgesteld) laat zoeken en filteren op "referentiecomponenten, standaarden, applicatieservices en/of domeinen"; het Archi-model (leidend voor begrippen) deelt een referentieconcept in "in applicatieservices, bedrijfsfuncties" en kent geen domein. Een besluitnemer schreef in 2026: "Het filter domeinen wordt weinig gebruikt en kan daarom voorlopig worden weggelaten." ([#146](../bronduidingen/issues/146.md) r11). Gevolg: het criterium volgt het model en noemt geen domeinen ([todo](../todo.md), *Domeinen als filter*). *Voorstel:* domein uit het document halen, met #146 r11 als reden; domeinen blijven de top van de hiërarchie van bedrijfsfuncties ([#146](../bronduidingen/issues/146.md) r3), geen eigen filter.
- **Wie de concepten ontsluit.** PvE 74 (baseline) geeft de eis aan "Alle"; de autorisatiematrix (§12, versie 2025) alleen aan de functioneel beheerder. Gevolg: volgens de matrix kan een gebruiker niet filteren op referentiecomponenten. *Voorstel:* het PvE gaat voor, zoals bij Aanbod en Gebruik beslist; iedereen, ook zonder account, raadpleegt de concepten in de schermen en via de API; de matrix in het document bijwerken.

**Open vragen**

- **Wie de API gebruikt.** De bronnen noemen de catalogus zelf (filters, platen) en deeplinks; of externe partijen de API gebruiken, en of zij moeten inloggen, zeggen ze niet. *Voorstel ([#148](../bronduidingen/issues/148.md), Ontbrekend):* de API is openbaar en alleen-lezen, zoals de GEMMA zelf openbaar is.
- **Technologiecomponenten als filter.** Het Archi-model kent ze als referentieconcept; [#146](../bronduidingen/issues/146.md) r3 noemt ze niet. *Voorstel:* een filter op technologiecomponent voor systeemsoftware, zoals referentiecomponent voor applicaties.
- **Vrij zoeken op een GEMMA-concept.** Het document zegt "zoeken en filteren"; de issues werken alleen filters uit. *Voorstel ([#146](../bronduidingen/issues/146.md), Ontbrekend):* vrij zoeken vindt pakketten ook op de naam van een referentiecomponent of standaard waaraan ze zijn gekoppeld.

### 75 Uitleg bij GEMMA-concepten

| Kenmerk | Waarde |
|---|---|
| PvE 75 | "Als gebruiker van de Softwarecatalogus wil ik waar GEMMA-concepten worden getoond, wil ik dat GEMMA-concepten worden uitgelegd of verklaard, zodat ik in één keer kan zien wat deze inhoud. (Glossary)" Rol: Alle; organisatie: Alle. |
| Omschrijving | Overal waar de catalogus een GEMMA-concept toont (filter, lijst, pakketpagina, plaat), kan de gebruiker de definitie zien zonder de pagina te verlaten. De definitie komt uit het ingelezen model en is ook via de API op te vragen. |
| Informatiemodel | Referentieconcept, Standaard en Standaardversie, met hun definitie (*documentation* in het [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud); [informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) rij 75; [#106](../bronduidingen/issues/106.md) (goedgekeurd) |

**Acceptatiecriteria**

- Waar GEMMA-concepten worden getoond, worden ze uitgelegd, zodat de gebruiker in één keer ziet wat ze inhouden ([PvE 75](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- "Onderdelen van de GEMMA-architectuur en de definitie zijn met een (linked data) API opvraagbaar." ([document, rij 75](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-75-uitleg-bij-gemma-concepten-glossary-aanvullend)); de API is die van [74](#74-gemma-concepten-ontsluiten), ook in de views ([#106](../bronduidingen/issues/106.md)).
- "Definities worden weergegeven via een interactieve optie binnen de softwarecatalogus" ([document, rij 75](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-75-uitleg-bij-gemma-concepten-glossary-aanvullend)).
- De uitleg staat bij elk GEMMA-concept in filters, lijsten en op pakketpagina's, niet alleen in de plaat *(afgeleid: PvE 75 "waar GEMMA-concepten worden getoond")*; in de plaat is het de tooltip van [77](#77-pakketoverzichten-plotten-op-een-view).
- De definitie is de documentatie van het element in het ingelezen model, en verandert mee met een nieuwe release *(afgeleid: de catalogus heeft geen eigen lijst; [#106](../bronduidingen/issues/106.md), Inzichten)*. De uitleg bij velden en knoppen van de catalogus zelf is iets anders: de toelichtende teksten van de functioneel beheerder (PvE 23, [Begrippen](begrippen.md)).

**Conflicten**

Geen.

**Open vragen**

- **Wat "linked data" vraagt.** Een vaste URI per concept, of ook een formaat als JSON-LD of RDF? *Voorstel ([#106](../bronduidingen/issues/106.md), Ontbrekend):* het Object ID als stabiele URI ([74](#74-gemma-concepten-ontsluiten)); een linked-data-formaat alleen als een afnemer erom vraagt.

### 76 Doorverwijzen naar GEMMA Online

| Kenmerk | Waarde |
|---|---|
| PvE 76 | "Als gebruiker van de Softwarecatalogus wil ik vanuit de GEMMA architectuurconcepten (referentiecomponenten, standaarden, etc) worden doorverwezen naar GEMMA online, opdat ik direct toegang heb tot de detail architectuurinformatie" Rol: Alle; organisatie: Alle. |
| Omschrijving | Elk GEMMA-concept dat de catalogus toont, linkt naar zijn pagina op GEMMA Online, die opent in een nieuw tabblad. De link is de basis-URL van GEMMA Online, die de functioneel beheerder per omgeving instelt, met het Object ID van het concept. In een plaat zit de link op een icoon, zodat slepen en klikken elkaar niet hinderen. |
| Informatiemodel | Referentieconcept, Standaard en Standaardversie ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)), met het Object ID uit het [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud). Uitzondering: het Object ID ontbreekt in het model ([todo](../todo.md)). |
| Type | Functioneel — raadplegen; configuratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) rij 76; [#69](../bronduidingen/issues/69.md) (goedgekeurd); [#71](../bronduidingen/issues/71.md) (goedgekeurd, r13); [#122](../bronduidingen/issues/122.md) (goedgekeurd, r14) |

**Acceptatiecriteria**

- Vanuit de GEMMA-architectuurconcepten (referentiecomponenten, standaarden en andere) wordt de gebruiker doorverwezen naar GEMMA Online, voor de detailinformatie over de architectuur ([PvE 76](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- "De basis-URL naar GEMMA online is door functioneel beheerder te definiëren." ([document, rij 76](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-76-doorverwijzen-naar-gemma-online-aanvullend))
- "De acceptatieomgeving en de productieomgeving hebben ieder een eigen basis-URL die respectievelijk naar de staging- en productieomgeving van GEMMA online verwijst" ([document, rij 76](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-76-doorverwijzen-naar-gemma-online-aanvullend)).
- De basis-URL staat in de configuratie, niet bij de import: "deze URL wijzigt zeer zelden, niet bij iedere import" ([#71](../bronduidingen/issues/71.md) r13).
- "Elk element uit de GEMMA-architectuur bevat een link naar de relevante detailpagina op GEMMA online. Wanneer men op de link klikt opent in een nieuw tabblad de gekoppelde detailpagina." ([document, rij 76](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-76-doorverwijzen-naar-gemma-online-aanvullend))
- De link is de basis-URL met het pad `/wiki/GEMMA/id-{Object ID}`, "Waarbij je het Object ID vervangt met de waarde van de property Object ID" ([#69](../bronduidingen/issues/69.md) r8), niet met het ArchiMate-ID ([#122](../bronduidingen/issues/122.md) r14).
- Links staan onder meer bij de standaarden van een pakket en bij de elementen in views ([#69](../bronduidingen/issues/69.md) r5), en bij elk ander GEMMA-concept dat de catalogus toont, in lijsten en filters *(afgeleid: het document zegt "Elk element uit de GEMMA-architectuur")*.
- In een view is niet het hele element aanklikbaar, maar een icoon achter de naam ([#69](../bronduidingen/issues/69.md) r5): "hooveren boven icoon toont een 'klik'-vingertje, hooveren boven een element toont een 'sleep'-handje" ([#69](../bronduidingen/issues/69.md) r12).

**Conflicten**

Geen.

**Open vragen**

- **Elementen zonder Object ID of uit een ander model.** Een element uit een ander model heeft mogelijk geen Object ID en geen pagina op GEMMA Online. *Voorstel ([#69](../bronduidingen/issues/69.md), Ontbrekend):* een basis-URL per model; een link alleen als het element een Object ID heeft en het model een basis-URL.

### 77 Pakketoverzichten plotten op een view

| Kenmerk | Waarde |
|---|---|
| PvE 77 | "Als gebruiker wil ik de pakketoverzichten of portfolio's die ik mag inzien, kunnen plotten op een GEMMA-view waarop ik kan inzoomen en die ik kan downloaden als SVG, zodat ik een duidelijk overzicht heb en deze kan gebruiken ter ondersteuning van gesprekken." Rol: Alle; organisatie: Alle. |
| Omschrijving | Een gebruiker kiest een pakketoverzicht dat hij mag inzien, of het portfolio van een aanbieder, en een view uit de GEMMA, en ziet de pakketten in de referentiecomponenten waarvoor ze worden gebruikt (of waarvoor ze geschikt zijn). De view ziet eruit als op GEMMA Online, toont de definitie van een element als hij erover beweegt, is in te zoomen en te downloaden als SVG. |
| Informatiemodel | Gebruik van een Module, *gebruikt voor* een Referentieconcept ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)); Module *geschikt voor* een Referentiecomponent ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)); de views van het [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md). |
| Type | Functioneel — raadplegen; niet-functioneel — weergave, toegankelijkheid, performance |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | vastgesteld |
| Bronnen | [Acceptatiecriteria referentiearchitectuur](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) rij 77; [#68](../bronduidingen/issues/68.md) (goedgekeurd); [#122](../bronduidingen/issues/122.md) (goedgekeurd); [#123](../bronduidingen/issues/123.md) (goedgekeurd); [#72](../bronduidingen/issues/72.md) (goedgekeurd, r21); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

*Wat wordt geplot*

- Een gebruiker kan de pakketoverzichten of portfolio's die hij mag inzien, plotten op een GEMMA-view waarop hij kan inzoomen en die hij kan downloaden als SVG ([PvE 77](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- "Gebruikers kunnen de pakketoverzichten of portfolio's die zij mogen inzien, visualiseren op een GEMMA-view." ([document, rij 77](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend))
- Welke pakketoverzichten een gebruiker mag inzien, staat bij [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik); hij plot een pakketoverzicht zoals hij het heeft gefilterd ([Gebruik 31](gebruik.md#31-het-eigen-pakketoverzicht-filteren): "een overzichtelijk lijst die ik kan plotten op architectuurplaten") *(afgeleid: PvE 77 "die ik mag inzien")*.
- Een portfolio is het aanbod van een aanbieder ([Begrippen](begrippen.md)); iedereen raadpleegt het aanbod ([Aanbod 1](aanbod.md#1-zoeken-en-filteren-op-standaarden)), dus iedereen kan een portfolio plotten *(afgeleid)*.
- "De GEMMA-view toont de relaties tussen pakketten en referentiecomponenten. De oplossing is voorbereid op het tonen van de relaties met andere referentieconcepten zoals applicatieservices of diensten." ([document, rij 77](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend))
- Een pakket uit een pakketoverzicht staat in de nodes van de referentiecomponenten waarvoor het gebruik *gebruikt voor* is ([Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties)); een pakket uit een portfolio in die waarvoor de module *geschikt voor* is ([Aanbod 2](aanbod.md#2-pakketten-registreren-en-classificeren)) *(afgeleid: de opgave van de afnemer en die van de aanbieder, zoals in de huidige export, [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#ameff-export-van-de-huidige-catalogus-pve-72))*.
- De pakketten worden geplot in de nodes van de referentiecomponenten, in alle voorkomens op de view, met kleinere nodes naarmate er meer pakketten zijn ([#72](../bronduidingen/issues/72.md) r21); zo plot ook de export ([72](#72-pakketoverzicht-exporteren-als-ameff-bestand)).

*Welke views*

- "Gebruikers selecteren eerst de GEMMA-view waarop ze het pakketoverzicht geplot willen hebben." ([document, rij 77](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend))
- De keuze bestaat minimaal uit de Softwarecatalogus-views: de views met `Publiceren=Softwarecatalogus en GEMMA Online en redactie`, met referentiecomponenten die groot genoeg zijn om in te plotten. "Het goed weergeven van deze views is minimale eis. Wel moet het mogelijk zijn om ook andere views in de Softwarecatalogus te gebruiken." ([#68](../bronduidingen/issues/68.md) r4)
- Een view toont als titel de korte titel uit `Titel view SWC` als die er is, anders de naam, en daaronder de toelichting (*documentation*) ([#122](../bronduidingen/issues/122.md) r8; [#68](../bronduidingen/issues/68.md) r4). Een dubbele korte titel is een fout in de GEMMA, die de GEMMA herstelt ([#122](../bronduidingen/issues/122.md) r14).
- Ook een view uit een ander ingelezen model is te gebruiken; de API vraagt dan views en elementen op uit dat model ([#68](../bronduidingen/issues/68.md) r10).

*Weergave*

- "De GEMMA-views maken gebruik van de ArchiMate-symbolen, zoals beschreven op DisplayArchiMateGlossary" ([document, rij 77](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend)).
- "De SVG moet consistent zijn met de visuele stijl en structuur van GEMMA Online." ([document, rij 77](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend))
- Consistent betekent onder meer: elementen en relaties in "`Segoe UI 9 regular`" ([#68](../bronduidingen/issues/68.md) r16), en een note (legenda) "default links uitlijnen en geen tooltip tonen" ([#68](../bronduidingen/issues/68.md) r23). De toets is een set testviews met nesting, relaties met bendpoints en labels, kruisende relaties, groupings als achtergrond, elementen uit de motivatielaag en notes met een legenda ([#68](../bronduidingen/issues/68.md) r4, r10), vergeleken met dezelfde views op GEMMA Online *(afgeleid: [#68](../bronduidingen/issues/68.md), Inzichten)*.
- De weergave werkt in de browsers die bezoekers het meest gebruiken ([#68](../bronduidingen/issues/68.md) r19).
- "De SVG bevat de definities van de getoonde elementen en toont deze als over een element wordt gehovered." ([document, rij 77](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend)); dat is de uitleg van [75](#75-uitleg-bij-gemma-concepten). Elk element in de view linkt via een icoon naar GEMMA Online ([76](#76-doorverwijzen-naar-gemma-online)).

*Inzoomen en downloaden*

- "Gebruikers kunnen inzoomen op specifieke delen." ([document, rij 77](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend))
- Zoomen is soepel, met verschuiven, een knop om terug te gaan naar de beginstand, ondersteuning van touchscreens en een scherpe weergave bij elke zoom ([#123](../bronduidingen/issues/123.md), beschrijving); zoomen met het muiswiel en slepen, met knoppen voor plus, min en reset ([#123](../bronduidingen/issues/123.md) r11, r12).
- Bij de plaat staat een korte uitleg over zoomen en navigeren ([#123](../bronduidingen/issues/123.md) r11: "In het definitieve ontwerp zal er nog een uitleg nodig zijn").
- Zoomen, verschuiven, reset en de links in de view zijn ook met het toetsenbord te bedienen *(afgeleid: "De softwarecatalogus voldoet aan de eisen van digitoegankelijk", PvE 89, wettelijke eis; WCAG eist dat alle functionaliteit met het toetsenbord bedienbaar is)*.
- "De GEMMA-view kan worden gedownload als SVG-bestand." en "De gedownloade SVG bevat duidelijke en correcte informatie." ([document, rij 77](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md#pve-77-plotten-op-views-aanvullend))

*Wie*

- De autorisatiematrix geeft bij "Plotten op views" "Ja" aan de aanbod-beheerder, de gebruik-beheerder, de gebruik-raadpleger, de functioneel beheerder en de VNG-raadpleger, en "Nee" aan de bezoeker ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)); zie Conflicten.

**Conflicten**

- **De bezoeker in de autorisatiematrix.** PvE 77 (baseline) geeft de eis aan "Alle"; de autorisatiematrix (§12, versie 2025) geeft de bezoeker bij "Plotten op views" "Nee". Gevolg: een bezoeker zonder account kan volgens de matrix geen portfolio plotten, terwijl hij het aanbod wel raadpleegt. *Voorstel:* het PvE gaat voor, zoals bij Aanbod en Gebruik beslist; een bezoeker plot portfolio's, geen pakketoverzichten (die mag hij niet inzien, [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik)); de matrix in het document bijwerken.

**Open vragen**

- **Een gebruik zonder *gebruikt voor*.** Een afnemer hoeft bij een gebruik geen referentieconcept op te geven; dan is er geen plek op de view. *Voorstel:* zo'n pakket wordt niet geplot; onder de plaat staat een lijst van de pakketten die niet zijn geplot, met de reden, zodat de gebruik-beheerder *gebruikt voor* kan aanvullen.
- **Een norm voor de laadtijd.** Er is geen norm voor het tonen van een view met een geplot pakketoverzicht: een besluitnemer vond 30 seconden voor de grootste view "te lang" en noemde 3 seconden "heel mooi" ([#68](../bronduidingen/issues/68.md) r11). [#154](../bronduidingen/issues/154.md) ging op in #160 (performance van views), dat niet in de bronnen staat. *Voorstel:* #160 ophalen als context; tot dan: een view met het grootste pakketoverzicht in de catalogus is binnen 3 seconden zichtbaar.
- **Welke browsers.** De lijst van [#68](../bronduidingen/issues/68.md) r19 staat alleen in een afbeelding. *Voorstel:* de ondersteunde browsers als tekst vastleggen, bij de niet-functionele eisen.
- **Veel pakketten in één referentiecomponent.** [#72](../bronduidingen/issues/72.md) r21 noemt kleinere nodes "lelijk bij meer dan 2 applicaties" en vraagt suggesties. *Voorstel:* boven een aantal (bijvoorbeeld 6) toont de node het aantal pakketten, met de namen in de tooltip en in de lijst onder de plaat.
- **Groter bekijken.** Een besluitnemer wil het kijkvenster groter, of de view in een nieuw tabblad, "later te bepalen" ([#123](../bronduidingen/issues/123.md) r12). *Voorstel:* een knop die de view op volledige schermgrootte opent.
- **Diensten als referentieconcept.** Het document noemt "andere referentieconcepten zoals applicatieservices of diensten"; welke diensten (buitengemeentelijke diensten uit de GEMMA, of diensten uit het aanbod) zegt het niet. *Vraag aan de product owner.*
