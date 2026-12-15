---
id: ux
type: specificaties
functiegebied: Gebruikersvriendelijkheid (UX)
pve:
- '88'
bijgewerkt: 2026-12-15
---

# Gebruikersvriendelijkheid (UX)

**Doel**: Gebruikers kunnen hun werkzaamheden met de Softwarecatalogus zelfstandig, effectief en efficiënt uitvoeren. De interface sluit aan bij hun taken, begrippen en informatiebehoeften en biedt begrijpelijke interacties en ondersteuning. Deze specificatie geldt voor alle schermen, formulieren, overzichten en teksten. WCAG-eisen zijn afzonderlijk vastgelegd in [89 Digitale toegankelijkheid](niet-functioneel.md#89-digitale-toegankelijkheid).

Deze pagina beschrijft eerst wat gebruikers met de catalogus moeten kunnen bereiken, en stelt daarna eisen aan de interface die dat mogelijk maakt. Ze scheidt principes, uitvoeringsrichtlijnen en content:

| Pagina | Inhoud |
|---|---|
| Gebruikersvriendelijkheid (UX), deze pagina | Uitgangspunten, algemene richtlijnen en acceptatiecriteria |
| [Formulieren en invoer](ux-formulier-richtlijnen.md) | Concrete afspraken over formulieren, invoervelden, validatie en teksten |
| [Vormgeving en componenten](ux-vormgeving.md) | Huisstijl, weergave, breedtes, navigatie, schermpatronen, meldingen en componenten |
| [UX-teksten](ux-teksten.md) | De labels, toelichtingen en aanvullende uitleg per gegeven, gegenereerd uit het informatiemodel |

Hoe een afzonderlijk attribuut of een afzonderlijke relatie wordt ingevoerd, staat bij de functionele eis van dat formulier (Aanbod, Gebruik, Organisatie, Referentiearchitectuur). HTML-attributen en ARIA-implementaties kiest de leverancier; het resultaat ervan toetst [89](niet-functioneel.md#89-digitale-toegankelijkheid).

## Bronnen

[ISO 9241-110 en 9241-210](../../bronduidingen/richtlijnen/iso-9241-2026-12-14.md) (ISO 9241), [NL Design System](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md) (NL DS) met [aanvulling](../../bronduidingen/richtlijnen/nl-design-system-2026-12-14.md), [GOV.UK Design System](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md) met [aanvulling](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-14.md), [VNG huisstijl](../../bronduidingen/richtlijnen/vng-huisstijl-kleuren-2024-06-20.md), [W3C APG](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md), [Microsoft](../../bronduidingen/richtlijnen/microsoft-list-details-2026-12-10.md) en de [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) van Organisatie.

## Gebruikersvriendelijk

### 88 Intuïtief en eenvoudig te gebruiken

| Kenmerk | Waarde |
|---|---|
| PvE 88 | "De gebruikersinterface moet intuïtief en eenvoudig te gebruiken zijn, zodat gebruikers zonder uitgebreide training of technische kennis zelfstandig kunnen navigeren en taken uitvoeren. Het ontwerp moet consistent zijn met gangbare UX-principes, met duidelijke visuele feedback en logische workflows, en mag geen onnodige complexiteit bevatten. Voorkomen gebruikersfouten - De Softwarecatalogus valideert de invoer van metadata - Bij fouten worden aanwijzingen gegeven hoe de fout hersteld kan worden" Rol en organisatie: geen. |
| Omschrijving | Gebruikers voeren hun taken zelfstandig uit, zonder training. De interface volgt uit hun doelen en werkzaamheden, niet uit de structuur van het informatiemodel; invoer wordt gecontroleerd, met een aanwijzing voor herstel. Uitgewerkt in de uitgangspunten 88a–88h en in de richtlijnen voor [formulieren en invoer](ux-formulier-richtlijnen.md) en [vormgeving en componenten](ux-vormgeving.md). Of de interface werkt, blijkt uit toetsing met gebruikers; automatische tests toetsen de concrete afspraken. |
| Informatiemodel | Het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md) bepaalt welke informatie wordt vastgelegd en welke relaties er zijn, en met verplichte gegevens, formaten en waardenlijsten de controle van invoer; de interactie bepaalt hoe, wanneer en in welke samenhang die informatie wordt gevraagd en getoond ([88e](#88e-formulieren-en-invoer)). |
| Type | Niet-functioneel — bruikbaarheid |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 88, 89, 102, 103](../../bronduidingen/documenten/pve-bijlage-1-2.md); verder zie [Bronnen](#bronnen) |

**Acceptatiecriteria**

De criteria zijn van twee soorten. Automatische tests controleren of concrete afspraken worden nageleefd; ze bewijzen niet op zichzelf dat de interface gebruiksvriendelijk is. Dat toetsen gebruikers. Beide staan in het testrapport van [103](niet-functioneel.md#103-eerst-volledig-testen).

*Toetsing met gebruikers*

- Gebruikers kunnen zonder uitgebreide training of technische kennis zelfstandig navigeren en taken uitvoeren; het ontwerp volgt gangbare UX-principes, met duidelijke visuele feedback en logische workflows, zonder onnodige complexiteit ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Gebruikers voeren representatieve taken zelfstandig uit, zonder voorafgaande instructie.
- Gebruikers vinden relevante informatie en interpreteren zoekresultaten correct.
- Gebruikers vergelijken applicaties en diensten op basis van de beschikbare informatie.
- Gebruikers begrijpen de betekenis van labels, begrippen en toelichtingen.
- Gebruikers registreren en actualiseren gegevens zonder onnodige handelingen of dubbele invoer.
- Gebruikers begrijpen de status, actualiteit en volledigheid van informatie.
- Gebruikers begrijpen foutmeldingen en herstellen fouten zelfstandig.
- Gebruikers vinden hun weg tussen gerelateerde informatie en onderdelen van de catalogus.
- De toets is een gebruikerstest met minstens vijf gebruikers per groep (aanbieder, afnemer, bezoeker) op de acceptatieomgeving; elk voert zonder uitleg vooraf de taken uit die bij zijn rol horen (zoeken en vergelijken, een applicatie registreren, gebruik registreren, een collega toegang geven); de eis is gehaald als de meesten elke taak zelfstandig afronden ([#101](../../bronduidingen/issues/101.md) r3, een voorstel dat de redacteur overneemt, 2026-12-14). De taken en de drempel stelt VNG vooraf vast; bevindingen en verbeterpunten staan in het testrapport ([88h](#88h-onderzoek-en-toetsing)).

*Automatisch toetsbaar*

- De catalogus valideert de invoer van metadata en geeft bij fouten aanwijzingen hoe de fout hersteld kan worden ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)): elke invoer wordt bij het invoeren gecontroleerd tegen het informatiemodel (verplicht, formaat, waardenlijst, kardinaliteit), met de melding bij het veld ([102](niet-functioneel.md#102-informeren-bij-een-fout)).
- Formulieren volgen [Formulieren en invoer](ux-formulier-richtlijnen.md), schermen volgen [Vormgeving en componenten](ux-vormgeving.md), en elk gegeven heeft de tekst uit [UX-teksten](ux-teksten.md) of de tekst die de functioneel beheerder ervoor in de plaats zette ([Beheren content en configuratie 23](beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen)). Een andere oplossing mag alleen als een toets met gebruikers laat zien dat zij beter werkt.
- Hulptechnologie leest bij elk formulierveld het label voor, en de toelichting en foutmelding bij dat veld.
- Verplichte velden en invoerbeperkingen zijn ingesteld zoals het informatiemodel ze vraagt.
- Na een validatiefout blijft alle invoer staan ([102](niet-functioneel.md#102-informeren-bij-een-fout)).
- Interactieve componenten zijn volledig met het toetsenbord te bedienen en worden door hulptechnologie correct voorgelezen ([89](niet-functioneel.md#89-digitale-toegankelijkheid)).
- De interface voldoet aan de automatisch toetsbare WCAG-criteria ([89](niet-functioneel.md#89-digitale-toegankelijkheid)) en blijft bruikbaar bij de schermbreedtes en vergrotingen van [Vormgeving en componenten](ux-vormgeving.md#breedtes-en-schermformaten).
- Knoppen, links en andere interactieve elementen voeren de beschreven handeling uit.
- Status- en foutmeldingen worden getoond en zijn beschikbaar voor hulptechnologie.

#### 88a Uitgangspunten

De gebruikersinterface voldoet aan deze uitgangspunten, die de interactieprincipes van [ISO 9241](../../bronduidingen/richtlijnen/iso-9241-2026-12-14.md) (9241-110) volgen:

- **Gebruiker en taak centraal**: de interface ondersteunt de doelen en werkzaamheden van gebruikers, niet de structuur van het informatiemodel (ISO 9241-110, *suitability for the user's tasks*).
- **Begrijpelijk**: informatie, termen en interacties sluiten aan bij de kennis en context van gebruikers (*self-descriptiveness*).
- **Eenvoudig**: zo weinig complexiteit, informatie, handelingen en cognitieve belasting als de taak toelaat ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **Consistent**: vergelijkbare informatie en interacties worden op dezelfde manier getoond (*conformity with user expectations*, consistency).
- **Voorspelbaar**: gebruikers begrijpen waar ze zijn, wat ze kunnen doen en wat het resultaat van een handeling is (*conformity with user expectations*, *controllability*).
- **Efficiënt**: geen dubbele invoer; bekende gegevens worden hergebruikt en de beheerlast blijft klein (*suitability for the user's tasks*, optimizing effort).
- **Transparant**: herkomst, actualiteit, volledigheid en status van informatie zijn zichtbaar (*user engagement*, trustworthiness).
- **Foutbestendig**: fouten worden waar mogelijk voorkomen, en gebruikers worden geholpen ze te herstellen (*use error robustness*; [PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **Toegankelijk**: de interface is bruikbaar voor mensen met verschillende beperkingen ([89](niet-functioneel.md#89-digitale-toegankelijkheid)).

#### 88b Gebruikers en activiteiten

De interface ondersteunt de gebruikersrollen van [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) en hun werkzaamheden, ingedeeld naar de deelname van hun organisatie:

- **Afnemer** (gemeente, samenwerking): de gebruik-beheerder registreert en actualiseert het applicatieoverzicht; de gebruik-raadpleger raadpleegt en vergelijkt het gebruik van de eigen organisatie en van andere.
- **Aanbieder**: de aanbod-beheerder presenteert, beschrijft en actualiseert het aanbod.
- **VNG**: de functioneel beheerder beheert organisaties, content en configuratie, beoordeelt aanmeldingen en bewaakt de kwaliteit van de gegevens; de VNG-raadpleger raadpleegt.
- **Bezoeker** (zonder account): vindt, begrijpt, vergelijkt en hergebruikt de openbare informatie.

De inrichting sluit aan bij de taken en verantwoordelijkheden van elke rol: informatie en functies staan waar ze voor die taken nodig zijn.

#### 88c Informatie en navigatie

- Gebruikers vinden relevante informatie gemakkelijk, begrijpen haar en raadplegen haar in samenhang.
- De informatie is logisch gegroepeerd, naar herkenbare begrippen en werkzaamheden.
- Zoeken, filteren en sorteren helpen relevante informatie te vinden.
- Een scherm toont de informatie die minimaal nodig is voor de taak; wat daarnaast nuttig is, zoals de beheerder van een standaard in een filter, staat in de aanvullende uitleg ([Formulieren en invoer](ux-formulier-richtlijnen.md#teksten)) of op de detailpagina.
- Overzichten tonen wat nodig is om objecten te herkennen, te kiezen en te vergelijken; detailpagina's tonen een object in samenhang, met zijn relaties met andere objecten.
- Gebruikers herkennen waar ze zijn, en navigeren logisch tussen gerelateerde informatie.
- De catalogus laat zien wie informatie beheert, en hoe actueel en volledig zij is *(afgeleid: de registratiebeheerder en de statussen met datum in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md))*.
- Ontbrekende informatie is herkenbaar, en wordt niet verward met informatie die niet van toepassing is *(afgeleid: "niets bekend" en "weet ik niet" in [Gebruik 41](gebruik.md#41-standaard-en-toelichting-bij-een-koppeling); onvolledige gemigreerde gegevens in [Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren))*.
- De plaat als menu, met klikbare referentiecomponenten, is een wens bij [Referentiearchitectuur 77](referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view).

#### 88d Teksten en terminologie

- Teksten zijn begrijpelijk, beknopt, taakgericht en consistent: gewone taal, actief, neutraal. De gebruiker heet *je* ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), schrijfwijzer).
- Geen jargon, onverklaarde afkortingen of interne termen, zoals rolnamen: voor de functioneel beheerder staat *VNG* ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B019). Termen komen uit [Begrippen](../informatiemodel%20en%20begrippen/begrippen.md) en het GIV-Gemeenten, tenzij een begrijpelijker label nodig is: begrijpelijkheid gaat voor letterlijke overname uit het informatiemodel ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B011, B013).
- Een gegeven heeft overal dezelfde teksten. Een **label** noemt de gevraagde informatie; een **toelichting** helpt het gegeven goed in te vullen of te begrijpen; **aanvullende uitleg** geeft achtergrond die niet nodig is om de taak uit te voeren.
- Een **foutmelding** zegt wat het probleem is en, waar het kan, hoe de gebruiker het herstelt ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)); een **knop** zegt met een concreet werkwoord wat de handeling oplevert.
- Hoe elke soort tekst eruitziet en waar zij staat: [Formulieren en invoer](ux-formulier-richtlijnen.md#teksten); de teksten zelf: [UX-teksten](ux-teksten.md).

#### 88e Formulieren en invoer

- Een formulier is logisch gegroepeerd en vraagt alleen wat nodig is voor de taak, op het moment dat het ertoe doet.
- Wat al bekend is of eerder is ingevoerd, wordt niet opnieuw gevraagd ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), question pages; WCAG 2.2 3.3.7).
- Een invoerveld past bij de soort informatie en de verwachte invoer, en volgt uit type en kardinaliteit in het informatiemodel; verplichte en niet-verplichte invoer zijn duidelijk.
- Bij relaties en waardenlijsten zijn er passende keuzemogelijkheden en zoeken.
- Invoer wordt tijdig gecontroleerd, met begrijpelijke aanwijzingen bij een fout; na een fout blijft de invoer staan ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md); [102](niet-functioneel.md#102-informeren-bij-een-fout)).
- Bij complexe invoer is er passende ondersteuning, zoals stappen en een overzicht vóór het versturen.
- Na een handeling bevestigt de catalogus wat is opgeslagen of verstuurd, en wat er nog moet gebeuren.
- De concrete afspraken: [Formulieren en invoer](ux-formulier-richtlijnen.md).

#### 88f Interactie en feedback

- Interactieve elementen hebben een herkenbare functie en voorspelbaar gedrag (ISO 9241-110, *conformity with user expectations*).
- De catalogus geeft tijdig feedback op handelingen en wijzigingen van status; duurt een handeling lang, dan ziet de gebruiker dat de catalogus bezig is ([102](niet-functioneel.md#102-informeren-bij-een-fout)).
- Fouten, waarschuwingen en informatieve meldingen zijn van elkaar te onderscheiden. Bij een fout zegt de melding wat er gebeurde en wat de gebruiker kan doen ([PvE 102](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De gebruiker kan een handeling annuleren of herstellen waar dat zinvol is (*controllability*, interruption by the user).
- Een ingrijpende of onomkeerbare handeling vraagt om bevestiging, met de gevolgen erbij, zoals bij het niet meer leverbaar maken van een applicatie ([Aanbod 2](aanbod.md#2-software-registreren-en-classificeren)).
- Ingevoerde of opgeslagen gegevens gaan niet onbedoeld verloren; de gebruiker ziet of gegevens nog niet zijn opgeslagen, worden verwerkt of zijn opgeslagen (*use error robustness*).

#### 88g Vormgeving en componenten

- De vormgeving is zakelijk en consistent met de huisstijl van VNG en het NL Design System, met een duidelijke visuele hiërarchie.
- De catalogus gebruikt herkenbare, herbruikbare componenten en interactiepatronen.
- Formulieren en lopende tekst hebben een passende leesbreedte; overzichten en visualisaties benutten de beschikbare ruimte.
- De interface werkt op gangbare schermformaten en bij vergroting.
- Afbeeldingen en visualisaties hebben een functie en ondersteunen de taak.
- NL DS is uitgangspunt, geen voorschrift: een aantoonbaar betere UX-oplossing gaat voor ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md)).
- De concrete afspraken: [Vormgeving en componenten](ux-vormgeving.md).

#### 88h Onderzoek en toetsing

Ontwerpbeslissingen volgen uit de behoeften van gebruikers en worden getoetst met representatieve gebruikers ([ISO 9241](../../bronduidingen/richtlijnen/iso-9241-2026-12-14.md), 9241-210: explicit understanding of users, tasks and environments; users are involved; user-centred evaluation; the process is iterative).

- Belangrijke taken worden getest met gebruikers uit de groepen voor wie ze zijn: afnemers, aanbieders en VNG ([88b](#88b-gebruikers-en-activiteiten)).
- Testbevindingen verbeteren interacties, teksten en de presentatie van informatie, zoals de [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) van Organisatie deden.
- UX wordt niet alleen beoordeeld op naleving van richtlijnen, maar ook op of gebruikers hun doelen bereiken.
- Gebruikerstests worden herhaald bij wezenlijke wijzigingen en na ingebruikname (ISO 9241-210, long-term monitoring).

**Open vragen**

- **Taken en drempel van de gebruikerstest.** Welke taken per groep, en wanneer is "de meesten" gehaald (bijvoorbeeld vier van de vijf)? *Vraag aan de product owner* ([todo](../../todo.md)).
- **Kleuren voor de donkere weergave.** Het [kleurenschema van VNG](../../bronduidingen/richtlijnen/vng-huisstijl-kleuren-2024-06-20.md) heeft geen kleuren voor een donkere achtergrond. Staan ze in de huisstijldocumenten van de leverancier, of stelt VNG ze vast? *Vraag aan VNG* ([todo](../../todo.md)).
- **Wanneer een wizard?** NL DS vraagt eerst gebruikersonderzoek ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), meerdere stappen); kandidaten en criteria staan in [Formulieren en invoer](ux-formulier-richtlijnen.md#enkel-formulier-of-wizard). *Vraag aan de product owner* ([todo](../../todo.md)).
