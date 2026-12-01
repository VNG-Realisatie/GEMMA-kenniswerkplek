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
bijgewerkt: 2026-12-01
---

# Organisatie

Specificaties voor functionaliteitgroep *Organisatie* van het PvE (eisen 63–71), aangevuld met drie nieuwe eisen die het document *Registratie van organisaties* en issue #447 toevoegen. Het PvE is de baseline; het [document Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) (concept) bepaalt de inhoud waar het een eis uitwerkt; de issues vullen aan waar het document zwijgt. Het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) geeft de begrippen die de catalogus minstens moet kennen, het [Archi-model Softwarecatalogus](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) (concept) de gemeentelijke uitwerking ervan. Het [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) kent alleen de actoren Aanbieder en Afnemer, zonder definitie, en bepaalt hier niets.

Lezen: elk acceptatiecriterium is **[bron]**, met een link naar de bronduiding die het citaat bevat, of **[afgeleid]**, met de redenering. Criteria uit het document staan letterlijk tussen aanhalingstekens, met de paragraaf. De PvE-tekst van elke eis staat geciteerd in de bronduiding van het issue bij die eis; een criterium "PvE" linkt daarheen. Conflicten noemen elke bron; een *voorstel* is het oordeel van de AI en blijft een open vraag tot de redacteur beslist.

## Overzicht

