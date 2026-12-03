# Plan: conceptueel informatiemodel gemeenten

## Context

VNG levert bij de gunning het conceptueel informatiemodel gemeenten, een conceptueel informatiemodel zoals het GIV (CIM SWC): hoe gemeenten het GIV gebruiken, in entiteiten, relaties, attributen en waardenlijsten. De leverancier zet het om naar het GIV, breidt het GIV uit voor de sector gemeenten en maakt het logische en technische model ([API en informatiemodel 93](../specificaties/api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel)). Nu staan de entiteiten en relaties in het Archi-model, en de definities, een deel van de attributen en de waardenlijsten op [Informatiemodel](../specificaties/informatiemodel.md), dat zegt niet volledig te zijn. Doel: een volledig, consistent model dat de leverancier zonder de bronnen begrijpt.

## Besluiten van de redacteur

- VNG levert het conceptueel informatiemodel gemeenten; de leverancier maakt de omzetting naar het GIV en het logische en technische model (2026-12-03).
- Geen metamodel zoals MIM: te gedetailleerd. Inhoud beperkt tot entiteiten, relaties, attributen en waardenlijsten (2026-12-03).
- Het Archi-model blijft leidend voor entiteiten en relaties; de attributen en waardenlijsten staan in YAML erbovenop (2026-12-03).
- Grens tussen informatiemodel en eisen: zie [Specificaties, Informatiemodel](../docs/specificaties.md#informatiemodel) (2026-12-03).
- Bronnen voor de attributen: de documentatie van het Archi-model, `informatiemodel.md`, het GIV, de specificaties en Bijlage 1.1; het GIV, de specificaties en Bijlage 1.1 voor zover beschikbaar (2026-12-03).
- Wat de leverancier krijgt: per entiteit de definitie en een attributentabel, een diagram, de waardenlijsten met beginwaarden en beheerder, de afwijkingen van het GIV met reden, de omzetting vanuit de huidige catalogus en de YAML, voor zover beschikbaar (2026-12-03).

## Opzet

```text
wikis/softwarecatalogus/
├── informatiemodel/<informatiedomein>.yaml   bron: per entiteit de attributen, per waardenlijst de waarden
├── tools/informatiemodel.py                  skelet uit het Archi-model, renderen, dekking
└── specificaties/informatiemodel.md          gegenereerd uit de YAML; niet met de hand bewerken
```

Voorstel voor de velden (in blok 1 voor te leggen):

- Entiteit: naam, Archi-id, definitie, bron, andere termen (met de GIV-term als hint voor de leverancier), specialisatie van.
- Attribuut: naam, definitie, functioneel type (tekst, getal, bedrag, datum, ja/nee, URL, e-mailadres, telefoonnummer, document, waardenlijst, open), kardinaliteit (code), waardenlijst, groep, regel (met zo nodig een link naar een eis), afgeleid (waaruit), bron.
- Relatie: naam en Archi-id; van, naar en hoeveel komen uit het Archi-model, de YAML voegt alleen hoeveel en een definitie toe waar het model ze mist.
- Waardenlijst: naam, beheer (functioneel beheerder of GEMMA), af of niet af, waarden met definitie.

## Werkwijze: blokken

| Blok | Wat | Denkniveau | Redacteur |
|---|---|---|---|
| 1 | YAML-formaat; `tools/informatiemodel.py` met tests: skelet uit de omzetting (json) van het Archi-model, renderen naar `informatiemodel.md`, dekking in twee richtingen (elk data-object van de informatiemodelviews een entiteit of waardenlijst, en omgekeerd); de huidige inhoud van `informatiemodel.md` zonder verlies overzetten | middel | keurt het formaat en de gerenderde pagina |
| 2 | Attributen aanvullen uit de vijf bronnen, met de bron per attribuut; wat geen bron uitwerkt, is *open* | middel | — |
| 3 | Beslisronde: de vier gegevens die nu "gegeven of gedrag" heten (Laatste inlog, Logging van rechten, Bronsysteem, Onvolledig); zichtbaarheidsregels in de huidige definities (IBP-risicoanalyse, Interne notitie, Overeenkomst) naar [Toegangsbeveiliging](../specificaties/toegangsbeveiliging.md) volgens de grensregel; verplichtheid en hoeveel waar geen bron iets zegt; de waardenlijsten die niet af zijn; de attributen met *Open: overnemen?* (alleen GIV); de kardinaliteiten met `?` en *open*; wie de statuslijsten beheert (Registratiestatus, Overnamestatus, Bevestigingsstatus hebben een vaste werking, terwijl de functioneel beheerder elke lijst buiten de GEMMA beheert) | hoog | beslist; vragen voor de product owner in `todo.md` |
| 4 | Toets: elk gegeven in een acceptatiecriterium, in de API's 104–107 en in de AMEFF-export heeft een tegenhanger met dezelfde naam; het model is klaar om vast te stellen | hoog | eindreview |

Daarna: de stand vaststellen ([todo](../todo.md), *Stand vaststellen bij de gunning*) en de bijlage met omzettingstabellen voor Data-migratie ([todo](../todo.md)). Na elk blok wordt `handoff.md` bijgewerkt.

## Verificatie

- `tools/informatiemodel.py` meldt geen verschil tussen het Archi-model en de YAML; de tests zijn groen.
- `llmwiki lint` en `validate --schema page` op `specificaties/informatiemodel.md` zijn foutloos.
- Na blok 1 is de gerenderde pagina inhoudelijk gelijk aan de huidige: elk begrip, elke bron en elke andere term staat er nog.
