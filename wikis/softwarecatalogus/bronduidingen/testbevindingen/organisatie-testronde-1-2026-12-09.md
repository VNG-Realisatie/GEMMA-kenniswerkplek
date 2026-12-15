---
id: organisatie-testronde-1-2026-12-09
type: bronduiding
document: Softwarecatalogus — acceptatietest Organisatie · PvE-63, testronde 1
versie: Testronde 1
status: bevinding
pve:
- '63'
raakt_ook:
- '23'
- '64'
- '79'
- '82'
- '88'
- '89'
- '102'
functionaliteitgroep: Organisatie
bijgewerkt: 2026-12-10
---

# Testbevindingen Organisatie, testronde 1 (2026-12-09)

Bron: [export](../../testbevindingen/organisatie-testronde-1-2026-12-09/Softwarecatalogus_Organisatie_Testronde_1_PvE-63_2026-12-09.md) · [manifest](../../testbevindingen/organisatie-testronde-1-2026-12-09/manifest.json)

## Kern

De eerste acceptatietest van [Organisatie 63](../../specificaties/eisen/organisatie.md#63-zelf-een-organisatie-aanmelden) toetste 47 criteria op het aanmeldformulier van de nieuwe catalogus. Naast fouten in de bouw laat zij zien dat de specificaties geen eisen hebben voor de gebruikersinterface: teksten, invoervelden, opbouw van formulieren en patronen. PvE 88 vraagt "gangbare UX-principes", maar zegt niet welke. De UX-bevindingen zijn de aanleiding voor [UX](../../specificaties/eisen/ux.md); de andere bevindingen raken Organisatie en Toegangsbeveiliging.

## Inhoud

Vindplaats: de bevinding (ORG-B…) of het criterium (63-A…) in de export. Getoetst aan de [referentiekaders](../../specificaties/eisen/ux.md#bronnen).

*UX (88)*

- **URL-invoer** (ORG-B002, B003): alleen `https://vng.nl` wordt geaccepteerd, niet `vng.nl` of `www.vng.nl`; verwacht wordt dat de catalogus de invoer omzet naar een geldige URL. Terecht volgens [NL DS](../richtlijnen/nl-design-system-2026-12-10.md) (geen invoerpatronen). *Aanvullend* → [UX, Formulieren en invoer](../../specificaties/eisen/ux-formulier-richtlijnen.md#invoervelden).
- **Teksten te lang of onjuist** (ORG-B004, B007, B011, B013; 63-A16, A21): lange uitleg bij elk organisatietype, uitleg voor typen die niet te kiezen zijn, onjuiste uitleg over community en leverancier, definities uit het informatiemodel die niet klantvriendelijk zijn. Voorstel van de tester: één zin in de intro ("Alle gemeenten en gemeentelijke samenwerkingen worden door de VNG opgevoerd …"). Terecht volgens NL DS (descriptions, schrijfwijzer) en [GOV.UK](../richtlijnen/govuk-design-system-2026-12-10.md) (hint text). *Aanvullend* → [UX, Formulieren en invoer](../../specificaties/eisen/ux-formulier-richtlijnen.md#teksten).
- **Rolnaam in de interface** (ORG-B019): "functioneel beheer" past niet in de stappen boven het formulier; "beoordeling door VNG" wel, en de term is nergens in de interface gewenst. *Aanvullend* → [UX 88d](../../specificaties/eisen/ux.md#88d-teksten-en-terminologie).
- **Samenvatting te lang** (ORG-B009): na de bevestiging van het e-mailadres toont de catalogus het hele formulier met de helpteksten; verwacht een beknopt overzicht per blok (Organisatie, Contactpersoon, Toelichting). Terecht volgens NL DS (samenvatting) en GOV.UK (controlepagina). *Aanvullend* → [UX, Formulieren en invoer](../../specificaties/eisen/ux-formulier-richtlijnen.md#enkel-formulier-of-wizard).
- **Helptekst achter een icoon** (ORG-B020): de toelichting over rechtsvormen maakt het formulier lang; de tester vraagt haar achter een icoon. Deels terecht: NL DS raadt tooltips af; lange uitleg hoort in de intro, alleen aanvullende uitleg mag uitklapbaar zijn. *Aanvullend* → [UX, Formulieren en invoer](../../specificaties/eisen/ux-formulier-richtlijnen.md#teksten).
- **Dubbel veld** (ORG-B018; 63-A18, A39): "Zoek op naam" en "Naam van de organisatie" vragen hetzelfde; het formulier van de functioneel beheerder herhaalt informatie. Terecht volgens GOV.UK (een gegeven één keer vragen) en WCAG 2.2 3.3.7. *Aanvullend* → [UX, Formulieren en invoer](../../specificaties/eisen/ux-formulier-richtlijnen.md#hergebruik-van-gegevens).
- **Vrij veld waar een lijst hoort** (ORG-B016): het samenwerkingtype is een zoekveld zonder zichtbare mogelijkheden; verwacht een keuzelijst, met een voorstel voor de waarden. *Aanvullend* → 88c; de beginwaarden zijn een opgeschoonde lijst van zeven ([omzetting](../../specificaties/data-migratie/data-migratie-omzetting.md#waarden-samenwerkingstype); besluit van de product owner, 2026-12-15).
- **Leden en deelnemers kiezen** (ORG-B008, B015): bij een community ontbreekt de vraag naar de leden. Het UX-deel (een meervoudige keuze uit de organisaties in de catalogus) → 88c.
- **Stappen boven het formulier** (63-A43, ORG-B019): de stappen staan er, met de verkeerde term. → 88e.

*Andere functiegebieden (niet in UX)*

- ORG-B001 (deelname niet kiezen op het publieke formulier), ORG-B014 (aanbieder én afnemer bij een leverancier of community), ORG-B017 (minstens één lid bij een community, tegen 63-A33 "optioneel"), ORG-B005 (is de status Concept nog nodig) en ORG-B010 (een gedeelde link toont de registratie aan anderen, tegen 63-A14) raken de criteria van Organisatie 63. ORG-B012 en 63-A17, A30 raken gebruikers toevoegen ([Toegangsbeveiliging 78](../../specificaties/eisen/toegangsbeveiliging.md#78-collegas-toegang-geven)).
- Te verduidelijken criteria: 63-A27 (wat is de deelnamekeuze), A28 en A29 (hoe te testen), A37 en A38 (welke beperking), A47 (wat wordt bedoeld).

## Inzichten

- De testers lezen een criterium als instructie voor het scherm. Een criterium dat de inhoud regelt maar niet de vorm (zoals 63-A15, een toelichting per organisatietype), leidt tot een scherm dat aan de letter voldoet en toch te lang is *(afgeleid)*. Daarom horen vorm en lengte van teksten in een eigen specificatie.
- Teksten die het informatiemodel volgen, zijn niet vanzelf geschikt voor gebruikers (ORG-B013): de interface heeft eigen teksten per attribuut, die de definitie volgen *(afgeleid; besluit van de redacteur, 2026-12-10)*.

## Conflicten

- **Asterisk** (63-A44 "als verplicht gemarkeerd"): NL DS markeert de velden die niet verplicht zijn. Besloten: "(niet verplicht)" (besluit van de redacteur, 2026-12-10).
- **Leden van een community** (ORG-B017 tegen 63-A33): minstens één lid, of optioneel. Open vraag bij Organisatie ([todo](../../todo.md)).

## Ontbrekend en verbeteringen

- De functionele bevindingen en de te verduidelijken criteria van Organisatie 63 zijn niet verwerkt; ze staan in [todo](../../todo.md) voor een volgende ronde.

## Verantwoording

Status *bevinding*: de uitkomst van een acceptatietest van de nieuwe bouw. Zij signaleert waar een specificatie ontbreekt of niet klopt, maar bepaalt zelf niets: een besluit van de redacteur zet een bevinding om in een criterium (besluit van de redacteur, 2026-12-10). Niet overgenomen: fouten in de bouw zonder gevolg voor de specificatie, de namen van testers en de schermafbeeldingen.
