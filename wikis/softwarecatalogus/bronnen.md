---
id: bronnen
type: specificaties
bijgewerkt: 2026-12-03
---

# Bronnen

De bronnen van de specificaties, hun status, welke bron voorgaat, en hoe de GitHub-issues worden gelezen en gefilterd. Dit geldt voor alle functiegebieden; de sectie *Bronnen* van een specificatiepagina noemt alleen wat een bron daar levert. De termen staan in [Begrippen](specificaties/begrippen.md). Hoe een bron wordt opgeslagen en hoe een bronduiding is opgebouwd, staat in de werkregels: [bronnen](docs/bronnen.md), [bronduiding](docs/bronduiding.md).

## Gebruikte bronnen

Elke bron staat als momentopname in de wiki en heeft een bronduiding: wat de bron betekent voor de requirements, met de vindplaats. Een momentopname wijzigt nooit; een nieuwe versie is een nieuwe momentopname, de nieuwste geldt, en de bronduidingen gaan erover.

| Bron | Versie | Status | Levert | Functiegebieden |
|---|---|---|---|---|
| [PvE (Bijlage 1.2)](bronduidingen/documenten/pve-bijlage-1-2.md) | 2026-11-26 | baseline | 108 eisen (1–107 en 12a) als user story van een rol | alle |
| [PvE (Bijlage 1.1)](bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md) | 2024-10-18 | baseline | De tekst bij het PvE; werkt de data-migratie uit (PvE 30); de mapping gebruikt de termen van het GIV en gaat niet boven het Archi-model | Data-migratie |
| [SQL-scripts van de datamigratie](bronduidingen/documenten/datamigratie-sql-2026-12-03.md) | 2026-12-03 | historisch | De huidige gegevens en waarden en hun omzetting (uit een privérepository, zonder gegevens) | Data-migratie |
| [Registratie van organisaties](bronduidingen/documenten/registratie-van-organisaties-0.1.md) | 0.1 | vervangen | Aanmelden, beoordelen en beheren van organisaties; vervangen door de specificatie [Organisatie](specificaties/organisatie.md) | Organisatie |
| [Gebruikers en autorisatie](bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) | 2026-11-26 | vervangen | PvE 78–84: accounts, rollen, inzage, logging; autorisatiematrix (§12); vervangen door de specificatie [Toegangsbeveiliging](specificaties/toegangsbeveiliging.md), met de matrix bij 79 | Toegangsbeveiliging; de matrix ook elders |
| [Acceptatiecriteria referentiearchitectuur](bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) | 2024-12-17 | vastgesteld | Acceptatiecriteria per eis, de acceptatiebasis met de leverancier van de vorige realisatie | Referentiearchitectuur |
| [Archi-model Softwarecatalogus](bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) | 2026-12-03 (tweede stand) | leidend (concept) | Informatiemodel met de gemeentelijke blik: begrippen, objecten, gegevens, waardenlijsten, applicatieservices, interfaces | alle |
| [GIV (CIM SWC 0.99)](bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) | 2022-10-11 | baseline | Informatiemodel voor alle sectoren: wat de catalogus minstens moet kennen | alle |
| [GEMMA-model](bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) | 2026-10-02 | referentie | Referentiecomponenten, standaarden, standaardversies | Aanbod, Gebruik, Referentiearchitectuur, API, Niet-functioneel |
| GitHub-issues ([overzicht](achtergrond/issues.md)) | 2026-12-03 (tweede stand): 130 issues (waarvan 2 contextissues), 7 PR's | historisch | Gezichtspunten, ideeën en eerdere besluiten | alle |

Wat de statussen betekenen:

- **baseline**: wijzigt nooit, maar is niet volledig. De PvE-tekst blijft zichtbaar, ook als een andere bron hem wijzigt of aanvult. Het GIV is conceptueel, niet bouwbaar.
- **concept**: voortschrijdend inzicht bovenop het PvE, volledig overgenomen, kan nog wijzigen.
- **vastgesteld**: als concept, maar wijzigt niet meer.
- **vervangen**: een specificatie heeft de plaats van het document ingenomen; het wordt niet meer bijgewerkt. Een criterium dat het citeert, houdt het als herkomst; waar het afwijkt, geldt de specificatie (besluit van de redacteur, 2026-12-03, bij Registratie van organisaties en Gebruikers en autorisatie).
- **leidend**: gaat voor bij begrippen, objecten, gegevens en waardenlijsten. Het Archi-model is conceptueel: het moet kloppen en compleet zijn in entiteiten, relaties en hun namen, en toont een deel van de gegevens; de gegevens, waarden en kardinaliteiten die de specificaties vragen, staan in [Informatiemodel](specificaties/informatiemodel.md) (besluit van de redacteur, 2026-12-02).
- **referentie**: vastgesteld kader voor referentiecomponenten, standaarden en versies.
- **historisch**: vult aan waar documenten en modellen zwijgen; nooit boven een document.

