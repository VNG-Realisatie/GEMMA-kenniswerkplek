---
id: ux
type: specificaties
functiegebied: Gebruikersvriendelijkheid (UX)
pve:
- '88'
bijgewerkt: 2026-12-13
---

# Gebruikersvriendelijkheid (UX)

**Doel: een gebruiker werkt met de catalogus zonder instructie of training.**

PvE 88 uit [Niet-functionele eisen](niet-functioneel.md), voor elk scherm, formulier en elke tekst. WCAG-criteria gelden via [89](niet-functioneel.md#89-digitale-toegankelijkheid).

## Bronnen

[NL Design System](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md) (NL DS), [GOV.UK Design System](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), [W3C APG](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md), [Microsoft](../../bronduidingen/richtlijnen/microsoft-list-details-2026-12-10.md) en de [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) van Organisatie.

## Gebruikersvriendelijk

### 88 Intuïtief en eenvoudig te gebruiken

| Kenmerk | Waarde |
|---|---|
| PvE 88 | "De gebruikersinterface moet intuïtief en eenvoudig te gebruiken zijn, zodat gebruikers zonder uitgebreide training of technische kennis zelfstandig kunnen navigeren en taken uitvoeren. Het ontwerp moet consistent zijn met gangbare UX-principes, met duidelijke visuele feedback en logische workflows, en mag geen onnodige complexiteit bevatten. Voorkomen gebruikersfouten - De Softwarecatalogus valideert de invoer van metadata - Bij fouten worden aanwijzingen gegeven hoe de fout hersteld kan worden" Rol en organisatie: geen. |
| Omschrijving | Gebruikers werken zelfstandig, zonder training; invoer wordt gecontroleerd, met een aanwijzing voor herstel. Uitgewerkt in 88a–88h; 88h is een wens. |
| Informatiemodel | Verplichte gegevens, formaten en waardenlijsten van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md) bepalen de controle van invoer; type en kardinaliteit bepalen het invoerveld ([88c](#88c-invoervelden-uit-het-informatiemodel)). |
| Type | Niet-functioneel — bruikbaarheid; 88h functioneel — navigatie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 88, 89, 102](../../bronduidingen/documenten/pve-bijlage-1-2.md); verder zie [Bronnen](#bronnen) |

**Acceptatiecriteria**

- Gebruikers kunnen zonder uitgebreide training of technische kennis zelfstandig navigeren en taken uitvoeren; het ontwerp volgt gangbare UX-principes, met duidelijke visuele feedback en logische workflows, zonder onnodige complexiteit ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een scherm toont de informatie die minimaal nodig is voor de taak; wat daarnaast nuttig is, zoals de beheerder van een standaard in een filter, staat in de aanvullende uitleg ([88b](#88b-teksten)) of op de detailpagina.
- De catalogus valideert de invoer van metadata en geeft bij fouten aanwijzingen hoe de fout hersteld kan worden ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)): elke invoer wordt bij het invoeren gecontroleerd tegen het informatiemodel (verplicht, formaat, waardenlijst), met de melding bij het veld ([102](niet-functioneel.md#102-informeren-bij-een-fout)).

#### 88a NL Design System als uitgangspunt

- Gangbare UX-principes ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)) zijn de richtlijnen voor formulieren van [NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), in de stand van de momentopname, en de criteria 88b–88h. NL DS is uitgangspunt, geen voorschrift: een betere UX-oplossing gaat voor.
- De criteria op deze pagina worden getoetst in het testrapport van [103](niet-functioneel.md#103-eerst-volledig-testen).

#### 88b Teksten

*Voor alle teksten*

- Begrijpelijk, beknopt, taakgericht en consistent; gewone taal, actief, neutraal. De gebruiker heet *je* ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), schrijfwijzer).
- Geen jargon, onverklaarde afkortingen of interne rolnamen: voor de functioneel beheerder staat *VNG* ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B019). Termen komen uit [Begrippen](../informatiemodel%20en%20begrippen/begrippen.md).
- Informatie staat waar en wanneer de gebruiker haar nodig heeft; geen uitleg over wat op dit scherm niet te kiezen is ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B004, B007).

*Eén tekst per gegeven*

