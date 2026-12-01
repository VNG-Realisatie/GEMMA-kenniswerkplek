---
id: issues
type: achtergrond
bijgewerkt: 2026-12-01
---

# Issues als achtergrond

Deze pagina gaat over **GitHub-issues** uit het vorige traject (`VNG-Realisatie/Softwarecatalogus`, project 17 *Realisatie softwarecatalogus*), niet over requirements. Ze maakt geen deel uit van de specificaties: wat hier staat, is geen eis en geen acceptatiecriterium. De specificaties staan in [specificaties/](../specificaties/organisatie.md).

## Hoe issues worden gebruikt

Issues hebben de status **historisch**: gezichtspunten, ideeën en eerdere besluiten. Ze vullen een specificatie aan waar het document en het Archi-model zwijgen, maar gaan daar nooit boven. Elk issue met een PvE-nummer, en elk sub-issue daarvan, heeft een bronduiding in `bronduidingen/issues/<nr>.md`, met de citaten en de onderbouwing. Per issue is één categorie bepaald (AGENTS.md van de wiki, Issues beoordelen); die bepaalt wat er met de inhoud gebeurt:

| Categorie | Wat het betekent | Wat er met de inhoud gebeurt |
|---|---|---|
| goedgekeurd | Een besluitnemer stelde de inhoud vast (besluit, akkoord, uitwerking van de gewenste werking). | Wat de besluitnemer vaststelde, wordt een acceptatiecriterium in de specificatie, met een verwijzing naar de bronduiding. Andere voorstellen uit hetzelfde issue staan op deze pagina. |
| vervallen | Een besluitnemer besloot dat de eis niet nodig is. | De specificatie noemt de eis als vervallen, met het besluit als bron. |
| twijfel | Er is inhoud, maar een besluitnemer stelde die niet vast, of signalen spreken elkaar tegen. | Staat op deze pagina. De specificatie noemt het hooguit als open vraag. |
| niet-goedgekeurd | Een vraag, discussie of voorstel zonder besluit. | Staat op deze pagina. De eis blijft zoals in het PvE, tenzij een document haar uitwerkt. |
| geen-specificatie | Gaat alleen over de realisatie van toen. | Alleen in de bronduiding. |

Een punt van deze pagina wordt pas een specificatie als de redacteur het vaststelt, of als een document of het Archi-model het overneemt.

## Organisatie (PvE 63–71)

Specificaties: [Organisatie](../specificaties/organisatie.md).

