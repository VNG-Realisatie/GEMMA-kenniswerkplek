---
id: ux-vormgeving
type: specificaties
functiegebied: Gebruikersvriendelijkheid (UX)
pve:
- '88'
bijgewerkt: 2026-12-15
---

# Vormgeving en componenten

Deze richtlijnen werken [UX 88c](ux.md#88c-informatie-en-navigatie), [88f](ux.md#88f-interactie-en-feedback) en [88g](ux.md#88g-vormgeving-en-componenten) uit: huisstijl, weergave, breedtes, navigatie, schermpatronen, meldingen en componenten. Ze zijn bindend via de acceptatiecriteria van [UX 88](ux.md#88-intuïtief-en-eenvoudig-te-gebruiken): een andere oplossing mag alleen als een toets met gebruikers laat zien dat zij beter werkt. Ze leggen vast wat de gebruiker ziet en kan, niet hoe de leverancier het bouwt; contrast en andere WCAG-eisen staan in [89 Digitale toegankelijkheid](niet-functioneel.md#89-digitale-toegankelijkheid). Formulieren staan in [Formulieren en invoer](ux-formulier-richtlijnen.md).

Bronnen: [NL DS, aanvulling](../../bronduidingen/richtlijnen/nl-design-system-2026-12-14.md), [GOV.UK, aanvulling](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-14.md), [ISO 9241](../../bronduidingen/richtlijnen/iso-9241-2026-12-14.md), [VNG huisstijl](../../bronduidingen/richtlijnen/vng-huisstijl-kleuren-2024-06-20.md), [NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), [W3C APG](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md) en [Microsoft](../../bronduidingen/richtlijnen/microsoft-list-details-2026-12-10.md).

## Huisstijl en weergave

- Zakelijk: de huisstijl van VNG; geen afbeelding of animatie zonder functie. De leverancier beschikt over de huisstijldocumenten van VNG; het kleurenschema, met per kleur de tekst die erop leesbaar is, is de referentie in deze specificatie ([VNG huisstijl](../../bronduidingen/richtlijnen/vng-huisstijl-kleuren-2024-06-20.md)).
- Een lichte en een donkere weergave, die de systeeminstelling volgen; beide voldoen aan het contrast van [89](niet-functioneel.md#89-digitale-toegankelijkheid).

## Breedtes en schermformaten

- Twee breedtes ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), two-thirds en full width): de *leesbreedte* voor formulieren en lopende tekst, hoogstens twee derde van de inhoudsbreedte en nooit breder dan 720 pixels; de *volle breedte* voor tabellen, views, de plaat, dashboards en master-detail.
- Ontworpen voor de desktop, volledig bruikbaar vanaf 1280 pixels bij 100% zoom; op 320 pixels bruikbaar zonder horizontaal scrollen, behalve tabellen, views en de plaat (WCAG 2.2 1.4.10); geen apart mobiel ontwerp.
- De interface werkt in de actuele versies van Edge, Chrome en Firefox, de browsers die bezoekers het meest gebruiken ([#68](../../bronduidingen/issues/68.md) r19; [#160](../../bronduidingen/issues/160.md) r7). Dat vroegen de bronnen voor de views ([Referentiearchitectuur 77](referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view)); omdat een gebruiker de views in de catalogus bekijkt, geldt het voor de hele interface (besluit van de redacteur, 2026-12-14).
- Het aanklikbare deel van knoppen, keuzerondjes, vinkjes en iconen is minstens 44 bij 44 pixels ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), invoerveld goed aanklikbaar).

## Navigatie en oriëntatie

