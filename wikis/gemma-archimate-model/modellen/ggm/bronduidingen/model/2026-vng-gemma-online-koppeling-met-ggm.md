---
id: 2026-vng-gemma-online-koppeling-met-ggm
type: bronduiding
model: ggm
bronnen:
- 2026-vng-gemma-online-koppeling-met-ggm
- 2026-vng-gemma-online-modelleren-bedrijfsobjecten-en-ggm
- 2026-vng-specificatie-ggm-gemma-data-uitwisseling
relevant: ja
korte_titel: Koppeling GGM-GEMMA
bijgewerkt: '2026-12-19'
---

# Koppeling met GGM en het modelleren van bedrijfsobjecten

Bron: [tekst](../../../../../../sources/raw/2026-vng-gemma-online-koppeling-met-ggm.md)

Modelleren: [tekst](../../../../../../sources/raw/2026-vng-gemma-online-modelleren-bedrijfsobjecten-en-ggm.md)

Specificatie: [tekst](../../../../../../sources/raw/2026-vng-specificatie-ggm-gemma-data-uitwisseling.md) · [online](https://raw.githubusercontent.com/VNG-Realisatie/GEMMA-GGM-Archi-repository/develop/exports/Specificatie%20GGM-GEMMA%20data-uitwisseling.md)

## Samenvatting

Deze bronduiding duidt de oude methodiek om GEMMA-bedrijfsobjecten uit het GGM af te leiden. Ze staat in drie bronnen. De pagina *Modelleren bedrijfsobjecten en GGM* geeft de uitgangspunten en de opbouw van het model. De pagina *Koppeling met GGM* geeft de stappen na een GGM-release. De *Specificatie GGM-GEMMA data-uitwisseling* geeft de kolommen van de CSV-uitwisseling. De twee pagina's zijn de wikitekst uit de redactieomgeving van GEMMA Online.

**De methodiek.**

- Het GGM wordt ingelezen als data-objecten.
- Een redacteur markeert per data-object of het een bedrijfsobject wordt.
- Een script maakt van elk gemarkeerd data-object een 'schaduw'-bedrijfsobject, met een realisatierelatie. Het neemt de relaties over, behalve die met een data-object dat geen bedrijfsobject is (modelleren, regel 44-45).
- De indeling naar beleidsdomein en Iv3 komt uit het GGM.
- De bedrijfsobjecten zijn ontkoppeld van het GGM: GEMMA mag ze verwijderen, wijzigen of uitbreiden (modelleren, regel 14-18).
- Eigenschappen die het GGM beheert, hebben het voorvoegsel `GGM-`; de GEMMA-kolommen beheert VNG (specificatie, regel 5-10).
- Een object herkent GEMMA aan het `Object ID`, het GGM aan de `GGM-guid` (koppeling, regel 23-26).

**De rol voor de wiki.** De bronnen zijn brontype `model`: ze beschrijven hoe GEMMA met het GGM omgaat, en zijn geen bron voor een claim over een begrip. De wiki volgt deze methodiek voor het GEMMA-GGM-model (plan [GGM 3.0.0 als GEMMA-GGM-model](../../../../plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md)), met drie verschillen:

- de wiki maakt de export in plaats van de jArchi-scripts 1 tot en met 4;
- de wiki maakt geen views;
- een gedeeld sync-script verwijdert wat het GGM niet meer heeft. Dat deed eerst een filter op `GGM-datum-tijd-export` (koppeling, regel 289-296).

De eigenschapsnamen van de specificatie blijven, omdat script 5 de CSV voor het GGM blijft maken.

## Kernbegrippen

| Begrip | Omschrijving in de bron | Andere termen in deze bron | Vindplaats |
|---|---|---|---|
| Markering | de eigenschap van een data-object die vastlegt of er een bedrijfsobject van wordt afgeleid | `archimate-type`, `ArchiMate-type`, Business object, te bepalen | modelleren, regel 39; koppeling, regel 181-207 |
| Schaduw-bedrijfsobject | het bedrijfsobject dat het script afleidt van een gemarkeerd data-object | afgeleid bedrijfsobject | modelleren, regel 44 |
| Beleidsdomein | groep uit het GGM die GEMMA als beleidsdomein aanmerkt, met een aggregatie vanuit een Iv3-taakveld | iv3-domein, `GEMMA type=Beleidsdomein` | koppeling, regel 134-160 en 186-198 |
| Alternate name | een unieke naam voor een bedrijfsobject met een dubbele naam, met het beleidsdomein erachter | alternate-name | modelleren, regel 49; koppeling, regel 230 |
| GGM-guid | het vaste id van een GGM-object, dat beide modellen bewaren | GGM-GUID, GGM-guid-imported | koppeling, regel 23-26; specificatie, regel 34 |

## Relaties

| Van | Werkwoord | Naar | Vindplaats |
|---|---|---|---|
| data-object | realiseert | bedrijfsobject | modelleren, regel 46 |
| Iv3-taakveld | aggregeert | beleidsdomein | koppeling, regel 152 |
| VNG | bepaalt de indeling van | bedrijfs- en data-objecten | koppeling, regel 14 |
| GGM-community | beheert | kolommen met voorvoegsel GGM- | specificatie, regel 6 |

## Relevantie voor de architectuur

- **Bedrijfsobjecten en beleidsdomeinen**: de markering, de afleiding en de indeling zijn de basis van `tools/gemma_ggm.py`.
- **Export**: de mappen en eigenschapsnamen van de specificatie en van script 5 bepalen de vorm van `export/gemma-ggm.archimate`.
- **GEMMA Online**: de twee pagina's worden herschreven naar de werkwijze van de wiki (wiki gemma-online).

## Citaten

> als een data-object gemarkeerd is als … Business object … wordt een 'schaduw' bedrijfsobject aangemaakt. (modelleren, regel 44)

> relaties van het onderliggende data-object worden overgenomen (behalve de relaties met data-objecten die geen bedrijfsobject zijn) (modelleren, regel 45)

> In de basis neemt GEMMA de GGM-definities over als startpunt voor de bedrijfsobjecten. (specificatie, regel 8)
