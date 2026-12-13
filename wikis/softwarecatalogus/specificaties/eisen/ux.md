---
id: ux
type: specificaties
functiegebied: Gebruikersvriendelijkheid (UX)
pve:
- '88'
bijgewerkt: 2026-12-10
---

# Gebruikersvriendelijkheid (UX)

Specificatie van PvE 88 (*Intuïtief en eenvoudig te gebruiken*), een niet-functionele eis uit [Niet-functionele eisen](niet-functioneel.md): wat "gangbare UX-principes" betekent voor de gebruikersinterface van de catalogus, als toetsbare criteria in de onderdelen 88a–88h. Zij gelden voor elk scherm, elk formulier en elke tekst; de eisen per functiegebied verwijzen ernaar. Toegankelijkheid volgt [89](niet-functioneel.md#89-digitale-toegankelijkheid); elk WCAG-criterium op deze pagina geldt via 89. Meldingen bij een fout volgen ook [102](niet-functioneel.md#102-informeren-bij-een-fout); wie de teksten beheert, staat in [Beheren content en configuratie 23](beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen). De termen staan in [Begrippen](../informatiemodel%20en%20begrippen/begrippen.md), de gegevens in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md). Er is geen swimlane: deze eisen beschrijven geen proces.

## Bronnen

Welke bronnen er zijn, welke status ze hebben en hoe een criterium naar een bron verwijst, staat in [Bronnen](../../docs/bronnen.md). Voor dit functiegebied:

De aanleiding is de eerste [acceptatietest van Organisatie](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) (testronde 1, 2026-12-09): de UX-bevindingen zijn getoetst aan de referentiekaders en, waar terecht, hier verwerkt. De referentiekaders zijn het [NL Design System](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md) (NL DS), het [GOV.UK Design System](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md) en de [W3C ARIA Authoring Practices Guide](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md) (APG), met WCAG via [89](niet-functioneel.md#89-digitale-toegankelijkheid); voor het master-detailpatroon de gangbare beschrijving van [Microsoft](../../bronduidingen/richtlijnen/microsoft-list-details-2026-12-10.md). Heuristieken zoals die van Nielsen en de normen van ISO 9241 zijn richting en inspiratie, geen toets: ze hebben geen status voor VNG (besluit van de redacteur, 2026-12-10). De invoervelden volgen het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md).

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [88](#88-intuïtief-en-eenvoudig-te-gebruiken) | Intuïtief en eenvoudig te gebruiken | Gebruikersvriendelijk | Eis | aanvullend | voorgesteld |

Onderdelen van 88:

| Onderdeel | Titel |
|---|---|
| [88a](#88a-toetsing-en-nl-design-system) | Toetsing en NL Design System |
| [88b](#88b-teksten) | Teksten |
| [88c](#88c-invoervelden-uit-het-informatiemodel) | Invoervelden uit het informatiemodel |
| [88d](#88d-formulieren) | Formulieren |
| [88e](#88e-patronen) | Patronen |
| [88f](#88f-vormgeving-en-schermen) | Vormgeving en schermen |
| [88g](#88g-componenten-en-bediening) | Componenten en bediening |
| [88h](#88h-plaat-als-menu) | Plaat als menu |

## Gebruikersvriendelijk

### 88 Intuïtief en eenvoudig te gebruiken

| Kenmerk | Waarde |
|---|---|
| PvE 88 | "De gebruikersinterface moet intuïtief en eenvoudig te gebruiken zijn, zodat gebruikers zonder uitgebreide training of technische kennis zelfstandig kunnen navigeren en taken uitvoeren. Het ontwerp moet consistent zijn met gangbare UX-principes, met duidelijke visuele feedback en logische workflows, en mag geen onnodige complexiteit bevatten. Voorkomen gebruikersfouten - De Softwarecatalogus valideert de invoer van metadata - Bij fouten worden aanwijzingen gegeven hoe de fout hersteld kan worden" Rol en organisatie: geen. |
| Omschrijving | Gebruikers voeren hun taken zelfstandig uit, zonder training; dat wordt aangetoond met een gebruikerstest per groep op de acceptatieomgeving. De catalogus controleert invoer tegen het informatiemodel en meldt een fout bij het veld, met een aanwijzing voor herstel. Wat dat betekent voor teksten, invoervelden, formulieren, patronen, vormgeving en componenten, staat in de onderdelen 88a–88h; die gelden voor elk scherm, elk formulier en elke tekst. Onderdeel 88h is een wens. |
| Informatiemodel | De verplichte gegevens, formaten en waardenlijsten van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md) bepalen de controle van invoer; type en kardinaliteit van elk attribuut en elke relatie bepalen het invoerveld ([88c](#88c-invoervelden-uit-het-informatiemodel)). |
| Type | Niet-functioneel — bruikbaarheid; 88h functioneel — navigatie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md); [NL Design System](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md); [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md); [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md); [W3C APG](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md); [PvE 102](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Microsoft](../../bronduidingen/richtlijnen/microsoft-list-details-2026-12-10.md); [PvE 89](../../bronduidingen/documenten/pve-bijlage-1-2.md); [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) |

**Acceptatiecriteria**

- Gebruikers kunnen zonder uitgebreide training of technische kennis zelfstandig navigeren en taken uitvoeren; het ontwerp volgt gangbare UX-principes, met duidelijke visuele feedback en logische workflows, zonder onnodige complexiteit ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Dat wordt aangetoond met een gebruikerstest op de acceptatieomgeving, met minstens vijf gebruikers per groep (aanbieder, gemeente, bezoeker), die zonder uitleg vooraf de taken van hun rol uitvoeren, zoals zoeken en vergelijken, een applicatie registreren, gebruik registreren en een collega toegang geven. VNG stelt de taken en de drempel vast.
- Een scherm toont de informatie die minimaal nodig is voor de taak, en niet meer; wat daarnaast nuttig is, zoals de beheerder van een standaard in een filter of keuzelijst, staat als aanvullende uitleg ([88b](#88b-teksten)) of op de detailpagina (besluit van de redacteur, 2026-12-12).
- De catalogus valideert de invoer van metadata, en geeft bij fouten aanwijzingen hoe de fout hersteld kan worden ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Elke invoer wordt bij het invoeren gecontroleerd tegen het informatiemodel (verplicht, formaat, waardenlijst); de melding staat bij het veld. Hoe een fout wordt gemeld, staat in [102](niet-functioneel.md#102-informeren-bij-een-fout).

#### 88a Toetsing en NL Design System

De gebruikersinterface volgt het NL Design System. Bij elke oplevering toetst een UX-deskundige van VNG de schermen aan de richtlijnen van NL DS en aan de criteria op deze pagina; een afwijking kan alleen met een besluit. De gebruikerstest van 88 blijft de toets van het geheel.

- Het ontwerp is consistent met gangbare UX-principes ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)); gangbaar betekent hier: de richtlijnen voor formulieren van NL DS, in de stand van de [momentopname](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), en de criteria 88b–88h.
- Bij elke oplevering toetst een UX-deskundige van VNG de nieuwe en gewijzigde schermen aan die richtlijnen en criteria; het resultaat staat per criterium in het testrapport van [103](niet-functioneel.md#103-eerst-volledig-testen).
- Een afwijking van een richtlijn van NL DS kan alleen met een besluit van VNG, dat bij het criterium wordt vastgelegd.
- De gebruikerstest van [88](#88-intuïtief-en-eenvoudig-te-gebruiken) blijft de toets of gebruikers zonder training hun taken uitvoeren.

#### 88b Teksten

Elke tekst in de interface is begrijpelijk, beknopt, taakgericht en consistent, in gewone taal, en spreekt de gebruiker aan met *je*. Een gegeven heeft overal dezelfde teksten: label, toelichting en aanvullende uitleg horen bij het attribuut uit het informatiemodel, niet bij het formulier. Per soort tekst (label, toelichting, aanvullende uitleg, intro, foutmelding, knop) staat vast wat erin hoort en waar het staat.

*Voor alle teksten*

- Teksten zijn begrijpelijk, beknopt, eenduidig, taakgericht en consistent; in gewone Nederlandse taal, actief geformuleerd, met concrete werkwoorden; neutraal en respectvol, zonder verwijten.
- De interface spreekt de gebruiker overal aan met *je* ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), schrijfwijzer).
- Geen jargon, onverklaarde afkortingen of interne rolnamen: waar de functioneel beheerder iets doet, noemt de interface *VNG*, zoals "Beoordeling door VNG" ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B019). Een term die nodig is, komt uit [Begrippen](../informatiemodel%20en%20begrippen/begrippen.md) en is in alle schermen en meldingen dezelfde.
- Informatie staat op het moment en de plaats waar de gebruiker haar nodig heeft; uitleg over iets wat de gebruiker op dit scherm niet kan kiezen, staat er niet ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B004, B007).

*Eén tekst per gegeven*

- Label, toelichting en aanvullende uitleg van een attribuut of relatie uit het informatiemodel zijn op elk formulier en elk scherm gelijk.
- Het label is standaard de naam uit het informatiemodel; de functioneel beheerder kan het per attribuut vervangen door een gebruikerstekst, die dan ook overal geldt.
- De aanvullende uitleg is een gebruikerstekst die de definitie uit het informatiemodel volgt, in gewone taal; de definitie in het informatiemodel blijft vakinhoudelijk ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B011, B013).
- Label, toelichting en aanvullende uitleg staan één keer per attribuut in de catalogus en de functioneel beheerder beheert ze ([23](beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen)).
- Vraagt een formulier voor hetzelfde attribuut een andere tekst, dan is dat geen afwijkende tekst maar een vraag aan het informatiemodel, bijvoorbeeld of het attribuut twee betekenissen heeft.

*Per soort tekst*

- **Label**: noemt duidelijk welke informatie wordt gevraagd, met een herkenbaar begrip; kort, zonder dubbele punt ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), labels; [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), text input).
- **Toelichting** (description): wat nodig is om het veld goed in te vullen, zoals een instructie, een voorwaarde of een voorbeeld. Eén korte zin, zonder link ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), hint text). Zij staat zichtbaar tussen label en veld ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), descriptions).
- **Aanvullende uitleg** (toggletip): alleen uitleg die niet nodig is om het veld in te vullen, zoals de definitie van een soort organisatie of waarom een rechtsvorm geen soort organisatie is. Kort; achter een knop die de uitleg op de pagina toont en weer verbergt, te bedienen met muis, toetsenbord en touch ([88g](#88g-componenten-en-bediening)). Een tooltip die alleen bij hover verschijnt, is er niet. Noodzakelijke informatie staat nooit alleen in aanvullende uitleg ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B020).
- **Intro**: uitleg die voor het hele formulier geldt, staat boven het formulier, onder de kop, zoals "Gemeenten en samenwerkingen voert VNG op. Staat jouw gemeente of samenwerking er niet in, mail dan naar softwarecatalogus@vng.nl." ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B004; [NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), descriptions).
- **Foutmelding**: noemt het veld of de handeling, zegt in begrijpelijke taal wat er fout is en, waar het kan, hoe de gebruiker het herstelt, zoals "Vul een geldig e-mailadres in, bijvoorbeeld naam@voorbeeld.nl." Nooit een algemene melding zoals "Ongeldige invoer" of "Dit veld is verplicht" zonder uitleg; eindigt met een punt ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), foutmeldingen). Waar zij staat en hoe zij werkt: [88d](#88d-formulieren).
- **Melding bij een handeling die niet kan**: zegt, net als een foutmelding, de reden en de oplossing, zoals "Je bent contactpersoon van deze organisatie. Je naam kan daarom niet leeg zijn. Vul je voornaam en achternaam in, of vraag de beheerder eerst een andere contactpersoon aan te wijzen." Dat geldt voor elke feedback van de catalogus (besluit van de redacteur, 2026-12-12).
- **Knop**: een concreet werkwoord dat het resultaat zegt, zoals "Organisatie opslaan" of "Aanmelding versturen", niet "OK" of "Verder" ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), button).

#### 88c Invoervelden uit het informatiemodel

Het soort invoerveld volgt uit het type en de kardinaliteit van het attribuut of de relatie in het informatiemodel, met vaste drempels voor het kiezen uit een lijst. Een veld dwingt geen invoerpatroon af, maar zet gangbare invoer om; een URL zonder `https://` wordt aangevuld. Een paar attributen en relaties hebben een eigen invoer, vooral het kiezen uit grote verzamelingen zoals referentiecomponenten en standaarden.

*Per type*

- **Tekst**: een tekstveld van één regel voor een naam of een kort gegeven; een tekstvak van meer regels als de definitie meer dan één zin toelaat, zoals een beschrijving; een tekstvak met opmaak als de definitie opmaak toelaat, zoals de lange beschrijving van een organisatie. Heeft het gegeven een maximum, zoals 300 tekens, dan toont het veld hoeveel tekens er nog over zijn *(afgeleid: Informatiemodel, Organisatie, Korte beschrijving en Lange beschrijving)*.
- **URL**: het veld accepteert `vng.nl`, `www.vng.nl`, `http://vng.nl` en `https://vng.nl`. Het haalt spaties aan begin en eind weg, zet er `https://` voor als het schema ontbreekt, en toont na het verlaten van het veld de URL zoals die wordt bewaard. Het weigert alleen invoer die geen geldige domeinnaam bevat, met een foutmelding met een voorbeeld ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B002, B003; [NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), geen invoerpatronen). Technisch: `type="text"` met `inputmode="url"`, en `autocomplete="url"` bij de website van de eigen organisatie.
- **E-mailadres**: `type="email"`, met `autocomplete="email"` bij het eigen e-mailadres; spaties aan begin en eind worden weggehaald.
- **Telefoonnummer**: `type="tel"`, met `autocomplete="tel"` bij het eigen nummer; geen invoerpatroon: cijfers, spaties, `+`, `-` en haakjes zijn toegestaan ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), geen invoerpatronen).
- **Bedrag**: een tekstveld met `inputmode="decimal"` en het teken € voor het veld; komma en punt worden beide als decimaalteken geaccepteerd.
- **Ja/nee**: twee keuzerondjes *Ja* en *Nee*, zonder voorkeuze als het gegeven verplicht is; een enkel vinkje als het gegeven niet verplicht is.
- **Document**: een knop om een bestand te kiezen; de toelichting noemt de toegestane bestandssoorten en de maximale grootte.
- **Datum**: één datumveld met de datumkiezer van de browser (NL DS *Date Input*, Community) ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), componenten; besluit van de redacteur, 2026-12-10).
- **Waardenlijst**: nooit een vrij tekstveld ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B016). Tot en met 5 waarden: keuzerondjes (één waarde) of vinkjes (meer waarden). Van 6 tot en met 15 waarden: een keuzelijst (één waarde) of vinkjes (meer waarden). Meer dan 15 waarden: een zoekbare keuzelijst (combobox) die op elk woord van de waarde zoekt en de gekozen waarden toont als labels met een knop om ze weg te halen.
- **Relatie met een object in de catalogus** (een organisatie, software, een GEMMA-concept): een zoekbare keuzelijst (combobox) die zoekt op naam, met bij elke optie wat nodig is om haar te herkennen, zoals de soort organisatie of de definitie van het concept.

