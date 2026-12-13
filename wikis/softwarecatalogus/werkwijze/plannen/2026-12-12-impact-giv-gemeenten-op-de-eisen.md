# Plan: impact van het GIV-Gemeenten op de eisen

## Context

Na de omzetting naar het [GIV-Gemeenten](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md) (blok 5, 2026-12-11) en de besluiten van 2026-12-12 zijn de termen in de eisen bijgewerkt, de inhoud niet. Deze analyse (2026-12-12) legt per eis vast wat het model nu overbodig maakt, waar eis en model elkaar tegenspreken, en wat een eis nog mist; daarna een interview met de redacteur.

## Besluiten van de redacteur (2026-12-12)

- **Koppeling.** Een aanbieder registreert één koppeling per paar applicaties; afnemers registreren dat zij haar gebruiken. Een afnemer kan een ontbrekende koppeling registreren; die gaat als concept (registratiebeheerder derde) naar de aanbieder die de afnemer kiest, vooraf ingevuld met de aanbieder van de applicatie die de gegevens levert (volgens de richting), anders die van de linkerkant. De afnemer weet het uit haar overeenkomst met de aanbieder. Een afnemer blijft eigenaar van een koppeling die zij zelf realiseerde (zelfbouw); daarvoor geldt één per paar niet.
- **Aanspreekpunt.** De aanmelder is het aanspreekpunt: bij het activeren wordt hij het eerste beheeraccount en het eerste aanspreekpunt; het formulier vraagt geen apart aanspreekpunt, een ander wijst de beheerder daarna aan.
- **Hosting en afgenomen diensten.** Een relatie Gebruik *draait op* Dienst (hosting) vervangt de uitzondering in R6; een gebruik van een dienst is een eigen gebruik, en het gebruik van een applicatie kan verwijzen naar de afgenomen diensten (Aanbod 17).
- ***Wordt gebruikt voor*** is minstens één bij een gebruik van een softwareproduct (applicatie: referentiecomponent; systeemsoftware: technologiecomponent), niet bij een gebruik van een dienst of koppeling.
- **Opschonen.** Criteria die alleen modelinhoud herhalen, worden nu, op alle pagina's, een verwijzing naar het GIV-Gemeenten; in de eis blijft wanneer en door wie iets wordt afgedwongen. Organisatie en Toegangsbeveiliging krijgen een rij in *Wijzigingen*.
- **Gebruik 42.** De statistiek over hosting telt wat de afnemer afneemt: alleen gebruiken met hostingoptie IaaS, PaaS of SaaS, met de hostinglocatie van het softwareproduct; een product met meer locaties telt als *meerdere*.
- **Referentiearchitectuur 72.** De export gaat over het GEMMA-model, de gemeentelijke referentiearchitectuur die gemeenten exporteren, met hun applicaties en koppelingen erin; het Archi-model Softwarecatalogus specificeert de catalogus en is daar niet leidend voor. Uitwerking (bevestigd, 2026-12-12): de verwijzingen naar de views *AMEFF export* van het Archi-model als leidend vervallen; de criteria uit #72 en het document blijven.
- **Intrekken (R9).** Trekt een beheerder een accountkoppeling in of wordt een account verwijderd, dan vervallen na een waarschuwing de rollen als contactpersoon voor die organisatie; een applicatie, dienst of gebruik zonder contactpersoon valt terug op het aanspreekpunt. Het laatste aanspreekpunt kan niet weg zonder opvolger.
- **Organisatie 68.** Het filter op gedeelde documenten wordt een filter op documenttype en een filter op overeenkomsttype; het onderscheid tussen document en overeenkomst was in het issue nog niet helder.
- **Nieuwe modelelementen krijgen een criterium:** Standaard Beheerder en URL (Aanbod 1, 4; Referentiearchitectuur 75), Standaard Toetsing en Toetsing-URL (Aanbod 4), Toelichting van een referentieconcept (Referentiearchitectuur 75), Dienst *maakt gebruik van* Dienst (Aanbod 16).
- **R8** wordt afgedwongen bij aanwijzen en wijzigen: een account zonder naam is niet te kiezen als contactpersoon of aanspreekpunt, en wie die rol heeft, maakt zijn naam niet leeg; bij migratie onvolledig.
- **Blok 1 (2026-12-12).** Namen: Softwareproduct en Gebruik *draait op* Dienst, terug *is hosting voor*; Gebruik (van een dienst) *is afgenomen voor* Gebruik (van een softwareproduct), terug *heeft afgenomen dienst*. Een hostingdienst *is* niet meer *aangeboden voor* een softwareproduct (R4, R12). Bij SaaS draait een gebruik op een van de hostingdiensten van het softwareproduct, bij één op die; bij IaaS en PaaS installeert de afnemer zelf en kiest zij de hostingdienst, bij On-premises geen (R12, R13). Hostinglocatie en Jurisdictie gaan van Softwareproduct naar *draait op* (relatieklasse Hosting van softwareproduct), gekozen uit de locaties en jurisdicties die de hostingdienst beschikbaar heeft; een gebruik kiest ze net zo (relatieklasse Hosting van gebruik; bij SaaS uit die van het softwareproduct op die hostingdienst). Hosting is geen diensttype meer maar de specialisatie Hostingdienst van Dienst (keuze *soort dienst*). Registratiebeheerder krijgt de waarde Afnemer, voor zelfbouw: de afnemer registreert om kennis te delen, niet om aan te bieden (R3). Nieuwe regels R10–R14.
- **Naar de product owner** ([todo](../../todo.md)): wat van een contactpersoon openbaar is, en hoe de BIV-referentie als startpunt werkt.

