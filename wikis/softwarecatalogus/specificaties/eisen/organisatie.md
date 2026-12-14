---
id: organisatie
type: specificaties
functiegebied: Organisatie
pve:
- '63'
- '64'
- '65'
- '66'
- '67'
- '68'
- '69'
- '70'
- '71'
bijgewerkt: 2026-12-12
---

# Organisatie

Specificaties voor functionaliteitgroep *Organisatie* van het PvE (eisen 63–71). Wat de bronnen toevoegen, is voortschrijdend inzicht op deze eisen en staat bij de eis die het uitwerkt; er zijn geen nieuwe eisen. De termen staan in [Begrippen](../informatiemodel%20en%20begrippen/begrippen.md) en [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md).

## Proces

High-level swimlane (BPMN) van het proces rond een organisatie: wie welke stap uitvoert, en in welke volgorde, met de PvE-eis bij elke taak. De details staan bij de eisen. Bron van de plaat: [organisatie-proces.bpmn](../processen/organisatie-proces.bpmn) (BPMN 2.0, te openen in een BPMN-editor); de SVG wordt daaruit gemaakt met `tools/bpmn_svg.py`. De taak *Ontbrekende aanbieder registreren* (67) staat niet in het document maar is besloten door de redacteur; *Niet geactiveerd* is het afwijzen van een aanmelding (zie [64](#64-aanmeldingen-beoordelen-en-activeren)).

![Swimlane: registratie van organisaties](../processen/organisatie-proces.svg)

## Bronnen

Welke bronnen er zijn, welke status ze hebben, welke voorgaat en hoe een criterium naar een bron verwijst, staat in [Bronnen](../../docs/bronnen.md). Voor dit functiegebied:

Het [document Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) was de basis van het proces en de criteria; deze specificatie vervangt het (besluit van de redacteur, 2026-12-03). Het document wordt niet meer bijgewerkt: een criterium dat het citeert, houdt het als herkomst, en waar het afwijkt, geldt deze pagina, die het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie) volgt. Het [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) kent alleen de actoren Aanbieder en Afnemer, zonder definitie, en bepaalt hier niets.

## Overzicht

| ID | Titel | Functionaliteit | Herkomst | Status |
|---|---|---|---|---|
| [63](#63-zelf-een-organisatie-aanmelden) | Zelf een organisatie aanmelden | Beheren organisaties | gewijzigd | voorgesteld |
| [64](#64-aanmeldingen-beoordelen-en-activeren) | Aanmeldingen beoordelen en activeren | Beheren organisaties | gewijzigd | voorgesteld |
| [65](#65-organisaties-samenvoegen) | Organisaties samenvoegen | Beheren organisaties | aanvullend | voorgesteld |
| [66](#66-organisaties-opvoeren) | Organisaties opvoeren | Beheren organisaties | gewijzigd | voorgesteld |
| [67](#67-een-ontbrekende-aanbieder-registreren) | Een ontbrekende aanbieder registreren | Beheren organisaties | gewijzigd | voorgesteld |
| [68](#68-overzicht-van-aanbieders) | Overzicht van aanbieders | Ontsluiten organisaties | aanvullend | voorgesteld |
| [69](#69-overzicht-van-afnemers) | Overzicht van afnemers | Ontsluiten organisaties | bestaand | baseline |
| [70](#70-contactpersonen-per-applicatie) | Contactpersonen per applicatie | Registreren extra organisatieinformatie | bestaand | baseline |
| [71](#71-aanvullende-informatie-over-de-organisatie) | Aanvullende informatie over de organisatie | Registreren extra organisatieinformatie | gewijzigd | voorgesteld |

Hoe de issues van deze functionaliteitgroep zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../../docs/issues.md); die pagina is geen onderdeel van de specificatie.

## Beheren organisaties

### 63 Zelf een organisatie aanmelden

| Kenmerk | Waarde |
|---|---|
| PvE 63 | "Als aanbod-beheerder wil ik zelf mijn organisatiegegevens in concept kunnen registreren, zodat mijn aanmelden snel en zonder fouten afgehandeld kan worden." Organisatie: Leverancier, Gemeente, Samenwerkingsverband. Reden Eis: "Zelfde functionaliteit die nodig is voor gemeenten". |
| Omschrijving | Een aanmelder (in het PvE: de aanbod-beheerder) registreert zelf een organisatie die nog niet in de catalogus staat, met het registratieformulier, als Leverancier of Community, en als aanbieder. Eén registratieformulier dient voor alle soorten organisatie. Een organisatie is van precies één soort (Gemeente, Leverancier, Samenwerking, Community of Koepelorganisatie) en, los daarvan, aanbieder, afnemer of beide (de deelname); elke soort organisatie kan aanbieder zijn, alleen een gemeente of samenwerking afnemer; programma, project, open source en rechtsvorm zijn geen soort organisatie. Het formulier legt de organisatiegegevens vast, met de contactgegevens van de organisatie, los van de gegevens van personen; de aanmelder is de contactpersoon van de organisatie. Het formulier kan per soort organisatie aanvullende vragen stellen. De organisatie krijgt automatisch een organisatie-ID; er wordt geen KvK-nummer of ander extern nummer gevraagd. De aanmelder controleert eerst of de organisatie al bestaat. Een registratie wordt pas bewaard als de aanmelder haar instuurt; na de bevestiging van zijn e-mailadres is zij Ter beoordeling bij de functioneel beheerder ([64](#64-aanmeldingen-beoordelen-en-activeren)). Gemeenten en samenwerkingen kunnen zich niet zelf aanmelden, ook niet om aanbieder te worden. |
| Informatiemodel | Organisatie met soort organisatie (Gemeente, Leverancier, Samenwerking, Community, Koepelorganisatie), deelname (Aanbieder, Afnemer) en Contactgegevens; Organisatie *heeft contactpersoon* Gebruikersaccount ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)). Uitzondering: geen KvK-nummer, bewuste afwijking van het GIV. |
| Type | Functioneel — registratie en gegevens; niet-functioneel — beveiliging (autorisatie bij verwerking) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §1–§6, §9; [#139](../../bronduidingen/issues/139.md); [#66](../../bronduidingen/issues/66.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |


**Acceptatiecriteria**

*Soort organisatie en deelname*

- "Er is één formulier voor het registreren van alle organisatietypen." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- "Bij registratie wordt één organisatietype geselecteerd." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- De selecteerbare soorten organisatie zijn Gemeente, Leverancier, Samenwerking, Community en Koepelorganisatie (besluit van de redacteur, 2026-12-02), met de definities in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie) ([document §2](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend), zonder *Vereniging of stichting*).
- "De definities van community en samenwerking worden in het formulier toegelicht." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend)) De toets (§2): wat vertegenwoordigt de registratie? Een groep rond softwareontwikkeling en -beheer is een community; een gezamenlijke gemeentelijke uitvoerings- of bedrijfsvoeringsorganisatie is een samenwerking.
- "Een community die uitsluitend uit gemeenten bestaat, kan als community worden geregistreerd." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- "Deelname als aanbieder en afnemer wordt afzonderlijk van het organisatietype vastgelegd." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- "Een gemeente of samenwerking kan tegelijkertijd aanbieder en afnemer zijn." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- "Programma en project zijn geen selecteerbare organisatietypen." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- "Open source is geen selecteerbaar organisatietype." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))

*Organisatiegegevens en identiteit*

- De registratie legt de gegevens van een Organisatie uit het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie) vast; verplicht zijn naam, soort organisatie, deelname, website, algemeen e-mailadres en contactpersoon (in het document: aanspreekpunt) ([document §4](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend)). Wat verder verplicht is, volgt de kardinaliteiten in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); het telefoonnummer is optioneel.
- Een gemigreerde organisatie zonder een verplicht gegeven gaat mee als onvolledig en vult het aan bij de eerstvolgende wijziging; bij een gemeente gaat het CBS-nummer mee: zie [Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren).
- "Iedere organisatie heeft vóór activering minimaal een naam, organisatietype, deelnamekeuze en aanspreekpunt met naam en e-mailadres." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- "Iedere organisatie krijgt automatisch een intern, uniek ID." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- "Er wordt geen KvK-nummer of ander extern registratienummer gevraagd." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- "Organisatiegegevens worden afzonderlijk vastgelegd van persoonsgegevens." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- "De registratie ondersteunt dat later meerdere gebruikers aan dezelfde organisatie worden verbonden." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- "Een wijziging van aanspreekpunt vereist geen nieuwe organisatieregistratie." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- "Het formulier ondersteunt aanvullende vragen per organisatietype." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- De aanvullende vragen zijn: bij een gemeente het CBS-nummer (verplicht), bij een samenwerking het samenwerkingtype (verplicht) en de deelnemende gemeenten, en bij een community de leden (optioneel); bij een leverancier en een koepelorganisatie zijn er geen. Deelnemers en leden kiest de invuller uit de organisaties in de catalogus (*is deelnemer van*, *is lid van*, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). De invuller kiest ze in een zoekbare keuzelijst van organisaties, met de soort bij elke optie: bij deelnemers van een samenwerking alleen gemeenten, bij leden van een community gemeenten, leveranciers en samenwerkingen in één lijst, waaruit hij er meer kiest ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B008).

*Aanmelden*

- Een aanmelder kan een organisatie zelf aanmelden als Leverancier of Community ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd), zonder vereniging/stichting volgens het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie)).
- Bij een aanmelding is de organisatie aanbieder ([document §5](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd)).
- "Alleen functioneel beheer kan gemeenten en samenwerkingen opvoeren." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd))
- "Deze beperking geldt ook voor gemeenten en samenwerkingen die als aanbieder deelnemen." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd))
- "Deze beperking wordt zowel in de interface als bij verwerking van de registratie gecontroleerd." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd))
- Vóór het invullen controleert de aanmelder of de organisatie al bestaat; bestaat zij, dan wordt geen nieuwe registratie aangemaakt en wordt het verzoek verwezen naar de contactpersoon van de bestaande organisatie of de functioneel beheerder ([document §6](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd)).
- De aanmelder zoekt vóór het invullen op naam en website van de organisatie; het veld voor de naam is ook het zoekveld en toont tijdens het typen organisaties met een gelijkende naam of website; er is geen apart zoekveld ([testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B018; [UX, Formulieren en invoer](ux-formulier-richtlijnen.md#hergebruik-van-gegevens)).
- Een registratie wordt pas bewaard als de aanmelder haar instuurt; een registratie die niet is ingestuurd, wordt niet bewaard.
- Staat de registratie Ter beoordeling, dan kan de aanmelder haar alleen inzien; voor anderen is zij onzichtbaar.
- Na het insturen bevestigt de aanmelder zijn e-mailadres via een bevestigingsmail; pas daarna gaat de aanmelding naar de functioneel beheerder. De bescherming tegen spam geldt zoals bij elk publiek formulier: zie [Niet-functioneel 92](niet-functioneel.md#92-inloggen-met-twee-factoren).
- Boven het formulier staan de stappen: invullen en insturen, het e-mailadres bevestigen, de beoordeling door de functioneel beheerder (in de interface: *Beoordeling door VNG*, [UX 88d](ux.md#88d-teksten-en-terminologie)), en na goedkeuring toegang *(afgeleid: [aanvraagformulier van GEMMA Online](https://www.gemmaonline.nl/wiki/Speciaal:GebruikerAanvragen), geraadpleegd 2026-12-08)*.
- De velden die niet verplicht zijn, hebben "(niet verplicht)" in het label ([UX, Formulieren en invoer](ux-formulier-richtlijnen.md#formulieropbouw)), en de aanmelder kan een toelichting meegeven, niet verplicht, die de functioneel beheerder bij de beoordeling ziet *(afgeleid: [aanvraagformulier van GEMMA Online](https://www.gemmaonline.nl/wiki/Speciaal:GebruikerAanvragen), geraadpleegd 2026-12-08)*.
- Een ingediende aanmelding krijgt na de bevestiging van het e-mailadres de status Ter beoordeling ([document §6](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd)).
- Bij elke soort organisatie in het formulier staat een toelichting die naar de bestaande registraties verwijst ("Alle Nederlandse gemeenten zijn al opgenomen in de Softwarecatalogus"; eerst de lijst controleren) en het contactadres noemt ([#139](../../bronduidingen/issues/139.md) r11). De teksten volgen de definities van de soorten organisatie in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie). Waar deze toelichtingen staan en hoe lang ze zijn: [UX, Formulieren en invoer](ux-formulier-richtlijnen.md#teksten); uitleg die voor alle soorten geldt, staat in de intro.
- De toelichting bij de soorten organisatie legt uit dat vereniging, stichting en gemeenschappelijke regeling rechtsvormen zijn, geen soort organisatie: een vereniging of stichting registreert zich als de soort organisatie die zij vertegenwoordigt, meestal community of samenwerking ([Begrippen](../informatiemodel%20en%20begrippen/begrippen.md), Rechtsvorm). De rechtsvorm wordt niet geregistreerd.
- Na indienen ziet de aanmelder dat de aanmelding is ontvangen en na bevestiging van zijn e-mailadres door een beheerder wordt beoordeeld; na goedkeuring volgt een e-mail met inloggegevens en instructies ([#139](../../bronduidingen/issues/139.md) r11).
- Een samenwerking die niet in de catalogus staat, wordt verwezen naar de functioneel beheerder; zij kan zich niet via het formulier aanmelden.
- De aanmelder is de contactpersoon van de organisatie: het formulier vraagt zijn voornaam, achternaam en e-mailadres, en geen aparte contactpersoon. Bij het activeren ([64](#64-aanmeldingen-beoordelen-en-activeren)) wordt zijn account het eerste beheeraccount en de eerste contactpersoon van de organisatie ([Toegangsbeveiliging 80](toegangsbeveiliging.md#80-het-eerste-beheeraccount)); een andere contactpersoon wijst de beheerder daarna aan ([Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven)).
- Statussen en zichtbaarheid vóór beoordeling: zie [64](#64-aanmeldingen-beoordelen-en-activeren).

**Conflicten**

- **Verplichte gegevens binnen het document.** §4 maakt website en algemeen e-mailadres verplicht; §6 stap 3 vraagt "minimaal de naam en het aanspreekpunt"; §9 noemt vóór activering naam, type, deelname en aanspreekpunt. Besluit: §4 geldt (besluit van de product owner, 2026-12-08).
- **Bewaren in concept.** PvE 63 vraagt "in concept kunnen registreren", en het document laat een onvolledige registratie als concept bewaren (§8, §9). Besluit: een registratie die niet is ingestuurd, wordt niet bewaard; de registratiestatus kent geen Concept (besluit van de redacteur, 2026-12-02).

**Open vragen**

Geen.

### 64 Aanmeldingen beoordelen en activeren

| Kenmerk | Waarde |
|---|---|
| PvE 64 | "Als functioneel beheerder wil ik een overzicht hebben van organisaties met de status 'concept' (geregistreerd door aanbod- of gebruik-beheerders), zodat ik deze kan fiatteren, wijzigen of samenvoegen met bestaande organisaties." |
| Omschrijving | Een organisatieregistratie heeft een registratiestatus: Ter beoordeling, Actief of Inactief; de status beschrijft de deelname aan de catalogus, niet het bestaan van de organisatie. De functioneel beheerder heeft een overzicht van aanmeldingen met status Ter beoordeling (in het PvE: 'concept'), controleert per aanmelding de gegevens, de soort organisatie en mogelijke dubbele registraties, en activeert de organisatie bij goedkeuring (in het PvE: fiatteren) of wijst de aanmelding af, met een toelichting. De functioneel beheerder kan een aanmelding wijzigen of samenvoegen met een bestaande organisatie. Activeren is publiceren: een aangemelde organisatie is pas zichtbaar en vindbaar voor bezoekers als zij Actief is. |
| Informatiemodel | Organisatie ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — beheer; niet-functioneel — beveiliging (zichtbaarheid) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §6, §8, §9; [#139](../../bronduidingen/issues/139.md); [#447](../../bronduidingen/issues/447.md); [#140](../../bronduidingen/issues/140.md) |


**Acceptatiecriteria**

*Statussen*

- Een organisatieregistratie heeft één van de statussen Ter beoordeling, Actief en Inactief, met de betekenis uit het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie).
- "Een organisatie kan alleen ter beoordeling worden ingediend wanneer de verplichte gegevens, waaronder het aanspreekpunt, zijn ingevuld." ([document §8](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#beoordelen-en-activeren-pve-64-gewijzigd))
- Insturen en het e-mailadres bevestigen maken een registratie Ter beoordeling.
- De functioneel beheerder zet een registratie van Ter beoordeling naar Actief, en van Actief naar Inactief en terug; bij Inactief zetten vraagt de catalogus om bevestiging.

*Beoordelen*

- De functioneel beheerder heeft een overzicht van de aanmeldingen die op beoordeling wachten, en kan een aanmelding daar accepteren ([#139](../../bronduidingen/issues/139.md) r5: "Via tables wordt een overzicht gemaakt om de concepten te vinden. Daar kan de concept omgezet worden naar geaccepteerd.").
- Een nieuwe aanmelding verschijnt uiterlijk dezelfde dag in de werkvoorraad van de functioneel beheerder, met een link naar de aanmelding; zolang er aanmeldingen op beoordeling wachten, ziet hij in de catalogus een markering (zoals een vlaggetje).
- De functioneel beheerder ontvangt wekelijks een e-mail met een overzicht van de aanmeldingen die op beoordeling wachten; er gaat geen e-mail per aanmelding uit.
- Het overzicht toont de registraties met status Ter beoordeling *(afgeleid: 'concept' in PvE 64 en in #139 r5 is een ingediende aanmelding die op fiattering wacht; het document noemt die status Ter beoordeling en gebruikt Concept voor een nog niet ingediende registratie, §8)*.
- "Functioneel beheer controleert vóór activering de gegevens, het organisatietype en mogelijke dubbele registraties." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#beoordelen-en-activeren-pve-64-gewijzigd))
- Bij de beoordeling toont de catalogus de functioneel beheerder mogelijke dubbele registraties: organisaties met dezelfde naam of website.
- "Aanmeldingen van aanbieders worden door functioneel beheer beoordeeld." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#beoordelen-en-activeren-pve-64-gewijzigd))
- Bij goedkeuring wordt de organisatie geactiveerd: de status wordt Actief ([document §6, §8](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#beoordelen-en-activeren-pve-64-gewijzigd)). De aanmelder wordt dan het eerste beheeraccount en de eerste contactpersoon van de organisatie ([63](#63-zelf-een-organisatie-aanmelden); [Toegangsbeveiliging 80](toegangsbeveiliging.md#80-het-eerste-beheeraccount)).
- De functioneel beheerder kan een aanmelding wijzigen, en samenvoegen met een bestaande organisatie ([PvE 64](../../bronduidingen/documenten/pve-bijlage-1-2.md)); samenvoegen werkt zoals in [65](#65-organisaties-samenvoegen).
- De functioneel beheerder kan een aanmelding afwijzen, met een verplichte toelichting. De aanmelder krijgt die toelichting per e-mail, en de aanmelding met de persoonsgegevens wordt verwijderd; er is geen status Afgewezen. De aanmelder kan zich opnieuw aanmelden.
- Het afwijzen staat in de audit-logging ([Niet-functioneel 90](niet-functioneel.md#90-logging-van-activiteiten)).

*Verwijderen*

- De functioneel beheerder kan een organisatie verwijderen die geen rol meer heeft in de catalogus. Wat er met de accounts gebeurt: zie [Toegangsbeveiliging 81](toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie).
- Wordt aanbod van de organisatie nog gebruikt, dan wordt zij niet verwijderd: VNG wordt registratiebeheerder van de organisatie en haar aanbod, en de functioneel beheerder houdt de gegevens bij. Aanbod wordt gebruikt als een gebruik, koppeling of dienst van een andere organisatie ernaar verwijst *(afgeleid: de regel voor het verwijderen van een applicatie, [Aanbod 2](aanbod.md#2-software-registreren-en-classificeren))*.
- Het aanbod dat niet wordt gebruikt, kan de functioneel beheerder dan verwijderen.
- De organisatie en het overgebleven aanbod krijgen de vermelding *Gegevens bijgehouden door VNG* en zijn niet meer publiek: zie de tabel in [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten).

*Zichtbaarheid*

- Een via het aanmeldformulier aangemelde aanbieder is pas zichtbaar en vindbaar voor bezoekers, ingelogd en uitgelogd, nadat VNG de aanmelding heeft beoordeeld ([#447](../../bronduidingen/issues/447.md)).
- Een organisatie met status Ter beoordeling verschijnt voor bezoekers niet in overzichten, zoekresultaten, detailpagina's, exports of de API *(afgeleid: volgens §8 is zij dan niet beoordeeld; #447 eist dat zij dan niet zichtbaar of vindbaar is, en de reden, geen content publiceren via het formulier, geldt voor elk kanaal)*.
- Een organisatie met status Inactief is niet zichtbaar voor bezoekers en staat niet in overzichten en zoekresultaten; haar aanbod en gebruik blijven bewaard.
- Een gemeente die applicaties van een inactieve aanbieder gebruikt, ziet in haar eigen landschap dat de aanbieder inactief is.

**Conflicten**

- **Wat 'concept' is.** PvE 64 (baseline) gebruikt 'concept' voor een aanmelding die op fiattering wacht; het document noemt dat Ter beoordeling (§8). Het document gaat voor; de PvE-tekst blijft zichtbaar, met de vertaling in de criteria.

**Open vragen**

Geen.

### 65 Organisaties samenvoegen

| Kenmerk | Waarde |
|---|---|
| PvE 65 | "Als functioneel beheerder wil ik, naar aanleiding van gemeentelijke herindeling of een leveranciersovername, organisaties en al hun relaties (aanbod en/of gebruik) kunnen samenvoegen met een bestaande of nieuwe organisatie, zodat de gemeente of leverancier het bestaande aanbod en gebruik niet opnieuw hoeft in te voeren." |
| Omschrijving | De functioneel beheerder kan, na een gemeentelijke herindeling of een overname van een leverancier, organisaties met al hun relaties (aanbod en/of gebruik) samenvoegen met een bestaande of een nieuwe organisatie, zodat aanbod en gebruik niet opnieuw hoeven te worden ingevoerd. |
| Informatiemodel | Organisatie, met wat zij aanbiedt (Softwareproduct, Dienst, en het ondersteuningsniveau over een Koppeling: *geeft ondersteuning aan*) en gebruikt (Gebruik) ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); [GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — beheer |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#141](../../bronduidingen/issues/141.md) (twijfel) |

**Acceptatiecriteria**

- De functioneel beheerder kan een organisatie samenvoegen met een bestaande organisatie ([PvE 65](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De functioneel beheerder kan organisaties samenvoegen tot een nieuwe organisatie ([PvE 65](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Na samenvoegen horen het aanbod en het gebruik van de samengevoegde organisaties bij de resulterende organisatie, zonder dat ze opnieuw worden ingevoerd ([PvE 65](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Gaven twee samengevoegde aanbieders elk een ondersteuningsniveau over dezelfde koppeling, dan bepaalt de resulterende aanbieder welk niveau blijft, niet de functioneel beheerder: een aanbieder geeft er hoogstens één ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#koppeling), R15), en het niveau is zijn uitspraak (besluit van de redacteur, 2026-12-12). Waren de twee niveaus gelijk, dan blijft dat niveau en is geen keuze nodig. Anders krijgt zijn aanbod-beheerder een signaal in de werkvoorraad; tot hij kiest, blijft het laagste van de twee niveaus staan *(afgeleid: geen aanbieder belooft meer dan hij zelf gaf)*.
- De accountkoppelingen gaan, met hun gebruikersrollen, mee: zie [Toegangsbeveiliging 81](toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie).
- Ook alle andere relaties gaan over naar de resulterende organisatie: koppelingen, diensten, contactpersonen, deelname aan samenwerkingen en lidmaatschap van communities.
- De functioneel beheerder kiest welke organisatiegegevens blijven.
- Gebruiken de samengevoegde organisaties dezelfde applicatie, dan wordt dat één gebruik; de functioneel beheerder kiest de blijvende gegevens.
- De oude organisatie verdwijnt uit de catalogus; haar link en organisatie-ID verwijzen naar de resulterende organisatie. Zij wordt niet Inactief.
- De functioneel beheerder bepaalt de ingangsdatum van een samenvoeging en kan haar vooraf vastleggen, zoals bij een aangekondigde herindeling; tot die datum blijven de organisaties ongewijzigd. Het signaal van een herindeling: zie [66](#66-organisaties-opvoeren).

**Conflicten**

Geen.

**Open vragen**

Geen.

### 66 Organisaties opvoeren

| Kenmerk | Waarde |
|---|---|
| PvE 66 | "Als functioneel beheerder wil ik nieuwe gemeenten, samenwerkingsverbanden tussen gemeenten, en leveranciers kunnen aanmaken, inclusief de bijbehorende gebruikersaccounts, zodat deze organisaties toegang hebben tot de softwarecatalogus." |
| Omschrijving | De functioneel beheerder voert organisaties van elke soort organisatie op met hetzelfde registratieformulier; gemeenten en samenwerkingen voert alleen de functioneel beheerder op. Bij een gemeente of samenwerking legt de functioneel beheerder de deelname vast (afnemer, aanbieder of beide). Een bestaande gemeente of samenwerking die ook aanbieder wordt, houdt haar registratie. De functioneel beheerder maakt de bijbehorende accounts aan. |
| Informatiemodel | Organisatie ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)); Gebruikersaccount ([GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)). |
| Type | Functioneel — beheer |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld (gebruikersaccounts: baseline) |
| Bronnen | [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §5, §6, §9; [#142](../../bronduidingen/issues/142.md) (twijfel) |

**Acceptatiecriteria**

- De functioneel beheerder kan in het registratieformulier alle soorten organisatie selecteren, inclusief Gemeente en Samenwerking ([document §5](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#opvoeren-door-functioneel-beheer-pve-66-gewijzigd)).
- Bij een gemeente of samenwerking legt de functioneel beheerder vast of zij als afnemer, aanbieder of beide deelneemt ([document §5, §6](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#opvoeren-door-functioneel-beheer-pve-66-gewijzigd)).
- De functioneel beheerder controleert eerst of de organisatie al bestaat, vult de organisatiegegevens, de contactpersoon van de organisatie en eventuele aanvullende gegevens in, controleert de registratie en activeert de organisatie ([document §6](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#opvoeren-door-functioneel-beheer-pve-66-gewijzigd)).
- De contactpersoon van de organisatie is een gebruikersaccount: de functioneel beheerder kiest een bestaand account of maakt er een aan, met voornaam, achternaam en e-mailadres (R8), en dat account wordt het eerste beheeraccount ([Toegangsbeveiliging 80](toegangsbeveiliging.md#80-het-eerste-beheeraccount)).
- De sector van een afnemer is impliciet: deze catalogus is de instantie voor de sector gemeenten, en een afnemer behoort tot die sector zonder dat iemand het kiest (Afnemer *behoort tot* Sector, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). Een andere sector krijgt een eigen instantie, met haar eigen sector. Een gebruik-beheerder krijgt nooit met een sector te maken; een aanbod-beheerder kan zijn aanbod koppelen aan de referentiearchitecturen van meer sectoren ([Aanbod 2](aanbod.md#2-software-registreren-en-classificeren)), wat latent blijft zolang alleen de sector gemeenten wordt ondersteund (besluit van de redacteur, 2026-12-13).
- "Een bestaande gemeente of samenwerking kan ook aanbieder worden zonder nieuwe organisatieregistratie." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#opvoeren-door-functioneel-beheer-pve-66-gewijzigd))
- "Het toevoegen van deelname als aanbieder verandert het organisatietype en organisatie-ID niet." ([document §9](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md#opvoeren-door-functioneel-beheer-pve-66-gewijzigd))
- De functioneel beheerder kan bij een opgevoerde organisatie de bijbehorende accounts aanmaken ([PvE 66](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De functioneel beheerder voert gemeenten en samenwerkingen met de hand op en wijzigt ze met de hand; de catalogus neemt niets automatisch over uit een register.
- De catalogus vergelijkt de gemeenten met een openbaar overheidsregister (zoals CBS, organisaties.overheid.nl of TOOI). Een verschil, ook een aangekondigde herindeling, geeft een signaal in de werkvoorraad van de functioneel beheerder.
- Bij samenwerkingen is er alleen een signaal als een samenwerking die in de catalogus staat, in het register wijzigt; een samenwerking die in de catalogus ontbreekt, geeft geen signaal.
- De functioneel beheerder bepaalt de ingangsdatum van een wijziging en kan haar vooraf vastleggen.

**Conflicten**

Geen.

**Open vragen**

Geen.

### 67 Een ontbrekende aanbieder registreren

| Kenmerk | Waarde |
|---|---|
| PvE 67 | "Als gebruik-beheerder wil ik een aanbieder kunnen registreren die nog niet in de softwarecatalogus bestaat, zodat ik en andere gemeenten voor deze aanbieder pakketten kunnen registreren. Voorbeeld: een gemeente voert een open source community op als aanbieder en voert daarna de door deze community onderhouden open source oplossingen op." |
| Omschrijving | Een gebruik-beheerder van een gemeente of samenwerking, of een aanbod-beheerder van een andere aanbieder, kan een aanbieder registreren die nog niet in de catalogus bestaat, zodat hij en anderen voor die aanbieder applicaties kunnen registreren. Zo'n aanbieder heeft de vermelding *Gegevens bijgehouden door derde* en is niet publiek. Meldt de aanbieder zich later zelf aan, dan neemt zij de registratie in beheer, na de beoordeling van [64](#64-aanmeldingen-beoordelen-en-activeren). Dit hoort bij het cluster van eisen over aanbod en gebruik; de uitwerking volgt daar. |
| Informatiemodel | Aanbieder; Aanbieder *is geregistreerd door* Organisatie ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (zichtbaarheid) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#143](../../bronduidingen/issues/143.md) (niet-goedgekeurd); [#12](../../bronduidingen/issues/12.md) (goedgekeurd); [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) (conflict); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- Een gebruik-beheerder kan een aanbieder registreren die nog niet in de catalogus bestaat ([PvE 67](../../bronduidingen/documenten/pve-bijlage-1-2.md)); een aanbod-beheerder kan dat ook, voor een applicatie waarmee hij een koppeling registreert ([Aanbod 10](aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder)).
- Zo'n aanbieder krijgt registratiebeheerder derde en daarmee de vermelding *Gegevens bijgehouden door derde*; de registrator wordt vastgelegd.
- Na die registratie kunnen de gebruik-beheerder en andere afnemers applicaties voor die aanbieder registreren ([PvE 67](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een gebruik-beheerder kan een open source community als aanbieder registreren ([PvE 67](../../bronduidingen/documenten/pve-bijlage-1-2.md), voorbeeld).
- Wie zo'n aanbieder en haar applicaties ziet: zie de tabel in [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten).
- Meldt de aanbieder zich later zelf aan, dan neemt zij de registratie in beheer; die gaat ter beoordeling naar de functioneel beheerder ([64](#64-aanmeldingen-beoordelen-en-activeren)).

**Conflicten**


**Open vragen**

Geen.

## Ontsluiten organisaties

### 68 Overzicht van aanbieders

| Kenmerk | Waarde |
|---|---|
| PvE 68 | "Als gebruiker van de Softwarecatalogus wil ik een overzicht met zoek- en filteropties van alle organisaties die pakketten of diensten aanbieden, opdat ik deze kan selecteren en het aanbod kan bekijken." |
| Omschrijving | Elke bezoeker (in het PvE: gebruiker van de Softwarecatalogus, rol Alle) heeft een overzicht van alle aanbieders, met zoek- en filteropties, waaruit een aanbieder te selecteren is om haar aanbod te bekijken. Gebruikers van een gemeente zien alle contactgegevens; gebruikers van een leverancier zien de contactgegevens van gemeenten niet. Er is een filter op soort organisatie, en een bezoeker vindt de aanbieders met een document of overeenkomst van een bepaald type, zoals een DPIA. |
| Informatiemodel | Aanbieder met Contactgegevens ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)); Document met Documenttype, Overeenkomst met Overeenkomsttype en Gedeeld ([GIV-Gemeenten, Documentatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie)). |
| Type | Functioneel — raadplegen; niet-functioneel — beveiliging (autorisatie per gegeven) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#144](../../bronduidingen/issues/144.md) (goedgekeurd); [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3 |

**Acceptatiecriteria**

- Er is een overzicht van alle organisaties die applicaties of diensten aanbieden, met zoek- en filteropties, beschikbaar voor elke bezoeker ([PvE 68](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Vanuit het overzicht selecteert de bezoeker een aanbieder en bekijkt haar aanbod ([PvE 68](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het overzicht toont per aanbieder de naam, het logo, de soort organisatie en het aantal applicaties en diensten.
- Het overzicht toont de aanbieders, ongeacht hun soort organisatie *(afgeleid: het document definieert deelname als aanbieder als "De organisatie biedt softwareproducten of diensten aan", §3, precies de groep van PvE 68; het type zegt dat niet)*.
- Gebruikers van een leverancier zien de contactgegevens van gemeenten niet ([#144](../../bronduidingen/issues/144.md) r4).
- Gebruikers van een gemeente zien alle contactgegevens ([#144](../../bronduidingen/issues/144.md) r4).
- De contactgegevens van een aanbieder zijn openbaar; die van een gemeente of samenwerking zien alleen ingelogde gebruikers van gemeenten en samenwerkingen. Dit geldt ook voor de detailpagina, de export en de API.
- Van de personen van een organisatie delen de organisatiegegevens alleen haar contactpersonen, bij een aanbieder en bij een afnemer, met dezelfde zichtbaarheid als haar contactgegevens (R19). De contactpersonen van een softwareproduct, een dienst of een gebruik staan daar, niet bij de organisatie ([70](#70-contactpersonen-per-applicatie), [Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties)) (besluit van de redacteur, 2026-12-13).
- Er is een filter op soort organisatie ([#144](../../bronduidingen/issues/144.md) r4), met als waarden de soorten organisatie van [63](#63-zelf-een-organisatie-aanmelden).
- In plaats van een filter op gedeelde documenten, zoals certificaten en verwerkersovereenkomsten ([#144](../../bronduidingen/issues/144.md) r4), vindt een bezoeker de aanbieders met een document van een documenttype of een overeenkomst van een overeenkomsttype, zoals aanbieders met een DPIA ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie)). De vorm is nog te bepalen (zie Open vragen).
- Op documenttype vindt hij de aanbieders met een document van dat type over de aanbieder, zoals een ISO-certificering *(afgeleid: alleen een document over de organisatie zegt iets over de aanbieder; een document over een gebruik hoort bij de afnemer, R5)*.
- Op overeenkomsttype vindt hij de aanbieders die een gedeelde overeenkomst van dat type sloten, zoals een verwerkersovereenkomst; dat telt alleen gedeelde overeenkomsten en is er alleen voor wie ze mag zien ([Gebruik 36](gebruik.md#36-contractinformatie)).
- Welke organisaties zichtbaar zijn: zie [64](#64-aanmeldingen-beoordelen-en-activeren), en voor aanbieders waarvan een derde of VNG de gegevens bijhoudt de tabel in [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten).

**Conflicten**

Geen.

**Open vragen**

- **Vorm van zoeken op documenttype en overeenkomsttype.** Twee mogelijkheden, nog te bepalen (redacteur, 2026-12-12): een overzicht van alle objecttypen, waarin de bezoeker eerst filtert op organisaties en dan op documenttype; of eerst filteren op documenttype, waarna hij de aanbieders én de applicaties met zo'n document ziet. Dat raakt ook het zoeken in het aanbod ([Aanbod 1](aanbod.md#1-zoeken-en-filteren-op-standaarden)) en de [UX](ux.md).

### 69 Overzicht van afnemers

| Kenmerk | Waarde |
|---|---|
| PvE 69 | "Als gebruik-raadpleger wil ik een overzicht met zoek- en filteropties van alle organisaties die pakketten of diensten gebruiken, opdat ik deze kan selecteren en het gebruik kan bekijken." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-raadpleger van een gemeente of samenwerking heeft een overzicht van alle afnemers (organisaties die applicaties of diensten gebruiken), met zoek- en filteropties, waaruit een afnemer te selecteren is om haar gebruik te bekijken. |
| Informatiemodel | Afnemer, Gebruik ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); [GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#74](../../bronduidingen/issues/74.md) (twijfel); [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3 |

**Acceptatiecriteria**

- Er is een overzicht van alle organisaties die applicaties of diensten gebruiken, met zoek- en filteropties ([PvE 69](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Vanuit het overzicht selecteert de gebruik-raadpleger een afnemer en bekijkt haar gebruik ([PvE 69](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het overzicht is beschikbaar voor de rol gebruik-raadpleger van gemeenten en samenwerkingsverbanden ([PvE 69](../../bronduidingen/documenten/pve-bijlage-1-2.md), rol en organisatie).
- Het overzicht toont de afnemers *(afgeleid: het document definieert deelname als afnemer als "De organisatie registreert softwaregebruik", §3, precies de groep van PvE 69)*.
- Er zijn filters op soort organisatie, referentiecomponent, applicatie, aanbieder en standaard.
- Welke organisaties zichtbaar zijn: zie [64](#64-aanmeldingen-beoordelen-en-activeren).

**Conflicten**

Geen.

**Open vragen**

Geen.

## Registreren extra organisatieinformatie

### 70 Contactpersonen per applicatie

| Kenmerk | Waarde |
|---|---|
| PvE 70 | "Als aanbod-beheerder wil ik meerdere contactpersonen kunnen registreren en deze aan specifieke pakketten kunnen koppelen, zodat gebruikersvragen direct bij de juiste persoon terechtkomen en sneller afgehandeld kunnen worden." |
| Omschrijving | Een aanbod-beheerder kan meer gebruikersaccounts van de aanbieder als contactpersoon aanwijzen, elk voor specifieke applicaties, zodat vragen van bezoekers bij de juiste persoon terechtkomen. Een contactpersoon is geen eigen gegeven, maar een account dat aan de aanbieder gekoppeld is. |
| Informatiemodel | Softwareproduct *heeft contactpersoon* Gebruikersaccount, gekoppeld aan de Aanbieder (R9) ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)); de contactpersoon van de organisatie van [63](#63-zelf-een-organisatie-aanmelden) is Organisatie *heeft contactpersoon* Gebruikersaccount ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#73](../../bronduidingen/issues/73.md) (twijfel); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4 |

**Acceptatiecriteria**

- Een aanbod-beheerder kan meerdere contactpersonen voor de aanbieder registreren ([PvE 70](../../bronduidingen/documenten/pve-bijlage-1-2.md)): hij wijst accounts die aan de aanbieder gekoppeld zijn, aan als contactpersoon ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruikersaccount), R9).
- Een aanbod-beheerder kan een contactpersoon aan één of meer specifieke applicaties van de aanbieder koppelen ([PvE 70](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een account zonder voornaam en achternaam is niet aan te wijzen (R8): zie [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven).
- Wordt de accountkoppeling van een contactpersoon ingetrokken, dan vervalt zijn rol na een waarschuwing die de applicaties noemt, en de applicatie heeft dan geen contactpersoon, zonder terugval; de waarschuwing is alleen voor de aanbieder zelf: zie [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven).
- Bij een applicatie ziet elke bezoeker de contactpersoon die eraan is gekoppeld. Bij de organisatie staan alleen haar eigen contactpersonen, niet die van de applicaties ([68](#68-overzicht-van-aanbieders); besluit van de redacteur, 2026-12-13).
- Het formulier van de applicatie zegt bij de contactpersoon dat hij publiek zichtbaar is ([Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven), R19; besluit van de redacteur, 2026-12-13).

**Conflicten**


**Open vragen**

- **Wat van een contactpersoon openbaar is.** Een contactpersoon is een gebruikersaccount, en het e-mailadres van een account is de gebruikersnaam. Welke gegevens ziet een bezoeker? *Vraag aan de product owner* ([todo](../../todo.md)).

### 71 Aanvullende informatie over de organisatie

| Kenmerk | Waarde |
|---|---|
| PvE 71 | "Als aanbod-beheerder wil ik aanvullende informatie over mijn organisatie kunnen delen, een overzicht van de diensten, en links naar ondersteunende pagina's (zoals het support-portaal en handleidingen), zodat gebruikers een compleet beeld krijgen van onze organisatie en de kwaliteit van ons aanbod." Organisatie: Leverancier, open source community. |
| Omschrijving | Een aanbod-beheerder deelt aanvullende informatie over de aanbieder: een korte beschrijving en een lange beschrijving met opmaak, en links naar ondersteunende pagina's. De organisatiepagina toont in tabbladen de applicaties, contactpersonen en diensten van de aanbieder, en de koppelingen die zij aanbiedt, zodat bezoekers een compleet beeld krijgen van de aanbieder en haar aanbod. |
| Informatiemodel | Organisatie, met haar Softwareproducten en Diensten, de Koppelingen die zij ondersteunt (*geeft ondersteuning aan*), haar contactpersonen (*heeft contactpersoon* Gebruikersaccount) en de relatie *is deelnemer van* ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); [GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)). |
| Type | Functioneel — registratie en raadplegen |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#66](../../bronduidingen/issues/66.md) (goedgekeurd); [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4 |

**Acceptatiecriteria**

- Een organisatie heeft een korte en een lange beschrijving; in de lange beschrijving kan de aanbod-beheerder opmaak in Markdown gebruiken ([#66](../../bronduidingen/issues/66.md) r8, r18).
- De lange beschrijving mag koppen, vet, cursief, lijsten en links bevatten.
- De korte beschrijving is platte tekst van ten hoogste 300 tekens en staat in overzichten en zoekresultaten.
- De organisatiepagina toont in tabbladen de applicaties, contactpersonen, diensten en koppelingen van de organisatie ([#66](../../bronduidingen/issues/66.md) r18); het tabblad Contactpersonen toont de contactpersonen van de organisatie, niet die van haar applicaties en diensten (besluit van de redacteur, 2026-12-13).
- Een koppeling heeft geen eigenaar: het tabblad Koppelingen toont de koppelingen waarover de aanbieder Werkt nu of Onderdeel van het product geeft, met dat niveau ([Gebruik 40](gebruik.md#40-koppelingen-registreren)). Koppelingen met Niet ondersteund staan er niet; alleen de aanbod-beheerder van de aanbieder ziet ze daar, zodat hij het niveau later kan wijzigen (besluit van de redacteur, 2026-12-13).
- De contactpersonen van een applicatie of dienst staan niet op de organisatiepagina, maar bij die applicatie of dienst ([68](#68-overzicht-van-aanbieders), [70](#70-contactpersonen-per-applicatie); besluit van de redacteur, 2026-12-13).
- De organisatiepagina toont de samenwerkingen en communities waarvan de organisatie deelnemer is.
- Een aanbod-beheerder kan links naar ondersteunende pagina's van de aanbieder delen, zoals het support-portaal en handleidingen ([PvE 71](../../bronduidingen/documenten/pve-bijlage-1-2.md)), als een lijst van links met elk een naam en een URL, getoond op de organisatiepagina.
- De aanvullende informatie en de organisatiepagina gelden voor elke aanbieder, van elke soort organisatie.
- Geen KvK-nummer: zie [63](#63-zelf-een-organisatie-aanmelden), criteria *Organisatiegegevens en identiteit*.

**Conflicten**

Geen.

**Open vragen**

Geen.

## Wijzigingen

| Datum | Eis | Wijziging | Reden |
|---|---|---|---|
| 2026-12-10 | [63](#63-zelf-een-organisatie-aanmelden) | Niet de verplichte velden worden gemarkeerd, maar de velden die niet verplicht zijn ("(niet verplicht)"); in de stappen heet de beoordelaar *VNG*; vorm en plaats van teksten, het naamveld als zoekveld en de keuze van deelnemers en leden verwijzen naar [UX](ux.md). | [Testbevindingen Organisatie, testronde 1](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md); NL Design System; besluiten van de redacteur, 2026-12-10 |
| 2026-12-11 | 63–71 | Termen van het GIV-Gemeenten: soort organisatie en deelname in plaats van organisatietype en organisatierol; de rij *Informatiemodel* noemt de elementen van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md). Geen wijziging van de inhoud. | Besluiten van de redacteur, 2026-12-10 en 2026-12-11. |
| 2026-12-12 | 63, 66, 68, 70 | De rij *Informatiemodel*: Account heet Gebruikersaccount; het aanspreekpunt is Organisatie *heeft aanspreekpunt* Gebruikersaccount en de contactpersoon Softwareproduct *heeft contactpersoon* Gebruikersaccount, gekoppeld aan de aanbieder; Document staat in het nieuwe domein Documentatie. Geen wijziging van de criteria. | Contactpersoon en aanspreekpunt zijn rollen van een gebruikersaccount namens een organisatie; Document en Overeenkomst horen bij meer domeinen ([GIV-Gemeenten, Wijzigingen](../informatiemodel%20en%20begrippen/giv-gemeenten.md#wijzigingen)). |
| 2026-12-12 | [63](#63-zelf-een-organisatie-aanmelden), [64](#64-aanmeldingen-beoordelen-en-activeren), [66](#66-organisaties-opvoeren), [68](#68-overzicht-van-aanbieders), [70](#70-contactpersonen-per-applicatie), [71](#71-aanvullende-informatie-over-de-organisatie) | De aanmelder is het aanspreekpunt: het formulier vraagt geen apart aanspreekpunt, en bij het activeren wordt hij het eerste beheeraccount en aanspreekpunt. Bij het opvoeren is het aanspreekpunt een account, en een afnemer behoort tot de sector gemeenten. Het filter op gedeelde documenten wordt zoeken op documenttype en overeenkomsttype, in een vorm die nog te bepalen is. Een contactpersoon is een account van de aanbieder dat de aanbod-beheerder aanwijst, met een naam (R8); intrekken staat in [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven); wat openbaar is, is een open vraag. | Een aanspreekpunt is een gebruikersaccount, dat pas bij het activeren ontstaat; *Gedeeld* bestaat alleen bij een document over een gebruik, en een verwerkersovereenkomst is een overeenkomsttype; het model kent geen lijst van contactpersonen los van de accounts. Besluiten van de redacteur, 2026-12-12 ([plan impact GIV-Gemeenten](../../werkwijze/plannen/2026-12-12-impact-giv-gemeenten-op-de-eisen.md)). |
| 2026-12-12 | [65](#65-organisaties-samenvoegen), [71](#71-aanvullende-informatie-over-de-organisatie) | Een koppeling heeft geen eigenaar: een aanbieder biedt haar aan door er een ondersteuningsniveau over te geven. Bij 65 bepaalt de resulterende aanbieder welk niveau blijft als twee samengevoegde aanbieders er elk een ander gaven; bij 71 toont het tabblad Koppelingen de aangeboden koppelingen waarover de aanbieder een ondersteuningsniveau geeft. | Besluit van de redacteur, 2026-12-12 ([Gebruik 40](gebruik.md#40-koppelingen-registreren); [GIV-Gemeenten, Wijzigingen](../informatiemodel%20en%20begrippen/giv-gemeenten.md#wijzigingen)). |
| 2026-12-13 | [66](#66-organisaties-opvoeren), [68](#68-overzicht-van-aanbieders), [70](#70-contactpersonen-per-applicatie), [71](#71-aanvullende-informatie-over-de-organisatie) | De sector van een afnemer is impliciet per instantie. De organisatiegegevens delen van de personen alleen de aanspreekpunten, bij aanbieders en afnemers; contactpersonen staan bij een softwareproduct, dienst of gebruik. Het tabblad Koppelingen toont geen koppelingen met Niet ondersteund, behalve aan de eigen aanbod-beheerder. | Besluiten van de redacteur, 2026-12-13. |
| 2026-12-13 | [63](#63-zelf-een-organisatie-aanmelden), [66](#66-organisaties-opvoeren), [68](#68-overzicht-van-aanbieders), [70](#70-contactpersonen-per-applicatie), [71](#71-aanvullende-informatie-over-de-organisatie) | Het aanspreekpunt heet contactpersoon van de organisatie; het tabblad heet weer Contactpersonen en toont alleen de contactpersonen van de organisatie. Het formulier zegt bij een contactpersoon voor wie hij zichtbaar is. | Aanspreekpunt en contactpersoon zijn één rol; de relatie bepaalt waarvoor en voor wie (besluit van de redacteur, 2026-12-13). |
| 2026-12-14 | [63](#63-zelf-een-organisatie-aanmelden) | De keuze van deelnemers en leden staat bij de eis zelf, niet meer in UX; verwijzingen naar UX gaan naar de richtlijnen [Formulieren en invoer](ux-formulier-richtlijnen.md). | Herindeling van [UX](ux.md); besluit van de redacteur, 2026-12-14 |