*Per kardinaliteit*

- `1` en `1..*`: verplicht; het label krijgt geen markering. `0..1` en `0..*`: niet verplicht; het label eindigt op "(niet verplicht)" ([88d](#88d-formulieren)).
- `0..*` en `1..*`: de gebruiker kiest of vult meer waarden in; bij `1..*` zegt de foutmelding dat er minstens één nodig is.
- Een regel in het informatiemodel die een gegeven alleen bij een bepaalde waarde toestaat, zoals het CBS-nummer van een gemeente, laat het veld alleen verschijnen na die keuze *(afgeleid: Informatiemodel, Organisatie; [Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden), aanvullende vragen)*.

*Uitzonderingen per attribuut of relatie*

| Attribuut of relatie (informatiemodel) | Invoer |
|---|---|
| [Is geschikt voor](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-aanbod), [Wordt gebruikt voor](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-gebruik) (referentiecomponenten en andere referentieconcepten) | Een zoekbare keuzelijst die zoekt op naam en definitie, met de definitie bij elke optie ([Referentiearchitectuur 75](referentiearchitectuur.md#75-uitleg-bij-gemma-concepten)); daarnaast een boom per GEMMA-domein, waarin de gebruiker dezelfde keuze maakt. Kiezen op de plaat is een wens ([88h](#88h-plaat-als-menu)). |
| [Bedrijfsfunctie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentieconcept) | Een zoekbare keuzelijst of een boom volgens de hiërarchie onder de GEMMA-domeinen. |
| [Compliancy](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-aanbod), [Implementeert (standaardversie)](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-aanbod) | Een zoekbare keuzelijst van standaarden die zoekt op naam, met per standaard de versies; de gebruiker kiest een versie. |
| [Is deelnemer van, is lid van](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-organisatie) | Een zoekbare keuzelijst van de organisaties in de catalogus, met de soort organisatie bij elke optie; bij de deelnemers van een samenwerking alleen gemeenten ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B008). |

#### 88d Formulieren

Een formulier heeft één kolom, met het label boven het veld en de toelichting ertussen. De velden die niet verplicht zijn, staan als "(niet verplicht)" gemarkeerd; een asterisk wordt niet gebruikt. Een fout staat bij het veld en in een samenvatting boven het formulier; de invoer blijft bewaard. Een gegeven wordt in een traject maar één keer gevraagd.

*Opbouw*

- Een formulier heeft één kolom. Het label staat boven het veld, links uitgelijnd, buiten het veld; geen zwevende labels ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), labels).
- Een placeholder is nooit het label en bevat geen toelichting ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), placeholders).
- De toelichting staat tussen label en veld en is aan het veld gekoppeld met `aria-describedby` ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), descriptions).
- Een formulier staat in de leesbreedte ([88f](#88f-vormgeving-en-schermen)).
- De breedte van een veld past bij de verwachte lengte van de invoer, zoals een CBS-nummer smaller dan een naam ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), text input).

