---
id: 2026-ggm-releasenotes-3-0-0
type: bronduiding
model: ggm
bronnen:
- 2026-ggm-releasenotes-3-0-0
- 2026-ggm-wijzigingen-3-0-0
relevant: ja
korte_titel: GGM 3.0.0 releasenotes
bijgewerkt: '2026-12-18'
---

# Releasenotes GGM 3.0.0

Bron: [tekst](../../../../../../sources/raw/2026-ggm-releasenotes-3-0-0.md) · [online](https://raw.githubusercontent.com/Gemeente-Delft/Gemeentelijk-Gegevensmodel/v3.0.0/v3.0.0/Releasenotes.md)

Wijzigingslog: [tekst](../../../../../../sources/raw/2026-ggm-wijzigingen-3-0-0.md) · [online](https://raw.githubusercontent.com/Gemeente-Delft/Gemeentelijk-Gegevensmodel/v3.0.0/v3.0.0/GGM_Changes.md)

## Samenvatting

De releasenotes (regel 1-299) beschrijven wat er in GGM 3.0.0 (2026-12-16) is veranderd ten opzichte van 2.5.1; het wijzigingslog *GGM_Changes.md* geeft dezelfde wijzigingen per package, klasse, attribuut en enumeratiewaarde. Ze verklaren de verschillen tussen de twee releases van het [GGM](2026-vng-ggm-3-0-0.md) die `tools/ggm.py` leest; voor een claim over een entiteit blijft het model zelf de bron.

**Wat inhoudelijk verandert.**

- **MIM als basis** (releasenotes, regel 38-56). Eén EA-bestand met MIM-stereotypen, -tags en -datatypen. Ruim 3.000 attributen kregen een MIM-datatype; 152 verkeerde datatypen zijn gecorrigeerd. Drie relaties naar een enumeratie zijn attributen geworden, waaronder *Heffing.soort*.
- **IMBOR 2025** (regel 58-102). Het deel Beheer openbare ruimte volgt IMBOR 2025 van CROW: de beheerobjecten onder *Geo-object*, gesnoeid tot klassen met eigen attributen, met 426 relaties. Het oude *Geo-Object* heet nu *IMGeo-object*. Hierdoor kwamen onder meer *Graf* en *Urnengraf* in het GGM, als beheerobject in Beheer Openbare Ruimte.
- **Proposals** (regel 104-176): Meldingen Openbare Ruimte (*AanvraagOfMelding* krijgt behandelaar, team, prioriteit en normtijd), Samenwerkomgeving, kostenverdeling, RGS en inkooporderregels in Financiën, leges via de algemene heffingen (*Heffing*, *Heffinggrondslag*, *Heffingsverordening*, *Factuur*), aanstelling en inzet in HR (*Dienstverband* heet *Arbeidsovereenkomst*) en zwembaden in Sport.
- **Opgeschoond** (regel 178-218): opgeloste issues, hersteld GUID's (elk attribuut heeft er nu een), 20 verbeterde definities, vier lege klassen vervallen, de GEMMA-gegevens bij objecttypen en relaties bijgewerkt naar de GEMMA-GGM-uitwisseling van 2026-12-16.
- **Bekende beperkingen en open issues** (regel 275-299), onder meer #38 (dubbele objecttypen in Archief en BAG) en #39 (GEMMA-export automatisch inlezen).

## Kernbegrippen

| Begrip | Omschrijving in de bron | Andere termen in deze bron | Vindplaats |
|---|---|---|---|
| IMBOR 2025 | het informatiemodel beheer openbare ruimte van CROW, dat het deel Beheer openbare ruimte vervangt | Model IMBOR | releasenotes, regel 58-73 |
| Beheerobject | generalisatie van elk IMBOR-beheerobject in het GGM, met 34 beheergegevens; bewuste afwijking van IMBOR 2025 | | releasenotes, regel 89-93 |
| IMGeo-object | de oude *Geo-Object* in Model Beheer Openbare Ruimte, hernoemd | Geo-Object | releasenotes, regel 99-100 |
| Heffing | loopt nu ook voor leges, met opgegeven en vastgesteld aantal en een factuurregel | leges | releasenotes, regel 148-157 |

## Relaties

| Van | Werkwoord | Naar | Vindplaats |
|---|---|---|---|
| Heffing | wordt in rekening gebracht op | Factuurregel | releasenotes, regel 154 |
| AanvraagOfMelding | heeft behandelaar | Medewerker | releasenotes, regel 115-116 |
| AanvraagOfMelding | heeft behandelend team | OrganisatorischeEenheid | releasenotes, regel 115-116 |
| Geo-object | is een (generalisatie) | Beheerobject | releasenotes, regel 89-90 |

## Relevantie voor de architectuur

- **Matches.** Geen gematchte GUID is verdwenen. Van de gematchte entiteiten veranderden alleen *Heffing* (nieuwe definitie: ook leges voor één zaak; attributen aantalOpgegeven, aantalVastgesteld, soort), *Heffingsverordening* (geldigheidsdatums) en de toelichting van *VerblijfadresIngeschrevenNatuurlijkPersoon*.
- **Terugmeldingen.** Geen van de terugmeldingen is in deze release opgelost: de entiteiten en definities waarover ze gaan zijn gelijk gebleven, ook de tikfout in *Gemeentebegrafenis*. Voor de hiaten Grafrecht, Akte van de burgerlijke stand, Bezwaarschrift en Stempas is er geen nieuwe entiteit.
- **Graf.** Het GGM kent nu *Graf* ('Plaats ten behoeve van lijk- en/of asbezorging', attributen juridische status en verschijningsvorm) en *Urnengraf*, uit IMBOR 2025 in Beheer Openbare Ruimte; *Graf* is een specialisatie van *Straatmeubilair* (omzetting, `relations`). Dat raakt de match van het data-object Graf en terugmelding 3 (hiaat); de beoordeling ervan is een besluit in de workflow, niet in deze bronduiding.

## Citaten

> "Het GGM houdt haar, omdat ze de beheerobjecten verbindt met de objecten uit IMGeo" (releasenotes, regel 92)

> "De leges bij een vergunning lopen nu via de algemene heffingen." (releasenotes, regel 150)
