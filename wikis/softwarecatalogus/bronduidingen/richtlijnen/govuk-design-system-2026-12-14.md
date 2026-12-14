---
id: govuk-design-system-2026-12-14
type: bronduiding
document: GOV.UK Design System — aanvulling meldingen, bevestigen en navigatie
versie: '2026-12-14'
status: referentie
pve:
- '88'
raakt_ook:
- '102'
functionaliteitgroep: Gebruikersvriendelijk
bijgewerkt: 2026-12-14
---

# GOV.UK Design System, aanvulling 2026-12-14

Bron: [momentopname](../../bronnen/richtlijnen/govuk-design-system-2026-12-14/) · [manifest](../../bronnen/richtlijnen/govuk-design-system-2026-12-14/manifest.json) · [design-system.service.gov.uk](https://design-system.service.gov.uk/)

## Kern

Een aanvulling op de [momentopname van 2026-12-10](govuk-design-system-2026-12-10.md): meldingen voor de hele dienst, waarschuwingen, de bevestigingspagina, het kruimelpad en de terug-link. Ze vullen NL DS aan waar dat zwijgt, en dragen de afspraken over meldingen, bevestigen en oriëntatie in [UX, Vormgeving en componenten](../../specificaties/eisen/ux-vormgeving.md).

## Inhoud

Vindplaats: het bestand in de momentopname.

- **Notification banner** (`components_notification-banner.md`): voor iets wat de gebruiker moet weten maar niet bij de inhoud van de pagina hoort, zoals een probleem met de hele dienst, of de uitkomst van een handeling op een vorige pagina; spaarzaam, want gebruikers missen ze; bovenaan de pagina; nooit voor validatiefouten. Wat bij de taak op de pagina hoort, staat in de inhoud. *Aanvullend*.
- **Warning text** (`components_warning-text.md`): waarschuwen voor iets belangrijks, zoals de gevolgen van een handeling. *Aanvullend*.
- **Confirmation pages** (`patterns_confirmation-pages.md`): aan het eind van een transactie een bevestiging die zegt wat er nu gebeurt en wanneer. *Aanvullend* op 88.
- **Breadcrumbs** (`components_breadcrumbs.md`): om te laten zien waar de gebruiker is in een structuur met meer niveaus, bovenaan de pagina, beginnend bij de startpagina en eindigend bij het bovenliggende niveau; niet in een lineair traject. *Aanvullend*.
- **Back link** (`components_back-link.md`): terug naar de vorige stap in een traject met meer pagina's; nooit samen met een kruimelpad; in een complex systeem met een tekst die zegt waarheen. *Aanvullend*.

## Inzichten

- Samen met de waarschuwingsknop uit de [momentopname van 2026-12-10](govuk-design-system-2026-12-10.md) (`components_button.md`: alleen voor ernstige, niet makkelijk terug te draaien gevolgen, met een extra stap om te bevestigen, niet alleen rood) geeft dit het patroon voor een ingrijpende handeling: eerst de gevolgen, dan bevestigen *(afgeleid)*.
- Kruimelpad en terug-link sluiten elkaar uit: het kruimelpad in de structuur van de catalogus, de terug-link in een wizard *(afgeleid)*.

## Conflicten

Geen met NL DS. GOV.UK schrijft in het Engels; de teksten volgen NL DS.

## Ontbrekend en verbeteringen

Geen.

## Verantwoording

Status *referentie*, als de momentopname van 2026-12-10 (besluit van de redacteur, 2026-12-10). Niet overgenomen: de Britse huisstijl, de code en het verplichte feedbackformulier op de bevestigingspagina.