## Bevindingen en gevolg

### Overbodig door het model

| Eis | Criterium | Gevolg |
|---|---|---|
| Aanbod 2 | Minstens één versie (actuele versie), applicatie of systeemsoftware, logo | Verwijzing |
| Aanbod 3 | Contactpersoon is een gebruikersaccount; kiezen uit de accounts van de eigen organisatie (R9) | Verwijzing |
| Aanbod 4 | Testrapport is een document van type testrapport, link of bestand | Verwijzing |
| Aanbod 5 | Open source of gesloten, licentienaam bij open source, precies één licentie | Verwijzing |
| Aanbod 14 | *Uitzondering (EU, US)* in de rij Informatiemodel | Schrappen (Archi-model is historisch) |
| Aanbod 16 | Omschrijving en prijsmodel; "een dienst heeft een contactpersoon" (model: 0..\*) | Verwijzing; volgt het model |
| Gebruik 36 | Looptijd, prijs, overeenkomsttypen (onvolledig, Archi-model), meer gebruiken per overeenkomst | Verwijzing |
| Gebruik 37 | Opsomming van de gegevens en de statuswaarden | Verwijzing |
| Gebruik 40 | Definitie intern en extern | Verwijzing |
| Gebruik 41 | Laatste criterium over het Archi-model | Schrappen |
| Referentiearchitectuur 74 | Todo: Archi-model neemt het GEMMA-domein op | Schrappen |
| API 86, 104–107 | Rij Informatiemodel noemt de API's in het Archi-model | Naar Bronnen |

### Conflicten

| Eis | Conflict | Besluit | Plek |
|---|---|---|---|
| Gebruik 40; Aanbod 6, 10 | Relatieklasse Koppeling is één per paar; de eis staat meer toe | Een per paar voor een aanbieder; zelfbouw van een afnemer apart; concept naar gekozen aanbieder | Model (regel, R3, Registratiebeheerder), Gebruik 40, Aanbod 6, data-migratie (dubbele koppelingen samenvoegen) |
| Organisatie 63, 64; Toegangsbeveiliging 80 | Aanspreekpunt is een account, het account ontstaat pas bij activeren | Aanmelder is aanspreekpunt | Organisatie 63, 64, 66; Toegangsbeveiliging 80 |
| Aanbod 15, 17; Gebruik 35, 39 | R6: meer gebruiken betreffen dezelfde hostingdienst; dienst niet verbonden met applicatie | Gebruik *draait op* Dienst; gebruik van applicatie verwijst naar afgenomen diensten | Model (R6, relaties), Aanbod 15, 17, Gebruik 42 |
| Gebruik 37 | *Wordt gebruikt voor* 1..\* ook bij dienst en koppeling | Alleen bij softwareproduct | Model (regel), Gebruik 37 |
| Organisatie 68 | *Gedeeld* bestaat alleen bij een document over een gebruik; verwerkersovereenkomst is een overeenkomsttype | Filters op documenttype en overeenkomsttype; het filter op overeenkomsttype telt alleen gedeelde overeenkomsten en is er alleen voor wie ze mag zien (Gebruik 36) | Organisatie 68 |
| Organisatie 70; API 104 | Contactpersoon openbaar, e-mailadres is de gebruikersnaam | Vraag aan de product owner | todo |
| Gebruik 42 | Hosting telt de opgave van de aanbieder | Wat de afnemer afneemt | Gebruik 42 |
| Referentiearchitectuur 72 | Inhoud volgt de views van het Archi-model | Export gaat over het GEMMA-model | Referentiearchitectuur 72 |