*Verplicht en niet verplicht*

- Een veld dat niet verplicht is, heeft "(niet verplicht)" in het label; een verplicht veld heeft geen markering en wel `aria-required="true"`. Een asterisk wordt niet gebruikt ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), verplichte velden; besluit van de redacteur, 2026-12-10).
- Boven het formulier staat dat alle velden verplicht zijn, tenzij er "(niet verplicht)" staat.

*Fouten*

- De catalogus controleert de invoer tegen het informatiemodel (de criteria van 88 hierboven); de tekst van de melding volgt [88b](#88b-teksten).
- Een foutmelding staat bij het veld, tussen label en veld, en is aan het veld gekoppeld met `aria-describedby` ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), foutmeldingen).
- Een fout is altijd in tekst te zien, niet alleen aan een kleur of een icoon ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), foutmeldingen).
- Na het versturen met fouten staat boven het formulier een samenvatting met elke fout als link naar het veld; de focus gaat naar de samenvatting; de tekst is dezelfde als bij het veld ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), foutmeldingen; [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), error summary).
- Na een fout blijft alle invoer staan, ook die van de velden zonder fout ([102](niet-functioneel.md#102-informeren-bij-een-fout); [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), error message).

*Een gegeven één keer*

- Een gegeven wordt in een traject maar één keer gevraagd; wat de gebruiker al gaf of wat de catalogus al weet, wordt overgenomen ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), question pages; WCAG 2.2 3.3.7 via [89](niet-functioneel.md#89-digitale-toegankelijkheid)).
- Op het aanmeldformulier is er één veld voor de naam van de organisatie, dat tijdens het typen de bestaande organisaties met een gelijkende naam of website toont; er is geen apart zoekveld ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B018; [Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)).
- Velden die de browser kan invullen, hebben het passende `autocomplete`-attribuut ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), autocomplete).