| Issue | PvE | Categorie | Gebruik |
|---|---|---|---|
| [#139](../bronduidingen/issues/139.md) | 63 | goedgekeurd | Criteria in [63](../specificaties/organisatie.md#63-zelf-een-organisatie-aanmelden): geen KvK-koppeling, toelichting per organisatietype, melding na indienen. |
| [#447](../bronduidingen/issues/447.md) | sub-issue van #139 | goedgekeurd (ter beoordeling bij de redacteur) | Criterium zichtbaarheid in [64](../specificaties/organisatie.md#64-aanmeldingen-beoordelen-en-activeren). |
| [#140](../bronduidingen/issues/140.md) | 64 | twijfel | Achtergrond, zie hieronder. |
| [#141](../bronduidingen/issues/141.md) | 65 | twijfel | Achtergrond, zie hieronder. |
| [#142](../bronduidingen/issues/142.md) | 66 | twijfel | Achtergrond, zie hieronder. |
| [#143](../bronduidingen/issues/143.md) | 67 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#144](../bronduidingen/issues/144.md) | 68 | goedgekeurd (r4) | Criteria in [68](../specificaties/organisatie.md#68-overzicht-van-aanbieders): contactgegevens en filters. r8 en r13: zie hieronder. |
| [#74](../bronduidingen/issues/74.md) | 69 | twijfel | Achtergrond, zie hieronder. |
| [#73](../bronduidingen/issues/73.md) | 70 | twijfel | Achtergrond, zie hieronder. |
| [#66](../bronduidingen/issues/66.md) | 71 | goedgekeurd (r18) | Criteria in [71](../specificaties/organisatie.md#71-aanvullende-informatie-over-de-organisatie): beschrijvingen en organisatiepagina. r14: zie hieronder. |

### Twijfel en niet-vastgestelde voorstellen

| Issue | PvE | Inhoud | Waarom niet vastgesteld | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#140](../bronduidingen/issues/140.md) | 64 | Acties per status: bij Concept alleen Activeren en Verwijderen, bij Actief Deactiveren met een nieuwe status Deactief; *accepteren* heet *activeren*; het overzicht is te exporteren (r4). Een bevestigingsvraag bij activeren, deactiveren, publiceren en depubliceren (r5). Een gedeactiveerde organisatie is "logischer" niet meer gepubliceerd (r5). | r4 is een voorstel van de leverancier; r5 is een vraag en een opmerking van een besluitnemer bij een test, geen besluit. | [64](../specificaties/organisatie.md#64-aanmeldingen-beoordelen-en-activeren), Open vragen (acties per status); Open vragen (inactief en zichtbaar); de status heet *Inactief* (document). |
| [#141](../bronduidingen/issues/141.md) | 65 | Behoefte: de functioneel beheerder voegt zelf samen, "met zo min mogelijk handelingen"; overnames van leveranciers een paar keer per jaar, herindelingen minder vaak (r3). Werking: een scherm met beide organisaties en het resultaat, per veld kiezen welke waarde blijft, alle relaties overzetten, de oude organisatie verwijderen (r4). | r3 is een behoefte van een besluitnemer, r4 een voorstel van de leverancier; een besluitnemer stelde de werking niet vast. | [65](../specificaties/organisatie.md#65-organisaties-samenvoegen), Open vragen (werking, relaties, de oude organisatie). |
| [#142](../bronduidingen/issues/142.md) | 66 | Overheidsorganisaties ophalen uit TOOI, niet aanmaken (r2); samenwerkingen controleren tegen organisaties.overheid.nl (r3); keuzelijsten voor type, status en rol, geen OIN (r5). | Voorstellen van de leverancier (r2, r5) en een taak van een besluitnemer (r3); "Voor de rest ziet het er goed uit" (r6) is een oordeel over een test. | [66](../specificaties/organisatie.md#66-organisaties-opvoeren), Open vragen (register); typen volgen het Archi-model, statussen het document; geen OIN stemt overeen met [63](../specificaties/organisatie.md#63-zelf-een-organisatie-aanmelden). |
| [#144](../bronduidingen/issues/144.md) r8 | 68 | Kenmerken per organisatie in het overzicht: naam, diensten (functioneel, technisch en applicatiebeheer, implementatieondersteuning, opleidingen), contactpersonen, type organisatie, gedeelde verklaringen (ISO-certificering, convenanten als Common Ground). | Een concept van een besluitnemer: "We willen dit graag verder verfijnen". De rest van het issue (r4) is goedgekeurd. | [68](../specificaties/organisatie.md#68-overzicht-van-aanbieders), Open vragen (kenmerken). |
| [#144](../bronduidingen/issues/144.md) r13 | 68 | Zoekresultaten van applicaties en diensten: naam van de leverancier (aanklikbaar), korte beschrijving, de twee referentiecomponenten die gemeenten het vaakst opgaven, het aantal gemeenten dat de applicatie gebruikt, iconen voor applicatie, dienst en aanbieder. 15% van de zoekopdrachten gaat naar een leverancier, 85% naar een applicatie. | Een voorstel van een besluitnemer dat openstaat: "Aanvullingen en verbetervoorstellen zijn hierin welkom". Gaat vooral over zoeken in het aanbod (functionaliteitgroep Aanbod). | Niet in [68](../specificaties/organisatie.md#68-overzicht-van-aanbieders); terug te zien bij het zoeken in het aanbod. |
| [#74](../bronduidingen/issues/74.md) | 69 | Het overzicht *Pakketten van alle gemeenten en samenwerkingen* in de huidige catalogus, met filters op organisatie (samenwerking, gemeente), referentiecomponent en applicatienaam (r3); filteren op organisatietype (r4); het is "gluren bij de buren" en moet worden getoetst aan de autorisatie (r9). | r3 beschrijft wat er is als antwoord op een vraag, maar stelt niet vast dat PvE 69 zo wordt uitgewerkt; r4 en r9 komen van de leverancier. | [69](../specificaties/organisatie.md#69-overzicht-van-afnemers), Open vragen (filters, ingang). |
| [#73](../bronduidingen/issues/73.md) | 70 | Een contactpersoon is een account, zodat hij zijn gegevens zelf bijwerkt; contact kan bij een voorziening, aanbod en gebruik (r2, r3). Koppelen gebeurt in de wizard voor applicaties (r16, r17). Een leverancier kan alleen de rol aanbod-beheerder kiezen (r9), wat de leverancier tegenspreekt (r10). "Is aanspreekpunt" is een onduidelijke term (r9). Een waarschuwing bij het verwijderen van een gekoppelde contactpersoon (r9). | Voorstellen van de leverancier en opmerkingen van een besluitnemer bij een test; de opmerking over rollen wordt tegengesproken. Geen akkoord over de inhoud. | [70](../specificaties/organisatie.md#70-contactpersonen-per-pakket), Conflicten (aanspreekpunt en contactpersoon) en Open vragen. Rollen per organisatie horen bij PvE 79 (Toegangsbeveiliging). |
| [#66](../bronduidingen/issues/66.md) r14 | 71 | Een organisatie geeft op haar pagina aan van welke samenwerkingen en communities zij lid is; die mogen namens haar gebruik melden, dat zij zelf niet kan bewerken. | Voorstel van de leverancier, niet opgenomen in het akkoord van r18. Past bij *is deelnemer van* en *registreert voor deelnemer* in het Archi-model. | [71](../specificaties/organisatie.md#71-aanvullende-informatie-over-de-organisatie), Open vragen. |

### Niet-goedgekeurd

| Issue | PvE | Inhoud | Waarom niet goedgekeurd | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#143](../bronduidingen/issues/143.md) | 67 | Een ingelogde gemeente of samenwerking registreert een aanbieder *plaatsvervangend*, met het aanmeldformulier en automatisch aanvullen van de naam, als onderdeel van de wizards voor gebruik; geen aparte beheerfunctie (r2, r3, r5). | Alleen voorstellen van de leverancier, zonder reactie van een besluitnemer. | [67](../specificaties/organisatie.md#67-een-ontbrekende-aanbieder-registreren) blijft *bestaand*, met het conflict met het document als open vraag. |