- Label, toelichting en aanvullende uitleg staan één keer per attribuut of relatie in de catalogus, zijn overal gelijk en worden beheerd door de functioneel beheerder ([23](beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen)). Een andere tekst op één formulier is een vraag aan het informatiemodel.
- De beginstand van alle labels, toelichtingen en aanvullende uitleg staat in [UX-teksten](ux-teksten.md), uit het informatiemodel gegenereerd. Het label is de naam uit het informatiemodel, tenzij die voor een gebruiker niet duidelijk is; dan heeft het gegeven een eigen label, ook per richting van een relatie en per soort gebruik. De functioneel beheerder kan elk label vervangen. De aanvullende uitleg zegt de definitie in gewone taal ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B011, B013).

*Per soort tekst*

- **Label**: noemt de gevraagde informatie met een herkenbaar begrip; kort, zonder dubbele punt ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), labels; [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), text input).
- **Toelichting**: wat nodig is om het veld goed in te vullen (instructie, voorwaarde, voorbeeld); één korte zin zonder link, zichtbaar tussen label en veld ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), hint text; [NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), descriptions).
- **Aanvullende uitleg** (toggletip): wat niet nodig is om het veld in te vullen, zoals een definitie; kort, achter een knop die haar toont en verbergt, met muis, toetsenbord en touch, niet alleen bij hover ([88g](#88g-componenten-en-bediening)). Nooit noodzakelijke informatie ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B020).
- **Intro**: uitleg voor het hele formulier staat onder de kop ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B004).
- **Foutmelding**: noemt het veld of de handeling, zegt wat er fout is en, waar het kan, hoe het te herstellen, zoals "Vul een geldig e-mailadres in, bijvoorbeeld naam@voorbeeld.nl."; nooit alleen "Ongeldige invoer" of "Dit veld is verplicht"; eindigt met een punt ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), foutmeldingen). Plaats en werking: [88d](#88d-formulieren).
- **Melding bij een handeling die niet kan**, en elke andere feedback: reden en oplossing, zoals "Je bent contactpersoon. Je naam kan daarom niet leeg zijn. Vul je naam in, of vraag de beheerder eerst een andere contactpersoon aan te wijzen."
- **Knop**: een concreet werkwoord dat het resultaat zegt, zoals "Organisatie opslaan", niet "OK" of "Verder" ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), button).

#### 88c Invoervelden uit het informatiemodel

Het invoerveld volgt uit type en kardinaliteit in het informatiemodel. Een veld dwingt geen invoerpatroon af, maar zet gangbare invoer om ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), geen invoerpatronen).

*Per type*

- **Tekst**: één regel, meer regels of met opmaak, naar wat de definitie toelaat; bij een maximum toont het veld de resterende tekens *(afgeleid: Informatiemodel, Organisatie, Korte en Lange beschrijving)*.
- **URL**: accepteert `vng.nl` tot `https://vng.nl`; haalt spaties weg, vult `https://` aan en toont na het veld de bewaarde URL. Weigert alleen invoer zonder geldige domeinnaam, met een voorbeeld in de foutmelding ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B002, B003). Technisch: `type="text"`, `inputmode="url"`, `autocomplete="url"` bij de website van de eigen organisatie.
- **E-mailadres**: `type="email"`, `autocomplete="email"` bij het eigen adres; spaties aan begin en eind weg.
- **Telefoonnummer**: `type="tel"`, `autocomplete="tel"` bij het eigen nummer; cijfers, spaties, `+`, `-` en haakjes toegestaan.
- **Bedrag**: tekstveld met `inputmode="decimal"` en € voor het veld; komma en punt zijn beide decimaalteken.
- **Ja/nee**: keuzerondjes *Ja* en *Nee* zonder voorkeuze als het gegeven verplicht is, anders één vinkje.
- **Document**: een knop om een bestand te kiezen; de toelichting noemt toegestane bestandssoorten en maximale grootte.
- **Datum**: één datumveld met de datumkiezer van de browser (NL DS *Date Input*).
- **Waardenlijst**: nooit vrije tekst ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B016). Tot 5 waarden: keuzerondjes (één) of vinkjes (meer); 6–15: keuzelijst (één) of vinkjes (meer); meer dan 15: zoekbare keuzelijst (combobox) die op elk woord zoekt en gekozen waarden toont als labels met een knop om ze weg te halen.
- **Relatie met een object**: zoekbare keuzelijst op naam, met bij elke optie wat haar herkenbaar maakt.