| ID | Titel | Functionaliteit | Herkomst | Status |
|---|---|---|---|---|
| [ORG-N1](#org-n1-organisatietype-en-deelname) (*nieuw*) | Organisatietype en deelname | Beheren organisaties | aanvullend | voorgesteld |
| [ORG-N2](#org-n2-organisatiegegevens-en-identiteit) (*nieuw*) | Organisatiegegevens en identiteit | Beheren organisaties | aanvullend | voorgesteld |
| [ORG-N3](#org-n3-registratiestatus-en-zichtbaarheid) (*nieuw*) | Registratiestatus en zichtbaarheid | Beheren organisaties | aanvullend | voorgesteld |
| [63](#63-zelf-een-organisatie-aanmelden) | Zelf een organisatie aanmelden | Beheren organisaties | gewijzigd | voorgesteld |
| [64](#64-aanmeldingen-beoordelen-en-activeren) | Aanmeldingen beoordelen en activeren | Beheren organisaties | gewijzigd | voorgesteld |
| [65](#65-organisaties-samenvoegen) | Organisaties samenvoegen | Beheren organisaties | bestaand | baseline |
| [66](#66-organisaties-opvoeren-door-functioneel-beheer) | Organisaties opvoeren door functioneel beheer | Beheren organisaties | gewijzigd | voorgesteld |
| [67](#67-een-ontbrekende-aanbieder-registreren) | Een ontbrekende aanbieder registreren | Beheren organisaties | bestaand | baseline |
| [68](#68-overzicht-van-aanbieders) | Overzicht van aanbieders | Ontsluiten organisaties | aanvullend | voorgesteld |
| [69](#69-overzicht-van-afnemers) | Overzicht van afnemers | Ontsluiten organisaties | bestaand | baseline |
| [70](#70-contactpersonen-per-pakket) | Contactpersonen per pakket | Registreren extra organisatieinformatie | bestaand | baseline |
| [71](#71-aanvullende-informatie-over-de-organisatie) | Aanvullende informatie over de organisatie | Registreren extra organisatieinformatie | gewijzigd | voorgesteld |

Issues van deze functionaliteitgroep die geen specificatie bepalen: [twijfelgevallen](twijfelgevallen.md) (#73, #74, #140, #141, #142 en delen van #66 en #144) en [niet-goedgekeurd](niet-goedgekeurd.md) (#143).

## Beheren organisaties

### ORG-N1 Organisatietype en deelname

| Kenmerk | Waarde |
|---|---|
| ID | ORG-N1 (*nieuw*) |
| Omschrijving | Een organisatie heeft precies één organisatietype: Leverancier, Community, Vereniging of stichting, Gemeente of Samenwerking. Los daarvan wordt vastgelegd of zij deelneemt als aanbieder, als afnemer of als beide. Programma, project en open source zijn geen organisatietype. |
| Type | Functioneel — gegevens en registratie |
| Prioriteit | Eis (afgeleid: werkt PvE 63 en 66 uit, beide Eis) |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §1–§3, §9; [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Onderbouwing** — Het PvE verweeft rol (aanbod-beheerder, gebruik-beheerder) en soort organisatie (Leverancier, Gemeente, Samenwerkingsverband). Daardoor past een gemeente die ook software aanbiedt, of een community van gemeenten, er niet goed in. Het document scheidt wat een organisatie *is* (type) van hoe zij *deelneemt* (deelname). Het GIV doet hetzelfde: Leveranciers- en Gebruikersorganisatie zijn hoedanigheden die volgen uit wat een organisatie doet, en de Organisatietypelijst heeft daar geen waarden; die levert het document.

| Organisatietype | Omschrijving (§2) | Wie registreert (§2) |
|---|---|---|
| Leverancier | Bedrijf dat softwareproducten of diensten aanbiedt | Aanbieder zelf of functioneel beheer |
| Community | Groep organisaties en betrokkenen die gezamenlijk werkt aan de ontwikkeling, het beheer of de beschikbaarstelling van software (Signalen, Open Webconcept) | Aanbieder zelf of functioneel beheer |
| Vereniging of stichting | Vereniging of stichting die zelf of namens haar leden softwareproducten of diensten aanbiedt (VNG, Dimpact) | Aanbieder zelf of functioneel beheer |
| Gemeente | Gemeente die als afnemer, aanbieder of beide deelneemt | Alleen functioneel beheer |
| Samenwerking | Gemeentelijke samenwerkingsorganisatie die voor haar gezamenlijke bedrijfsvoering of dienstverlening deelneemt | Alleen functioneel beheer |

| Deelname (§3) | Betekenis |
|---|---|
| Aanbieder | De organisatie biedt softwareproducten of diensten aan |
| Afnemer | De organisatie registreert softwaregebruik |

**Acceptatiecriteria**

- **[bron]** "Bij registratie wordt één organisatietype geselecteerd." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- **[bron]** De selecteerbare organisatietypen zijn Leverancier, Community, Vereniging of stichting, Gemeente en Samenwerking, met de omschrijvingen uit de tabel hierboven ([document §2](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend)).
- **[bron]** "De definities van community en samenwerking worden in het formulier toegelicht." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend)) De toets (§2): wat vertegenwoordigt de registratie? Een groep rond softwareontwikkeling en -beheer is een community; een gezamenlijke gemeentelijke uitvoerings- of bedrijfsvoeringsorganisatie is een samenwerking.
- **[bron]** "Een community die uitsluitend uit gemeenten bestaat, kan als community worden geregistreerd." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- **[bron]** "Deelname als aanbieder en afnemer wordt afzonderlijk van het organisatietype vastgelegd." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- **[bron]** "Een gemeente of samenwerking kan tegelijkertijd aanbieder en afnemer zijn." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- **[bron]** "Programma en project zijn geen selecteerbare organisatietypen." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- **[bron]** "Open source is geen selecteerbaar organisatietype." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))
- **[bron]** "Er is één formulier voor het registreren van alle organisatietypen." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatietype-en-deelname-aanvullend))

**Conflicten**

- **Aantal organisatietypen.** Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) (concept) kent vier typen, zonder *Vereniging of stichting*; het document (concept) vijf. De rangorde beslist niet tussen twee concepten. Deze specificatie volgt het document, omdat het uitgewerkter is en het Archi-model als zijn informatiemodel noemt. *Voorstel:* het Archi-model bijwerken (Archi-model, Conflicten 1).
- **Typen in de issues.** [#142](../bronduidingen/issues/142.md) r5 noemt vier typen (Leverancier, Gemeente, Samenwerking, Community) en [#144](../bronduidingen/issues/144.md) r4 filtert ook op *dienstverlener*. Het document gaat voor (rangorde). Een dienstverlener is geen type, maar een aanbieder die diensten aanbiedt (zie [68](#68-overzicht-van-aanbieders)).

**Open vragen**

- Het Archi-model kent bij een samenwerking een *Samenwerkingtype* (belastingsamenwerking, ICT-samenwerking, omgevingsdienst, …) en bij elke organisatie een *sector* (ook in het GIV). Het document noemt geen van beide. Horen ze bij de organisatiegegevens, of bij de aanvullende vragen per type ([ORG-N2](#org-n2-organisatiegegevens-en-identiteit))?
- De prioriteit van deze nieuwe eis is afgeleid, niet vastgesteld.

### ORG-N2 Organisatiegegevens en identiteit

| Kenmerk | Waarde |
|---|---|
| ID | ORG-N2 (*nieuw*) |
| Omschrijving | Van elke organisatie legt de catalogus een vaste set gegevens vast, met een aanspreekpunt, en geeft haar automatisch een intern, uniek ID. Er wordt geen KvK-nummer of ander extern nummer gevraagd. Organisatiegegevens staan los van de gegevens van personen, zodat een wissel van aanspreekpunt of gebruiker de registratie niet raakt. Het formulier kan per organisatietype aanvullende vragen stellen. |
| Type | Functioneel — gegevens |
| Prioriteit | Eis (afgeleid: werkt PvE 63 en 66 uit, beide Eis) |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4, §9; [#139](../bronduidingen/issues/139.md); [#66](../bronduidingen/issues/66.md); [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Onderbouwing** — Het document legt de gegevens vast (§4) en kiest voor een intern ID: een extern nummer "heeft voor de organisatieregistratie geen toegevoegde waarde", en er hoeft geen keuze tussen holding en werkmaatschappij te worden gemaakt. Een besluit in [#139](../bronduidingen/issues/139.md) r5 ("geen KVK-koppeling") en het akkoord in [#66](../bronduidingen/issues/66.md) r18 ("KvK nummer is verwijderd uit het schema van organisatie") gaan dezelfde kant op. Het GIV maakt het KvK-nummer wel de unieke aanduiding; dat is een *bewuste afwijking van het GIV* (zie Conflicten). Het GIV legt het aanspreekpunt vast als de "contactpersoon die een Organisatie vertegenwoordigd bij de Softwarecatalogus", in de koppeling tussen account en organisatie.

| Veld (§4) | Verplicht | Toelichting |
|---|---|---|
| Naam | Ja | Naam waaronder de organisatie herkenbaar is in de catalogus |
| Organisatietype | Ja | Keuze uit de toegestane organisatietypen ([ORG-N1](#org-n1-organisatietype-en-deelname)) |
| Deelname | Ja | Aanbieder, afnemer of beide |
| Beschrijving | Nee | Korte toelichting op de organisatie |
| Website | Ja | Website van de organisatie |
| Algemeen e-mailadres | Ja | Algemeen contactadres van de organisatie |
| Logo | Nee | Logo van de organisatie |
| Aanspreekpunt | Ja | Minimaal één persoon met naam en e-mailadres |

**Acceptatiecriteria**

- **[bron]** De registratie kent de velden en de verplichtheid uit de tabel hierboven ([document §4](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend)).
- **[bron]** "Iedere organisatie heeft vóór activering minimaal een naam, organisatietype, deelnamekeuze en aanspreekpunt met naam en e-mailadres." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- **[bron]** "Iedere organisatie krijgt automatisch een intern, uniek ID." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- **[bron]** "Er wordt geen KvK-nummer of ander extern registratienummer gevraagd." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- **[bron]** "Organisatiegegevens worden afzonderlijk vastgelegd van persoonsgegevens." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- **[bron]** "De registratie ondersteunt dat later meerdere gebruikers aan dezelfde organisatie worden verbonden." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- **[bron]** "Een wijziging van aanspreekpunt vereist geen nieuwe organisatieregistratie." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))
- **[bron]** "Het formulier ondersteunt aanvullende vragen per organisatietype." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#organisatiegegevens-aanvullend))

**Conflicten**

- **KvK-nummer — bewuste afwijking van het GIV.** Het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) maakt `kvk-nummer` de verplichte unieke aanduiding van een organisatie (tekst, regel 325). Het document vraagt geen extern nummer (§4, §9), in lijn met [#139](../bronduidingen/issues/139.md) r5 en [#66](../bronduidingen/issues/66.md) r18; [#142](../bronduidingen/issues/142.md) r5 laat ook het OIN vervallen. Reden (besluit van de redacteur, 2026-12-01): een community is geen rechtspersoon, en de keuze tussen holding en werkmaatschappij verdwijnt.
- **Verplichte gegevens binnen het document.** §4 maakt website en algemeen e-mailadres verplicht; §6 stap 3 vraagt "minimaal de naam en het aanspreekpunt"; §9 noemt vóór activering naam, type, deelname en aanspreekpunt. *Voorstel:* §4 is de norm en §6 en §9 verwijzen ernaar; tot dan gelden beide criteria hierboven.
- **Telefoonnummer.** Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) noemt bij de contactgegevens van een organisatie website, e-mail en telefoonnummer; het document geen telefoonnummer. Het document gaat voor (uitgewerkter, zie ORG-N1); open vraag of een telefoonnummer nodig is.

**Open vragen**

- Welke aanvullende vragen per organisatietype nodig zijn, "wordt afzonderlijk vastgesteld" (§4); voorbeelden zijn de deelnemende gemeenten van een samenwerking en de leden en het doel van een community.
- Zonder extern nummer is het herkennen van dubbele registraties handwerk van functioneel beheer. Moet het systeem mogelijke dubbelen tonen (bijvoorbeeld op naam en website), bij de aanmelding ([63](#63-zelf-een-organisatie-aanmelden)) en bij de beoordeling ([64](#64-aanmeldingen-beoordelen-en-activeren))?
- Het document noemt één beschrijving; [#66](../bronduidingen/issues/66.md) r18 een korte en een lange (zie [71](#71-aanvullende-informatie-over-de-organisatie)).

### ORG-N3 Registratiestatus en zichtbaarheid

| Kenmerk | Waarde |
|---|---|
| ID | ORG-N3 (*nieuw*) |
| Omschrijving | Een organisatieregistratie heeft een status: Concept, Ter beoordeling, Actief of Inactief. De status beschrijft de deelname aan de catalogus, niet het bestaan van de organisatie. Een aangemelde organisatie is pas zichtbaar en vindbaar voor bezoekers nadat functioneel beheer haar heeft beoordeeld. |
| Type | Functioneel — gegevens; niet-functioneel — beveiliging (zichtbaarheid) |
| Prioriteit | Eis (afgeleid: werkt PvE 63 en 64 uit, beide Eis) |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §8; [#447](../bronduidingen/issues/447.md); [#140](../bronduidingen/issues/140.md) |

**Onderbouwing** — Het document legt de statussen vast (§8). [#447](../bronduidingen/issues/447.md) (goedgekeurd, sub-issue van #139) voegt toe dat een aangemelde aanbieder pas zichtbaar is na beoordeling, met als reden dat anders "kwaadwillende bezoekers direct zichtbare content kunnen publiceren". Het GIV kent geen status van een organisatie; dit is een aanvulling op de baseline.

| Status (§8) | Betekenis |
|---|---|
| Concept | De registratie is nog niet volledig of nog niet ingediend |
| Ter beoordeling | De aanmelding is ingediend en wacht op beoordeling door functioneel beheer |
| Actief | De organisatie is goedgekeurd en geregistreerd voor deelname aan de catalogus |
| Inactief | De organisatie neemt niet langer actief deel; de registratie blijft behouden |

**Acceptatiecriteria**

- **[bron]** Een organisatieregistratie heeft één van de statussen Concept, Ter beoordeling, Actief en Inactief, met de betekenis uit de tabel hierboven ([document §8](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#beoordelen-en-activeren-pve-64-gewijzigd)).
- **[bron]** "Een organisatie kan alleen ter beoordeling worden ingediend wanneer de verplichte gegevens, waaronder het aanspreekpunt, zijn ingevuld." ([document §8](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#beoordelen-en-activeren-pve-64-gewijzigd))
- **[bron]** Een via het aanmeldformulier aangemelde aanbieder is pas zichtbaar en vindbaar voor bezoekers, ingelogd en uitgelogd, nadat VNG de aanmelding heeft beoordeeld ([#447](../bronduidingen/issues/447.md)).
- **[afgeleid]** Een organisatie met status Concept of Ter beoordeling verschijnt niet in overzichten, zoekresultaten, detailpagina's, exports of de API voor bezoekers. Redenering: volgens §8 is zij dan niet beoordeeld; #447 eist dat zij dan niet zichtbaar of vindbaar is, en de reden (geen content publiceren via het formulier) geldt voor elk kanaal.

**Conflicten**

- **Naam van de status.** [#140](../bronduidingen/issues/140.md) r4 (leverancier, twijfel) stelt *Deactief* voor; het document noemt die status *Inactief*. Het document gaat voor.
- **Aantal statussen.** [#142](../bronduidingen/issues/142.md) r5 (leverancier, twijfel) kent alleen Concept en Actief. Het document gaat voor.
- **Wat 'concept' is.** Zie [64](#64-aanmeldingen-beoordelen-en-activeren).

**Open vragen**

- **Zichtbaarheid van een inactieve organisatie.** [#140](../bronduidingen/issues/140.md) r5 vraagt of een gedeactiveerde organisatie nog gepubliceerd kan zijn en vindt "logischer dat deze ook direct niet meer gepubliceerd is"; dat is een vraag, geen besluit. *Voorstel:* een inactieve organisatie is niet openbaar zichtbaar, haar aanbod en gebruik blijven bewaard. Open: zien gemeenten haar nog in hun eigen landschap?
- **Statusovergangen.** Geen bron zegt wie welke overgang maakt. *Voorstel:* Concept → Ter beoordeling (aanmelder); Ter beoordeling → Actief of terug naar Concept (functioneel beheer); Actief ↔ Inactief (functioneel beheer, of automatisch, zie [64](#64-aanmeldingen-beoordelen-en-activeren)); Concept → verwijderd (wie?).
- **Wat de aanmelder ziet.** Ziet en bewerkt de aanmelder zijn eigen registratie zolang die Concept of Ter beoordeling is ([#447](../bronduidingen/issues/447.md), [#139](../bronduidingen/issues/139.md) r5)?
- **Door een gemeente geregistreerde aanbieder.** Is die zichtbaar voor andere gemeenten vóór beoordeling? Zie [67](#67-een-ontbrekende-aanbieder-registreren).

### 63 Zelf een organisatie aanmelden

| Kenmerk | Waarde |
|---|---|
| ID | 63 |
| Omschrijving | Een aanbieder meldt zijn organisatie zelf aan met het registratieformulier, als Leverancier, Community of Vereniging of stichting, met deelname als aanbieder. Hij controleert eerst of de organisatie al bestaat. Een onvolledige registratie kan als Concept worden bewaard of verwijderd; na indienen wacht de aanmelding als Ter beoordeling op functioneel beheer. Gemeenten en samenwerkingen kunnen zich niet zelf aanmelden, ook niet om aanbieder te worden. |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (autorisatie bij verwerking) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §5, §6, §9; [#139](../bronduidingen/issues/139.md); [#447](../bronduidingen/issues/447.md) |

**PvE (baseline)** — "Als aanbod-beheerder wil ik zelf mijn organisatiegegevens in concept kunnen registreren, zodat mijn aanmelden snel en zonder fouten afgehandeld kan worden." Organisatie: Leverancier, Gemeente, Samenwerkingsverband. Reden Eis: "Zelfde functionaliteit die nodig is voor gemeenten".

**Onderbouwing** — Het document werkt de eis uit tot één formulier met toegang die afhangt van de gebruiker (§5) en een registratieproces (§6). Het wijzigt het PvE op twee punten: gemeenten en samenwerkingen melden zich niet zelf aan, en *concept* betekent nog niet ingediend. [#139](../bronduidingen/issues/139.md) (goedgekeurd) besluit dat er geen KvK-koppeling komt (zie [ORG-N2](#org-n2-organisatiegegevens-en-identiteit)) en legt toelichtende teksten en een melding na indienen vast (r11).

**Acceptatiecriteria**

- **[bron]** "Aanbieders kunnen zichzelf aanmelden als leverancier, community of vereniging/stichting." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd))
- **[bron]** Bij de aanmelding door een aanbieder staat deelname als aanbieder aan ([document §5](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd)).
- **[bron]** "Alleen functioneel beheer kan gemeenten en samenwerkingen opvoeren." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd))
- **[bron]** "Deze beperking geldt ook voor gemeenten en samenwerkingen die als aanbieder deelnemen." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd))
- **[bron]** "Deze beperking wordt zowel in de interface als bij verwerking van de registratie gecontroleerd." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd))
- **[bron]** Vóór het invullen controleert de aanmelder of de organisatie al bestaat; bestaat zij, dan wordt geen nieuwe registratie aangemaakt en wordt het verzoek verwezen naar het bestaande aanspreekpunt of functioneel beheer ([document §6](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd)).
- **[bron]** "Onvolledige registraties kunnen als concept worden bewaard maar ook verwijderd." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd))
- **[bron]** Een ingediende aanmelding krijgt de status Ter beoordeling ([document §6](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#aanmelden-door-een-aanbieder-pve-63-gewijzigd)).
- **[bron]** Bij elk organisatietype in het formulier staat een toelichting die naar de bestaande registraties verwijst ("Alle Nederlandse gemeenten zijn al opgenomen in de Softwarecatalogus"; eerst de lijst controleren) en het contactadres noemt ([#139](../bronduidingen/issues/139.md) r11). De teksten volgen de definities van [ORG-N1](#org-n1-organisatietype-en-deelname) (zie Conflicten).
- **[bron]** Na indienen ziet de aanmelder dat de aanmelding is ontvangen en door een beheerder wordt beoordeeld, en ontvangt hij een bevestigingsmail; na goedkeuring volgt een e-mail met inloggegevens en instructies ([#139](../bronduidingen/issues/139.md) r11).
- Zichtbaarheid vóór beoordeling: zie [ORG-N3](#org-n3-registratiestatus-en-zichtbaarheid).

**Conflicten**

- **Zelfregistratie van gemeenten en samenwerkingen.** PvE 63 (baseline) noemt als organisatie "Leverancier, Gemeente, Samenwerkingsverband", met de reden "Zelfde functionaliteit die nodig is voor gemeenten". Het document sluit Gemeente en Samenwerking uit van zelfregistratie (§5). [#139](../bronduidingen/issues/139.md) r11 laat een samenwerking die niet in de lijst staat het aanmeldformulier invullen. Het document gaat voor; het PvE blijft als baseline zichtbaar. Gevolg: een samenwerking die ontbreekt, is afhankelijk van functioneel beheer. *Voorstel:* voor gemeenten de regel van het document volgen (de set is compleet); voor samenwerkingen een aanvraag via het formulier toestaan die als Ter beoordeling binnenkomt, of uitdrukkelijk vastleggen dat zij via functioneel beheer gaan (document, Conflicten 1).
- **Definitie van community.** [#139](../bronduidingen/issues/139.md) r11 beperkt een community tot "een samenwerkingsverband van gemeenten die gezamenlijk applicaties (door)ontwikkelen"; het document laat ook leveranciers en anderen deelnemen (§2). Het document gaat voor; de toelichtende tekst van r11 wordt aangepast.

**Open vragen**

- Hoe controleert de aanmelder of de organisatie al bestaat, en hoe werkt de verwijzing naar het bestaande aanspreekpunt (§6)? *Voorstel:* zoeken op naam en website vóór het formulier.
- Krijgt functioneel beheer een signaal bij een nieuwe aanmelding ([#139](../bronduidingen/issues/139.md) r5: "bijvoorbeeld een mail naar een mailbox?")?
- Kan de aanmelder een onvolledig concept later bijwerken ([#139](../bronduidingen/issues/139.md) r5), en wie mag een concept verwijderen (§9)?
- De e-mail met inloggegevens na goedkeuring veronderstelt een account; gebruikersaccounts vallen buiten het document (§1) en horen bij [66](#66-organisaties-opvoeren-door-functioneel-beheer) en de toegangsbeveiliging.

### 64 Aanmeldingen beoordelen en activeren

| Kenmerk | Waarde |
|---|---|
| ID | 64 |
| Omschrijving | Functioneel beheer heeft een overzicht van aanmeldingen met status Ter beoordeling (in het PvE: 'concept'). Het controleert per aanmelding de gegevens, het gekozen organisatietype en mogelijke dubbele registraties, en activeert de organisatie bij goedkeuring. Het kan een aanmelding wijzigen of samenvoegen met een bestaande organisatie. |
| Type | Functioneel — beheer |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §6, §8, §9; [#139](../bronduidingen/issues/139.md); [#140](../bronduidingen/issues/140.md) |

**PvE (baseline)** — "Als functioneel beheerder wil ik een overzicht hebben van organisaties met de status 'concept' (geregistreerd door aanbod- of gebruik-beheerders), zodat ik deze kan fiatteren, wijzigen of samenvoegen met bestaande organisaties."

**Onderbouwing** — Het document beschrijft de beoordeling (§6 stap 5–7) en de statussen (§8). [#139](../bronduidingen/issues/139.md) r5 (goedgekeurd) legt vast dat functioneel beheer de aanmeldingen in een overzicht vindt en ze daar accepteert. [#140](../bronduidingen/issues/140.md) bevat een uitgewerkt voorstel voor acties per status, maar dat is niet vastgesteld (twijfel).

**Acceptatiecriteria**

- **[bron]** Functioneel beheer heeft een overzicht van de aanmeldingen die op beoordeling wachten, en kan een aanmelding daar accepteren ([#139](../bronduidingen/issues/139.md) r5: "Via tables wordt een overzicht gemaakt om de concepten te vinden. Daar kan de concept omgezet worden naar geaccepteerd.").
- **[afgeleid]** Het overzicht toont de registraties met status Ter beoordeling. Redenering: 'concept' in PvE 64 en in #139 r5 is een ingediende aanmelding die op fiattering wacht; het document noemt die status Ter beoordeling en gebruikt Concept voor een nog niet ingediende registratie (§8).
- **[bron]** "Functioneel beheer controleert vóór activering de gegevens, het organisatietype en mogelijke dubbele registraties." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#beoordelen-en-activeren-pve-64-gewijzigd))
- **[bron]** "Aanmeldingen van aanbieders worden door functioneel beheer beoordeeld." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#beoordelen-en-activeren-pve-64-gewijzigd))
- **[bron]** Bij goedkeuring wordt de organisatie geactiveerd: de status wordt Actief ([document §6, §8](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#beoordelen-en-activeren-pve-64-gewijzigd)).
- **[bron]** Functioneel beheer kan een aanmelding wijzigen, en samenvoegen met een bestaande organisatie (PvE 64, geciteerd in [#140](../bronduidingen/issues/140.md)); samenvoegen werkt zoals in [65](#65-organisaties-samenvoegen).
- **[bron]** Ontbreken bij goedkeuring gegevens, dan ontvangt de contactpersoon direct een overzicht van de ontbrekende gegevens; na een termijn opnieuw; zijn de gegevens twee weken later nog onvolledig, dan wordt de organisatie Inactief en ontvangt de contactpersoon een e-mail om de registratie te voltooien ([document §6 stap 7](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#beoordelen-en-activeren-pve-64-gewijzigd)). De eerste termijn ("x-periode") is niet vastgesteld; zie Open vragen.

**Conflicten**

- **Wat 'concept' is.** PvE 64 (baseline), [#139](../bronduidingen/issues/139.md) r5 en [#140](../bronduidingen/issues/140.md) gebruiken 'concept' voor een aanmelding die op fiattering wacht; het document noemt dat Ter beoordeling (§8). Het document gaat voor; de PvE-tekst blijft zichtbaar, met de vertaling in het tweede criterium.
- **Wie registraties in 'concept' maakt.** PvE 64 noemt registraties "door aanbod- of gebruik-beheerders"; het document laat alleen aanbieders zelf aanmelden. Registraties door gebruik-beheerders horen bij het open conflict van [67](#67-een-ontbrekende-aanbieder-registreren).

**Open vragen**

- **Stap 7 en §8.** Als indienen alleen kan met alle verplichte gegevens (§8), welke gegevens ontbreken dan nog bij goedkeuring? En hoe lang is de "x-periode"? *Voorstel:* stap 7 alleen laten gelden voor de aanvullende vragen per type, of schrappen; de termijn invullen.
- **Afwijzen.** Het document beschrijft goedkeuren, niet afwijzen. *Voorstel:* een afgewezen aanmelding gaat terug naar Concept, met een toelichting aan de aanmelder, of wordt verwijderd.
- **Acties per status.** [#140](../bronduidingen/issues/140.md) r4 stelt voor: bij Concept alleen Activeren en Verwijderen, bij Actief Deactiveren, met een bevestigingsvraag (r5). Niet vastgesteld; zie [twijfelgevallen](twijfelgevallen.md).
- **Hulp bij dubbelen.** Zie [ORG-N2](#org-n2-organisatiegegevens-en-identiteit), Open vragen.

### 65 Organisaties samenvoegen

| Kenmerk | Waarde |
|---|---|
| ID | 65 |
| Omschrijving | Functioneel beheer kan, na een gemeentelijke herindeling of een overname van een leverancier, organisaties met al hun relaties (aanbod en/of gebruik) samenvoegen met een bestaande of een nieuwe organisatie, zodat aanbod en gebruik niet opnieuw hoeven te worden ingevoerd. |
| Type | Functioneel — beheer |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#141](../bronduidingen/issues/141.md) (PvE-tekst; twijfel) |

**PvE (baseline)** — "Als functioneel beheerder wil ik, naar aanleiding van gemeentelijke herindeling of een leveranciersovername, organisaties en al hun relaties (aanbod en/of gebruik) kunnen samenvoegen met een bestaande of nieuwe organisatie, zodat de gemeente of leverancier het bestaande aanbod en gebruik niet opnieuw hoeft in te voeren."

**Onderbouwing** — Geen document regelt samenvoegen; het document Registratie van organisaties noemt dubbele registraties wel, maar niet het samenvoegen ervan. Het GIV kent geen samenvoegen. [#141](../bronduidingen/issues/141.md) geeft de behoefte (r3) en een voorstel voor de werking (r4), beide niet vastgesteld (twijfel). De eis blijft zoals in het PvE.

**Acceptatiecriteria**

- **[bron]** Functioneel beheer kan een organisatie samenvoegen met een bestaande organisatie (PvE 65, geciteerd in [#141](../bronduidingen/issues/141.md)).
- **[bron]** Functioneel beheer kan organisaties samenvoegen tot een nieuwe organisatie (PvE 65, geciteerd in [#141](../bronduidingen/issues/141.md)).
- **[bron]** Na samenvoegen horen het aanbod en het gebruik van de samengevoegde organisaties bij de resulterende organisatie, zonder dat ze opnieuw worden ingevoerd (PvE 65, geciteerd in [#141](../bronduidingen/issues/141.md)).

**Conflicten**

Geen.

**Open vragen**

- **Werking.** [#141](../bronduidingen/issues/141.md) r3: functioneel beheer wil het zelf doen, "met zo min mogelijk handelingen"; r4 (leverancier) stelt kiezen per veld, alle relaties overzetten en de oude organisatie verwijderen voor. Niet vastgesteld; zie [twijfelgevallen](twijfelgevallen.md).
- **Welke relaties.** "Al hun relaties" omvat aanbod en gebruik, maar ook koppelingen, diensten, contactpersonen, accounts en deelname aan samenwerkingen. Gaan ze allemaal over?
- **De oude organisatie.** Verwijderen (r4) of Inactief ([ORG-N3](#org-n3-registratiestatus-en-zichtbaarheid))? Volgens §8 betekent Inactief niet dat de organisatie is opgeheven. *Voorstel:* de oude organisatie verdwijnt, met een verwijzing naar de nieuwe, en het samenvoegen wordt vastgelegd (welke organisaties, wanneer, door wie).
- **Gebruikers en aanspreekpunt** van de oude organisatie: wat gebeurt er met hun accounts?
- **Herindeling uit een register.** Krijgt functioneel beheer een signaal als een gemeente uit het register verdwijnt (CBS, genoemd in [#141](../bronduidingen/issues/141.md) r3)?

### 66 Organisaties opvoeren door functioneel beheer

| Kenmerk | Waarde |
|---|---|
| ID | 66 |
| Omschrijving | Functioneel beheer voert organisaties van elk type op met hetzelfde registratieformulier; gemeenten en samenwerkingen alleen door functioneel beheer. Bij een gemeente of samenwerking legt het de deelname vast (afnemer, aanbieder of beide). Een bestaande gemeente of samenwerking die ook aanbieder wordt, houdt haar registratie. Functioneel beheer maakt de bijbehorende gebruikersaccounts aan. |
| Type | Functioneel — beheer |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld (gebruikersaccounts: baseline) |
| Bronnen | [Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §5, §6, §9; [#142](../bronduidingen/issues/142.md) (PvE-tekst; twijfel) |

**PvE (baseline)** — "Als functioneel beheerder wil ik nieuwe gemeenten, samenwerkingsverbanden tussen gemeenten, en leveranciers kunnen aanmaken, inclusief de bijbehorende gebruikersaccounts, zodat deze organisaties toegang hebben tot de softwarecatalogus."

**Onderbouwing** — Het document werkt het opvoeren uit (§5, §6) en de overgang van een gemeente naar ook aanbieder (§6). Gebruikersaccounts, die het PvE noemt, vallen buiten het document (§1, §4); dat deel blijft baseline. Wie gemeenten en samenwerkingen mag opvoeren, staat bij [63](#63-zelf-een-organisatie-aanmelden).

**Acceptatiecriteria**

- **[bron]** Functioneel beheer kan in het registratieformulier alle organisatietypen selecteren, inclusief Gemeente en Samenwerking ([document §5](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#opvoeren-door-functioneel-beheer-pve-66-gewijzigd)).
- **[bron]** Bij een gemeente of samenwerking legt functioneel beheer vast of zij als afnemer, aanbieder of beide deelneemt ([document §5, §6](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#opvoeren-door-functioneel-beheer-pve-66-gewijzigd)).
- **[bron]** Functioneel beheer controleert eerst of de organisatie al bestaat, vult de organisatiegegevens, het aanspreekpunt en eventuele aanvullende gegevens in, controleert de registratie en activeert de organisatie ([document §6](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#opvoeren-door-functioneel-beheer-pve-66-gewijzigd)).
- **[bron]** "Een bestaande gemeente of samenwerking kan ook aanbieder worden zonder nieuwe organisatieregistratie." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#opvoeren-door-functioneel-beheer-pve-66-gewijzigd))
- **[bron]** "Het toevoegen van deelname als aanbieder verandert het organisatietype en organisatie-ID niet." ([document §9](../bronduidingen/documenten/registratie-van-organisaties-0.1.md#opvoeren-door-functioneel-beheer-pve-66-gewijzigd))
- **[bron]** Functioneel beheer kan bij een opgevoerde organisatie de bijbehorende gebruikersaccounts aanmaken (PvE 66, geciteerd in [#142](../bronduidingen/issues/142.md)).

**Conflicten**

- **Typen en statussen.** [#142](../bronduidingen/issues/142.md) r5 (leverancier, twijfel) kent vier organisatietypen en de statussen Concept en Actief; het document vijf typen en vier statussen. Het document gaat voor (zie [ORG-N1](#org-n1-organisatietype-en-deelname), [ORG-N3](#org-n3-registratiestatus-en-zichtbaarheid)).

**Open vragen**

- **Gebruikersaccounts.** Hoe het eerste account ontstaat, regelt geen bron. *Voorstel:* het aanspreekpunt dat functioneel beheer vastlegt, krijgt het eerste account (PvE 80), en dat account geeft collega's toegang (PvE 78). Uit te werken bij de toegangsbeveiliging.
- **Gemeenten en samenwerkingen uit een register.** [#142](../bronduidingen/issues/142.md) r2 (leverancier) wil overheidsorganisaties ophalen uit TOOI; r3 noemt organisaties.overheid.nl als controle voor samenwerkingen. *Voorstel:* gemeenten en samenwerkingen eenmalig vullen en actueel houden uit een register; functioneel beheer vult alleen aan. Open: welk register, en hoe vaak bijwerken.

### 67 Een ontbrekende aanbieder registreren

| Kenmerk | Waarde |
|---|---|
| ID | 67 |
| Omschrijving | Een gebruik-beheerder van een gemeente of samenwerking kan een aanbieder registreren die nog niet in de catalogus bestaat, zodat hij en andere gemeenten voor die aanbieder pakketten kunnen registreren. Voorbeeld: een gemeente voert een open source community op als aanbieder en daarna de oplossingen die de community onderhoudt. |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#143](../bronduidingen/issues/143.md) (PvE-tekst; niet-goedgekeurd); [Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) (conflict); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**PvE (baseline)** — "Als gebruik-beheerder wil ik een aanbieder kunnen registreren die nog niet in de softwarecatalogus bestaat, zodat ik en andere gemeenten voor deze aanbieder pakketten kunnen registreren. Voorbeeld: een gemeente voert een open source community op als aanbieder en voert daarna de door deze community onderhouden open source oplossingen op."

**Onderbouwing** — Het document noemt PvE 67 niet en laat alleen de aanbieder zelf of functioneel beheer registreren (§2). [#143](../bronduidingen/issues/143.md) bevat alleen voorstellen van de leverancier (niet-goedgekeurd). Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) geeft wel een modelbasis: *geregistreerd door* (Gemeente, Samenwerking, Leverancier, Community) staat los van *is eigenaar van*, en de wizard applicatie heeft de stap "leverancier selecteren of nieuw toevoegen". De eis blijft zoals in het PvE, met het conflict als open vraag.

**Acceptatiecriteria**

- **[bron]** Een gebruik-beheerder kan een aanbieder registreren die nog niet in de catalogus bestaat (PvE 67, geciteerd in [#143](../bronduidingen/issues/143.md)).
- **[bron]** Na die registratie kunnen de gebruik-beheerder en andere gemeenten pakketten voor die aanbieder registreren (PvE 67, geciteerd in [#143](../bronduidingen/issues/143.md)).
- **[bron]** Een gebruik-beheerder kan een open source community als aanbieder registreren (PvE 67, voorbeeld, geciteerd in [#143](../bronduidingen/issues/143.md)).

**Conflicten**

- **Wie een aanbieder mag registreren.** PvE 67 (baseline) laat een gebruik-beheerder een aanbieder registreren; het document (concept) alleen de aanbieder zelf of functioneel beheer (§2), zonder PvE 67 te noemen. Het document wijzigt de eis dus niet uitdrukkelijk, maar zijn regel sluit haar uit. Gevolg: een gemeente kan software van een niet-geregistreerde aanbieder niet in haar landschap opnemen. *Voorstel:* een gebruik-beheerder maakt de aanbieder aan als Concept namens de aanbieder, met het kenmerk *geregistreerd door* (Archi-model), en functioneel beheer beoordeelt die zoals een eigen aanmelding (document, Conflicten 2).

**Open vragen**

- **Zichtbaarheid vóór beoordeling.** Volgens [#447](../bronduidingen/issues/447.md) is een aangemelde aanbieder niet zichtbaar vóór beoordeling ([ORG-N3](#org-n3-registratiestatus-en-zichtbaarheid)); PvE 67 wil dat "andere gemeenten" er pakketten voor kunnen registreren. Kunnen zij dat al vóór de beoordeling?
- **Contact met de aanbieder.** Wie benadert de aanbieder om de registratie over te nemen (gemeente of VNG), en wat als die niet reageert? Hangt samen met PvE 6, 9 en 10 (functionaliteitgroep Aanbod).

## Ontsluiten organisaties

### 68 Overzicht van aanbieders

| Kenmerk | Waarde |
|---|---|
| ID | 68 |
| Omschrijving | Elke gebruiker heeft een overzicht van alle organisaties die pakketten of diensten aanbieden, met zoek- en filteropties, waaruit hij een organisatie selecteert om haar aanbod te bekijken. Gemeenten zien alle contactgegevens; leveranciers zien de contactgegevens van gemeenten niet. Er is een filter op organisatietype en op gedeelde verklaringen. |
| Type | Functioneel — raadplegen; niet-functioneel — beveiliging (autorisatie per gegeven) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#144](../bronduidingen/issues/144.md) (goedgekeurd); [Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3 |

**PvE (baseline)** — "Als gebruiker van de Softwarecatalogus wil ik een overzicht met zoek- en filteropties van alle organisaties die pakketten of diensten aanbieden, opdat ik deze kan selecteren en het aanbod kan bekijken."

**Onderbouwing** — [#144](../bronduidingen/issues/144.md) r4 (goedgekeurd) legt vast wie welke contactgegevens ziet en welke filters er zijn. Met de deelname uit het document (§3) is "organisaties die aanbieden" een deelname, geen type: ook gemeenten, communities en verenigingen kunnen erin staan. De lijst met kenmerken per organisatie (r8) en het voorstel voor zoekresultaten (r13) zijn niet vastgesteld en staan bij de [twijfelgevallen](twijfelgevallen.md).

**Acceptatiecriteria**

- **[bron]** Er is een overzicht van alle organisaties die pakketten of diensten aanbieden, met zoek- en filteropties, beschikbaar voor elke gebruiker (PvE 68, geciteerd in [#144](../bronduidingen/issues/144.md)).
- **[bron]** Vanuit het overzicht selecteert de gebruiker een organisatie en bekijkt hij haar aanbod (PvE 68, geciteerd in [#144](../bronduidingen/issues/144.md)).
- **[afgeleid]** Het overzicht toont de organisaties met deelname als aanbieder, ongeacht hun organisatietype. Redenering: het document definieert deelname als aanbieder als "De organisatie biedt softwareproducten of diensten aan" (§3), precies de groep van PvE 68; het type zegt dat niet.
- **[bron]** Leveranciers zien de contactgegevens van gemeenten niet ([#144](../bronduidingen/issues/144.md) r4).
- **[bron]** Gemeenten zien alle contactgegevens ([#144](../bronduidingen/issues/144.md) r4).
- **[bron]** Er is een filter op soort organisatie ([#144](../bronduidingen/issues/144.md) r4), met als waarden de organisatietypen van [ORG-N1](#org-n1-organisatietype-en-deelname) (zie Conflicten).
- **[bron]** Er is een filter op gedeelde verklaringen, zoals certificaten en verwerkersovereenkomsten, met ja of nee ([#144](../bronduidingen/issues/144.md) r4).
- Welke organisaties zichtbaar zijn: zie [ORG-N3](#org-n3-registratiestatus-en-zichtbaarheid).

**Conflicten**

- **Soorten organisatie.** [#144](../bronduidingen/issues/144.md) r4 (historisch) filtert op leverancier, dienstverlener, gemeente en samenwerking; het document (concept) kent de typen Leverancier, Community, Vereniging of stichting, Gemeente en Samenwerking (§2), en geen *dienstverlener*. Het document gaat voor. *Voorstel:* filteren op organisatietype en op wat een aanbieder aanbiedt (pakketten, diensten).

**Open vragen**

- **Contactgegevens voor wie.** Zien bezoekers zonder account de contactgegevens? Zien gemeenten die van leveranciers? *Voorstel:* contactgegevens van een aanbieder zijn openbaar; die van een gemeente of samenwerking zien alleen ingelogde gebruikers van gemeenten, samenwerkingen en VNG. Dezelfde regel geldt dan voor detailpagina, export en API.
- **Verklaringen.** Het filter veronderstelt dat aanbieders verklaringen delen (PvE 53, functionaliteitgroep IBD-wensen); het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) heeft daarvoor de Verklaring met een type.
- **Kenmerken in het overzicht.** Welke kenmerken per organisatie het overzicht toont, is niet vastgesteld ([#144](../bronduidingen/issues/144.md) r8: "We willen dit graag verder verfijnen").

### 69 Overzicht van afnemers

| Kenmerk | Waarde |
|---|---|
| ID | 69 |
| Omschrijving | Een gebruik-raadpleger van een gemeente of samenwerking heeft een overzicht van alle organisaties die pakketten of diensten gebruiken, met zoek- en filteropties, waaruit hij een organisatie selecteert om haar gebruik te bekijken. |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#74](../bronduidingen/issues/74.md) (PvE-tekst; twijfel); [Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3 |

**PvE (baseline)** — "Als gebruik-raadpleger wil ik een overzicht met zoek- en filteropties van alle organisaties die pakketten of diensten gebruiken, opdat ik deze kan selecteren en het gebruik kan bekijken." Rol: Gebruik-raadpleger; organisatie: Gemeente, Samenwerkingsverband.

**Onderbouwing** — Geen document werkt de eis uit. [#74](../bronduidingen/issues/74.md) r3 beschrijft het overzicht in de huidige catalogus (*Pakketten van alle gemeenten en samenwerkingen*, met filters op organisatie, referentiecomponent en applicatienaam), maar stelt niet vast dat PvE 69 zo moet worden uitgewerkt (twijfel).

**Acceptatiecriteria**

- **[bron]** Er is een overzicht van alle organisaties die pakketten of diensten gebruiken, met zoek- en filteropties (PvE 69, geciteerd in [#74](../bronduidingen/issues/74.md)).
- **[bron]** Vanuit het overzicht selecteert de gebruiker een organisatie en bekijkt hij haar gebruik (PvE 69, geciteerd in [#74](../bronduidingen/issues/74.md)).
- **[bron]** Het overzicht is beschikbaar voor de rol gebruik-raadpleger van gemeenten en samenwerkingsverbanden (PvE 69, rol en organisatie, geciteerd in [#74](../bronduidingen/issues/74.md)).
- **[afgeleid]** Het overzicht toont de organisaties met deelname als afnemer. Redenering: het document definieert deelname als afnemer als "De organisatie registreert softwaregebruik" (§3), precies de groep van PvE 69.
- Welke organisaties zichtbaar zijn: zie [ORG-N3](#org-n3-registratiestatus-en-zichtbaarheid).

**Conflicten**

Geen.

**Open vragen**

- **Filters.** Welke filters naast organisatietype? [#74](../bronduidingen/issues/74.md) r3 beschrijft filters op organisatie, referentiecomponent en applicatienaam in de huidige catalogus. *Voorstel (open vraag):* referentiecomponent, applicatie en aanbieder, zodat "welke gemeenten gebruiken X voor Y" te beantwoorden is.
- **Organisatie of gebruik als ingang.** Is dit één overzicht van gebruik met een filter op organisatie, of een overzicht van organisaties met per organisatie haar gebruik? Hangt samen met PvE 33 ("gluren bij de buren").
- **Wie het niet ziet.** Gebruik is niet zichtbaar voor aanbieders (PvE 84). Zien medewerkers van VNG het overzicht?

## Registreren extra organisatieinformatie

### 70 Contactpersonen per pakket

| Kenmerk | Waarde |
|---|---|
| ID | 70 |
| Omschrijving | Een aanbod-beheerder kan meerdere contactpersonen registreren en elk aan specifieke pakketten koppelen, zodat vragen van gebruikers bij de juiste persoon terechtkomen. |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#73](../bronduidingen/issues/73.md) (PvE-tekst; twijfel); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4 |

**PvE (baseline)** — "Als aanbod-beheerder wil ik meerdere contactpersonen kunnen registreren en deze aan specifieke pakketten kunnen koppelen, zodat gebruikersvragen direct bij de juiste persoon terechtkomen en sneller afgehandeld kunnen worden."

**Onderbouwing** — Geen document werkt de eis uit; het document Registratie van organisaties regelt alleen het aanspreekpunt van de registratie (§4). Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) hangt een contactpersoon aan een account en koppelt hem aan een module, dienst of gebruik. Het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) kent alleen het aanspreekpunt van een organisatie, geen contactpersoon per pakket; dit is een aanvulling op de baseline. [#73](../bronduidingen/issues/73.md) bevat voorstellen en opmerkingen bij een test, niet vastgesteld (twijfel).

**Acceptatiecriteria**

- **[bron]** Een aanbod-beheerder kan meerdere contactpersonen voor zijn organisatie registreren (PvE 70, geciteerd in [#73](../bronduidingen/issues/73.md)).
- **[bron]** Een aanbod-beheerder kan een contactpersoon aan één of meer specifieke pakketten van zijn organisatie koppelen (PvE 70, geciteerd in [#73](../bronduidingen/issues/73.md)).
- **[afgeleid]** Bij een pakket ziet een gebruiker de contactpersoon die eraan is gekoppeld. Redenering: zonder dat komen gebruikersvragen niet "direct bij de juiste persoon terecht", het doel van PvE 70; wie de contactpersoon mag zien, is een open vraag.

**Conflicten**

- **Aanspreekpunt en contactpersoon.** Het document gebruikt *aanspreekpunt* voor de persoon die over de registratie kan worden benaderd (§4) en in §6 stap 7 *contactpersoon* voor dezelfde persoon; het Archi-model maakt van het aanspreekpunt een contactpersoon met `isAanspreekpunt`; PvE 70 bedoelt een contactpersoon voor vragen over een pakket. [#73](../bronduidingen/issues/73.md) r9 noemt de term "Is aanspreekpunt" onduidelijk. Geen bron legt de verhouding vast. *Voorstel:* twee rollen met elk een eigen naam: het aanspreekpunt van de registratie ([ORG-N2](#org-n2-organisatiegegevens-en-identiteit)) en de contactpersoon van een pakket (deze eis).

**Open vragen**

- **Is een contactpersoon een gebruiker met een account?** [#73](../bronduidingen/issues/73.md) r2 (leverancier) en het Archi-model gaan daarvan uit; issue #5 (PvE 3, functionaliteitgroep Aanbod, nog niet beoordeeld) laat contactpersonen gebruikers zijn. *Voorstel (open vraag):* een contactpersoon is een gebruiker van de organisatie; een algemeen adres (zoals een supportmailbox) mag ook.
- **Ook bij diensten en gebruik?** Het Archi-model koppelt een contactpersoon ook aan een dienst en aan een gebruik; PvE 70 noemt alleen pakketten.
- **Zichtbaarheid.** Wie ziet de contactpersoon van een pakket? Zie [68](#68-overzicht-van-aanbieders), Open vragen.
- **Verwijderen.** Een waarschuwing bij het verwijderen van een contactpersoon die aan een pakket is gekoppeld, "is wel fijn" ([#73](../bronduidingen/issues/73.md) r9); niet vastgesteld.

### 71 Aanvullende informatie over de organisatie

| Kenmerk | Waarde |
|---|---|
| ID | 71 |
| Omschrijving | Een aanbod-beheerder deelt aanvullende informatie over zijn organisatie: een korte beschrijving en een lange beschrijving met opmaak, en links naar ondersteunende pagina's. De organisatiepagina toont in tabbladen de applicaties, contactpersonen, diensten en koppelingen van de organisatie, zodat gebruikers een compleet beeld krijgen van de organisatie en haar aanbod. |
| Type | Functioneel — registratie en raadplegen |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#66](../bronduidingen/issues/66.md) (goedgekeurd); [Registratie van organisaties 0.1](../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4 |

**PvE (baseline)** — "Als aanbod-beheerder wil ik aanvullende informatie over mijn organisatie kunnen delen, een overzicht van de diensten, en links naar ondersteunende pagina's (zoals het support-portaal en handleidingen), zodat gebruikers een compleet beeld krijgen van onze organisatie en de kwaliteit van ons aanbod." Organisatie: Leverancier, open source community.

**Onderbouwing** — [#66](../bronduidingen/issues/66.md) r18 is een akkoord van een besluitnemer dat de werking beschrijft: een lange beschrijving met opmaak, tabbladen met gerelateerde informatie, geen KvK-nummer. Het overzicht van diensten komt uit de geregistreerde diensten, niet uit een tekstveld. Het document noemt alleen een optionele beschrijving en een logo (§4).

**Acceptatiecriteria**

- **[bron]** Een organisatie heeft een korte en een lange beschrijving; in de lange beschrijving kan de aanbieder opmaak in Markdown gebruiken ([#66](../bronduidingen/issues/66.md) r8, r18).
- **[bron]** De organisatiepagina toont in tabbladen de applicaties, contactpersonen, diensten en koppelingen van de organisatie ([#66](../bronduidingen/issues/66.md) r18).
- **[bron]** Een aanbod-beheerder kan links naar ondersteunende pagina's van zijn organisatie delen, zoals het support-portaal en handleidingen (PvE 71, geciteerd in [#66](../bronduidingen/issues/66.md)).
- Geen KvK-nummer: zie [ORG-N2](#org-n2-organisatiegegevens-en-identiteit).

**Conflicten**

- **Eén of twee beschrijvingen.** Het document (concept) noemt één optionele beschrijving, "Korte toelichting op de organisatie" (§4); [#66](../bronduidingen/issues/66.md) r18 (historisch, goedgekeurd) een korte en een lange. Geen tegenspraak: de beschrijving van het document is de korte; de lange is een aanvulling uit het issue, waarover het document zwijgt.

**Open vragen**

- **Welke opmaak.** "De basiselementen" van Markdown ([#66](../bronduidingen/issues/66.md) r8) is niet toetsbaar. *Voorstel:* koppen, vet en cursief, lijsten en links.
- **Korte beschrijving.** Maximale lengte en geen opmaak? Niet vastgesteld.
- **Links.** Een lijst links met naam en URL op de organisatiepagina? Ook per pakket?
- **Etalage.** De organisatiepagina is "nog niet echt een 'etalage'pagina voor leveranciers" ([#66](../bronduidingen/issues/66.md) r11); wat een etalage inhoudt, staat nergens.
- **Deelname aan samenwerkingen en communities** op de organisatiepagina ([#66](../bronduidingen/issues/66.md) r14, leverancier): zie [twijfelgevallen](twijfelgevallen.md).
- **Ook voor gemeenten?** Het PvE noemt Leverancier en open source community; met de deelname uit het document kan ook een gemeente aanbieder zijn. Geldt de eis voor elke organisatie met deelname als aanbieder?
