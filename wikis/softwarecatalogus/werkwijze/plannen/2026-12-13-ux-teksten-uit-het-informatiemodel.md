# Plan: UX-teksten uit het informatiemodel

## Context

De UX gebruikt de termen, begrippen en definities van het [GIV-Gemeenten](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) als label en uitleg ([UX 88d](../../specificaties/eisen/ux.md#88d-teksten-en-terminologie), [Beheren content en configuratie 23](../../specificaties/eisen/beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen)). De meeste namen van objecttypen en attributen zijn bruikbaar als label, maar de testbevindingen van Organisatie (ORG-B011, B013) laten zien dat een tekst die het model volgt, niet vanzelf geschikt is voor gebruikers. Een analyse van 2026-12-13 vond vier soorten verschillen:

- Relatienamen zijn werkwoorden (*is geschikt voor*, *draait op*, *is afgenomen voor*) en worden vanaf twee kanten getoond; een label is een zelfstandig naamwoord of een vraag, per richting.
- Hetzelfde woord betekent iets anders: *In gebruik* bij aanbodstatus, koppelingstatus, beheerstatus en architectuurstatus; datumattributen die heten als een statuswaarde; *Hostingoptie* en *Cloud dienstverleningsmodel* voor dezelfde waardenlijst; *Compliancy*, *ondersteunt* en *implementeert* voor drie verbindingen met een standaardversie.
- Modelbegrippen die een gebruiker niet kent: *Gebruik* als zelfstandig naamwoord, *Deelname*, *Aansluiting*, *Kant* en *Richting* (links, rechts), *Registratiebeheerder*, *Referentieconcept*, *Intermediair*, *Gebruikersaccount*.
- Ja/nee-attributen en namen zonder context: *Maatwerk*, *Gedeeld*, *Eigen gebruik*; *Vorm*, *Naam* en *Verwijzing* in de groep Licentie, tegen de regel "Organisatienaam, niet Naam".

De definities zijn als aanvullende uitleg voor gebruikers vrijwel nergens bruikbaar: ze noemen regels, eisen, relatienamen, bronnen en modelkeuzes.

## Besluiten van de redacteur (2026-12-13)

- **Eén plek.** De UX haalt label, toelichting en aanvullende uitleg van één plek, en hetzelfde gegeven heeft altijd hetzelfde label.
- **Waarden.** Een waarde krijgt geen ander label dan in het model: botst een waarde, dan wordt de waardenlijst in het model aangepast. Een waardenlijst uit de GEMMA kan ook in de GEMMA worden aangepast.
- **Gebruik.** Het label is wat voor de gebruiker het duidelijkst is, ook als het per soort gebruik verschilt (een softwareproduct, een dienst of een koppeling).
- **Bron en weergave** (akkoord): het blok `ui` in de YAML en de gegenereerde pagina *UX-teksten*, hieronder; de pagina moet door de product owner te beoordelen zijn: per formulier in de volgorde van de velden, met label, verplicht, soort invoer, toelichting en aanvullende uitleg, zonder codes, ids of relatienamen, en met een markering waar het label afwijkt van de naam in het model.

## Gangbare levenscycli

- **Software** (leveranciersbeleid, zoals [BlackBerry](https://www.blackberry.com/us/en/support/software-support-life-cycle/terminology) en [Flexera](https://www.flexera.com/blog/it-visibility/understanding-end-of-life-eol-and-end-of-support-eos-a-comprehensive-guide/)): General Availability → End of Sale (niet meer te koop, wel ondersteund) → End of Support → End of Life; de betekenis van EOS en EOL verschilt per leverancier. De aanbodstatus (in ontwikkeling, in gebruik, einde ondersteuning, teruggetrokken) mist End of Sale, en zet *teruggetrokken* na *einde ondersteuning*.
- **Argument tegen *In gebruik* als aanbodstatus**: in de catalogus is *gebruik* wat een afnemer registreert (Gebruik, Gebruiksstatus, Koppelingstatus *In gebruik*); een versie die bij de aanbieder *In gebruik* heet, suggereert dat gemeenten haar gebruiken, juist bij de keuze die de catalogus ondersteunt. Dat de definitie dit moet ontkennen ("niet dat een afnemer haar gebruikt"), laat zien dat het woord niet past (UX 88b: één term, één betekenis).
- **Standaarden**: Logius NL-ReSpec kent als documentstatus Werkversie, Consultatieversie, Versie ter vaststelling, Vastgestelde versie, en volgens een momentopname van [MinBZK](https://github.com/MinBZK/LegitiMaat/blob/main/snapshot.html) ook Verouderde versie en Teruggetrokken versie. Forum Standaardisatie kent op de lijsten Verplicht (pas toe of leg uit), Aanbevolen, In behandeling en Archief ([lijststatussen](https://www.forumstandaardisatie.nl/standaarden-in-behandeling)); [BOMOS](https://www.forumstandaardisatie.nl/sites/default/files/BFS/4-basisinformatie/publicaties/Publicatie-BOMOS-2i.pdf) eindigt de levenscyclus met uitfasering volgens een bekendgemaakt tijdpad. De GEMMA gebruikt bij standaarden en standaardversies dezelfde waarden als de aanbodstatus.

- **Aanbodstatus** (besluit): *in gebruik* heet *beschikbaar*; de andere waarden blijven. Een waarde *niet meer leverbaar* en de plaats van *teruggetrokken* liggen bij de product owner ([todo](../../todo.md)).
- **GEMMA** (besluit): verzoek aan de beheerder van de GEMMA om in ontwikkeling, vastgesteld, verouderd, teruggetrokken (standaardversie) en in ontwikkeling, vastgesteld, verouderd (concept), met toelichting en bron ([todo](../../todo.md)); tot dan neemt de catalogus de GEMMA-waarden over.
- **Licentie**: Vorm, Naam en Verwijzing heten Licentievorm, Licentienaam en Licentietekst.
- **Hostingoptie** blijft voorlopig: de naam is voor een gebruiker duidelijker dan *Cloud dienstverleningsmodel* en staat in veel eisen; het label bij het softwareproduct en het gebruik komt in blok 3.

## Besluiten bij de uitwerking (2026-12-13)

- Een generalisatie die een gebruiker niet op zichzelf tegenkomt, krijgt een label met de soorten (Softwareproduct: Applicatie of systeemsoftware; Referentieconcept: GEMMA-concept); Organisatie en Dienst houden hun naam.
- Een keuze tussen specialisaties (soort organisatie, deelname) is een veld, met teksten in `ui.keuzes`; de uitleg van een optie staat bij het keuzeveld. Een toelichting staat alleen in de richting waarin de gebruiker invult.
- Soort dienst en Diensttype zijn op het formulier één keuzelijst; de titel van een gebruik volgt wat het betreft (UX 88c, Uitzonderingen).
- Open bij de product owner: bestandssoorten en grootte van een logo, btw bij de kosten van een overeenkomst, wie een gedeeld document of gedeelde overeenkomst ziet ([todo](../../todo.md)).

## Voorstel

- Bron: een optioneel blok `ui` per element in `werkwijze/informatiemodel/*.yaml`, met `label` (alleen waar het afwijkt van de naam), bij een relatie `terug_label`, bij Gebruik een label per soort, `uitleg` (de definitie in gewone taal, waar de definitie modelinhoud bevat) en `toelichting` (een invulinstructie, alleen waar nodig).
- Weergave: een gegenereerde pagina `specificaties/eisen/ux-teksten.md`, de bijlage van UX, met per gegeven label, toelichting en uitleg; de beginstand voor de functioneel beheerder (23). GIV-Gemeenten en de Archi-export tonen het blok niet.
- Eerst het model zelf verbeteren waar de naam ongeacht het scherm slecht is: de licentieattributen, de datums per aanbodstatus, de botsende statuswaarden, *Hostingoptie* naast *Cloud dienstverleningsmodel*.

## Werkwijze

| Blok | Wat | Denkniveau | Model |
|---|---|---|---|
| 1 (af, 2026-12-13) | Model verbeteren: namen en waarden volgens de besluiten, met de eisen, de data-migratie en Begrippen die ernaar verwijzen; verzoek aan het GEMMA-beheer in `todo.md`. `informatiemodel.py render`, `render --controleer`, pytest. | Hoog | Opus 5.5 |
| 2 (af, 2026-12-13) | Blok `ui` in `informatiemodel.py` (controle, render van `ux-teksten.md`), test; verwijzing in UX 88b en eis 23. | Middel | Sonnet 5.5 |
| 3 (af, 2026-12-13) | Teksten schrijven per domein, voorgelegd per drie in de chat. | Hoog | Opus 5.5 |
| 4 (af, 2026-12-13) | `llmwiki lint`, `validate --schema page`, Wijzigingen-rij bij UX en GIV-Gemeenten, commit `update:`. | Laag | Sonnet 5.5 |

De redacteur beslist in de chat; tussen de blokken is geen nieuwe sessie nodig.