#### 88e Patronen

Vier patronen bepalen de opbouw van de schermen: een wizard (een formulier in stappen), een enkel formulier, master-detail (lijst en detail naast elkaar) en een tabel. Per patroon staat vast wanneer het wordt gebruikt en hoe het werkt; welke formulieren een wizard worden, is nog een vraag aan de product owner.

*Wanneer welk patroon*

| Patroon | Wanneer | Voorbeelden |
|---|---|---|
| Wizard | Zie Open vragen. | Kandidaten: organisatie aanmelden ([63](organisatie.md#63-zelf-een-organisatie-aanmelden)), applicatie registreren ([2](aanbod.md#2-software-registreren-en-classificeren)), applicaties toevoegen aan het applicatieoverzicht ([35](gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht)) |
| Enkel formulier | Een bestaand object wijzigen, en elk formulier dat geen wizard is. | Contactpersoon wijzigen |
| Master-detail | Een overzicht waarin de gebruiker objecten na elkaar bekijkt of beheert. | Organisaties, applicaties, gebruik, gebruikersbeheer, aanmeldingen beoordelen ([64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)) |
| Tabel | Objecten naast elkaar vergelijken of exporteren. | Gluren bij de buren ([33](gebruik.md#33-gluren-bij-de-buren)), overzicht van aanbieders ([68](organisatie.md#68-overzicht-van-aanbieders)) |

*Wizard*

- Boven het formulier en in de paginatitel staat in tekst in welke stap de gebruiker is, zoals "Stap 2 van 4" ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), meerdere stappen; [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) 63-A43).
- De laatste stap is een beknopt overzicht van de ingevulde gegevens per onderdeel, zonder toelichtingen, met bij elk onderdeel een knop om het te wijzigen; na het wijzigen keert de gebruiker terug naar het overzicht ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), samenvatting; [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), check answers; [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B009).
- Alleen in de laatste stap staat de knop die verstuurt, met een tekst die zegt wat er gebeurt ([88b](#88b-teksten)).
- De gebruiker gaat terug naar een vorige stap, ook met de terugknop van de browser, zonder dat invoer verloren gaat ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), question pages).

*Bevestiging*

- Na het versturen ziet de gebruiker wat er is ontvangen en wat er nu gebeurt; een overzicht van wat hij instuurde, is even beknopt als het overzicht van de wizard ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B009).

