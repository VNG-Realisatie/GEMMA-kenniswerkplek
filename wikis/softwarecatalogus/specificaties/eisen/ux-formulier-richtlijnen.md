---
id: ux-formulier-richtlijnen
type: specificaties
functiegebied: Gebruikersvriendelijkheid (UX)
pve:
- '88'
bijgewerkt: 2026-12-17
---

# Formulieren en invoer

Deze richtlijnen werken de uitgangspunten van [Gebruikersvriendelijkheid (UX)](ux.md) uit voor formulieren, invoervelden, validatie en teksten. Ze zijn bindend via de acceptatiecriteria van [UX 88](ux.md#88-intuïtief-en-eenvoudig-te-gebruiken): een andere oplossing mag alleen als een toets met gebruikers laat zien dat zij beter werkt ([UX 88h](ux.md#88h-onderzoek-en-toetsing)). Vormgeving, breedtes en componenten staan in [Vormgeving en componenten](ux-vormgeving.md), de teksten per gegeven in [UX-teksten](ux-teksten.md).

Het informatiemodel bepaalt welke gegevens en relaties er zijn, welke waarden zijn toegestaan en welke gegevens verplicht zijn; de interactie bepaalt hoe die gegevens worden gevraagd en getoond. Hoe een afzonderlijk attribuut of een afzonderlijke relatie wordt ingevoerd, als dat afwijkt van deze richtlijnen, staat bij de functionele eis van dat formulier.

Bronnen: [NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), [W3C APG](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md) en de [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) van Organisatie.

## Formulieropbouw

- Eén kolom, in de leesbreedte ([Vormgeving en componenten](ux-vormgeving.md#breedtes-en-schermformaten)).
- Het label staat boven het veld, links, buiten het veld; geen zwevende labels. Een placeholder is nooit het label en bevat geen toelichting ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), labels, placeholders).
- Toelichting en foutmelding staan tussen label en veld, en worden bij het veld voorgelezen ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), descriptions, foutmeldingen).
- De breedte van een veld past bij de verwachte invoer, zoals een CBS-nummer smaller dan een naam ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), text input).
- Samenhangende velden staan bij elkaar.
- Een niet-verplicht veld heeft "(niet verplicht)" in het label; een verplicht veld heeft geen zichtbare markering, maar is wel als verplicht herkenbaar voor hulptechnologie; geen asterisk. Boven het formulier staat dat alle velden verplicht zijn, tenzij er "(niet verplicht)" staat ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), verplichte velden).
- Een veld dat het informatiemodel alleen bij een bepaalde waarde toestaat, zoals het CBS-nummer bij een gemeente, verschijnt pas na die keuze *(afgeleid: Informatiemodel, Organisatie; [Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden))*.

## Teksten

*Eén tekst per gegeven*

- Label, toelichting en aanvullende uitleg staan één keer per attribuut of relatie in de catalogus, zijn overal gelijk en worden beheerd door de functioneel beheerder ([Beheren content en configuratie 23](beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen)). Een andere tekst op één formulier is een vraag aan het informatiemodel.
- De beginstand staat in [UX-teksten](ux-teksten.md), uit het informatiemodel gegenereerd. Het label is de naam uit het informatiemodel, tenzij die voor een gebruiker niet duidelijk is; dan heeft het gegeven een eigen label, ook per richting van een relatie en per soort gebruik. De functioneel beheerder kan elk label vervangen. De aanvullende uitleg zegt de definitie in gewone taal ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B011, B013).
- Informatie staat waar en wanneer de gebruiker haar nodig heeft; geen uitleg over wat op dit scherm niet te kiezen is ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B004, B007).
- Blijkt een term bij toetsing met gebruikers structureel onduidelijk, dan is dat een vraag aan het begrippenkader of het informatiemodel.

*Per soort tekst*

| Soort | Functie | Plaats |
|---|---|---|
| Label | Noemt de gevraagde informatie | Boven het veld |
| Toelichting | Wat nodig is om het veld goed in te vullen | Tussen label en veld |
| Aanvullende uitleg | Achtergrond, zoals een definitie | Achter een knop bij het label |
| Intro | Uitleg voor het hele formulier | Onder de kop |
| Foutmelding | Wat er fout is en hoe het te herstellen | Bij het veld en in de samenvatting boven het formulier |

