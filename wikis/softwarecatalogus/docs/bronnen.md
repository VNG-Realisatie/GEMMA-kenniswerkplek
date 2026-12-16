# Bronnen

Onderdeel van [AGENTS.md](../AGENTS.md).

De bronnen van de specificaties, hun status, welke bron voorgaat, en hoe de GitHub-issues worden gelezen en gefilterd. Dit geldt voor alle functiegebieden; de sectie *Bronnen* van een specificatiepagina noemt alleen wat een bron daar levert. De termen staan in [Begrippen](../specificaties/informatiemodel%20en%20begrippen/begrippen.md). Hoe een bron wordt opgeslagen, staat onder [Opslag](#opslag); hoe een bronduiding is opgebouwd, in [bronduiding](../werkwijze/regels/bronduiding.md). Toevoegen gaat met skill `softwarecatalogus-bron-toevoegen`.

## Gebruikte bronnen

Elke bron staat als momentopname in de wiki en heeft een bronduiding: wat de bron betekent voor de requirements, met de vindplaats. Een momentopname wijzigt nooit; een nieuwe versie is een nieuwe momentopname, de nieuwste geldt, en de bronduidingen gaan erover.

| Bron | Versie | Status | Levert | Functiegebieden |
|---|---|---|---|---|
| [PvE (Bijlage 1.2)](../bronduidingen/documenten/pve-bijlage-1-2.md) | 2026-11-26 | baseline | 108 eisen (1–107 en 12a) als user story van een rol | alle |
| [PvE (Bijlage 1.1)](../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md) | 2024-10-18 | baseline | De tekst bij het PvE; werkt de data-migratie uit (PvE 30); de mapping gebruikt de termen van het GIV en gaat niet boven het [GIV-Gemeenten](../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) | Data-migratie |
| [SQL-scripts van de datamigratie](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) | 2026-12-03 | historisch | De huidige gegevens en waarden en hun omzetting (uit een privérepository, zonder gegevens) | Data-migratie |
| [Registratie van organisaties](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) | 0.1 | vervangen | Aanmelden, beoordelen en beheren van organisaties; vervangen door de specificatie [Organisatie](../specificaties/eisen/organisatie.md) | Organisatie |
| [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) | 2026-11-26 | vervangen | PvE 78–84: accounts, rollen, inzage, logging; autorisatiematrix (§12); vervangen door de specificatie [Toegangsbeveiliging](../specificaties/eisen/toegangsbeveiliging.md), met de matrix bij 79 | Toegangsbeveiliging; de matrix ook elders |
| [Acceptatiecriteria referentiearchitectuur](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) | 2024-12-17 | vastgesteld | Acceptatiecriteria per eis, de acceptatiebasis met de leverancier van de vorige realisatie | Referentiearchitectuur |
| [Archi-model Softwarecatalogus](../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) | 2026-12-03 (tweede stand) | historisch | Het informatiemodel met de gemeentelijke blik van vóór het [GIV-Gemeenten](../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md), dat het vervangt: begrippen, objecten, gegevens, waardenlijsten, applicatieservices, interfaces | alle |
| [GIV (CIM SWC 0.99)](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) | 2022-10-11 | baseline | Informatiemodel voor alle sectoren: wat de catalogus minstens moet kennen | alle |
| [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) | 2026-10-02 | referentie | Referentiecomponenten, standaarden, standaardversies | Aanbod, Gebruik, Referentiearchitectuur, API, Niet-functioneel |
| GitHub-issues ([overzicht](issues.md)) | 2026-12-03 (tweede stand): 130 issues (waarvan 2 contextissues), 7 PR's | historisch | Gezichtspunten, ideeën en eerdere besluiten | alle |
| [Testbevindingen Organisatie, testronde 1](../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) | 2026-12-09 | bevinding | Acceptatietest van PvE 63: UX-bevindingen en open punten in de criteria | Organisatie, Niet-functioneel (UX) |
| [Testbevindingen Organisatie, testronde 1, tweede momentopname](../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-14.md) | 2026-12-14 | bevinding | Acceptatietest van PvE 63–65: ontbrekende en tegenstrijdige criteria, fouten in de bouw | Organisatie |
| [NL Design System](../bronduidingen/richtlijnen/nl-design-system-2026-12-10.md) | 2026-12-10 | referentie | Richtlijnen voor formulieren, schrijfwijzer, componenten en hun status | Niet-functioneel (UX) |
| [GOV.UK Design System](../bronduidingen/richtlijnen/govuk-design-system-2026-12-10.md) | 2026-12-10 | referentie | Toelichting, breedte van velden, foutmeldingen, knoppen, controlepagina | Niet-functioneel (UX) |
| [NL Design System, aanvulling](../bronduidingen/richtlijnen/nl-design-system-2026-12-14.md) | 2026-12-14 | referentie | Meldingen (Alert), succesmeldingen, kruimelpad | Niet-functioneel (UX) |
| [GOV.UK Design System, aanvulling](../bronduidingen/richtlijnen/govuk-design-system-2026-12-14.md) | 2026-12-14 | referentie | Meldingen voor de hele dienst, waarschuwingen, bevestigingspagina, kruimelpad, terug-link | Niet-functioneel (UX) |
| [W3C ARIA Authoring Practices Guide](../bronduidingen/richtlijnen/w3c-wai-apg-2026-12-10.md) | 2026-12-10 | referentie | Combobox, boom en uitklapbare inhoud: bediening met toetsenbord en schermlezer | Niet-functioneel (UX) |
| [Microsoft, patroon lijst/details](../bronduidingen/richtlijnen/microsoft-list-details-2026-12-10.md) | 2026-12-10 | referentie | Het master-detailpatroon | Niet-functioneel (UX) |
| [VNG huisstijl: kleuren](../bronduidingen/richtlijnen/vng-huisstijl-kleuren-2024-06-20.md) | 2024-06-20 | referentie | Hoofd-, accent- en donkere kleuren, en welke tekst op welke kleur leesbaar is | Niet-functioneel (UX, 89) |
| [ISO 9241-110 en 9241-210](../bronduidingen/richtlijnen/iso-9241-2026-12-14.md) | 2026-12-14 | referentie | Interactieprincipes en mensgericht ontwerpen: de uitgangspunten en het toetsen met gebruikers | Niet-functioneel (UX) |

Wat de statussen betekenen:

- **baseline**: wijzigt nooit, maar is niet volledig. De PvE-tekst blijft zichtbaar, ook als een andere bron hem wijzigt of aanvult. Het GIV is conceptueel, niet bouwbaar.
- **concept**: voortschrijdend inzicht bovenop het PvE, volledig overgenomen, kan nog wijzigen.
- **vastgesteld**: als concept, maar wijzigt niet meer.
- **vervangen**: een specificatie heeft de plaats van het document ingenomen; het wordt niet meer bijgewerkt. Een criterium dat het citeert, houdt het als herkomst; waar het afwijkt, geldt de specificatie (besluit van de redacteur, 2026-12-03, bij Registratie van organisaties en Gebruikers en autorisatie).
- **referentie**: vastgesteld kader voor referentiecomponenten, standaarden en versies, en voor UX- en toegankelijkheidsrichtlijnen (besluit van de redacteur, 2026-12-10).
- **bevinding**: de uitkomst van een acceptatietest van de nieuwe bouw. Signaleert waar een specificatie ontbreekt of niet klopt, maar bepaalt zelf niets; een besluit van de redacteur zet een bevinding om in een criterium (besluit van de redacteur, 2026-12-10).
- **historisch**: wordt niet meer bijgehouden; vult aan waar documenten en specificaties zwijgen, nooit boven een document. Het Archi-model is historisch sinds 2026-12-11.

Niet gebruikt: de overige inhoud van de GitHub-repository (docs, website) is grotendeels achterhaald; alleen bestanden die de redacteur aanwijst, worden opgehaald. Andere gedeelde bronnen dan het GIV en het GEMMA-model alleen op aanwijzing van de redacteur.

## Voorrang

![Voorrang van bronnen](../specificaties/processen/voorrang.svg)

De specificaties van deze wiki zijn leidend voor begrippen, objecten, gegevens en waardenlijsten, met het [GIV-Gemeenten](../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) als het informatiemodel (besluit van de redacteur, 2026-12-11; het Archi-model was dat sinds 2026-12-02 en is historisch geworden).

Hoe de voorrang doorwerkt in een specificatie (conflicten, todo's, bewuste afwijking van het GIV, status): [werkregels voor specificaties](../werkwijze/regels/specificaties.md#voorrang).

## Issues lezen en filteren

**Selectie** — Issues uit project 17 *Realisatie softwarecatalogus* van `VNG-Realisatie/Softwarecatalogus` met een PvE-nummer (veld `PvE`), Eis of Wens, plus hun sub-issues. Een ander issue komt alleen als context in beeld, als een geselecteerd issue ernaar verwijst en de redacteur het aanwijst; `tools/ophalen.py` haalt het dan mee op. De momentopname bevat per issue de beschrijving, genummerde reacties, projectvelden, statusgeschiedenis en gekoppelde PR's.

**Scope** — Alleen inhoud telt: eisen, uitwerkingen van PvE-eisen, toegevoegde eisen en acceptatiecriteria. De realisatie van toen valt erbuiten: bugs, testbevindingen, deploys, testomgevingen, technische keuzes van de leverancier, ontwikkelaarsverhalen. De vernieuwing realiseert opnieuw, op een andere stack.

**Besluitnemers** — Twee besluitnemers van VNG Realisatie stellen inhoud vast (namen: [issues beoordelen](../werkwijze/regels/issues-beoordelen.md)). De leverancier, andere deelnemers en de automatisering van GitHub niet. Een besluit dat een ander meldt ("besloten", "afgesproken"), telt alleen als een besluitnemer het bevestigt.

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

**Bronduiding van een issue** — Opbouw en schrijfwijze: [bronduiding](../werkwijze/regels/bronduiding.md).

## Verwijzen naar een bron

De keten: specificatie → bronduiding → momentopname (of gedeeld model) → vindplaats op GitHub of SharePoint. Een verwijzing op een specificatiepagina is een relatieve link naar een bronduiding; hoe een acceptatiecriterium verwijst, staat in de [werkregels voor specificaties](../werkwijze/regels/specificaties.md#acceptatiecriteria).

## Opslag

Waar en hoe een bron wordt opgeslagen.

- **In de wiki** — Op verzoek van de redacteur staan de bronnen in deze wiki, niet in de gedeelde `sources/`: ze zijn alleen voor deze wiki. `llmwiki source add` en `sources/index/` worden niet gebruikt; pagina's hebben daarom geen `bronnen:`-veld. Een momentopname wordt nooit gewijzigd; een nieuwe stand is een nieuwe map, die de vorige map noemt in het veld `vorige` van haar manifest. De bronduiding gaat over naar de nieuwe map; `tools/dekking.py` vraagt daarom geen bronduiding bij een opgevolgde map.
- **Documenten** — Een uitwerkingsdocument staat in `bronnen/documenten/<naam>-<versie>/`: het bestand zoals de redacteur het aanlevert (Markdown-export van een Word-document) en een `manifest.json` met titel, versie, status, opstellers, vindplaats, datum van ontvangst en de PvE-ID's die het document noemt. Een nieuwe versie is een nieuwe map; de bronduidingen gaan dan over naar de nieuwe versie.
- **Datamigratie** — De scripts uit de privérepository `VNG-Realisatie/Softwarecatalogus-datamigratie` staan in `bronnen/documenten/datamigratie-sql-<datum>/`: `sql/` en `README.md`, met een manifest. Nooit de gegevens (`data/`, `cleansing/`); namen en e-mailadressen in scripts en README worden bij het opnemen verwijderd, en het manifest noemt dat (besluit van de redacteur, 2026-12-03).
- **GEMMA-model** — Het GEMMA-architectuurmodel uit de gedeelde bronnen (`sources/modellen/`, de nieuwste release; nu `2026-vng-gemma-2026-10-02`) is de referentie voor referentiecomponenten, standaarden en standaardversies (besluit van de redacteur, 2026-12-01). De bronduiding staat in `bronduidingen/modellen/<bron-id>.md`, met een `bronnen:`-veld en de bronregel van `llmwiki source bronregel --schrijf`; een vindplaats is een eigenschap of type in de omzetting (json).
- **GIV** — Het Gemeenschappelijk Informatiemodel voor Voorzieningen (CIM SWC 0.99 van de Alliantie, vaststellingspakket van 2022-10-11) staat in de gedeelde bronnen, omdat het niet alleen voor gemeenten geldt: het model als MIM-serialisatie (`sources/modellen/2022-alliantie-giv-cim-swc-0-99-mim`, de bron voor objecttypen, attributen en relaties), de leesbare ReSpec-publicatie (`sources/raw/2022-alliantie-giv-cim-swc-0-99`, ook voor de relatieklassen die de MIM-export mist) en het Overzicht bronnen (`sources/modellen/2022-alliantie-giv-cim-swc-0-99-overzicht-bronnen`). Eén bronduiding voor de drie: `bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md`.
- **Archi-model Softwarecatalogus** — Momentopname in `bronnen/modellen/softwarecatalogus-archi-<datum>/`: het `.archimate`-bestand zoals de redacteur het aanwijst, een omzetting naar JSON met `llmwiki.modellen.archimate` (op `model.xml` uit het archief) en een `manifest.json`. Een nieuwe stand is een nieuwe datummap. Bronduiding in `bronduidingen/modellen/softwarecatalogus-archi-<datum>.md`.
- **GitHub** — Een momentopname `bronnen/github/<datum>/`, gemaakt met `tools/ophalen.py`: het PvE (xlsx met Markdown-omzetting), de geselecteerde issues en de contextissues (`CONTEXT_ISSUES`) met hun projectvelden en statusgeschiedenis (wie welke status zette) en de gekoppelde PR's (`manifest.json` zegt welke commit en wat er is opgehaald).
- **Richtlijnen** — Een extern kader voor de gebruikersinterface (NL Design System, GOV.UK, W3C) staat in `bronnen/richtlijnen/<naam>-<datum>/`: alleen de pagina's die een specificatie gebruikt, omgezet van HTML naar Markdown, met een `manifest.json` met de adressen. Een nieuwe stand is een nieuwe datummap. Bronduiding in `bronduidingen/richtlijnen/<naam>-<datum>.md`.
- **Testbevindingen** — Een export van een testronde staat in `testbevindingen/<functiegebied>-testronde-<n>-<datum>/`, zoals aangeleverd, met een `manifest.json`; een nieuwe ronde is een nieuwe map. Bronduiding in `bronduidingen/testbevindingen/<map>.md` (besluit van de redacteur, 2026-12-10).
- **Repository-inhoud** — Een bestand dat de redacteur aanwijst, wordt opgehaald door `tools/ophalen.py` uit te breiden.
