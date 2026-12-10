# Issues als achtergrond

Deze pagina gaat over **GitHub-issues** uit het vorige traject (`VNG-Realisatie/Softwarecatalogus`, project 17 *Realisatie softwarecatalogus*), niet over requirements. Ze maakt geen deel uit van de specificaties: wat hier staat, is geen eis en geen acceptatiecriterium. De specificaties staan in `specificaties/`: [Organisatie](../specificaties/eisen/organisatie.md), [Aanbod](../specificaties/eisen/aanbod.md), [Gebruik](../specificaties/eisen/gebruik.md), [Referentiearchitectuur](../specificaties/eisen/referentiearchitectuur.md), [Toegangsbeveiliging](../specificaties/eisen/toegangsbeveiliging.md), [Beheren content en configuratie](../specificaties/eisen/beheren-content-en-configuratie.md), [Data-migratie](../specificaties/data-migratie/data-migratie.md), [API en informatiemodel](../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md) en [Niet-functionele eisen](../specificaties/eisen/niet-functioneel.md).

## Hoe issues worden gebruikt

Issues hebben de status **historisch**: ze vullen een specificatie aan waar het document en het Archi-model zwijgen, maar gaan daar nooit boven. Hoe ze worden geselecteerd en gelezen, en wat elke categorie met de inhoud doet, staat in [Bronnen](bronnen.md#issues-lezen-en-filteren). Elk geselecteerd issue heeft een bronduiding in `bronduidingen/issues/<nr>.md`, met de citaten en de onderbouwing. Een punt van deze pagina wordt pas een specificatie als de redacteur het vaststelt, of als een document of het Archi-model het overneemt.

## Organisatie (PvE 63–71)

Specificaties: [Organisatie](../specificaties/eisen/organisatie.md).

| Issue | PvE | Categorie | Gebruik |
|---|---|---|---|
| [#139](../bronduidingen/issues/139.md) | 63 | goedgekeurd | Criteria in [63](../specificaties/eisen/organisatie.md#63-zelf-een-organisatie-aanmelden): geen KvK-koppeling, toelichting per organisatietype, melding na indienen. |
| [#447](../bronduidingen/issues/447.md) | sub-issue van #139 | goedgekeurd | Criterium zichtbaarheid in [64](../specificaties/eisen/organisatie.md#64-aanmeldingen-beoordelen-en-activeren). |
| [#140](../bronduidingen/issues/140.md) | 64 | twijfel | Achtergrond, zie hieronder. |
| [#141](../bronduidingen/issues/141.md) | 65 | twijfel | Achtergrond, zie hieronder. |
| [#142](../bronduidingen/issues/142.md) | 66 | twijfel | Achtergrond, zie hieronder. |
| [#143](../bronduidingen/issues/143.md) | 67 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#144](../bronduidingen/issues/144.md) | 68 | goedgekeurd (r4) | Criteria in [68](../specificaties/eisen/organisatie.md#68-overzicht-van-aanbieders): contactgegevens en filters. r8 en r13: zie hieronder. |
| [#74](../bronduidingen/issues/74.md) | 69 | twijfel | Achtergrond, zie hieronder. |
| [#73](../bronduidingen/issues/73.md) | 70 | twijfel | Achtergrond, zie hieronder. |
| [#66](../bronduidingen/issues/66.md) | 71 | goedgekeurd (r18) | Criteria in [71](../specificaties/eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie): beschrijvingen en organisatiepagina. r14: zie hieronder. |

### Twijfel en niet-vastgestelde voorstellen

| Issue | PvE | Inhoud | Waarom niet vastgesteld | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#140](../bronduidingen/issues/140.md) | 64 | Acties per status: bij Concept alleen Activeren en Verwijderen, bij Actief Deactiveren met een nieuwe status Deactief; *accepteren* heet *activeren*; het overzicht is te exporteren (r4). Een bevestigingsvraag bij activeren, deactiveren, publiceren en depubliceren (r5). Een gedeactiveerde organisatie is "logischer" niet meer gepubliceerd (r5). | r4 is een voorstel van de leverancier; r5 is een vraag en een opmerking van een besluitnemer bij een test, geen besluit. | [64](../specificaties/eisen/organisatie.md#64-aanmeldingen-beoordelen-en-activeren), Open vragen (acties per status); Open vragen (inactief en zichtbaar); de status heet *Inactief* (document). |
| [#141](../bronduidingen/issues/141.md) | 65 | Behoefte: de functioneel beheerder voegt zelf samen, "met zo min mogelijk handelingen"; overnames van leveranciers een paar keer per jaar, herindelingen minder vaak (r3). Werking: een scherm met beide organisaties en het resultaat, per veld kiezen welke waarde blijft, alle relaties overzetten, de oude organisatie verwijderen (r4). | r3 is een behoefte van een besluitnemer, r4 een voorstel van de leverancier; een besluitnemer stelde de werking niet vast. | [65](../specificaties/eisen/organisatie.md#65-organisaties-samenvoegen), Open vragen (werking, relaties, de oude organisatie). |
| [#142](../bronduidingen/issues/142.md) | 66 | Overheidsorganisaties ophalen uit TOOI, niet aanmaken (r2); samenwerkingen controleren tegen organisaties.overheid.nl (r3); keuzelijsten voor type, status en rol, geen OIN (r5). | Voorstellen van de leverancier (r2, r5) en een taak van een besluitnemer (r3); "Voor de rest ziet het er goed uit" (r6) is een oordeel over een test. | [66](../specificaties/eisen/organisatie.md#66-organisaties-opvoeren), Acceptatiecriteria (signaal uit een register); typen volgen het Archi-model, statussen het document; geen OIN stemt overeen met [63](../specificaties/eisen/organisatie.md#63-zelf-een-organisatie-aanmelden). |
| [#144](../bronduidingen/issues/144.md) r8 | 68 | Kenmerken per organisatie in het overzicht: naam, diensten (functioneel, technisch en applicatiebeheer, implementatieondersteuning, opleidingen), contactpersonen, type organisatie, gedeelde verklaringen (ISO-certificering, convenanten als Common Ground). | Een concept van een besluitnemer: "We willen dit graag verder verfijnen". De rest van het issue (r4) is goedgekeurd. | [68](../specificaties/eisen/organisatie.md#68-overzicht-van-aanbieders), Open vragen (kenmerken). |
| [#144](../bronduidingen/issues/144.md) r13 | 68 | Zoekresultaten van applicaties en diensten: naam van de leverancier (aanklikbaar), korte beschrijving, de twee referentiecomponenten die gemeenten het vaakst opgaven, het aantal gemeenten dat de applicatie gebruikt, iconen voor applicatie, dienst en aanbieder. 15% van de zoekopdrachten gaat naar een leverancier, 85% naar een applicatie. | Een voorstel van een besluitnemer dat openstaat: "Aanvullingen en verbetervoorstellen zijn hierin welkom". Gaat vooral over zoeken in het aanbod (functionaliteitgroep Aanbod). | Niet in [68](../specificaties/eisen/organisatie.md#68-overzicht-van-aanbieders); terug te zien bij het zoeken in het aanbod. |
| [#74](../bronduidingen/issues/74.md) | 69 | Het overzicht *Applicaties van alle gemeenten en samenwerkingen* in de huidige catalogus, met filters op organisatie (samenwerking, gemeente), referentiecomponent en applicatienaam (r3); filteren op organisatietype (r4); het is "gluren bij de buren" en moet worden getoetst aan de autorisatie (r9). | r3 beschrijft wat er is als antwoord op een vraag, maar stelt niet vast dat PvE 69 zo wordt uitgewerkt; r4 en r9 komen van de leverancier. | [69](../specificaties/eisen/organisatie.md#69-overzicht-van-afnemers), Open vragen (filters, ingang). |
| [#73](../bronduidingen/issues/73.md) | 70 | Een contactpersoon is een account, zodat hij zijn gegevens zelf bijwerkt; contact kan bij een voorziening, aanbod en gebruik (r2, r3). Een leverancier kan alleen de rol aanbod-beheerder kiezen (r9), wat de leverancier tegenspreekt (r10). "Is aanspreekpunt" is een onduidelijke term (r9). Een waarschuwing bij het verwijderen van een gekoppelde contactpersoon (r9). | Voorstellen van de leverancier en opmerkingen van een besluitnemer bij een test; de opmerking over rollen wordt tegengesproken. Geen akkoord over de inhoud. | [70](../specificaties/eisen/organisatie.md#70-contactpersonen-per-applicatie), Conflicten (aanspreekpunt en contactpersoon) en Open vragen. Rollen per organisatie horen bij PvE 79 (Toegangsbeveiliging). |
| [#66](../bronduidingen/issues/66.md) r14 | 71 | Een organisatie geeft op haar pagina aan van welke samenwerkingen en communities zij lid is; die mogen namens haar gebruik melden, dat zij zelf niet kan bewerken. | Voorstel van de leverancier, niet opgenomen in het akkoord van r18. Past bij *is deelnemer van* en *registreert voor deelnemer* in het Archi-model. | [71](../specificaties/eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie), Open vragen. |

### Niet-goedgekeurd

| Issue | PvE | Inhoud | Waarom niet goedgekeurd | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#143](../bronduidingen/issues/143.md) | 67 | Een ingelogde gemeente of samenwerking registreert een aanbieder *plaatsvervangend*, met het aanmeldformulier en automatisch aanvullen van de naam, als onderdeel van het registreren van gebruik; geen aparte beheerfunctie (r2, r3, r5). | Alleen voorstellen van de leverancier, zonder reactie van een besluitnemer. | [67](../specificaties/eisen/organisatie.md#67-een-ontbrekende-aanbieder-registreren) blijft *bestaand*, met het conflict met het document als open vraag. |

## Aanbod (PvE 1–21)

Specificaties: [Aanbod](../specificaties/eisen/aanbod.md).

| Issue | PvE | Categorie | Gebruik |
|---|---|---|---|
| [#3](../bronduidingen/issues/3.md) | 1 | goedgekeurd | Criteria in [1](../specificaties/eisen/aanbod.md#1-zoeken-en-filteren-op-standaarden): de standaarden komen uit de GEMMA en verschijnen bij een referentiecomponent. |
| [#4](../bronduidingen/issues/4.md) | 2 | goedgekeurd | Criteria in [2](../specificaties/eisen/aanbod.md#2-software-registreren-en-classificeren): classificeren met referentiecomponenten (r5), versies naar hosting (r10). r10 en r12: zie hieronder. |
| [#5](../bronduidingen/issues/5.md) | 3 | goedgekeurd | Criterium in [3](../specificaties/eisen/aanbod.md#3-contactpersoon-per-applicatie): een contactpersoon mag een gebruiker zijn (r3). r7 en r16: zie hieronder. |
| [#6](../bronduidingen/issues/6.md) | 4 | goedgekeurd | Criteria in [4](../specificaties/eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten): standaarden via referentiecomponenten, testrapporten (r3), per standaardversie (r13). |
| [#284](../bronduidingen/issues/284.md) | context bij 1 en 4 | goedgekeurd | Criteria in [4](../specificaties/eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten): standaardversies bij een applicatie gegroepeerd naar hun status (r5); compliant op een standaardversie (r7). |
| [#7](../bronduidingen/issues/7.md) | 5 | goedgekeurd | Criteria in [5](../specificaties/eisen/aanbod.md#5-licentievorm): eigen waardenlijst (r3), volgorde (r8), vijf open source licenties (r11). De voorzet in r3: zie hieronder. |
| [#8](../bronduidingen/issues/8.md) | 6 | goedgekeurd | Criteria in [6](../specificaties/eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen): signaal en in beheer nemen (r14). |
| [#9](../bronduidingen/issues/9.md) | 7 | goedgekeurd | Criterium in [7](../specificaties/eisen/aanbod.md#7-on-premise-of-cloud): meerdere hostingopties (r11). r4: zie hieronder. |
| [#10](../bronduidingen/issues/10.md) | 8 | twijfel | Achtergrond, zie hieronder. |
| [#11](../bronduidingen/issues/11.md) | 9 | twijfel | Achtergrond, zie hieronder. |
| [#12](../bronduidingen/issues/12.md) | 10 | goedgekeurd | Criteria in [10](../specificaties/eisen/aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder): het proces en wat de gebruik-beheerder invult (r8, r12). |
| [#13](../bronduidingen/issues/13.md) | 11 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#14](../bronduidingen/issues/14.md) | 12 | twijfel | Achtergrond, zie hieronder. |
| [#15](../bronduidingen/issues/15.md) | 12a | goedgekeurd | Criteria in [12a](../specificaties/eisen/aanbod.md#12a-exporteren-naar-een-spreadsheet): aanbod en gebruik (r11), alleen eigen gegevens (r6), naam en id (r13), niets wat de gebruiker niet mag zien (r16). |
| [#16](../bronduidingen/issues/16.md) | 13 | goedgekeurd | Criteria in [12a](../specificaties/eisen/aanbod.md#12a-exporteren-naar-een-spreadsheet) en [13](../specificaties/eisen/aanbod.md#13-importeren-uit-een-spreadsheet): Excel (r3). |
| [#38](../bronduidingen/issues/38.md) | 14 | goedgekeurd | Criteria in [14](../specificaties/eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie): hostinglocatie en jurisdictie in plaats van de cloudprovider (r13). r9 en r11: zie hieronder. |
| [#37](../bronduidingen/issues/37.md) | 15 | twijfel | Achtergrond, zie hieronder. |
| [#36](../bronduidingen/issues/36.md) | 16 | goedgekeurd | Criteria in [16](../specificaties/eisen/aanbod.md#16-diensten-bij-een-applicatie): diensttype uit een keuzelijst (r3, r8); r6 in Open vragen. r4: zie hieronder. |
| [#35](../bronduidingen/issues/35.md) | 17 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#34](../bronduidingen/issues/34.md) | 18 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#33](../bronduidingen/issues/33.md) | 19 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#32](../bronduidingen/issues/32.md) | 20 | twijfel | Achtergrond, zie hieronder. |
| [#31](../bronduidingen/issues/31.md) | 21 | goedgekeurd | Criteria in [21](../specificaties/eisen/aanbod.md#21-applicaties-vergelijken): eigenschappen en aantal afnemers (r3). |

Issues van andere functionaliteitgroepen die hier gebruikt worden: [#54](../bronduidingen/issues/54.md) (PvE 42, goedgekeurd), r6 voor leveranciers in [6](../specificaties/eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen) en [20](../specificaties/eisen/aanbod.md#20-statistieken); [#58](../bronduidingen/issues/58.md) (PvE 38, twijfel) en [#114](../bronduidingen/issues/114.md) (PvE 72, vervallen): zie hieronder.

### Twijfel en niet-vastgestelde voorstellen

| Issue | PvE | Inhoud | Waarom niet vastgesteld | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#4](../bronduidingen/issues/4.md) r10, r12 | 2 | Twee ja/nee-vragen in het formulier: gehost door de leverancier, zelf te hosten door de gemeente (r10). Applicatietype, categorie, functionaliteiten en doelgroepen "op dit moment (nog) overbodig" (r10). Meerdere sectoren "voor nu buiten scope" (r12). | De hostingvragen wijken af van het Archi-model, dat leidend is voor gegevens; "(nog) overbodig" is voorzichtig; r12 is planning van de oplevering van toen. | [2](../specificaties/eisen/aanbod.md#2-software-registreren-en-classificeren): de versieregel en het logo van r10 zijn criteria; meerdere sectoren zijn in scope en zelf hosten is vertaald naar het model, beide besluiten van de redacteur. |
| [#5](../bronduidingen/issues/5.md) r7, r16 | 3 | Een contactpersoon tonen met voornaam, tussenvoegsel en achternaam; alleen gebruikers van de eigen organisatie kiezen. | Opmerkingen van een besluitnemer bij een test; de tweede is een "aandachtspunt voor later". | [3](../specificaties/eisen/aanbod.md#3-contactpersoon-per-applicatie): alleen eigen accounts, besluit van de redacteur. |
| [#7](../bronduidingen/issues/7.md) r3 | 5 | Een indeling van licenties: propriëtair met EULA, maatwerk met overdracht van rechten, open source, dual licensing. | Een voorzet "waarvoor nog herkenbare namen bedacht worden"; het Archi-model kent open source en gesloten. | Niet. |
| [#9](../bronduidingen/issues/9.md) r4 | 7 | Een keuzelijst *Hosting* met n.v.t., cloud, on-premise, Amazon, Azure, AWS en Anders. | Voorstel van de leverancier; het Archi-model scheidt het dienstverleningsmodel van de provider. | Niet; de provider hoort bij [14](../specificaties/eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie). |
| [#10](../bronduidingen/issues/10.md) | 8 | Meerdere klanten tegelijk toevoegen (r11); het issue een duplicaat van #12 (r4, leverancier). | r11 is een open punt bij een test; r4 is tegengesproken in [#12](../bronduidingen/issues/12.md) r8. | Niet; PvE 8 en 10 blijven apart. |
| [#11](../bronduidingen/issues/11.md) | 9 | Eén overzicht: het zoekscherm voor applicaties met een filter *geregistreerd door*, waarin de functioneel beheerder alle concept-applicaties wijzigt en een gebruik-beheerder alleen de eigen (r3, r10). | "dat kan mogelijk" (r3) is voorwaardelijk; r10 is een aantekening. | [9](../specificaties/eisen/aanbod.md#9-overzicht-van-door-derden-geregistreerde-applicaties-en-aanbieders) (het filter, alleen voor afnemers en de functioneel beheerder) en [10](../specificaties/eisen/aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder) (wie een concept wijzigt): besluiten van de redacteur. |
| [#14](../bronduidingen/issues/14.md) | 12 | Filteren op diensttype, leverancier, applicaties en referentiecomponent (r3). | "Het lijkt me": een voorzichtige formulering. | [12](../specificaties/eisen/aanbod.md#12-zoeken-en-filteren-op-diensten): de filters zijn een besluit van de redacteur. |
| [#32](../bronduidingen/issues/32.md) | 20 | Elf mogelijke statistieken voor gemeenten en samenwerkingen en acht voor leveranciers (r3). | Uitdrukkelijk "meerdere mogelijkheden", geen keuze. | [20](../specificaties/eisen/aanbod.md#20-statistieken): de redacteur nam de lijst over als criteria. |
| [#37](../bronduidingen/issues/37.md) | 15 | De aanbieder geeft de hostingopties, de afnemer kiest de afgenomen optie (r3); de opties mogen via de back-end worden aangepast (r10). | "zal wel", met overleg erna; r10 gaat over de bouw. | [15](../specificaties/eisen/aanbod.md#15-waar-een-gebruikte-applicatie-draait): de werking van r3 is een besluit van de redacteur, met de cloudprovider erbij. |
| [#36](../bronduidingen/issues/36.md) r4 | 16 | Een knop op de pagina van een applicatie naar het formulier voor een dienst. | Voorstel van de leverancier. | Niet. |
| [#38](../bronduidingen/issues/38.md) r9, r11 | 14 | Hosting als voorziening (r9, 2025); jurisdictie Nederland, EU en buiten EU (r11). | r9 is vervangen door het Archi-model (hosting bij de applicatie); de waarden van r11 wijken af van het model (EU, US). | [14](../specificaties/eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie): de waarden zijn een besluit van de redacteur en een [todo](../todo.md) voor het model. |
| [#58](../bronduidingen/issues/58.md) | 38 | De leverancier leest PvE 38 als het accepteren van voorgestelde gebruiken (PvE 8), een besluitnemer als snel toevoegen vanuit zoekresultaten. | Geen van beide vastgesteld. | [8](../specificaties/eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren): besluit van de redacteur: accepteren is uitgewerkt bij PvE 38 ([todo](../todo.md), Doorgeschoven uit Aanbod). |
| [#114](../bronduidingen/issues/114.md) r6, r12 | 72 | Een export bevat wat op dat moment gefilterd is (r6); "het exporteren van csv-bestanden voor eigen gebruik" (r12). | Het issue is vervallen; r6 ging over de AMEFF-export. | [12a](../specificaties/eisen/aanbod.md#12a-exporteren-naar-een-spreadsheet): selectie en CSV als extra exportformaat zijn besluiten van de redacteur. |
| [#144](../bronduidingen/issues/144.md) r13 | 68 | Zoekresultaten van applicaties en diensten: naam van de leverancier, korte beschrijving, de twee referentiecomponenten die gemeenten het vaakst opgaven, het aantal gemeenten, iconen. | Een voorstel van een besluitnemer dat openstaat voor aanvullingen. | Niet in [1](../specificaties/eisen/aanbod.md#1-zoeken-en-filteren-op-standaarden). |

### Niet-goedgekeurd

| Issue | PvE | Inhoud | Waarom niet goedgekeurd | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#13](../bronduidingen/issues/13.md) | 11 | Tests van de leverancier; de prioriteit was voor VNG laag (r2). | Een mededeling over planning, geen besluit over de inhoud. | [11](../specificaties/eisen/aanbod.md#11-advies-met-ai): de voorwaarde is uitgelegd in een besluit van de redacteur. |
| [#33](../bronduidingen/issues/33.md) | 19 | Een tabel voor diensten, en de vraag welke opties er zijn voor een prijsmodel (r4). | Alleen de leverancier reageert. | [16](../specificaties/eisen/aanbod.md#16-diensten-bij-een-applicatie): een dienst heeft een prijsmodel, besluit van de redacteur. |
| [#34](../bronduidingen/issues/34.md) | 18 | Alleen wie het product gebruikt, mag een beoordeling geven (r2). | Voorstel van de leverancier. | [18](../specificaties/eisen/aanbod.md#18-dienstverleners-beoordelen): vraag aan de product owner ([todo](../todo.md)). |
| [#35](../bronduidingen/issues/35.md) | 17 | De eis is gedekt doordat een gebruik naar een aanbod verwijst (r2). | Een vraag van de leverancier. | [17](../specificaties/eisen/aanbod.md#17-afgenomen-diensten-registreren): het informatiemodel kent een gebruik van een dienst. |

## Gebruik (PvE 31–46)

Specificaties: [Gebruik](../specificaties/eisen/gebruik.md).

| Issue | PvE | Categorie | Gebruik |
|---|---|---|---|
| [#22](../bronduidingen/issues/22.md) | 31 | twijfel | Achtergrond, zie hieronder. |
| [#21](../bronduidingen/issues/21.md) | 32 | twijfel | Achtergrond, zie hieronder. |
| [#20](../bronduidingen/issues/20.md) | 33 | goedgekeurd | Criteria in [33](../specificaties/eisen/gebruik.md#33-gluren-bij-de-buren) (gemeenten en samenwerkingen kijken bij elkaar) en [32](../specificaties/eisen/gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik) (overige overheden), r3. |
| [#19](../bronduidingen/issues/19.md) | 34 | goedgekeurd | Criteria in [34](../specificaties/eisen/gebruik.md#34-afnemers-en-vergelijkbare-applicaties-bij-een-applicatie): het doel (r3), het aantal en de namen van de afnemers, doorklikken (r6). r5 en r7: zie hieronder. |
| [#18](../bronduidingen/issues/18.md) | 35 | twijfel | Achtergrond, zie hieronder. |
| [#17](../bronduidingen/issues/17.md) | 36 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#59](../bronduidingen/issues/59.md) | 37 | goedgekeurd | Criteria in [37](../specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties): de interne notitie, alleen voor de eigen organisatie (r3). |
| [#58](../bronduidingen/issues/58.md) | 38 | twijfel | Achtergrond, zie hieronder. |
| [#57](../bronduidingen/issues/57.md) | 39 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#56](../bronduidingen/issues/56.md) | 40 | goedgekeurd | Criterium in [40](../specificaties/eisen/gebruik.md#40-koppelingen-registreren): de buitengemeentelijke voorzieningen komen uit de GEMMA (r4). |
| [#55](../bronduidingen/issues/55.md) | 41 | goedgekeurd | Criterium in [41](../specificaties/eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling): kiezen uit de standaarden van de gekoppelde applicaties (r3). |
| [#54](../bronduidingen/issues/54.md) | 42 | goedgekeurd | Criteria in [42](../specificaties/eisen/gebruik.md#42-statistieken-over-het-eigen-applicatieoverzicht): vier statistieken voor gemeenten en samenwerkingen (r6); die voor leveranciers in [Aanbod 20](../specificaties/eisen/aanbod.md#20-statistieken). r4: zie hieronder. |
| [#53](../bronduidingen/issues/53.md) | 43 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#52](../bronduidingen/issues/52.md) | 44 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#51](../bronduidingen/issues/51.md) | 45 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#49](../bronduidingen/issues/49.md) | 46 | niet-goedgekeurd | Achtergrond, zie hieronder. |

Issues van andere functionaliteitgroepen die hier gebruikt worden: [#105](../bronduidingen/issues/105.md) (PvE 84, goedgekeurd), r5 in [32](../specificaties/eisen/gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik), [34](../specificaties/eisen/gebruik.md#34-afnemers-en-vergelijkbare-applicaties-bij-een-applicatie), [37](../specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties) en [39](../specificaties/eisen/gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten), r3 in [39](../specificaties/eisen/gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten).

### Twijfel en niet-vastgestelde voorstellen

| Issue | PvE | Inhoud | Waarom niet vastgesteld | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#22](../bronduidingen/issues/22.md) | 31 | PvE 31 gaat over de applicaties van één gemeente of samenwerking, PvE 32 over die van allen (r3). | Bevestigt alleen het PvE. | [31](../specificaties/eisen/gebruik.md#31-het-eigen-applicatieoverzicht-filteren): afgeleid uit de PvE-tekst. |
| [#21](../bronduidingen/issues/21.md) | 32 | Het overzicht gaat over alle door gemeenten en samenwerkingen opgevoerde applicaties (r3). | Bevestigt alleen het PvE. | [32](../specificaties/eisen/gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik): als PvE-tekst. |
| [#19](../bronduidingen/issues/19.md) r5, r7 | 34 | Vergelijkbare applicaties bepalen via dezelfde referentiecomponenten, gesorteerd op overlap (r5); het vergelijken is van eis naar wens gegaan (r7). | Voorstellen van de leverancier; een besluitnemer kon r5 "niet helemaal volgen" (r6), en bevestigde r7 niet. | [34](../specificaties/eisen/gebruik.md#34-afnemers-en-vergelijkbare-applicaties-bij-een-applicatie): vergelijkbare applicaties zijn een besluit van de redacteur, op de referentiecomponenten waarvoor afnemers de applicatie gebruiken en anders op die van r5; het vergelijken blijft deel van de eis. |
| [#18](../bronduidingen/issues/18.md) | 35 | Een plus-icoon in de applicatie- en leveranciersoverzicht om een applicatie aan het eigen landschap toe te voegen (r3); actieknoppen bij de zoekresultaten (r4). | r3 beschrijft de huidige catalogus; r4 is een voorstel van de leverancier. | [35](../specificaties/eisen/gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht): toevoegen met één handeling vanuit elk overzicht is een besluit van de redacteur. |
| [#54](../bronduidingen/issues/54.md) r4 | 42 | Het vergelijken met andere gemeenten gaat later naar een wens. | Voorstel van de leverancier. | Niet; het vergelijken blijft deel van [42](../specificaties/eisen/gebruik.md#42-statistieken-over-het-eigen-applicatieoverzicht). |
| [#58](../bronduidingen/issues/58.md) | 38 | Een applicatie direct vanuit de zoekresultaten toevoegen met een plus-teken (r3); de leverancier leest de eis als het accepteren van voorgestelde gebruiken (r2, r4). | "Het zou mooi zijn": een wens; de lezing van de leverancier heeft geen besluit. | [38](../specificaties/eisen/gebruik.md#38-voorgestelde-gebruiken-bevestigen): het accepteren is er uitgewerkt (besluit van de redacteur, [Aanbod 8](../specificaties/eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren)); snel toevoegen vanuit de zoekresultaten (r3) is een besluit van de redacteur in [35](../specificaties/eisen/gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht). |

### Niet-goedgekeurd

| Issue | PvE | Inhoud | Waarom niet goedgekeurd | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#17](../bronduidingen/issues/17.md) | 36 | "vooralsnog is het alleen gemeenten"; vergelijken op contractwaarde is lastig (r3). Het label `Buiten scope oplevering`; de leverancier stelde voor er een wens van te maken (r5). | Geen besluit over de inhoud ("We gaan het verder uitwerken"); het label is planning van toen. | [36](../specificaties/eisen/gebruik.md#36-contractinformatie): eis of wens is een vraag aan de product owner ([todo](../todo.md)); de prijs is een besluit van de redacteur. |
| [#57](../bronduidingen/issues/57.md) | 39 | Een organisatie meldt zich zelf aan als deelnemer van een samenwerking; een gebruik legt vast welke samenwerking het registreerde (r3). | Alleen de leverancier reageert. | [39](../specificaties/eisen/gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten): wie de deelname vastlegt, is een vraag aan de product owner ([todo](../todo.md)). |
| [#53](../bronduidingen/issues/53.md) | 43 | Herhaalt het PvE. | Geen reactie van een besluitnemer. | [43](../specificaties/eisen/gebruik.md#43-advies-met-ai-over-het-eigen-landschap): alleen het PvE. |
| [#52](../bronduidingen/issues/52.md) | 44 | Herhaalt het PvE. | Geen reactie van een besluitnemer. | [44](../specificaties/eisen/gebruik.md#44-gegevens-uitwisselen-met-externe-bronnen): alleen het PvE. |
| [#51](../bronduidingen/issues/51.md) | 45 | Herhaalt het PvE. | Geen reactie van een besluitnemer. | [45](../specificaties/eisen/gebruik.md#45-koppelingendiagram): alleen het PvE. |
| [#49](../bronduidingen/issues/49.md) | 46 | Herhaalt het PvE. | Geen reactie van een besluitnemer. | [46](../specificaties/eisen/gebruik.md#46-applicaties-beoordelen): vraag aan de product owner ([todo](../todo.md)). |

## Referentiearchitectuur (PvE 72–77)

Specificaties: [Referentiearchitectuur](../specificaties/eisen/referentiearchitectuur.md). Het vastgestelde [document Acceptatiecriteria referentiearchitectuur](../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) gaat boven elk issue; de issues van 2025 nemen zijn criteria over en vullen ze aan.

| Issue | PvE | Categorie | Gebruik |
|---|---|---|---|
| [#72](../bronduidingen/issues/72.md) | 72 | goedgekeurd | Criteria in [72](../specificaties/eisen/referentiearchitectuur.md#72-applicatieoverzicht-exporteren-als-ameff-bestand): inhoud van fase 1, mappen, Object ID, plotten (r21), `Bron=Softwarecatalogus` (r34), bestandsnaam; eigenschappen op naam (r27) in [73](../specificaties/eisen/referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren). De doorhaling van het criterium "lijst van in te voegen pakketten" en r23: zie hieronder. |
| [#114](../bronduidingen/issues/114.md) | sub-issue van #72 | vervallen | r6 als uitleg in [72](../specificaties/eisen/referentiearchitectuur.md#72-applicatieoverzicht-exporteren-als-ameff-bestand): de export bevat het gefilterde applicatieoverzicht. |
| [#113](../bronduidingen/issues/113.md), [#115](../bronduidingen/issues/115.md) | sub-issues van #72 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#107](../bronduidingen/issues/107.md)–[#112](../bronduidingen/issues/112.md) | sub-issues van #72 | geen-specificatie | Alleen realisatie; de eisen staan in het document. |
| [#71](../bronduidingen/issues/71.md) | 73 | goedgekeurd | Criteria in [73](../specificaties/eisen/referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren): bestand kiezen, alleen geldige bestanden, resultaat (r7, r13); de basis-URL in de configuratie (r13) in [76](../specificaties/eisen/referentiearchitectuur.md#76-doorverwijzen-naar-gemma-online). |
| [#116](../bronduidingen/issues/116.md)–[#121](../bronduidingen/issues/121.md) | sub-issues van #71 | geen-specificatie | Alleen realisatie; de eisen staan in het document. |
| [#122](../bronduidingen/issues/122.md) | sub-issue van #71 | goedgekeurd | Criteria in [77](../specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view): korte titel en toelichting (r8), dubbele titel (r14); de link met het Object ID (r14) in [76](../specificaties/eisen/referentiearchitectuur.md#76-doorverwijzen-naar-gemma-online). |
| [#123](../bronduidingen/issues/123.md) | sub-issue van #71 | goedgekeurd | Criteria in [77](../specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view): zoomen en navigeren (r11, r12), uitleg (r11). Het toetsenbord (r7): zie hieronder. |
| [#124](../bronduidingen/issues/124.md) | sub-issue van #71 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#70](../bronduidingen/issues/70.md) | 74 | goedgekeurd | Criteria in [74](../specificaties/eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten): alleen lezen (r14), testbaar is gedocumenteerd (r18). |
| [#146](../bronduidingen/issues/146.md) | sub-issue van #70 | goedgekeurd | Criteria in [74](../specificaties/eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten): de filters (r3, r4); domeinen (r11) in Conflicten. |
| [#148](../bronduidingen/issues/148.md) | sub-issue van #70 | goedgekeurd | Criteria in [74](../specificaties/eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten) (de API) en [73](../specificaties/eisen/referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren) (Object ID, release, meerdere modellen). |
| [#106](../bronduidingen/issues/106.md) | 75 | goedgekeurd | Criterium in [75](../specificaties/eisen/referentiearchitectuur.md#75-uitleg-bij-gemma-concepten): de API, ook in de views. |
| [#69](../bronduidingen/issues/69.md) | 76 | goedgekeurd | Criteria in [76](../specificaties/eisen/referentiearchitectuur.md#76-doorverwijzen-naar-gemma-online): links bij standaarden en in views (r5), de URL (r8), de link op een icoon (r12). |
| [#68](../bronduidingen/issues/68.md) | 77 | goedgekeurd | Criteria in [77](../specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view): welke views (r4, r10), lettertype (r16), browsers (r19), notes (r23). De laadtijd (r11): zie hieronder. |
| [#154](../bronduidingen/issues/154.md) | sub-issue van #68 | vervallen | Het criterium dat het bevatte, staat in het document en blijft gelden in [77](../specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view). |
| [#160](../bronduidingen/issues/160.md) | context bij 77, via #154 | goedgekeurd (r11, r12) | Criteria in [77](../specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view): melding bij het laden van een grote view (r11, r12). De norm (r14), de browsers (r7) en de hardware (r9): zie hieronder. |

### Twijfel en niet-vastgestelde voorstellen

| Issue | PvE | Inhoud | Waarom niet vastgesteld | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#72](../bronduidingen/issues/72.md) r19 | 72 | Het criterium "De exportfunctionaliteit kan worden aangeroepen met als parameter een lijst van in te voegen pakketten en koppelingen" is in het issue doorgehaald, nadat de leverancier het "niet relevant/toerijkend met de nieuwe API" noemde. | Geen besluitnemer bevestigde de doorhaling; het document (vastgesteld) gaat boven het issue. | [72](../specificaties/eisen/referentiearchitectuur.md#72-applicatieoverzicht-exporteren-als-ameff-bestand): het criterium van het document geldt, met [#114](../bronduidingen/issues/114.md) r6 als uitleg. |
| [#72](../bronduidingen/issues/72.md) r23 | 72 | Wat er bij aanbod en gebruik in de export hoort: de leverancier als actor, de standaarden van een applicatie, koppelingen tussen gebruik en met landelijke voorzieningen. | Voorstel van de leverancier; een besluitnemer was het eens met de afbakening van fase 1, niet met deze lijst. | [72](../specificaties/eisen/referentiearchitectuur.md#72-applicatieoverzicht-exporteren-als-ameff-bestand): de inhoud volgt de map *AMEFF export* van het Archi-model (besluit van de redacteur). |
| [#68](../bronduidingen/issues/68.md) r11 | 77 | 30 seconden voor de grootste view is "te lang", 3 seconden "heel mooi". | Een oordeel bij een test, geen norm. | [77](../specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view): de norm van 3 seconden is een besluit van de redacteur. |
| [#160](../bronduidingen/issues/160.md) r13, r14, r16 | 77 | Gemiddeld 3 seconden per stap (view, gebruik, applicaties, deelnemingen) en 11 seconden in totaal, met de grootste view als testgeval. | Een "afspraak" die de leverancier meldt; een besluitnemer test ertegen (r16), maar stelt de norm niet zelf. | [77](../specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view): 3 seconden voor view en applicatieoverzicht samen, tot de view bedienbaar is, met de grootste view en het grootste applicatieoverzicht als testgeval (besluit van de redacteur). |
| [#160](../bronduidingen/issues/160.md) r7 | 77 | Edge, Chrome en Firefox zo goed mogelijk ondersteunen. | Voorzichtig geformuleerd ("Het lijkt me goed"). | [77](../specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view): de weergave werkt in Edge, Chrome en Firefox, en de norm voor de laadtijd geldt in alle drie (besluit van de redacteur). |
| [#160](../bronduidingen/issues/160.md) r9 | 77 | Een basislaptop met Intel Core i5, 16 GB en een SSD; voor modelleurs een zwaardere. | Voorzichtig geformuleerd ("lijkt"); geen besluit. | [77](../specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view): de laadtijd wordt gemeten op de basislaptop (besluit van de redacteur). |
| [#123](../bronduidingen/issues/123.md) r7, r12 | 77 | Bediening met het toetsenbord is "vermoedelijk" nodig voor toegankelijkheid (r7); een groter kijkvenster of de view in een nieuw tabblad, "later te bepalen" (r12). | Geen besluit; de criteria halen *Keyboard shortcuts* door. | [77](../specificaties/eisen/referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view): het toetsenbord volgt uit PvE 89 (afgeleid); groter bekijken (volledige schermgrootte) is een besluit van de redacteur. |

### Niet-goedgekeurd

| Issue | PvE | Inhoud | Waarom niet goedgekeurd | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#124](../bronduidingen/issues/124.md) | 75, 76 | Criteria van de leverancier voor een tooltip met definitie en links in een plaat; in 2026 een "afspraak" om niet vanuit de plaat naar GEMMA Online te linken, maar een lijst onder de plaat te tonen (r14). | Vraag en voorstel van de leverancier; de gemelde afspraak bevestigt geen besluitnemer, en het document en [#69](../bronduidingen/issues/69.md) r12 (link op een icoon) zeggen anders. | Niet; [76](../specificaties/eisen/referentiearchitectuur.md#76-doorverwijzen-naar-gemma-online) volgt het document en #69. |
| [#113](../bronduidingen/issues/113.md) | 72 | Een knop, stapsgewijs, voortgang, foutmeldingen en WCAG bij de export. | Voorstel van de leverancier zonder besluit. | Niet; het document eist "een duidelijke call-to-action" ([72](../specificaties/eisen/referentiearchitectuur.md#72-applicatieoverzicht-exporteren-als-ameff-bestand)). |
| [#115](../bronduidingen/issues/115.md) | 72 | Voortgang, annuleren en een e-mail bij een gereedgekomen export. | Voorstel van de leverancier, door hem geparkeerd. | Niet. |

## Toegangsbeveiliging (PvE 78–85)

Specificaties: [Toegangsbeveiliging](../specificaties/eisen/toegangsbeveiliging.md). Het [document Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (concept) werkt eisen 78–84 uit en gaat boven elk issue.

| Issue | PvE | Categorie | Gebruik |
|---|---|---|---|
| [#65](../bronduidingen/issues/65.md) | 78 | goedgekeurd | Criteria in [78](../specificaties/eisen/toegangsbeveiliging.md#78-collegas-toegang-geven): rollen naar het type organisatie (r5), de gebruikersnaam en de gegevens van een gebruiker (r6), eerst een gebruiker toevoegen en daarna bepalen of die contactpersoon is (r13). r2, r16 en de notificaties: zie hieronder. |
| [#64](../bronduidingen/issues/64.md) | 79 | twijfel | Achtergrond, zie hieronder. |
| [#63](../bronduidingen/issues/63.md) | 80 | twijfel | Achtergrond, zie hieronder. |
| [#62](../bronduidingen/issues/62.md) | 81 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#61](../bronduidingen/issues/61.md) | 82 | vervallen | In Conflicten van [82](../specificaties/eisen/toegangsbeveiliging.md#82-toegang-vragen-bij-een-bestaande-organisatie): het besluit (r5) tegen het open formulier van het document; de product owner koos het formulier (2026-12-08). |
| [#60](../bronduidingen/issues/60.md) | 83 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#105](../bronduidingen/issues/105.md) | 84 | goedgekeurd | Via [Gebruik 32](../specificaties/eisen/gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik): gemeenten en samenwerkingen zien alles van elkaar (r5); [84](../specificaties/eisen/toegangsbeveiliging.md#84-afscherming-voor-aanbieders) verwijst ernaar. |
| [#104](../bronduidingen/issues/104.md) | 85 | niet-goedgekeurd | Achtergrond, zie hieronder. |

### Twijfel en niet-vastgestelde voorstellen

| Issue | PvE | Inhoud | Waarom niet vastgesteld | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#65](../bronduidingen/issues/65.md) r2, r6, r16 | 78 | Bij een aanbieder in het overzicht van gebruikers zien welke applicaties zij beheren (r2); notificaties als keuzelijst (r6); de vraag hoe een nieuwe gebruiker toegang krijgt (r16). | Opmerkingen bij tests en een vraag, zonder vaststelling. | [78](../specificaties/eisen/toegangsbeveiliging.md#78-collegas-toegang-geven): de uitnodiging is een besluit van de redacteur; het overzicht en de notificaties niet. |
| [#64](../bronduidingen/issues/64.md) | 79 | De autorisatiematrix is de plek van rollen en rechten (r6), "een eerste versie" (r3). | De redacteur besliste dat de matrix voorlopig is (2026-12-02). | [79](../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten): de matrix als basis uit het document (§1), voorlopig; vaststellen is een vraag aan de opsteller ([todo](../todo.md)). |
| [#63](../bronduidingen/issues/63.md) | 80 | Het eerste account bevestigt zijn e-mailadres en wordt aangemaakt maar niet geactiveerd (r2); het aanmelden van een organisatie levert een account op "om te fiatteren" (r6). | r2 is een voorstel van de leverancier, r6 een testbevinding waaruit een verwachting blijkt. | [80](../specificaties/eisen/toegangsbeveiliging.md#80-het-eerste-beheeraccount): de aanmelder als eerste beheeraccount en het bevestigen van zijn e-mailadres zijn besluiten van de redacteur. |

### Niet-goedgekeurd

| Issue | PvE | Inhoud | Waarom niet goedgekeurd | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#62](../bronduidingen/issues/62.md) | 81 | Wat er gebeurt met gebruikers bij het verwijderen of fuseren van een organisatie (r2). | Vraag van de leverancier, zonder reactie van een besluitnemer. | [81](../specificaties/eisen/toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie): koppelingen bij samenvoegen en Inactief zijn een besluit van de redacteur. |
| [#60](../bronduidingen/issues/60.md) | 83 | Het gaat om gebruikers die in meerdere gemeenten actief zijn; een samenwerking registreert voor deelnemers op een andere manier (r2). | Uitleg van de leverancier; een besluitnemer vroeg om uitleg (r6). | [83](../specificaties/eisen/toegangsbeveiliging.md#83-meerdere-organisaties-met-één-account): het onderscheid met registreren voor deelnemers, afgeleid uit het Archi-model. |
| [#104](../bronduidingen/issues/104.md) | 85 | Impersonatie "opgelost" door met een beheeraccount naar elke organisatie te kunnen wisselen (r5). | Oplossing van de leverancier; een besluitnemer schreef dat onduidelijk is hoe het werkt (r6). Het strijdt met het document: wisselen alleen naar gekoppelde organisaties, zonder extra rechten (§3.4, §5). | Niet; [85](../specificaties/eisen/toegangsbeveiliging.md#85-voordoen-als-een-ander-account) is uitgewerkt met besluiten van de redacteur. |

## Beheren content en configuratie (PvE 22–27)

Specificaties: [Beheren content en configuratie](../specificaties/eisen/beheren-content-en-configuratie.md). Geen document werkt deze eisen uit; de autorisatiematrix (document Gebruikers en autorisatie, §12) bepaalt wie ze uitvoert, het Archi-model kent het dashboard. Geen issue is goedgekeurd.

| Issue | PvE | Categorie | Gebruik |
|---|---|---|---|
| [#30](../bronduidingen/issues/30.md) | 22 | geen-specificatie | Alleen realisatie (planning, testbevindingen); het voorstel uit Ontbrekend is een besluit van de redacteur in [22](../specificaties/eisen/beheren-content-en-configuratie.md#22-de-menustructuur-aanpassen). |
| [#29](../bronduidingen/issues/29.md) | 23 | twijfel | Achtergrond, zie hieronder. |
| [#28](../bronduidingen/issues/28.md) | 24 | geen-specificatie | Alleen realisatie (keuze van de leverancier, testbevindingen); de voorstellen uit Ontbrekend zijn besluiten van de redacteur in [24](../specificaties/eisen/beheren-content-en-configuratie.md#24-content-publiceren). |
| [#27](../bronduidingen/issues/27.md) | 25 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#26](../bronduidingen/issues/26.md) | 26 | twijfel | Achtergrond, zie hieronder. |
| [#25](../bronduidingen/issues/25.md) | 27 | niet-goedgekeurd | Achtergrond, zie hieronder. |

### Twijfel en niet-vastgestelde voorstellen

| Issue | PvE | Inhoud | Waarom niet vastgesteld | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#29](../bronduidingen/issues/29.md) r4 | 23 | Voorbeelden van plekken voor teksten: de formulieren van de huidige catalogus, tooltips bij filters en bij de knop om een applicatie toe te voegen, toelichting in het formulier van de aanbieder, foutmeldingen bij verplichte velden. | Antwoord op een vraag om voorbeelden, geen vaststelling. | [23](../specificaties/eisen/beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen): welke teksten is een vraag aan de product owner, met de voorbeelden als suggestie ([todo](../todo.md)). |
| [#26](../bronduidingen/issues/26.md) r3, r4 | 26 | Een "eerste aanzet" voor beginschermen per rol (CISO, inkoop, beheerders van gemeenten en samenwerkingen) en een "voorzet" voor de rollen CISO, inkoper en IBD. | Zelf voorlopig genoemd. CISO en IBD-beheerder komen bij de IBD-wensen; een inkoper is geen rol. | [26](../specificaties/eisen/beheren-content-en-configuratie.md#26-beginschermen-per-rol): welke blokken er zijn, is een vraag aan de product owner ([todo](../todo.md)). |
| [#26](../bronduidingen/issues/26.md) r6, r7, r8 | 26 | Openen op gebruik of op applicaties (r6); altijd openen op een dashboard met een tekstuele instructie (r7); de tekst moet nog komen "voor de verschillende gebruikersgroepen" (r8). | r6 en r7 zijn van de leverancier; geen besluitnemer bevestigde het gemelde besluit. | [26](../specificaties/eisen/beheren-content-en-configuratie.md#26-beginschermen-per-rol): voorlopig één dashboard voor iedereen (besluit van de redacteur); beginschermen per rol zijn een vraag aan de product owner. |

### Niet-goedgekeurd

| Issue | PvE | Inhoud | Waarom niet goedgekeurd | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#27](../bronduidingen/issues/27.md) | 25 | Filters (facets) aan en uit te zetten per eigenschap (r2, r3). | Lezing van de leverancier zonder besluit; de reacties van een besluitnemer zijn testbevindingen. | [25](../specificaties/eisen/beheren-content-en-configuratie.md#25-filteropties-in-overzichten-beheren): het filter als eigenschap van het model is afgeleid; per overzicht en voorgeschreven filters zijn besluiten van de redacteur. |
| [#25](../bronduidingen/issues/25.md) | 27 | Herhaalt het PvE; indeling als wens en planning (r3). | Geen inhoud vastgesteld. | [27](../specificaties/eisen/beheren-content-en-configuratie.md#27-zoeken-instellen): een gewicht per veld is een besluit van de redacteur. |

## Data-migratie (PvE 30)

Specificaties: [Data-migratie](../specificaties/data-migratie/data-migratie.md). [Bijlage 1.1](../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md) van de aanbesteding (baseline) werkt de eis uit; het Archi-model beschrijft de export van de huidige catalogus.

| Issue | PvE | Categorie | Gebruik |
|---|---|---|---|
| [#23](../bronduidingen/issues/23.md) | 30 | goedgekeurd | Criteria in [30](../specificaties/data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren): welke organisaties meegaan (r10), geen diensten (r19), dubbele versies (r23), verouderde GEMMA-verwijzingen (r24), lege velden en de contactpersoon (r7, r10), koppelingen als voorwaarde voor acceptatie (r25). De omzetting naar het uitvoerformaat (r19) en de gebruiksobjecten zonder afnemer (r27) gaan over de dataset van de vorige realisatie en tellen niet (besluit van de redacteur). |

## API en informatiemodel (PvE 86, 93, 104–107)

Specificaties: [API en informatiemodel](../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md). Geen document werkt de API's uit; het Archi-model heeft de vier API's als interfaces.

| Issue | PvE | Categorie | Gebruik |
|---|---|---|---|
| [#103](../bronduidingen/issues/103.md) | 86 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#96](../bronduidingen/issues/96.md) | 93 | goedgekeurd | Criterium in [93](../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel): het Archi-model als basis voor formulieren en API's (r6). |
| [#85](../bronduidingen/issues/85.md) | 104 | geen-specificatie | Alleen realisatie (documentatie en testomgeving van toen); het conflict met de autorisatiematrix en de afgeleide inhoud staan in [104](../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md#104-het-aanbod-lezen-via-een-publieke-api). |
| [#84](../bronduidingen/issues/84.md) | 105 | twijfel | Achtergrond, zie hieronder. |
| [#83](../bronduidingen/issues/83.md) | 106 | goedgekeurd | Achtergrond, zie hieronder: de API's zijn een eis (besluit van de redacteur, [86](../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md#86-api-first-volgens-de-nl-api-strategie)). |
| [#151](../bronduidingen/issues/151.md) | 107 | niet-goedgekeurd | Achtergrond, zie hieronder. |

### Twijfel en niet-vastgestelde voorstellen

| Issue | PvE | Inhoud | Waarom niet vastgesteld | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#83](../bronduidingen/issues/83.md) r6 | 106 | Bijwerken van aanbod via een API, "een could have, geen eis". | Vastgesteld, maar een besluit van de redacteur maakt de API's een eis; registreren omvat ook toevoegen. | [106](../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md#106-aanbod-registreren-via-een-besloten-api): prioriteit Eis. |
| [#84](../bronduidingen/issues/84.md) r3 | 105 | De besloten gebruik-API moet met een geldige autorisatie te benaderen en te testen zijn. | Een voornemen voor een test, geen vastgestelde werking. | [105](../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md#105-het-gebruik-lezen-via-een-besloten-api): zonder geldige autorisatie geen gebruiksinformatie volgt al uit het PvE; wie de autorisatie geeft, is later te beslissen ([todo](../todo.md)). |

### Niet-goedgekeurd

| Issue | PvE | Inhoud | Waarom niet goedgekeurd | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#103](../bronduidingen/issues/103.md) | 86 | Herhaalt het PvE. | Geen reactie van een besluitnemer. | [86](../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md#86-api-first-volgens-de-nl-api-strategie): versies en toetsbare criteria zijn besluiten van de redacteur (de actuele versie op de lijst, openbare beschrijving en toetsing). |
| [#151](../bronduidingen/issues/151.md) | 107 | Herhaalt het PvE. | Geen reactie van een besluitnemer. | [107](../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md#107-gebruik-registreren-via-een-besloten-api): welke kant leidt en gegevens die de bron niet kent zijn besluiten van de redacteur, in lijn met het voorstel uit Ontbrekend. |

## Niet-functionele eisen (PvE 87–103, zonder 93)

Specificaties: [Niet-functionele eisen](../specificaties/eisen/niet-functioneel.md). Geen document werkt deze eisen uit; de toetsbare criteria zonder issue zijn besluiten van de redacteur.

| Issue | PvE | Categorie | Gebruik |
|---|---|---|---|
| [#102](../bronduidingen/issues/102.md) | 87 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#101](../bronduidingen/issues/101.md) | 88 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#100](../bronduidingen/issues/100.md) | 89 | goedgekeurd | Criteria in [89](../specificaties/eisen/niet-functioneel.md#89-digitale-toegankelijkheid): minimaal niveau B, Axe en WAVE (r5), technisch en inhoudelijk toetsen, contrast (r3). De lijst van pagina's van toen (r5) is realisatie. |
| [#99](../bronduidingen/issues/99.md) | 90 | goedgekeurd | Criteria in [90](../specificaties/eisen/niet-functioneel.md#90-logging-van-activiteiten): de vragen die de audit-logging beantwoordt (r10). |
| [#98](../bronduidingen/issues/98.md) | 91 | geen-specificatie | Alleen realisatie (score en hosting van toen). |
| [#97](../bronduidingen/issues/97.md) | 92 | goedgekeurd | Criteria in [92](../specificaties/eisen/niet-functioneel.md#92-inloggen-met-twee-factoren): MFA, bij voorkeur TOTP (r5). r7: zie hieronder. |
| [#95](../bronduidingen/issues/95.md) | 94 | geen-specificatie | Alleen planning. |
| [#94](../bronduidingen/issues/94.md) | 95 | geen-specificatie | Alleen realisatie. |
| [#92](../bronduidingen/issues/92.md) | 97 | goedgekeurd | Criteria in [97](../specificaties/eisen/niet-functioneel.md#97-webstatistieken): het doel (r3) en de applicatie die VNG.nl gebruikt (r4). |
| [#91](../bronduidingen/issues/91.md) | 98 | niet-goedgekeurd | Achtergrond, zie hieronder. |
| [#90](../bronduidingen/issues/90.md) | 99 | geen-specificatie | Alleen realisatie; de wens vervalt (besluit van de redacteur). |
| [#89](../bronduidingen/issues/89.md) | 100 | geen-specificatie | Alleen planning en realisatie. |
| [#88](../bronduidingen/issues/88.md) | 101 | geen-specificatie | Alleen realisatie (omgevingen van toen). |
| [#87](../bronduidingen/issues/87.md) | 102 | goedgekeurd | Criteria in [102](../specificaties/eisen/niet-functioneel.md#102-informeren-bij-een-fout): meldingen aan de voorkant, een teken dat het systeem bezig is (r3). |
| [#86](../bronduidingen/issues/86.md) | 103 | geen-specificatie | Alleen planning. |

### Twijfel en niet-vastgestelde voorstellen

| Issue | PvE | Inhoud | Waarom niet vastgesteld | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#97](../bronduidingen/issues/97.md) r7 | 92 | De tweede factor per e-mail en voorlopig niet via een authenticator. | Een voorzichtige beschrijving van de keuze van toen ("Volgens mij"). | [92](../specificaties/eisen/niet-functioneel.md#92-inloggen-met-twee-factoren): TOTP is de standaard, een andere tweede factor zoals een code per e-mail is er als terugval (besluit van de redacteur). |

### Niet-goedgekeurd

| Issue | PvE | Inhoud | Waarom niet goedgekeurd | Waar de specificatie het noemt |
|---|---|---|---|---|
| [#102](../bronduidingen/issues/102.md) | 87 | Herhaalt het PvE. | Geen reactie van een besluitnemer. | [87](../specificaties/eisen/niet-functioneel.md#87-expertise-binnen-twee-kalenderdagen) blijft bij de PvE-tekst. |
| [#101](../bronduidingen/issues/101.md) | 88 | Acceptatie door een testgroep van aanbieders en gebruikers (r3). | Een voorstel van de leverancier, zonder reactie van een besluitnemer. | [88](../specificaties/eisen/niet-functioneel.md#88-intuïtief-en-eenvoudig-te-gebruiken): een gebruikerstest per groep (besluit van de redacteur). |
| [#91](../bronduidingen/issues/91.md) | 98 | Hoe VNG de eis kan beoordelen (r2); toetsen met de documentatie (r3). | Een vraag van een besluitnemer en een antwoord van de leverancier, zonder besluit. | [98](../specificaties/eisen/niet-functioneel.md#98-toekomstvaste-techniek) blijft bij de PvE-tekst. |