*Per kardinaliteit*

- `1` en `1..*` zijn verplicht, `0..1` en `0..*` niet (markering: [88d](#88d-formulieren)). Bij `0..*` en `1..*` kiest de gebruiker meer waarden; bij `1..*` zegt de foutmelding dat er minstens één nodig is.
- Staat het informatiemodel een gegeven alleen bij een bepaalde waarde toe, zoals het CBS-nummer bij een gemeente, dan verschijnt het veld pas na die keuze *(afgeleid: Informatiemodel, Organisatie; [Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden))*.

*Uitzonderingen*

| Attribuut of relatie | Invoer |
|---|---|
| [Is geschikt voor](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-aanbod), [Wordt gebruikt voor](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-gebruik) | Zoekbare keuzelijst op naam en definitie, met de definitie bij elke optie ([Referentiearchitectuur 75](referentiearchitectuur.md#75-uitleg-bij-gemma-concepten)); kiezen op de plaat is een wens ([88h](#88h-plaat-als-menu)). |
| [Bedrijfsfunctie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#referentieconcept) | Zoekbare keuzelijst, als bij referentiecomponenten. |
| [Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik) | In menu's en overzichten met alle soorten heet het *Gebruik*; de titel van een formulier of detailpagina volgt wat het gebruik betreft: *Applicatie in gebruik*, *Afgenomen dienst* of *Koppeling in gebruik* (besluit van de redacteur, 2026-12-13). |
| [Soort dienst en Diensttype](../informatiemodel%20en%20begrippen/giv-gemeenten.md#dienst) | Eén keuzelijst *Soort dienst*, met Hostingdienst, Adviesdienst en de diensttypen: twee vragen die voor een gebruiker gelijk zijn (besluit van de redacteur, 2026-12-13). Hostingdienst of Adviesdienst wordt de specialisatie, met geen diensttype; een diensttype wordt Diensttype van een dienst zonder specialisatie. De API geeft beide gegevens apart, zoals het model ze kent. |
| [Compliancy](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-aanbod), [Implementeert (standaardversie)](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-aanbod) | Zoekbare keuzelijst van standaarden op naam, met per standaard de versies; de gebruiker kiest een versie. |
| [Is deelnemer van, is lid van](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-organisatie) | Zoekbare keuzelijst van organisaties, met de soort bij elke optie; bij deelnemers van een samenwerking alleen gemeenten, bij leden van een community gemeenten, leveranciers en samenwerkingen in één lijst, waaruit de gebruiker er meer kiest ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B008). |

#### 88d Formulieren

- Eén kolom, in de leesbreedte ([88f](#88f-vormgeving-en-schermen)). Het label staat boven het veld, links, buiten het veld; geen zwevende labels; een placeholder is nooit het label en bevat geen toelichting ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), labels, placeholders).
- Toelichting en foutmelding staan tussen label en veld, gekoppeld met `aria-describedby` ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), descriptions, foutmeldingen).
- De breedte van een veld past bij de verwachte invoer, zoals een CBS-nummer smaller dan een naam ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), text input).
- Een niet-verplicht veld heeft "(niet verplicht)" in het label; een verplicht veld geen markering, wel `aria-required="true"`; geen asterisk. Boven het formulier staat dat alle velden verplicht zijn tenzij er "(niet verplicht)" staat ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), verplichte velden).
- Een fout staat altijd in tekst. Na versturen met fouten staat boven het formulier een samenvatting met links naar de velden, in dezelfde tekst, met focus ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), foutmeldingen; [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), error summary).
- Na een fout blijft alle invoer staan, ook van velden zonder fout ([102](niet-functioneel.md#102-informeren-bij-een-fout)).
- Een gegeven wordt in een traject één keer gevraagd; wat de gebruiker al gaf of de catalogus al weet, wordt overgenomen ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), question pages; WCAG 2.2 3.3.7). Velden die de browser kan invullen, hebben het passende `autocomplete` ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), autocomplete).
- Het naamveld van het aanmeldformulier toont tijdens het typen organisaties met een gelijkende naam of website; geen apart zoekveld ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B018; [Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)).

#### 88e Patronen

