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
bijgewerkt: 2026-12-17
---

# Organisatie

Specificaties voor functionaliteitgroep *Organisatie* van het PvE (eisen 63–71). Uitleg: [Leeswijzer](../leeswijzer.md).

## Proces

Swimlane van het proces rond een organisatie, met per taak de PvE-eis. Bron van de plaat: [organisatie-proces.bpmn](../processen/organisatie-proces.bpmn). De taak *Ontbrekende aanbieder registreren* (67) staat niet in het document maar is besloten door de redacteur; *Niet geactiveerd* is het afwijzen van een aanmelding (zie [64](#64-aanmeldingen-beoordelen-en-activeren)).

![Swimlane: registratie van organisaties](../processen/organisatie-proces.svg)

## Bronnen

Wat elke bron hier levert (zie de [Leeswijzer](../leeswijzer.md#bronnen)):

- [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md): de basis van het proces en de criteria. Deze specificatie vervangt het document (besluit van de redacteur, 2026-12-03); een cluster van criteria noemt het als bron, en waar het afwijkt, geldt deze pagina.
- [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie): het model dat deze pagina volgt.
- [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md): kent alleen de actoren Aanbieder en Afnemer, zonder definitie, en bepaalt hier niets.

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

- [C1 Aanmeldformulier openen](#c1-aanmeldformulier-openen)
- [C2 Organisatie zoeken](#c2-organisatie-zoeken)
- [C3 Soort organisatie kiezen](#c3-soort-organisatie-kiezen)
- [C4 Organisatiegegevens invullen](#c4-organisatiegegevens-invullen)
- [C5 Aanmelding insturen](#c5-aanmelding-insturen)
- [C6 Aanmelding bekijken](#c6-aanmelding-bekijken)
- [C9 Verstuurde uitnodigingen bekijken](#c9-verstuurde-uitnodigingen-bekijken)
- [C11 Aanmelding activeren](#c11-aanmelding-activeren)
- [C14 Organisatie opvoeren](#c14-organisatie-opvoeren)
- [C15 Deelname wijzigen](#c15-deelname-wijzigen)
- [C16 Organisatiegegevens wijzigen](#c16-organisatiegegevens-wijzigen)

**Conflicten**

- **Verplichte gegevens binnen het document.** §4 maakt website en algemeen e-mailadres verplicht; §6 stap 3 vraagt "minimaal de naam en het aanspreekpunt"; §9 noemt vóór activering naam, type, deelname en aanspreekpunt. Besluit: §4 geldt (besluit van de product owner, 2026-12-08).
- **Bewaren in concept.** PvE 63 vraagt "in concept kunnen registreren", en het document laat een onvolledige registratie als concept bewaren (§8, §9). Besluit: een registratie die niet is ingestuurd, wordt niet bewaard; de registratiestatus kent geen Concept (besluit van de redacteur, 2026-12-02).

**Open vragen**

Geen.

### 64 Aanmeldingen beoordelen en activeren

| Kenmerk | Waarde |
|---|---|
| PvE 64 | "Als functioneel beheerder wil ik een overzicht hebben van organisaties met de status 'concept' (geregistreerd door aanbod- of gebruik-beheerders), zodat ik deze kan fiatteren, wijzigen of samenvoegen met bestaande organisaties." |
| Omschrijving | Een organisatieregistratie heeft een registratiestatus: Ter beoordeling, Actief of Inactief; de status beschrijft de deelname aan de catalogus, niet het bestaan van de organisatie. De functioneel beheerder heeft één overzicht van alle organisaties, dat opent met de aanmeldingen met status Ter beoordeling (in het PvE: 'concept'), controleert per aanmelding de gegevens, de soort organisatie en mogelijke dubbele registraties, en activeert de organisatie bij goedkeuring (in het PvE: fiatteren) of wijst de aanmelding af, met een toelichting. De functioneel beheerder kan een aanmelding wijzigen of samenvoegen met een bestaande organisatie. Activeren is publiceren: een aangemelde organisatie is pas zichtbaar en vindbaar voor bezoekers als zij Actief is. |
| Informatiemodel | Organisatie ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — beheer; niet-functioneel — beveiliging (zichtbaarheid) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §6, §8, §9; [#139](../../bronduidingen/issues/139.md); [#447](../../bronduidingen/issues/447.md); [#140](../../bronduidingen/issues/140.md) |

**Acceptatiecriteria**

- [C5 Aanmelding insturen](#c5-aanmelding-insturen)
- [C7 Organisaties overzien](#c7-organisaties-overzien)
- [C8 Werkvoorraad met aanmeldingen bekijken](#c8-werkvoorraad-met-aanmeldingen-bekijken)
- [C9 Verstuurde uitnodigingen bekijken](#c9-verstuurde-uitnodigingen-bekijken)
- [C10 Aanmelding beoordelen](#c10-aanmelding-beoordelen)
- [C11 Aanmelding activeren](#c11-aanmelding-activeren)
- [C12 Aanmelding samenvoegen met een bestaande organisatie](#c12-aanmelding-samenvoegen-met-een-bestaande-organisatie)
- [C13 Aanmelding afwijzen](#c13-aanmelding-afwijzen)
- [C27 Organisatie Inactief zetten](#c27-organisatie-inactief-zetten)
- [C28 Organisatie verwijderen](#c28-organisatie-verwijderen)

**Conflicten**

- **Wat 'concept' is.** PvE 64 (baseline) gebruikt 'concept' voor een aanmelding die op fiattering wacht; het document noemt dat Ter beoordeling (§8). Het document gaat voor; de PvE-tekst blijft zichtbaar, met de vertaling in de criteria.

**Open vragen**


### 65 Organisaties samenvoegen

| Kenmerk | Waarde |
|---|---|
| PvE 65 | "Als functioneel beheerder wil ik, naar aanleiding van gemeentelijke herindeling of een leveranciersovername, organisaties en al hun relaties (aanbod en/of gebruik) kunnen samenvoegen met een bestaande of nieuwe organisatie, zodat de gemeente of leverancier het bestaande aanbod en gebruik niet opnieuw hoeft in te voeren." |
| Omschrijving | De functioneel beheerder kan, na een gemeentelijke herindeling of een overname van een leverancier, organisaties met al hun relaties (aanbod en/of gebruik) samenvoegen met een bestaande of een nieuwe organisatie, zodat aanbod en gebruik niet opnieuw hoeven te worden ingevoerd. Bij een herindeling kiezen de oude gemeenten zelf welk gebruik overgaat naar de nieuwe gemeente, en controleren zij dat; de functioneel beheerder voert de nieuwe gemeente op en verwijdert de oude. |
| Informatiemodel | Organisatie, met wat zij aanbiedt (Softwareproduct, Dienst, en het ondersteuningsniveau over een Koppeling: *geeft ondersteuning aan*) en gebruikt (Gebruik) ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); [GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)). |
| Type | Functioneel — beheer |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#141](../../bronduidingen/issues/141.md) (twijfel) |

**Acceptatiecriteria**

- [C14 Organisatie opvoeren](#c14-organisatie-opvoeren)
- [C29 Organisaties kiezen](#c29-organisaties-kiezen)
- [C30 Gegevens kiezen](#c30-gegevens-kiezen)
- [C31 Samenvoegen bevestigen](#c31-samenvoegen-bevestigen)
- [C32 Resulterende organisatie bekijken](#c32-resulterende-organisatie-bekijken)
- [C33 Oude organisatie opzoeken](#c33-oude-organisatie-opzoeken)
- [C34 Inloggen](#c34-inloggen)
- [C35 Ondersteuning van een koppeling bekijken](#c35-ondersteuning-van-een-koppeling-bekijken)
- [C36 Ondersteuningsniveau van een koppeling kiezen](#c36-ondersteuningsniveau-van-een-koppeling-kiezen)
- [C37 Interne gegevens van een gebruik bekijken](#c37-interne-gegevens-van-een-gebruik-bekijken)
- [C38 Herindeling voorbereiden](#c38-herindeling-voorbereiden)
- [C39 Gebruik kiezen voor de nieuwe gemeente](#c39-gebruik-kiezen-voor-de-nieuwe-gemeente)
- [C40 Overgang controleren](#c40-overgang-controleren)
- [C41 Oude gemeente verwijderen](#c41-oude-gemeente-verwijderen)
- **O10** De functioneel beheerder bepaalt de ingangsdatum van een samenvoeging en kan haar vooraf vastleggen; tot die datum blijven de organisaties ongewijzigd. Het signaal van een herindeling: zie [66](#66-organisaties-opvoeren).

**Conflicten**

Geen.

**Open vragen**

- **Een vastgelegde samenvoeging (O10).** Kan de functioneel beheerder haar tot de ingangsdatum wijzigen of annuleren, en gaat zij vanzelf in? Advies: ja, vanzelf. Voor een herindeling is O10 niet meer nodig ([C38](#c38-herindeling-voorbereiden)); de vraag is of O10 voor een overname blijft.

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

- [C14 Organisatie opvoeren](#c14-organisatie-opvoeren)
- [C15 Deelname wijzigen](#c15-deelname-wijzigen)
- [C17 Signaal uit het register bekijken](#c17-signaal-uit-het-register-bekijken)
- [C38 Herindeling voorbereiden](#c38-herindeling-voorbereiden)
- **O12** De functioneel beheerder bepaalt de ingangsdatum van een wijziging en kan haar vooraf vastleggen.

**Conflicten**

Geen.

**Open vragen**

- **Ingangsdatum van een wijziging (O12).** Een herindeling heeft een eigen ingangsdatum ([C38](#c38-herindeling-voorbereiden)). Is O12 nog nodig voor andere wijzigingen?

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

- [C12 Aanmelding samenvoegen met een bestaande organisatie](#c12-aanmelding-samenvoegen-met-een-bestaande-organisatie)
- [C18 Ontbrekende aanbieder registreren](#c18-ontbrekende-aanbieder-registreren)

**Conflicten**

Geen.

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

- [C19 Aanbieders zoeken](#c19-aanbieders-zoeken)
- [C21 Contactgegevens bekijken](#c21-contactgegevens-bekijken)
- [C26 Organisatiepagina bekijken](#c26-organisatiepagina-bekijken)

**Conflicten**

Geen.

**Open vragen**

- **Vorm van zoeken op documenttype en overeenkomsttype.** Het overzicht van aanbieders heeft er filters op ([C19](#c19-aanbieders-zoeken)). Of er een bredere vorm bij komt, is nog te bepalen (redacteur, 2026-12-12): een overzicht van alle objecttypen, waarin de bezoeker eerst filtert op organisaties en dan op documenttype; of eerst filteren op documenttype, waarna hij de aanbieders én de applicaties met zo'n document ziet. Dat raakt ook het zoeken in het aanbod ([Aanbod 1](aanbod.md#1-zoeken-en-filteren-op-standaarden)) en de [UX](ux.md).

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

- [C20 Afnemers zoeken](#c20-afnemers-zoeken)

**Conflicten**

Geen.

**Open vragen**

Geen.

## Registreren extra organisatieinformatie

### 70 Contactpersonen per applicatie

| Kenmerk | Waarde |
|---|---|
| PvE 70 | "Als aanbod-beheerder wil ik meerdere contactpersonen kunnen registreren en deze aan specifieke pakketten kunnen koppelen, zodat gebruikersvragen direct bij de juiste persoon terechtkomen en sneller afgehandeld kunnen worden." |
| Omschrijving | Een aanbod-beheerder kan meer gebruikersaccounts van de aanbieder als contactpersoon aanwijzen, elk voor specifieke applicaties, zodat vragen van bezoekers bij de juiste persoon terechtkomen. Een bezoeker ziet de naam van de contactpersoon en bereikt hem met een contactformulier. Een contactpersoon is geen eigen gegeven, maar een account dat aan de aanbieder gekoppeld is. |
| Informatiemodel | Softwareproduct *heeft contactpersoon* Gebruikersaccount, gekoppeld aan de Aanbieder (R9) ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)); de contactpersoon van de organisatie van [63](#63-zelf-een-organisatie-aanmelden) is Organisatie *heeft contactpersoon* Gebruikersaccount ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#73](../../bronduidingen/issues/73.md) (twijfel); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4 |

**Acceptatiecriteria**

- [C21 Contactgegevens bekijken](#c21-contactgegevens-bekijken)
- [C22 Contactformulier versturen](#c22-contactformulier-versturen)
- [C23 Contactverzoeken volgen](#c23-contactverzoeken-volgen)
- [C24 Contactpersonen aanwijzen](#c24-contactpersonen-aanwijzen)

**Conflicten**

Geen.

**Open vragen**

Geen.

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

- [C21 Contactgegevens bekijken](#c21-contactgegevens-bekijken)
- [C25 Organisatie beschrijven](#c25-organisatie-beschrijven)
- [C26 Organisatiepagina bekijken](#c26-organisatiepagina-bekijken)

**Conflicten**

Geen.

**Open vragen**

Geen.

## Acceptatiecriteria

De eisen hierboven noemen elk hun criteria. Een criterium is de eis, voor bouwer en product owner; *(automatisch)* is niet op een scherm te zien en toont de bouwer aan met een testrapport, *(wens: …)* vervalt als die wens niet wordt gebouwd. De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../testdatabase/testdatabase.md) en de labels uit [UX-teksten](ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

### 1. Een organisatie aanmelden (aanmelder; PvE 63, 80)

Dekt: [Zelf een organisatie aanmelden (63)](#63-zelf-een-organisatie-aanmelden), [Het eerste beheeraccount (80)](toegangsbeveiliging.md#80-het-eerste-beheeraccount).

Bronnen: [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §2, §4, §5, §6, §9; [#139](../../bronduidingen/issues/139.md) r11; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [Testbevindingen Organisatie, testronde 1](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B008, ORG-B018.

#### C1 Aanmeldformulier openen

Een bezoeker opent het publieke aanmeldformulier:

- boven het formulier staan vier stappen; de beginstand is *Vul in en verstuur*, *Bevestig het e-mailadres*, *We beoordelen de aanvraag* en *Krijg toegang na goedkeuring*;
- de intro zegt in één zin dat VNG gemeenten en samenwerkingen opvoert, met het contactadres van VNG.

<dl><dd><small><em>Test</em>

- Bezoeker: open het aanmeldformulier → Boven het formulier de vier stappen, in de intro de zin over gemeenten en samenwerkingen met een contactadres.

</small>
</dd></dl>

#### C2 Organisatie zoeken

De aanmelder typt de naam van de organisatie in het veld voor de organisatienaam:

- tijdens het typen toont het veld de organisaties met een gelijkende naam of website die een bezoeker mag zien;
- er is geen apart zoekveld;
- is de naam die van een organisatie die Actief is en haar gegevens zelf bijhoudt, dan kan hij niet insturen en verwijst de catalogus hem naar de contactpersoon van die organisatie of naar de functioneel beheerder;
- bij elke andere naam kan hij verder, ook als een derde of VNG de gegevens van die organisatie bijhoudt.

<dl><dd><small><em>Test</em>

- Bezoeker: typ Noor → Leverancier Noord verschijnt onder het veld.
- Bezoeker: vul Leverancier Noord in en verstuur → Je kunt niet insturen; je ziet Sanne Berg en VNG als contact.
- Bezoeker: typ Ver → Leverancier Ver verschijnt niet.
- Bezoeker: vul Leverancier Ver in → Je kunt verder.

</small>
</dd></dl>

#### C3 Soort organisatie kiezen

De aanmelder kiest één soort organisatie:

- te kiezen zijn alleen Leverancier en Community, elk met een korte aanvullende uitleg;
- de aanvullende uitleg bij het veld zegt dat vereniging, stichting en gemeenschappelijke regeling rechtsvormen zijn en geen soort organisatie; de rechtsvorm wordt niet vastgelegd;
- het formulier vraagt de deelname niet: wie zich aanmeldt, is aanbieder;
- een gemeente of samenwerking weigert de catalogus, ook als zij buiten het formulier om binnenkomt *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: open *Soort organisatie* → Alleen Leverancier en Community, elk met uitleg.
- Bezoeker: open de aanvullende uitleg bij het veld → De uitleg over rechtsvormen.
- Bezoeker: bekijk het formulier → Er is geen veld *Wat doet je organisatie in de catalogus?*.
- Testrapport: een aanmelding van een gemeente of samenwerking die buiten het formulier om binnenkomt, wordt geweigerd.

</small>
</dd></dl>

#### C4 Organisatiegegevens invullen

Wie een organisatie registreert, met het aanmeldformulier of als functioneel beheerder, vult in:

- de organisatienaam, de website en het algemene e-mailadres, en als hij wil een telefoonnummer;
- bij een gemeente het CBS-nummer;
- bij een samenwerking de soort samenwerking, en als hij wil de deelnemende gemeenten;
- bij een community, als hij wil, de leden: gemeenten, leveranciers en samenwerkingen, ook alleen gemeenten;
- bij een aanmelding de aanmelder zelf als contactpersoon, met voornaam, achternaam en e-mailadres, en als hij wil zijn functie;
- bij een aanmelding, als hij wil, een toelichting voor VNG.

Verder:

- deelnemers en leden kiest hij in een zoekbare keuzelijst van organisaties in de catalogus, met de soort bij elke optie;
- er is geen veld voor een KvK-nummer of een ander extern nummer;
- de organisatie krijgt een uniek organisatie-ID *(automatisch)*;
- haar gegevens staan los van die van personen *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: kies Community → Het veld *Leden* verschijnt.
- Bezoeker: typ Oost bij *Leden* → Gemeente Oost, met de soort Gemeente.
- Bezoeker: kies Gemeente Oost en Gemeente West als leden → Beide staan bij *Leden*.
- Bezoeker: bekijk de velden voor de contactpersoon → Voornaam, achternaam, e-mailadres en *Functie* (niet verplicht); nergens een KvK-nummer.
- Bezoeker: vul in: Community Bron, `www.bron.example`, `info@bron.example`, Bram Kok, `bram@test.example` en een toelichting → Alles is ingevuld.
- Testrapport: het organisatie-ID, en organisatiegegevens apart van persoonsgegevens.

</small>
</dd></dl>

#### C5 Aanmelding insturen

De aanmelder stuurt de aanmelding in:

- pas dan bewaart de catalogus haar;
- hij ziet dat zij is ontvangen, dat VNG haar beoordeelt na de bevestiging van zijn e-mailadres, en dat na goedkeuring een e-mail met inloggegevens volgt;
- hij krijgt een bevestigingsmail;
- bevestigt hij, dan krijgt de aanmelding de registratiestatus Ter beoordeling en gaat zij naar de functioneel beheerder;
- bevestigt hij niet binnen 7 dagen, dan verwijdert de catalogus haar *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: vul een aanmelding in en sluit het venster zonder insturen → Fatima vindt haar nergens.
- Bezoeker: stuur de aanmelding van Community Bron in → Je ziet dat zij is ontvangen en wat er nu gebeurt.
- Bezoeker: bevestig het e-mailadres met de mail in de mailbox van Bram → Je ziet dat VNG de aanmelding beoordeelt.
- Bezoeker: stuur nog een aanmelding in en bevestig niet → Bij de volgende testronde vindt Fatima haar nergens.

</small>
</dd></dl>

#### C6 Aanmelding bekijken

De aanmelder krijgt per e-mail een link naar zijn aanmelding:

- de link toont een beknopt overzicht per onderdeel (organisatie, contactpersoon, toelichting), met de registratiestatus en zonder uitlegteksten;
- wijzigen kan hij de aanmelding niet;
- iedereen die de link heeft, ziet de aanmelding;
- de link vervalt zodra VNG beslist.

<dl><dd><small><em>Test</em>

- Bezoeker: open de link uit de e-mail → Een beknopt overzicht met *Registratiestatus* Ter beoordeling, zonder knop om te wijzigen.
- Bezoeker: open dezelfde link in een ander venster → Hetzelfde overzicht.

</small>
</dd></dl>

### 2. Aanmeldingen beoordelen (functioneel beheerder; PvE 63, 64, 67, 80)

Dekt: [Aanmeldingen beoordelen en activeren (64)](#64-aanmeldingen-beoordelen-en-activeren), [Zelf een organisatie aanmelden (63)](#63-zelf-een-organisatie-aanmelden), [Een ontbrekende aanbieder registreren (67)](#67-een-ontbrekende-aanbieder-registreren), [Het eerste beheeraccount (80)](toegangsbeveiliging.md#80-het-eerste-beheeraccount).

Bronnen: [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §6, §8, §9; [#139](../../bronduidingen/issues/139.md) r5, r11; [#447](../../bronduidingen/issues/447.md).

#### C7 Organisaties overzien

De functioneel beheerder heeft één overzicht van alle organisaties:

- het opent met de organisaties die Ter beoordeling zijn;
- hij kan filteren op registratiestatus, sorteren en zoeken;
- hij kan een aanmelding er meteen activeren.

<dl><dd><small><em>Test</em>

- Fatima: open het overzicht van organisaties → Bovenaan Leverancier Nieuw en Community Bron, met *Registratiestatus* Ter beoordeling.
- Fatima: filter op Inactief → Alleen Leverancier Oud.
- Fatima: zoek op Zuid → Leverancier Zuid.

</small>
</dd></dl>

#### C8 Werkvoorraad met aanmeldingen bekijken

De functioneel beheerder volgt de nieuwe aanmeldingen:

- een nieuwe aanmelding staat uiterlijk dezelfde dag in zijn werkvoorraad, met een link ernaar;
- zolang er aanmeldingen wachten, toont de catalogus hem een markering;
- eens per week krijgt hij een e-mail met de aanmeldingen die wachten *(automatisch)*;
- per aanmelding krijgt hij geen e-mail.

<dl><dd><small><em>Test</em>

- Fatima: open de werkvoorraad → Community Bron, met een link naar de aanmelding.
- Fatima: bekijk de navigatie → Een markering voor de wachtende aanmeldingen.
- Fatima: open de voorbeeldmail die de bouwer klaarzette → Leverancier Nieuw en Community Bron.
- Testrapport: elke week één e-mail, en geen e-mail per aanmelding.

</small>
</dd></dl>

#### C9 Verstuurde uitnodigingen bekijken

De functioneel beheerder ziet in één overzicht de verstuurde uitnodigingen, met de datum van versturen en of er is gereageerd:

- van aanmelders die hun e-mailadres nog niet bevestigden; zo'n aanmelding ziet hij alleen hier;
- van nieuwe gebruikers ([Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven));
- van ontbrekende aanbieders ([Aanbod 10](aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder)).

<dl><dd><small><em>Test</em>

- Fatima: open de verstuurde uitnodigingen nadat Community Bron is ingestuurd, vóór de bevestiging → Community Bron, met de datum van vandaag, zonder reactie.
- Fatima: open op dat moment het overzicht van organisaties → Community Bron staat er niet in.

</small>
</dd></dl>

#### C10 Aanmelding beoordelen

De functioneel beheerder beoordeelt een aanmelding:

- de catalogus toont hem de mogelijke dubbele registraties: organisaties met dezelfde naam of website, ook als een derde of VNG hun gegevens bijhoudt;
- hij kan de aanmelding wijzigen.

<dl><dd><small><em>Test</em>

- Fatima: open de aanmelding van Community Bron → De toelichting van Bram, en geen mogelijke dubbele registraties.

</small>
</dd></dl>

#### C11 Aanmelding activeren

De functioneel beheerder activeert een aanmelding:

- de registratiestatus wordt Actief;
- het account van de aanmelder wordt het eerste beheeraccount en de eerste contactpersoon;
- de aanmelder krijgt een e-mail met inloggegevens en instructies;
- de link naar de aanmelding vervalt;
- de organisatie is vanaf nu zichtbaar en vindbaar; tot dan zien alleen de functioneel beheerder en wie de link heeft haar, en vindt ieder ander, ook de VNG-raadpleger, haar niet in overzichten, zoekresultaten, detailpagina's, exports of de API.

<dl><dd><small><em>Test</em>

- Vera: zoek Community Bron → Niet gevonden.
- Fatima: activeer Community Bron, met een reden voor het afwijkende e-maildomein → *Registratiestatus* Actief.
- Bezoeker: open de mailbox van Bram → Een e-mail met inloggegevens en instructies.
- Bezoeker: open de link naar de aanmelding → Zij is niet meer te openen.
- Bezoeker: zoek Community Bron in het overzicht van aanbieders → Gevonden.

</small>
</dd></dl>

#### C12 Aanmelding samenvoegen met een bestaande organisatie

Is de organisatie van een aanmelding al geregistreerd, dan voegt de functioneel beheerder de aanmelding samen met die organisatie, zoals bij Organisaties kiezen ([C29](#c29-organisaties-kiezen)) tot en met Samenvoegen bevestigen ([C31](#c31-samenvoegen-bevestigen)). Registreerde een derde die organisatie, dan:

- neemt zij daarmee haar registratie in beheer: de registratiebeheerder wordt Aanbieder;
- wordt de aanmelder haar eerste beheeraccount en eerste contactpersoon.

Heeft die organisatie al een beheeraccount, dan:

- vervalt de aanmelding, en verandert er niets aan de organisatie en haar accounts;
- krijgt de aanmelder geen toegang, maar een e-mail dat zijn organisatie al in de catalogus staat, met een link naar het formulier om toegang te vragen ([Toegangsbeveiliging, C8](toegangsbeveiliging.md#c8-toegang-vragen)); een beheerder van die organisatie beslist en bepaalt de rol.

<dl><dd><small><em>Test</em>

- Bezoeker: meld Leverancier Ver aan als Bram Kok, met `www.ver.example`, en bevestig → De aanmelding is Ter beoordeling.
- Fatima: open de aanmelding → Mogelijke dubbele registratie: Leverancier Ver, *Gegevens bijgehouden door* Derde.
- Fatima: voeg de aanmelding samen met Leverancier Ver, met een reden voor het afwijkende e-maildomein → Bij Ver staat *Gegevens bijgehouden door* Aanbieder, met Bram Kok bij *Contactpersonen organisatie*.
- Bezoeker: zoek Leverancier Ver → Gevonden.
- Testrapport: een aanmelding samengevoegd met een organisatie die al een beheeraccount heeft; de aanmelder krijgt de e-mail met de link en heeft geen account.

</small>
</dd></dl>

#### C13 Aanmelding afwijzen

De functioneel beheerder wijst een aanmelding af:

- met een toelichting, die verplicht is;
- de aanmelder krijgt de toelichting per e-mail, en kan zich opnieuw aanmelden;
- de catalogus verwijdert de aanmelding met de persoonsgegevens; er is geen status Afgewezen en geen lijst van afgewezen aanmeldingen;
- de audit-logging bewaart twee jaar de naam van de organisatie, de toelichting en wie wanneer afwees *(automatisch; wens: [Niet-functioneel 90](niet-functioneel.md#90-logging-van-activiteiten))*.

<dl><dd><small><em>Test</em>

- Fatima: wijs Leverancier Nieuw af met een toelichting → Nieuw staat niet meer in het overzicht van organisaties, met geen enkel filter.
- Bezoeker: open de mailbox van Nora Post → Een e-mail met de toelichting.
- Testrapport: de logging van de afwijzing, twee jaar bewaard.

</small>
</dd></dl>

### 3. Organisaties opvoeren en bijhouden (functioneel beheerder; PvE 63, 66, 79)

Dekt: [Organisaties opvoeren (66)](#66-organisaties-opvoeren), [Zelf een organisatie aanmelden (63)](#63-zelf-een-organisatie-aanmelden), [Gebruikersrollen en rechten (79)](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten).

Bronnen: [Registratie van organisaties 0.1](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4, §5, §6, §9; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md).

#### C14 Organisatie opvoeren

De functioneel beheerder registreert een organisatie met het formulier van Organisatiegegevens invullen ([C4](#c4-organisatiegegevens-invullen)):

- hij kiest uit alle vijf soorten organisatie: Gemeente, Leverancier, Samenwerking, Community en Koepelorganisatie;
- hij kiest de deelname: aanbieder, afnemer of beide; afnemer kan alleen een gemeente of samenwerking zijn, en bij een koepelorganisatie mag de deelname leeg blijven;
- als contactpersoon kiest hij een bestaand account, of maakt hij er een aan met voornaam, achternaam en e-mailadres; dat account wordt het eerste beheeraccount;
- een sector kiest hij niet: een afnemer behoort tot de sector Gemeenten;
- na het opslaan is de organisatie Actief;
- daarna kan hij er meer accounts bij aanmaken.

<dl><dd><small><em>Test</em>

- Fatima: kies bij *Soort organisatie* Gemeente → Het veld *Gemeentecode (CBS)* verschijnt.
- Fatima: kies Samenwerking → De velden *Soort samenwerking* en *Deelnemende gemeenten*, met alleen gemeenten in de keuzelijst.
- Fatima: kies Leverancier → Afnemer is niet te kiezen.
- Fatima: voer Gemeente Meer op, met CBS-nummer 1999, deelname Afnemer en een nieuw account Mila Groen (`mila@test.example`) als contactpersoon, met een reden voor het afwijkende e-maildomein → Gemeente Meer is Actief; er was geen veld voor de sector.
- Bezoeker: open de mailbox van Mila → Een uitnodiging.

</small>
</dd></dl>

#### C15 Deelname wijzigen

De functioneel beheerder wijzigt de deelname van een organisatie, zoals een gemeente of samenwerking die ook aanbieder wordt:

- de soort organisatie en het organisatie-ID blijven *(ID: automatisch)*; er komt geen nieuwe registratie;
- de deelname Afnemer haalt hij alleen weg als de organisatie geen gebruik meer heeft;
- de deelname Aanbieder haalt hij alleen weg als zij geen aanbod meer heeft.

<dl><dd><small><em>Test</em>

- Fatima: geef Samenwerking Ring ook de deelname Aanbieder → Ring staat in het overzicht van aanbieders, met de soort Samenwerking.
- Testrapport: het organisatie-ID van Ring is niet veranderd.
- Fatima: haal bij Samenwerking Ring de deelname Afnemer weg → Dat kan niet: Ring heeft gebruik.

</small>
</dd></dl>

#### C16 Organisatiegegevens wijzigen

Wie de organisatiegegevens wijzigt:

- de beheerder van een organisatie die van de eigen organisatie;
- de functioneel beheerder die van elke organisatie;
- de soort organisatie, de deelname en de registratiestatus alleen de functioneel beheerder.

Een gemigreerde organisatie die onvolledig is, wordt pas opgeslagen als het ontbrekende gegeven is ingevuld.

<dl><dd><small><em>Test</em>

- Sanne: wijzig het *Algemeen telefoonnummer* van Leverancier Noord → Het nieuwe nummer staat bij Noord.
- Sanne: open *Soort organisatie* van Leverancier Noord → Je kunt het niet wijzigen.
- Testrapport: een onvolledige gemigreerde organisatie wordt pas opgeslagen als het ontbrekende gegeven is ingevuld.

</small>
</dd></dl>

#### C17 Signaal uit het register bekijken

De catalogus vergelijkt de gemeenten met een openbaar overheidsregister, zoals CBS, organisaties.overheid.nl of TOOI *(automatisch)*:

- een verschil, ook een aangekondigde herindeling, geeft de functioneel beheerder een signaal in zijn werkvoorraad;
- een samenwerking geeft alleen een signaal als zij in de catalogus staat en in het register wijzigt;
- de catalogus neemt niets over: de functioneel beheerder wijzigt de organisatie met de hand.

<dl><dd><small><em>Test</em>

- Fatima: open de werkvoorraad nadat de bouwer voor Gemeente West een verschil met het register klaarzette → Een signaal voor West; West zelf is niet gewijzigd.
- Testrapport: een samenwerking die in de catalogus ontbreekt, geeft geen signaal.

</small>
</dd></dl>

### 4. Een ontbrekende aanbieder registreren (gebruik-beheerder; PvE 67)

Dekt: [Een ontbrekende aanbieder registreren (67)](#67-een-ontbrekende-aanbieder-registreren).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C18 Ontbrekende aanbieder registreren

Een gebruik-beheerder registreert een aanbieder die niet in de catalogus staat:

- hij kan ook een open source community registreren;
- hij kiest Leverancier of Community, en vult de organisatiegegevens in; het formulier vraagt geen contactpersoon;
- de aanbieder krijgt *Gegevens bijgehouden door derde*;
- de catalogus legt vast welke organisatie haar registreerde *(automatisch)*;
- een aanbod-beheerder kan dat ook, maar alleen voor een applicatie waarmee hij een koppeling registreert ([Aanbod 10](aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder)), en voor een ontbrekende dienst *(wens: [Aanbod 16](aanbod.md#16-diensten-bij-een-applicatie))*.

<dl><dd><small><em>Test</em>

- Pieter: registreer de ontbrekende aanbieder Leverancier Kust en open *Soort organisatie* → Alleen Leverancier en Community; geen veld voor een contactpersoon.
- Pieter: sla Leverancier Kust op, met `www.kust.example` en `info@kust.example` → *Gegevens bijgehouden door* Derde.
- Bezoeker: zoek Leverancier Kust → Niet gevonden.

</small>
</dd></dl>

### 5. Organisaties vinden en contact opnemen (iedereen; PvE 68, 69, 70, 71)

Dekt: [Overzicht van aanbieders (68)](#68-overzicht-van-aanbieders), [Overzicht van afnemers (69)](#69-overzicht-van-afnemers), [Contactpersonen per applicatie (70)](#70-contactpersonen-per-applicatie), [Aanvullende informatie over de organisatie (71)](#71-aanvullende-informatie-over-de-organisatie).

Bronnen: [#144](../../bronduidingen/issues/144.md) r4.

#### C19 Aanbieders zoeken

Iedereen, ook een bezoeker, heeft een overzicht van de aanbieders, van elke soort organisatie, met:

- per aanbieder de naam, het logo, de soort organisatie en het aantal applicaties;
- per aanbieder het aantal diensten *(wens: [Aanbod 14](aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie), [16](aanbod.md#16-diensten-bij-een-applicatie))*;
- zoeken;
- een filter op soort organisatie;
- een filter op het documenttype van een document over de aanbieder, zoals een ISO-certificering;
- een filter op het overeenkomsttype van een gedeelde overeenkomst die de aanbieder sloot, zoals een verwerkersovereenkomst, alleen voor wie gedeelde overeenkomsten mag zien;
- een link naar de organisatiepagina van elke aanbieder.

<dl><dd><small><em>Test</em>

- Bezoeker: open het overzicht van aanbieders → Onder meer Leverancier Noord met 2 applicaties en 1 dienst, Gemeente Dal en Community Plein; Leverancier Oud niet.
- Bezoeker: filter op de soort Gemeente → Alleen Gemeente Dal.
- Bezoeker: zoek de aanbieders met een ISO-certificering → Leverancier Zuid.
- Bezoeker: kies Leverancier Noord → De organisatiepagina van Noord.

</small>
</dd></dl>

#### C20 Afnemers zoeken

Een gebruik-raadpleger heeft een overzicht van de afnemers, met:

- per afnemer de naam, de soort organisatie en het aantal applicaties in gebruik;
- zoeken;
- filters op soort organisatie, referentiecomponent, applicatie, aanbieder en standaard;
- een link naar het applicatieoverzicht van elke afnemer.

<dl><dd><small><em>Test</em>

- Ria: open het overzicht van afnemers → Onder meer Gemeente Oost, Gemeente West, Gemeente Dal en Samenwerking Ring; bij Gemeente West 3 applicaties.
- Ria: filter op de applicatie Belastingsysteem → Gemeente Oost, Samenwerking Ring en Gemeente West, die haar via Ring gebruikt.
- Ria: kies Gemeente West → Het applicatieoverzicht van West, met Zaaksysteem, Burgerloket en Belastingsysteem.
- Sanne: zoek het overzicht van afnemers → Het is er niet.

</small>
</dd></dl>

#### C21 Contactgegevens bekijken

Bij een organisatie, applicatie of dienst toont de catalogus de contactgegevens en de contactpersonen:

- de website, het algemene e-mailadres en het telefoonnummer van een aanbieder ziet iedereen, ook als zij een gemeente of samenwerking is; die van een organisatie die alleen afnemer is, alleen ingelogde gebruikers van gemeenten, samenwerkingen en VNG;
- bij een organisatie staan alleen haar eigen contactpersonen, bij een applicatie de contactpersonen daarvan;
- bij een dienst staan de contactpersonen van die dienst *(wens: [Aanbod 16](aanbod.md#16-diensten-bij-een-applicatie))*;
- ingelogde gebruikers van gemeenten, samenwerkingen en VNG zien van een contactpersoon de naam, het e-mailadres, het telefoonnummer en de functie;
- ieder ander ziet alleen de voornaam en achternaam van de contactpersonen van een aanbieder en van haar applicaties en diensten; de contactpersonen van een organisatie die alleen afnemer is, en van een gebruik, ziet hij niet.

Dat geldt ook voor exports en de API.

<dl><dd><small><em>Test</em>

- Bezoeker: open Leverancier Noord → *Website*, *Algemeen e-mailadres* en Sanne Berg, zonder haar e-mailadres.
- Pieter: open Leverancier Zuid → Joost Dijk, met `joost@test.example` en Productmanager.
- Joost: open Gemeente Oost → Geen website, e-mailadres of contactpersoon.
- Bezoeker: open Gemeente Dal → *Website*, *Algemeen e-mailadres* en Daan Visser, zonder zijn e-mailadres.
- Vera: open Gemeente West → *Website*, *Algemeen e-mailadres* en Wim Maas met zijn e-mailadres.

</small>
</dd></dl>

#### C22 Contactformulier versturen

Wie van een contactpersoon alleen de naam ziet, stuurt hem een bericht met het contactformulier bij die contactpersoon:

- de catalogus stuurt het bericht naar het e-mailadres van de contactpersoon;
- de afzender ziet dat e-mailadres niet.

<dl><dd><small><em>Test</em>

- Bezoeker: stuur Sanne Berg een bericht met het contactformulier bij Zaaksysteem → Haar e-mailadres is nergens te zien; het bericht staat in haar mailbox.

</small>
</dd></dl>

#### C23 Contactverzoeken volgen

De functioneel beheerder volgt de contactverzoeken:

- hij ziet het aantal contactverzoeken;
- kan een bericht niet worden bezorgd omdat het e-mailadres van de contactpersoon niet meer geldig is, dan krijgt hij een melding.

<dl><dd><small><em>Test</em>

- Fatima: bekijk het aantal contactverzoeken → Eén meer dan vóór Contactformulier versturen (C22).
- Testrapport: een bericht dat niet kan worden bezorgd, geeft de functioneel beheerder een melding.

</small>
</dd></dl>

### 6. De eigen organisatie presenteren (aanbod-beheerder; PvE 68, 70, 71)

Dekt: [Contactpersonen per applicatie (70)](#70-contactpersonen-per-applicatie), [Aanvullende informatie over de organisatie (71)](#71-aanvullende-informatie-over-de-organisatie), [Overzicht van aanbieders (68)](#68-overzicht-van-aanbieders).

Bronnen: [#144](../../bronduidingen/issues/144.md) r4; [#66](../../bronduidingen/issues/66.md) r8, r18.

#### C24 Contactpersonen aanwijzen

De aanbod-beheerder wijst accounts van de eigen organisatie aan als contactpersoon; wie te kiezen is, staat bij [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven):

- van de organisatie;
- van een of meer van haar applicaties;
- van een of meer van haar diensten *(wens: [Aanbod 16](aanbod.md#16-diensten-bij-een-applicatie))*.

Een organisatie, applicatie of dienst kan meer contactpersonen hebben.

<dl><dd><small><em>Test</em>

- Sanne: wijs Bas Kramer aan als contactpersoon van Leverancier Noord, Archiefpakket en Hosting Noord → Bas staat bij *Contactpersonen organisatie* van Noord, en bij Archiefpakket en Hosting Noord, naast Sanne.
- Sanne: zoek Pieter Bakker als contactpersoon → Hij is niet te kiezen.

</small>
</dd></dl>

#### C25 Organisatie beschrijven

De aanbod-beheerder legt bij de eigen organisatie vast, van elke soort organisatie:

- een korte beschrijving, platte tekst van ten hoogste 300 tekens, die in overzichten en zoekresultaten staat;
- een lange beschrijving met opmaak in Markdown: koppen, vet, cursief, lijsten en links;
- ondersteunende pagina's, zoals een support-portaal of handleiding, elk met een naam en een adres.

<dl><dd><small><em>Test</em>

- Sanne: vul bij Leverancier Noord een *Korte beschrijving* van 301 tekens in → Een foutmelding met het maximum.
- Sanne: vul een *Lange beschrijving* met een kop, een lijst en een link in → De organisatiepagina toont ze opgemaakt.
- Sanne: voeg de pagina Supportportaal toe met het adres `www.noord.example/support` → De link staat op de organisatiepagina.
- Bezoeker: zoek Noord → Het zoekresultaat toont de korte beschrijving.
- Daan: vul een *Korte beschrijving* in bij Gemeente Dal → Zij wordt opgeslagen.

</small>
</dd></dl>

#### C26 Organisatiepagina bekijken

De organisatiepagina van een aanbieder toont:

- in tabbladen haar applicaties, contactpersonen en koppelingen;
- een tabblad met haar diensten *(wens: [Aanbod 14](aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie), [16](aanbod.md#16-diensten-bij-een-applicatie))*;
- in het tabblad met koppelingen alleen de koppelingen waarvoor zij Werkt nu of Onderdeel van het product geeft, met dat ondersteuningsniveau; een koppeling met Niet ondersteund ziet daar alleen haar eigen aanbod-beheerder;
- de samenwerkingen en communities waarvan zij deelnemer of lid is;
- haar ondersteunende pagina's, als links.

<dl><dd><small><em>Test</em>

- Bezoeker: open Leverancier Zuid → *Applicaties en systeemsoftware*: Belastingsysteem; *Diensten*: Implementatie Zuid; *Contactpersonen organisatie*: Joost Dijk; *Communities*: Community Plein.
- Bezoeker: open het tabblad *Ondersteunde koppelingen* van Zuid → Koppeling 1 met Onderdeel van het product, koppeling 2 met Werkt nu.
- Daan: geef koppeling 2 het *Ondersteuningsniveau* Niet ondersteund en open Gemeente Dal → Koppeling 2 staat er, met Niet ondersteund.
- Bezoeker: open Gemeente Dal → Koppeling 2 staat er niet.

</small>
</dd></dl>

### 7. Deelname beëindigen (functioneel beheerder; PvE 64)

Dekt: [Aanmeldingen beoordelen en activeren (64)](#64-aanmeldingen-beoordelen-en-activeren).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C27 Organisatie Inactief zetten

De functioneel beheerder zet een organisatie die Actief is op Inactief, en terug:

- bij Inactief zetten bevestigt hij, en geeft hij een reden, die verplicht is;
- zolang zij Inactief is, staat de reden bij haar, en alleen VNG ziet die;
- zolang zij Inactief is, zien alleen VNG en de gemeenten en samenwerkingen die haar aanbod gebruiken, haar; voor ieder ander staat zij niet in overzichten en zoekresultaten;
- haar aanbod en gebruik blijven bewaard;
- een gemeente of samenwerking die haar aanbod gebruikt, ziet in haar applicatieoverzicht dat de aanbieder inactief is.

<dl><dd><small><em>Test</em>

- Fatima: zet Leverancier Zuid op Inactief → Een waarschuwing, met een verplicht veld *Reden van Inactief*.
- Fatima: vul als reden Overgenomen in en bevestig → Zuid is Inactief, met de reden.
- Bezoeker: zoek Leverancier Zuid → Niet gevonden.
- Pieter: open het applicatieoverzicht van Gemeente Oost → Belastingsysteem, met de vermelding dat de aanbieder inactief is.
- Pieter: open Leverancier Zuid → Geen *Reden van Inactief*.
- Vera: open Leverancier Zuid → *Reden van Inactief*: Overgenomen.
- Fatima: zet Leverancier Zuid weer op Actief → De reden is weg.
- Bezoeker: zoek Leverancier Zuid → Gevonden.

</small>
</dd></dl>

#### C28 Organisatie verwijderen

De functioneel beheerder verwijdert een organisatie:

- vooraf ziet hij welke accounts worden verwijderd, omdat zij daarna geen organisatie meer hebben ([Toegangsbeveiliging 81](toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie));
- wordt aanbod van haar nog gebruikt, doordat een gebruik of koppeling van een andere organisatie ernaar verwijst, dan blijft zij bestaan: VNG wordt registratiebeheerder van haar en van haar aanbod, met de vermelding *Gegevens bijgehouden door VNG*, zij zijn niet meer publiek, en haar accountkoppelingen vervallen;
- ook een dienst van een andere organisatie die naar haar aanbod verwijst, telt als gebruik *(wens: [Aanbod 16](aanbod.md#16-diensten-bij-een-applicatie))*;
- aanbod van haar dat niet wordt gebruikt, kan hij dan verwijderen.

<dl><dd><small><em>Test</em>

- Fatima: verwijder Leverancier Oud → Een waarschuwing dat het account van Otto Blom wordt verwijderd.
- Fatima: bevestig → Leverancier Oud is weg, ook met het filter Inactief.
- Fatima: verwijder Leverancier Ver → Ver blijft, met *Gegevens bijgehouden door* VNG, net als Burgerloket.
- Fatima: bekijk *Gebruikers* van Leverancier Ver → Bram Kok staat er niet meer.
- Bezoeker: zoek Leverancier Ver → Niet gevonden.
- Fatima: verwijder Afsprakenmodule → Zij is weg.

</small>
</dd></dl>

### 8. Organisaties samenvoegen (functioneel beheerder; PvE 65)

Dekt: [Organisaties samenvoegen (65)](#65-organisaties-samenvoegen).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

Na een overname van een leverancier, of als samenwerkingen samengaan, voegt de functioneel beheerder organisaties samen, zodat niemand aanbod en gebruik opnieuw hoeft in te voeren. De *oude organisatie* gaat op in de *resulterende organisatie*. Een gemeentelijke herindeling gaat anders: zie [cluster 10](#10-herindeling-van-gemeenten-functioneel-beheerder-en-gebruik-beheerder-pve-65-66).

#### C29 Organisaties kiezen

De functioneel beheerder kiest:

- een of meer oude organisaties;
- de resulterende organisatie: een bestaande organisatie van dezelfde soort, die Actief is.

Een nieuwe resulterende organisatie voert hij eerst op met Organisatie opvoeren ([C14](#c14-organisatie-opvoeren)).

<dl><dd><small><em>Test</em>

- Sanne: open Leverancier Noord → Je kunt niet samenvoegen.
- Fatima: start een samenvoeging en kies Leverancier Zuid als oude organisatie → Zuid is gekozen.
- Fatima: bekijk waarin Zuid kan opgaan → Alleen leveranciers die Actief zijn; Gemeente Oost staat er niet bij.
- Fatima: kies Leverancier Noord → Noord is gekozen.

</small>
</dd></dl>

#### C30 Gegevens kiezen

De functioneel beheerder kiest welke gegevens blijven:

- per organisatiegegeven;
- per applicatie of koppeling die meer dan een van de organisaties gebruikt: de gegevens van het gebruik;
- per dienst die meer dan een van de organisaties afneemt: de gegevens van het gebruik *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*.

<dl><dd><small><em>Test</em>

- Fatima: bekijk de gegevens waaruit je kiest → *Website* en *Algemeen e-mailadres* staan er van Noord en van Zuid.
- Fatima: kies de *Website* van Zuid → `www.zuid.example` is gekozen.
- Fatima: kies het *Algemeen e-mailadres* van Noord → `info@noord.example` is gekozen.
- Testrapport: twee samenwerkingen die dezelfde applicatie gebruiken; de functioneel beheerder kiest van welk gebruik de gegevens blijven.

</small>
</dd></dl>

#### C31 Samenvoegen bevestigen

De functioneel beheerder bevestigt het samenvoegen:

- eerst ziet hij een waarschuwing met het aantal applicaties, accounts en koppelingen dat meegaat;
- de waarschuwing noemt apart het eigen gebruik en het gebruik van het aanbod door afnemers;
- pas als hij bevestigt, voegt de catalogus samen.

<dl><dd><small><em>Test</em>

- Fatima: ga naar de waarschuwing → Er gaan 1 applicatie, 1 gebruiker en 2 koppelingen mee; geen eigen gebruik, en 2 gebruiken van Belastingsysteem door afnemers.
- Fatima: annuleer en zoek Leverancier Zuid → Zuid bestaat nog.
- Fatima: doorloop Organisaties kiezen (C29) en Gegevens kiezen (C30) opnieuw en bevestig → Je ziet dat Zuid is samengevoegd met Noord.

</small>
</dd></dl>

#### C32 Resulterende organisatie bekijken

Na het samenvoegen heeft de resulterende organisatie:

- de gekozen gegevens, en de deelname als aanbieder en afnemer van alle samengevoegde organisaties;
- het aanbod: software en de ondersteuning van koppelingen;
- de diensten die zij aanboden *(wens: [Aanbod 14](aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie), [16](aanbod.md#16-diensten-bij-een-applicatie))*;
- het gebruik, met elke applicatie en koppeling één keer;
- het gebruik van diensten, met elke dienst één keer *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*;
- de samenwerkingen, communities, documenten en overeenkomsten, ook de documenten en overeenkomsten van elk gebruik dat dubbel was;
- de registraties van de oude organisatie: zij is de organisatie die ze registreerde *(automatisch)*;
- alle andere relaties: geen enkele verwijst nog naar de oude organisatie *(automatisch)*.

<dl><dd><small><em>Test</em>

- Fatima: open Leverancier Noord → *Website* is `www.zuid.example`, *Algemeen e-mailadres* is `info@noord.example`.
- Fatima: bekijk *Applicaties en systeemsoftware* → Zaaksysteem, Archiefpakket en Belastingsysteem.
- Fatima: bekijk *Diensten* → Hosting Noord en Implementatie Zuid.
- Fatima: bekijk *Ondersteunde koppelingen* → Koppelingen 1 en 2, elk één keer.
- Fatima: bekijk *Communities* en *Documenten* → Community Plein en Certificaat Zuid.
- Pieter: open Belastingsysteem → *Geregistreerd door* Leverancier Noord.

</small>
</dd></dl>

#### C33 Oude organisatie opzoeken

Na het samenvoegen:

- is de oude organisatie verdwenen uit de catalogus, en is zij niet Inactief;
- opent haar link de resulterende organisatie;
- verwijst haar organisatie-ID naar de resulterende organisatie *(automatisch)*.

<dl><dd><small><em>Test</em>

- Fatima: zoek Leverancier Zuid → Zij is er niet, ook niet met *Registratiestatus* Inactief.
- Fatima: open de link naar Leverancier Zuid die je vóór Samenvoegen bevestigen (C31) bewaarde → Leverancier Noord opent.

</small>
</dd></dl>

### 9. Verder werken na het samenvoegen (gebruikers van de oude organisatie; PvE 65, 81)

Dekt: [Organisaties samenvoegen (65)](#65-organisaties-samenvoegen), [Altijd gekoppeld aan een organisatie (81)](toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C34 Inloggen

Een gebruiker van de oude organisatie werkt verder:

- hij logt in met hetzelfde e-mailadres, hetzelfde wachtwoord en dezelfde tweede factor;
- zijn account hoort bij de resulterende organisatie, met dezelfde gebruikersrollen;
- waarvoor hij contactpersoon was, is hij dat nog;
- de eerste keer dat hij inlogt, ziet hij een melding dat zijn account nu bij de resulterende organisatie hoort; er gaat geen e-mail uit;
- had hij bij de samengevoegde organisaties een andere functie, dan blijft die bij de resulterende organisatie;
- hoorde zijn account al bij meer van de samengevoegde organisaties, dan ziet hij de resulterende organisatie één keer, met al zijn gebruikersrollen.

<dl><dd><small><em>Test</em>

- Joost: log in zoals vóór het samenvoegen → Een melding dat je account nu bij Leverancier Noord hoort.
- Joost: log daarna opnieuw in → Geen melding meer.
- Joost: bekijk *Organisaties* en *Rollen* → Alleen Leverancier Noord, met de rol Aanbod-beheerder.
- Joost: bekijk *Contactpersoon voor* → Leverancier Noord en Belastingsysteem.
- Testrapport: een gebruiker die bij beide organisaties hoorde, ziet Noord één keer, met al zijn rollen en de functie die hij bij Noord had.

</small>
</dd></dl>

#### C35 Ondersteuning van een koppeling bekijken

Gaven de samengevoegde aanbieders elk een ondersteuningsniveau voor dezelfde koppeling, dan toont de koppeling er één:

- waren de niveaus gelijk, dan blijft dat niveau, zonder keuze, met de meest recente datum van bevestiging en de toelichting die daarbij hoort;
- waren zij verschillend, dan geldt voorlopig het laagste en krijgt de aanbod-beheerder een signaal in zijn werkvoorraad.

<dl><dd><small><em>Test</em>

- Joost: open koppeling 1 → Onder *Ondersteuning door aanbieders* heeft Leverancier Noord het *Ondersteuningsniveau* Onderdeel van het product.
- Joost: open koppeling 2 → Daar heeft Leverancier Noord het *Ondersteuningsniveau* Werkt nu.
- Joost: open je werkvoorraad → Er is een signaal voor koppeling 2, niet voor koppeling 1.
- Testrapport: bij een gelijk niveau met verschillende datums van bevestiging blijft de meest recente datum, met haar toelichting.

</small>
</dd></dl>

#### C36 Ondersteuningsniveau van een koppeling kiezen

Waren de ondersteuningsniveaus van de samengevoegde aanbieders verschillend:

- de aanbod-beheerder van de resulterende organisatie kiest welk niveau blijft;
- de functioneel beheerder kan dat niet.

<dl><dd><small><em>Test</em>

- Fatima: open koppeling 2 → Je kunt het *Ondersteuningsniveau* van Leverancier Noord niet kiezen.
- Joost: kies bij koppeling 2 het *Ondersteuningsniveau* Onderdeel van het product → De koppeling toont dat ondersteuningsniveau.
- Joost: open je werkvoorraad → Het signaal is weg.

</small>
</dd></dl>

#### C37 Interne gegevens van een gebruik bekijken

De gebruik-beheerder van de resulterende organisatie ziet bij een gebruik de interne gegevens van de oude organisaties:

- de interne documenten, de risico's en de maatregelen van alle samengevoegde gebruiken;
- was het gebruik dubbel, dan staan de interne notities onder elkaar, met tussen twee notities een regel die zegt van welke oude organisatie de volgende komt.

<dl><dd><small><em>Test</em>

- Testrapport: twee samengevoegde samenwerkingen met dezelfde applicatie; hun interne notities staan onder elkaar, met de naam van de oude organisatie.

</small>
</dd></dl>

### 10. Herindeling van gemeenten (functioneel beheerder en gebruik-beheerder; PvE 65, 66)

Dekt: [Organisaties samenvoegen (65)](#65-organisaties-samenvoegen), [Organisaties opvoeren (66)](#66-organisaties-opvoeren).

Bronnen: het PvE en besluiten van de redacteur en de product owner, 2026-12-17.

De oude gemeenten kiezen zelf wat overgaat naar de nieuwe gemeente, en controleren dat. De functioneel beheerder voert alleen de nieuwe gemeente op en verwijdert de oude.

#### C38 Herindeling voorbereiden

De functioneel beheerder bereidt een herindeling voor, ook ruim vóór de ingangsdatum:

- hij voert de nieuwe gemeente op met Organisatie opvoeren ([C14](#c14-organisatie-opvoeren));
- hij kiest de gemeenten die erin opgaan, en de ingangsdatum; een gemeente kan in meer dan een nieuwe gemeente opgaan;
- de gebruik-beheerders van de oude gemeenten krijgen een signaal in hun werkvoorraad;
- tot de ingangsdatum telt de nieuwe gemeente niet mee in aantallen en statistieken; vanaf die datum telt zij mee en de oude niet meer *(automatisch)*.

<dl><dd><small><em>Test</em>

- Fatima: open Gemeente Meer, kies bij *Ontstaat uit* Gemeente Oost en Gemeente West, met bij *Ingangsdatum van de herindeling* een datum over een maand → Opgeslagen.
- Pieter: open de werkvoorraad → Een signaal dat Gemeente Oost opgaat in Gemeente Meer, met de datum.
- Testrapport: de aantallen afnemers vóór en na de ingangsdatum.

</small>
</dd></dl>

#### C39 Gebruik kiezen voor de nieuwe gemeente

De gebruik-beheerder van een oude gemeente kiest in het eigen applicatieoverzicht welk gebruik van software, koppelingen en diensten *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))* overgaat:

- alles wat hij kiest, gaat over, met alle gegevens, documenten, overeenkomsten, notities en andere relaties; de nieuwe gemeente krijgt een kopie, en het gebruik van de oude gemeente blijft staan tot zij wordt verwijderd;
- kiezen twee oude gemeenten dezelfde applicatie, dan staat zij twee keer in het applicatieoverzicht van de nieuwe gemeente, elk met de gemeente van herkomst: de applicatie is dezelfde, de gegevens die ermee worden beheerd nog niet;
- zijn die gegevens samengevoegd, dan zet de nieuwe gemeente een van de twee op Niet meer in gebruik of verwijdert zij hem;
- de nieuwe gemeente telt één keer als afnemer van die applicatie *(automatisch)*;
- in meer keren kiezen kan, tot de oude gemeente de overgang heeft bevestigd ([C40](#c40-overgang-controleren)).

<dl><dd><small><em>Test</em>

- Pieter: kies in het applicatieoverzicht Zaaksysteem voor Gemeente Meer → Zaaksysteem staat ook in het applicatieoverzicht van Gemeente Meer, met bij *Gemeente van herkomst* Gemeente Oost.
- Wim: kies Gemeente West, en kies in het applicatieoverzicht Zaaksysteem voor Gemeente Meer → Zaaksysteem staat twee keer in het applicatieoverzicht van Gemeente Meer, een van Gemeente Oost en een van Gemeente West.
- Pieter: open het applicatieoverzicht van Gemeente Oost → Zaaksysteem staat er nog.
- Testrapport: het overgegane gebruik heeft dezelfde documenten, overeenkomsten en interne notitie, en de nieuwe gemeente telt één keer als afnemer.

</small>
</dd></dl>

#### C40 Overgang controleren

De gebruik-beheerder van de oude gemeente controleert de overgang:

- hij ziet welk gebruik is overgegaan en welk niet;
- hij bevestigt dat de rest mag vervallen; de functioneel beheerder krijgt daarvan een signaal in zijn werkvoorraad;
- na de ingangsdatum krijgt een oude gemeente die nog niet bevestigde, een signaal.

<dl><dd><small><em>Test</em>

- Pieter: open de controle → Zaaksysteem is overgegaan, Belastingsysteem niet.
- Pieter: bevestig → Bevestigd.
- Fatima: open de werkvoorraad → Een signaal dat Gemeente Oost de overgang heeft bevestigd.

</small>
</dd></dl>

#### C41 Oude gemeente verwijderen

De functioneel beheerder verwijdert een oude gemeente zoals elke organisatie ([C28](#c28-organisatie-verwijderen)), met deze verschillen:

- dat kan pas na de ingangsdatum, en nadat de oude gemeente de overgang heeft bevestigd;
- hij controleert de inhoud niet: dat deed de oude gemeente;
- haar accounts gaan mee naar de nieuwe gemeente, met dezelfde gebruikersrollen, en werken verder zoals bij Inloggen ([C34](#c34-inloggen)) *(aanname)*.

<dl><dd><small><em>Test</em>

- Fatima: verwijder Gemeente Oost vóór de ingangsdatum → Dat kan niet, met de reden.
- Testrapport: na de ingangsdatum en de bevestiging is de oude gemeente weg, en logt haar gebruik-beheerder in bij de nieuwe gemeente met dezelfde rollen.

</small>
</dd></dl>

## Wijzigingen

| Datum | Eis | Wijziging | Reden |
|---|---|---|---|
| 2026-12-17 | [64](#64-aanmeldingen-beoordelen-en-activeren) | Wie een organisatie aanmeldt die al een beheeraccount heeft, krijgt geen toegang maar een link om toegang te vragen. | Besluit van de product owner, 2026-12-17. |
| 2026-12-17 | [65](#65-organisaties-samenvoegen), [66](#66-organisaties-opvoeren) | Een herindeling is geen samenvoeging meer: de oude gemeenten kiezen en controleren wat overgaat, en dezelfde applicatie mag dubbel in het overzicht van de nieuwe gemeente staan. | De functioneel beheerder is zo ontlast, en de gegevens van de oude gemeenten zijn nog niet samengevoegd. Besluiten van de product owner en de redacteur, 2026-12-17; dat de oude gemeente controleert en niet VNG, is een besluit van de redacteur. |
| 2026-12-16 | 63–71 | De 130 acceptatiecriteria zijn ingedikt tot 37, geordend naar wat een gebruiker doet, met testregels; twee criteria over de ingangsdatum (65-O10, 66-O12) wachten op de product owner. Aangevuld: de deelname haalt de functioneel beheerder alleen weg als er geen gebruik of aanbod meer is; bij het samenvoegen gaan ook het dubbele gebruik van een dienst of koppeling, de documenten en de registraties mee; bij een dienst staan contactpersonen; de organisatiepagina toont ook de communities; en houdt VNG een verwijderde organisatie bij, dan vervallen haar accountkoppelingen. | Korter, zonder dubbelingen en te testen. Waar elk oud criterium bleef: [verantwoording](../../werkwijze/indikken/organisatie.md#van-oud-naar-nieuw). Besluiten van de redacteur, 2026-12-16. |
| 2026-12-16 | [63](#63-zelf-een-organisatie-aanmelden) | Het publieke formulier laat alleen Leverancier en Community kiezen en vraagt de deelname niet. Kortere teksten, nieuwe teksten voor de stappen, en de uitleg over rechtsvormen achter een knop. Een aanmelding wordt alleen geweigerd bij de naam van een actieve organisatie die haar gegevens zelf bijhoudt. Wie de link heeft, ziet de aanmelding, tot VNG beslist; zonder bevestiging vervalt zij na 7 dagen. De functie van de aanmelder is een veld dat niet verplicht is. | [Testbevindingen Organisatie, testronde 1](../../testbevindingen/organisatie-testronde-1-feedback.md); besluiten van de redacteur, 2026-12-16. |
| 2026-12-16 | [64](#64-aanmeldingen-beoordelen-en-activeren) | Eén overzicht van alle organisaties, met filter op status, sorteren en zoeken, en een overzicht van verstuurde uitnodigingen. Een reden is verplicht bij Inactief en staat bij de organisatie. De logging bewaart van een afwijzing de naam, de reden en wie wanneer afwees. Vastgelegd is wie een organisatie ziet die Ter beoordeling of Inactief is. | [Testbevindingen Organisatie, testronde 1](../../testbevindingen/organisatie-testronde-1-feedback.md); besluiten van de redacteur, 2026-12-16. |
| 2026-12-16 | [65](#65-organisaties-samenvoegen), [70](#70-contactpersonen-per-applicatie) | Bij 65 noemt een waarschuwing vooraf wat meegaat, blijven gebruikers op dezelfde manier inloggen, en gaan bij een herindeling overeenkomsten, documenten en notities over. Bij 70 ziet wie het e-mailadres van een contactpersoon ziet, ook zijn functie. | [Testbevindingen Organisatie, testronde 1](../../testbevindingen/organisatie-testronde-1-feedback.md); besluiten van de redacteur, 2026-12-16. |
| 2026-12-16 | [67](#67-een-ontbrekende-aanbieder-registreren) | Een aanbieder die een derde registreerde, heeft geen contactpersoon. | Zij heeft nog geen accounts. Besluit van de redacteur, 2026-12-16. |
| 2026-12-15 | [67](#67-een-ontbrekende-aanbieder-registreren) | Verwijzing naar wie een ontbrekende aanbieder uitnodigt: eerst de gemeente, na vier weken VNG. | Besluit van de product owner, 2026-12-15 ([Aanbod 10](aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder)). |
| 2026-12-15 | [70](#70-contactpersonen-per-applicatie) | Ingelogde afnemers en VNG zien alle contactgegevens van contactpersonen; bezoekers en andere aanbieders zien alleen de voornaam en achternaam van wie publiek is (R19), en nemen contact op via een contactformulier. De functioneel beheerder ziet het aantal contactverzoeken en krijgt een melding bij een ongeldig e-mailadres. De open vraag vervalt. | Het e-mailadres is de gebruikersnaam; VNG krijgt zicht op contactverzoeken en verouderde adressen. Besluit van de product owner, 2026-12-15. |
| 2026-12-14 | [63](#63-zelf-een-organisatie-aanmelden) | Niet de verplichte velden worden gemarkeerd maar de velden die niet verplicht zijn ("(niet verplicht)"); de beoordelaar heet *VNG*; het formulier vraagt geen apart contactpersoon: de aanmelder wordt bij het activeren het eerste beheeraccount en de eerste contactpersoon; de keuze van deelnemers en leden staat bij de eis, de rest verwijst naar [UX](ux.md). | [Testbevindingen Organisatie, testronde 1](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md); NL Design System; besluiten van de redacteur, 2026-12-10 en 2026-12-12. |
| 2026-12-14 | 63–71 | Termen van het GIV-Gemeenten: soort organisatie en deelname, Gebruikersaccount, Document in het domein Documentatie; de rij *Informatiemodel* noemt de elementen van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md). Geen wijziging van de criteria. | Besluiten van de redacteur, 2026-12-10 tot en met 2026-12-12. |
| 2026-12-14 | [66](#66-organisaties-opvoeren), [68](#68-overzicht-van-aanbieders), [70](#70-contactpersonen-per-applicatie), [71](#71-aanvullende-informatie-over-de-organisatie) | Aanspreekpunt en contactpersoon zijn één rol: een account van de organisatie met een naam (R8); het tabblad heet Contactpersonen en toont die van de organisatie, en het formulier zegt voor wie een contactpersoon zichtbaar is. De sector van een afnemer is impliciet per instantie. Het filter op gedeelde documenten wordt zoeken op documenttype en overeenkomsttype, in een vorm die nog te bepalen is; wat openbaar is, is een open vraag. | Aanspreekpunt en contactpersoon zijn rollen van een gebruikersaccount namens een organisatie; de relatie bepaalt waarvoor en voor wie. Besluiten van de redacteur, 2026-12-12 en 2026-12-13 ([plan impact GIV-Gemeenten](../../werkwijze/plannen/2026-12-12-impact-giv-gemeenten-op-de-eisen.md)). |
| 2026-12-14 | [65](#65-organisaties-samenvoegen), [71](#71-aanvullende-informatie-over-de-organisatie) | Een koppeling heeft geen eigenaar: een aanbieder biedt haar aan door er een ondersteuningsniveau over te geven. Bij 65 bepaalt de resulterende aanbieder welk niveau blijft als samengevoegde aanbieders een ander gaven; bij 71 toont het tabblad Koppelingen de aangeboden koppelingen, niet die met Niet ondersteund, behalve aan de eigen aanbod-beheerder. | Besluiten van de redacteur, 2026-12-12 en 2026-12-13 ([Gebruik 40](gebruik.md#40-koppelingen-registreren); [GIV-Gemeenten, Wijzigingen](../informatiemodel%20en%20begrippen/giv-gemeenten.md#wijzigingen)). |