- **Label**: noemt de gevraagde informatie met een herkenbaar begrip, bij voorkeur de term uit het begrippenkader; kort, zonder dubbele punt ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), labels; [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), text input).
- **Toelichting**: wat nodig is om het veld goed in te vullen (instructie, voorwaarde, voorbeeld); één korte zin zonder link ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), hint text; [NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), descriptions).
- **Aanvullende uitleg** (toggletip): wat niet nodig is om het veld in te vullen, zoals een definitie; kort, achter een herkenbare knop die haar toont en verbergt, met muis, toetsenbord en touch, niet alleen bij hover. Nooit noodzakelijke informatie ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B020; [NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), geen tooltips).
- **Intro**: het doel van het formulier en wat voor het hele formulier geldt, direct onder de kop ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B004).
- **Foutmelding**: noemt het veld of de handeling, zegt wat er fout is en, waar het kan, hoe het te herstellen, zoals "Vul een geldig e-mailadres in, bijvoorbeeld naam@voorbeeld.nl."; nooit alleen "Ongeldige invoer" of "Dit veld is verplicht"; eindigt met een punt ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), foutmeldingen). Plaats en werking: [Validatie en foutmeldingen](#validatie-en-foutmeldingen).
- **Melding bij een handeling die niet kan**, en elke andere feedback: reden en oplossing, zoals "Je bent contactpersoon. Je naam kan daarom niet leeg zijn. Vul je naam in, of vraag de beheerder eerst een andere contactpersoon aan te wijzen."
- **Knop**: een concreet werkwoord dat het resultaat zegt, zoals "Organisatie opslaan", niet "OK" of "Verder" ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), button).

## Invoervelden

Het invoerveld volgt uit type en kardinaliteit in het informatiemodel. Een veld dwingt geen invoerpatroon af, maar zet gangbare invoer om ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), geen invoerpatronen).

*Per type*

| Type | Invoerveld en gedrag |
|---|---|
| Tekst | Eén regel, meer regels of met opmaak, naar wat de definitie toelaat; bij een maximum toont het veld de resterende tekens *(afgeleid: Informatiemodel, Organisatie, Korte en Lange beschrijving)*. |
| URL | Accepteert `vng.nl` tot `https://vng.nl`; haalt spaties weg, vult `https://` aan en toont na het veld de bewaarde URL. Weigert alleen invoer zonder geldige domeinnaam, met een voorbeeld in de foutmelding ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B002, B003). |
| E-mailadres | Spaties aan begin en eind weg; op een telefoon verschijnt een toetsenbord voor e-mailadressen. |
| Telefoonnummer | Cijfers, spaties, `+`, `-` en haakjes toegestaan; op een telefoon verschijnt een numeriek toetsenbord. |
| Bedrag | € voor het veld; komma en punt zijn beide decimaalteken. |
| Ja/nee | Keuzerondjes *Ja* en *Nee* zonder voorkeuze als het gegeven verplicht is, anders één vinkje. Bij het delen van een document of overeenkomst staat de standaardkeuze van die soort aan. |
| Document | Een knop om een bestand te kiezen; de toelichting noemt toegestane bestandssoorten en maximale grootte. Een logo is een PNG-, JPG- of WebP-bestand van maximaal 2 MB, met behoud van transparantie; een ander bestand, ook SVG, weigert de catalogus met een foutmelding die dat noemt (besluit van de product owner, 2026-12-17). |
| Datum | Eén datumveld met een datumkiezer ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), Date Input). |
| Waardenlijst | Alleen de waarden uit de waardenlijst, nooit vrije tekst ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B016); zie *Waardenlijsten*. |
| Relatie met een object | Zoekbare keuzelijst op naam, met bij elke optie wat haar herkenbaar maakt en welke soort object het is. |

*Waardenlijsten*

| Aantal waarden | Eén waarde kiezen | Meer waarden kiezen |
|---|---|---|
| Tot en met 5 | Keuzerondjes | Vinkjes |
| 6 tot en met 15 | Keuzelijst | Vinkjes |
| Meer dan 15 | Zoekbare keuzelijst | Zoekbare keuzelijst, met de gekozen waarden als labels |

