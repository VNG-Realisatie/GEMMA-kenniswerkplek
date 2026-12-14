---
id: nl-design-system-2026-12-10
type: bronduiding
document: NL Design System — richtlijnen formulieren, schrijfwijzer en componentenoverzicht
versie: '2026-12-10'
status: referentie
pve:
- '88'
raakt_ook:
- '23'
- '89'
- '102'
functionaliteitgroep: Gebruikersvriendelijk
bijgewerkt: 2026-12-10
---

# NL Design System, 2026-12-10

Bron: [momentopname](../../bronnen/richtlijnen/nl-design-system-2026-12-10/) · [manifest](../../bronnen/richtlijnen/nl-design-system-2026-12-10/manifest.json) · [nldesignsystem.nl](https://nldesignsystem.nl/richtlijnen/formulieren/)

## Kern

NL Design System (NL DS) is het referentiekader van de overheid voor de vormgeving en de interactie van websites en webapplicaties. De richtlijnen voor formulieren maken *gangbare UX-principes* uit PvE 88 concreet en toetsbaar: waar een label, toelichting en foutmelding staan, hoe verplichte velden worden gemarkeerd, hoe een formulier in stappen werkt en waarom invoer niet in een vast patroon wordt gedwongen. Het componentenoverzicht zegt welke bouwstenen er zijn en hoe rijp ze zijn. De catalogus bouwt op NL DS ([UX 88g](../../specificaties/eisen/ux.md#88g-vormgeving-en-componenten)).

## Inhoud

Vindplaats: het bestand in de momentopname, naar het pad op nldesignsystem.nl.

- **Verplichte velden** (`richtlijnen_formulieren_voorkom-fouten_verplichte-velden.md`): markeer de velden die *niet* verplicht zijn, met "(niet verplicht)" in het label, op basis van gebruikersonderzoek; "optioneel" is te moeilijk voor laaggeletterden. Een asterisk heeft niet de voorkeur, omdat het een extra denkstap vraagt. De uitleg over de markering staat boven het formulier; verplichte velden krijgen `aria-required="true"`. *Aanvullend* op 88; *gewijzigd* ten opzichte van [Organisatie 63](../../specificaties/eisen/organisatie.md#63-zelf-een-organisatie-aanmelden) ("als verplicht gemarkeerd").
- **Labels** (`labels_plaatsing.md`, `labels_duidelijke-tekst.md`): het label staat boven het veld, links uitgelijnd, consequent, buiten het veld; geen floating labels. Een label is duidelijk en beschrijvend; jargon of een afkorting krijgt uitleg in de description. *Aanvullend*.
- **Placeholders** (`placeholders_niet-als-label.md`): een placeholder is nooit het label; hoogstens een korte hint. *Aanvullend*.
- **Descriptions (toelichting bij een veld)** (`descriptions_plaatsing.md`, `descriptions_inhoud.md`, `descriptions_lengte.md`): op een consistente plek tussen label en veld, gekoppeld met `aria-describedby`, alleen platte tekst. Informatie voor het hele formulier staat boven het formulier. Veel tekst hoort boven het formulier of op een introductiepagina. "Gebruik liever geen tooltips": dat vraagt een extra klik en wordt niet door iedereen begrepen; essentiële informatie wordt nooit in een tooltip verborgen. *Aanvullend*.
- **Foutmeldingen** (`foutmeldingen_duidelijk.md`, `_beschrijven.md`, `_plaatsing.md`, `_samenvatting.md`): beschrijvend en op maat, niet "Ongeldige invoer" of "Dit veld is verplicht"; nooit de gebruiker de schuld; altijd in tekst, nooit alleen kleur of icoon; tussen label en veld, gekoppeld met `aria-describedby`; daarnaast een samenvatting boven het formulier, met per fout een link naar het veld, waarop de focus komt. *Aanvullend* op 102.
- **Voorkom fouten** (`voorkom-fouten_geen-invoerpatronen.md`, `_geldige-waardes.md`, `_autocomplete.md`): dwing geen vast invoerpatroon af; leg in de description uit hoe een veld in te vullen is als het precies moet; gebruik `autocomplete` als WCAG er een waarde voor kent. *Aanvullend*; dit draagt de normalisatie van een URL ([UX, Formulieren en invoer](../../specificaties/eisen/ux-formulier-richtlijnen.md#invoervelden)).
- **Meerdere stappen** (`meerdere-stappen.md`, `_voortgang-tonen.md`, `_samenvatting.md`): doe gebruikersonderzoek voordat je een formulier opknipt; toon "Stap 2 van 6" in de paginatitel en boven het formulier, als tekst; maak de laatste stap een opsomming van de ingevulde gegevens met de mogelijkheid ze te wijzigen; maak duidelijk wanneer het formulier wordt verzonden. *Aanvullend*.
- **Aanklikbaar** (`visueel-ontwerp_invoerveld-goed-aanklikbaar.md`): het aanklikbare deel van keuzerondjes, vinkjes en iconen is minstens 24 bij 24 pixels; NL DS raadt 44 bij 44 pixels aan. *Aanvullend*.
- **Schrijfwijzer** (`project_schrijfwijzer.md`): eerst de essentie, vraag om actie, wees precies, duidelijke taal, geen onnodige bijzinnen en haakjes, "Gebruik 'je' in plaats van 'u'", vriendelijk en niet belerend.
- **Componenten** (`componenten.md`): statussen Help Wanted, Community, Candidate en Hall of Fame. Relevant: Form Field Description, Form Field Error Message en Button zijn Candidate; Text Input, Select, Checkbox Group, Data Summary, Table, Accordion, Drawer en Date Input zijn Community; Select Combobox, Toggletip, Form Field Label Suffix, Form Navigation, Progress List en Radio Group zijn Help Wanted; een boom (tree view) bestaat niet.

## Inzichten

- De richtlijnen zijn concreet genoeg om per scherm te toetsen; ze vervangen algemene heuristieken als toetskader *(afgeleid: 88 vraagt gangbare UX-principes; besluit van de redacteur, 2026-12-10)*.
- NL DS kent geen master-detailpatroon en geen patroonbibliotheek; voor patronen is een ander kader nodig ([Microsoft lijst/details](microsoft-list-details-2026-12-10.md)).
- Wat NL DS nog niet als component heeft (combobox, toggletip, boom), wordt gebouwd volgens de [W3C APG](w3c-wai-apg-2026-12-10.md) *(afgeleid)*.

## Conflicten

- **Tooltip of toggletip.** NL DS raadt tooltips af, ook voor aanvullende informatie; de testbevinding ORG-B020 vraagt de toelichting achter een icoon ([testbevindingen](../testbevindingen/organisatie-testronde-1-2026-12-09.md)). Gevolg: lange uitleg gaat naar de intro boven het formulier; alleen aanvullende uitleg die niet nodig is om in te vullen, mag achter een uitklapbare toelichting. Zie [UX, Formulieren en invoer](../../specificaties/eisen/ux-formulier-richtlijnen.md#teksten).
- **Asterisk.** Een wens van de redacteur; NL DS raadt het af. Besloten: "(niet verplicht)" (besluit van de redacteur, 2026-12-10).

## Ontbrekend en verbeteringen

- De richtlijnen zijn in beta; een nieuwe stand kan afwijken. Voorstel: bij de vaststelling van de specificaties een nieuwe momentopname.
- NL DS geeft geen maximale breedte van een formulier; GOV.UK wel per veld ([GOV.UK](govuk-design-system-2026-12-10.md)).

## Verantwoording

Status *referentie*: vastgesteld kader van de overheid (besluit van de redacteur, 2026-12-10). De schrijfwijzer is geschreven voor de communicatie van het project NL DS zelf; de catalogus neemt de aanspreekvorm en de stijlregels over als besluit, niet omdat de schrijfwijzer ze voor producten voorschrijft. Niet overgenomen: de codevoorbeelden en de verwijzingen naar artikelen van derden.
