# Plan: requirements voor de vernieuwing van de Softwarecatalogus

## Context

VNG vernieuwt de Softwarecatalogus, en het programma van eisen (PvE) moet daarvoor worden bijgewerkt en aangevuld. De GitHub-omgeving `VNG-Realisatie/Softwarecatalogus` bevat het PvE (`docs/aanbesteding/Bijlage 1.2 - Programma van eisen.xlsx`, genummerde eisen met functionaliteitgroep, rol, prioriteit Eis of Wens en een user story) en 441 issues. Project 17 *Realisatie softwarecatalogus* koppelt issues aan eisen via het veld `PvE` en houdt per issue een status bij (Refinement, Todo, In Progress, Review, Accepted). Een label of een gesloten issue bewijst geen goedkeuring.

Doel (bijgesteld 2026-12-01): het PvE uitwerken tot een volledige, bouwbare set requirements, per functiegebied een pagina gemapt op het PvE, op basis van meerdere bronnen: het PvE (baseline), uitwerkingsdocumenten van product owner en architect (concept) en de GitHub-issues (historisch). Conflicten tussen bronnen en ontbrekende punten worden zichtbaar gemaakt. De redacteur verzamelt meer bronnen; ze worden opgenomen zodra ze binnenkomen. Het oorspronkelijke doel was alleen de aantoonbaar goedgekeurde specificaties uit GitHub.

## Besluiten van de redacteur

