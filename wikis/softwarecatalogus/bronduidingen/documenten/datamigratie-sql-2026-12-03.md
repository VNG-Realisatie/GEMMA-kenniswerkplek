---
id: datamigratie-sql-2026-12-03
type: bronduiding
document: SQL-scripts van de datamigratie
versie: '2026-12-03'
status: historisch
pve:
- '30'
functiegebied: Data-migratie
bijgewerkt: 2026-12-03
---

# SQL-scripts van de datamigratie

Bron: [SQL-scripts](../../bronnen/documenten/datamigratie-sql-2026-12-03/sql/) · [README](../../bronnen/documenten/datamigratie-sql-2026-12-03/README.md) · [manifest](../../bronnen/documenten/datamigratie-sql-2026-12-03/manifest.json) · [GitHub](https://github.com/VNG-Realisatie/Softwarecatalogus-datamigratie/tree/6a69ce8acaa1e72122d219543132925a7cec2540) (privérepository; toegang alleen voor wie daar rechten op heeft). De momentopname bevat geen gegevens uit de catalogus, en namen en e-mailadressen in de scripts zijn verwijderd (besluit van de redacteur, 2026-12-03).

## Kern

De scripts lezen de exportdatabase van de huidige catalogus en zetten haar om naar de invoer van de vorige realisatie. Voor de [bijlage met omzettingstabellen](../../specificaties/data-migratie/data-migratie-omzetting.md) tellen de invoerkant (welke tabellen en velden de huidige gegevens bevatten) en de omzettingsregels; het uitvoerformaat telt niet.

## Inhoud

### Invoer (PvE 30)

- **Organisaties** — de nodes gemeente, samenwerking (met de taxonomie van samenwerkingstypen) en leverancier, per node de laatste revisie zonder verwijderde; de deelnemers van samenwerkingen. Vindplaats: [mv_3_organisatie_refresh.sql](../../bronnen/documenten/datamigratie-sql-2026-12-03/sql/mv_3_organisatie_refresh.sql).
- **Gebruikers** — de gebruikerstabel met rollen, notificatievoorkeur en de organisaties van de gebruiker. Vindplaats: [organisatie/contactpersoon.sql](../../bronnen/documenten/datamigratie-sql-2026-12-03/sql/organisatie/contactpersoon.sql), [functions_organisatie.sql](../../bronnen/documenten/datamigratie-sql-2026-12-03/sql/functions_organisatie.sql).
- **Applicaties** — de export van applicaties van leveranciers en die van externe applicaties van gemeenten en samenwerkingen. Vindplaats: [mv_1_pakketten_bron_refresh.sql](../../bronnen/documenten/datamigratie-sql-2026-12-03/sql/mv_1_pakketten_bron_refresh.sql).
- **Gebruik** — de export van het applicatieportfolio van gemeenten en samenwerkingen. Vindplaats: [mv_2_gebruik_refresh.sql](../../bronnen/documenten/datamigratie-sql-2026-12-03/sql/mv_2_gebruik_refresh.sql), [gebruik/gebruik.sql](../../bronnen/documenten/datamigratie-sql-2026-12-03/sql/gebruik/gebruik.sql).
- **Koppelingen** — de export van koppelingen en de nodes van externe componenten en standaardversies. Vindplaats: [mv_4_koppelingen_refresh.sql](../../bronnen/documenten/datamigratie-sql-2026-12-03/sql/mv_4_koppelingen_refresh.sql), [aanbod/koppeling.sql](../../bronnen/documenten/datamigratie-sql-2026-12-03/sql/aanbod/koppeling.sql).
- **Compliancy** — de export van de ondersteunde standaardversies per pakketversie met testrapport. Vindplaats: [aanbod/compliancy.sql](../../bronnen/documenten/datamigratie-sql-2026-12-03/sql/aanbod/compliancy.sql).

### Omzettingsregels

De regels staan per gegeven en per waarde in de [bijlage](../../specificaties/data-migratie/data-migratie-omzetting.md), met als basis *SQL*.

## Inzichten

- **De scripts zijn niet compleet.** *Afgeleid:* addendum, de beschrijving van de oplossing bij een referentiecomponent, de meeste velden van *supports* en de datum einde ondersteuning komen niet in de uitvoer voor, hoewel [Bijlage 1.1](pve-bijlage-1-1-2024-10-18.md) of het informatiemodel ze kent.
- **De scripts maken keuzes die gegevens laten vallen.** *Afgeleid:* compliancy en referentiecomponenten van alleen de laatste versie, alleen gebruikers die in de laatste 3 jaar inlogden (`organisatie/contactpersoon.sql`), geen samenwerkingen zonder type, vier GEMMA-verwijzingen uitgesloten. Voor de nieuwe migratie geldt de specificatie (volledig, zonder verlies); de grens van 3 jaar voor accounts is overgenomen, gerekend vanaf de definitieve migratie. *gemma product reference component* gebruiken de scripts niet; zij gaat niet mee (besluit van de redacteur, 2026-12-03).
- **Een deel is testvoorbereiding.** E-mailadressen, achternamen en telefoonnummers worden vervangen door testwaarden; dat is geen omzettingsregel.

## Conflicten

- **Gelijke koppelingen.** De scripts voegen koppelingen samen op richting, applicaties, intermediair en buitengemeentelijke voorziening; [Data-migratie 30](../../specificaties/data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) voegt alleen koppelingen samen die in alle gegevens gelijk zijn. De specificatie gaat voor.
- **Referentiecomponenten van gebruik.** De scripts nemen die van de laatst gewijzigde regel; de specificatie alle (*gebruikt voor*). De specificatie gaat voor.

## Ontbrekend en verbeteringen

De open punten staan in de bijlage, sectie *Open vragen*.

## Verantwoording

Status **historisch**: de scripts horen bij de vorige realisatie en stellen niets vast; zij laten zien welke gegevens en waarden er zijn. De bijlage geldt, de scripts zijn alleen een vindplaats (besluit van de redacteur, 2026-12-03). Niet overgenomen: het uitvoerformaat, de gegenereerde sleutels, de opmaak van teksten, adressen en telefoonnummers, en de testvoorbereiding.
