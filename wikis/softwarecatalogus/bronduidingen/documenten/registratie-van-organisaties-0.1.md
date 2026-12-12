---
id: registratie-van-organisaties-0.1
type: bronduiding
document: Registratie van organisaties
versie: '0.1'
status: vervangen
pve:
- '63'
- '66'
raakt_ook:
- '64'
- '65'
- '67'
- '68'
- '69'
- '70'
functionaliteitgroep: Organisatie
bijgewerkt: 2026-12-03
---

# Registratie van organisaties 0.1

Bron: [document in de momentopname](../../bronnen/documenten/registratie-van-organisaties-0.1/Registratie_van_organisaties_0.1.md) · [manifest](../../bronnen/documenten/registratie-van-organisaties-0.1/manifest.json) · [SharePoint](https://vvng.sharepoint.com/:w:/r/sites/SoftwareCatalogus/_layouts/15/Doc.aspx?sourcedoc=%7B51291E88-AF69-4B4A-8232-91BA9800E168%7D&file=Registratie_van_organisaties_0.1.docx)

## Kern

Het document maakt van de losse PvE-eisen over organisaties (63, 64, 66, 67) één samenhangend registratiemodel: één formulier en één registratie per organisatie, met twee onafhankelijke kenmerken. Het *organisatietype* zegt wat een organisatie is, de *deelname* zegt of zij aanbieder, afnemer of beide is. Wie mag registreren, hangt af van de gebruiker: aanbieders melden zich zelf aan, gemeenten en samenwerkingen voert functioneel beheer op.

Daarmee lost het een knoop in het PvE op. Daar zijn rol (aanbod-beheerder, gebruik-beheerder) en soort organisatie (Leverancier, Gemeente, Samenwerkingsverband) met elkaar verweven, waardoor een gemeente die ook software aanbiedt, of een community van gemeenten, niet goed past.

## Inhoud

### Organisatietype en deelname (aanvullend)

- Bij registratie wordt precies één organisatietype gekozen (§2, §9).
- Deelname als aanbieder, afnemer of beide wordt los van het type vastgelegd; een gemeente of samenwerking kan tegelijk aanbieder en afnemer zijn (§3, §9).
- Programma, project en open source zijn geen organisatietype. De relatie met een programma of project, zoals Common Ground, is een label bij een product; open source is een eigenschap van een product (§1, §9). Het model neemt geen label en geen programma op: de catalogus registreert geen programma's, programma's gebruiken haar (besluit van de redacteur, 2026-12-03); [#147](../issues/147.md) (PvE 28, twijfel) wil een beoordeling door het programma Common Ground.
- Het formulier licht de definities van community en samenwerking toe (§9).

| Organisatietype | Wat het is (§2) | Wie registreert |
|---|---|---|
| Leverancier | Bedrijf dat softwareproducten of diensten aanbiedt | Aanbieder zelf of functioneel beheer |
| Community | Groep organisaties en betrokkenen die samen software ontwikkelt, beheert of beschikbaar stelt, ook als die alleen uit gemeenten bestaat (Signalen, Open Webconcept) | Aanbieder zelf of functioneel beheer |
| Vereniging of stichting | Vereniging of stichting die zelf of namens haar leden software of diensten aanbiedt (VNG, Dimpact) | Aanbieder zelf of functioneel beheer |
| Gemeente | Gemeente als afnemer, aanbieder of beide | Alleen functioneel beheer |
| Samenwerking | Gemeentelijke samenwerkingsorganisatie voor gezamenlijke bedrijfsvoering of dienstverlening | Alleen functioneel beheer |

De toets tussen community en samenwerking: wat vertegenwoordigt de registratie? Een groep rond softwareontwikkeling en -beheer is een community; een gezamenlijke gemeentelijke uitvoerings- of bedrijfsvoeringsorganisatie is een samenwerking. Wie er deelneemt, beslist het niet (§2, §7).

### Aanmelden door een aanbieder (PvE 63, gewijzigd)

- De aanmelder controleert eerst of de organisatie al bestaat. Bestaat zij, dan komt er geen nieuwe registratie en wordt het verzoek verwezen naar het bestaande aanspreekpunt of functioneel beheer (§6).
- De aanmelder kiest uit Leverancier, Community en Vereniging of stichting; deelname als aanbieder staat aan (§5).
- Gemeente en Samenwerking zijn niet beschikbaar voor zelfregistratie, ook niet om aanbieder te worden. Die beperking wordt in het formulier én bij de verwerking gecontroleerd (§5, §9).
- Een onvolledige registratie kan als concept worden bewaard en worden verwijderd (§6, §9). Na indienen krijgt de aanmelding de status *Ter beoordeling* (§6).

### Beoordelen en activeren (PvE 64, gewijzigd)

- Functioneel beheer controleert vóór activering de gegevens, het gekozen type en mogelijke dubbele registraties, en activeert bij goedkeuring (§6, §9).
- Indienen kan alleen als de verplichte gegevens, waaronder het aanspreekpunt, zijn ingevuld (§8).
- Ontbreken er bij goedkeuring gegevens, dan krijgt de contactpersoon een overzicht, na een termijn een herinnering, en na nog twee weken wordt de organisatie inactief, met opnieuw een e-mail (§6, stap 7).

| Status (§8) | Betekenis |
|---|---|
| Concept | Nog niet volledig of nog niet ingediend |
| Ter beoordeling | Ingediend, wacht op functioneel beheer |
| Actief | Goedgekeurd en geregistreerd voor deelname |
| Inactief | Neemt niet langer actief deel; de registratie blijft behouden |

### Opvoeren door functioneel beheer (PvE 66, gewijzigd)

- Functioneel beheer gebruikt hetzelfde formulier, kan alle typen kiezen, legt bij gemeenten en samenwerkingen de deelname vast, vult gegevens en aanspreekpunt in en activeert (§5, §6).
- Een bestaande gemeente of samenwerking die ook aanbieder wordt, houdt haar registratie: functioneel beheer voegt deelname als aanbieder toe; type, ID en gegevens blijven (§6, §9).
- Gebruikersaccounts, die PvE 66 noemt, vallen buiten dit document (§1, §4).

### Organisatiegegevens (aanvullend)

| Veld | Verplicht (§4) |
|---|---|
| Naam | Ja |
| Organisatietype | Ja |
| Deelname | Ja |
| Beschrijving | Nee |
| Website | Ja |
| Algemeen e-mailadres | Ja |
| Logo | Nee |
| Aanspreekpunt (minimaal één persoon, naam en e-mailadres) | Ja |

- Iedere organisatie krijgt automatisch een intern, uniek ID. Er wordt geen KvK-nummer of ander extern nummer gevraagd, en dus hoeft niemand te kiezen tussen holding en werkmaatschappij (§4, §9).
- Organisatiegegevens staan los van de gegevens van aanspreekpunt en gebruikers. Later moeten meerdere gebruikers aan een organisatie kunnen worden verbonden, en een wissel van aanspreekpunt geeft geen nieuwe registratie (§4, §9).
- Het formulier ondersteunt aanvullende vragen per type, bijvoorbeeld de deelnemende gemeenten van een samenwerking of de leden en het doel van een community (§4).

## Inzichten

- **Type en deelname scheiden.** Dit is de belangrijkste modelkeuze. Gevolg voor de bouw (afgeleid): de overzichten van PvE 68 (organisaties die aanbieden) en 69 (organisaties die gebruiken) worden filters op deelname, niet op type, en de rollen aanbod-beheerder en gebruik-beheerder horen bij de deelname van de organisatie, niet bij haar type.
- **Organisatie en persoon scheiden.** De registratie overleeft personeelswisselingen. Dit sluit aan op [#5](../issues/5.md) r3, waar contactpersonen gebruikers mogen zijn die hun gegevens zelf bijwerken.
- **Identiteit zonder extern nummer.** Een bewuste afwijking van het GIV: daar is het kvk-nummer de unieke aanduiding van een organisatie ([GIV, Organisatie](../modellen/2022-alliantie-giv-cim-swc-0-99.md), regel 325 van de tekst); gemeenten kiezen ervoor er geen te vragen. Zonder KvK of OIN is het interne ID de enige identiteit, en wordt het herkennen van dubbele registraties handwerk van functioneel beheer. Dit bevestigt [#139](../../bronnen/github/2026-12-03b/issues/139.md) r5 (geen KvK-koppeling). Gevolg (afgeleid): het systeem moet functioneel beheer helpen dubbelen te vinden.
- **Status gaat over deelname, niet over bestaan.** *Inactief* betekent niet dat de organisatie is opgeheven (§8). Een opgeheven of overgenomen organisatie is dus een zaak voor samenvoegen (PvE 65), niet voor een status.
- **Een toetsbare grens tussen community en samenwerking.** "Wat vertegenwoordigt de registratie" geeft functioneel beheer een criterium bij de beoordeling, en geeft het formulier een helptekst.
- **Autorisatie aan beide kanten.** De beperking op gemeenten en samenwerkingen wordt ook bij de verwerking gecontroleerd (§5): een niet-functionele eis voor beveiliging, niet alleen een schermkeuze.

## Conflicten

Een voorstel is het oordeel van de AI, geen besluit; het blijft een open vraag tot de redacteur beslist.

**1. Zelfregistratie van samenwerkingen.** Het document sluit gemeenten en samenwerkingen uit van zelfregistratie (§5). PvE 63 (baseline) noemt als organisatie "Leverancier, Gemeente, Samenwerkingsverband", met de opmerking "Zelfde functionaliteit die nodig is voor gemeenten". [#139](../../bronnen/github/2026-12-03b/issues/139.md) r11 maakt al onderscheid: "Alle Nederlandse gemeenten zijn al opgenomen", maar bij samenwerkingen "De samenwerking niet gevonden? Vul dan het aanmeldformulier in." Gevolg: een samenwerking die nog ontbreekt, is afhankelijk van functioneel beheer. *Voorstel:* voor gemeenten de regel van het document volgen (de set is compleet); voor samenwerkingen een aanvraag via het formulier toestaan die als *Ter beoordeling* binnenkomt, of uitdrukkelijk vastleggen dat zij via functioneel beheer gaan. Besluit (besluit van de redacteur, 2026-12-01): het document geldt; een ontbrekende samenwerking gaat via functioneel beheer.

**2. Een gemeente registreert een aanbieder (PvE 67).** Het document laat alleen de aanbieder zelf of functioneel beheer registreren (§2) en noemt PvE 67 niet. PvE 67 (baseline) wil dat een gebruik-beheerder een ontbrekende aanbieder kan registreren, met als voorbeeld een open source community; [#143](../../bronnen/github/2026-12-03b/issues/143.md) r3 spreekt van plaatsvervangend registreren door een ingelogde gemeente. Gevolg: een gemeente kan het gebruik van software van een niet-geregistreerde aanbieder niet vastleggen. *Voorstel:* een gebruik-beheerder maakt de aanbieder aan als *Concept* namens de aanbieder, en functioneel beheer beoordeelt die zoals een eigen aanmelding; zo past PvE 67 in het statusmodel van het document. Besluit (besluit van de redacteur, 2026-12-01): PvE 67 blijft; de aanbieder heet geregistreerd door een afnemer, is alleen zichtbaar voor afnemers, en wordt bij een latere eigen aanmelding overgenomen, Concept en ter beoordeling voorgelegd; zonder Concept in [Organisatie 67](../../specificaties/eisen/organisatie.md#67-een-ontbrekende-aanbieder-registreren).

**3. Wat 'concept' betekent.** In PvE 64 is 'concept' een registratie die op fiattering wacht; in het document is *Concept* een registratie die nog niet is ingediend, en heet wachten op fiattering *Ter beoordeling* (§8). *Voorstel:* de namen van het document volgen en in de specificatie vastleggen dat 'concept' in PvE 64 overeenkomt met *Ter beoordeling*.

**4. Definitie van community.** [#139](../../bronnen/github/2026-12-03b/issues/139.md) r11 beperkt een community tot "een samenwerkingsverband van gemeenten die gezamenlijk applicaties (door)ontwikkelen"; het document laat ook leveranciers en anderen deelnemen (§2). Het document geldt. De helpteksten uit r11 zijn verder goed bruikbaar (gemeenten zijn al geregistreerd, eerst de lijst controleren, contact via de mailbox), na aanpassing aan de definitie.

**5. Herkomst van gemeenten.** Het document laat functioneel beheer gemeenten opvoeren (§6). [#142](../../bronnen/github/2026-12-03b/issues/142.md) r2 wilde overheidsorganisaties ophalen uit TOOI, en r3 noemt organisaties.overheid.nl als controle voor samenwerkingen. Dat sluit elkaar niet uit. *Voorstel:* gemeenten en samenwerkingen eenmalig vullen en actueel houden uit een register, en functioneel beheer alleen laten aanvullen; zo volgt de catalogus herindelingen.

## Ontbrekend en verbeteringen

- **Verplichte gegevens spreken elkaar tegen.** §4 maakt website en algemeen e-mailadres verplicht; §6 stap 3 vraagt "minimaal de naam en het aanspreekpunt"; §9 noemt vóór activering naam, type, deelname en aanspreekpunt. *Voorstel:* §4 is de norm, §6 en §9 verwijzen ernaar.
- **Stap 7 past niet bij §8.** Als indienen alleen kan met alle verplichte gegevens, welke gegevens ontbreken dan nog bij goedkeuring? De termijn heet "x-periode". *Voorstel:* stap 7 alleen laten gelden voor de aanvullende vragen per type, of schrappen; de termijn invullen. Besluit (besluit van de redacteur, 2026-12-01): stap 7 vervalt.
- **Afwijzen ontbreekt.** Het document beschrijft goedkeuren, niet afwijzen. *Voorstel:* een afgewezen aanmelding gaat terug naar *Concept*, met een toelichting aan de aanmelder, of wordt verwijderd.
- **Statusovergangen ontbreken.** Er zijn statussen, maar niet wie welke overgang maakt. *Voorstel:* een tabel: Concept → Ter beoordeling (aanmelder), Ter beoordeling → Actief of terug naar Concept (functioneel beheer), Actief ↔ Inactief (functioneel beheer, of automatisch volgens stap 7), Concept → verwijderd (wie?).
- **Meldingen.** Krijgt functioneel beheer een signaal bij een nieuwe aanmelding ([#139](../../bronnen/github/2026-12-03b/issues/139.md) r5)? Krijgt de aanmelder een bevestiging bij indienen en bij goedkeuring? [#139](../../bronnen/github/2026-12-03b/issues/139.md) r11 heeft een uitgewerkte succesmelding met bevestigingsmail en inloggegevens na goedkeuring, die bruikbaar is.
- **Bestaat de organisatie al?** Hoe de aanmelder dat controleert en hoe de verwijzing naar het aanspreekpunt werkt (§6), staat er niet. *Voorstel:* zoeken op naam en website vóór het formulier, en bij beoordeling mogelijke dubbelen tonen aan functioneel beheer.
- **Samenvoegen (PvE 64 en 65).** Het document noemt dubbele registraties wel, maar niet het samenvoegen ervan, of na een herindeling of overname. [#141](../../bronnen/github/2026-12-03b/issues/141.md) r3 geeft de behoefte ("Bij voorkeur met zo min mogelijk handelingen", overnames komen jaarlijks een aantal keer voor) en r4 een uitgewerkt idee: kiezen per veld, relaties overzetten, de oude organisatie verwijderen. *Voorstel:* een eigen uitwerking, of een sectie in dit document.
- **Zichtbaarheid.** Is een inactieve organisatie nog zichtbaar in de catalogus ([#140](../../bronnen/github/2026-12-03b/issues/140.md) r5)? *Voorstel:* alleen *Actief* is openbaar zichtbaar.
- **Verwijderen.** §9 staat verwijderen van concepten toe; wie mag dat?
- **Gebruikersaccounts** (PvE 66) en **aanvullende vragen per type** (§4) worden afzonderlijk uitgewerkt; tot dan open.
- **Aanspreekpunt en contactpersonen.** Het aanspreekpunt gaat over de registratie; PvE 70 vraagt contactpersonen per applicatie. Het document legt de verhouding niet vast, en §6 stap 7 spreekt van *contactpersoon* waar de rest *aanspreekpunt* zegt. Besluit (besluit van de redacteur, 2026-12-01): het Archi-model geldt; het aanspreekpunt is een contactpersoon met `isAanspreekpunt` ([Informatiemodel](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); sinds 2026-12-12 de relatie Organisatie *heeft aanspreekpunt* Gebruikersaccount).
- **Informatiemodel.** Het document verwijst naar de view *Informatiedomein organisatie* van het [Archi-model](../modellen/softwarecatalogus-archi-2026-12-03b.md). Dat model is leidend (besluit van de redacteur, 2026-12-01). Het document wijkt ervan af: *Vereniging of stichting* als organisatietype, geen telefoonnummer, geen sector, samenwerkingtype of relaties tussen organisaties, het aanspreekpunt als gegeven in plaats van als contactpersoon met een account; en het model mist de registratiestatus. [Organisatie](../../specificaties/eisen/organisatie.md) en [Informatiemodel](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie) volgen het model.

## Verantwoording

Status **vervangen** (besluit van de redacteur, 2026-12-03): de specificatie [Organisatie](../../specificaties/eisen/organisatie.md) vervangt het document, dat niet meer wordt bijgewerkt; de besluiten die het document zouden aanpassen, staan alleen in de specificatie en in [Informatiemodel](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md). Daarvoor status **concept**, versie 0.1, opgesteld door de product owner en de architect. De inhoud wordt volledig overgenomen met status *voorgesteld* en gaat boven de issues; de PvE-tekst van 63, 64, 66 en 67 blijft als baseline zichtbaar. Het document noemt zelf PVE-063 en PVE-066 (§1); 64, 65, 67, 68, 69 en 70 raakt het. De 23 acceptatiecriteria uit §9 gaan letterlijk naar de specificaties. Niets uit het document is weggelaten. De issues van de functionaliteitgroep Organisatie hebben een eigen bronduiding: [#139](../issues/139.md), [#447](../issues/447.md), [#140](../issues/140.md), [#141](../issues/141.md), [#142](../issues/142.md), [#143](../issues/143.md), [#144](../issues/144.md), [#74](../issues/74.md), [#73](../issues/73.md) en [#66](../issues/66.md).