- Elke pagina heeft een eigen titel die zegt wat er staat, ook in de tab van de browser; bij een stap, een fout of na het versturen verandert de titel mee (WCAG 2.2 2.4.2; [NL DS, aanvulling](../../bronduidingen/richtlijnen/nl-design-system-2026-12-14.md), toegankelijke succesmelding; [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), error summary).
- Bovenaan een pagina onder het hoogste niveau toont een kruimelpad waar de pagina staat, van de startpagina tot het bovenliggende niveau, en leidt het naar die niveaus ([NL DS, aanvulling](../../bronduidingen/richtlijnen/nl-design-system-2026-12-14.md), Breadcrumb Navigation; [GOV.UK, aanvulling](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-14.md), breadcrumbs).
- In een wizard staat in plaats van het kruimelpad een terug-link naar de vorige stap, met een tekst die zegt waarheen als dat niet vanzelf spreekt ([GOV.UK, aanvulling](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-14.md), back link).
- Terug van een detailpagina naar een overzicht blijven zoekterm, filters, sortering en positie in de lijst staan *(afgeleid: [ISO 9241](../../bronduidingen/richtlijnen/iso-9241-2026-12-14.md), 9241-110, controllability en suitability for the user's tasks)*.
- Het menu en zijn inhoud: [Beheren content en configuratie 22](beheren-content-en-configuratie.md#22-de-menustructuur-aanpassen).

## Schermpatronen

| Patroon | Wanneer | Voorbeelden |
|---|---|---|
| Master-detail | Objecten na elkaar bekijken of beheren: lijst en detail, op een breed scherm naast elkaar, op een smal scherm na elkaar ([Microsoft](../../bronduidingen/richtlijnen/microsoft-list-details-2026-12-10.md)). | Organisaties, applicaties, gebruik, gebruikersbeheer, aanmeldingen beoordelen ([64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)) |
| Tabel | Objecten vergelijken, kiezen of exporteren. | Gluren bij de buren ([33](gebruik.md#33-gluren-bij-de-buren)), overzicht van aanbieders ([68](organisatie.md#68-overzicht-van-aanbieders)) |

- Een tabel toont wat nodig is om te kiezen; de gebruiker kiest de kolommen. Een te brede tabel scrolt in haar eigen kader, met kopregel en eerste kolom vast *(afgeleid: WCAG 2.2 1.4.10 zondert tabellen uit van reflow)*.

*Lege overzichten*

- Een overzicht zonder resultaten zegt dat er niets is gevonden, met de zoekterm en de filters, en wat de gebruiker kan doen: een filter weghalen, anders zoeken, of iets toevoegen als hij dat mag *(afgeleid: [ISO 9241](../../bronduidingen/richtlijnen/iso-9241-2026-12-14.md), 9241-110, self-descriptiveness en use error recovery)*.
- Een overzicht dat nog leeg is omdat de gebruiker nog niets vastlegde, zoals een nieuw applicatieoverzicht, zegt hoe hij begint *(afgeleid: ISO 9241-110, learnability)*.
- Bezig met laden: zie [102](niet-functioneel.md#102-informeren-bij-een-fout).

## Meldingen en bevestigen

*Meldingen*

| Soort | Waarvoor | Plaats |
|---|---|---|
| Fout | Iets moet worden hersteld voordat de gebruiker verder kan | Bij het veld en in de samenvatting boven het formulier ([Formulieren en invoer](ux-formulier-richtlijnen.md#validatie-en-foutmeldingen)) |
| Waarschuwing | Gevolgen van een handeling die de gebruiker vooraf moet kennen | Vóór de knop van die handeling |
| Bevestiging | De uitkomst van een handeling | Boven de inhoud waarop zij slaat |
| Informatie voor de hele catalogus | Iets wat niet bij de taak op de pagina hoort, zoals een storing of onderhoud; spaarzaam | Bovenaan de pagina, vóór de titel |

- De soort van een melding is te zien aan tekst, niet alleen aan kleur ([NL DS, aanvulling](../../bronduidingen/richtlijnen/nl-design-system-2026-12-14.md), Alert; WCAG 1.4.1).
- Een melding staat op een logische plek, vóór wat de gebruiker nodig heeft om te handelen ([NL DS, aanvulling](../../bronduidingen/richtlijnen/nl-design-system-2026-12-14.md), Alert); wat bij de taak op de pagina hoort, staat in de inhoud, niet in een melding voor de hele catalogus, en een validatiefout is nooit zo'n melding ([GOV.UK, aanvulling](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-14.md), notification banner).
- Een melding verdwijnt niet vanzelf: een fout tot hij is hersteld, een waarschuwing tot de gebruiker handelt, een bevestiging tot hij de pagina verlaat of iets anders doet ([NL DS, aanvulling](../../bronduidingen/richtlijnen/nl-design-system-2026-12-14.md), Alert; WCAG 2.2.1).
- Een melding wordt voorgelezen zonder dat de gebruiker ernaar navigeert ([NL DS, aanvulling](../../bronduidingen/richtlijnen/nl-design-system-2026-12-14.md), Alert; WCAG 4.1.3).
- Een bevestiging zegt wat is opgeslagen of verstuurd en wat er nu gebeurt; alleen "Opgeslagen" of terug naar de startpagina is niet genoeg ([NL DS, aanvulling](../../bronduidingen/richtlijnen/nl-design-system-2026-12-14.md), succesmelding; [GOV.UK, aanvulling](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-14.md), confirmation pages). Teksten van meldingen: [Formulieren en invoer](ux-formulier-richtlijnen.md#teksten).

*Ingrijpende handelingen*

- Een handeling met ingrijpende gevolgen die de gebruiker niet zelf ongedaan maakt, zoals een applicatie niet meer leverbaar maken of verwijderen, een organisatie samenvoegen of een rol intrekken, vraagt een extra stap: eerst ziet hij de gevolgen als waarschuwing, dan bevestigt hij met een waarschuwingsknop ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), warning buttons; [GOV.UK, aanvulling](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-14.md), warning text).
- De knoppen zeggen wat er gebeurt, zoals "Niet meer leverbaar maken" en "Annuleren", niet "Ja" en "Nee"; de waarschuwingsknop is niet alleen aan zijn kleur te herkennen ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), button).
- Spaarzaam: een handeling die de gebruiker zelf terugdraait, krijgt geen bevestigingsvraag ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), warning buttons: "They only work if used very sparingly").

## Componenten en bediening

- Een component ziet eruit en werkt zoals het NL DS-component met status Candidate, Community of Hall of Fame, zoals Text Input, Select, Checkbox Group, Form Field Description, Form Field Error Message, Button, Data Summary en Table ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), componenten). Het gaat om de UX en de vormgeving; of de leverancier de componenten van NL DS zelf gebruikt, kiest hij.
- Heeft NL DS geen component, dan werkt het zoals het patroon van de [W3C APG](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md): nu de zoekbare keuzelijst (APG *Combobox*) en de aanvullende uitleg (APG *Disclosure*).
- Elk component is volledig met het toetsenbord te bedienen en wordt voorgelezen zoals de APG beschrijft.
