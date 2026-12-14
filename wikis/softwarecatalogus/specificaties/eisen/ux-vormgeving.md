---
id: ux-vormgeving
type: specificaties
functiegebied: Gebruikersvriendelijkheid (UX)
pve:
- '88'
bijgewerkt: 2026-12-14
---

# Vormgeving en componenten

Deze richtlijnen werken [UX 88g](ux.md#88g-vormgeving-en-componenten) uit: huisstijl, weergave, breedtes, schermpatronen en componenten. Ze zijn bindend via de acceptatiecriteria van [UX 88](ux.md#88-intuïtief-en-eenvoudig-te-gebruiken): een andere oplossing mag alleen als een toets met gebruikers laat zien dat zij beter werkt. Ze leggen vast wat de gebruiker ziet en kan, niet hoe de leverancier het bouwt; contrast en andere WCAG-eisen staan in [89 Digitale toegankelijkheid](niet-functioneel.md#89-digitale-toegankelijkheid). Formulieren staan in [Formulieren en invoer](ux-formulier-richtlijnen.md).

Bronnen: [VNG huisstijl](../../bronduidingen/richtlijnen/vng-huisstijl-kleuren-2024-06-20.md), [NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), [GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), [W3C APG](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md) en [Microsoft](../../bronduidingen/richtlijnen/microsoft-list-details-2026-12-10.md).

## Huisstijl en weergave

- Zakelijk: de huisstijl van VNG; geen afbeelding of animatie zonder functie. De leverancier beschikt over de huisstijldocumenten van VNG; het kleurenschema, met per kleur de tekst die erop leesbaar is, is de referentie in deze specificatie ([VNG huisstijl](../../bronduidingen/richtlijnen/vng-huisstijl-kleuren-2024-06-20.md)).
- Een lichte en een donkere weergave, die de systeeminstelling volgen; beide voldoen aan het contrast van [89](niet-functioneel.md#89-digitale-toegankelijkheid).

## Breedtes en schermformaten

- Twee breedtes ([GOV.UK](../../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md), two-thirds en full width): de *leesbreedte* voor formulieren en lopende tekst, hoogstens twee derde van de inhoudsbreedte en nooit breder dan 720 pixels; de *volle breedte* voor tabellen, views, de plaat, dashboards en master-detail.
- Ontworpen voor de desktop, volledig bruikbaar vanaf 1280 pixels bij 100% zoom; op 320 pixels bruikbaar zonder horizontaal scrollen, behalve tabellen, views en de plaat (WCAG 2.2 1.4.10); geen apart mobiel ontwerp.
- Het aanklikbare deel van knoppen, keuzerondjes, vinkjes en iconen is minstens 44 bij 44 pixels ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), invoerveld goed aanklikbaar).

## Schermpatronen

| Patroon | Wanneer | Voorbeelden |
|---|---|---|
| Master-detail | Objecten na elkaar bekijken of beheren: lijst en detail, op een breed scherm naast elkaar, op een smal scherm na elkaar ([Microsoft](../../bronduidingen/richtlijnen/microsoft-list-details-2026-12-10.md)). | Organisaties, applicaties, gebruik, gebruikersbeheer, aanmeldingen beoordelen ([64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)) |
| Tabel | Objecten vergelijken, kiezen of exporteren. | Gluren bij de buren ([33](gebruik.md#33-gluren-bij-de-buren)), overzicht van aanbieders ([68](organisatie.md#68-overzicht-van-aanbieders)) |

- Een tabel toont wat nodig is om te kiezen; de gebruiker kiest de kolommen. Een te brede tabel scrolt in haar eigen kader, met kopregel en eerste kolom vast *(afgeleid: WCAG 2.2 1.4.10 zondert tabellen uit van reflow)*.

## Componenten en bediening

- Een component ziet eruit en werkt zoals het NL DS-component met status Candidate, Community of Hall of Fame, zoals Text Input, Select, Checkbox Group, Form Field Description, Form Field Error Message, Button, Data Summary en Table ([NL DS](../../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md), componenten). Het gaat om de UX en de vormgeving; of de leverancier de componenten van NL DS zelf gebruikt, kiest hij.
- Heeft NL DS geen component, dan werkt het zoals het patroon van de [W3C APG](../../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md): nu de zoekbare keuzelijst (APG *Combobox*) en de aanvullende uitleg (APG *Disclosure*).
- Elk component is volledig met het toetsenbord te bedienen en wordt voorgelezen zoals de APG beschrijft.
