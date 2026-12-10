---
id: govuk-design-system-2026-12-10
type: bronduiding
document: GOV.UK Design System — componenten en patronen voor formulieren
versie: '2026-12-10'
status: referentie
pve:
- '88'
raakt_ook:
- '102'
functionaliteitgroep: Gebruikersvriendelijk
bijgewerkt: 2026-12-10
---

# GOV.UK Design System, 2026-12-10

Bron: [momentopname](../../bronnen/richtlijnen/govuk-design-system-2026-12-10/) · [manifest](../../bronnen/richtlijnen/govuk-design-system-2026-12-10/manifest.json) · [design-system.service.gov.uk](https://design-system.service.gov.uk/)

## Kern

Het GOV.UK Design System is het design system van de Britse overheid en de bron waar NL DS zelf naar verwijst, onder meer voor foutmeldingen en voortgang in stappen. Het vult NL DS aan waar dat zwijgt of open blijft: hoe lang een toelichting mag zijn, hoe breed een invoerveld is, hoe een knop heet en hoe een controlepagina werkt. Het is een referentiekader naast NL DS (besluit van de redacteur, 2026-12-10).

## Inhoud

Vindplaats: het bestand in de momentopname.

- **Toelichting (hint text)** (`components_text-input.md`, `patterns_question-pages.md`): alleen voor hulp die voor de meeste gebruikers relevant is; één korte zin, zonder punt; geen links. Is meer uitleg nodig, dan geen hint text, maar een andere opbouw van de vraag. *Aanvullend* op 88: dit maakt de lengte van een toelichting toetsbaar.
- **Breedte van een invoerveld** (`components_text-input.md`): een veld met een bekende lengte krijgt een passende vaste breedte ("Postcode inputs should be postcode-sized"); anders een vloeiende breedte, eventueel een deel van de container. Labels staan boven het veld, kort en zonder dubbele punt. *Aanvullend*.
- **Foutmelding** (`components_error-message.md`): bij het veld én in de foutsamenvatting, met dezelfde tekst; de invoer blijft staan, ook goede antwoorden; duidelijk en beknopt; geen voorbeeld in de melding als er al een voorbeeld op het scherm staat. Geen foutmelding voor iets wat de gebruiker niet kan herstellen. *Aanvullend* op 102.
- **Foutsamenvatting** (`components_error-summary.md`): altijd bij een validatiefout, bovenaan, met een link per fout naar het veld; de focus gaat naar de samenvatting; "Error: " vooraan de paginatitel. *Aanvullend*.
- **Knoppen** (`components_button.md`): de tekst zegt wat er gebeurt, zoals "Save and continue"; niet alleen kleur gebruiken om een waarschuwing te geven; voorkom dubbel versturen. *Aanvullend*.
- **Controlepagina** (`patterns_check-answers.md`): een overzicht van de antwoorden vóór het versturen, met een "Wijzigen"-link per onderdeel; na een wijziging terug naar het overzicht; de verzendknop zegt wat er gebeurt. *Aanvullend*.
- **Vraagpagina's** (`patterns_question-pages.md`): vraag een gegeven maar één keer in een traject; de terugknop van de browser werkt; een voortgangsindicator alleen als onderzoek laat zien dat het helpt. *Aanvullend*.

## Inzichten

- "Vraag een gegeven maar één keer" is dezelfde regel als WCAG 2.2 3.3.7 *Redundant Entry*; beide dragen bevinding ORG-B018 en criterium 63-A18 ([testbevindingen](../testbevindingen/organisatie-testronde-1-2026-12-09.md)).
- Een toelichting van één korte zin maakt de klacht "teksten te lang" (ORG-B004, B007) toetsbaar *(afgeleid)*.

## Conflicten

Geen met NL DS. GOV.UK schrijft in het Engels en spreekt aan met *you*; de aanspreekvorm volgt NL DS (*je*).

## Ontbrekend en verbeteringen

Geen.

## Verantwoording

Status *referentie*: vastgesteld kader van een andere overheid, als aanvulling op NL DS (besluit van de redacteur, 2026-12-10). Niet overgenomen: de Britse huisstijl, de code en de onderzoeksverslagen.
