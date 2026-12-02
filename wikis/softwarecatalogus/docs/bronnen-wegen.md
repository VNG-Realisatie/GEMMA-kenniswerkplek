# Bronnen wegen

Onderdeel van [AGENTS.md](../AGENTS.md).

Besluiten van de redacteur, 2026-12-01. Elke bron heeft een status; de status zegt hoe de bron telt.

| Bron | Status | Hoe hij telt |
|---|---|---|
| PvE (Bijlage 1.2, met de tekst in Bijlage 1.1) | **baseline** | Vastgesteld aanbestedingsdocument; wijzigt nooit, maar is niet volledig. Bijlage 1.1 werkt de data-migratie uit; haar mapping gebruikt de termen van het GIV en gaat niet boven het Archi-model (besluit van de redacteur, 2026-12-02). Elke specificatie gaat ervan uit, en de PvE-tekst blijft zichtbaar, ook als een andere bron hem wijzigt of aanvult. |
| Uitwerkingsdocument van product owner en architect | **concept** (later **vastgesteld**) | Voortschrijdend inzicht bovenop het PvE. Wordt volledig overgenomen, maar kan nog wijzigen. De nieuwste versie geldt. |
| GIV (CIM SWC) | **baseline** | Gemeenschappelijk informatiemodel van de Alliantie voor alle sectoren; begrippen en gegevens die de catalogus minstens moet kennen. Conceptueel, niet volledig en niet bouwbaar. |
| Archi-model Softwarecatalogus | **leidend** (concept) | Informatiemodel met de gemeentelijke blik bovenop het GIV. Leidend voor begrippen, objecten, gegevens en waardenlijsten (besluit van de redacteur, 2026-12-01): een specificatie volgt het model, ook waar een document afwijkt. Het model kan nog wijzigen. |
| GEMMA-model | **referentie** | Vastgesteld referentiekader voor referentiecomponenten, standaarden en versies; requirements daarover volgen het model. |
| GitHub-issues | **historisch** | Gezichtspunten, ideeën en eerdere besluiten uit het vorige traject. Ze vullen aan waar een document zwijgt, maar gaan niet boven een document. |

**Bewuste afwijking** — Een concept met de gemeentelijke blik (een document of het Archi-model) mag bewust afwijken van het GIV: de baseline geldt voor alle sectoren, gemeenten maken eigen keuzes. Zo'n afwijking is geen conflict; de bronduiding en de specificatie noemen haar *bewuste afwijking van het GIV*, met de reden (voorbeeld: geen KvK-nummer, besluit van de redacteur 2026-12-01). Alleen een afwijking zonder reden is een open vraag.

**Rangorde bij tegenspraak** — Het Archi-model gaat boven een document voor begrippen, objecten, gegevens en waardenlijsten; een document gaat boven een issue; een besluit in een issue (*goedgekeurd*, *vervallen*) gaat boven een ander issue. Een tegenspraak tussen PvE, documenten en modellen komt in de sectie *Conflicten* van de specificatie, met beide bronnen, ook als de rangorde haar oplost. Een issue draagt ideeën aan: krijgt het ongelijk (door de rangorde of een besluit) of wordt het niet overgenomen, dan noemt de specificatie het niet, en bevat het issue verder niets voor die eis, dan verdwijnt het ook uit de bronnen van de eis; de bronduiding en `achtergrond/issues.md` houden het (besluit van de redacteur, 2026-12-01). Een eis die geen bron uitwerkt of een vraag die een bron openlaat, komt in *Open vragen*. Documenten kunnen nog wijzigen: elke afwijking van een document ten opzichte van het Archi-model, en elk begrip dat een document toevoegt en het model mist, is een todo in [todo.md](../todo.md), en het conflict in de specificatie verwijst ernaar.

**Status van een specificatie** — *baseline*: alleen het PvE; *voorgesteld*: een concept-document of een issue bepaalt de inhoud; *vastgesteld*: een vastgesteld document bepaalt de inhoud. Deze namen volgen het gangbare gebruik in requirementsbeheer (baseline, proposed, approved).
