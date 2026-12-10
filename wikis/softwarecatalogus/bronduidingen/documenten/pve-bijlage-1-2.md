---
id: pve-bijlage-1-2
type: bronduiding
document: Bijlage 1.2 - Programma van eisen
status: baseline
bijgewerkt: 2026-12-03
---

# Programma van eisen (Bijlage 1.2)

Bron: [PvE in de momentopname](../../bronnen/github/2026-12-03b/pve/Bijlage%201.2%20-%20Programma%20van%20eisen.md) · [xlsx](../../bronnen/github/2026-12-03b/pve/Bijlage%201.2%20-%20Programma%20van%20eisen.xlsx) · [manifest](../../bronnen/github/2026-12-03b/manifest.json) · [GitHub](https://github.com/VNG-Realisatie/Softwarecatalogus/blob/a6ad665dbc763c0dff38a641fca790fe45951440/docs/aanbesteding/Bijlage%201.2%20-%20Programma%20van%20eisen.xlsx)

## Kern

Het PvE is de baseline van elke specificatie: 108 eisen (ID 1–107 en 12a), elk een user story van een rol, ingedeeld in functionaliteitgroepen. Het wijzigt nooit, maar is niet volledig: het geeft geen acceptatiecriteria, en voortschrijdend inzicht staat in de documenten, het Archi-model en de issues. Een specificatie citeert de PvE-tekst in de eerste rij van haar tabel (`PvE <nr>`); een acceptatiecriterium dat uit die tekst volgt, eindigt met *(PvE <nr>)* als link naar deze bronduiding (besluit van de redacteur, 2026-12-01).

## Inhoud

Per eis de kolommen: (Non) Functional, ID, Functionaliteitgroep, Functionaliteit, Rol, Organisatie, Prioriteit, User story, Gerelateerde stories, Opmerking, In huidige swc en Reden Eis. Opmerking en Reden Eis zijn zelden gevuld (29, 49, 58; 63, 80, 89), In huidige swc bij zeven eisen.

| Functionaliteitgroep | ID | Prioriteit |
|---|---|---|
| Aanbod | 1–10 | Eis |
| Aanbod en gebruik wensen | 11–20, met 12a | Eis en Wens |
| Aanbod wensen | 21 | Wens |
| Beheren content en configuratie | 22–24 | Eis |
| Beheren content en configuratie wensen | 25–27 | Wens |
| Commen Ground wensen | 28–29 | Wens |
| Data-migratie | 30 | Eis |
| Gebruik | 31–42 | Eis |
| Gebruik wensen | 43–46 | Wens |
| GT inkoop wensen | 47–48 | Wens |
| IBD wensen | 49–61 | Wens |
| Management informatie | 62 | Eis |
| Organisatie | 63–71 | Eis |
| Referentiearchitectuur | 72–77 | Eis |
| Toegangsbeveiliging | 78–84 | Eis |
| Toegangsbeveiliging wensen | 85 | Wens |
| Niet-functioneel: API, Betrouwbaarheid, Bruikbaarheid, Informatiebeveiliging, Informatiemodel, Mail, Onderhoudbaarheid, Overdraagbaarheid, Toegankelijkheid, Werkwijze | 86–103 | Eis en Wens |
| API's | 104–107 | Eis, Wens en Could have |

Totaal: 90 functioneel en 18 niet-functioneel; 66 Eis, 40 Wens, 2 Could have (106, 107).

## Inzichten

- Rol en organisatie zijn in het PvE met elkaar verweven (aanbod-beheerder bij Leverancier, Gemeente, Samenwerkingsverband); de specificaties scheiden organisatietype, deelname en gebruikersrol ([Begrippen](../../specificaties/informatiemodel%20en%20begrippen/begrippen.md)).
- De kolom Organisatie is vrije tekst ("Gemeenten, publiek", "Geïnteresseerde organisatie"), geen waardenlijst.
- De namen van functionaliteitgroepen worden letterlijk overgenomen, ook *Commen Ground*.
- De API's (104–107) staan na de niet-functionele eisen en zijn functioneel; het Archi-model kent de vier API's, maar niet de eisen 104–107 ([#85](../issues/85.md); [Archi-model](../modellen/softwarecatalogus-archi-2026-12-03b.md#apis)).

## Conflicten

Geen binnen het PvE. Waar een andere bron een eis wijzigt, staat het conflict bij die specificatie.

## Ontbrekend en verbeteringen

- Geen acceptatiecriteria; de specificaties leiden ze af uit de user story of nemen ze over uit andere bronnen.
- Twee prioriteitsschalen: Eis/Wens en *Could have* (106, 107); zie de handoff, punt 42.
- ID 12a breekt de nummering.

## Verantwoording

Status **baseline** (AGENTS.md van de wiki, Bronnen wegen). Momentopname uit `VNG-Realisatie/Softwarecatalogus`, branch `documentation`, commit `a6ad665`, opgehaald 2026-11-26 met `tools/ophalen.py`. De bladen Sheet1 en Sheet2 van de xlsx zijn hulplijsten (functionaliteiten van de wensgroepen en namen van de niet-functionele groepen) en zijn niet als eis overgenomen.