| Patroon | Wanneer | Voorbeelden |
|---|---|---|
| Wizard | Zie Open vragen. | Kandidaten: organisatie aanmelden ([63](organisatie.md#63-zelf-een-organisatie-aanmelden)), applicatie registreren ([2](aanbod.md#2-software-registreren-en-classificeren)), applicaties toevoegen aan het applicatieoverzicht ([35](gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht)) |
| Enkel formulier | Een bestaand object wijzigen, en elk formulier dat geen wizard is. | Contactpersoon wijzigen |
| Master-detail | Objecten na elkaar bekijken of beheren: lijst en detail, op een breed scherm naast, op een smal scherm na elkaar ([Microsoft](../../bronduidingen/richtlijnen/microsoft-list-details-2026-12-10.md)). | Organisaties, applicaties, gebruik, gebruikersbeheer, aanmeldingen beoordelen ([64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)) |
| Tabel | Objecten vergelijken of exporteren. | Gluren bij de buren ([33](gebruik.md#33-gluren-bij-de-buren)), overzicht van aanbieders ([68](organisatie.md#68-overzicht-van-aanbieders)) |

*Wizard*

- Boven het formulier en in de paginatitel staat de stap in tekst, zoals "Stap 2 van 4" ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), meerdere stappen; [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) 63-A43).
- De laatste stap is een beknopt overzicht per onderdeel, zonder toelichtingen, met per onderdeel een knop om te wijzigen die terugkeert naar het overzicht; alleen daar staat de verstuurknop ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), check answers; [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B009).
- Terug naar een vorige stap, ook met de terugknop van de browser, zonder verlies van invoer ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), question pages).
- Na het versturen ziet de gebruiker wat er is ontvangen en wat er nu gebeurt, even beknopt als het overzicht ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B009).

#### 88f Vormgeving en schermen

- Zakelijk: de huisstijl van VNG via de design tokens van NL DS; geen afbeelding of animatie zonder functie.
- Een lichte en een donkere weergave, die de systeeminstelling volgen; beide voldoen aan het contrast van [89](niet-functioneel.md#89-digitale-toegankelijkheid).
- Twee breedtes ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), two-thirds en full width): de *leesbreedte* voor formulieren en lopende tekst, hoogstens twee derde van de inhoudsbreedte en nooit breder dan 720 pixels; de *volle breedte* voor tabellen, views, de plaat, dashboards en master-detail.
- Een tabel toont wat nodig is om te kiezen; de gebruiker kiest de kolommen. Een te brede tabel scrolt in haar eigen kader, met kopregel en eerste kolom vast *(afgeleid: WCAG 2.2 1.4.10 zondert tabellen uit van reflow)*.
- Ontworpen voor de desktop, volledig bruikbaar vanaf 1280 pixels bij 100% zoom; op 320 pixels bruikbaar zonder horizontaal scrollen, behalve tabellen, views en de plaat (WCAG 2.2 1.4.10); geen apart mobiel ontwerp.
- Het aanklikbare deel van knoppen, keuzerondjes, vinkjes en iconen is minstens 44 bij 44 pixels ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), invoerveld goed aanklikbaar).

#### 88g Componenten en bediening

- De catalogus gebruikt de NL DS-componenten met status Candidate, Community of Hall of Fame, zoals Text Input, Select, Checkbox Group, Form Field Description, Form Field Error Message, Button, Data Summary en Table ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), componenten).
- Ontbreekt zo'n component, dan volgt het het patroon van de [W3C APG](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md): nu de zoekbare keuzelijst (APG *Combobox*) en de aanvullende uitleg (APG *Disclosure*).
- Elk component is volledig met het toetsenbord te bedienen en wordt voorgelezen zoals de APG beschrijft.

#### 88h Plaat als menu

Wens.

- De startpagina toont de GEMMA-applicatiearchitectuur met klikbare referentiecomponenten; een klik toont de geschikte applicaties. Weergave als in [Referentiearchitectuur 77](referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view); beginschermen per rol: [Beheren content en configuratie 26](beheren-content-en-configuratie.md#26-beginschermen-per-rol).
- In een formulier kiest de gebruiker referentiecomponenten ook door ze op die plaat aan te klikken, naast de keuzelijst van [88c](#88c-invoervelden-uit-het-informatiemodel).

**Open vragen**

- **88e: Wanneer een wizard?** NL DS vraagt eerst gebruikersonderzoek ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), meerdere stappen). *Vraag aan de product owner* ([todo](../../todo.md)).
