---
id: 2026-vng-bedrijfsobjectenwiki-bedrijfsobjecten
type: bronduiding
model: ggm
bronnen:
- 2026-vng-bedrijfsobjectenwiki-bedrijfsobjecten
- 2026-vng-bedrijfsobjectenwiki-entiteitendekking
relevant: ja
korte_titel: Bedrijfsarchitectuur-wiki
bijgewerkt: '2026-12-19'
---

# Bedrijfsarchitectuur-wiki: bedrijfsobjecten en entiteitendekking

Bron: [tekst](../../../../../../sources/raw/2026-vng-bedrijfsobjectenwiki-bedrijfsobjecten.md)

Entiteitendekking: [tekst](../../../../../../sources/raw/2026-vng-bedrijfsobjectenwiki-entiteitendekking.md)

## Samenvatting

De Bedrijfsarchitectuur-wiki (VNG-Realisatie/GEMMA-GGM-bedrijfsobjectenwiki) is een eerdere werkplaats van het GEMMA-team. Daarin zijn bedrijfsobjecten uit bronnen afgeleid, met een toets op BO-criteria en een match op het GGM. Twee delen zijn als bron opgenomen, elk als letterlijke samenvoeging van de bestanden op commit b9fd6da:

- de bedrijfsobjectpagina's: frontmatter met de GGM-match (`ggm_guid`, beleidsdomein, duplicaten) en de secties *BO-criteria toetsing*, *GGM-bron*, *Relaties* en *Bronnen*;
- de entiteitendekking: per beleidsdomein per GGM-entiteit of zij een eigen BO heeft, een BO ondersteunt (*beschrijft X*, met een entiteitstype als classificatie, detail of onderdeel), geen BO bereikt, of *n.v.t.* is.

De analyse gaat over een GGM-release van vóór 3.0.0. Een entiteit uit 3.0.0 vind je via de GGM-guid (BO-pagina's) of via naam en beleidsdomein (entiteitendekking).

**De rol voor de wiki.** De bron is brontype `overig`. Ze is een van de drie bronnen voor de markering van GGM-entiteiten in het GEMMA-GGM-model (plan [GGM 3.0.0 als GEMMA-GGM-model](../../../../plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md)):

- een BO-pagina met de guid telt als BO;
- *beschrijft X* (ondersteunend) en *n.v.t.* tellen als geen BO;
- *geen BO bereikbaar* zegt niets.

Een begrip in deze wiki onderbouwt de bron niet: daarvoor gelden de bronnen van de wiki zelf.

## Kernbegrippen

| Begrip | Omschrijving in de bron | Andere termen in deze bron | Vindplaats |
|---|---|---|---|
| BO-criteria | toets van een begrip op herkenbaarheid met eigen registratie, meervoud, eigen levenscyclus en relaties binnen het domein | 6/6 criteria | bedrijfsobjecten, sectie *BO-criteria toetsing* per pagina, bijvoorbeeld regel 53 |
| Ondersteunend aan BO | een GGM-entiteit die een bedrijfsobject beschrijft, zonder zelf BO te zijn | beschrijft, via, detail, classificatie, onderdeel | entiteitendekking, bijvoorbeeld regel 35-38 |

## Relevantie voor de architectuur

- **Markering**: bevestigt of weerlegt een oude markering, en geeft een uitspraak over entiteiten zonder markering.
- **Criteria**: de BO-criteria van deze wiki liggen dicht bij de toetskenmerken van het kennismodel (*herkenbaar*, *exemplaren met levenscyclus*).

## Citaten

> 6/6 criteria: herkenbaar begrip met eigen registratie (aanvangAanwezigheid, eindeAanwezigheid, rol, vertegenwoordigtOrganisatie, naam), meervoud, eigen levenscyclus en relaties binnen het domein. (bedrijfsobjecten, regel 53)
