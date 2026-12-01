---
id: aanbod
type: specificaties
functiegebied: Aanbod
pve:
- '1'
- '2'
- '3'
- '4'
- '5'
- '6'
- '7'
- '8'
- '9'
- '10'
- '11'
- '12'
- 12a
- '13'
- '14'
- '15'
- '16'
- '17'
- '18'
- '19'
- '20'
- '21'
bijgewerkt: 2026-12-01
---

# Aanbod

Specificaties voor de functionaliteitgroepen *Aanbod* (eisen 1–10), *Aanbod en gebruik wensen* (11–20, met 12a) en *Aanbod wensen* (21) van het PvE. Wat de bronnen toevoegen, is voortschrijdend inzicht op deze eisen en staat bij de eis die het uitwerkt; er zijn geen nieuwe eisen. De termen staan in [Begrippen](begrippen.md); organisaties en hun deelname als aanbieder of afnemer staan in [Organisatie](organisatie.md).

## Proces

High-level swimlane (BPMN) van het proces rond het aanbod: wie welke stap uitvoert, en in welke volgorde, met de PvE-eis bij elke taak. De details staan bij de eisen. Bron van de plaat: [aanbod-proces.bpmn](platen/aanbod-proces.bpmn) (BPMN 2.0, te openen in een BPMN-editor); de SVG wordt daaruit gemaakt met `tools/bpmn_svg.py`. De taak *Ontbrekende aanbieder registreren* hoort bij [Organisatie](organisatie.md#67-een-ontbrekende-aanbieder-registreren) (67); wat er gebeurt als een aanbieder een concept-pakket niet overneemt, is nog niet uitgewerkt (zie [10](#10-ontbrekende-pakketten-opvoeren-namens-een-aanbieder)).

![Swimlane: aanbod](platen/aanbod-proces.svg)

## Bronnen

Het PvE is de baseline. Het [Archi-model Softwarecatalogus](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) is leidend voor begrippen, objecten, gegevens en waardenlijsten: modules en hun versies, licentie, cloud dienstverleningsmodel, hostinglocatie en jurisdictie, diensten met een diensttype, compliancy met een standaardversie, en *geregistreerd door* naast *is eigenaar van*. Het [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (referentie) bepaalt welke referentiecomponenten, standaarden en standaardversies er zijn, en of een standaard bij een referentiecomponent verplicht of aanbevolen is. Het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) geeft wat de catalogus minstens moet kennen. Geen uitwerkingsdocument gaat over het aanbod zelf; het [document Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (concept) regelt wat aanbieders van hun afnemers zien (§6) en wie wat mag (autorisatiematrix, §12). De issues vullen aan waar het model en de documenten zwijgen. Gegevens en waardenlijsten staan in het informatiemodel (het Archi-model), niet in de specificaties: de rij *Informatiemodel* van een eis noemt de entiteiten die zij uitvraagt, en waar de specificatie van het model afwijkt.

Lezen: de tabel van een eis begint met het PvE-nummer en de PvE-tekst (baseline), daarna de omschrijving en de entiteiten uit het informatiemodel. Elk acceptatiecriterium eindigt met de verwijzing naar de bronduiding die het citaat bevat, of met *(afgeleid: …)* en de redenering. Criteria uit een document staan letterlijk tussen aanhalingstekens, met de paragraaf. Een criterium dat uit de PvE-tekst volgt, eindigt met *(PvE <nr>)* als link naar de [bronduiding van het PvE](../bronduidingen/documenten/pve-bijlage-1-2.md). Een criterium zonder verwijzing is een besluit van de redacteur. Conflicten noemen elke bron; een *voorstel* is het oordeel van de AI en blijft een open vraag tot de redacteur beslist.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [1](#1-zoeken-en-filteren-op-standaarden) | Zoeken en filteren op standaarden | Raadplegen aanbod | Eis | gewijzigd | voorgesteld |
| [2](#2-pakketten-registreren-en-classificeren) | Pakketten registreren en classificeren | Registreren aangeboden pakketten | Eis | gewijzigd | voorgesteld |
| [3](#3-contactpersoon-per-pakket) | Contactpersoon per pakket | Registreren aangeboden pakketten | Eis | aanvullend | voorgesteld |
| [4](#4-ondersteunde-standaarden-en-testrapporten) | Ondersteunde standaarden en testrapporten | Registreren aangeboden pakketten | Eis | gewijzigd | voorgesteld |
| [5](#5-licentievorm) | Licentievorm | Registreren aangeboden pakketten | Eis | aanvullend | voorgesteld |
| [6](#6-door-afnemers-toegevoegde-pakketten-overnemen) | Door afnemers toegevoegde pakketten overnemen | Registreren aangeboden pakketten | Eis | aanvullend | voorgesteld |
| [7](#7-on-premise-of-cloud) | On-premise of cloud | Registreren aangeboden pakketten | Eis | aanvullend | voorgesteld |
| [8](#8-afnemers-van-een-pakket-registreren) | Afnemers van een pakket registreren | Registreren aangeboden pakketten | Eis | aanvullend | voorgesteld |
| [9](#9-overzicht-van-door-afnemers-geregistreerde-pakketten-en-aanbieders) | Overzicht van door afnemers geregistreerde pakketten en aanbieders | Registreren aangeboden pakketten | Eis | bestaand | baseline |
| [10](#10-ontbrekende-pakketten-opvoeren-namens-een-aanbieder) | Ontbrekende pakketten opvoeren namens een aanbieder | Registreren aangeboden pakketten | Eis | gewijzigd | voorgesteld |
| [11](#11-advies-met-ai) | Advies met AI | Advisering op basis van AI | Wens | bestaand | baseline |
| [12](#12-zoeken-en-filteren-op-diensten) | Zoeken en filteren op diensten | Dienstverleners | Wens | bestaand | baseline |
| [12a](#12a-exporteren-naar-een-spreadsheet) | Exporteren naar een spreadsheet | Exporteren | Eis | aanvullend | voorgesteld |
| [13](#13-importeren-uit-een-spreadsheet) | Importeren uit een spreadsheet | Exporteren en importeren | Wens | aanvullend | voorgesteld |
| [14](#14-hostinglocatie-en-jurisdictie) | Hostinglocatie en jurisdictie | Registreren cloud-provider | Wens | gewijzigd | voorgesteld |
| [15](#15-waar-een-gebruikt-pakket-draait) | Waar een gebruikt pakket draait | Registreren cloud-provider | Wens | bestaand | baseline |
| [16](#16-diensten-bij-een-pakket) | Diensten bij een pakket | Registreren en raadplegen diensten | Wens | aanvullend | voorgesteld |
| [17](#17-afgenomen-diensten-registreren) | Afgenomen diensten registreren | Registreren en raadplegen diensten | Wens | bestaand | baseline |
| [18](#18-dienstverleners-beoordelen) | Dienstverleners beoordelen | Registreren en raadplegen diensten | Wens | bestaand | baseline |
| [19](#19-beheren-in-een-tabel) | Beheren in een tabel | Registreren met tabel | Wens | bestaand | baseline |
| [20](#20-statistieken) | Statistieken | Tonen statistieken | Wens | aanvullend | voorgesteld |
| [21](#21-pakketten-vergelijken) | Pakketten vergelijken | Vergelijken pakketten | Wens | aanvullend | voorgesteld |

Hoe de issues van deze functionaliteitgroepen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../achtergrond/issues.md); die pagina is geen onderdeel van de specificatie.

## Aanbod

### 1 Zoeken en filteren op standaarden

| Kenmerk | Waarde |
|---|---|
| PvE 1 | "Als aanbod-raadpleger wil ik pakketten kunnen zoeken en filteren op ondersteuning van verplichte en aanbevolen standaarden, zodat ik pakketten kan selecteren die goed samenwerken met de door mij gebruikte pakketten en voorzieningen." Rol: Aanbod-raadpleger; organisatie: Gemeenten, publiek. |
| Omschrijving | Elke bezoeker (in het PvE: aanbod-raadpleger) zoekt en filtert pakketten op de standaarden die zij ondersteunen. Welke standaarden verplicht of aanbevolen zijn, komt uit de GEMMA: daar zijn standaarden aan referentiecomponenten gekoppeld, en is dezelfde standaard bij de ene referentiecomponent verplicht en bij de andere aanbevolen. Het filter werkt op wat aanbieders bij hun pakketten opgeven ([4](#4-ondersteunde-standaarden-en-testrapporten)), per standaardversie. |
| Informatiemodel | Module, Compliancy met een Standaardversie ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)); Referentiecomponent, Standaard en Standaardversie uit de GEMMA ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur); [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#3](../bronduidingen/issues/3.md) (goedgekeurd); [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §2, §12 (conflict) |

**Acceptatiecriteria**

- Een bezoeker kan pakketten zoeken en filteren op ondersteuning van verplichte en aanbevolen standaarden ([PvE 1](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Zoeken en filteren in het aanbod kan iedereen, ook zonder account ([PvE 1](../bronduidingen/documenten/pve-bijlage-1-2.md), organisatie "Gemeenten, publiek").
- De verplichte en aanbevolen standaarden komen uit de GEMMA, waar ze aan referentiecomponenten zijn gekoppeld ([#3](../bronduidingen/issues/3.md) r3).
- Verplicht of aanbevolen is een eigenschap van de koppeling tussen referentiecomponent en standaard: dezelfde standaard kan bij de ene referentiecomponent verplicht en bij de andere aanbevolen zijn ([GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud)).
- Kiest de bezoeker een referentiecomponent, dan toont de catalogus meteen de gekoppelde verplichte en aanbevolen standaarden, met per standaard of zij verplicht of aanbevolen is ([#3](../bronduidingen/issues/3.md) r3).
- Het filter werkt op de standaardversies die aanbieders als ondersteund opgaven *(afgeleid: de ondersteuning van een standaard legt de aanbieder vast als compliancy met een standaardversie, [4](#4-ondersteunde-standaarden-en-testrapporten); [#3](../bronduidingen/issues/3.md) verbindt het filter met die opgave)*.
- De bezoeker kan filteren op een standaard, waarbij elke versie meetelt, en op een standaardversie *(afgeleid: een referentiecomponent vraagt een standaard, een pakket ondersteunt een versie; [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), Inzichten)*.

**Conflicten**

- **Wie het aanbod raadpleegt.** PvE 1, 12 en 21 geven het raadplegen van het aanbod aan de aanbod-raadpleger, met organisatie "Gemeenten, publiek". Het document noemt de bezoeker, die "Heeft toegang tot de openbare informatie zonder aanvullende organisatierechten." (§2); de autorisatiematrix noemt hem "Bezoeker (was aanbod-raadpleger)", maar geeft bij *Raadplegen aanbod* "Nee" aan de bezoeker en de gebruik-raadpleger (§12). Gevolg: volgens de matrix kan alleen een beheerder het aanbod raadplegen. *Voorstel:* de matrix bijwerken naar het PvE en §2: iedereen raadpleegt het aanbod, ook zonder account ([document](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#conflicten), Conflicten 4). Geldt ook voor [12](#12-zoeken-en-filteren-op-diensten) en [21](#21-pakketten-vergelijken).

**Open vragen**

- **Combineren van filters.** Moet een pakket alle gekozen standaarden ondersteunen, of één ervan? *Voorstel ([#3](../bronduidingen/issues/3.md)):* tussen verschillende filters EN; binnen het filter op standaarden kiest de bezoeker *alle* of *een van*.
- **Samenwerken met de eigen pakketten.** PvE 1 wil pakketten vinden "die goed samenwerken met de door mij gebruikte pakketten"; geen bron zegt hoe. *Voorstel ([#3](../bronduidingen/issues/3.md)):* een ingelogde gebruiker van een afnemer kan filteren op de standaarden die de pakketten in het eigen pakketoverzicht ondersteunen.
- **Verouderde versies.** Toont de catalogus dat een pakket alleen een standaardversie met de status Einde ondersteuning of Teruggetrokken ondersteunt? *Voorstel ([GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), Inzichten):* ja, bij het pakket en in het filter.
- **Nieuwe GEMMA-release.** Wat er gebeurt met de opgaven van aanbieders als een standaard of standaardversie uit de GEMMA verdwijnt of wordt teruggetrokken, zegt geen bron. Hoort ook bij het inlezen van de GEMMA (PvE 73, Referentiearchitectuur).
- **Pakketten van een aanbieder die niet actief is.** Een inactieve aanbieder is onzichtbaar en haar aanbod blijft bewaard ([Organisatie 64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)); of haar pakketten vindbaar blijven, zegt geen bron.

### 2 Pakketten registreren en classificeren

| Kenmerk | Waarde |
|---|---|
| PvE 2 | "Als aanbod-beheerder wil ik mijn pakketten eenmalig registreren en classificeren op basis van de referentiearchitecturen van de voor mij relevante sector(en), opdat mijn pakket vindbaar is voor afnemers uit meerdere sectoren met hun eigen filteringangen" Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder van een aanbieder, van elk organisatietype, registreert elk pakket eenmalig, als module waarvan de aanbieder eigenaar is, en classificeert het door het te koppelen aan referentieconcepten uit de referentiearchitectuur van een sector: een applicatie aan referentiecomponenten, systeemsoftware aan technologiecomponenten; voor gemeenten komen die uit de GEMMA. Een pakket kan aan meerdere referentiecomponenten worden gekoppeld. Een module heeft minimaal één versie; meerdere versies, elk met een status, heeft zij alleen als de afnemer haar zelf kan hosten. De standaarden, de licentie, de hosting en de contactpersoon staan bij [3](#3-contactpersoon-per-pakket), [4](#4-ondersteunde-standaarden-en-testrapporten), [5](#5-licentievorm), [7](#7-on-premise-of-cloud) en [14](#14-hostinglocatie-en-jurisdictie). |
| Informatiemodel | Module met Moduletype en Moduleversie; Aanbieder *is eigenaar van* Module ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)); Referentieconcept uit een referentiearchitectuur bij een Sector, met Referentiecomponent (*geschikt voor* een applicatie) en Technologiecomponent (*geschikt voor* systeemsoftware) ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)). Uitzondering: het logo van een pakket staat niet in het model (zie Open vragen). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#4](../bronduidingen/issues/4.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- Een aanbod-beheerder kan de pakketten van zijn organisatie registreren en classificeren op basis van de referentiearchitecturen van de voor hem relevante sector(en) ([PvE 2](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een pakket wordt eenmalig geregistreerd en is daarna vindbaar voor afnemers uit meerdere sectoren, met hun eigen filteringangen ([PvE 2](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De aanbieder is eigenaar van het pakket; een pakket heeft een moduletype, Applicatie of Systeemsoftware ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)).
- Classificeren is het pakket koppelen aan referentiecomponenten uit het GEMMA-model, met hun unieke ID's; een pakket kan aan meerdere referentiecomponenten worden gekoppeld ([#4](../bronduidingen/issues/4.md) r5).
- Een applicatie wordt gekoppeld aan referentiecomponenten, systeemsoftware aan technologiecomponenten; elk referentieconcept komt uit een referentiearchitectuur bij een sector ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)).
- Een module heeft minimaal één versie, standaard de actuele versie ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#wijzigingen-ten-opzichte-van-het-giv-aanvullend)).
- Kan de afnemer het pakket zelf hosten, dan kan de aanbod-beheerder meerdere versies met elk een status opvoeren, eventueel naast de actuele versie; anders heeft het pakket één versie, de actuele, met de status In gebruik ([#4](../bronduidingen/issues/4.md) r10).
- De aanbod-beheerder registreert een pakket in stappen: applicatie-informatie, versie, hosting en licentie, referentiecomponenten, standaarden, koppelingen, controleren en publiceren ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud), wizard applicatie; [#38](../bronduidingen/issues/38.md) r12: wizard *Applicatie publiceren*).

**Conflicten**

Geen.

**Open vragen**

- **Meerdere sectoren.** PvE 2 en het GIV vragen classificeren op de referentiearchitecturen van meerdere sectoren, en het Archi-model is erop voorbereid; [#4](../bronduidingen/issues/4.md) r12 zette dat in 2025 "voor nu buiten scope". *Voorstel:* dat is planning van de oplevering van toen; PvE 2 houdt meerdere sectoren. Heeft de herstart dat in scope?
- **Welke referentiearchitecturen** naast de GEMMA, en hoe een aanbieder kiest welke sectoren voor hem relevant zijn, zegt geen bron.
- **Zelf hosten in termen van het model.** [#4](../bronduidingen/issues/4.md) r10 verbindt meerdere versies met "Kan de applicatie door de gemeente zelf worden gehost?"; het model legt hosting vast als cloud dienstverleningsmodel ([7](#7-on-premise-of-cloud)). *Voorstel:* de afnemer kan een pakket zelf hosten als het als On-premises/self managed of IaaS wordt geleverd.
- **Logo.** [#4](../bronduidingen/issues/4.md) r10 vraagt een logo bij een applicatie; het Archi-model kent het niet. *Voorstel:* een optioneel gegeven van een module, op te nemen in het model.

### 3 Contactpersoon per pakket

| Kenmerk | Waarde |
|---|---|
| PvE 3 | "Als aanbod-beheerder wil ik voor elk pakket een contactpersoon kunnen aanwijzen, zodat gemeenten direct in contact kunnen komen met de verantwoordelijke persoon voor dat pakket." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder wijst voor elk pakket een contactpersoon aan, zodat gemeenten direct contact kunnen opnemen met de verantwoordelijke persoon. Een contactpersoon is een gebruiker met een account, zodat hij de gegevens waarvoor hij verantwoordelijk is zelf bijwerkt. Meerdere contactpersonen per aanbieder en hun koppeling aan pakketten staan bij [Organisatie 70](organisatie.md#70-contactpersonen-per-pakket). |
| Informatiemodel | Contactpersoon bij een Account, gekoppeld aan een Module ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#organisatie-view-informatiedomein-organisatie)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#5](../bronduidingen/issues/5.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- Een aanbod-beheerder kan voor elk pakket een contactpersoon aanwijzen ([PvE 3](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een contactpersoon mag een gebruiker van de catalogus zijn, zodat hij de gegevens waarvoor hij verantwoordelijk is zelf bijwerkt; bij grotere aanbieders zijn dat vaak meerdere personen ([#5](../bronduidingen/issues/5.md) r3).
- Een contactpersoon hoort bij een account en wordt gekoppeld aan een module, een dienst of een gebruik ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#organisatie-view-informatiedomein-organisatie)).
- Meerdere contactpersonen, koppelen aan pakketten, waarschuwen bij verwijderen en wie de contactpersoon ziet: zie [Organisatie 70](organisatie.md#70-contactpersonen-per-pakket).

**Conflicten**

Geen.

**Open vragen**

- **Verplicht.** PvE 3 zegt "voor elk pakket"; geen bron zegt of een contactpersoon verplicht is. *Voorstel ([#5](../bronduidingen/issues/5.md)):* minimaal één contactpersoon per pakket, standaard de aanbod-beheerder die het pakket registreert.
- **Alleen eigen accounts.** Een besluitnemer schreef bij een test: "Een aandachtspunt voor later zou kunnen zijn dat je enkel gebruikers uit je eigen organisatie kunt selecteren." ([#5](../bronduidingen/issues/5.md) r7) *Voorstel:* de keuzelijst bevat alleen accounts van de eigen organisatie.

### 4 Ondersteunde standaarden en testrapporten

| Kenmerk | Waarde |
|---|---|
| PvE 4 | "Als aanbod-beheerder wil ik kunnen registreren welke standaarden door mijn pakket worden ondersteund en eventueel testrapporten beschikbaar stellen, zodat gebruikers deze informatie kunnen inzien en erop kunnen zoeken en filteren." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder legt per pakket vast welke standaardversies het ondersteunt, en kan per standaardversie een testrapport beschikbaar stellen. Hij kiest uit de standaarden die in de GEMMA gekoppeld zijn aan de referentiecomponenten waarop hij het pakket classificeerde ([2](#2-pakketten-registreren-en-classificeren)). Bezoekers zien de ondersteunde standaarden bij het pakket en zoeken en filteren erop ([1](#1-zoeken-en-filteren-op-standaarden)). |
| Informatiemodel | Compliancy van een Module met een Standaardversie, met Testrapport en `ondersteuningIndicatie`; Verklaring met Verklaringtype testrapport ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#6](../bronduidingen/issues/6.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) |

**Acceptatiecriteria**

- Een aanbod-beheerder kan registreren welke standaarden zijn pakket ondersteunt, en testrapporten beschikbaar stellen ([PvE 4](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De aanbod-beheerder kiest de ondersteunde standaarden uit de standaarden die in de GEMMA gekoppeld zijn aan de referentiecomponenten die hij bij het pakket koos ([#6](../bronduidingen/issues/6.md) r3).
- De keuzelijst bevat de standaarden van alle gekozen referentiecomponenten samen, en verandert mee als de keuze van referentiecomponenten verandert *(afgeleid: [#6](../bronduidingen/issues/6.md) r3 haalt de standaarden op bij het toevoegen van een referentiecomponent)*.
- De keuzelijst toont per standaard of zij bij de gekozen referentiecomponent verplicht of aanbevolen is *(afgeleid: verplicht of aanbevolen is een eigenschap van de koppeling met de referentiecomponent, [GEMMA-model](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md#inhoud))*.
- De aanbod-beheerder legt de ondersteuning vast per standaardversie, niet per standaard ([#6](../bronduidingen/issues/6.md) r13; [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik): compliancy met een standaardversie).
- Bij een ondersteunde standaardversie kan de aanbod-beheerder een testrapport toevoegen om aan te tonen dat het pakket eraan voldoet ([#6](../bronduidingen/issues/6.md) r3).
- Bezoekers zien bij een pakket de ondersteunde standaardversies en de testrapporten ([PvE 4](../bronduidingen/documenten/pve-bijlage-1-2.md)); zoeken en filteren: zie [1](#1-zoeken-en-filteren-op-standaarden).

**Conflicten**

Geen.

**Open vragen**

- **Standaarden buiten de referentiecomponenten.** Kan een aanbieder een standaard opgeven die niet aan een gekozen referentiecomponent is gekoppeld? *Voorstel ([#6](../bronduidingen/issues/6.md)):* nee; alleen standaarden uit de GEMMA-release in de catalogus.
- **Testrapport: document of link.** Het Archi-model kent een link bij compliancy en een verklaring van het type testrapport, met documenteigenschappen. Welke van de twee geldt?
- **Controle van testrapporten.** Wie een testrapport beoordeelt, en of een niet gecontroleerd rapport zichtbaar is, zegt geen bron (het GIV noemt een kenmerk `testrapportMoetGecontroleerdWorden*` zonder definitie).

### 5 Licentievorm

| Kenmerk | Waarde |
|---|---|
| PvE 5 | "Als aanbod-beheerder wil ik per pakket de licentievorm kunnen registreren, inclusief open-source licenties, zodat gebruikers de voorwaarden kennen en daarop kunnen zoeken en filteren." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder registreert per pakket de licentie: open source of gesloten, met de naam van de licentie en een verwijzing. De licenties komen uit een waardenlijst van de catalogus, niet uit de GEMMA, met minstens de vijf meest gebruikte open source licenties en de meest voorkomende bovenaan. Gebruikers zoeken en filteren op de licentie. |
| Informatiemodel | Licentie van een Module ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#7](../bronduidingen/issues/7.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- Een aanbod-beheerder kan per pakket de licentievorm registreren, ook een open source licentie ([PvE 5](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een licentie is open source of gesloten, met een licentienaam en een verwijzing ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)).
- De licenties komen niet uit de GEMMA, maar uit een waardenlijst van de catalogus ([#7](../bronduidingen/issues/7.md) r3).
- De lijst van open source licenties bevat minstens MIT License, GNU General Public License (GPL), Apache License 2.0, BSD Licentie (Berkeley Software Distribution) en European Union Public Licence (EUPL) versie 1.2 ([#7](../bronduidingen/issues/7.md) r11).
- De meest voorkomende licenties staan bovenaan de lijst ([#7](../bronduidingen/issues/7.md) r8).
- Gebruikers kunnen zoeken en filteren op de licentievorm ([PvE 5](../bronduidingen/documenten/pve-bijlage-1-2.md)): op open source of gesloten, en op een licentienaam *(afgeleid: het informatiemodel kent beide niveaus)*.

**Conflicten**

Geen.

**Open vragen**

- **Verplicht, en meer dan één licentie.** Geen bron zegt of de licentie verplicht is, en of een pakket meer licenties kan hebben (dual licensing, of een open source kern met gesloten modules). *Voorstel ([#7](../bronduidingen/issues/7.md)):* open source of gesloten verplicht; meer licentienamen toegestaan.
- **Beheer van de lijst.** Wie licenties toevoegt, en of een aanbieder een licentie buiten de lijst kan opgeven. *Voorstel ([#7](../bronduidingen/issues/7.md)):* de functioneel beheerder beheert de lijst; een aanbieder kan een andere licentie opgeven met naam en verwijzing.
- **Versies van licenties.** Alleen EUPL heeft een versie (1.2); GPL en Apache kennen er meer. Hoort de versie bij de licentienaam?

### 6 Door afnemers toegevoegde pakketten overnemen

| Kenmerk | Waarde |
|---|---|
| PvE 6 | "Als aanbod-beheerder zie ik de door gebruik-beheerders onder mijn organisatie toegevoegde pakketten, opdat ik het beheer van deze registratie kan overnemen, aanvullen en verbeteren." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder ziet de pakketten die gebruik-beheerders van afnemers onder zijn organisatie opvoerden ([10](#10-ontbrekende-pakketten-opvoeren-namens-een-aanbieder)), krijgt daarvan een signaal, bijvoorbeeld op zijn dashboard, en kan ze overnemen in zijn eigen aanbod; daarna doet de aanbieder de verdere registratie en het beheer. Wie het pakket registreerde, blijft vastgelegd, los van wie eigenaar is. |
| Informatiemodel | Module met *geregistreerd door* en *is eigenaar van* ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). Uitzondering: de concept-status ontbreekt in het model (zie [10](#10-ontbrekende-pakketten-opvoeren-namens-een-aanbieder)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#8](../bronduidingen/issues/8.md) (goedgekeurd); [#54](../bronduidingen/issues/54.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- Een aanbod-beheerder ziet de pakketten die gebruik-beheerders onder zijn organisatie hebben toegevoegd ([PvE 6](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De aanbod-beheerder krijgt een signaal, op zijn dashboard of iets dergelijks, van een pakket dat een afnemer voor zijn organisatie toevoegde, en kan het overnemen en toevoegen aan zijn lijst van applicaties ([#8](../bronduidingen/issues/8.md) r14).
- Na overname neemt de aanbieder de verdere registratie en het beheer van het pakket over ([#8](../bronduidingen/issues/8.md) r14), en kan de aanbod-beheerder de registratie aanvullen en verbeteren ([PvE 6](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Na overname heeft het pakket geen concept-status meer *(afgeleid: volgens PvE 10 heeft het pakket een concept-status tot de echte aanbieder het overneemt)*.
- Een pakket houdt vast welke organisatie het registreerde, los van de aanbieder die er eigenaar van is ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)).
- Een aanbod-beheerder heeft een overzicht van de signalen en suggesties die openstaan of zijn geaccepteerd ([#54](../bronduidingen/issues/54.md) r6); suggesties zijn de gebruiken die hij voorstelde ([8](#8-afnemers-van-een-pakket-registreren)).

**Conflicten**

Geen.

**Open vragen**

- **Weigeren.** Wat gebeurt er als de aanbieder het pakket niet herkent of niet wil overnemen (geen eigen product, dubbel)? *Voorstel ([#8](../bronduidingen/issues/8.md)):* de aanbieder weigert met een reden, en de registratie gaat naar de functioneel beheerder ([9](#9-overzicht-van-door-afnemers-geregistreerde-pakketten-en-aanbieders)).
- **Na overname.** Het gebruik van de afnemer blijft, want het is van het pakket, niet van de registratie *(afgeleid, [#8](../bronduidingen/issues/8.md))*. Mag de afnemer die het pakket registreerde het daarna nog wijzigen? *Voorstel:* nee.
- **Een aanbieder die zich later aanmeldt** (doorgeschoven uit [Organisatie](organisatie.md#67-een-ontbrekende-aanbieder-registreren)). Hoe vindt een aanbieder bij het aanmelden de registratie die een afnemer van haar maakte, en wat gebeurt er met de pakketten die afnemers voor haar opvoerden? *Voorstel:* de controle of de organisatie al bestaat ([Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)) vindt ook door afnemers geregistreerde aanbieders, op naam en website; na activering krijgt de aanbieder een signaal per pakket dat afnemers voor haar opvoerden, en neemt ze over zoals hierboven.

### 7 On-premise of cloud

| Kenmerk | Waarde |
|---|---|
| PvE 7 | "Als aanbod-beheerder  wil ik bij een applicatie kunnen aangeven of deze on-premise of in de Cloud wordt aangeboden, zodat afnemers hierop kunnen zoeken en filteren" Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder geeft bij een pakket aan hoe het wordt geleverd: On-premises/self managed, IaaS, PaaS of SaaS, één of meer tegelijk. De waarden en hun definities komen uit de GEMMA. Afnemers zoeken en filteren hierop. Waar het pakket wordt gehost, staat bij [14](#14-hostinglocatie-en-jurisdictie); welke optie een afnemer gebruikt, bij [15](#15-waar-een-gebruikt-pakket-draait). |
| Informatiemodel | Module *wordt geleverd als* Cloud dienstverleningsmodel ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — registratie |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#9](../bronduidingen/issues/9.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- Een aanbod-beheerder kan bij een applicatie aangeven of deze on-premise of in de cloud wordt aangeboden ([PvE 7](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Hij kiest uit de waarden van het cloud dienstverleningsmodel: On-premises/self managed, IaaS, PaaS en SaaS; de waarden en hun definities komen uit de GEMMA ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)).
- Een pakket kan met meerdere hostingopties tegelijk worden aangeboden; de aanbod-beheerder kan er meer dan één kiezen ([#9](../bronduidingen/issues/9.md) r11).
- "On-premise" is On-premises/self managed; "cloud" is IaaS, PaaS of SaaS *(afgeleid: de waarden van het model verdelen het PvE-onderscheid, [#9](../bronduidingen/issues/9.md), Inzichten)*.
- Bij het kiezen toont de catalogus per waarde welke lagen de aanbieder beheert en welke de afnemer, met de toelichting uit het informatiemodel *(afgeleid: de view Cloud dienstverleningsmodel van het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur) richt zich tot wie kiest: "Kies SaaS als je snel en efficiënt gebruik wilt maken van standaardoplossingen met minimale beheerlast")*.
- Afnemers kunnen zoeken en filteren op het cloud dienstverleningsmodel ([PvE 7](../bronduidingen/documenten/pve-bijlage-1-2.md)).

**Conflicten**

Geen.

**Open vragen**

- **Het filter.** Filtert de afnemer op on-premise of cloud, of op de vier waarden? *Voorstel ([#9](../bronduidingen/issues/9.md)):* beide: on-premise of cloud als hoofdfilter, met IaaS, PaaS en SaaS daaronder.

### 8 Afnemers van een pakket registreren

| Kenmerk | Waarde |
|---|---|
| PvE 8 | "Als aanbod-beheerder wil ik kunnen registreren welke organisaties mijn pakket gebruiken, zodat het pakket als concept verschijnt in hun pakketoverzicht. Dit stelt hen in staat om het gebruik te bevestigen of af te wijzen, waardoor inzichtelijk wordt hoeveel gemeenten daadwerkelijk gebruikmaken van mijn pakket." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder registreert welke afnemers zijn pakket gebruiken. Het pakket verschijnt dan als concept in hun pakketoverzicht; de afnemer bevestigt of wijst het gebruik af. Alleen bevestigd gebruik telt. Een aanbieder ziet per eigen pakket, dienst en koppeling hoeveel en welke afnemers die gebruiken, en verder niets van hun landschap. |
| Informatiemodel | Gebruik van een Module, door een Afnemer ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)). Uitzondering: in het model registreert alleen een afnemer een gebruik; een bevestigingsstatus en *geregistreerd door* bij een gebruik ontbreken (zie Open vragen). |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (inzage van aanbieders) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.1, §6.3; [#10](../bronduidingen/issues/10.md) (twijfel); [#54](../bronduidingen/issues/54.md) (goedgekeurd) |

**Acceptatiecriteria**

- Een aanbod-beheerder kan registreren welke organisaties zijn pakket gebruiken ([PvE 8](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het pakket verschijnt dan als concept in het pakketoverzicht van die organisaties ([PvE 8](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De afnemer kan het gebruik bevestigen of afwijzen ([PvE 8](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Alleen bevestigd gebruik telt mee als afnemer van het pakket *(afgeleid: PvE 8 wil zichtbaar maken hoeveel gemeenten het pakket "daadwerkelijk" gebruiken)*.
- "Een aanbieder kan zien welke gemeenten en/of samenwerking zijn/haar applicaties heeft opgevoerd in haar applicatieoverzicht" ([document §6.1](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd)).
- "Aanbieders zien het totaal aantal gemeenten en/of samenwerkingen die de applicatie hebben opgevoerd en kunnen door erop te klikken de gemeenten/samenwerkingen zien." ([document §6.3](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))
- Dit geldt voor elke module, dienst en koppeling van de aanbieder; van het verdere landschap en de koppelingen van de afnemers ziet de aanbieder niets.
- Het overzicht van de voorgestelde gebruiken die openstaan of zijn geaccepteerd: zie [6](#6-door-afnemers-toegevoegde-pakketten-overnemen).

**Conflicten**

Geen.

**Open vragen**

- **Bevestigingsstatus in het model.** Het Archi-model kent bij een gebruik alleen de levensfase (gepland, in productie, uit te faseren, uitgefaseerd), geen concept, en *geregistreerd door* niet bij een gebruik. *Voorstel ([#10](../bronduidingen/issues/10.md)):* het model aanvullen met een bevestigingsstatus van een gebruik (concept, bevestigd, afgewezen) en *geregistreerd door*.
- **Signaal aan de afnemer.** Hoe merkt de afnemer het concept op? *Voorstel ([#10](../bronduidingen/issues/10.md)):* een werkvoorraad voor de gebruik-beheerder, zoals bij [6](#6-door-afnemers-toegevoegde-pakketten-overnemen) voor de aanbod-beheerder.
- **Accepteren bij PvE 8 of PvE 38.** De leverancier las PvE 38 als het accepteren van voorgestelde gebruiken, een besluitnemer als snel toevoegen vanuit zoekresultaten ([#58](../bronduidingen/issues/58.md), twijfel). *Voorstel:* accepteren hoort bij PvE 8, PvE 38 is snel toevoegen.
- **Afwijzen en opnieuw voorstellen.** Mag een aanbieder na een afwijzing opnieuw voorstellen?
- **Bevestigen bij een samenwerking.** Een samenwerking registreert gebruik voor haar deelnemers. Wie bevestigt een voorgesteld gebruik: de samenwerking of de gemeente?

### 9 Overzicht van door afnemers geregistreerde pakketten en aanbieders

| Kenmerk | Waarde |
|---|---|
| PvE 9 | "Als functioneel beheerder wil ik een overzicht kunnen opvragen van alle door gebruik-beheerders geregistreerde pakketten en/of aanbieders, opdat ik deze kan wijzigen en eventueel samenvoegen met een andere concept-pakket of bestaand leveranciers pakket." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder heeft een overzicht van alle pakketten en aanbieders die gebruik-beheerders van afnemers registreerden ([10](#10-ontbrekende-pakketten-opvoeren-namens-een-aanbieder), [Organisatie 67](organisatie.md#67-een-ontbrekende-aanbieder-registreren)), en kan ze wijzigen en samenvoegen met een ander concept-pakket of met een bestaand pakket van de aanbieder. |
| Informatiemodel | Module en Organisatie, met *geregistreerd door* ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). Uitzondering: de concept-status ontbreekt in het model, en *geregistreerd door* staat er niet bij een organisatie ([todo](../todo.md)). |
| Type | Functioneel — beheer |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#11](../bronduidingen/issues/11.md) (twijfel) |

**Acceptatiecriteria**

- De functioneel beheerder kan een overzicht opvragen van alle door gebruik-beheerders geregistreerde pakketten en aanbieders ([PvE 9](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Hij kan die pakketten en aanbieders wijzigen ([PvE 9](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Hij kan een door een gebruik-beheerder geregistreerd pakket samenvoegen met een ander concept-pakket of met een bestaand pakket van de aanbieder ([PvE 9](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het overzicht toont de pakketten die een andere organisatie dan de eigenaar registreerde en die de eigenaar nog niet overnam *(afgeleid: "geregistreerd door" staat in het informatiemodel los van "is eigenaar van"; overnemen beëindigt de concept-status, [6](#6-door-afnemers-toegevoegde-pakketten-overnemen))*.

**Conflicten**

Geen.

**Open vragen**

- **Samenvoegen van pakketten.** Wat gaat over naar het blijvende pakket (versies, gebruik, koppelingen, diensten, compliancy), en wie wordt geïnformeerd? *Voorstel ([#11](../bronduidingen/issues/11.md)):* dezelfde werking als het samenvoegen van organisaties ([Organisatie 65](organisatie.md#65-organisaties-samenvoegen)), aangevuld met de keuze van de blijvende versies; die werking ligt als vraag bij de product owner ([todo](../todo.md)).
- **Eén zoekscherm.** Een besluitnemer achtte "mogelijk één overzicht" haalbaar: het zoekscherm voor pakketten met een filter *geregistreerd door*, met acties die van de rol afhangen ([#11](../bronduidingen/issues/11.md) r3, r10, twijfel). Mogen ook bezoekers op *geregistreerd door* filteren?

### 10 Ontbrekende pakketten opvoeren namens een aanbieder

| Kenmerk | Waarde |
|---|---|
| PvE 10 | "Als gebruik-beheerder wil ik namens een geregistreerde aanbieder pakketten kunnen opvoeren die ontbreken, opdat ik en andere gemeenten en samenwerkingen deze kunnen opnemen in ons landschap. Door gebruik-beheerders toegevoegde pakketten (en organisaties) krijgen een 'concept-status' en een vermelding wie het pakket geregistreerd heeft. Dit kan later door de echte aanbieder worden overgenomen. Dat een pakket een 'concept-status' heeft is altijd expliciet zichtbaar." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband, VNGR. |
| Omschrijving | Een gebruik-beheerder van een afnemer voert een pakket dat ontbreekt op namens de aanbieder, zodat hij en andere afnemers het in hun pakketoverzicht kunnen opnemen. Hij zoekt eerst of het pakket al bestaat. Staat de aanbieder niet in de catalogus, dan registreert hij haar eerst ([Organisatie 67](organisatie.md#67-een-ontbrekende-aanbieder-registreren)). Het pakket heeft een concept-status, die altijd zichtbaar is, en een vermelding wie het registreerde; de aanbieder neemt het later over ([6](#6-door-afnemers-toegevoegde-pakketten-overnemen)). Het doel is één registratie per pakket, zonder vervuiling en dubbelen. |
| Informatiemodel | Module met Moduleversie; Aanbieder *is eigenaar van* Module; *geregistreerd door* ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). Uitzondering: de concept-status van een pakket ontbreekt in het model (zie Open vragen). |
| Type | Functioneel — registratie; niet-functioneel — beveiliging (zichtbaarheid) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#12](../bronduidingen/issues/12.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- Een gebruik-beheerder kan namens een geregistreerde aanbieder pakketten opvoeren die ontbreken ([PvE 10](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Hij en andere gemeenten en samenwerkingen kunnen zo'n pakket opnemen in hun pakketoverzicht ([PvE 10](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een door een gebruik-beheerder opgevoerd pakket krijgt een concept-status en een vermelding wie het registreerde; dat het een concept-status heeft, is altijd expliciet zichtbaar ([PvE 10](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De gebruik-beheerder zoekt eerst het pakket; alleen als het niet wordt gevonden, kiest hij de aanbieder of voegt hij een nieuwe toe, en voert hij het pakket op namens die aanbieder ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud), wizard applicatie: "Applicatie namens leverancier publiceren"; [#12](../bronduidingen/issues/12.md) r8, r12).
- Staat de aanbieder niet in de catalogus, dan registreert de gebruik-beheerder haar eerst; zo'n aanbieder en haar pakketten zijn alleen zichtbaar voor gemeenten en samenwerkingen ([Organisatie 67](organisatie.md#67-een-ontbrekende-aanbieder-registreren)).
- De gebruik-beheerder kiest de aanbieder door te typen en te kiezen uit de bestaande organisaties, of maakt een nieuwe aan; hij vult de naam en de versie van het pakket in als vrije tekst, en kiest de referentiecomponenten en de gekoppelde standaarden ([#12](../bronduidingen/issues/12.md) r8).
- De gebruik-beheerder vult geen contactpersoon in; dat is aan de aanbieder ([#12](../bronduidingen/issues/12.md) r8).
- Bestaat de aanbieder, dan krijgt zij een signaal en kan zij het pakket direct overnemen ([#12](../bronduidingen/issues/12.md) r8; [6](#6-door-afnemers-toegevoegde-pakketten-overnemen)).
- Bestaat de aanbieder niet, dan komt het pakket beschikbaar in een overzicht en benaderen gemeenten of VNG de aanbieder om toe te treden; ook als zij niet toetreedt, kunnen andere afnemers het pakket gebruiken ([#12](../bronduidingen/issues/12.md) r8).

**Conflicten**

Geen.

**Open vragen**

- **Concept-status in het model.** Het Archi-model heeft bij een module geen registratiestatus, alleen de levensfase van een moduleversie. *Voorstel ([#12](../bronduidingen/issues/12.md)):* het model aanvullen met een registratiestatus voor module, dienst en koppeling (concept, actief), zoals de registratiestatus van een organisatie ([todo](../todo.md)).
- **Zichtbaarheid van een concept-pakket van een actieve aanbieder.** Voor een aanbieder die een afnemer registreerde, is het besloten ([Organisatie 67](organisatie.md#67-een-ontbrekende-aanbieder-registreren)); voor een pakket dat een afnemer opvoert namens een actieve aanbieder niet. *Voorstel:* dezelfde regel: zichtbaar voor gemeenten, samenwerkingen en de aanbieder zelf, met de concept-status; voor anderen pas na overname.
- **Contact met de aanbieder** (doorgeschoven uit [Organisatie](organisatie.md#67-een-ontbrekende-aanbieder-registreren)). Wie benadert de aanbieder (r8: "gemeenten en/of VNG"), en wat gebeurt er als zij niet reageert? *Voorstel ([#12](../bronduidingen/issues/12.md)):* de functioneel beheerder benadert haar; een pakket dat niet wordt overgenomen, blijft concept en wordt beheerd door de functioneel beheerder.
- **Wie wijzigt een concept.** Kan de afnemer die het pakket opvoerde het blijven wijzigen tot overname, en kunnen andere afnemers dat? *Voorstel ([#12](../bronduidingen/issues/12.md), [#11](../bronduidingen/issues/11.md) r3):* de registrerende organisatie en de functioneel beheerder.

## Aanbod en gebruik wensen

### 11 Advies met AI

| Kenmerk | Waarde |
|---|---|
| PvE 11 | "Als raadpleger wil ik middels AI inzicht krijgen in leveranciers en pakketten, zodat ik advies krijg over ondersteunde standaarden, vaak gebruikte pakketten, en andere relevante inzichten. Voorwaarde is dat er geen inzicht wordt gegeven in het specifieke gebruik van pakketten door gemeenten en samenwerkingsverbanden." Rol: Aanbod- en gebruik-raadpleger; organisatie: Leverancier, Gemeente, Samenwerkingsverband, VNGR. |
| Omschrijving | Een raadpleger krijgt met AI inzicht in aanbieders en pakketten, met advies over ondersteunde standaarden, vaak gebruikte pakketten en andere inzichten, zonder inzicht in het specifieke gebruik van pakketten door gemeenten en samenwerkingen. |
| Informatiemodel | Organisatie als Aanbieder, Module, Compliancy, Gebruik ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — raadplegen; niet-functioneel — beveiliging (afscherming van gebruik) |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#13](../bronduidingen/issues/13.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- Een raadpleger krijgt met AI inzicht in leveranciers en pakketten, met advies over ondersteunde standaarden, vaak gebruikte pakketten en andere relevante inzichten ([PvE 11](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het advies geeft geen inzicht in het specifieke gebruik van pakketten door gemeenten en samenwerkingsverbanden ([PvE 11](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het advies toont nooit meer dan de vrager in de catalogus mag zien *(afgeleid: de voorwaarde van PvE 11 beschermt gegevens van gemeenten; de inzage volgt het organisatietype, [Begrippen](begrippen.md))*.

**Conflicten**

Geen.

**Open vragen**

- **De voorwaarde en gemeenten.** Gemeenten en samenwerkingen mogen elkaars gebruik zien ([#105](../bronduidingen/issues/105.md)), en PvE 43 vraagt advies over "welke gemeente lijkt op mijn gemeente". Geldt de voorwaarde van PvE 11 ook voor hen? *Voorstel ([#13](../bronduidingen/issues/13.md)):* de voorwaarde geldt voor wat de vrager niet mag zien.

### 12 Zoeken en filteren op diensten

| Kenmerk | Waarde |
|---|---|
| PvE 12 | "Als aanbod-raadpleger wil ik kunnen zoeken en filteren op aangeboden diensten, zodat ik dienstverleners kan selecteren die passen bij mijn wensen" Rol: Aanbod-raadpleger; organisatie: Gemeenten, publiek. |
| Omschrijving | Elke bezoeker zoekt en filtert op aangeboden diensten, zodat hij dienstverleners kan kiezen die passen bij zijn wensen. Een dienst heeft een diensttype en wordt aangeboden voor een pakket of een koppeling, ook door een andere aanbieder dan die van het pakket ([16](#16-diensten-bij-een-pakket)). |
| Informatiemodel | Dienst met Diensttype, *aangeboden voor* een Module of Koppeling; Aanbieder *is eigenaar van* Dienst ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#14](../bronduidingen/issues/14.md) (twijfel); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- Een bezoeker kan zoeken en filteren op aangeboden diensten, en daaruit dienstverleners selecteren ([PvE 12](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Er is een filter op het soort dienst, met de diensttypen van het informatiemodel *(afgeleid: in het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik) heeft elke dienst een diensttype, en de aanbieder kiest het uit die lijst, [16](#16-diensten-bij-een-pakket))*.
- Wie het aanbod raadpleegt: zie [1](#1-zoeken-en-filteren-op-standaarden), Conflicten.

**Conflicten**

Geen.

**Open vragen**

- **Andere filters.** Een besluitnemer dacht dat ook "op leverancier, applicaties en referentiecomponent" gefilterd kan worden ([#14](../bronduidingen/issues/14.md) r3, twijfel). *Voorstel ([#14](../bronduidingen/issues/14.md)):* filters op aanbieder (van elk organisatietype), pakket, referentiecomponent van het pakket en koppeling.

### 12a Exporteren naar een spreadsheet

| Kenmerk | Waarde |
|---|---|
| PvE 12a | "Als aanbod- en gebruik-beheerder wil ik data vanuit de softwarecatalogus kunnen exporteren , zodat ik deze in een spreadsheet kan bewerken en/of kan gebruiken voor een andere toepassing." Rol: Aanbod- en gebruik-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder en een gebruik-beheerder exporteren de gegevens van hun eigen organisatie, over aanbod en gebruik, naar een spreadsheet, om ze te bewerken of elders te gebruiken. De export bevat per object de naam en de id, zodat hij weer is in te lezen ([13](#13-importeren-uit-een-spreadsheet)), en niets wat de gebruiker in de catalogus niet mag zien. Deze export is niet de AMEFF-export voor een ArchiMate-tool (PvE 72). |
| Informatiemodel | De objecten van aanbod en gebruik met hun relaties: Module, Moduleversie, Dienst, Koppeling, Gebruik ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — export; niet-functioneel — beveiliging (afscherming) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#15](../bronduidingen/issues/15.md) (goedgekeurd); [#16](../bronduidingen/issues/16.md) (goedgekeurd); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3, §12 |

**Acceptatiecriteria**

- Een aanbod-beheerder en een gebruik-beheerder kunnen data uit de catalogus exporteren, om die in een spreadsheet te bewerken of voor een andere toepassing te gebruiken ([PvE 12a](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De export betreft aanbod en gebruik ([#15](../bronduidingen/issues/15.md) r11).
- De autorisatiematrix geeft "Aanbod exporteren" aan de aanbod-beheerder, de gebruik-beheerder en de functioneel beheerder, en "Gebruik exporteren" aan de gebruik-beheerder en de functioneel beheerder ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- Alleen de gegevens van de eigen organisatie worden geëxporteerd: "alleen de producten van het eigen ICT landschap" ([#15](../bronduidingen/issues/15.md) r6).
- Van elk object bevat de export de naam en de id, in aparte kolommen ([#15](../bronduidingen/issues/15.md) r13).
- De export bevat geen gegevens en geen kolommen die de gebruiker in de catalogus niet mag zien ([#15](../bronduidingen/issues/15.md) r16).
- "De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten." ([document §6.3](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))
- Export en import gebruiken Excel ([#16](../bronduidingen/issues/16.md) r3).

**Conflicten**

Geen.

**Open vragen**

- **Excel of CSV.** Een besluitnemer beperkte export en import tot Excel ([#16](../bronduidingen/issues/16.md) r3, 2025); een besluitnemer spreekt later van "het exporteren van csv-bestanden voor eigen gebruik" ([#114](../bronduidingen/issues/114.md) r12, 2026). *Voorstel ([#15](../bronduidingen/issues/15.md)):* Excel voor export en import, omdat het de terugweg van [13](#13-importeren-uit-een-spreadsheet) draagt; CSV als extra exportformaat.
- **Reikwijdte.** Een gebruik-beheerder mag het pakketoverzicht van andere gemeenten en samenwerkingen raadplegen, maar exporteert alleen de eigen gegevens (r6). En een aanbieder mag de namen van de afnemers van haar eigen aanbod zien ([8](#8-afnemers-van-een-pakket-registreren)). *Voorstel ([#15](../bronduidingen/issues/15.md)):* PvE 12a gaat over de eigen gegevens; een aanbieder exporteert bij haar eigen modules, diensten en koppelingen ook de namen van de afnemers.
- **Welke kolommen.** Geen bron zegt welke gegevens per object in de export staan. *Voorstel ([#15](../bronduidingen/issues/15.md)):* de gegevens van het informatiemodel, met per relatie een kolom naam en een kolom id.
- **Selectie.** Een besluitnemer gaf bij de AMEFF-export dat een export de pakketten en koppelingen bevat die op dat moment gefilterd zijn ([#114](../bronduidingen/issues/114.md) r6). Geldt dat ook hier?

### 13 Importeren uit een spreadsheet

| Kenmerk | Waarde |
|---|---|
| PvE 13 | "Als aanbod- en gebruik-beheerder wil ik uit de Softwarecatalogus geëxporteerde- en door mij aangepaste gegevens weer kunnen importeren, zodat ik wijzigingen efficiënt kan doorvoeren." Rol: Aanbod- en gebruik-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder of gebruik-beheerder leest een geëxporteerde en bewerkte spreadsheet weer in; de id's bepalen welk object wordt bijgewerkt. |
| Informatiemodel | Als bij [12a](#12a-exporteren-naar-een-spreadsheet). |
| Type | Functioneel — import |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#16](../bronduidingen/issues/16.md) (goedgekeurd); [#15](../bronduidingen/issues/15.md) (goedgekeurd) |

**Acceptatiecriteria**

- Een aanbod- of gebruik-beheerder kan uit de catalogus geëxporteerde en door hem aangepaste gegevens weer importeren ([PvE 13](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De import leest het bestand van de export van [12a](#12a-exporteren-naar-een-spreadsheet): Excel ([#16](../bronduidingen/issues/16.md) r3), met per object de naam en de id; de id's maken het bestand "geschikt om te importeren" ([#15](../bronduidingen/issues/15.md) r13).
- De id bepaalt welk object wordt bijgewerkt; de naam is voor de lezer *(afgeleid: [#15](../bronduidingen/issues/15.md) r13 noemt de namen voor de leesbaarheid en de id's voor het importeren)*.
- Per regel gelden dezelfde rechten en controles als bij bewerken in de catalogus *(afgeleid: een import is een reeks bewerkingen)*.

**Conflicten**

Geen.

**Open vragen**

- **Werking van de import.** Wat gebeurt er met een regel zonder id, een regel die ontbreekt, een gewijzigde naam bij een ongewijzigde id, of een fout in één regel? *Voorstel ([#16](../bronduidingen/issues/16.md)):* een regel met een bekende id werkt dat object bij; een regel zonder id maakt een nieuw object; ontbrekende regels blijven ongewijzigd; de import toont vooraf wat er verandert en verwerkt niets bij een fout, met per regel de melding.
- **Gelijktijdige wijziging.** Een ander kan het object tussen export en import hebben gewijzigd. *Voorstel ([#16](../bronduidingen/issues/16.md)):* de import meldt objecten die na de export zijn gewijzigd en laat de beheerder kiezen.

### 14 Hostinglocatie en jurisdictie

| Kenmerk | Waarde |
|---|---|
| PvE 14 | "Als aanbod-beheerder wil ik bij SaaS voorzieningen kunnen aangeven bij  welke cloud-provider (Microsoft, Azure, de Gemeente,etc.) deze draait, zodat ik kan aantonen waar de data van mijn pakketten is opgeslagen en kan aantonen dat we voldoen aan de wetgeving." Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder legt bij een pakket vast waar het wordt gehost en onder welk recht, de hostinglocatie en de jurisdictie, zodat hij kan aantonen waar de data staat en dat aan de wetgeving wordt voldaan. Bij welke cloudprovider het pakket draait, vraagt de catalogus niet: jurisdictie en locatie volstaan vooralsnog. |
| Informatiemodel | Module met Hostinglocatie en Jurisdictie ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — registratie |
| Prioriteit | Wens |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [#38](../bronduidingen/issues/38.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- Een aanbod-beheerder kan bij een pakket de hostinglocatie en de jurisdictie vastleggen ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [#38](../bronduidingen/issues/38.md) r13).
- Daarmee kan hij aantonen waar de data van zijn pakketten is opgeslagen en dat aan de wetgeving wordt voldaan ([PvE 14](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De catalogus vraagt niet bij welke cloudprovider een pakket draait: "Verfijning op jurisdictie en locatie is vooralsnog voldoende" ([#38](../bronduidingen/issues/38.md) r13).

**Conflicten**

Geen.

**Open vragen**

- **Cloudprovider uitgesteld of vervallen.** Een besluitnemer: inzicht in cloudproviders is gewenst, "Geen financiën voor" ([#38](../bronduidingen/issues/38.md) r13). *Voorstel:* het geld is planning van de oplevering van toen; wens 14 is *gewijzigd* naar hostinglocatie en jurisdictie, en de cloudprovider blijft een open wens.
- **Waarden.** Het Archi-model kent voor hostinglocatie en jurisdictie EU en US; een besluitnemer noemde Nederland, EU en buiten EU ([#38](../bronduidingen/issues/38.md) r11), en telt bij PvE 42 hosting in de VS tegen Europa ([#54](../bronduidingen/issues/54.md) r6). *Voorstel ([#38](../bronduidingen/issues/38.md)):* de waardenlijsten in het model aanvullen tot Nederland, overige EU, VS en overig buiten EU.
- **Alleen bij SaaS?** PvE 14 vraagt het "bij SaaS voorzieningen"; het model legt hostinglocatie en jurisdictie bij elke module vast. *Voorstel ([#38](../bronduidingen/issues/38.md)):* bij elk pakket dat de aanbieder zelf host (IaaS, PaaS, SaaS); bij alleen On-premises/self managed niet van toepassing.

### 15 Waar een gebruikt pakket draait

| Kenmerk | Waarde |
|---|---|
| PvE 15 | "Als gebruik-beheerder wil ik kunnen registreren waar mijn pakketten draaien (on-premise, bij gecontracteerde cloud-providers), opdat er inzicht is in de cloud-transitie van gemeenten en samenwerkingen en de Ciso kan aantonen dat we voldoen aan wetgeving" Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder registreert bij zijn gebruik van een pakket waar het draait: on-premise of bij een cloudprovider, zodat er inzicht is in de cloudtransitie van gemeenten en samenwerkingen en de CISO kan aantonen dat aan de wetgeving wordt voldaan. |
| Informatiemodel | Gebruik van een Module ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)). Uitzondering: het model heeft bij een gebruik geen hostingoptie (zie Open vragen). |
| Type | Functioneel — registratie |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#37](../bronduidingen/issues/37.md) (twijfel) |

**Acceptatiecriteria**

- Een gebruik-beheerder kan registreren waar zijn pakketten draaien: on-premise of bij gecontracteerde cloudproviders ([PvE 15](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De registratie geeft inzicht in de cloudtransitie van gemeenten en samenwerkingen ([PvE 15](../bronduidingen/documenten/pve-bijlage-1-2.md)).

**Conflicten**

Geen.

**Open vragen**

- **Kiezen uit de opties van de aanbieder.** Een besluitnemer schetste: "de aanbieder geeft aan welke opties er zijn om een pakket te hosten", "de afnemer geeft aan welke optie heeft afgenomen" ([#37](../bronduidingen/issues/37.md) r3, twijfel). Het Archi-model heeft bij een gebruik geen hostingoptie. *Voorstel ([#37](../bronduidingen/issues/37.md)):* een gebruik heeft één cloud dienstverleningsmodel, te kiezen uit dat van het pakket ([7](#7-on-premise-of-cloud)); het model aanvullen.
- **Cloudprovider.** "bij gecontracteerde cloud-providers" vraagt de provider, die bij [14](#14-hostinglocatie-en-jurisdictie) is uitgesteld. Zie daar.

### 16 Diensten bij een pakket

| Kenmerk | Waarde |
|---|---|
| PvE 16 | "Als aanbod-beheerder wil ik voor een pakket, van mezelf of een andere aanbieder, kunnen vastleggen welke diensten ik bied voor dit pakket, zodat aan gebruikers per pakket een overzicht kan worden getoond van beschikbare diensten en dienstverleners" Rol: Aanbod-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder legt voor een pakket, van zijn eigen organisatie of van een andere aanbieder, vast welke diensten hij ervoor biedt, met per dienst het diensttype en een contactpersoon. Bij elk pakket ziet de gebruiker de beschikbare diensten en dienstverleners. |
| Informatiemodel | Dienst met Diensttype en Contactpersoon, *aangeboden voor* een Module of Koppeling; Aanbieder *is eigenaar van* Dienst ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — registratie en raadplegen |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#36](../bronduidingen/issues/36.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

- Een aanbod-beheerder kan voor een pakket, van zijn eigen organisatie of van een andere aanbieder, vastleggen welke diensten hij ervoor biedt ([PvE 16](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Bij een pakket toont de catalogus een overzicht van de beschikbare diensten en dienstverleners ([PvE 16](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Een dienst wordt aangeboden voor een module of een koppeling; de aanbieder van de dienst is er eigenaar van, los van de eigenaar van de module ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)).
- De aanbod-beheerder kiest het soort dienst uit een keuzelijst met de diensttypen uit het informatiemodel ([#36](../bronduidingen/issues/36.md) r3, r8).
- Een dienst heeft een contactpersoon ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)).
- Het vastleggen van een dienst is onderdeel van de wizard voor het publiceren van een dienst ([#36](../bronduidingen/issues/36.md) r9; [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud), wizard dienst).

**Conflicten**

Geen.

**Open vragen**

- **Welke diensttypen.** Een besluitnemer beperkte de keuze tot "de eerste zes" van de lijst in het informatiemodel ([#36](../bronduidingen/issues/36.md) r6, 2025); het Archi-model (2026) noemt er negen, met een witregel na de eerste zes. *Voorstel ([#36](../bronduidingen/issues/36.md)):* in het model vastleggen of een aanbieder alle negen kan kiezen, of wat de laatste drie anders maakt.
- **Gegevens van een dienst.** Het model geeft een dienst alleen een diensttype en een contactpersoon; de leverancier vroeg naar een prijsmodel ([#33](../bronduidingen/issues/33.md) r4), zonder antwoord. *Voorstel:* in het model vastleggen welke gegevens een dienst verder heeft (omschrijving, prijsmodel).
- **Beheer van de lijst.** Kan de functioneel beheerder de diensttypen aanpassen? Voor de hostingopties vond een besluitnemer aanpassen via de back-end genoeg ([#37](../bronduidingen/issues/37.md) r10).

### 17 Afgenomen diensten registreren

| Kenmerk | Waarde |
|---|---|
| PvE 17 | "Als gebruik-beheerder wil ik kunnen registreren welke diensten ik afneem voor de pakketten in mijn pakketoverzicht, zodat ik overzicht heb en kennis over dienstverlening kan delen met andere afnemers." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder registreert welke diensten zijn organisatie afneemt voor de pakketten in haar pakketoverzicht, zodat zij overzicht heeft en andere afnemers kunnen zien welke dienstverleners zij gebruikt. |
| Informatiemodel | Gebruik *van* een Dienst ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik)). |
| Type | Functioneel — registratie |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#35](../bronduidingen/issues/35.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- Een gebruik-beheerder kan registreren welke diensten hij afneemt voor de pakketten in zijn pakketoverzicht ([PvE 17](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Andere afnemers zien welke diensten hij afneemt ([PvE 17](../bronduidingen/documenten/pve-bijlage-1-2.md): "kennis over dienstverlening kan delen met andere afnemers").
- Een afgenomen dienst wordt geregistreerd als gebruik van die dienst *(afgeleid: in het [informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#gebruik) is een gebruik van een module, een dienst of een koppeling)*.

**Conflicten**

Geen.

**Open vragen**

- **Gebruik van een dienst zonder het pakket.** Het model verbindt het gebruik van een dienst niet met het gebruik van het pakket waarvoor de dienst is. *Voorstel ([#35](../bronduidingen/issues/35.md)):* een afgenomen dienst kan alleen bij een pakket in het eigen pakketoverzicht, en staat bij dat gebruik.

### 18 Dienstverleners beoordelen

| Kenmerk | Waarde |
|---|---|
| PvE 18 | "Als gebruik-beheerder wil ik mijn dienstverleners een rating of testimonial kunnen geven, zodat andere gebruikers dit kunnen meenemen bij het kiezen van een leverancier." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruik-beheerder geeft zijn dienstverleners een rating of testimonial, die andere gebruikers meewegen bij het kiezen van een leverancier. |
| Informatiemodel | Geen: het Archi-model kent geen beoordeling (zie Conflicten). Het GIV heeft een Review ([GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md)). |
| Type | Functioneel — registratie en raadplegen |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#34](../bronduidingen/issues/34.md) (niet-goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

- Een gebruik-beheerder kan zijn dienstverleners een rating of testimonial geven ([PvE 18](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Andere gebruikers zien de ratings en testimonials bij het kiezen van een leverancier ([PvE 18](../bronduidingen/documenten/pve-bijlage-1-2.md)).

**Conflicten**

- **Beoordelingen in de catalogus of extern.** PvE 18 en 46 (Wens) vragen ratings en testimonials, en het GIV (baseline) heeft een Review; het Archi-model (leidend) niet, met de aantekening "Een review (of recensie) kan extern gemodelleerd worden, waarmee we aangeven dat dit geen functionaliteit is om zelf in te voozien" ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#conflicten), Conflicten 4). Gevolg: zonder besluit is niet te bouwen wat een beoordeling is. *Voorstel:* de redacteur beslist of beoordelingen in scope zijn; zo niet, dan vervallen wens 18 en 46, met dat besluit als bron.

**Open vragen**

- **Wat een beoordeling is.** Een cijfer, sterren of tekst; wie hem ziet; of de aanbieder kan reageren; of hij anoniem is; en of alleen een afnemer die de dienst gebruikt, mag beoordelen (voorstel van de leverancier, [#34](../bronduidingen/issues/34.md) r2). Alleen als beoordelingen in scope zijn.

### 19 Beheren in een tabel

| Kenmerk | Waarde |
|---|---|
| PvE 19 | "Als aanbod- en gebruik-beheerder wil ik mijn pakketoverzicht, koppelingen, en portfolio kunnen beheren in een overzichtelijke tabel, zodat ik met minimale inspanning en goed overzicht wijzigingen kan aanbrengen." Rol: Aanbod- en gebruik-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | Een aanbod-beheerder en een gebruik-beheerder beheren hun gegevens in een overzichtelijke tabel in de catalogus: de gebruik-beheerder het pakketoverzicht en de koppelingen, de aanbod-beheerder het portfolio, het aanbod van zijn organisatie. |
| Informatiemodel | Gebruik en Koppeling van een Afnemer; Module, Dienst en Koppeling waarvan de Aanbieder eigenaar is ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — registratie |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [#33](../bronduidingen/issues/33.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- Een aanbod- en gebruik-beheerder kan zijn pakketoverzicht, koppelingen en portfolio beheren in een overzichtelijke tabel ([PvE 19](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het portfolio is het aanbod van de aanbieder: de modules, diensten en koppelingen waarvan zij eigenaar is *(afgeleid: naast "pakketoverzicht" en "koppelingen", het gebruik van een afnemer, is het portfolio de aanbodkant; [#33](../bronduidingen/issues/33.md), Inzichten)*.

**Conflicten**

Geen.

**Open vragen**

- **Wat de tabel kan.** Welke kolommen de tabel toont en welke bewerkingen erin kunnen (wijzigen in de cel, meer regels tegelijk, verwijderen), zegt geen bron.

### 20 Statistieken

| Kenmerk | Waarde |
|---|---|
| PvE 20 | "Als raadpleger wil ik statistieken zien over de inhoud van de Softwarecatalogus, opdat ik inzicht krijg in het aanbod en het gebruik van pakketten. Gebruik-raadplegers mogen gemeente-specifieke informatie zien, aanbod-raadplegers niet. Denk aan aantal bezoekers (per pakket), aantal leveranciers, aantal gemeenten/samenwerking, voortgang gemeenten (sterren), marktverdeling leveranciers, adoptie van standaarden, etc." Rol: Aanbod- en gebruik-raadpleger; organisatie: Leverancier, Gemeente, Samenwerkingsverband, VNGR. |
| Omschrijving | Raadplegers zien statistieken over het aanbod en het gebruik in de catalogus. Gebruik-raadplegers van gemeenten en samenwerkingen zien gemeente-specifieke informatie, bezoekers niet. Een aanbieder ziet statistieken over het gebruik van haar eigen aanbod, met de afnemers ([8](#8-afnemers-van-een-pakket-registreren)). Welke statistieken er komen, is nog niet gekozen. |
| Informatiemodel | Module, Dienst, Koppeling, Gebruik, Organisatie, Compliancy ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — raadplegen; niet-functioneel — beveiliging (inzage) |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#54](../bronduidingen/issues/54.md) (goedgekeurd); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#32](../bronduidingen/issues/32.md) (twijfel) |

**Acceptatiecriteria**

- Een raadpleger ziet statistieken over de inhoud van de catalogus, over het aanbod en het gebruik van pakketten ([PvE 20](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Gebruik-raadplegers zien gemeente-specifieke informatie, aanbod-raadplegers niet ([PvE 20](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De autorisatiematrix geeft de aanbod-beheerder bij "Tonen statistieken gebruik" "Ja (van eigen pakketten en dienstverlening)" ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- Een aanbieder ziet het totaal aantal afnemers per applicatie, dienst en koppeling; het totaal aantal opgevoerde diensten en koppelingen met haar applicatie; en het aantal referentiecomponenten dat zij bij haar applicaties opgaf tegenover het aantal dat gemeenten en samenwerkingen opgaven ([#54](../bronduidingen/issues/54.md) r6).
- Welke afnemers het eigen aanbod gebruiken: zie [8](#8-afnemers-van-een-pakket-registreren); open en geaccepteerde signalen en suggesties: zie [6](#6-door-afnemers-toegevoegde-pakketten-overnemen).

**Conflicten**

- **VNG-raadpleger en bezoeker.** PvE 20 noemt VNGR bij de organisaties en geeft aanbod-raadplegers statistieken zonder gemeente-specifieke informatie; de autorisatiematrix geeft bij "Tonen statistieken gebruik" "Nee" aan de VNG-raadpleger en de bezoeker (§12). *Voorstel:* de matrix bijwerken naar het PvE ([document](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#conflicten), Conflicten 4): de VNG-raadpleger ziet statistieken, een bezoeker landelijke aantallen zonder gemeente-specifieke informatie.

**Open vragen**

- **Welke statistieken.** Het PvE geeft voorbeelden; een besluitnemer somde "meerdere mogelijkheden" op, elf voor gemeenten en samenwerkingen en acht voor leveranciers ([#32](../bronduidingen/issues/32.md) r3, twijfel). *Voorstel ([#32](../bronduidingen/issues/32.md)):* de redacteur kiest; per statistiek vastleggen voor welke organisatietypen zij zichtbaar is, of zij een aantal of een lijst is, en uit welke gegevens zij volgt.
- **Sterren, bezoekers per pakket, marktverdeling.** Wat een ster is, zegt geen bron. *Voorstel ([#32](../bronduidingen/issues/32.md)):* marktverdeling als het aandeel van elke aanbieder in het aantal gebruiken per referentiecomponent, als aantal, zonder namen van afnemers.
- **Gebeurtenissen vastleggen.** Statistieken als het aantal exports, geladen views, gezochte of vergeleken pakketten en bezoekers per pakket vragen dat de catalogus die gebeurtenissen vastlegt; dat raakt logging (PvE 90) en webstatistieken (PvE 97), die zijn overgeslagen.

## Aanbod wensen

### 21 Pakketten vergelijken

| Kenmerk | Waarde |
|---|---|
| PvE 21 | "Als aanbod-raadpleger wil ik meerdere pakketten kunnen selecteren en deze in een overzichtelijke tabel naast elkaar vergelijken op basis van eigenschappen en statistieken, zodat ik eenvoudig een goed geïnformeerde keuze kan maken, vergelijkbaar met platforms zoals kieskeurig.nl." Rol: Aanbod-raadpleger; organisatie: Gemeenten, publiek. |
| Omschrijving | Een bezoeker selecteert meerdere pakketten en vergelijkt ze naast elkaar in een tabel, op eigenschappen (onder meer referentiecomponenten, standaarden, hostingopties en licentie) en op het aantal afnemers. |
| Informatiemodel | Module met haar referentiecomponenten, Compliancy, Licentie, Cloud dienstverleningsmodel, Hostinglocatie en Jurisdictie; het aantal Gebruiken ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik)). |
| Type | Functioneel — raadplegen |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [#31](../bronduidingen/issues/31.md) (goedgekeurd) |

**Acceptatiecriteria**

- Een bezoeker kan meerdere pakketten selecteren en ze in een overzichtelijke tabel naast elkaar vergelijken op eigenschappen en statistieken ([PvE 21](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De eigenschappen zijn onder meer de referentiecomponenten, de standaarden, de hostingopties en de licentietypes ([#31](../bronduidingen/issues/31.md) r3).
- De statistiek is het aantal afnemers van elk pakket ([#31](../bronduidingen/issues/31.md) r3).
- Een bezoeker ziet het aantal afnemers, niet wie het zijn *(afgeleid: PvE 20, "aanbod-raadplegers niet" gemeente-specifiek; de inzage volgt het organisatietype, [Begrippen](begrippen.md))*.
- Wie het aanbod raadpleegt: zie [1](#1-zoeken-en-filteren-op-standaarden), Conflicten.

**Conflicten**

Geen.

**Open vragen**

- **Wat wordt vergeleken.** Pakketten of aanbod? *Voorstel ([#31](../bronduidingen/issues/31.md)):* modules; de diensten bij een module ([16](#16-diensten-bij-een-pakket)) zijn een eigenschap in de vergelijking.
- **Bedrijfsobjecten.** "mogelijk" ([#31](../bronduidingen/issues/31.md) r3): niet vastgesteld.
- **Hoeveel pakketten, en hoe kiezen.** *Voorstel ([#31](../bronduidingen/issues/31.md)):* kiezen vanuit de zoekresultaten ([1](#1-zoeken-en-filteren-op-standaarden)), minstens twee en hoogstens vier.
