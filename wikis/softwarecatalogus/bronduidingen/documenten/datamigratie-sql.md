---
id: datamigratie-sql
type: bronduiding
document: SQL-scripts van de datamigratie
versie: '2026-11-12'
status: historisch
pve:
- '30'
functiegebied: Data-migratie
bijgewerkt: 2026-12-03
---

# SQL-scripts van de datamigratie

Bron: [SQL-scripts in de privérepository `VNG-Realisatie/Softwarecatalogus-datamigratie`](https://github.com/VNG-Realisatie/Softwarecatalogus-datamigratie/blob/5109415811aa40cd572fb9df24a592db093d6469/sql) (commit `5109415`; toegang alleen voor wie daar rechten op heeft). Geen momentopname in de wiki: de repository bevat persoonsgegevens, ook in commentaar bij de scripts (besluit van de redacteur, 2026-12-02: in deze openbare wiki alleen waarden en waardenlijsten).

## Kern

De scripts lezen de exportdatabase van de huidige catalogus en zetten haar om naar de invoer van de vorige realisatie. Voor de [bijlage met omzettingstabellen](../../specificaties/data-migratie-omzetting.md) tellen de invoerkant (welke tabellen en velden de huidige gegevens bevatten) en de omzettingsregels; het uitvoerformaat telt niet.

## Inhoud

### Invoer (PvE 30)

- **Organisaties** — de nodes gemeente, samenwerking (met de taxonomie van samenwerkingstypen) en leverancier, per node de laatste revisie zonder verwijderde; de deelnemers van samenwerkingen. Vindplaats: `mv_3_organisatie_refresh.sql`.
- **Gebruikers** — de gebruikerstabel met rollen, notificatievoorkeur en de organisaties van de gebruiker. Vindplaats: `organisatie/contactpersoon.sql`, `functions_organisatie.sql`.
- **Pakketten** — de export van pakketten van leveranciers en die van externe pakketten van gemeenten en samenwerkingen. Vindplaats: `mv_1_pakketten_bron_refresh.sql`.
- **Gebruik** — de export van het applicatieportfolio van gemeenten en samenwerkingen. Vindplaats: `mv_2_gebruik_refresh.sql`, `gebruik/gebruik.sql`.
- **Koppelingen** — de export van koppelingen en de nodes van externe componenten en standaardversies. Vindplaats: `mv_4_koppelingen_refresh.sql`, `aanbod/koppeling.sql`.
- **Compliancy** — de export van de ondersteunde standaardversies per pakketversie met testrapport. Vindplaats: `aanbod/compliancy.sql`.

### Omzettingsregels

De regels staan per gegeven en per waarde in de [bijlage](../../specificaties/data-migratie-omzetting.md), met als basis *SQL*.

## Inzichten

- **De scripts zijn niet compleet.** *Afgeleid:* addendum, de beschrijving van de oplossing bij een referentiecomponent, *gemma product reference component*, de meeste velden van *supports* en de datum einde ondersteuning komen niet in de uitvoer voor, hoewel [Bijlage 1.1](pve-bijlage-1-1-2024-10-18.md) of het informatiemodel ze kent.
- **De scripts maken keuzes die gegevens laten vallen.** *Afgeleid:* compliancy en referentiecomponenten van alleen de laatste versie, alleen recent ingelogde gebruikers, geen samenwerkingen zonder type, vier GEMMA-verwijzingen uitgesloten. Voor de nieuwe migratie geldt de specificatie (volledig, zonder verlies).
- **Een deel is testvoorbereiding.** E-mailadressen, achternamen en telefoonnummers worden vervangen door testwaarden; dat is geen omzettingsregel.

## Conflicten

- **Gelijke koppelingen.** De scripts voegen koppelingen samen op richting, pakketten, intermediair en buitengemeentelijke voorziening; [Data-migratie 30](../../specificaties/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) voegt alleen koppelingen samen die in alle gegevens gelijk zijn. De specificatie gaat voor.
- **Referentiecomponenten van gebruik.** De scripts nemen die van de laatst gewijzigde regel; de specificatie alle (*gebruikt voor*). De specificatie gaat voor.

## Ontbrekend en verbeteringen

De open punten staan in de bijlage, sectie *Open vragen*.

## Verantwoording

Status **historisch**: de scripts horen bij de vorige realisatie en stellen niets vast; zij laten zien welke gegevens en waarden er zijn. *Voorstel*, want geen besluit noemt een status. Niet overgenomen: het uitvoerformaat, de gegenereerde sleutels, de opmaak van teksten, adressen en telefoonnummers, en de testvoorbereiding.
