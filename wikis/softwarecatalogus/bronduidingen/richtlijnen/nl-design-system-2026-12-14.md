---
id: nl-design-system-2026-12-14
type: bronduiding
document: NL Design System — aanvulling Alert, Breadcrumb Navigation en succesmeldingen
versie: '2026-12-14'
status: referentie
pve:
- '88'
raakt_ook:
- '89'
- '102'
functionaliteitgroep: Gebruikersvriendelijk
bijgewerkt: 2026-12-14
---

# NL Design System, aanvulling 2026-12-14

Bron: [momentopname](../../bronnen/richtlijnen/nl-design-system-2026-12-14/) · [manifest](../../bronnen/richtlijnen/nl-design-system-2026-12-14/manifest.json) · [nldesignsystem.nl](https://nldesignsystem.nl/)

## Kern

Een aanvulling op de [momentopname van 2026-12-10](nl-design-system-2026-12-10.md), die over formulieren ging: meldingen (Alert), succesmeldingen en het kruimelpad. Ze dragen de afspraken over meldingen en oriëntatie in [UX, Vormgeving en componenten](../../specificaties/eisen/ux-vormgeving.md).

## Inhoud

Vindplaats: het bestand in de momentopname.

- **Alert** (`componenten_alert.md`, status Community): een melding staat op een logische plek, vóór de elementen die de gebruiker nodig heeft om te handelen; een waarschuwing over het permanent verwijderen staat boven de knop die verwijdert. Positief of negatief is niet alleen aan kleur te zien. Een melding verdwijnt niet vanzelf: een foutsamenvatting tot de invoer is verbeterd, een waarschuwing tot de gebruiker handelt, een succesmelding tot hij de pagina verlaat of iets anders doet. Een melding wordt voorgelezen zonder dat de gebruiker ernaar navigeert. *Aanvullend* op 88 en 102.
- **Succesmelding** (`richtlijnen_formulieren_bevestigingspagina_succesmelding.md`, `_toegankelijke-succesmelding.md`): na het versturen zegt een zichtbare melding dat het gelukt is en welke informatie is verstuurd; alleen "Uw formulier is verzonden", of automatisch naar de voorpagina gaan, is onvoldoende. De melding wordt ook gehoord, onder meer doordat de paginatitel meeverandert (WCAG 2.4.2). *Aanvullend*.
- **Breadcrumb Navigation** (`componenten_breadcrumb-navigation.md`, status Community): toont de plek van de pagina in de hiërarchie en laat tussen niveaus navigeren. *Aanvullend*.

## Inzichten

- Dat een melding niet vanzelf verdwijnt, sluit een melding uit die na enkele seconden wegvalt *(afgeleid: WCAG 2.2.1, door Alert genoemd)*.
- Het Dialog-component heeft de status Help Wanted en valt buiten de componenten die de catalogus volgt; voor bevestigen geldt het advies van [GOV.UK](govuk-design-system-2026-12-14.md) *(afgeleid)*.

## Conflicten

Geen.

## Ontbrekend en verbeteringen

NL DS beschrijft geen lege toestand (een overzicht zonder resultaten) en geen bevestigingsvraag bij een ingrijpende handeling.

## Verantwoording

Status *referentie*, als de momentopname van 2026-12-10 (besluit van de redacteur, 2026-12-10). Niet overgenomen: de technische aanwijzingen voor ontwikkelaars (rollen, CSS), die de leverancier kiest.