Niet gebruikt: de overige inhoud van de GitHub-repository (docs, website) is grotendeels achterhaald; alleen bestanden die de redacteur aanwijst, worden opgehaald. Andere gedeelde bronnen dan het GIV en het GEMMA-model alleen op aanwijzing van de redacteur.

## Voorrang

![Voorrang van bronnen](specificaties/platen/voorrang.svg)

Hoe de voorrang doorwerkt in een specificatie (conflicten, todo's, bewuste afwijking van het GIV, status): [werkregels voor specificaties](docs/specificaties.md#voorrang).

## Issues lezen en filteren

**Selectie** — Issues uit project 17 *Realisatie softwarecatalogus* van `VNG-Realisatie/Softwarecatalogus` met een PvE-nummer (veld `PvE`), Eis of Wens, plus hun sub-issues. Een ander issue komt alleen als context in beeld, als een geselecteerd issue ernaar verwijst en de redacteur het aanwijst; `tools/ophalen.py` haalt het dan mee op. De momentopname bevat per issue de beschrijving, genummerde reacties, projectvelden, statusgeschiedenis en gekoppelde PR's.

**Scope** — Alleen inhoud telt: eisen, uitwerkingen van PvE-eisen, toegevoegde eisen en acceptatiecriteria. De realisatie van toen valt erbuiten: bugs, testbevindingen, deploys, testomgevingen, technische keuzes van de leverancier, ontwikkelaarsverhalen. De vernieuwing realiseert opnieuw, op een andere stack.

**Besluitnemers** — Twee besluitnemers van VNG Realisatie stellen inhoud vast (namen: [issues beoordelen](docs/issues-beoordelen.md)). De leverancier, andere deelnemers en de automatisering van GitHub niet. Een besluit dat een ander meldt ("besloten", "afgesproken"), telt alleen als een besluitnemer het bevestigt.

**Signalen** — Een label, projectstatus of gesloten issue bewijst geen goedkeuring. `Accepted` telt alleen als een besluitnemer de status zette, en ook dan alleen met een reactie van een besluitnemer over de inhoud. Zette de leverancier of de automatisering haar (die doet het bij elk gesloten issue), dan zegt ze niets.

**Categorie** — Per issue één, met citaten in de bronduiding. Een besluitnemer die de gewenste werking stellig beschrijft, ook zonder het woord besluit of akkoord, stelt de inhoud vast; een voorzichtige formulering ("het lijkt me") is twijfel; een opmerking bij een test telt alleen voor zover zij zegt hoe het moet werken.

| Categorie | Betekenis | Wat er met de inhoud gebeurt |
|---|---|---|
| goedgekeurd | Een besluitnemer stelde de inhoud vast, zonder latere tegenspraak van een besluitnemer. | Wordt een acceptatiecriterium, voor zover een document het niet anders regelt; andere voorstellen staan in Issues als achtergrond. |
| vervallen | Een besluitnemer besloot dat de eis niet nodig is of opgaat in een ander issue. | De specificatie noemt de eis als vervallen, met het besluit als bron. |
| twijfel | Er is inhoud, maar niet vastgesteld, of signalen spreken elkaar tegen. | Issues als achtergrond; hooguit een open vraag. |
| niet-goedgekeurd | Een vraag, discussie of voorstel zonder besluit; ook `wontfix`, `duplicate`, `invalid`, *not planned*, `Buiten scope oplevering`. | Issues als achtergrond. |
| geen-specificatie | Gaat alleen over de realisatie van toen. | Alleen de bronduiding. |

Een eis die geen document uitwerkt en waarvan het issue niet *goedgekeurd* of *vervallen* is, blijft zoals in het PvE: herkomst *bestaand*, status *baseline*.

**Bronduiding van een issue** — Opbouw en schrijfwijze: [bronduiding](docs/bronduiding.md).

## Verwijzen naar een bron

De keten: specificatie → bronduiding → momentopname (of gedeeld model) → vindplaats op GitHub of SharePoint. Een verwijzing op een specificatiepagina is een relatieve link naar een bronduiding; hoe een acceptatiecriterium verwijst, staat in de [werkregels voor specificaties](docs/specificaties.md#acceptatiecriteria).