De zoekbare keuzelijst zoekt op elk woord; bij meer waarden toont zij de gekozen waarden als labels met elk een knop om ze weg te halen ([W3C APG](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md), Combobox).

*Notatie*

Een gegeven staat overal in dezelfde notatie: in een ingevuld veld, op schermen en in exports. Een veld accepteert daarnaast gangbare andere notaties en zet ze om ([Hergebruik van gegevens](#hergebruik-van-gegevens)) (besluit van de redacteur, 2026-12-14).

| Soort | Notatie |
|---|---|
| Datum | dag-maand-jaar, zoals 14-12-2026 |
| Bedrag | € voor het bedrag, punt voor duizendtallen, komma als decimaalteken, zoals € 1.250,00 |
| Getal | punt voor duizendtallen, komma als decimaalteken |
| URL | de bewaarde URL, met `https://` |
| Ja/nee | *Ja* of *Nee* |

*Kardinaliteit*

| Kardinaliteit | Invoer | Verplicht |
|---|---|---|
| `1` | Eén waarde | Ja |
| `0..1` | Nul of één waarde | Nee |
| `0..*` | Nul of meer waarden | Nee |
| `1..*` | Eén of meer waarden | Ja |

Bij `1..*` zegt de foutmelding dat er minstens één nodig is. Een verplichte keuze heeft geen voorkeuze: de gebruiker kiest zelf.

## Validatie en foutmeldingen

- Invoer wordt bij het invullen gecontroleerd en bij het versturen opnieuw: verplicht, type, formaat, waardenlijst en kardinaliteit volgens het informatiemodel ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een fout staat altijd in tekst, bij het veld. Na versturen met fouten staat boven het formulier een samenvatting met een link naar elk veld, in dezelfde tekst, en de focus gaat naar die samenvatting ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), foutmeldingen; [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), error summary).
- Na een fout blijft alle invoer staan, ook van velden zonder fout ([102](niet-functioneel.md#102-informeren-bij-een-fout)).
- De melding zegt wat de gebruiker moet doen om verder te kunnen: niet "Ongeldige URL", maar "Vul een websiteadres in, bijvoorbeeld https://www.voorbeeld.nl."

## Enkel formulier of wizard

| Patroon | Wanneer | Voorbeelden |
|---|---|---|
| Enkel formulier | Een bestaand object wijzigen, en elk formulier dat geen wizard is. | Contactpersoon wijzigen |
| Wizard | Een omvangrijke taak met samenhangende stappen, alleen als opdelen de gebruiker helpt; wanneer precies, is een open vraag ([UX 88](ux.md#88-intuïtief-en-eenvoudig-te-gebruiken)). | Kandidaten: organisatie aanmelden ([63](organisatie.md#63-zelf-een-organisatie-aanmelden)), applicatie registreren ([2](aanbod.md#2-software-registreren-en-classificeren)), applicaties toevoegen aan het applicatieoverzicht ([35](gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht)) |

Master-detail en tabel staan in [Vormgeving en componenten](ux-vormgeving.md#schermpatronen).

*Wizard*

- Boven het formulier en in de paginatitel staat de stap in tekst, zoals "Stap 2 van 4"; elke stap heeft een herkenbare titel ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), meerdere stappen; [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) 63-A43).
- De laatste stap is een beknopt overzicht per onderdeel, zonder toelichtingen, met per onderdeel een knop om te wijzigen die terugkeert naar het overzicht; alleen daar staat de verstuurknop ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), check answers; [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B009).
- Terug naar een vorige stap kan, ook met de terugknop van de browser, zonder verlies van invoer ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), question pages).
- Na het versturen ziet de gebruiker wat er is ontvangen en wat er nu gebeurt, even beknopt als het overzicht ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B009).

## Hergebruik van gegevens

- Een gegeven wordt in een traject één keer gevraagd; wat de gebruiker al gaf of de catalogus al weet, wordt overgenomen ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), question pages; WCAG 2.2 3.3.7).
- Velden met gegevens van de gebruiker zelf, zoals naam, e-mailadres, telefoonnummer en de website van de eigen organisatie, kan de browser automatisch invullen ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), autocomplete).
- Een veld accepteert de gangbare notaties, zoals een URL zonder protocol en telefoonnummers met spaties of haakjes ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), geen invoerpatronen).
