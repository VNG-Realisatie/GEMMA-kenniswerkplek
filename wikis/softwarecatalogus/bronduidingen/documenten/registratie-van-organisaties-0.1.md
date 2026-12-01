---
id: registratie-van-organisaties-0.1
type: bronduiding
document: Registratie van organisaties
versie: '0.1'
status: concept
pve:
- '63'
- '66'
raakt_ook:
- '64'
- '65'
- '67'
functionaliteitgroep: Organisatie
bijgewerkt: 2026-12-01
---

# Registratie van organisaties 0.1

Bron: [document in de momentopname](../../bronnen/documenten/registratie-van-organisaties-0.1/Registratie_van_organisaties_0.1.md) · [manifest](../../bronnen/documenten/registratie-van-organisaties-0.1/manifest.json) · [SharePoint](https://vvng.sharepoint.com/:w:/r/sites/SoftwareCatalogus/_layouts/15/Doc.aspx?sourcedoc=%7B51291E88-AF69-4B4A-8232-91BA9800E168%7D&file=Registratie_van_organisaties_0.1.docx)

Status **concept**: opgesteld door de product owner en de architect, in ontwikkeling. De inhoud wordt volledig overgenomen, met status *voorgesteld*, en kan nog wijzigen.

## Eisen in het PvE

Het document noemt zelf PVE-063 en PVE-066 (§1). Het raakt ook 64, 65 en 67.

- PvE 63 · Aanbod-beheerder · Leverancier, Gemeente, Samenwerkingsverband: "Als aanbod-beheerder wil ik zelf mijn organisatiegegevens in concept kunnen registreren, zodat mijn aanmelden snel en zonder fouten afgehandeld kan worden." Opmerking in het PvE: "Zelfde functionaliteit die nodig is voor gemeenten".
- PvE 64 · Functioneel beheerder: een overzicht van organisaties met de status 'concept' (geregistreerd door aanbod- of gebruik-beheerders), om ze te fiatteren, wijzigen of samenvoegen.
- PvE 65 · Functioneel beheerder: organisaties met al hun relaties samenvoegen na een herindeling of overname.
- PvE 66 · Functioneel beheerder: nieuwe gemeenten, samenwerkingsverbanden en leveranciers aanmaken, "inclusief de bijbehorende gebruikersaccounts".
- PvE 67 · Gebruik-beheerder · Gemeente, Samenwerkingsverband: een aanbieder registreren die nog niet bestaat; voorbeeld: een gemeente voert een open source community op als aanbieder.

## Wat het document vastlegt

**PvE 63, aanmelden door een aanbieder (gewijzigd)**

- Eén formulier voor alle organisatietypen; aanbieders kiezen uit Leverancier, Community, Vereniging of stichting, met deelname als aanbieder aan (§5).
- Gemeente en Samenwerking zijn niet beschikbaar voor zelfregistratie, ook niet als ze aanbieder willen zijn; de beperking wordt in het formulier en bij de verwerking gecontroleerd (§5). Dit wijkt af van het PvE, dat 63 ook voor gemeenten en samenwerkingsverbanden bedoelt: zie Conflicten.
- Proces: eerst controleren of de organisatie bestaat; na indienen status *Ter beoordeling*; functioneel beheer controleert gegevens, type en dubbele registraties en activeert (§6).
- Bij ontbrekende gegevens na goedkeuring: een overzicht aan de contactpersoon, een herinnering, en na nog twee weken inactief (§6, stap 7).

**PvE 64, beoordelen (gewijzigd)**

- Statussen *Concept*, *Ter beoordeling*, *Actief*, *Inactief* (§8). Een aanmelding staat bij functioneel beheer *Ter beoordeling*, niet *concept* zoals in het PvE; *Concept* is een registratie die nog niet volledig of niet ingediend is.
- Onvolledige registraties kunnen als concept worden bewaard en verwijderd (§6, §9).

**PvE 66, opvoeren door functioneel beheer (gewijzigd)**

- Functioneel beheer gebruikt hetzelfde formulier, kan alle typen kiezen en legt bij gemeenten en samenwerkingen de deelname vast (§5, §6).
- Gebruikersaccounts en rollen vallen buiten het document (§1, §4); het PvE vraagt ze wel.

**Aanvullend (geen eigen PvE-eis)**

- Vijf organisatietypen met definities en wie ze registreert, en het onderscheid tussen community en samenwerking (§2).
- Programma, project en open source zijn geen organisatietype; de relatie met een programma is een label bij een product (§1).
- Deelname als aanbieder, afnemer of beide, los van het type; een bestaande gemeente of samenwerking wordt aanbieder zonder nieuwe registratie, met behoud van type en ID (§3, §6).
- Gegevens: naam, type, deelname, website, algemeen e-mailadres en aanspreekpunt verplicht; beschrijving en logo optioneel; intern uniek ID; geen KvK- of ander extern nummer (§4).
- Aanspreekpunt los van de organisatiegegevens; later meerdere gebruikers per organisatie; een wissel van aanspreekpunt geeft geen nieuwe registratie (§4).
- Aanvullende vragen per organisatietype (§4).
- 23 acceptatiecriteria (§9), letterlijk over te nemen in de specificaties.

## Conflicten

| Onderwerp | Document | Andere bron | Rangorde |
|---|---|---|---|
| Zelfregistratie gemeente en samenwerking | Niet mogelijk; alleen functioneel beheer (§5) | PvE 63 (baseline): ook voor gemeenten en samenwerkingsverbanden. [#139](../../bronnen/github/2026-11-26/issues/139.md) r11 (Makkmetp): bij Samenwerking "De samenwerking niet gevonden? Vul dan het aanmeldformulier in." | Document gaat boven het issue; afwijking van de baseline voorleggen |
| Aanbieder registreren door een gemeente | Alleen de aanbieder zelf of functioneel beheer (§2, §5) | PvE 67 (baseline): een gebruik-beheerder registreert een aanbieder, bijvoorbeeld een open source community. [#143](../../bronnen/github/2026-11-26/issues/143.md) r3 (rubenvdlinde): plaatsvervangend registreren door een ingelogde gemeente | Document noemt PvE 67 niet; voorleggen |
| Status van een nieuwe aanmelding | *Ter beoordeling* (§8) | PvE 64: status 'concept'. [#140](../../bronnen/github/2026-11-26/issues/140.md) r4 (rubenvdlinde): *Concept*, *Actief*, *Deactief* | Document gaat boven het issue; naamgeving wijkt af van de baseline |
| Definitie community | Ook leveranciers en anderen kunnen deelnemen (§2) | [#139](../../bronnen/github/2026-11-26/issues/139.md) r11 (Makkmetp): "een samenwerkingsverband van gemeenten die gezamenlijk applicaties (door)ontwikkelen" | Document gaat boven het issue |
| Bron van gemeenten | Functioneel beheer voert gemeenten op (§6) | [#142](../../bronnen/github/2026-11-26/issues/142.md) r2 (rubenvdlinde): overheidsorganisaties ophalen uit TOOI | Document gaat boven het issue; TOOI is een idee |
| Organisatietypen | Vijf, met Vereniging of stichting (§2) | [#142](../../bronnen/github/2026-11-26/issues/142.md) r5 (rubenvdlinde): Leverancier, Gemeente, Samenwerking, Community | Document gaat boven het issue |

## Bevestigd door de issues

- Geen KvK-koppeling; een aanmelding komt als concept binnen en een beheerder accepteert haar: [#139](../../bronnen/github/2026-11-26/issues/139.md) r5 (Makkmetp), document §4 en §6.
- Toelichting per organisatietype in het formulier: [#139](../../bronnen/github/2026-11-26/issues/139.md) r11 (Makkmetp), document §9.
- Gemeenten registreren zich niet zelf ("Gemeenten zijn al geregistreerd"): [#139](../../bronnen/github/2026-11-26/issues/139.md) r11 (Makkmetp), document §5.
- Deelname Aanbieder/Afnemer als keuze, geen OIN: [#142](../../bronnen/github/2026-11-26/issues/142.md) r5 (rubenvdlinde), document §3 en §4.

## Open vragen

- **Verplichte gegevens bij indienen** — §6 stap 3 noemt minimaal naam en aanspreekpunt; §4 maakt ook website en algemeen e-mailadres verplicht; §8 staat indienen pas toe als de verplichte gegevens er zijn; §9 noemt vóór activering naam, type, deelname en aanspreekpunt, zonder website en e-mailadres.
- **Ontbrekende gegevens na goedkeuring** — §6 stap 7 gaat uit van ontbrekende gegevens bij goedkeuring, terwijl §8 indienen pas toestaat met alle verplichte gegevens. Welke gegevens kunnen dan nog ontbreken? De termijn is "x-periode".
- **Afwijzen** — Wat gebeurt er als functioneel beheer een aanmelding afwijst, en hoort de aanmelder dat?
- **Meldingen** — Krijgt functioneel beheer een signaal bij een nieuwe aanmelding ([#139](../../bronnen/github/2026-11-26/issues/139.md) r5, vraag van Makkmetp), en krijgt de aanmelder een bevestiging bij indienen en bij goedkeuring ([#139](../../bronnen/github/2026-11-26/issues/139.md) r11)?
- **Bestaande organisatie** — Hoe ziet een aanmelder dat de organisatie al bestaat, en hoe gaat de verwijzing naar het bestaande aanspreekpunt (§6)?
- **Samenvoegen** (PvE 64 en 65) — Het document beschrijft het samenvoegen van dubbele registraties of na een herindeling of overname niet. [#141](../../bronnen/github/2026-11-26/issues/141.md) r4 heeft een idee van Conduction (historisch).
- **Inactief en publiceren** — Kan een inactieve organisatie weer actief worden, en is een inactieve organisatie nog zichtbaar ([#140](../../bronnen/github/2026-11-26/issues/140.md) r5, vraag van Makkmetp)?
- **Verwijderen** — §9 staat het verwijderen van concepten toe; wie mag dat, en geldt het ook voor de aanbieder zelf?
- **Gebruikersaccounts** — PvE 66 vraagt accounts bij het aanmaken; het document werkt ze afzonderlijk uit (§4).
- **Aanvullende vragen** — Welke vragen per organisatietype nodig zijn, stelt het document nog niet vast (§4).
- **Begrippen** — §6 stap 7 spreekt van *contactpersoon*, de rest van het document van *aanspreekpunt*.
- **Informatiemodel** — Het document verwijst naar het informatiedomein organisatie in de Softwarecatalogus-Archi-repository; die staat niet in de momentopname.