*Master-detail*

- Master-detail volgt de gangbare praktijk: een lijst en een detail van het gekozen object; op een breed scherm naast elkaar, op een smal scherm na elkaar ([Microsoft](../../bronduidingen/richtlijnen/microsoft-list-details-2026-12-10.md)). Deze pagina schrijft geen verdere details voor (besluit van de redacteur, 2026-12-10).

#### 88f Vormgeving en schermen

De catalogus is zakelijk vormgegeven in de huisstijl van VNG, via de design tokens van NL DS, in een lichte en een donkere weergave die de systeeminstelling volgen. Formulieren en tekst staan in een leesbreedte, tabellen en views in de volle breedte. Zij is ontworpen voor de desktop; op een smal scherm, zoals een telefoon, blijft alles bruikbaar zonder horizontaal te scrollen, zoals WCAG eist.

*Huisstijl*

- De vormgeving is zakelijk: de huisstijl van VNG, toegepast via de design tokens van NL DS; geen afbeelding of animatie zonder functie.
- De kleuren voldoen aan het contrast van [89](niet-functioneel.md#89-digitale-toegankelijkheid).

*Breedte van de inhoud*

- Er zijn twee breedtes voor de inhoud van een pagina (besluit van de redacteur, 2026-12-10, naar de lay-outs *two-thirds* en *full width* van [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md)):
  - de *leesbreedte*, voor formulieren en lopende tekst: hoogstens twee derde van de inhoudsbreedte en nooit breder dan 720 pixels;
  - de *volle breedte*, voor tabellen, views, de plaat, dashboards en master-detail: de hele inhoudsbreedte van het venster.
- Een overzicht of tabel blijft compact: het toont per object de informatie die nodig is om te kiezen, en de gebruiker kiest welke kolommen zichtbaar zijn; de volledige informatie staat in de uitleg of op de detailpagina (besluit van de redacteur, 2026-12-12; [88](#88-intuïtief-en-eenvoudig-te-gebruiken)).
- Is een tabel breder dan het venster, dan scrolt alleen de tabel horizontaal, binnen haar eigen kader; de kopregel en de eerste kolom blijven zichtbaar *(afgeleid: WCAG 2.2 1.4.10 via [89](niet-functioneel.md#89-digitale-toegankelijkheid) zondert tabellen uit van reflow)*.

*Licht en donker*

- Er is een lichte en een donkere weergave; de catalogus volgt de instelling van het systeem van de gebruiker.
- Beide weergaven voldoen aan het contrast van [89](niet-functioneel.md#89-digitale-toegankelijkheid).

*Desktop en mobiel*

- De catalogus is primair ontworpen voor de desktop: alle functies zijn volledig bruikbaar vanaf een venster van 1280 pixels breed bij een zoom van 100% (besluit van de redacteur, 2026-12-10).
- Op een venster van 320 pixels breed is alle inhoud te lezen en te gebruiken zonder horizontaal te scrollen; uitgezonderd is inhoud die een tweedimensionale opbouw nodig heeft, zoals een tabel, een view of de plaat (WCAG 2.2 1.4.10 via [89](niet-functioneel.md#89-digitale-toegankelijkheid)). Verder is er geen ontwerp speciaal voor mobiel.
- Het aanklikbare deel van een knop, keuzerondje, vinkje of icoon is minstens 44 bij 44 pixels ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), invoerveld goed aanklikbaar).

#### 88g Componenten en bediening

De catalogus bouwt met de componenten van NL DS die bruikbaar zijn (status Candidate, Community of Hall of Fame). Waar NL DS nog geen bruikbaar component heeft, zoals de zoekbare keuzelijst, de aanvullende uitleg en de boom, volgt het component het patroon van de W3C APG. Elk component is volledig met het toetsenbord te bedienen.

- Heeft NL DS een component met status Candidate, Community of Hall of Fame, dan gebruikt de catalogus dat, zoals Text Input, Select, Checkbox Group, Form Field Description, Form Field Error Message, Button, Data Summary en Table ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), componenten).
- Heeft NL DS geen bruikbaar component, dan volgt het component het patroon van de APG ([W3C APG](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md)). Nu zijn dat: de zoekbare keuzelijst (APG *Combobox*; NL DS *Select Combobox* is Help Wanted), de aanvullende uitleg (APG *Disclosure*; NL DS *Toggletip* is Help Wanted) en de boom (APG *Tree View*; niet in NL DS).
- Elk van die componenten is volledig met het toetsenbord te bedienen en wordt door een schermlezer voorgelezen zoals de APG beschrijft.
- Krijgt NL DS zo'n component met status Candidate, dan stapt de catalogus erop over bij de eerstvolgende wijziging van dat scherm *(afgeleid: 88a, NL DS als basis)*.

#### 88h Plaat als menu

Op de startpagina staat een klikbare plaat van de GEMMA-applicatiearchitectuur als ingang: wie op een referentiecomponent klikt, ziet de applicaties die ervoor geschikt zijn. Ook referentiecomponenten kiezen op de plaat, in een formulier, hoort erbij. Dit onderdeel is een wens.

- De startpagina toont een plaat van de GEMMA-applicatiearchitectuur waarin elke referentiecomponent klikbaar is; een klik toont de applicaties die geschikt zijn voor die referentiecomponent. De plaat wordt getoond zoals in [Referentiearchitectuur 77](referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view); de beginschermen per rol staan in [Beheren content en configuratie 26](beheren-content-en-configuratie.md#26-beginschermen-per-rol).
- In een formulier kan de gebruiker referentiecomponenten kiezen door ze aan te klikken op dezelfde plaat, naast de keuzelijst en de boom van [88c](#88c-invoervelden-uit-het-informatiemodel).

**Conflicten**

- **88b: Aanvullende uitleg achter een knop.** NL DS raadt tooltips af, omdat ze een extra klik vragen en niet door iedereen worden begrepen; veel tekst hoort boven het formulier ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), descriptions, lengte). De testbevinding ORG-B020 vraagt de uitleg juist achter een icoon. Besluit: aanvullende uitleg mag achter een knop, noodzakelijke informatie nooit (besluit van de redacteur, 2026-12-10).

**Open vragen**

- **88e: Wanneer een wizard.** Welke formulieren worden een wizard, en vanaf welk criterium: een keuze die bepaalt wat er verder gevraagd wordt, meer objecten in één handeling, of een aantal velden? NL DS vraagt eerst gebruikersonderzoek ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), meerdere stappen). *Vraag aan de product owner* ([todo](../../todo.md)).