- Wiki-soort `knowledge-base` (2026-11-25). De redacteur beoordeelt de pagina's zelf, niet via `git diff` (2026-12-01).
- Eén pagina per functiegebied (2026-11-25).
- De bronnen staan in de wiki, niet in de gedeelde `sources/` (2026-11-25). Gevolgen staan in de AGENTS.md van de wiki, sectie Bronnen.
- Alleen issues die direct over een PvE-eis gaan (2026-11-26): de issues met een PvE-nummer in project 17, Eis en Wens (106 issues voor 105 eisen), plus hun sub-issues (22). Het PvE heeft 108 eisen; 47, 48 en 96 hebben geen issue, eis 57 heeft er twee, en `12.1` in het project staat voor 12a.
- De repository-inhoud (docs, website) wordt genegeerd, want veel is achterhaald; de redacteur wijst later losse bestanden aan (2026-11-26).
- Projectstatus `Accepted` is een sterk signaal, geen bewijs: goedkeuring vraagt een bevestiging in een reactie of PR (2026-11-26).
- Alleen de inhoud telt (2026-11-26): functionele en niet-functionele eisen, uitwerkingen van PvE-eisen, toegevoegde eisen en acceptatiecriteria. Realisatie valt buiten scope, ook testbevindingen: de software wordt niet hergebruikt, de herstart realiseert opnieuw op een andere stack.
- De rubriek (2026-11-26): besluitnemers zijn Makkmetp en markbacker; `Accepted` telt alleen als een besluitnemer de status zette; een nieuwe categorie *vervallen*; een PvE-eis zonder goedgekeurd issue blijft als *bestaand* op de specificatiepagina. Uitgewerkt in de AGENTS.md van de wiki, sectie Goedkeuring.
- De momentopname 2026-11-26 is opnieuw opgehaald met de statusgeschiedenis van project 17 (2026-11-26); er verwees nog geen bronduiding naar.
- Specificaties volgen de ID's van het PvE (2026-11-25).
- Doel verbreed naar een bouwbare set requirements uit meerdere bronnen (2026-12-01). Bronstatussen *baseline* (PvE), *concept*/*vastgesteld* (documenten) en *historisch* (issues), rangorde document boven issue, conflicten en open vragen per specificatie: zie de AGENTS.md van de wiki, sectie Bronnen wegen.
- Uitwerkingsdocumenten komen in `bronnen/documenten/<naam>-<versie>/`; het eerste is *Registratie van organisaties* 0.1 (PvE 63 en 66), opgesteld door product owner en architect, status concept; het mag in de openbare repository (2026-12-01).
- Geen lint-uitzondering voor `bronnen/documenten/` voor nu (2026-12-01).
- Tweede document: *Acceptatiecriteria SWC component referentiearchitectuur* (PvE 72–77), opgesteld door de product owner in december 2024 als acceptatiebasis met de leverancier van de vorige realisatie, status **vastgesteld**; zonder versienummer, dus onder de datum van de laatste wijziging (`acceptatiecriteria-referentiearchitectuur-2024-12-17`). Aangeleverd als Word-bestand: de momentopname bevat het origineel en een omzetting naar Markdown (2026-12-01).
- Derde document: *Gebruikers en autorisatie Softwarecatalogus* (PvE 78–84), functionele uitwerking met de autorisatiematrix van GitHub als bijlage (§12), status **concept**, opstellers niet genoemd; zonder versienummer, dus onder de datum op het titelblad (`gebruikers-en-autorisatie-2026-11-26`). Aangeleverd als Word-bestand: de momentopname bevat het origineel en een omzetting naar Markdown (2026-12-01).
- Leidraad voor typen en rollen (2026-12-01): het organisatietype bepaalt welke gegevens een organisatie mag inzien (Gemeente en Samenwerking gemeentegegevens, Leverancier en Community niet, behalve de namen van de afnemers van hun eigen aanbod); de deelname (aanbieder, afnemer) welke functie zij vervult (elk type aanbieder, alleen Gemeente en Samenwerking afnemer); de gebruikersrol de rechten van een gebruiker binnen de organisatie. Toegangsrechten volgen primair het organisatietype van de organisatie waaraan het account is gekoppeld; inzage loopt per koppeling, en inzage en rechten volgen de actieve organisatie (2026-12-02, [Toegangsbeveiliging](../../specificaties/eisen/toegangsbeveiliging.md) 84). Eén account mag aan meerdere organisaties gekoppeld zijn, ook aan een leverancier en een gemeente (een ingehuurde consultant); elke organisatie besluit zelf of zij dat zo inricht. De specificaties gebruiken *deelname* (taal van gebruikers en formulier); *organisatierol* is de modelterm, zodat alleen een persoon een rol heeft. Zie `specificaties/begrippen.md`.
- Blok 3 slaat de functionaliteitgroepen IBD wensen (PvE 49–61) en Management informatie (62) over; hun 15 issues krijgen nu geen bronduiding (2026-12-01).
- Blok 3 slaat ook de overige niet-functionele eisen over (PvE 87–103 zonder 93; 15 issues); blok 3 is daarmee af (2026-12-01).
- De overige niet-functionele eisen zijn alsnog uitgewerkt, met de bronduidingen van hun 15 issues, in één pagina `specificaties/niet-functioneel.md` zonder swimlane, die ook naar 86 en 93 verwijst; de open source eis (PvE 95, 99) vervalt, omdat de leverancier bouwt op een platform dat geen open source is (2026-12-03).
- Blok 4 slaat de functionaliteitgroep GT inkoop wensen (PvE 47–48) over; ze heeft geen issues (2026-12-02).
- Blok 4 slaat de functionaliteitgroep Commen Ground wensen (PvE 28–29) over; de bronduidingen van #24 en #147 blijven, en de open punten 38 en 39 van de handoff vervallen (2026-12-02).
- Bijlage 1.1 van de aanbesteding (*Programma van eisen softwarecatalogus*, docs/aanbesteding) is het Word-document waarnaar PvE 30 verwijst; opgenomen in `bronnen/documenten/pve-bijlage-1-1-2024-10-18/`, status baseline zoals het PvE (2026-12-02). Van de privérepository `Softwarecatalogus-datamigratie` telt alleen de invoerkant (de huidige waarden uit de catalogus), niet het uitvoerformaat van de vorige realisatie; de gegevens zelf komen niet in de wiki. De omzettingstabellen komen in een aparte bijlage naast de specificatie Data-migratie (2026-12-02).
- Bronduiding: inhoud eerst, status daarna; geen namen van personen; de realisatie van toen (testbevindingen, fouten, werking van de opgeleverde software) blijft weg (2026-12-01). Zie de AGENTS.md van de wiki, sectie Bronduiding.
- Het GEMMA-model uit de gedeelde bronnen is de referentie voor referentiecomponenten, standaarden en versies, met een bronduiding in `bronduidingen/modellen/` (2026-12-01).
- Bronnen toegevoegd vóór de beoordeling van de issues (2026-12-01): het GIV (CIM SWC 0.99, ReSpec-publicatie, status baseline; geen XMI gepubliceerd) in de gedeelde bronnen, en het Archi-model Softwarecatalogus (werkbestand van 2026-11-26, status concept, informatiemodel met de gemeentelijke blik) in `bronnen/modellen/`. Hun bronduidingen volgen voor blok 3. Het vaststellingspakket van het GIV leverde ook de MIM-serialisatie en het Overzicht bronnen; die staan in `sources/modellen/` (akkoord van de redacteur, 2026-12-01). Het eapx-bestand niet: de MIM-serialisatie bevat hetzelfde model.

## Opzet

```text
wikis/softwarecatalogus/
├── AGENTS.md · wiki.yaml · handoff.md
├── werkwijze/plannen/
├── tools/
│   ├── ophalen.py       momentopname via gh (blok 1, klaar)
│   ├── signalen.py      signalen per issue → werkbestand; geen oordeel (blok 2)
│   └── dekking.py       elk issue één categorie, elke goedgekeurde eis in een spec, links heel (blok 5)
├── bronnen/
│   ├── github/<datum>/            pve/, issues/<nr>.md, prs/, issues.json, prs.json, manifest.json
│   ├── documenten/<naam>-<versie>/  export van het document, manifest.json
│   └── modellen/<naam>-<datum>/     .archimate, omzetting (json), manifest.json
├── bronduidingen/
│   ├── issues/<nr>.md               categorie, onderbouwing met citaten, PvE-ID('s)
│   └── documenten/<naam>-<versie>.md  per PvE-eis wat het document vastlegt, verhouding tot de issues, open punten
├── specificaties/
│   ├── <functiegebied>.md
│   └── begrippen.md
└── docs/
    └── issues.md                  issues die geen specificatie bepalen, per functiegebied
```

De vorm van een specificatie en de goedkeuringsrubriek staan in de AGENTS.md van de wiki.

## Werkwijze: blokken

| Blok | Wat | Denkniveau / model | Gebruiker |
|---|---|---|---|
| 1 | Wiki inrichten, `tools/ophalen.py`, momentopname `2026-11-26` (PvE, project 17), lint en tests groen, commit | middel; Sonnet | klaar |
| 2 | `signalen.py`: per issue PvE-nummer, projectstatus, wie welk label zette, wie reageerde (rol op GitHub), gesloten met PR of zonder, sleutelwoorden van besluiten; dekking van de 108 eisen. Besluitnemers afleiden en voorleggen; de rubriek toetsen op ±10 issues | hoog; Opus | klaar |
| 3 | De 128 issues beoordelen en per issue een bronduiding schrijven, met het PvE-ID; partijen per functionaliteitgroep. Elk nieuw document krijgt een bronduiding zodra het binnenkomt, te beginnen met *Registratie van organisaties* 0.1 | hoog; Opus | navragen bij twijfel; commit `add:` per partij |
| 4 | Per functiegebied de specificaties met status, acceptatiecriteria, conflicten en open vragen: PvE als baseline, daarop de documenten, aangevuld met de issues; de issues die geen specificatie bepalen in `achtergrond/issues.md`. Eerste proef: functiegebied *Organisatie*, waarvoor al een document ligt. Per functiegebied daarna een beslisronde: de conflicten zonder besluit en de open vragen ingedeeld in besluit van de redacteur, vraag aan de opsteller van een document (todo) of doorschuiven naar een ander functiegebied; de besluiten één voor één voorgelegd met context en advies, en verwerkt in de criteria (besluit van de redacteur, 2026-12-01) | hoog; Opus | beoordeelt per functiegebied de pagina's en beslist in de beslisronde |
| 5 | `dekking.py`, `llmwiki validate --schema page` op alle pagina's, `llmwiki lint`, `commit-check`; eindadvies | middel; Sonnet | eindreview |

Na elk blok wordt `handoff.md` bijgewerkt.

## Blok 2: signalen en proef van de rubriek

`tools/signalen.py` schrijft per momentopname `.work/softwarecatalogus/<datum>/signalen.json` en `signalen.md` (niet in Git; af te leiden uit de momentopname). Bevindingen (momentopname 2026-11-26, opnieuw opgehaald met de statusgeschiedenis van project 17):

- Dekking: 105 van de 108 eisen hebben een issue; 47, 48 en 96 niet; 57 heeft er twee (#39, #67).
- `Accepted` zetten: Conduction (rubenvdlinde) 15 keer, de automatisering 13 keer (bij sluiten, ook als het issue niet geaccepteerd is: [#114](../../bronnen/github/2026-11-26/issues/114.md) reactie 13, [#154](../../bronnen/github/2026-11-26/issues/154.md) reactie 7), Makkmetp 10, markbacker 2, matthiasoliveiro 1. Huidige `Accepted` gezet door een VNG-medewerker: #3, #4, #5, #7, #9, #61, #66, #68, #69, #106, #123.
- Geen van de zeven gekoppelde PR's is gemerged; een gemergde PR komt als signaal niet voor.
- Afspraak over testen ([#110](../../bronnen/github/2026-11-26/issues/110.md) reactie 5, [#107](../../bronnen/github/2026-11-26/issues/107.md) reactie 4): Conduction test en accepteert zelf de *Als ontwikkelaar*-verhalen en sub-issues; VNG test de `(VNGR)`-issues en de bovenliggende issues.

Proef (r = reactienummer in `issues/<nr>.md`):

| Issue | PvE | Signalen | Categorie | Onderbouwing |
|---|---|---|---|---|
| [#3](../../bronnen/github/2026-11-26/issues/3.md) | 1 | `Accepted` en gesloten door markbacker | goedgekeurd | r3 Makkmetp: de verplichte en aanbevolen standaarden komen via de referentiecomponenten uit de GEMMA. De rest (r8–r24) zijn testbevindingen en realisatie. |
| [#5](../../bronnen/github/2026-11-26/issues/5.md) | 3 | `Accepted` door Makkmetp | goedgekeurd | r3 Makkmetp: contactpersonen mogen gebruikers zijn, zodat zij hun gegevens zelf bijwerken (bij grote aanbieders vaak meerdere personen). De rest zijn testbevindingen en realisatie. |
| [#66](../../bronnen/github/2026-11-26/issues/66.md) | 71 | `Accepted` door Makkmetp | goedgekeurd (gewijzigd) | r18 Makkmetp: "Bij deze getest en goedgekeurd"; KvK-nummer uit het schema, Markdown in de lange beschrijving, tabbladen met applicaties, contactpersonen, diensten en koppelingen. "Etalagepagina" (r11) blijft open. |
| [#61](../../bronnen/github/2026-11-26/issues/61.md) | 82 | `Accepted` en gesloten door Makkmetp | vervallen | r5 Makkmetp: "Na overleg hebben we besloten dat deze niet nodig is." |
| [#114](../../bronnen/github/2026-11-26/issues/114.md) | sub #72 | `Accepted` door automatisering | vervallen | r12 Makkmetp: overlapt #72 en #15, "Daarmee komt deze te vervallen"; r13: niet geaccepteerd. |
| [#28](../../bronnen/github/2026-11-26/issues/28.md) | 24 | `Accepted` en gesloten door rubenvdlinde | geen-specificatie | Alleen realisatie: r4 Makkmetp zijn testbevindingen, r2 (video via YouTube, bestanden via Nextcloud) een keuze van Conduction. Eis 24 blijft zoals in het PvE. |
| [#29](../../bronnen/github/2026-11-26/issues/29.md) | 23 | `Accepted` en gesloten door rubenvdlinde | twijfel | r4 Makkmetp noemt alleen voorbeelden (formulieren, tooltip bij facets), geen besluit; de rest is realisatie. Eis 23 blijft zoals in het PvE. |
| [#139](../../bronnen/github/2026-11-26/issues/139.md) | 63 | `Accepted` en gesloten door rubenvdlinde; sub-issue #447 | goedgekeurd (gewijzigd) | r5 Makkmetp: "Er is besloten geen KVK-koppeling te gaan gebruiken", aanmelding komt als concept binnen en wordt door een beheerder geaccepteerd; r11: toelichtende teksten per organisatietype. |
| [#447](../../bronnen/github/2026-11-26/issues/447.md) | sub #139 | open, auteur Makkmetp | geen-specificatie | Testbevinding. De werking (concept, beoordeling door een beheerder) staat al in #139 r5. |
| [#6](../../bronnen/github/2026-11-26/issues/6.md) | 4 | open, `Review`; markbacker r15 "nog niet akkoord" | goedgekeurd | r3 Makkmetp: de aanbieder kiest standaarden uit die van de gekozen referentiecomponenten en kan testrapporten toevoegen. "Nog niet akkoord" (r15) gaat over openstaande realisatie-issues. |
| [#94](../../bronnen/github/2026-11-26/issues/94.md) | 95 | gesloten door rubenvdlinde, `Accepted` door automatisering | geen-specificatie | Alleen realisatie (r2); de beschrijving herhaalt het PvE. Eis 95 blijft zoals in het PvE. |
| [#110](../../bronnen/github/2026-11-26/issues/110.md) | sub #72 | ontwikkelaarsverhaal, `Accepted` door automatisering | geen-specificatie | Realisatie; Conduction test zelf (r5). |
| [#24](../../bronnen/github/2026-11-26/issues/24.md) | 29 (Wens) | open, `Refinement` | niet-goedgekeurd | Voorstel van Conduction (r3, "laag" 0–5) zonder besluit; r8 Makkmetp: investering gepauzeerd, geen besluit over de inhoud. |

## Verificatie

- `llmwiki workspace-check`, `lint` en de tests zijn groen; `validate --schema page` is foutloos op `specificaties/` en `bronduidingen/`.
- `manifest.json` noemt de commit van `documentation`, project 17 en 128 issues; elk issue heeft een bestand.
- `dekking.py`: elk issue heeft precies één categorie; elk document heeft een bronduiding; elke specificatie heeft een status. Elk goedgekeurd issue staat in een specificatie. Elke specificatie heeft een bronlink en per aspect van de omschrijving een criterium. Elk criterium dat niet *afgeleid* is, linkt naar een bronduiding; bij een issue bevat die het citaat, bij een document staat het citaat met de paragraaf in het criterium (besluit van de redacteur, 2026-12-01).
- Steekproef door de redacteur: 10 goedgekeurde specificaties en 10 twijfelgevallen tegen GitHub nagelopen. Afgesloten (besluit van de redacteur, 2026-12-03).
