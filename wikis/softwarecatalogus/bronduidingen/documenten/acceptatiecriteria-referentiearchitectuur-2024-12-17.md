---
id: acceptatiecriteria-referentiearchitectuur-2024-12-17
type: bronduiding
document: Acceptatiecriteria SWC component referentiearchitectuur
versie: '2024-12-17'
status: vastgesteld
pve:
- '72'
- '73'
- '74'
- '75'
- '76'
- '77'
raakt_ook:
- '2'
- '31'
- '33'
functionaliteitgroep: Referentiearchitectuur
bijgewerkt: 2026-12-03
---

# Acceptatiecriteria SWC component referentiearchitectuur (2024-12-17)

Bron: [document in de momentopname](../../bronnen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17/Acceptatiecriteria_SWC_component_referentiearchitectuur.md) · [origineel (docx)](../../bronnen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17/Acceptatiecriteria_SWC_component_referentiearchitectuur.docx) · [manifest](../../bronnen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17/manifest.json)

## Kern

Het document legt per PvE-eis van de functionaliteitgroep Referentiearchitectuur (72–77) de acceptatiecriteria vast. Het was de afgesproken acceptatiebasis met de leverancier van de vorige realisatie. De user stories zijn letterlijk de PvE-teksten; de criteria maken ze toetsbaar. Eén eis geldt voor alle eisen: de oplossing is voorbereid op meer soorten *referentieconcept* dan alleen de referentiecomponent. De VNGR-issues van 2025 (#68–#72, #106) nemen de criteria vrijwel letterlijk over, en wijken op enkele punten af.

## Inhoud

Vindplaats: de tabel onder *Acceptatiecriteria epic referentiearchitectuur* (rij per ID). De criteria zijn *aanvullend* op het PvE; ze gelden "aanvullend op de non-functionele eisen uit het Programma van Eisen, die voor alle user stories van toepassing zijn".

### Alle eisen: voorbereid op meerdere referentieconcepten (aanvullend)

> In het informatiemodel voorzieningencatalogus wordt het objecttype Referentieconcept gedefinieerd. Voor de acceptatiecriteria geldt dat de oplossing voorbereid moet zijn op meerdere invullingen van Referentieconcept, met als startpunt de **referentiecomponent**.

### PvE 73 Importeren ArchiMate (aanvullend)

> - De functioneel beheerder kan met behulp van documentatie zelfstandig een nieuwe versie van het GEMMA AMEFF-bestand importeren
> - Bij fouten krijgt de functioneel een duidelijke foutmelding, inclusief aanwijzingen wat gecorrigeerd moet worden.
> - De bestaande relaties tussen pakketten, koppelingen en de GEMMA blijven behouden.
> - Bij een mislukte import wordt automatisch teruggeschakeld naar de vorige GEMMA-versie zonder gegevensverlies.
> - De GEMMA versie van een succesvol ingelezen AMEFF-bestand is zichtbaar
> - Alle elementen, relaties en views uit het GEMMA AMEFF-bestand worden bijgewerkt, dus ook verwijderingen
> - Uitzondering is het verwijderen van relaties tussen pakketten, koppelingen en de GEMMA-architectuur. Deze zijn altijd te herstellen door dezelfde referentiecomponent (met hetzelfde Object ID) opnieuw aan te bieden.
> - Het importeren van het GEMMA AMEFF-bestand duurt niet langer dan 2 minuten (grootte nu 14MB)

### PvE 74 Ontsluiten architectuurconcepten (aanvullend)

> - De GEMMA-architectuur is opvraagbaar met een API
> - De API is testbaar
> - Gebruikers kunnen zoeken en filteren op basis van GEMMA-architectuur, zoals referentiecomponenten, standaarden, applicatieservices en/of domeinen.

### PvE 75 Uitleg bij GEMMA-concepten (glossary) (aanvullend)

> - Onderdelen van de GEMMA-architectuur en de definitie zijn met een (linked data) API opvraagbaar.
> - Definities worden weergegeven via een interactieve optie binnen de softwarecatalogus

### PvE 76 Doorverwijzen naar GEMMA Online (aanvullend)

> - De basis-URL naar GEMMA online is door functioneel beheerder te definiëren.
> - De acceptatieomgeving en de productieomgeving hebben ieder een eigen basis-URL die respectievelijk naar de staging- en productieomgeving van GEMMA online verwijst
> - Elk element uit de GEMMA-architectuur bevat een link naar de relevante detailpagina op GEMMA online. Wanneer men op de link klikt opent in een nieuw tabblad de gekoppelde detailpagina.

### PvE 77 Plotten op views (aanvullend)

> - Gebruikers kunnen de pakketoverzichten of portfolio's die zij mogen inzien, visualiseren op een GEMMA-view.
> - De GEMMA-view toont de relaties tussen pakketten en referentiecomponenten. De oplossing is voorbereid op het tonen van de relaties met andere referentieconcepten zoals applicatieservices of diensten.
> - Gebruikers selecteren eerst de GEMMA-view waarop ze het pakketoverzicht geplot willen hebben.
> - De GEMMA-views maken gebruik van de ArchiMate-symbolen, zoals beschreven op DisplayArchiMateGlossary
> - De GEMMA-view kan worden gedownload als SVG-bestand.
> - De gedownloade SVG bevat duidelijke en correcte informatie.
> - De SVG bevat de definities van de getoonde elementen en toont deze als over een element wordt gehovered.
> - Gebruikers kunnen inzoomen op specifieke delen.
> - De SVG moet consistent zijn met de visuele stijl en structuur van GEMMA Online.

### PvE 72 Exporteren ArchiMate (aanvullend)

> - Gebruiker kunnen hun pakketoverzicht en koppelingen exporteren als een AMEFF-bestand via een duidelijke call-to-action.
> - De exportfunctionaliteit kan worden aangeroepen met als parameter een lijst van in te voegen pakketten en koppelingen
> - Het exportbestand bevat de elementen en relaties zoals beschreven op de pagina Softwarecatalogus_AMEFF_export.
> - Het exportbestand bevat metadata zoals datum en GEMMA-versie
> - De architectuurtool Archi importeert het AMEFF-exportbestand zonder foutmeldingen en toont de toegevoegde views met geplotte pakketten correct.

De links in het document: [Download_GEMMA_ArchiMate-repository](https://www.gemmaonline.nl/wiki/Download_GEMMA_ArchiMate-repository) (73), [DisplayArchiMateGlossary](https://www.gemmaonline.nl/wiki/DisplayArchiMateGlossary) (77), [Softwarecatalogus_AMEFF_export](https://www.gemmaonline.nl/wiki/Softwarecatalogus_AMEFF_export) (72), en het [informatiemodel voorzieningencatalogus](https://alliantie.github.io/voorzieningencatalogus/) (het GIV).

## Inzichten

- **Referentieconcept als abstractie.** Het document gaat uit van het GIV-objecttype *Referentieconcept*; het [Archi-model](../modellen/softwarecatalogus-archi-2026-12-03b.md) volgt dat met de specialisaties referentiecomponent, technologiecomponent en bedrijfsobject, en een gebruik is *gebruikt voor* een referentieconcept. *Afgeleid:* import, ontsluiting, plotten en export werken op referentieconcepten, niet alleen op referentiecomponenten; een tweede soort (applicatieservice) toevoegen vraagt geen nieuwe functionaliteit. Dat sluit aan op de vraag naar meerdere sectoren (PvE 2, [#4](../issues/4.md)), al noemt het document geen andere referentiearchitectuur dan de GEMMA.
- **Object ID is de stabiele sleutel.** Een verwijderde relatie is te herstellen "door dezelfde referentiecomponent (met hetzelfde Object ID) opnieuw aan te bieden" (73). Het [GEMMA-model](../modellen/2026-vng-gemma-2026-10-02.md) geeft elk element een `Object ID`. *Afgeleid:* de catalogus legt de relatie van een applicatie met een referentieconcept vast op het Object ID, niet op een technisch ID van het AMEFF-bestand, zodat een nieuwe release de relatie niet breekt.
- **Verwijderen zonder verlies.** Een import werkt alles bij, ook verwijderingen, maar relaties van applicaties en koppelingen met de GEMMA blijven bestaan (73). *Afgeleid:* een relatie met een referentieconcept dat uit de GEMMA verdwijnt, wordt niet verwijderd maar wordt niet meer getoond, en leeft weer op als het concept terugkomt.
- **De GEMMA-versie is overal dezelfde.** Het doel van PvE 73 ("opdat gemeenten overal dezelfde GEMMA versie zien") en de criteria "De GEMMA versie ... is zichtbaar" (73) en "metadata zoals datum en GEMMA-versie" (72) maken de versie van de GEMMA een gegeven van de catalogus. *Afgeleid:* er is één actuele GEMMA-versie; import, plaat en export noemen haar.
- **Wat een gebruiker mag inzien.** PvE 77 plot "de pakketoverzichten of portfolio's die zij mogen inzien". *Afgeleid:* de regels van [#20](../issues/20.md) (wie welk gebruik ziet) bepalen ook welke overzichten een gebruiker kan plotten.
- **Verhouding tot de issues.** De VNGR-issues van 2025 nemen de criteria over: [#71](../issues/71.md) (73), [#70](../issues/70.md) met de sub-issues [#146](../issues/146.md) en [#148](../issues/148.md) (74), [#106](../issues/106.md) (75), [#69](../issues/69.md) (76), [#68](../issues/68.md) met [#154](../issues/154.md) (77) en [#72](../issues/72.md) (72). Het document is vastgesteld en gaat boven de issues; hun afwijkingen staan hieronder bij Conflicten. De issues vullen het document aan, onder meer met de views waarop wordt geplot ([#68](../issues/68.md) r4), de inhoud van de export ([#72](../issues/72.md)), de filters ([#146](../issues/146.md)) en het ontwerp van de API ([#148](../issues/148.md)).

## Conflicten

Een voorstel is het oordeel van de AI, geen besluit; het blijft een open vraag tot de redacteur beslist.

**1. Export met een lijst van applicaties (PvE 72).** Het document eist dat de export "kan worden aangeroepen met als parameter een lijst van in te voegen pakketten en koppelingen"; in [#72](../issues/72.md) is dat criterium doorgehaald, zonder bevestiging van een besluitnemer. Het document is vastgesteld en gaat boven een issue. Een besluitnemer gaf in [#114](../issues/114.md) r6 de bediening: "Uit een pakket overzicht maak je een export. Die export bevat dan de op dat moment gefilterde pakketten en koppelingen." *Voorstel:* het criterium blijft; de lijst is het gefilterde applicatieoverzicht (PvE 31, [#22](../issues/22.md)).

**2. Uitleg in de software (PvE 75).** Het document eist ook "Definities worden weergegeven via een interactieve optie binnen de softwarecatalogus"; [#106](../issues/106.md) neemt alleen het API-criterium over. Opgelost: het document gaat boven het issue; beide criteria gelden.

**3. Domeinen als filter (PvE 74).** Het document laat zoeken en filteren op "referentiecomponenten, standaarden, applicatieservices en/of domeinen"; het Archi-model deelt referentieconcepten in naar applicatieservices en bedrijfsfuncties en kent geen domein. Het Archi-model is leidend voor begrippen. Een besluitnemer schreef in 2026 dat het filter domeinen "weinig gebruikt [wordt] en kan daarom voorlopig worden weggelaten" ([#146](../issues/146.md) r11). *Voorstel:* domein uit het document halen. Zie [todo](../../todo.md).

## Ontbrekend en verbeteringen

- **De inhoud van de export staat op GEMMA Online.** Criterium 3 van PvE 72 verwijst naar de pagina *Softwarecatalogus_AMEFF_export*, die niet in de bronnen staat. Het Archi-model beschrijft de huidige export in de views *Softwarecatalogus modellering pakketten* en *koppelingen*. *Voorstel:* een momentopname van de pagina als bron opnemen, of vastleggen dat de views in het Archi-model de inhoud bepalen.
- **Niet toetsbare woorden.** "gebruiksvriendelijk" (73), "duidelijke foutmelding" (73), "duidelijke call-to-action" (72), "duidelijke en correcte informatie" (77) en "consistent met de visuele stijl ... van GEMMA Online" (77) zijn niet objectief te toetsen. *Voorstel:* per woord een toets, zoals een gebruikerstest met functioneel beheer of een vergelijking met een plaat op GEMMA Online.
- **Welke views.** PvE 77 laat de gebruiker "de GEMMA-view" kiezen, maar zegt niet welke views in aanmerking komen. Beantwoord in [#68](../issues/68.md) r4 (besluitnemer): minimaal de views met `Publiceren=Softwarecatalogus en GEMMA Online en redactie`, maar ook andere views moeten te gebruiken zijn.
- **Diensten als referentieconcept.** PvE 77 noemt "andere referentieconcepten zoals applicatieservices of diensten". Welke diensten bedoeld zijn (buitengemeentelijke diensten uit de GEMMA, of diensten uit het aanbod) zegt het document niet. Besluit van de redacteur (2026-12-03): geen keuze nodig, "voorbereid op" is zonder antwoord te bouwen en te toetsen ([Referentiearchitectuur 77](../../specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view)).
- **Grootte van de GEMMA.** De norm van 2 minuten gaat uit van 14 MB; het AMEFF-bestand van de GEMMA (release 2026-07-01 in de gedeelde bronnen) is 13,4 MB. *Voorstel:* de norm uitdrukken per MB, zodat zij meegroeit.
- **Meerdere modellen.** Het document noemt alleen de GEMMA. Of andere referentiearchitecturen (andere sectoren) moeten kunnen worden geïmporteerd, is de open vraag van PvE 2 ([#4](../issues/4.md)).

## Verantwoording

Status **vastgesteld** (besluit van de redacteur, 2026-12-01): het document was de afgesproken acceptatiebasis met de leverancier van de vorige realisatie, opgesteld door de product owner in december 2024, vóór de issues van 2025 die de criteria overnamen. Een specificatie van PvE 72–77 die op dit document steunt, krijgt status *vastgesteld*. Er is geen versienummer; de versie is de datum van de laatste wijziging. Overgenomen: de algemene eis over referentieconcepten en de acceptatiecriteria per eis. De user stories zijn gelijk aan het PvE. Niet overgenomen: het voorstel voor de planning (sprints met de leverancier) en de aanzet tot een Definition of Done; die gaan over de realisatie van toen.