### Aanvulling nodig

| Eis | Wat ontbreekt | Besluit |
|---|---|---|
| Aanbod 3, Organisatie 70, Toegangsbeveiliging 78 | Wanneer R8 wordt afgedwongen | Bij aanwijzen en wijzigen |
| Toegangsbeveiliging 78, 81 | Wat er met de rol als contactpersoon gebeurt bij intrekken (R9) | Vervalt mee, terugval op aanspreekpunt |
| Organisatie 70, 71 | "Contactpersonen van de aanbieder" als lijst; het model kent alleen accounts van de aanbieder | Herformuleren naar R9 |
| Gebruik 37 | BIV-referentie als startpunt | Vraag aan de product owner |
| Aanbod 1, 4, 16; Referentiearchitectuur 75 | Nieuwe elementen zonder eis | Criterium per element |
| Aanbod 6, 10, 16 | Registratiebeheerder bij Dienst: alleen aanbieder of VNG, want een dienst registreert alleen haar aanbieder | Vastleggen bij Aanbod 16 (afgeleid) |
| Organisatie 63, 66 | Afnemer *behoort tot* Sector (1): geen eis zet hem | Afgeleid: een afnemer is een gemeente of samenwerking, dus sector gemeenten; de vraag over andere sectoren staat al in de [todo](../../todo.md) |

## Werkwijze

| Blok | Wat | Denkniveau | Model |
|---|---|---|---|
| 1 | Model: Koppeling (regel één per paar, R3, registratiebeheerder en concept), R6 vervangen door *draait op*, relatie gebruik van applicatie naar afgenomen dienst, regel *wordt gebruikt voor*; `informatiemodel.py render`, `render --controleer`, pytest. Namen van nieuwe relaties voorleggen in de chat. | Hoog | Opus 5.5 |
| 2 | Eisen: opschonen, conflicten en aanvullingen volgens de tabellen; data-migratie (koppelingen samenvoegen); rijen in *Wijzigingen* bij Organisatie, Toegangsbeveiliging en het GIV-Gemeenten; `llmwiki lint`, `validate --schema page`. | Middel | Sonnet 5.5 of Opus 5.5 |
| 3 | Redacteur leest de gewijzigde eisen; antwoorden van de product owner verwerken als ze er zijn; handoff en commit (`update:`). | Middel | Sonnet 5.5 |

Blok 1 en 2 in één nieuwe Sessie als de context het toelaat; anders een nieuwe Sessie na blok 1. De redacteur beslist over namen van relaties (blok 1) en leest de pagina's (blok 3).

## Handoff

Gedaan: analyse en interview (2026-12-12), besluiten hierboven, twee vragen in de [todo](../../todo.md); blok 1 (model, render, tests); blok 2 (eisen, data-migratie, Begrippen, Wijzigingen-rijen bij Organisatie en Toegangsbeveiliging; lint en validate schoon). Besluit bij blok 2 (redacteur, 2026-12-12): gemigreerde koppelingen worden per paar één concept van een aanbieder, met een gebruik per afnemer; verschillen worden zo goed mogelijk samengevoegd (standaardversies tot de standaardversie van de koppeling), de exacte regels volgen bij de migratie. Een koppeling kan ook van de aanbieder van het intermediair zijn; bij een concept is dat een keuze, niet de vooraf ingevulde aanbieder, en bij de migratie verandert de eigenaar niet. Blok 3 af (2026-12-13): de redacteur beoordeelde de gewijzigde eisen per drie vragen in de chat; de besluiten staan in de eisen, het [plan koppeling zonder eigenaar](2026-12-12-koppeling-zonder-eigenaar.md), het [plan aansluiting van een koppeling](2026-12-13-aansluiting-van-een-koppeling.md) en het [logboek](../logboek.md). Het plan is afgerond; de vragen aan de product owner staan in de [todo](../../todo.md).
