---
id: ggm-release-terugmeldingen
type: lijst
titel: GGM-releaseterugmeldingen
---

# GGM-releaseterugmeldingen

<!-- Gegenereerd door tools/render.py uit modellen/ggm/release-terugmeldingen.yaml. Wijzig de beoordeling, niet deze pagina. -->

Fouten in een release van het GGM zelf, gevonden bij het inlezen of toetsen van die release, los van de beoordeling van elementen. De bevindingen uit de beoordeling staan in de [GGM-terugmeldingen](terugmeldingen.md).

## Terugmeldingen

### Release 3.0.0

#### Tekst

Een definitie, toelichting of andere tekst hoort bij een ander objecttype of is onjuist.

| # | Entiteit | Bevinding |
|---|---|---|
| 1 open | Graf (`EAID_6BFD3FD3_09C7_43c0_A9B0_A2A11DD0764F`) | **GGM:** de tag Toelichting van Graf luidt: 'Omvat eigen personeel (arbeidsovereenkomst) en externen (inhuurovereenkomst). Specialisatie van Medewerker uit het RGBZ; de identificatie, de geslachtsaanduiding en de data van in- en uitdiensttreding worden daarvan geërfd. De huidige definitie luidt: de contractuele wederpartij van de werkgever bij de arbeidsovereenkomst.' Dezelfde toelichting staat bij 504 objecttypen in Beheer Openbare Ruimte, alle met herkomst IMBOR 2025 (CROW), zoals Straatmeubilair, Constructie en Geo-object, en bij Werknemer in HR.<br><br>**Bevinding:** de tekst beschrijft Werknemer (HR, EAID_BBBB63AC_B546_409b_B6D4_53DB561253B7), een persoon die op grond van een aanstellingscontract werkzaamheden verricht voor de organisatie. Bij Graf ('Plaats ten behoeve van lijk- en/of asbezorging', een specialisatie van Straatmeubilair uit IMBOR 2025) en de andere IMBOR-objecttypen is hij onjuist. Waarschijnlijk is de toelichting van Werknemer bij het inlezen van IMBOR 2025 in alle nieuwe klassen terechtgekomen. In de XMI staat hij als memo-waarde (na #NOTES#) in de tag Toelichting.<br><br>**Voorstel:** de toelichting bij de 504 IMBOR-objecttypen leegmaken of vervangen door hun eigen toelichting uit IMBOR 2025, en bij Werknemer laten staan. |

## Status

open → gemeld → opgelost of afgewezen (met reden).
