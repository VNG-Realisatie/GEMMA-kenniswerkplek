---
id: giv-gemeenten
type: specificaties
bijgewerkt: 2026-12-16
---

<!-- Gegenereerd uit werkwijze/informatiemodel/*.yaml met tools/informatiemodel.py render; niet met de hand bewerken. -->

# GIV-Gemeenten

Het GIV-Gemeenten is het conceptueel informatiemodel (MIM niveau 2) van hoe gemeenten de Softwarecatalogus gebruiken, in de termen van de gebruiker: de labels en teksten van de catalogus. Het legt vast wat de bronnen en de besluiten zeggen en is de bron voor de structuur. Het [Archi-model Softwarecatalogus](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) is alleen nog een bron.

De opdrachtnemer maakt het logisch model en zet het GIV-Gemeenten om naar het [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), het vastgestelde alliantiemodel ([93](#93-gebaseerd-op-het-informatiemodel)). Wat de vastlegging nodig heeft (formaat, lengte, codes, technische gegevens) staat in de [eisen aan het logisch model](eisen-aan-het-logisch-model.md); de [afbeelding op het GIV](afbeelding-op-het-giv.md) staat op een eigen pagina. Rollen als personen, handelingen, schermen, migratie en API's staan in [Begrippen](begrippen.md).

Zo lees je de pagina:

- De praatplaat toont de kern, een plaat per domein de structuur en het [overzicht van alle domeinen](#overzicht-van-alle-domeinen) de samenhang tussen de domeinen.
- Per domein heeft elke entiteit en specialisatie een kop met de definitie, de attributen en de regels; daarna volgen de relaties en de waardenlijsten, met de waarden direct onder hun lijst.
- Een definitie zonder citaat is *afgeleid*, met de redenering.
- Een relatie leest als zin in beide richtingen, met de kardinaliteit bij elk uiteinde: `1` precies één, `0..1` optioneel, `1..*` een of meer, `0..*` nul of meer, `?` nog niet beslist.
- *Open* betekent: nog niet beslist. Verplicht geldt voor de eindtoestand.

![Praatplaat van het GIV-Gemeenten](platen/praatplaat.svg)

De praatplaat toont de kern: wie aanbiedt en afneemt, wat er wordt aangeboden, afgesproken en gebruikt, en waarvoor. Weggelaten zijn attributen, kardinaliteiten, regels, de soorten organisatie en software, en de objecten die details uitwerken: softwareversie, compliancy, aansluiting, document, sector, GEMMA-domein en de soorten referentieconcept, en de relaties voor de contactpersoon. Een relatie vanaf een weggelaten soort staat bij het algemene objecttype, zoals Softwareproduct *is geschikt voor* Referentieconcept. Het volledige overzicht staat [achteraan](#overzicht-van-alle-domeinen).

## Aanbod

![Plaat van Aanbod](platen/aanbod.svg)

### Softwareproduct

*Entiteit.* Applicatie of systeemsoftware die een aanbieder als eenheid aanbiedt; kan andere softwareproducten omvatten (suite). Wat het PvE een *pakket* noemt; in lopende tekst heet het een applicatie, en een softwareproduct waar applicatie en systeemsoftware naast elkaar staan of het verschil ertoe doet. Is precies één van beide.

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Software; besluiten van de redacteur, 2026-12-03 (definitie; Product vervalt) en 2026-12-11 (naam: een ding, zodat het in tekst loopt)

Andere termen: Archi-model: Software; tot 2026-12-03 Module, naast *Product (voorziening)*. Eerder in de wiki: Software. PvE: pakket. #66, #73: applicatie

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Cloud dienstverleningsmodel | Hoe de applicatie wordt geleverd. | waardenlijst Cloud dienstverleningsmodel, 1..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *wordt geleverd als*; [#9](../../bronduidingen/issues/9.md) r11 |
| Datum niet meer leverbaar | Datum vanaf wanneer het softwareproduct niet meer leverbaar is; mag in de toekomst liggen. Verplicht bij Niet meer leverbaar. | datum, 0..1 | besluit van de product owner, 2026-12-15 ([Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren)) |
| Leverbaarheid | Of de aanbieder het softwareproduct nog aan nieuwe afnemers levert; zegt niets over de ondersteuning, die per versie geldt (Ondersteuningsstatus). | waardenlijst Leverbaarheid, 1 | besluit van de product owner, 2026-12-15 ([Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren)) |
| Licentie: Licentienaam | Naam van de licentie. Verplicht bij licentievorm open source. | waardenlijst Licentie, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 5](../eisen/aanbod.md#5-licentievorm); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Licentie: Licentietekst | Link naar de tekst van de licentie. | URL, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 5](../eisen/aanbod.md#5-licentievorm); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Licentie: Licentievorm | Open source of gesloten. | waardenlijst Licentievorm, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 5](../eisen/aanbod.md#5-licentievorm) |
| Logo | Logo van de applicatie. | document, 0..1 | [#4](../../bronduidingen/issues/4.md) r10; [Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren) |
| Omschrijving | Beschrijving in een aantal zinnen. | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Productnaam | Korte naam van het softwareproduct. | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Aanbod 10](../eisen/aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder) |
| Registratiebeheerder | Wie de registratie van de applicatie nu beheert. | waardenlijst Registratiebeheerder, 1 | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)) |
| URL productpagina | Webpagina met de beschrijving van de applicatie. | URL, 0..1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

#### Regels

| Regel | Definitie | Bron |
|---|---|---|
| R12: Een softwareproduct onder SaaS draait op minstens één hostingdienst | Bij cloud dienstverleningsmodel SaaS levert de aanbieder de applicatie als dienst: het softwareproduct *draait op* minstens één hostingdienst, met de hostinglocaties en jurisdicties waarmee de aanbieder het aanbiedt. Bij IaaS, PaaS en On-premises (self managed) installeert de afnemer het softwareproduct zelf en beheert zij het deel boven de infrastructuur of het platform, of alles; dan legt het gebruik de hostingdienst vast, als die er is (R13). De catalogus dwingt de regel af en meldt een SaaS-softwareproduct zonder hostingdienst als onvolledig zodra de wens Aanbod 14 is opgeleverd; tot dan niet, ook niet na de migratie. | besluit van de redacteur, 2026-12-12 ([Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie), [15](../eisen/aanbod.md#15-waar-een-gebruikte-applicatie-draait)) |

### Applicatie

*Specialisatie.* Softwareproduct dat functionaliteit biedt voor gebruikers of andere applicaties, bijvoorbeeld een zaaksysteem of belastingsysteem; geschikt voor referentiecomponenten, en beheert of raadpleegt bedrijfsobjecten.

Specialisatie van Softwareproduct in de keuze *soort softwareproduct* (disjunct en volledig).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Applicatie; [Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren); besluiten van de redacteur, 2026-12-03 (specialisatie) en 2026-12-10 (geen waardenlijst Softwaretype)

Andere termen: [#4](../../bronduidingen/issues/4.md) r10: applicatietype (overbodig genoemd)

### Systeemsoftware

*Specialisatie.* Softwareproduct dat een omgeving biedt waarin andere software kan draaien of gegevens kunnen worden opgeslagen, gebruikt en uitgewisseld, bijvoorbeeld een besturingssysteem, database, applicatieplatform of servicebus; geschikt voor technologiecomponenten.

Specialisatie van Softwareproduct in de keuze *soort softwareproduct* (disjunct en volledig).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Systeemsoftware; [Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren); besluiten van de redacteur, 2026-12-03 (specialisatie) en 2026-12-10 (geen waardenlijst Softwaretype)

### Softwareversie

*Entiteit.* Versie van een softwareproduct, met een ondersteuningsstatus en een datum per ondersteuningsstatus; of het softwareproduct nog geleverd wordt, staat bij het softwareproduct (Leverbaarheid). "Software heeft minimaal één versie (default de 'actuele versie')"; meer versies alleen als de afnemer de applicatie zelf kan hosten (afgeleid: [#4](../../bronduidingen/issues/4.md) r10). De omzetting van de huidige statussen staat bij de migratie.

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Softwareversie, Conflicten 5; besluit van de redacteur, 2026-12-03 (naam)

Andere termen: Archi-model tot 2026-12-03: Moduleversie. PvE: versie

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Datum per ondersteuningsstatus: Einde ondersteuning | Datum waarop de versie de ondersteuningsstatus *einde ondersteuning* kreeg of krijgt; mag in de toekomst liggen. Verplicht bij Einde ondersteuning. *Andere termen:* Eerder in de wiki: Einddatum ondersteuning | datum, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (datum per status, zoals de huidige catalogus en het GIV) |
| Datum per ondersteuningsstatus: Ondersteund | Datum waarop de versie de ondersteuningsstatus *ondersteund* kreeg of krijgt; mag in de toekomst liggen. *Andere termen:* Huidige catalogus: `start_distributie`. Archi-model: In gebruik | datum, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (datum per status, zoals de huidige catalogus en het GIV) |
| Omschrijving | Beschrijving van de versie, zoals wat erin is veranderd. *Andere termen:* Huidige catalogus: `pakketversie_beschrijving` | tekst, 0..1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren); besluit van de redacteur, 2026-12-03 (overnemen) |
| Ondersteuningsstatus | Of de aanbieder de versie ondersteunt. | waardenlijst Ondersteuningsstatus, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren) |
| Versienaam | Naam waarmee de aanbieder de versie aanduidt, zoals 2024.1 of cloud. Heeft een softwareproduct geen eigen versies, dan is er de actuele versie. *Andere termen:* Huidige catalogus: `pakketversie_naam` | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Aanbod 10](../eisen/aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder); besluit van de redacteur, 2026-12-03 (één aanduiding) |

### Dienst

*Entiteit.* "Een afgebakende prestatie van een persoon of organisatie (de dienstverlener), die voorziet in een behoefte van haar omgeving", aangeboden voor een of meer applicaties en koppelingen, of een [hostingdienst](#hostingdienst) waarop softwareproducten en gebruiken draaien (R4), met een omschrijving, een leverbaarheid, en een diensttype als het geen hostingdienst is.

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Dienst (voorzieningaanbod); besluit van de redacteur, 2026-12-02 (omschrijving, [Aanbod 16](../eisen/aanbod.md#16-diensten-bij-een-applicatie)); besluit van de redacteur, 2026-12-03 (een of meer, [Aanbod 21](../eisen/aanbod.md#21-applicaties-vergelijken)); besluit van de product owner, 2026-12-15 (geen prijsvorm)

Andere termen: #144 r4: dienstverlener (geen soort organisatie). PvE 18: leverancier. PvE 12, 16 (geciteerd in [#14](../../bronduidingen/issues/14.md), [#36](../../bronduidingen/issues/36.md)): dienstverlener als aanbieder van een dienst

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Datum niet meer leverbaar | Datum vanaf wanneer de dienst niet meer leverbaar is; mag in de toekomst liggen. Verplicht bij Niet meer leverbaar. | datum, 0..1 | besluit van de redacteur, 2026-12-16 (zoals bij een softwareproduct, [Aanbod 16](../eisen/aanbod.md#16-diensten-bij-een-applicatie)) |
| Dienstnaam | Korte naam van de dienst, zoals Azure voor een hostingdienst; zonder naam is een dienst niet te kiezen ([Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie)). | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (overgenomen uit het GIV) |
| Diensttype | Soort dienst. Precies één bij een dienst die geen hostingdienst is; die heeft er geen. | waardenlijst Diensttype, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 16](../eisen/aanbod.md#16-diensten-bij-een-applicatie) |
| Leverbaarheid | Of de aanbieder de dienst nog aan nieuwe afnemers levert. | waardenlijst Leverbaarheid, 1 | besluit van de redacteur, 2026-12-16 (zoals bij een softwareproduct, [Aanbod 16](../eisen/aanbod.md#16-diensten-bij-een-applicatie)) |
| Omschrijving | Beschrijving van de dienst in een aantal zinnen. | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Aanbod 16](../eisen/aanbod.md#16-diensten-bij-een-applicatie) |
| Registratiebeheerder | Wie de registratie van de dienst nu beheert. | waardenlijst Registratiebeheerder, 1 | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)) |

#### Regels

| Regel | Definitie | Bron |
|---|---|---|
| R4: Een dienst is aangeboden voor minstens één softwareproduct of koppeling, behalve een hostingdienst | Een dienst staat niet los in de catalogus; zij hoort bij de softwareproducten of koppelingen waarvoor zij wordt aangeboden. Dat geldt ook voor advies. Een hostingdienst *is* niet *aangeboden voor* een softwareproduct of koppeling: softwareproducten en gebruiken *draaien* op haar. Zij kan er zijn voordat er iets op haar draait, want haar aanbieder registreert haar, en wie er software op laat draaien, kiest haar daarna (R12, R13). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Dienst; besluit van de redacteur, 2026-12-03 (een of meer, [Aanbod 21](../eisen/aanbod.md#21-applicaties-vergelijken)); besluit van de redacteur, 2026-12-12 (hosting); besluit van de product owner, 2026-12-15 (advies staat niet los); uit het indikken van [Aanbod](../eisen/aanbod.md#acceptatiecriteria-aanbod-vastleggen), 2026-12-16 (een hostingdienst zonder software) |

### Hostingdienst

*Specialisatie.* Dienst die de infrastructuur of het platform levert waarop software draait, met de hostinglocaties en jurisdicties die zij beschikbaar heeft. De aanbieder van een hostingdienst is de *cloudprovider*: een rol, geen soort organisatie en geen eigen begrip; elke organisatie kan het zijn, zoals een leverancier (Azure), een gemeente of een samenwerking. Een softwareproduct *draait op* de hostingdiensten waarop de aanbieder het levert (PvE 14, R12), een gebruik op de hostingdienst waar het voor de afnemer draait (PvE 15, R13); beide kiezen daarbij uit haar locaties en jurisdicties.

Specialisatie van Dienst in de keuze *soort dienst* (disjunct).

Bron: [#38](../../bronduidingen/issues/38.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype; besluiten van de redacteur, 2026-12-02 (PvE 14 in scope, [Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie)) en 2026-12-03 (hostingdienst); besluit van de redacteur, 2026-12-12 (specialisatie, *draait op*)

Andere termen: PvE 14: cloud-provider. Tot 2026-12-12: Dienst met diensttype Hosting

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Hostinglocatie | Waar de hostingdienst kan hosten; wie een softwareproduct of gebruik op de dienst laat *draaien*, kiest hieruit. | waardenlijst Hostinglocatie, 1..* | [Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie); besluit van de redacteur, 2026-12-12 |
| Jurisdictie | Onder welk recht de hostingdienst kan hosten; wie een softwareproduct of gebruik op de dienst laat *draaien*, kiest hieruit. | waardenlijst Jurisdictie, 1..* | [Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie); besluit van de redacteur, 2026-12-12 |

### Compliancy

*Entiteit.* Opgave van de aanbieder dat een softwareproduct een standaardversie ondersteunt; ondersteunt het haar niet, dan is er geen compliancy. Een eigen objecttype en geen relatie, omdat een document erover *gaat*: het testrapport, een document met documenttype testrapport, dat een link of een bestand is; nul of meer per compliancy (besluit van de redacteur, 2026-12-12).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Compliancy; besluit van de redacteur, 2026-12-02 ([Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten)); besluit van de redacteur, 2026-12-11 (geen ondersteuningsindicatie)

Andere termen: [#6](../../bronduidingen/issues/6.md): ondersteunde standaarden. Archi-model en eerder in de wiki: met `ondersteuningIndicatie` (ja, nee); vervallen, want zonder ondersteuning is er geen compliancy

### Koppeling

*Entiteit.* Verbinding tussen twee applicaties (*heeft interne koppeling met*), of tussen een applicatie en een buitengemeentelijke voorziening (*heeft externe koppeling met*): de relatieklasse van die twee relaties, en een eigen object. Een koppeling is gedeelde kennis zonder eigenaar: een gebruik bewijst dat zij bestaat en geïmplementeerd is, en elke betrokken aanbieder kan aangeven hoe hij haar ondersteunt (*geeft ondersteuning aan*, R15). Er is één koppeling per combinatie van kanten, richting en intermediair (R10), en zij bestaat zolang zij gebruikt of aangeboden wordt (R16). Elke koppeling hoort bij precies één van de twee relaties. Links staat de applicatie die bij het registreren als eerste is gekozen, rechts wat zij ermee koppelt; de richting zegt welke kant gegevens levert. Heeft een richting, een koppelingstatus, een registratiebeheerder en een toelichting, een of twee aansluitingen die zeggen hoe elke kant gegevens uitwisselt (*heeft aansluiting*, R17), en kan via een softwareproduct lopen (*loopt via*) en bedrijfsobjecten uitwisselen (*wisselt uit*).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), Koppeling; [PvE 41](../../bronduidingen/documenten/pve-bijlage-1-2.md) (toelichting); besluit van de redacteur, 2026-12-12 (relatieklasse); besluit van de redacteur, 2026-12-12 (geen eigenaar, ondersteuningsniveau per aanbieder, [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren))

Andere termen: PvE 40: koppelingen tussen applicaties en/of buitengemeentelijke voorzieningen. Huidige export: binnen- en buitengemeentelijk

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Koppelingstatus | Of de koppeling in gebruik is, aangeboden wordt, of beide (R16). Afgeleid: uit de gebruiken die de koppeling betreffen en de ondersteuningsniveaus van de betrokken aanbieders. *Andere termen:* Archi-model en eerder in de wiki: Aanbodstatus en Datum aanbodstatus, volgens de eigenaar van de koppeling | waardenlijst Koppelingstatus, 1..* | besluit van de redacteur, 2026-12-12 (status volgt uit gebruik en ondersteuningsniveau, [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |
| Registratiebeheerder | Wie de registratie van de koppeling nu beheert. Aanbieder, afnemer of VNG, nooit derde (R3). | waardenlijst Registratiebeheerder, 1 | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)); besluit van de redacteur, 2026-12-12 (afnemer, aanbieder met een ondersteuningsniveau, VNG) |
| Richting | Richting van de gegevensuitwisseling. | waardenlijst Richting gegevensuitwisseling, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Toelichting | Vrije tekst bij de koppeling. | tekst, 0..1 | [PvE 41](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling) |

#### Regels

| Regel | Definitie | Bron |
|---|---|---|
| R3: De registratiebeheerder van een koppeling volgt uit wie haar registreerde en wie haar ondersteunt | Aanbieder: minstens één betrokken aanbieder geeft een ondersteuningsniveau anders dan Niet ondersteund (R15); die aanbieders houden de gegevens van de koppeling bij (aansluitingen, bedrijfsobjecten, toelichting), en een afnemer die haar registreerde, verliest het schrijfrecht, zoals bij het in beheer nemen van een registratie ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)). Afnemer: een afnemer registreerde de koppeling en geen betrokken aanbieder geeft zo'n ondersteuningsniveau; die afnemer houdt de bedrijfsobjecten en de toelichting bij. Aansluitingen legt alleen een betrokken aanbieder vast die zo'n ondersteuningsniveau geeft, ook als VNG registratiebeheerder is (R17); wat een afnemer zelf gebouwd heeft, houdt zij altijd bij in haar gebruik (R18). VNG: de functioneel beheerder, bij een conflict, als geen betrokken aanbieder met zo'n ondersteuningsniveau meer deelneemt, of bij een gemigreerde koppeling tot een betrokken aanbieder zo'n ondersteuningsniveau geeft ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)). Derde komt bij een koppeling niet voor. De kanten, de richting en de intermediair wijzigt niemand: zij bepalen welke koppeling het is (R10). Wie wat mag en wanneer: [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren). | besluit van de redacteur, 2026-12-12 (geen eigenaar; registratiebeheerder afnemer, aanbieder of VNG; Niet ondersteund zonder werking, [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)); besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| R10: Er is één koppeling per combinatie van kanten, richting en intermediair | Zonder uitzondering: twee koppelingen verschillen in een kant, in de richting of in de intermediair (of het ontbreken ervan). Links en rechts omwisselen en de richting omkeren geeft dezelfde koppeling: A links en B rechts met de richting van links naar rechts is dezelfde koppeling als B links en A rechts met de richting van rechts naar links. Links staat de applicatie die bij het registreren als eerste is gekozen; zij blijft op het scherm links. Twee applicaties kunnen dus meer koppelingen hebben, met een andere richting of intermediair. Afnemers die een koppeling gebruiken, registreren een gebruik dat haar *betreft*, geen eigen koppeling. Daarin wijkt Koppeling af van een gewone relatieklasse, die één per paar toestaat. | besluit van de redacteur, 2026-12-12 (geen eigenaar; richting en intermediair horen bij de identiteit, [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |
| R15: Alleen een betrokken aanbieder geeft een ondersteuningsniveau voor een koppeling, hoogstens één keer | Betrokken is de aanbieder die eigenaar is van de applicatie links, van de applicatie rechts of van de intermediair; een buitengemeentelijke voorziening heeft geen aanbieder in de catalogus. Elke betrokken aanbieder geeft hoogstens één ondersteuningsniveau, ook als hij eigenaar is van meer kanten; de aanbieders van beide kanten kunnen elk een ander niveau geven, ook allebei Niet ondersteund. Bij Werkt nu hoort een datum van bevestiging, bij een ander niveau niet. Een andere aanbieder, zoals een dienstverlener voor de koppeling, geeft geen ondersteuningsniveau: zijn dienst is dienstverlening (R4, R14). | besluit van de redacteur, 2026-12-12 (ondersteuningsniveau per betrokken aanbieder, [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |
| R16: Een koppeling bestaat zolang zij gebruikt of aangeboden wordt | Een gebruik dat de koppeling *betreft*, bewijst dat zij bestaat en geïmplementeerd is; een betrokken aanbieder kan haar ook opvoeren voordat iemand haar gebruikt. Zij bestaat zolang minstens één gebruik haar betreft of minstens één betrokken aanbieder een ondersteuningsniveau anders dan Niet ondersteund geeft. Niet ondersteund blijft zichtbaar, maar houdt de koppeling niet in stand. De koppelingstatus volgt daaruit: *in gebruik*, *aangeboden*, of beide; een koppeling heeft geen leverbaarheid of ondersteuningsstatus. Wat er gebeurt als de laatste reden vervalt: [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren). | besluit van de redacteur, 2026-12-12 (bestaan en status, Niet ondersteund zonder werking, [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |

### Aansluiting

*Entiteit.* De manier waarop een applicatie of buitengemeentelijke voorziening aan één kant van een koppeling gegevens uitwisselt: met welk protocol, volgens welke standaardversies (*ondersteunt*), en of daarbij ook gegevens buiten een standaard worden uitgewisseld (maatwerk). Zonder intermediair wisselen de twee kanten rechtstreeks uit en hebben zij één gezamenlijke aansluiting; met een intermediair heeft elke kant een eigen aansluiting op de intermediair, die tussen beide vertaalt: van de ene standaard, versie of protocol naar de andere, of van een standaard naar maatwerk (R17). Meer standaardversies betekent dat de aansluiting met elk ervan werkt, als alternatief of samen; welke een afnemer gebruikt, staat bij haar gebruik (R18). Een aansluiting is aanbod: alleen een betrokken aanbieder die de koppeling ondersteunt, legt haar vast (R3), en zijn ondersteuningsniveau geldt voor de koppeling met haar aansluitingen. Geen technisch eindpunt en niet per softwareversie.

Bron: besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling))

Andere termen: Archi-model en eerder in de wiki: Protocol en *implementeert* Standaardversie bij de koppeling zelf. Huidige export: transportprotocol en standaardversie per registratie van een afnemer

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Beschrijving maatwerk | Welke gegevens of welke werking buiten een standaard vallen. Verplicht bij Maatwerk ja. | tekst, 0..1 | besluit van de redacteur, 2026-12-13 |
| Kant | De kant van de koppeling waarvoor de aansluiting geldt: links, rechts, of beide als er geen intermediair is (R17). | waardenlijst Kant, 1 | besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Maatwerk | Of deze kant ook gegevens buiten een standaard uitwisselt, als enige vorm of als uitbreiding op een standaard. | ja/nee, 1 | [PvE 41](../../bronduidingen/documenten/pve-bijlage-1-2.md) (of er een standaard wordt gebruikt); [#54](../../bronduidingen/issues/54.md) r6 (maatwerk tegenover standaarden); besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Protocol | Protocol waarmee deze kant gegevens uitwisselt; een intermediair kan het vertalen, zoals van bestandsoverdracht naar een API. | waardenlijst Protocol, 0..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), Protocol bij de koppeling; besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |

#### Regels

| Regel | Definitie | Bron |
|---|---|---|
| R17: Een koppeling heeft één aansluiting zonder intermediair en hoogstens één per kant met een intermediair | Zonder intermediair zijn de twee kanten gelijk: hoogstens één aansluiting, met Kant *beide*. Met een intermediair heeft elke kant hoogstens één eigen aansluiting, met Kant *links* of *rechts*, en kunnen zij verschillen in protocol, standaardversies en maatwerk. Alleen een betrokken aanbieder die een ondersteuningsniveau anders dan Niet ondersteund geeft (R15), legt een aansluiting vast, ook die van een buitengemeentelijke voorziening, die geen aanbieder in de catalogus heeft; elk van die aanbieders mag een standaardversie toevoegen of verwijderen, want een versie werkt alleen als alle kanten haar ondersteunen. Zolang er geen aansluiting is, is over die kant niets bekend. Wanneer een aansluiting verplicht is en wie welk signaal krijgt: [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling). | besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |

### Relaties in Aanbod

| Relatie | Definitie | Bron |
|---|---|---|
| Beheert of raadpleegt | Applicatie (0..*) beheert of raadpleegt Bedrijfsobject (0..*). Terug: Bedrijfsobject wordt beheerd of geraadpleegd door Applicatie. De bedrijfsobjecten die een applicatie beheert of raadpleegt; de opgave van de aanbieder. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *wordt beheerd of geraadpleegd*; [Aanbod 21](../eisen/aanbod.md#21-applicaties-vergelijken); besluit van de redacteur, 2026-12-03 |
| Betreft | Compliancy (0..*) betreft Standaardversie (1). Terug: Standaardversie heeft compliancy Compliancy. De standaardversie waarover de compliancy gaat. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *ondersteunt*; [Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten) |
| Draait op | Softwareproduct (0..*) draait op Hostingdienst (0..*). Terug: Hostingdienst is hosting voor Softwareproduct. De hostingdiensten waarop de aanbieder het softwareproduct levert, per hostingdienst met de hostinglocaties en jurisdicties waarmee hij het aanbiedt; de aanbieder van het softwareproduct legt dit vast, niet de cloudprovider (R12). *Andere termen:* Tot 2026-12-12: hostingdienst *is aangeboden voor* Softwareproduct | [PvE 14](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie); besluit van de redacteur, 2026-12-12 (vervangt *is aangeboden voor* bij hosting) |
| Heeft | Softwareproduct (1) heeft Compliancy (0..*). Terug: Compliancy is van Softwareproduct. De standaardversies die het softwareproduct volgens de aanbieder ondersteunt, elk als compliancy. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *is compliant*; [Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten) |
| Heeft aansluiting | Koppeling (1) heeft aansluiting Aansluiting (0..*). Terug: Aansluiting is aansluiting van Koppeling. De aansluitingen van een koppeling: geen zolang geen betrokken aanbieder ze vastlegde, één zonder intermediair, en hoogstens één per kant met een intermediair (R17). | besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Heeft contactpersoon | Softwareproduct (0..*) heeft contactpersoon Gebruikersaccount (0..*). Terug: Gebruikersaccount is contactpersoon voor Softwareproduct. Wie vragen over het softwareproduct beantwoordt; zichtbaar zoals het softwareproduct (R19). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Contactpersoon; [PvE 70](../../bronduidingen/documenten/pve-bijlage-1-2.md) |
| Heeft contactpersoon | Dienst (0..*) heeft contactpersoon Gebruikersaccount (0..*). Terug: Gebruikersaccount is contactpersoon voor Dienst. Wie vragen over de dienst beantwoordt; zichtbaar zoals de dienst (R19). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Contactpersoon |
| Heeft externe koppeling met | Applicatie (0..*) heeft externe koppeling met Buitengemeentelijke voorziening (0..*). Terug: Buitengemeentelijke voorziening heeft externe koppeling met Applicatie. Relatieklasse: Koppeling. De externe koppeling tussen een applicatie (links) en een buitengemeentelijke voorziening (rechts); haar gegevens staan in de relatieklasse [Koppeling](#koppeling). *Andere termen:* Huidige export: buitengemeentelijk | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *externe koppeling* met Koppeling als relatieklasse; [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren); besluit van de redacteur, 2026-12-12 (relatie met relatieklasse in plaats van specialisatie) |
| Heeft interne koppeling met | Applicatie (0..*) heeft interne koppeling met Applicatie (0..*). Relatieklasse: Koppeling. De interne koppeling tussen twee applicaties, een relatie van Applicatie met zichzelf; haar gegevens staan in de relatieklasse [Koppeling](#koppeling). Links staat de applicatie die bij het registreren als eerste is gekozen, rechts de applicatie waarmee zij gekoppeld is (R10). *Andere termen:* Huidige export: binnengemeentelijk | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *interne koppeling* met Koppeling als relatieklasse; [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren); besluit van de redacteur, 2026-12-12 (relatie met relatieklasse in plaats van specialisatie) |
| Heeft versie | Softwareproduct (1) heeft versie Softwareversie (1..*). Terug: Softwareversie is versie van Softwareproduct. Een softwareproduct heeft minstens één versie; zonder eigen versies de actuele versie. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Software, Softwareversie |
| Is aangeboden voor | Dienst (0..*) is aangeboden voor Softwareproduct (0..*). Terug: Softwareproduct heeft dienst Dienst. Het softwareproduct waarvoor de dienstverlener de dienst aanbiedt (R4). Niet voor een hostingdienst: daarop *draait* het softwareproduct. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *aanbieden voor*; [Aanbod 16](../eisen/aanbod.md#16-diensten-bij-een-applicatie); besluit van de redacteur, 2026-12-12 (niet voor hosting) |
| Is aangeboden voor | Dienst (0..*) is aangeboden voor Koppeling (0..*). Terug: Koppeling heeft dienst Dienst. De koppeling waarvoor de dienst wordt aangeboden (R4). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *aanbieden voor* |
| Is geregistreerd door | Softwareproduct (0..*) is geregistreerd door Organisatie (1). Terug: Organisatie heeft geregistreerd Softwareproduct. De organisatie die het softwareproduct registreerde (de registrator); verandert alleen als die organisatie bij het samenvoegen opgaat in een andere ([Organisatie 65](../eisen/organisatie.md#65-organisaties-samenvoegen)), en staat los van wie er eigenaar van is. Wie de registrator ziet: [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten). *Andere termen:* #143: plaatsvervangend registreren | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *geregistreerd door* |
| Is geregistreerd door | Dienst (0..*) is geregistreerd door Organisatie (1). Terug: Organisatie heeft geregistreerd Dienst. De organisatie die de dienst registreerde (de registrator); verandert alleen als die organisatie bij het samenvoegen opgaat in een andere ([Organisatie 65](../eisen/organisatie.md#65-organisaties-samenvoegen)), en staat los van wie er eigenaar van is. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *geregistreerd door* |
| Is geregistreerd door | Koppeling (0..*) is geregistreerd door Organisatie (1). Terug: Organisatie heeft geregistreerd Koppeling. De organisatie die de koppeling registreerde (de registrator), een afnemer, een aanbieder of, bij een gemigreerde koppeling, VNG; verandert alleen als die organisatie bij het samenvoegen opgaat in een andere ([Organisatie 65](../eisen/organisatie.md#65-organisaties-samenvoegen)). Of zij de registratie ook beheert, zegt R3. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *geregistreerd door* |
| Is geschikt voor | Applicatie (0..*) is geschikt voor Referentiecomponent (1..*). Terug: Referentiecomponent heeft geschikte applicatie Applicatie. De opgave van de aanbieder, een of meer per applicatie, want een afnemer kiest eruit waarvoor zij de applicatie gebruikt ([Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties)); bij een applicatie met registratiebeheerder derde de opgave van die derde, tot de aanbieder de registratie in beheer neemt ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)). *Andere termen:* PvE 2: classificeren. AMEFF-export: *is geschikt voor* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur); [#4](../../bronduidingen/issues/4.md) r5; uit het indikken van [Aanbod](../eisen/aanbod.md#acceptatiecriteria-aanbod-vastleggen), 2026-12-16 (minstens één) |
| Is geschikt voor | Systeemsoftware (0..*) is geschikt voor Technologiecomponent (0..*). Terug: Technologiecomponent heeft geschikte systeemsoftware Systeemsoftware. De opgave van de aanbieder, meer per systeemsoftware; bij registratiebeheerder derde de opgave van die derde, tot de aanbieder de registratie in beheer neemt. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur) |
| Loopt via | Koppeling (0..*) loopt via Softwareproduct (0..1). Terug: Softwareproduct is intermediair van Koppeling. De intermediair van de koppeling: een softwareproduct dat geschikt is voor een referentiecomponent of technologiecomponent die de GEMMA als intermediair aanwijst, op de view *Definitie intermediaircomponenten*, zoals de Gemeentelijke servicebuscomponent, de Gegevensdistributiecomponent of een API-gateway. Hoogstens één: een keten via twee intermediairs is twee koppelingen. De intermediair hoort bij de identiteit van de koppeling (R10), en zijn aanbieder is een betrokken aanbieder (R15). *Andere termen:* Archi-model: *gerealiseerd met intermediair*; eerder in de wiki: Intermediair | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *gerealiseerd met intermediair*; view *Definitie intermediaircomponenten*; besluit van de redacteur, 2026-12-12 (hoogstens één); besluit van de redacteur, 2026-12-16 (de view wijst de intermediairs aan, [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |
| Maakt gebruik van | Dienst (0..*) maakt gebruik van Dienst (0..*). Terug: Dienst wordt gebruikt door Dienst. Een andere dienst waarvan de dienstverlener onder water gebruikmaakt om de dienst te leveren, ook van een andere aanbieder. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *maakt gebruikt van*; besluit van de redacteur, 2026-12-12 |
| Omvat | Softwareproduct (0..*) omvat Softwareproduct (0..*). Terug: Softwareproduct maakt deel uit van Softwareproduct. Een suite omvat andere softwareproducten. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *Omvat* |
| Ondersteunt | Aansluiting (0..*) ondersteunt Standaardversie (0..*). Terug: Standaardversie wordt ondersteund door Aansluiting. De standaardversies volgens welke deze kant van de koppeling gegevens kan uitwisselen; een betrokken aanbieder die de koppeling ondersteunt, voegt ze toe en verwijdert ze (R3). Een aansluiting zonder standaardversie en met maatwerk is een maatwerkkoppeling aan die kant. Welke standaardversie een afnemer gebruikt: Gebruik *implementeert* (R18). *Andere termen:* Archi-model: Standaardversie *implementeert* Koppeling; tot 2026-12-03 "Leverancier registreert". Tot 2026-12-13: Koppeling *implementeert* Standaardversie (hoogstens één), en een koppeling zonder standaardversie was maatwerk | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); besluit van de redacteur, 2026-12-02 ([Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)); besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Wisselt uit | Koppeling (0..*) wisselt uit Bedrijfsobject (0..*). Terug: Bedrijfsobject wordt uitgewisseld door Koppeling. De bedrijfsobjecten die een koppeling uitwisselt; met de richting en het protocol de gegevenskenmerken van een gegevensuitwisseling ([Gebruik 45](../eisen/gebruik.md#45-koppelingendiagram)). *Andere termen:* Archi-model: *gegevensuitwisseling van* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *gegevensuitwisseling van*; [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren); besluit van de redacteur, 2026-12-03 |

#### Attributen van Hosting van softwareproduct

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Hostinglocatie | Waar het softwareproduct bij deze hostingdienst wordt gehost. Uit de hostinglocaties van de hostingdienst. *Andere termen:* Tot 2026-12-12: Hostinglocatie van Softwareproduct | waardenlijst Hostinglocatie, 1..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie); besluit van de redacteur, 2026-12-03 (kardinaliteit); besluit van de redacteur, 2026-12-12 (bij *draait op*, uit de hostingdienst) |
| Jurisdictie | Onder welk recht het softwareproduct bij deze hostingdienst wordt gehost. Uit de jurisdicties van de hostingdienst. *Andere termen:* Tot 2026-12-12: Jurisdictie van Softwareproduct | waardenlijst Jurisdictie, 1..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie); besluit van de redacteur, 2026-12-03 (kardinaliteit); besluit van de redacteur, 2026-12-12 (bij *draait op*, uit de hostingdienst) |

### Waardenlijsten in Aanbod

| Waardenlijst en waarden | Definitie | Beheer | Bron |
|---|---|---|---|
| Cloud dienstverleningsmodel | Hoe een applicatie wordt geleverd: On-premises (self managed), IaaS, PaaS, SaaS; één of meer per applicatie. Waarden uit de GEMMA. *Andere termen:* PvE 7: on-premise of cloud. [#9](../../bronduidingen/issues/9.md) r4: hosting. [#38](../../bronduidingen/issues/38.md) r11: opties voor hosting | GEMMA | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Cloud dienstverleningsmodel; [#9](../../bronduidingen/issues/9.md) r11 (meerdere) |
| Cloud dienstverleningsmodel: On-premises (self managed) | De software draait op servers van de afnemer, die haar zelf beheert. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Cloud dienstverleningsmodel; [#9](../../bronduidingen/issues/9.md) r11 (meerdere) |
| Cloud dienstverleningsmodel: IaaS | Infrastructure as a Service: de aanbieder van de cloud levert de infrastructuur. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Cloud dienstverleningsmodel; [#9](../../bronduidingen/issues/9.md) r11 (meerdere) |
| Cloud dienstverleningsmodel: PaaS | Platform as a Service: de aanbieder van de cloud levert ook het platform. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Cloud dienstverleningsmodel; [#9](../../bronduidingen/issues/9.md) r11 (meerdere) |
| Cloud dienstverleningsmodel: SaaS | Software as a Service: de aanbieder levert en beheert de software. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Cloud dienstverleningsmodel; [#9](../../bronduidingen/issues/9.md) r11 (meerdere) |
| Diensttype | Functioneel beheer, applicatiebeheer, technisch beheer, implementatieondersteuning, opleidingen, licentiereseller, informatiebeveiliging, helpdesk en support, en advies; alle negen vormen de beginlijst. Het diensttype bepaalt de rol van de aanbieder (zie Aanbieder). Hosting is geen diensttype maar een specialisatie van Dienst, [Hostingdienst](#hostingdienst), want zij heeft eigen gegevens, relaties en regels. Een waardenlijst en geen specialisatie: de functioneel beheerder vult haar aan. *Andere termen:* [#36](../../bronduidingen/issues/36.md) r8: type ondersteuning, ondersteunende diensten (voor het label in het formulier). [#36](../../bronduidingen/issues/36.md) r6: "de eerste zes" als beginlijst | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype (leveranciersorganisatierol); besluit van de redacteur, 2026-12-02; besluit van de redacteur, 2026-12-03 (beginlijst); besluit van de redacteur, 2026-12-12 (hosting een specialisatie) |
| Diensttype: Functioneel beheer | Functioneel beheer van software voor de afnemer. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype (leveranciersorganisatierol); besluit van de redacteur, 2026-12-02; besluit van de redacteur, 2026-12-03 (beginlijst); besluit van de redacteur, 2026-12-12 (hosting een specialisatie) |
| Diensttype: Applicatiebeheer | Applicatiebeheer van software voor de afnemer. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype (leveranciersorganisatierol); besluit van de redacteur, 2026-12-02; besluit van de redacteur, 2026-12-03 (beginlijst); besluit van de redacteur, 2026-12-12 (hosting een specialisatie) |
| Diensttype: Technisch beheer | Technisch beheer van de infrastructuur onder software. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype (leveranciersorganisatierol); besluit van de redacteur, 2026-12-02; besluit van de redacteur, 2026-12-03 (beginlijst); besluit van de redacteur, 2026-12-12 (hosting een specialisatie) |
| Diensttype: Implementatieondersteuning | Ondersteuning bij de implementatie van software. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype (leveranciersorganisatierol); besluit van de redacteur, 2026-12-02; besluit van de redacteur, 2026-12-03 (beginlijst); besluit van de redacteur, 2026-12-12 (hosting een specialisatie) |
| Diensttype: Opleidingen | Opleidingen voor gebruikers of beheerders van software. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype (leveranciersorganisatierol); besluit van de redacteur, 2026-12-02; besluit van de redacteur, 2026-12-03 (beginlijst); besluit van de redacteur, 2026-12-12 (hosting een specialisatie) |
| Diensttype: Licentiereseller | Wederverkoop van licenties. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype (leveranciersorganisatierol); besluit van de redacteur, 2026-12-02; besluit van de redacteur, 2026-12-03 (beginlijst); besluit van de redacteur, 2026-12-12 (hosting een specialisatie) |
| Diensttype: Informatiebeveiliging | Diensten op het gebied van informatiebeveiliging. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype (leveranciersorganisatierol); besluit van de redacteur, 2026-12-02; besluit van de redacteur, 2026-12-03 (beginlijst); besluit van de redacteur, 2026-12-12 (hosting een specialisatie) |
| Diensttype: Helpdesk en support | Helpdesk en support voor gebruikers van software. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype (leveranciersorganisatierol); besluit van de redacteur, 2026-12-02; besluit van de redacteur, 2026-12-03 (beginlijst); besluit van de redacteur, 2026-12-12 (hosting een specialisatie) |
| Diensttype: Advies | Advies over een softwareproduct of koppeling. | | besluit van de product owner, 2026-12-15 (advies hoort altijd bij een softwareproduct of koppeling) |
| Hostinglocatie | Het land of gebied waar een applicatie wordt gehost: Nederland, ander EU-land, Verenigde Staten, ander land buiten de EU. | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik) (EU, US); [#38](../../bronduidingen/issues/38.md) r11, [#54](../../bronduidingen/issues/54.md) r6; besluit van de redacteur, 2026-12-02 ([Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie)) |
| Hostinglocatie: Nederland | De software wordt in Nederland gehost. | | besluit van de redacteur, 2026-12-02 (beginwaarden); besluit van de redacteur, 2026-12-14 (namen) |
| Hostinglocatie: Ander EU-land | De software wordt in een ander EU-land dan Nederland gehost. | | besluit van de redacteur, 2026-12-02 (beginwaarden); besluit van de redacteur, 2026-12-14 (namen) |
| Hostinglocatie: Verenigde Staten | De software wordt in de Verenigde Staten gehost. | | besluit van de redacteur, 2026-12-02 (beginwaarden); besluit van de redacteur, 2026-12-14 (namen) |
| Hostinglocatie: Ander land buiten de EU | De software wordt buiten de EU en de Verenigde Staten gehost. | | besluit van de redacteur, 2026-12-02 (beginwaarden); besluit van de redacteur, 2026-12-14 (namen) |
| Jurisdictie | Het recht waaronder de gegevens van een gehoste applicatie vallen: Nederlands recht, recht van een ander EU-land, Amerikaans recht, ander recht buiten de EU. Staat los van de hostinglocatie: een Amerikaanse aanbieder kan in de EU hosten. | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik) (EU, US); [#38](../../bronduidingen/issues/38.md) r11, [#54](../../bronduidingen/issues/54.md) r6; besluit van de redacteur, 2026-12-02 ([Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie)) |
| Jurisdictie: Nederlands recht | De gegevens vallen onder Nederlands recht. | | besluit van de redacteur, 2026-12-02 (beginwaarden); besluit van de redacteur, 2026-12-14 (namen) |
| Jurisdictie: Recht van een ander EU-land | De gegevens vallen onder het recht van een ander EU-land dan Nederland. | | besluit van de redacteur, 2026-12-02 (beginwaarden); besluit van de redacteur, 2026-12-14 (namen) |
| Jurisdictie: Amerikaans recht | De gegevens vallen onder het recht van de Verenigde Staten, bijvoorbeeld omdat de hostingaanbieder Amerikaans is. | | besluit van de redacteur, 2026-12-02 (beginwaarden); besluit van de redacteur, 2026-12-14 (namen) |
| Jurisdictie: Ander recht buiten de EU | De gegevens vallen onder het recht van een land buiten de EU en de Verenigde Staten. | | besluit van de redacteur, 2026-12-02 (beginwaarden); besluit van de redacteur, 2026-12-14 (namen) |
| Kant | Links, rechts, beide (R17). | vast | besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Kant: Links | De aansluiting van de kant links, bij een koppeling met een intermediair (R17). | | besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Kant: Rechts | De aansluiting van de kant rechts, bij een koppeling met een intermediair (R17). | | besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Kant: Beide | De enige aansluiting van een koppeling zonder intermediair (R17). | | besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Koppelingstatus | In gebruik: minstens één gebruik betreft de koppeling. Aangeboden: minstens één betrokken aanbieder geeft een ondersteuningsniveau anders dan Niet ondersteund. Een koppeling heeft een of beide (R16). | vast | besluit van de redacteur, 2026-12-12 ([Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |
| Koppelingstatus: In gebruik | Minstens één gebruik betreft de koppeling. | | besluit van de redacteur, 2026-12-12 ([Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |
| Koppelingstatus: Aangeboden | Minstens één betrokken aanbieder geeft een ondersteuningsniveau anders dan Niet ondersteund. | | besluit van de redacteur, 2026-12-12 ([Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |
| Leverbaarheid | Of een softwareproduct of dienst nog aan nieuwe afnemers wordt geleverd: leverbaar of niet meer leverbaar. Staat bij een softwareproduct los van de ondersteuning, die per versie geldt: een softwareproduct dat niet meer leverbaar is, kan nog ondersteunde versies hebben. Wat dat betekent voor bestaande afnemers: [Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren) en [16](../eisen/aanbod.md#16-diensten-bij-een-applicatie). *Andere termen:* Niet meer leverbaar, bij leveranciers: End of Sale. Archi-model en eerder in de wiki: aanbodstatus teruggetrokken, per versie | vast | besluit van de product owner, 2026-12-15; besluit van de redacteur, 2026-12-16 (ook een dienst) |
| Leverbaarheid: Leverbaar | De aanbieder levert het softwareproduct of de dienst aan nieuwe afnemers. | | besluit van de product owner, 2026-12-15 |
| Leverbaarheid: Niet meer leverbaar | De aanbieder levert het softwareproduct of de dienst niet meer aan nieuwe afnemers; het gebruik van bestaande afnemers gaat door, bij een softwareproduct met ondersteuning volgens de ondersteuningsstatus van hun versie. | | besluit van de product owner, 2026-12-15 |
| Licentie | "Een toestemming om onder voorwaarden gebruik te maken van een recht, vaak eigendom of intellectueel eigendom". De lijst noemt licentiefamilies zonder versie; open source minstens: MIT, GPL, Apache, BSD, EUPL. *Andere termen:* PvE 5: licentievorm. [#4](../../bronduidingen/issues/4.md) r10: Open Source, Closed Source | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Licentie; [#7](../../bronduidingen/issues/7.md) r11 |
| Licentie: MIT | Licentiefamilie MIT. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Licentie; [#7](../../bronduidingen/issues/7.md) r11 |
| Licentie: GPL | Licentiefamilie GNU General Public License, zonder versie. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Licentie; [#7](../../bronduidingen/issues/7.md) r11 |
| Licentie: Apache | Licentiefamilie Apache License, zonder versie. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Licentie; [#7](../../bronduidingen/issues/7.md) r11 |
| Licentie: BSD | Licentiefamilie BSD, zonder variant. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Licentie; [#7](../../bronduidingen/issues/7.md) r11 |
| Licentie: EUPL | Licentiefamilie European Union Public Licence, zonder versie. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Licentie; [#7](../../bronduidingen/issues/7.md) r11 |
| Licentievorm | Open source, gesloten. | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 5](../eisen/aanbod.md#5-licentievorm) |
| Licentievorm: Open source | De broncode is openbaar onder een open-sourcelicentie. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 5](../eisen/aanbod.md#5-licentievorm) |
| Licentievorm: Gesloten | De broncode is niet openbaar. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 5](../eisen/aanbod.md#5-licentievorm) |
| Ondersteuningsniveau | Hoe een betrokken aanbieder een koppeling ondersteunt: of hij bevestigt dat zij werkt, en of hij haar werkend houdt bij nieuwe releases van zijn software, wijzigingen in de software aan de andere kant en nieuwe versies van een standaard: Niet ondersteund, Werkt nu, Onderdeel van het product. Elk niveau zegt wat de aanbieder doet, niet wat hij belooft: een afnemer ontleent er geen rechten aan. Wie zekerheid wil, legt het niveau vast in zijn overeenkomst met de aanbieder; daarom is er geen niveau als Garantie of Toezegging. Het niveau geldt voor de koppeling met haar aansluitingen, niet per standaardversie: wie een versie niet meer ondersteunt, haalt haar uit de aansluiting (R17). Een vaste lijst; waar de catalogus de betekenis van de waarden toont: [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren). | vast | besluit van de redacteur, 2026-12-12 ([Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)); besluit van de redacteur, 2026-12-14 (niveaus vanuit de afnemer) |
| Ondersteuningsniveau: Niet ondersteund | De aanbieder kent de koppeling, maar werkt er niet aan mee en doet geen uitspraak over de werking. Een zichtbare uitspraak zonder werking: zij houdt een koppeling niet in stand, maakt haar niet aangeboden en de aanbieder geen registratiebeheerder (R3, R16). *Andere termen:* Eerder in de wiki: Afgewezen (ja/nee bij de koppeling) | | besluit van de redacteur, 2026-12-12 |
| Ondersteuningsniveau: Werkt nu | De aanbieder bevestigt dat de koppeling werkt, op de datum van bevestiging, zonder uitspraak over latere releases; hoe oud de bevestiging is, toont die datum. | | besluit van de redacteur, 2026-12-14 |
| Ondersteuningsniveau: Onderdeel van het product | De aanbieder onderhoudt de koppeling als deel van zijn product. Hij test haar bij elke release, neemt meldingen erover aan via zijn support en kondigt wijzigingen die haar raken vooraf aan. Een uitspraak over zijn werkwijze, die een afnemer kan nagaan in releasenotes en supportvoorwaarden. | | besluit van de redacteur, 2026-12-14 |
| Ondersteuningsstatus | Of de aanbieder een softwareversie ondersteunt, met een datum per status: ondersteund of einde ondersteuning. Staat los van de leverbaarheid van het softwareproduct ([Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren)). *Andere termen:* Archi-model en eerder in de wiki: Aanbodstatus, met in ontwikkeling, in gebruik (beschikbaar), einde ondersteuning en teruggetrokken | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Aanbodstatus; besluit van de product owner, 2026-12-15 (alleen ondersteuning; in ontwikkeling en teruggetrokken vervallen) |
| Ondersteuningsstatus: Ondersteund | De aanbieder onderhoudt de versie. | | besluit van de product owner, 2026-12-15 |
| Ondersteuningsstatus: Einde ondersteuning | De aanbieder onderhoudt de versie niet meer. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Aanbodstatus; besluit van de product owner, 2026-12-15 |
| Protocol | File-transfer, API, webservice, message queue, databasekoppeling; de migratie voegt de transportprotocollen van de huidige export toe die er niet in staan ([omzetting](../data-migratie/data-migratie-omzetting.md#waarden-transportprotocol)). *Andere termen:* Huidige export: transportprotocol | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); besluit van de redacteur, 2026-12-03 (message queue, databasekoppeling) |
| Protocol: File-transfer | Uitwisseling via bestanden. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); besluit van de redacteur, 2026-12-03 (message queue, databasekoppeling) |
| Protocol: API | Uitwisseling via een API. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); besluit van de redacteur, 2026-12-03 (message queue, databasekoppeling) |
| Protocol: Webservice | Uitwisseling via webservices. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); besluit van de redacteur, 2026-12-03 (message queue, databasekoppeling) |
| Protocol: Message queue | Uitwisseling via een message queue. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); besluit van de redacteur, 2026-12-03 (message queue, databasekoppeling) |
| Protocol: Databasekoppeling | Uitwisseling rechtstreeks via een database. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); besluit van de redacteur, 2026-12-03 (message queue, databasekoppeling) |
| Registratiebeheerder | Aanbieder, derde, VNG, afnemer. Aanbieder: de eigenaar van het aanbod beheert de registratie zelf; bij een koppeling, die geen eigenaar heeft, de betrokken aanbieders die haar ondersteunen (R3). Derde: een andere organisatie dan de aanbieder en VNG, die de registratie maakte en beheert, namens de aanbieder; zij nam de registratie nog niet in beheer; niet bij een koppeling. VNG: de functioneel beheerder, als de aanbieder niet meer deelneemt of de registratie weigerde; bij een koppeling ook bij een conflict of na de migratie (R3). Afnemer: alleen bij een koppeling die een afnemer registreerde en die geen aanbieder ondersteunt (R3). Welke vermelding daarbij hoort: [Begrippen](begrippen.md#aanbod); wie het aanbod dan ziet: [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten). *Andere termen:* PvE 10: concept-status; PvE 9: concept-pakket. PvE 6, 9, 10: de derde is een gebruik-beheerder. Archi-model: ontbreekt. Eerder in de wiki: Overnamestatus (niet overgenomen, overgenomen, geweigerd) | vast | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)); besluit van de redacteur, 2026-12-12 (afnemer); besluit van de redacteur, 2026-12-12 (koppeling zonder eigenaar) |
| Registratiebeheerder: Aanbieder | De eigenaar van het aanbod beheert de registratie; bij een koppeling de betrokken aanbieders die haar ondersteunen (R3). | | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)); besluit van de redacteur, 2026-12-12 (afnemer); besluit van de redacteur, 2026-12-12 (koppeling zonder eigenaar) |
| Registratiebeheerder: Derde | Een andere organisatie dan de aanbieder en VNG, die de registratie maakte en beheert, namens de aanbieder; niet bij een koppeling (R3). | | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)); besluit van de redacteur, 2026-12-12 (afnemer); besluit van de redacteur, 2026-12-12 (koppeling zonder eigenaar) |
| Registratiebeheerder: VNG | De functioneel beheerder, als de aanbieder niet meer deelneemt of de registratie weigerde; bij een koppeling ook bij een conflict of na de migratie (R3). | | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)); besluit van de redacteur, 2026-12-12 (afnemer); besluit van de redacteur, 2026-12-12 (koppeling zonder eigenaar) |
| Registratiebeheerder: Afnemer | Alleen bij een koppeling die een afnemer registreerde en die geen aanbieder ondersteunt (R3). | | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)); besluit van de redacteur, 2026-12-12 (afnemer); besluit van de redacteur, 2026-12-12 (koppeling zonder eigenaar) |
| Richting gegevensuitwisseling | Links, rechts, links en rechts. *Andere termen:* Huidige export: left_to_right, right_to_left, bidirection | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen) |
| Richting gegevensuitwisseling: Rechts | Van links naar rechts: de kant links levert gegevens aan de kant rechts. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen) |
| Richting gegevensuitwisseling: Links | Van rechts naar links: de kant rechts levert gegevens aan de kant links. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen) |
| Richting gegevensuitwisseling: Links en rechts | Beide kanten leveren gegevens aan elkaar. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen) |

## Gebruik

![Plaat van Gebruik](platen/gebruik.svg)

### Gebruik

*Entiteit.* "Feitelijke afname of inzet van een product". Een afnemer registreert het; het betreft een softwareproduct, een dienst of een koppeling (R6), met nul of meer versies van dat softwareproduct, en heeft een gebruiksstatus met datum. Een afnemer heeft één gebruik per applicatie, dienst of koppeling ([Gebruik 35](../eisen/gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht)).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Gebruik (voorzieninggebruik); besluit van de redacteur, 2026-12-03 (nul of meer versies; één gebruik per afnemer)

Andere termen: PvE: gebruikte pakketten. AMEFF-export: *is afnemer van*, afgeleid uit het gebruik

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Bevestigingsstatus | Of de afnemer een door een aanbieder voorgesteld gebruik heeft bevestigd; het telt pas mee na bevestiging. Alleen bij een gebruik dat een aanbieder voorstelde. | waardenlijst Bevestigingsstatus, 0..1 | [PvE 8](../../bronduidingen/documenten/pve-bijlage-1-2.md); besluit van de redacteur, 2026-12-02 ([Aanbod 8](../eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren), [Gebruik 38](../eisen/gebruik.md#38-voorgestelde-gebruiken-bevestigen)) |
| BIV-classificatie: Beschikbaarheid | Eigen classificatie van de beschikbaarheid door de afnemer, voor dit gebruik; startpunt is de [BIV-referentie](#referentiecomponent) van de referentiecomponenten waarvoor het gebruik wordt gebruikt. | waardenlijst BIV-niveau, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties); besluit van de redacteur, 2026-12-03 (waardenlijst) |
| BIV-classificatie: Integriteit | Eigen classificatie van de integriteit door de afnemer, voor dit gebruik; startpunt is de [BIV-referentie](#referentiecomponent) van de referentiecomponenten waarvoor het gebruik wordt gebruikt. | waardenlijst BIV-niveau, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties); besluit van de redacteur, 2026-12-03 (waardenlijst) |
| BIV-classificatie: Vertrouwelijkheid | Eigen classificatie van de vertrouwelijkheid door de afnemer, voor dit gebruik; startpunt is de [BIV-referentie](#referentiecomponent) van de referentiecomponenten waarvoor het gebruik wordt gebruikt. | waardenlijst BIV-niveau, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties); besluit van de redacteur, 2026-12-03 (waardenlijst) |
| Datum gebruiksstatus | Datum waarop de status inging of ingaat. | datum, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Eigen gebruik | Of de samenwerking die het gebruik voor haar deelnemers registreert, de applicatie, de dienst of de koppeling ook zelf gebruikt. Precies één bij een gebruik dat *is voor deelnemer*. | ja/nee, 0..1 | [#105](../../bronduidingen/issues/105.md) r5; [Gebruik 39](../eisen/gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten); besluit van de redacteur, 2026-12-03 |
| Gebruiksstatus | Status van het gebruik volgens de afnemer. | waardenlijst Gebruiksstatus, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties) |
| Hostingoptie | Hoe de afnemer het softwareproduct afneemt. Precies één bij een gebruik van een softwareproduct, uit de cloud dienstverleningsmodellen van dat softwareproduct; bij IaaS, PaaS of SaaS draait het gebruik op een hostingdienst (R13). *Andere termen:* AMEFF-export: *wordt afgenomen als* | waardenlijst Cloud dienstverleningsmodel, 0..1 | [PvE 15](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *wordt afgenomen als*; besluit van de redacteur, 2026-12-02 ([Aanbod 15](../eisen/aanbod.md#15-waar-een-gebruikte-applicatie-draait)); besluit van de redacteur, 2026-12-10 (een attribuut: een relatie wijst niet naar een waardenlijst); besluit van de redacteur, 2026-12-12 (*draait op*) |
| IBP-risicoanalyse: Maatregel | Maatregel tegen het risico. Hoort bij een risico. | tekst, 0..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| IBP-risicoanalyse: Risico | Beschrijving van een IBP-risico. Een gebruik heeft nul of meer risico's, elk met een maatregel; wie ze ziet: [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties). | tekst, 0..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Interne notitie | Vrije tekst bij het gebruik voor de eigen organisatie, en bij een gebruik van een samenwerking ook voor de gemeenten voor wie het is; wie haar ziet: [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties). *Andere termen:* Archi-model: ontbreekt | tekst, 0..1 | [#59](../../bronduidingen/issues/59.md) r3; besluit van de redacteur, 2026-12-02 ([Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties)) |
| Maatwerk | Of de afnemer met de koppeling ook gegevens buiten een standaard uitwisselt, als enige vorm of als uitbreiding op een standaard. Alleen bij een gebruik van een koppeling (R18); niet ingevuld is onbekend. | ja/nee, 0..1 | [PvE 41](../../bronduidingen/documenten/pve-bijlage-1-2.md); huidige export: type *custom* ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)); besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Protocol | Protocol waarmee de afnemer de koppeling heeft gebouwd. Alleen bij een gebruik van een koppeling (R18). | waardenlijst Protocol, 0..* | Huidige export: transportprotocol per registratie ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)); besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Toelichting | Vrije tekst waarmee de afnemer kennis over haar gebruik deelt, los van de interne notitie, en bij een koppeling los van de toelichting van de koppeling zelf; wie haar ziet: [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties). | tekst, 0..1 | besluit van de redacteur, 2026-12-16 ([Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties), [41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |

#### Regels

| Regel | Definitie | Bron |
|---|---|---|
| R6: Een gebruik betreft precies één softwareproduct, dienst of koppeling | Zonder uitzondering. Waar een gebruik van een softwareproduct draait, zegt *draait op* (R13); een dienst die de afnemer voor een applicatie of koppeling afneemt, is een eigen gebruik (R14). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Gebruik; besluit van de redacteur, 2026-12-03 (één gebruik per afnemer); besluit van de redacteur, 2026-12-12 (geen uitzondering voor de hostingdienst) |
| R7: Een gebruik is alleen voor een deelnemer van de samenwerking die het registreert | Het gebruik is van een samenwerking (*registreert*), en de gemeente is deelnemer van die samenwerking (*is deelnemer van*). | PvE 39 (geciteerd in [#57](../../bronduidingen/issues/57.md)); besluit van de redacteur, 2026-12-03 ([Gebruik 39](../eisen/gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten)) |
| R11: Een gebruik van een softwareproduct wordt gebruikt voor minstens één referentiecomponent of technologiecomponent | Bij een gebruik van een applicatie minstens één referentiecomponent, bij een gebruik van systeemsoftware minstens één technologiecomponent; een gebruik van een dienst of een koppeling *wordt* nergens *voor gebruikt*. | besluit van de redacteur, 2026-12-12 ([Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties)) |
| R13: Een gebruik draait op een hostingdienst als het softwareproduct in de cloud draait | *Draait op* alleen bij een gebruik van een softwareproduct; de afnemer kiest de hostingdienst, de hostinglocaties en de jurisdicties zoals een aanbieder dat doet bij het softwareproduct. Bij hostingoptie SaaS levert de aanbieder de applicatie als dienst: het gebruik draait op een van de hostingdiensten waarop het softwareproduct *draait* (R12), en is dat er één, dan op die, met de locaties en jurisdicties die de aanbieder daar aanbiedt. Bij IaaS of PaaS installeert de afnemer het softwareproduct zelf bij een hostingdienst die zij kiest, en beheert zij het deel erboven; bij On-premises (self managed) beheert zij alles en draait het gebruik op geen hostingdienst. Afdwingen en onvolledig melden gelden zodra de wens Aanbod 15 is opgeleverd; tot dan niet, ook niet na de migratie. | besluit van de redacteur, 2026-12-12 ([Aanbod 15](../eisen/aanbod.md#15-waar-een-gebruikte-applicatie-draait)) |
| R14: Een dienst wordt afgenomen voor een eigen gebruik van een softwareproduct of koppeling | Bij *is afgenomen voor* betreft het eerste gebruik een dienst en het tweede een softwareproduct of koppeling, en beide zijn van dezelfde afnemer. Een gebruik van een dienst *is afgenomen voor* minstens één gebruik van een softwareproduct of koppeling. | besluit van de redacteur, 2026-12-12 ([Aanbod 17](../eisen/aanbod.md#17-afgenomen-diensten-registreren)); besluit van de redacteur, 2026-12-12 (minstens één; ook voor een koppeling); besluit van de product owner, 2026-12-15 (ook bij advies) |
| R18: Een gebruik van een koppeling zegt hoe de afnemer haar heeft gebouwd | Alleen een gebruik van een koppeling *implementeert* standaardversies en heeft Protocol en Maatwerk, zonder kant: de kant volgt uit de aansluitingen van de koppeling (R17). De afnemer houdt ze zelf bij, ook als een aanbieder of VNG registratiebeheerder van de koppeling is (R3), en kiest vrij, ook een standaardversie of protocol dat geen aansluiting van de koppeling ondersteunt. Niets ingevuld is onbekend; op het scherm kiest zij dan *weet ik niet*. Hoe de catalogus wat alleen in gebruik is bij de koppeling toont: [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling). | besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |

### Relaties in Gebruik

| Relatie | Definitie | Bron |
|---|---|---|
| Betreft | Gebruik (0..*) betreft Softwareproduct (0..1). Terug: Softwareproduct heeft gebruik Gebruik. Het softwareproduct dat de afnemer gebruikt (R6). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *van* |
| Betreft | Gebruik (0..*) betreft Dienst (0..1). Terug: Dienst heeft gebruik Gebruik. De dienst die de afnemer afneemt (R6); neemt zij haar af voor een applicatie of koppeling, dan *is* het gebruik *afgenomen voor* het gebruik daarvan (R14). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *van*; [PvE 17](../../bronduidingen/documenten/pve-bijlage-1-2.md); besluit van de redacteur, 2026-12-12 (niet de hostingdienst) |
| Betreft | Gebruik (0..*) betreft Koppeling (0..1). Terug: Koppeling heeft gebruik Gebruik. De koppeling die de afnemer gebruikt (R6). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *van* |
| Betreft versie | Gebruik (0..*) betreft versie Softwareversie (0..*). Terug: Softwareversie heeft gebruik Gebruik. De versies die de afnemer gebruikt, van het softwareproduct dat het gebruik betreft; nul of meer. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Gebruik; besluit van de redacteur, 2026-12-03 (nul of meer versies) |
| Draait op | Gebruik (0..*) draait op Hostingdienst (0..1). Terug: Hostingdienst is hosting voor Gebruik. De hostingdienst waarop het gebruikte softwareproduct voor de afnemer draait, met de hostinglocaties en jurisdicties, zoals bij een softwareproduct (R13). *Andere termen:* Tot 2026-12-12: een gebruik van een softwareproduct *betreft* ook de hostingdienst | [PvE 15](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Aanbod 15](../eisen/aanbod.md#15-waar-een-gebruikte-applicatie-draait); besluit van de redacteur, 2026-12-12 (vervangt de uitzondering in R6) |
| Heeft contactpersoon | Gebruik (0..*) heeft contactpersoon Gebruikersaccount (0..*). Terug: Gebruikersaccount is contactpersoon voor Gebruik. Wie bij de afnemer vragen over het gebruik beantwoordt; zichtbaar zoals het gebruik (R19). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Contactpersoon |
| Implementeert | Gebruik (0..*) implementeert Standaardversie (0..*). Terug: Standaardversie wordt geïmplementeerd door Gebruik. De standaardversies volgens welke de afnemer de koppeling heeft gebouwd (R18); ook een versie die geen aansluiting van de koppeling ondersteunt. Zonder standaardversie en zonder Maatwerk is onbekend hoe de afnemer de koppeling gebruikt. *Andere termen:* Tot 2026-12-13: Koppeling *implementeert* Standaardversie | Huidige export: standaardversie per registratie ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)); besluit van de redacteur, 2026-12-13 (aansluiting, [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Is afgenomen voor | Gebruik (0..*) is afgenomen voor Gebruik (0..*). Terug: Gebruik heeft afgenomen dienst Gebruik. Het gebruik van een softwareproduct of koppeling waarvoor de afnemer een dienst afneemt; de afname zelf is het gebruik van de dienst, met zijn eigen status en overeenkomst (R14). | [PvE 17](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Aanbod 17](../eisen/aanbod.md#17-afgenomen-diensten-registreren); besluit van de redacteur, 2026-12-12 |
| Is geregistreerd door | Gebruik (0..*) is geregistreerd door Organisatie (1). Terug: Organisatie heeft geregistreerd Gebruik. De organisatie die het gebruik registreerde; de afnemer zelf, of een aanbieder die het voorstelde ([Aanbod 8](../eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren)). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *geregistreerd door* |
| Is voor deelnemer | Gebruik (0..*) is voor deelnemer Gemeente (0..*). Terug: Gemeente heeft gebruik via samenwerking Gebruik. Een samenwerking registreert een gebruik voor de gemeenten die deelnemer van haar zijn: een relatie van het gebruik met elke gekozen deelnemer (R7). Beëindigt een deelnemer haar deelname, dan vervalt haar relatie ([Gebruik 39](../eisen/gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten)); of de samenwerking het zelf gebruikt, zegt Eigen gebruik. *Andere termen:* Archi-model en eerder in de wiki: *registreert voor deelnemer*. [#57](../../bronduidingen/issues/57.md) r3: deelneming | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *registreert voor deelnemer*; PvE 39 (geciteerd in [#57](../../bronduidingen/issues/57.md)); besluit van de redacteur, 2026-12-03 (per deelnemer) |
| Wordt gebruikt voor | Gebruik (0..*) wordt gebruikt voor Referentieconcept (0..*). Terug: Referentieconcept heeft gebruik Gebruik. De referentieconcepten waarvoor de afnemer het softwareproduct gebruikt, minstens één bij een gebruik van een softwareproduct (R11); naast *is geschikt voor*, de opgave van de aanbieder. *Andere termen:* Archi-model: *gebruikt voor*. Huidige export en AMEFF-export: *wordt gebruikt voor* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *gebruikt voor*; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md): "bij het gebruik geeft een organisatie aan welke daarvan zij werkelijk gebruikt"; besluit van de redacteur, 2026-12-02 ([Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties)); besluit van de redacteur, 2026-12-12 (alleen bij een softwareproduct) |

#### Attributen van Hosting van gebruik

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Hostinglocatie | Waar het softwareproduct voor de afnemer bij deze hostingdienst wordt gehost. Uit die van de hostingdienst; bij hostingoptie SaaS uit die waarmee de aanbieder het softwareproduct op deze hostingdienst aanbiedt (R13). | waardenlijst Hostinglocatie, 1..* | [PvE 15](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Aanbod 15](../eisen/aanbod.md#15-waar-een-gebruikte-applicatie-draait); besluit van de redacteur, 2026-12-12 (zoals bij het softwareproduct) |
| Jurisdictie | Onder welk recht het softwareproduct voor de afnemer bij deze hostingdienst wordt gehost. Uit die van de hostingdienst; bij hostingoptie SaaS uit die waarmee de aanbieder het softwareproduct op deze hostingdienst aanbiedt (R13). | waardenlijst Jurisdictie, 1..* | [PvE 15](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Aanbod 15](../eisen/aanbod.md#15-waar-een-gebruikte-applicatie-draait); besluit van de redacteur, 2026-12-12 (zoals bij het softwareproduct) |

### Waardenlijsten in Gebruik

| Waardenlijst en waarden | Definitie | Beheer | Bron |
|---|---|---|---|
| Bevestigingsstatus | Voorgesteld, bevestigd, afgewezen. *Andere termen:* PvE 8: "als concept"; [#54](../../bronduidingen/issues/54.md) r6: suggestie. Archi-model: ontbreekt (Gebruik *geregistreerd door* Organisatie, zonder bevestigingsstatus). Een voorgesteld gebruik is een gebruik met bevestigingsstatus voorgesteld: het staat in het applicatieoverzicht van de afnemer tot die het bevestigt of afwijst, en telt pas na bevestiging mee | vast | [PvE 8](../../bronduidingen/documenten/pve-bijlage-1-2.md); besluit van de redacteur, 2026-12-02 ([Aanbod 8](../eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren), [Gebruik 38](../eisen/gebruik.md#38-voorgestelde-gebruiken-bevestigen)) |
| Bevestigingsstatus: Voorgesteld | Een aanbieder stelde het gebruik voor; het telt nog niet mee. | | [PvE 8](../../bronduidingen/documenten/pve-bijlage-1-2.md); besluit van de redacteur, 2026-12-02 ([Aanbod 8](../eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren), [Gebruik 38](../eisen/gebruik.md#38-voorgestelde-gebruiken-bevestigen)) |
| Bevestigingsstatus: Bevestigd | De afnemer bevestigde het gebruik. | | [PvE 8](../../bronduidingen/documenten/pve-bijlage-1-2.md); besluit van de redacteur, 2026-12-02 ([Aanbod 8](../eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren), [Gebruik 38](../eisen/gebruik.md#38-voorgestelde-gebruiken-bevestigen)) |
| Bevestigingsstatus: Afgewezen | De afnemer wees het voorgestelde gebruik af. | | [PvE 8](../../bronduidingen/documenten/pve-bijlage-1-2.md); besluit van de redacteur, 2026-12-02 ([Aanbod 8](../eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren), [Gebruik 38](../eisen/gebruik.md#38-voorgestelde-gebruiken-bevestigen)) |
| BIV-niveau | Niveau van beschikbaarheid, integriteit en vertrouwelijkheid in een BIV-classificatie: laag, midden, hoog. *Afgeleid:* het GIV heeft vrije tekst, en laag, midden, hoog is een gangbare indeling; de GEMMA geeft de BIV-referentie van een referentiecomponent als 1, 2 of 3; ter bevestiging aan de product owner ([todo](../../todo.md)). Dezelfde lijst voor de BIV-classificatie van een gebruik en de BIV-referentie van een referentiecomponent, zodat de referentie als startpunt dient (besluit van de redacteur, 2026-12-12). | functioneel beheerder | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 |
| BIV-niveau: Laag | Het laagste niveau van beschikbaarheid, integriteit of vertrouwelijkheid. | | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 |
| BIV-niveau: Midden | Het middelste niveau. | | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 |
| BIV-niveau: Hoog | Het hoogste niveau. | | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 |
| Gebruiksstatus | Status van een gebruik volgens de afnemer, met de datum waarop zij inging: gepland, in productie, uit te faseren, uitgefaseerd. *Andere termen:* Archi-model tot 2026-12-03: Status en datum gebruik | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Gebruiksstatus; besluit van de redacteur, 2026-12-02 (naam) |
| Gebruiksstatus: Gepland | De afnemer is van plan het te gaan gebruiken. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Gebruiksstatus; besluit van de redacteur, 2026-12-02 (naam) |
| Gebruiksstatus: In productie | De afnemer gebruikt het. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Gebruiksstatus; besluit van de redacteur, 2026-12-02 (naam) |
| Gebruiksstatus: Uit te faseren | De afnemer gebruikt het nog, maar bouwt het af. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Gebruiksstatus; besluit van de redacteur, 2026-12-02 (naam) |
| Gebruiksstatus: Uitgefaseerd | De afnemer gebruikt het niet meer. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Gebruiksstatus; besluit van de redacteur, 2026-12-02 (naam) |

## Organisatie

Twee indelingen van een organisatie zijn de sleutel (besluiten van de redacteur, 2026-12-01, 2026-12-02 en 2026-12-10): de **soort organisatie** (gemeente, leverancier, samenwerking, community, koepelorganisatie) zegt wat een organisatie is, en bepaalt welke gegevens zij mag inzien ([Toegangsbeveiliging](#toegangsbeveiliging)); de **deelname** (aanbieder, afnemer) zegt welke functie zij in de catalogus vervult. Het PvE haalt soort, deelname en gebruikersrol door elkaar: het noemt de persoon naar zijn gebruikersrol (aanbod-beheerder) en de organisatie naar haar soort (Leverancier). Zo is een *aanbod-beheerder* een persoon met een gebruikersrol bij een *aanbieder*, en is niet elke aanbieder een *leverancier*.

![Plaat van Organisatie](platen/organisatie.svg)

### Organisatie

*Entiteit.* "Rechtspersoon die diensten of applicaties aanbiedt of gebruikt. Uitzondering is de community, dit hoeft geen rechtspersoon". Is van precies één soort, en aanbieder, afnemer of beide (R2).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Organisatie; [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Contactgegevens: Algemeen e-mailadres | Algemeen contactadres; vervangt de contactpersoon van de organisatie niet, en ook niet de contactpersoon van een softwareproduct, een dienst of een gebruik. *Andere termen:* Archi-model: Contactgegevens organisatie | e-mailadres, 1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie) |
| Contactgegevens: Telefoonnummer | Algemeen telefoonnummer. *Andere termen:* Document Registratie: geen telefoonnummer | telefoonnummer, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie); besluit van de product owner, 2026-12-08 (kardinaliteit) |
| Contactgegevens: Website | Website van de organisatie. | URL, 1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie) |
| Korte beschrijving | Beschrijving van de organisatie in een paar zinnen, voor overzichten en zoekresultaten. *Andere termen:* Document Registratie: Beschrijving | tekst, 0..1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie) |
| Lange beschrijving | Uitgebreide beschrijving van de organisatie. | tekst, 0..1 | [#66](../../bronduidingen/issues/66.md) r8, r18; [Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie) |
| Logo | Logo van de organisatie. | document, 0..1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [Organisatie 68](../eisen/organisatie.md#68-overzicht-van-aanbieders) |
| Organisatienaam | Naam waaronder de organisatie herkenbaar is in de catalogus. | tekst, 1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Reden van Inactief | Waarom de functioneel beheerder de organisatie op Inactief zette; alleen VNG ziet haar. Verplicht bij registratiestatus Inactief, anders leeg. | tekst, 0..1 | besluit van de redacteur, 2026-12-16 ([Organisatie 64](../eisen/organisatie.md#64-aanmeldingen-beoordelen-en-activeren)) |
| Registratiestatus | Status van de deelname aan de catalogus. *Andere termen:* Archi-model: ontbreekt | waardenlijst Registratiestatus, 1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §8; [Organisatie 64](../eisen/organisatie.md#64-aanmeldingen-beoordelen-en-activeren) |

#### Regels

| Regel | Definitie | Bron |
|---|---|---|
| R1: Een afnemer is een gemeente of een samenwerking | Een leverancier, community of koepelorganisatie kan aanbieder zijn, geen afnemer. | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3; besluiten van de redacteur, 2026-12-01 (regel) en 2026-12-10 (een regel, geen tussenbegrip) |
| R2: Elke organisatie behalve een koepelorganisatie is aanbieder, afnemer of beide | Een koepelorganisatie kan aanbieder zijn, maar hoeft niet. | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3, §4; besluit van de redacteur, 2026-12-02 (koepelorganisatie) |

### Gemeente

*Specialisatie.* Organisatie van een gemeente; neemt deel als afnemer, aanbieder of beide.

Specialisatie van Organisatie in de keuze *soort organisatie* (disjunct en volledig).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §2

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| CBS-nummer | Het nummer van de gemeente bij het CBS; een bewuste uitzondering op "geen KvK-nummer of ander extern nummer". | tekst, 1 | [Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md); besluit van de redacteur, 2026-12-02 ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)); besluiten van de redacteur, 2026-12-03 en 2026-12-10 (kardinaliteit, bij Gemeente) |

### Leverancier

*Specialisatie.* Bedrijf dat softwareproducten of diensten aanbiedt. Een soort organisatie, geen deelname: ook een gemeente of community kan aanbieder zijn.

Specialisatie van Organisatie in de keuze *soort organisatie* (disjunct en volledig).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §2

Andere termen: Niet: *Leveranciersorganisatie* in het GIV; dat is Aanbieder

### Samenwerking

*Specialisatie.* Gemeentelijke samenwerkingsorganisatie die voor haar gezamenlijke bedrijfsvoering of dienstverlening deelneemt, zoals een gezamenlijke ICT-organisatie. Voorbeeld: Dimpact (Coöperatie Dimpact U.A.), een coöperatieve vereniging van 45 gemeenten die samen hun digitale dienstverlening verbeteren; Dimpact ontwikkelt en biedt oplossingen aan, zoals iBurgerzaken, Open Online en Open Formulieren, en is daarmee een samenwerking die aanbieder is.

Specialisatie van Organisatie in de keuze *soort organisatie* (disjunct en volledig).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §2; redacteur, 2026-12-01 (Dimpact); [dimpact.nl, Over ons](https://www.dimpact.nl/over-ons/), [organisaties.overheid.nl](https://organisaties.overheid.nl/27908856/Cooperatie_Dimpact_UA)

Andere termen: PvE: Samenwerkingsverband. Document: Dimpact als *Vereniging of stichting* ([todo](../../todo.md))

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Samenwerkingtype | Soort samenwerking. | waardenlijst Samenwerkingtype, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie); besluiten van de redacteur, 2026-12-03 en 2026-12-10 (kardinaliteit, bij Samenwerking) |

### Community

*Specialisatie.* Groep organisaties en betrokkenen die gezamenlijk werkt aan de ontwikkeling, het beheer of de beschikbaarstelling van software, ook als die alleen uit gemeenten bestaat; hoeft geen rechtspersoon te zijn. Leden zijn gemeenten, leveranciers en samenwerkingen, elk nul of meer (*is lid van*). Toets tegen samenwerking: wat vertegenwoordigt de registratie?

Specialisatie van Organisatie in de keuze *soort organisatie* (disjunct en volledig).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §2; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md), Organisatie

Andere termen: PvE 71: open source community. [#139](../../bronduidingen/issues/139.md) r11: beperkt tot gemeenten (vervangen door het document)

### Koepelorganisatie

*Specialisatie.* Organisatie die de gemeenten als geheel vertegenwoordigt, zoals VNG (juridisch een vereniging). VNG staat als koepelorganisatie in de catalogus: zij is opdrachtgever van de catalogus, en haar werkorganisatie VNG Realisatie voert het functioneel beheer. Kan aanbieder zijn, nooit afnemer (R1, R2); de inzage: [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten). Alleen in een accountkoppeling met een koepelorganisatie bestaan de gebruikersrollen functioneel beheerder en VNG-raadpleger.

Specialisatie van Organisatie in de keuze *soort organisatie* (disjunct en volledig).

Bron: besluit van de redacteur, 2026-12-02

Andere termen: Document (vervangen): VNG als *Vereniging of stichting*. PvE: organisatie VNGR

### Aanbieder

*Specialisatie.* Organisatie die softwareproducten of diensten aanbiedt: "De organisatie biedt softwareproducten of diensten aan". Haar rol (in het GIV producent, leverancier of beheerder) volgt uit *is eigenaar van* en uit de soort en het diensttype van de diensten die zij aanbiedt, zoals een hostingdienst.

Specialisatie van Organisatie in de keuze *deelname* (overlappend).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md), Aanbieder (leveranciersorganisatie)

Andere termen: PvE: "organisaties die pakketten of diensten aanbieden" (68)

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Ondersteunende pagina: Link-URL | Adres van de ondersteunende pagina. | URL, 0..* | [PvE 71](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie) |
| Ondersteunende pagina: Linknaam | Naam van een ondersteunende pagina, zoals een support-portaal of handleiding. Een link heeft een linknaam en een link-URL. | tekst, 0..* | [PvE 71](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie) |
| Registratiebeheerder | Wie de registratie van de aanbieder nu beheert. | waardenlijst Registratiebeheerder, 1 | besluit van de product owner, 2026-12-08 ([Organisatie 64](../eisen/organisatie.md#64-aanmeldingen-beoordelen-en-activeren), [67](../eisen/organisatie.md#67-een-ontbrekende-aanbieder-registreren)); besluit van de redacteur, 2026-12-10 (bij Aanbieder) |

### Afnemer

*Specialisatie.* Organisatie die softwaregebruik registreert: "De organisatie registreert softwaregebruik"; ook voor deelnemers (een samenwerking voor haar gemeenten). Alleen een gemeente of samenwerking (R1).

Specialisatie van Organisatie in de keuze *deelname* (overlappend).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md), Afnemer (gebruikersorganisatie)

Andere termen: PvE: "organisaties die pakketten of diensten gebruiken" (69); vaak "gemeente"

### Sector

*Entiteit.* Sector van een organisatie; een referentiearchitectuur hoort bij een sector (voor gemeenten de GEMMA).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Sector, en map *AMEFF export*; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md)

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Sectornaam | Naam van de sector, zoals gemeenten. | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

### Relaties in Organisatie

| Relatie | Definitie | Bron |
|---|---|---|
| Behoort tot | Afnemer (0..*) behoort tot Sector (1). Terug: Sector omvat Afnemer. De sector van de afnemer bepaalt welke referentiearchitectuur haar export bevat ([Referentiearchitectuur](../eisen/referentiearchitectuur.md)). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Sector, en map *AMEFF export*; besluit van de redacteur, 2026-12-02 (kardinaliteit) |
| Biedt aan voor | Aanbieder (0..*) biedt aan voor Sector (?..*). Terug: Sector heeft aanbieder Aanbieder. De sectoren waarvoor een aanbieder aanbiedt, een of meer. *Open:* hoe een aanbieder ze kiest, en of het er minstens één is ([Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren)). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Sector; [PvE 2](../../bronduidingen/documenten/pve-bijlage-1-2.md) |
| Geeft ondersteuning aan | Aanbieder (0..*) geeft ondersteuning aan Koppeling (0..*). Terug: Koppeling heeft ondersteuning van Aanbieder. Hoe een betrokken aanbieder een koppeling ondersteunt: of hij bevestigt dat zij werkt, en of hij haar werkend houdt bij nieuwe releases van zijn software, bij wijzigingen in de software aan de andere kant en bij nieuwe versies van een standaard die zij ondersteunt. Hoogstens één ondersteuningsniveau per aanbieder en koppeling, met een toelichting (R15). Geen relatie is geen uitspraak. Het ondersteuningsniveau is aanbod, en staat los van een dienst voor de koppeling, die dienstverlening is (R4, R14). Wie het ziet: [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten). *Andere termen:* Archi-model en eerder in de wiki: Aanbieder en Afnemer *is eigenaar van* Koppeling, en Afgewezen bij de koppeling; vervallen (besluit van de redacteur, 2026-12-12) | besluit van de redacteur, 2026-12-12 (koppeling zonder eigenaar, [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |
| Heeft contactpersoon | Organisatie (0..*) heeft contactpersoon Gebruikersaccount (0..*). Terug: Gebruikersaccount is contactpersoon voor Organisatie. Wie de organisatie vertegenwoordigt bij de catalogus en benaderd kan worden over de organisatie en haar registratie; elke organisatie heeft er minstens één, behalve een aanbieder met registratiebeheerder Derde: die heeft er geen, tot zij haar registratie in beheer neemt. Het gebruikersaccount is aan de organisatie gekoppeld (R9); contactpersoon zijn geeft geen rechten, die volgen uit de gebruikersrollen in de accountkoppeling. Zichtbaar zoals de organisatie (R19). *Andere termen:* Document §4 en §9 en eerder in de wiki: aanspreekpunt (*heeft aanspreekpunt*). Archi-model: Contactpersoon met `isAanspreekpunt`. Document §6 stap 7: contactpersoon. [#65](../../bronduidingen/issues/65.md) r13: "Contactpersoon namens de organisatie". [#73](../../bronduidingen/issues/73.md) r9: term onduidelijk ([todo](../../todo.md)) | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), `isAanspreekpunt`; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), Gebruikersrol `isAanspreekpunt`; besluiten van de redacteur, 2026-12-01 en 2026-12-12 (relatie, geen ja/nee bij de contactpersoon) en 2026-12-13 (één rol Contactpersoon) en 2026-12-16 (geen bij registratiebeheerder Derde, [Organisatie 67](../eisen/organisatie.md#67-een-ontbrekende-aanbieder-registreren)) |
| Is deelnemer van | Gemeente (0..*) is deelnemer van Samenwerking (0..*). Terug: Samenwerking heeft deelnemer Gemeente. Een gemeente neemt deel in een samenwerking; de samenwerking kan gebruik registreren voor haar deelnemers (Gebruik *is voor deelnemer*). *Andere termen:* AMEFF-export: *heeft deelnemers*. Document (vervangen): deelnemende gemeenten als aanvullende vraag | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Organisatie |
| Is eigenaar van | Aanbieder (1) is eigenaar van Softwareproduct (0..*). Terug: Softwareproduct is van Aanbieder. De aanbieder die het softwareproduct aanbiedt; staat los van wie haar registreerde. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *is eigenaar van*; [Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren) |
| Is eigenaar van | Aanbieder (1) is eigenaar van Dienst (0..*). Terug: Dienst is van Aanbieder. De aanbieder die de dienst aanbiedt, de dienstverlener; hoeft niet de aanbieder van het softwareproduct of een betrokken aanbieder van de koppeling te zijn waarvoor de dienst is, en staat los van wie haar registreerde. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *is eigenaar van* |
| Is geregistreerd door | Aanbieder (0..*) is geregistreerd door Organisatie (0..1). Terug: Organisatie heeft geregistreerd Aanbieder. De organisatie die een ontbrekende aanbieder registreerde, alleen als een derde dat deed; verandert niet als de aanbieder de registratie later in beheer neemt, alleen als de organisatie die registreerde, bij het samenvoegen opgaat in een andere ([Organisatie 65](../eisen/organisatie.md#65-organisaties-samenvoegen)). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Organisatie; besluit van de redacteur, 2026-12-01 ([Organisatie 67](../eisen/organisatie.md#67-een-ontbrekende-aanbieder-registreren)) |
| Is lid van | Gemeente (0..*) is lid van Community (0..*). Terug: Community heeft lid Gemeente. Een gemeente werkt in een community mee aan software; een community heeft nul of meer gemeenten als lid. *Andere termen:* AMEFF-export: *is lid van* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Organisatie; besluiten van de redacteur, 2026-12-03 (lid en leden bij een community) en 2026-12-11 (leden: gemeenten, leveranciers en samenwerkingen) |
| Is lid van | Leverancier (0..*) is lid van Community (0..*). Terug: Community heeft lid Leverancier. Een leverancier werkt in een community mee aan software; een community heeft nul of meer leveranciers als lid. *Andere termen:* AMEFF-export: *is lid van* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Organisatie; besluiten van de redacteur, 2026-12-03 (lid en leden bij een community) en 2026-12-11 (leden: gemeenten, leveranciers en samenwerkingen) |
| Is lid van | Samenwerking (0..*) is lid van Community (0..*). Terug: Community heeft lid Samenwerking. Een samenwerking werkt in een community mee aan software; een community heeft nul of meer samenwerkingen als lid. *Andere termen:* AMEFF-export: *is lid van* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Organisatie; besluiten van de redacteur, 2026-12-03 (lid en leden bij een community) en 2026-12-11 (leden: gemeenten, leveranciers en samenwerkingen) |
| Registreert | Afnemer (1) registreert Gebruik (0..*). Terug: Gebruik is van Afnemer. De afnemer van wie het gebruik is; één gebruik per applicatie, dienst of koppeling ([Gebruik 35](../eisen/gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht)). Een samenwerking registreert ook voor haar deelnemers (Gebruik *is voor deelnemer*). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *registreert*; besluit van de redacteur, 2026-12-03 (één gebruik per afnemer) |

#### Attributen van Ondersteuningsniveau

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Datum bevestiging | Bij Werkt nu: wanneer de aanbieder voor het laatst bevestigde dat de koppeling werkt; bij een ander niveau leeg (R15). Afgeleid: uit het geven of opnieuw bevestigen van Werkt nu. | datum, 0..1 | besluit van de redacteur, 2026-12-14 |
| Ondersteuningsniveau | Hoe de aanbieder de koppeling ondersteunt. | waardenlijst Ondersteuningsniveau, 1 | besluit van de redacteur, 2026-12-12 |
| Toelichting | Uitleg van de aanbieder bij zijn ondersteuningsniveau, zoals waarom hij de koppeling niet ondersteunt; de standaardversies waarvoor het geldt, staan in de aansluitingen. | tekst, 0..1 | besluit van de redacteur, 2026-12-12 |

### Waardenlijsten in Organisatie

| Waardenlijst en waarden | Definitie | Beheer | Bron |
|---|---|---|---|
| Registratiestatus | Status van de deelname van een organisatie aan de catalogus, niet van haar bestaan: Ter beoordeling, Actief, Inactief. Een registratie die niet is ingestuurd, wordt niet bewaard. *Andere termen:* Archi-model: ontbreekt. Document (vervangen): ook Concept, een registratie die nog niet is ingediend | vast | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §8; besluiten van de redacteur, 2026-12-02 (alleen organisaties; geen Concept) |
| Registratiestatus: Ter beoordeling | Ingestuurde aanmelding die wacht op beoordeling door functioneel beheer. *Andere termen:* PvE 64 en #139 r5: 'concept' | | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §8 |
| Registratiestatus: Actief | Goedgekeurd en geregistreerd voor deelname aan de catalogus. *Andere termen:* #139 r5: geaccepteerd | | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §8 |
| Registratiestatus: Inactief | Neemt niet langer actief deel; de registratie blijft behouden. *Andere termen:* #140 r4: Deactief | | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §8 |
| Samenwerkingtype | Het werkgebied van een samenwerking, niet haar rechtsvorm: ICT-samenwerking (zoals Dimpact), belastingsamenwerking, omgevingsdienst, sociaal domein, archiefdienst, ambtelijke fusie, meerdere domeinen; een beginlijst, die de functioneel beheerder beheert. Hoe de huidige typen overgaan: [omzetting](../data-migratie/data-migratie-omzetting.md#waarden-samenwerkingstype). | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Samenwerkingtype; besluit van de product owner, 2026-12-15 (beginlijst) |
| Samenwerkingtype: Belastingsamenwerking | Samenwerking voor gemeentelijke belastingen. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Samenwerkingtype |
| Samenwerkingtype: ICT-samenwerking | Samenwerking voor ICT. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Samenwerkingtype |
| Samenwerkingtype: Omgevingsdienst | Omgevingsdienst van gemeenten en provincie. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Samenwerkingtype |
| Samenwerkingtype: Sociaal domein | Samenwerking voor taken in het sociaal domein. | | [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B016; besluit van de product owner, 2026-12-15 |
| Samenwerkingtype: Archiefdienst | Regionale archiefdienst van gemeenten. | | [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B016; besluit van de product owner, 2026-12-15 |
| Samenwerkingtype: Ambtelijke fusie | Gemeenten die bestuurlijk zelfstandig zijn en één ambtelijke organisatie delen. | | [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B016; besluit van de product owner, 2026-12-15 |
| Samenwerkingtype: Meerdere domeinen | Samenwerking voor taken in meer dan één domein. | | [testbevindingen](../../bronduidingen/testbevindingen/organisatie-testronde-1-2026-12-09.md) ORG-B016; besluit van de product owner, 2026-12-15 |

## Toegangsbeveiliging

Wat een gebruiker mag zien en doen, volgt uit drie onderscheidingen (besluiten van de redacteur, 2026-12-01, 2026-12-02 en 2026-12-10): de **soort organisatie** waaraan zijn account gekoppeld is ([Organisatie](#organisatie)) bepaalt welke gegevens hij mag inzien, de **deelname** van die organisatie welke functies hij kan gebruiken, en de **gebruikersrollen** in de accountkoppeling welke rechten hij binnen die organisatie heeft. Elke accountkoppeling geeft de inzage van de soort van haar organisatie; de inzage en de rechten volgen de actieve organisatie. De rechten zelf zijn eisen: [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten). Zichtbaarheid die een gebruiker zelf kiest, staat bij het element, zoals *Gedeeld* bij een [document](#document).

![Plaat van Toegangsbeveiliging](platen/toegangsbeveiliging.svg)

### Gebruikersaccount

*Entiteit.* Een persoon die de catalogus gebruikt, met zijn digitale identiteit en contactgegevens; treedt via een of meer accountkoppelingen op namens organisaties ([Toegangsbeveiliging 81](../eisen/toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie)). Namens een organisatie kan hij contactpersoon zijn voor de organisatie, een softwareproduct, een dienst of een gebruik; of hij bij die organisatie in dienst is, legt de catalogus niet vast (besluit van de redacteur, 2026-12-12).

Bron: [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), Gebruikersaccount; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Account (Gebruikersaccount); [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §10

Andere termen: Eerder in de wiki en Archi-model: Account. Contactpersoon is een rol van een gebruikersaccount, geen eigen object; aanspreekpunt heet nu contactpersoon van de organisatie. In de catalogus: gebruiker

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Accountstatus | Status van het account. | waardenlijst Accountstatus, 1 | [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven); besluit van de redacteur, 2026-12-03 |
| E-mailadres | Persoonlijk e-mailadres; is de gebruikersnaam. | e-mailadres, 1 | [#65](../../bronduidingen/issues/65.md) r6; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (alleen e-mail verplicht) |
| Naam: Achternaam | Familienaam van de persoon. | tekst, 0..1 | [#65](../../bronduidingen/issues/65.md) r6; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Naam: Tussenvoegsel | Tussenvoegsel van de achternaam. | tekst, 0..1 | [#65](../../bronduidingen/issues/65.md) r6; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Naam: Voornaam | Voornaam van de persoon. | tekst, 0..1 | [#65](../../bronduidingen/issues/65.md) r6; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven) |
| Telefoonnummer | Telefoonnummer van de persoon. | telefoonnummer, 0..1 | [#65](../../bronduidingen/issues/65.md) r6; besluit van de redacteur, 2026-12-03 (kardinaliteit) |

#### Regels

| Regel | Definitie | Bron |
|---|---|---|
| R8: Een gebruikersaccount dat contactpersoon is, heeft een voornaam en achternaam | Wie gebruikers met vragen benaderen, wordt bij naam getoond; voor andere gebruikersaccounts is de naam optioneel. | besluit van de redacteur, 2026-12-12 (naam van de contactpersoon verplicht) |
| R9: Een contactpersoon treedt op namens de organisatie waarvoor hij die rol heeft | Het gebruikersaccount is gekoppeld aan (accountkoppeling): de organisatie waarvoor het contactpersoon is; de aanbieder die eigenaar is van het softwareproduct of de dienst waarvoor het contactpersoon is; de afnemer die het gebruik registreert waarvoor het contactpersoon is. Zo kan iemand die bij een gemeente werkt, contactpersoon zijn voor een gebruik van een samenwerking en voor een community. | besluit van de redacteur, 2026-12-12 |
| R19: Een contactpersoon is zichtbaar zoals datgene waarvoor hij contactpersoon is | De relatie bepaalt de zichtbaarheid: de contactpersoon van een organisatie met deelname Aanbieder, en van een softwareproduct of dienst waarvan de aanbieder de gegevens bijhoudt, is publiek; die van een organisatie die alleen afnemer is, en van een gebruik, wordt gedeeld met andere gemeenten en samenwerkingen, zoals het gebruik. Een gebruikersaccount dat nergens contactpersoon voor is, is alleen zichtbaar binnen de eigen organisatie. Het formulier toont bij elke contactpersoon voor wie hij zichtbaar is. | besluit van de redacteur, 2026-12-13 ([Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)) |

### Relaties in Toegangsbeveiliging

| Relatie | Definitie | Bron |
|---|---|---|
| Is gekoppeld aan | Gebruikersaccount (0..*) is gekoppeld aan Organisatie (1..*). Terug: Organisatie heeft account Gebruikersaccount. De accountkoppeling: de verbinding tussen een account en een organisatie, met de gebruikersrollen die voor die organisatie zijn toegekend (één of meer) en de functie van een contactpersoon. Eén account kan aan meer organisaties gekoppeld zijn, ook aan een leverancier en een gemeente tegelijk; elke organisatie besluit zelf of zij een bestaand account koppelt of een nieuw account aanmaakt. Een account zonder accountkoppeling wordt verwijderd ([Toegangsbeveiliging 81](../eisen/toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie)). In tekst heet de relatie altijd voluit accountkoppeling, niet *koppeling*. *Andere termen:* Accountkoppeling. Archi-model: *behoort tot*, sinds 2026-12-03 een relatie in plaats van een data-object. Document: organisatiekoppeling | [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §2, §3.3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), *behoort tot* (Account naar Organisatie); besluiten van de redacteur, 2026-12-01 en 2026-12-02 (naam; [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)); besluit van de redacteur, 2026-12-03 (relatie, geen entiteit) |

#### Attributen van Accountkoppeling

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Functie | Functie van een contactpersoon bij de organisatie; bij elke organisatie kan zij anders zijn. Wie haar ziet, staat in [Organisatie 70](../eisen/organisatie.md#70-contactpersonen-per-applicatie). | tekst, 0..1 | [#65](../../bronduidingen/issues/65.md) r6; besluit van de redacteur, 2026-12-16 ([Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven)) |
| Gebruikersrol | De rollen die voor de organisatie zijn toegekend. | waardenlijst Gebruikersrol, 1..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie); [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) |

### Waardenlijsten in Toegangsbeveiliging

| Waardenlijst en waarden | Definitie | Beheer | Bron |
|---|---|---|---|
| Accountstatus | Uitgenodigd (het account is aangemaakt, de activatielink is nog niet gebruikt), actief, geblokkeerd (door de functioneel beheerder). Wat bij elke status mag: [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven). *Andere termen:* Archi-model: ontbreekt | vast | [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven); besluit van de redacteur, 2026-12-03 |
| Accountstatus: Uitgenodigd | Het account is aangemaakt, de activatielink is nog niet gebruikt. | | [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven); besluit van de redacteur, 2026-12-03 |
| Accountstatus: Actief | Het account is geactiveerd en niet geblokkeerd. | | [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven); besluit van de redacteur, 2026-12-03 |
| Accountstatus: Geblokkeerd | De functioneel beheerder heeft het account geblokkeerd. | | [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven); besluit van de redacteur, 2026-12-03 |
| Gebruikersrol | Welke rechten een gebruiker binnen een organisatie heeft: "De verantwoordelijkheid en daarbij benodigde toegangsrechten die aan een gebruiker toegewezen kunnen worden"; één of meer per accountkoppeling. Vijf waarden: aanbod-beheerder, gebruik-beheerder en gebruik-raadpleger (organisatiegebonden: [Begrippen](begrippen.md#toegangsbeveiliging)), functioneel beheerder en VNG-raadpleger (voorzieningsbreed: alleen in een accountkoppeling met een koepelorganisatie; wie ze toekent: [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)). Bezoeker is geen gebruikersrol, maar de toegang zonder rol ([Begrippen](begrippen.md#personen-en-rollen)); een account zonder accountkoppeling bestaat niet ([Toegangsbeveiliging 81](../eisen/toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie)). CISO en IBD-beheerder komen bij de IBD-wensen. *Andere termen:* Document (vervangen): zes rollen, met bezoeker. PvE: ook aanbod-raadpleger (de bezoeker), CISO en IBD-beheerder | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Gebruikersrol, en map *Business/Alliantiemodel*, Gebruikersrol (definitie); [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §2, §3.3; besluiten van de redacteur, 2026-12-02 (rol vervalt als entiteit, [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)) |
| Gebruikersrol: Aanbod-beheerder | Rol van een gebruiker die het aanbod en de gegevens van een aanbieder beheert (afgeleid: PvE 63, 70 en 71 laten deze rol organisatiegegevens, contactpersonen en aanvullende informatie beheren). Organisatiegebonden. *Andere termen:* Archi-model: Aanbodbeheerder. Niet: aanbieder (de organisatie) | | PvE 63, 70, 71 (geciteerd in [#139](../../bronduidingen/issues/139.md), [#73](../../bronduidingen/issues/73.md), [#66](../../bronduidingen/issues/66.md)) |
| Gebruikersrol: Gebruik-beheerder | Rol van een gebruiker die het gebruik van een afnemer beheert (afgeleid: PvE 67 laat deze rol applicaties registreren voor zijn gemeente). Organisatiegebonden. *Andere termen:* Archi-model: Gebruikbeheerder | | PvE 67 (geciteerd in [#143](../../bronduidingen/issues/143.md)) |
| Gebruikersrol: Gebruik-raadpleger | Rol van een gebruiker van een gemeente of samenwerking die het gebruik raadpleegt. Organisatiegebonden. | | PvE 69 (geciteerd in [#74](../../bronduidingen/issues/74.md)) |
| Gebruikersrol: Functioneel beheerder | Rol die de catalogus beheert: organisaties beoordelen, opvoeren en samenvoegen, en content en configuratie beheren. Voorzieningsbreed: toegekend in een accountkoppeling met VNG, de koepelorganisatie waarvan VNG Realisatie het functioneel beheer voert. *Andere termen:* Document: functioneel beheer. [#447](../../bronduidingen/issues/447.md): VNG | | PvE 64–66 (geciteerd in [#140](../../bronduidingen/issues/140.md), [#141](../../bronduidingen/issues/141.md), [#142](../../bronduidingen/issues/142.md)); PvE 22–27; [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md), §12 (Beheren content, Beheren configuratie); besluit van de redacteur, 2026-12-02 |
| Gebruikersrol: VNG-raadpleger | Voorzieningsbrede rol bij VNG die raadpleegt volgens de autorisatiematrix; toegekend in een accountkoppeling met VNG. *Andere termen:* Niet in het PvE; in het Archi-model een waarde van Gebruikersrol (sinds de stand van 2026-12-03) | | [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md), §2, §12; besluit van de redacteur, 2026-12-02 |

## Documentatie

Documenten en overeenkomsten horen niet bij één domein: een document gaat over een organisatie, een softwareproduct, een dienst, een compliancy of een gebruik (R5); een overeenkomst wordt gesloten door een aanbieder en een afnemer en betreft gebruiken. Ze staan daarom in een eigen domein (besluit van de redacteur, 2026-12-12).

![Plaat van Documentatie](platen/documentatie.svg)

### Document

*Entiteit.* Document over een organisatie, een softwareproduct, een dienst, een compliancy of een gebruik (R5), met documenteigenschappen (naam, toelichting, datum, auteur), als link of als bestand, en een documenttype; nul of meer per object. Bij een gebruik gedeeld met andere afnemers of intern. Breder dan een verklaring: "zoals een verklaring, certificaat, testrapport of architectuurplaat".

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Document; besluiten van de redacteur, 2026-12-02 (naam; bijlagen bij een gebruik, [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties))

Andere termen: Archi-model tot 2026-12-03: Verklaring, "Eenzijdige formele mededeling gerelateerd aan gebruik of levering". #144 r4: gedeelde verklaringen, certificaten, verwerkersovereenkomsten. Eerder in de wiki: bijlage (bij een gebruik). Niet: een document als bron van de wiki

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Auteur | Wie het document opstelde. | tekst, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Bestand | Het document als bestand. | document, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten) |
| Documentdatum | Datum van het document. | datum, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Documentnaam | Naam van het document. | tekst, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Documenttype | Soort document. | waardenlijst Documenttype, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik) |
| Gedeeld | Of het document met andere afnemers wordt gedeeld of intern is. Precies één bij een document over een gebruik; wie een intern document ziet: [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties). | ja/nee, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Link | Adres waar het document staat. Een document is een link of een bestand. | URL, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten) |
| Toelichting | Toelichting op het document. | tekst, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (kardinaliteit) |

#### Regels

| Regel | Definitie | Bron |
|---|---|---|
| R5: Een document gaat over precies één organisatie, softwareproduct, dienst, compliancy of gebruik | Hetzelfde bestand bij twee objecten is twee documenten. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Document |

### Overeenkomst

*Entiteit.* "Bindende afspraak tussen aanbieder en afnemer over rechten en verplichtingen met betrekking tot levering en gebruik van een product"; betreft een of meer gebruiken van dezelfde afnemer, en via die gebruiken het softwareproduct, de dienst of de koppeling. Optioneel: de afnemer kiest of zij bij een gebruik een overeenkomst vastlegt, en of zij die deelt met andere afnemers (*Gedeeld*). Of de overeenkomst nu al in de catalogus komt of later, is een vraag aan de product owner ([todo](../../todo.md)). Wie de contractinformatie ziet: [Gebruik 36](../eisen/gebruik.md#36-contractinformatie).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Overeenkomst (Contract); PvE 36 (geciteerd in [#17](../../bronduidingen/issues/17.md)); besluit van de redacteur, 2026-12-02 ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie)); besluit van de redacteur, 2026-12-12 (optioneel, delen, alleen via gebruik)

Andere termen: PvE 36: contractinformatie

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Gedeeld | Of de afnemer de overeenkomst deelt met andere afnemers; een overeenkomst die niet gedeeld is, ziet alleen de afnemer zelf. | ja/nee, 1 | besluit van de redacteur, 2026-12-12 ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie)) |
| Looptijd: Afloopdatum | Einde van de looptijd. | datum, 0..1 | [PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Looptijd: Ingangsdatum | Begin van de looptijd. | datum, 1 | [PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Overeenkomstnaam | Naam waaronder de afnemer de overeenkomst herkent, om haar bij meer gebruiken te kiezen. | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (overgenomen uit het GIV) |
| Overeenkomsttype | Soort overeenkomst. | waardenlijst Overeenkomsttype, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie) |
| Prijs: Eenmalige kosten | Bedrag. | bedrag, 0..1 | [PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Prijs: Jaarlijkse kosten | Bedrag per jaar. | bedrag, 0..1 | [PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Verlengingsopties | Mogelijkheden om de overeenkomst te verlengen. | tekst, 0..1 | [PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie); besluit van de redacteur, 2026-12-03 (kardinaliteit) |

### Relaties in Documentatie

| Relatie | Definitie | Bron |
|---|---|---|
| Betreft | Overeenkomst (0..*) betreft Gebruik (1..*). Terug: Gebruik heeft overeenkomst Overeenkomst. De gebruiken van dezelfde afnemer die de overeenkomst betreft; bij een raamovereenkomst voor meer afnemers registreert elke afnemer haar eigen overeenkomst ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie)). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *betreft*; besluit van de redacteur, 2026-12-02 ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie)) |
| Gaat over | Document (0..*) gaat over Compliancy (0..1). Terug: Compliancy heeft document Document. De compliancy waarover het document gaat, zoals een testrapport (R5). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Compliancy, Document; besluit van de redacteur, 2026-12-02 ([Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten)) |
| Gaat over | Document (0..*) gaat over Dienst (0..1). Terug: Dienst heeft document Document. De dienst waarover het document gaat (R5). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Document |
| Gaat over | Document (0..*) gaat over Gebruik (0..1). Terug: Gebruik heeft document Document. Het gebruik waarover het document gaat (R5). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Document; besluit van de redacteur, 2026-12-02 ([Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties)) |
| Gaat over | Document (0..*) gaat over Organisatie (0..1). Terug: Organisatie heeft document Document. De organisatie waarover het document gaat (R5). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Document |
| Gaat over | Document (0..*) gaat over Softwareproduct (0..1). Terug: Softwareproduct heeft document Document. Het softwareproduct waarover het document gaat (R5). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Document |
| Sluit | Aanbieder (1) sluit Overeenkomst (0..*). Terug: Overeenkomst is gesloten door Aanbieder. De aanbieder met wie de afnemer de overeenkomst sloot; zij ziet de contractinformatie niet ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie)). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *sluit*; [Gebruik 36](../eisen/gebruik.md#36-contractinformatie) |
| Sluit | Afnemer (1) sluit Overeenkomst (0..*). Terug: Overeenkomst is gesloten door Afnemer. De afnemer die de overeenkomst sloot en vastlegt; bij een raamovereenkomst voor meer afnemers registreert elke afnemer haar eigen overeenkomst ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie)). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *sluit*; besluit van de redacteur, 2026-12-02 ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie)) |

### Waardenlijsten in Documentatie

| Waardenlijst en waarden | Definitie | Beheer | Bron |
|---|---|---|---|
| Documenttype | ISO-certificering, DPIA, AI-verklaring, testrapport, leveringsvoorwaarden, addendum (het addendum dat een leverancier tekende) en overig. Testrapport is een vaste waarde: de compliancy hangt ervan af. Een waardenlijst en geen specialisatie: de functioneel beheerder vult haar aan. *Andere termen:* Archi-model tot 2026-12-03: Verklaringtype | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Documenttype; [Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md), *Mapping overig* ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)); besluit van de redacteur, 2026-12-02 (naam, overig); besluit van de redacteur, 2026-12-03 (addendum, vaste waarde) |
| Documenttype: Testrapport | Document van het type testrapport, als bewijs dat een softwareproduct een standaardversie ondersteunt; het document *gaat over* de compliancy. *Andere termen:* PvE 4 | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Compliancy, Documenttype; besluit van de redacteur, 2026-12-02 ([Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten)) |
| Overeenkomsttype | Gebruiksrecht, abonnement, verwerkersovereenkomst, dienstverleningsovereenkomst (bij het gebruik van een dienst). Contract is geen type: het is de GIV-naam van de hele overeenkomst. *Andere termen:* Archi-model tot 2026-12-03: ook Contract, als groep boven gebruiksrecht en abonnement | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (Contract vervalt); besluit van de redacteur, 2026-12-03 (dienstverleningsovereenkomst) |
| Overeenkomsttype: Gebruiksrecht | Overeenkomst over het recht om software te gebruiken. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (Contract vervalt); besluit van de redacteur, 2026-12-03 (dienstverleningsovereenkomst) |
| Overeenkomsttype: Abonnement | Overeenkomst voor een doorlopende afname. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (Contract vervalt); besluit van de redacteur, 2026-12-03 (dienstverleningsovereenkomst) |
| Overeenkomsttype: Verwerkersovereenkomst | Verwerkersovereenkomst volgens de AVG. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (Contract vervalt); besluit van de redacteur, 2026-12-03 (dienstverleningsovereenkomst) |
| Overeenkomsttype: Dienstverleningsovereenkomst | Overeenkomst bij het gebruik van een dienst. | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (Contract vervalt); besluit van de redacteur, 2026-12-03 (dienstverleningsovereenkomst) |

## Referentiearchitectuur

![Plaat van Referentiearchitectuur](platen/referentiearchitectuur.svg)

### Referentiearchitectuur

*Entiteit.* Architectuur van een sector met de referentieconcepten die de catalogus inleest; voor gemeenten de GEMMA. De catalogus leest haar in als ArchiMate-model, met een eigen model-ID, zodat meer referentiearchitecturen naast elkaar kunnen bestaan.

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [#148](../../bronduidingen/issues/148.md) (`model-id`)

Andere termen: #148: ArchiMate-model

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Referentiearchitectuurnaam | Naam van de referentiearchitectuur, zoals GEMMA. | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Release: Datum | Datum van de actuele release. | datum, 1 | [document Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md), PvE 72, 73; [#148](../../bronduidingen/issues/148.md) (eigenschap *Release*) ([Referentiearchitectuur 73](../eisen/referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren)); besluit van de redacteur, 2026-12-02 (naam) |
| Release: Versie | Versie van de actuele release. Precies één actuele release per referentiearchitectuur. *Andere termen:* GEMMA: eigenschap Release (#148). Specificaties: GEMMA-release. Document: GEMMA-versie | tekst, 1 | [document Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md), PvE 72, 73; [#148](../../bronduidingen/issues/148.md) (eigenschap *Release*) ([Referentiearchitectuur 73](../eisen/referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren)); besluit van de redacteur, 2026-12-02 (naam) |

### Referentieconcept

*Entiteit.* Element uit een referentiearchitectuur dat de catalogus inleest, "ingedeeld in applicatieservices, bedrijfsfuncties, GEMMA-domeinen". Voor een referentieconcept kan een softwareproduct geschikt zijn of een gebruik worden gebruikt (*wordt gebruikt voor*), het kan een standaard zijn, of een voorziening buiten de gemeente; welke relaties het heeft, hangt af van zijn soort. De catalogus is voorbereid op meer soorten dan de referentiecomponent ([Referentiearchitectuur 74](../eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten)).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Referentieconcept; [document](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md); besluit van de redacteur, 2026-12-10 (verbreed tot alles wat de catalogus inleest)

Andere termen: PvE 74: GEMMA architectuurconcepten

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Applicatieservice | Applicatieservices waarin het concept is ingedeeld. | waardenlijst Applicatieservice, 0..* | [#146](../../bronduidingen/issues/146.md) r3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Referentieconcept |
| Architectuurstatus | Status van het concept in de referentiearchitectuur, zoals de beheerder van de referentiearchitectuur haar vaststelt; niet de status van de release en niet de [beheerstatus](#standaardversie) van een standaardversie. Welke concepten de catalogus toont en wat te kiezen is, volgt uit de architectuurstatus: [Referentiearchitectuur 74](../eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten). Een standaardversie heeft geen architectuurstatus; de GEMMA geeft haar niet. *Andere termen:* GEMMA: GEMMA status | waardenlijst Architectuurstatus, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap GEMMA status (bij alle referentiecomponenten, technologiecomponenten, standaarden en buitengemeentelijke voorzieningen op enkele na); besluit van de redacteur, 2026-12-12 |
| Bedrijfsfunctie | Bedrijfsfuncties waarin het concept is ingedeeld. | waardenlijst Bedrijfsfunctie, 0..* | [#146](../../bronduidingen/issues/146.md) r3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Referentieconcept |
| Conceptnaam | Naam van het concept in de referentiearchitectuur. Bij een standaardversie neemt de catalogus de naam over en stelt haar niet samen uit de naam van de standaard en de versie; in de GEMMA wijkt zij daar soms van af, zoals *SimplerInvoicing-UBL 1.0* bij de standaard *Peppol en SimplerInvoicing (e-Factureren)*. | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [#284](../../bronduidingen/issues/284.md); besluit van de redacteur, 2026-12-03 (naam van de versie) |
| Definitie | Definitie van het concept, uit de documentatie in het ingelezen model. *Andere termen:* GIV en eerder in de wiki: omschrijving. GEMMA: documentation | tekst, 0..1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Referentiearchitectuur 75](../eisen/referentiearchitectuur.md#75-uitleg-bij-gemma-concepten); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Doelgroep | Doelgroepen van het concept. Afgeleid: uit de applicatieservices. | waardenlijst Doelgroep, 0..* | [#146](../../bronduidingen/issues/146.md) r3 |
| Externe URL | Link naar de pagina van het concept op GEMMA Online. Afgeleid: uit de basis-URL en het Object ID. *Andere termen:* Zie *basis-URL GEMMA Online* ([Begrippen](begrippen.md)) | URL, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (`externeURL`) ([Referentiearchitectuur 76](../eisen/referentiearchitectuur.md#76-doorverwijzen-naar-gemma-online)); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Toelichting | Toelichting bij het concept naast de definitie, zoals een voorbeeld of een afbakening. | tekst, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap Toelichting; besluit van de redacteur, 2026-12-12 |

### Referentiecomponent

*Specialisatie.* Referentieconcept uit de GEMMA waarvoor een applicatie *geschikt* is; meer per applicatie.

Specialisatie van Referentieconcept in de keuze *soort referentieconcept* (disjunct).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [#4](../../bronduidingen/issues/4.md) r5

Andere termen: PvE 2: classificeren op referentiearchitecturen

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| BIV-referentie: Beschikbaarheid | Referentiewaarde van de GEMMA voor de beschikbaarheid van applicaties die deze referentiecomponent invullen: het startpunt voor een afnemer bij de eigen BIV-classificatie van een gebruik, niet die classificatie zelf. *Andere termen:* GEMMA: eigenschap Beschikbaarheid, waarde 1, 2 of 3 | waardenlijst BIV-niveau, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap Beschikbaarheid (168 van de 171 referentiecomponenten); besluit van de redacteur, 2026-12-12 |
| BIV-referentie: Integriteit | Referentiewaarde van de GEMMA voor de integriteit van applicaties die deze referentiecomponent invullen: het startpunt voor een afnemer bij de eigen BIV-classificatie van een gebruik, niet die classificatie zelf. *Andere termen:* GEMMA: eigenschap Integriteit, waarde 1, 2 of 3 | waardenlijst BIV-niveau, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap Integriteit (168 van de 171 referentiecomponenten); besluit van de redacteur, 2026-12-12 |
| BIV-referentie: Reden: Beschikbaarheid | Belangrijkste reden voor de referentiewaarde van de beschikbaarheid, zoals de schade als de beschikbaarheid tekortschiet; helpt de afnemer bij de eigen inschatting. | tekst, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap Beschikbaarheid (belangrijkste reden); besluit van de redacteur, 2026-12-12 |
| BIV-referentie: Reden: Integriteit | Belangrijkste reden voor de referentiewaarde van de integriteit, zoals de schade als de integriteit tekortschiet; helpt de afnemer bij de eigen inschatting. | tekst, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap Integriteit (belangrijkste reden); besluit van de redacteur, 2026-12-12 |
| BIV-referentie: Reden: Vertrouwelijkheid | Belangrijkste reden voor de referentiewaarde van de vertrouwelijkheid, zoals de schade als de vertrouwelijkheid tekortschiet; helpt de afnemer bij de eigen inschatting. | tekst, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap Vertrouwelijkheid (belangrijkste reden); besluit van de redacteur, 2026-12-12 |
| BIV-referentie: Vertrouwelijkheid | Referentiewaarde van de GEMMA voor de vertrouwelijkheid van applicaties die deze referentiecomponent invullen: het startpunt voor een afnemer bij de eigen BIV-classificatie van een gebruik, niet die classificatie zelf. *Andere termen:* GEMMA: eigenschap Vertrouwelijkheid, waarde 1, 2 of 3 | waardenlijst BIV-niveau, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap Vertrouwelijkheid (168 van de 171 referentiecomponenten); besluit van de redacteur, 2026-12-12 |

### Technologiecomponent

*Specialisatie.* Referentieconcept waarvoor systeemsoftware *geschikt* is.

Specialisatie van Referentieconcept in de keuze *soort referentieconcept* (disjunct).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md)

### Bedrijfsobject

*Specialisatie.* Referentieconcept voor een soort gegevens, zoals Zaak, Natuurlijk persoon of AdresseerbaarObject, afgeleid van het GGM; een applicatie *beheert of raadpleegt* het, een koppeling *wisselt* het *uit*. Open: komt de lijst uit de GEMMA-release of uit het GGM ([todo](../../todo.md))?

Specialisatie van Referentieconcept in de keuze *soort referentieconcept* (disjunct).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), Bedrijfsobject (afgeleid van GGM); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); besluit van de redacteur, 2026-12-03

Andere termen: Archi-model: Bedrijfsobject (afgeleid van GGM)

### Standaard

*Specialisatie.* Standaard uit de GEMMA, met versies die elk een eigen status hebben. Een softwareproduct ondersteunt een standaardversie (Compliancy); verplicht of aanbevolen is een eigenschap van de relatie *vraagt* van een referentiecomponent.

Specialisatie van Referentieconcept in de keuze *soort referentieconcept* (disjunct).

Bron: [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Standaard

Andere termen: PvE 1, 4: standaarden

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Beheerder | Organisatie die de standaard beheert, zoals Logius of het Kadaster. | tekst, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap Beheerder (197 van de 202 standaarden); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), `beheerorganisatie`; besluit van de redacteur, 2026-12-12 |
| Compliancy: Toetsing | Hoe een aanbieder aantoont dat zijn softwareproduct de standaard ondersteunt, zoals StUF Testplatform of Groene Vink. *Andere termen:* GEMMA: eigenschap Compliancy | tekst, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap Compliancy; [Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten); besluit van de redacteur, 2026-12-12 |
| Compliancy: Toetsing-URL | Link naar de toetsing. *Andere termen:* GEMMA: eigenschap Compliancy URL | URL, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap Compliancy URL; besluit van de redacteur, 2026-12-12 |
| URL | Link naar de standaard bij de beheerder; de [Externe URL](#referentieconcept) wijst naar GEMMA Online. | URL, 0..1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap URL (198 van de 202 standaarden); besluit van de redacteur, 2026-12-12 |

### Standaardversie

*Specialisatie.* Versie van een standaard, met een eigen status; een softwareproduct ondersteunt een standaardversie (Compliancy), een aansluiting van een koppeling *ondersteunt* haar, en een gebruik van een koppeling *implementeert* haar.

Specialisatie van Referentieconcept in de keuze *soort referentieconcept* (disjunct).

Bron: [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Standaardversie

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Beheerstatus | Status die de beheerder van de standaard aan de versie toekent; de GEMMA neemt haar over. Niet de [architectuurstatus](#referentieconcept) van de standaard in de referentiearchitectuur. *Andere termen:* GEMMA: eigenschap Status van de standaardversie. Eerder in de wiki: Status | waardenlijst Beheerstatus, 1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Aanbod 1](../eisen/aanbod.md#1-zoeken-en-filteren-op-standaarden); besluit van de redacteur, 2026-12-03 (waardenlijst); besluit van de redacteur, 2026-12-12 (beheerstatus) |
| Versieaanduiding | Aanduiding van de standaardversie. | tekst, 1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

### Buitengemeentelijke voorziening

*Specialisatie.* Voorziening buiten de gemeente, zoals BAG of BRP, waarmee een applicatie een externe koppeling heeft; de lijst komt uit de GEMMA.

Specialisatie van Referentieconcept in de keuze *soort referentieconcept* (disjunct).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), Buitengemeentelijke voorziening; [#56](../../bronduidingen/issues/56.md) r4; [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md)

Andere termen: [#56](../../bronduidingen/issues/56.md) r3: landelijke voorziening

### GEMMA-domein

*Entiteit.* "Groepering van bedrijfsfuncties uit de GEMMA: de top van hun hiërarchie; een eigen filter in de catalogus." Hoort bij een referentiearchitectuur; een referentieconcept is erin *ingedeeld*.

Bron: [document](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md), PvE 74; [#146](../../bronduidingen/issues/146.md) r3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), GEMMA-domein; besluiten van de redacteur, 2026-12-02 (begrip, naam)

Andere termen: GEMMA: `GEMMA subtype=Domein`. Document: domein

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Domeinnaam | Naam van het GEMMA-domein. | tekst, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur) |

### Relaties in Referentiearchitectuur

| Relatie | Definitie | Bron |
|---|---|---|
| Behoort tot | Referentiearchitectuur (0..*) behoort tot Sector (1). Terug: Sector heeft referentiearchitectuur Referentiearchitectuur. De sector van de referentiearchitectuur; voor gemeenten de GEMMA. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), *heeft een*; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Heeft versie | Standaard (1) heeft versie Standaardversie (1..*). Terug: Standaardversie is versie van Standaard. De versies van een standaard, elk met een eigen status. | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Standaard, Standaardversie |
| Is afkomstig uit | Referentieconcept (0..*) is afkomstig uit Referentiearchitectuur (1). Terug: Referentiearchitectuur bevat Referentieconcept. De referentiearchitectuur waaruit de catalogus het concept inlas, in haar actuele release. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), *afkomstig uit*, en de aggregaties van Standaard en Buitengemeentelijke voorziening |
| Is afkomstig uit | GEMMA-domein (0..*) is afkomstig uit Referentiearchitectuur (1). Terug: Referentiearchitectuur bevat GEMMA-domein. De referentiearchitectuur waaruit de catalogus het domein inlas. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), GEMMA-domein |
| Is ingedeeld in | Referentieconcept (0..*) is ingedeeld in GEMMA-domein (0..*). Terug: GEMMA-domein omvat Referentieconcept. Afgeleid uit de bedrijfsfuncties en applicatieservices van het concept, zoals *Domeinfilter* bij een referentiecomponent; het filter op GEMMA-domein. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), *ingedeeld in*; [#146](../../bronduidingen/issues/146.md) r3 |
| Realiseert | Buitengemeentelijke voorziening (0..*) realiseert Standaard (0..*). Terug: Standaard wordt gerealiseerd door Buitengemeentelijke voorziening. De standaarden waarmee een buitengemeentelijke voorziening gegevens uitwisselt, zoals StUF HR bij het Handelsregister. Uit de GEMMA, waar de voorziening een applicatieservice realiseert die de standaard realiseert; de import vat die route samen ([Referentiearchitectuur 73](../eisen/referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren)). Hieruit komt de keuzelijst voor de aansluiting aan de kant van de voorziening ([Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)). *Andere termen:* GEMMA: Buitengemeentelijke voorziening *realiseert* Application Service *realiseert* Standaard | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (32 van de 52 voorzieningen); besluit van de redacteur, 2026-12-13 (route samengevat; een koppeling verwijst niet naar een applicatieservice) |
| Vraagt | Referentiecomponent (0..*) vraagt Standaard (0..*). Terug: Standaard wordt gevraagd door Referentiecomponent. Een referentiecomponent vraagt een standaard, verplicht of aanbevolen; dezelfde standaard kan bij de ene referentiecomponent verplicht en bij de andere aanbevolen zijn. Uit de GEMMA. *Andere termen:* Archi-model: associatie *Aanbevolen/verplicht*. Eerder in de wiki: Standaard van referentiecomponent | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Aanbod 1](../eisen/aanbod.md#1-zoeken-en-filteren-op-standaarden); besluit van de redacteur, 2026-12-03 |

#### Attributen van Vraagt

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Verbindingsrol | Of de standaard bij de referentiecomponent verplicht of aanbevolen is. | waardenlijst Verbindingsrol, 1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (`Verbindingsrol`); [Aanbod 1](../eisen/aanbod.md#1-zoeken-en-filteren-op-standaarden), [4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten) |

### Waardenlijsten in Referentiearchitectuur

| Waardenlijst en waarden | Definitie | Beheer | Bron |
|---|---|---|---|
| Applicatieservice | GEMMA-concept waarin referentieconcepten zijn ingedeeld: functionaliteit die referentiecomponenten leveren; een hiërarchie met de doelgroepen als wortel. Waarden uit de GEMMA. Een waardenlijst en geen soort referentieconcept: de catalogus gebruikt haar alleen als indeling en filter. | GEMMA | [#146](../../bronduidingen/issues/146.md) r3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Referentieconcept |
| Architectuurstatus | Status van een concept in de referentiearchitectuur: in ontwikkeling (nog geen vastgesteld onderdeel), in gebruik (vastgesteld onderdeel), einde ondersteuning (blijft beschreven, wordt niet meer aanbevolen). De catalogus neemt de waarden over uit de GEMMA (*afgeleid* uit de waarden in het model; de betekenis ter bevestiging aan de beheerder van de GEMMA, [todo](../../todo.md)). *Andere termen:* GEMMA: GEMMA status | GEMMA | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap GEMMA status; besluit van de redacteur, 2026-12-12 |
| Architectuurstatus: In ontwikkeling | Nog geen vastgesteld onderdeel van de referentiearchitectuur. | | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap GEMMA status; besluit van de redacteur, 2026-12-12 |
| Architectuurstatus: In gebruik | Vastgesteld onderdeel van de referentiearchitectuur. | | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap GEMMA status; besluit van de redacteur, 2026-12-12 |
| Architectuurstatus: Einde ondersteuning | Blijft beschreven, maar wordt niet meer aanbevolen. | | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md), eigenschap GEMMA status; besluit van de redacteur, 2026-12-12 |
| Bedrijfsfunctie | GEMMA-concept waarin referentieconcepten zijn ingedeeld: wat een gemeente doet; een hiërarchie onder de GEMMA-domeinen. Waarden uit de GEMMA. Een waardenlijst en geen soort referentieconcept: de catalogus gebruikt haar alleen als indeling en filter. | GEMMA | [#146](../../bronduidingen/issues/146.md) r3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Referentieconcept |
| Beheerstatus | Status die de beheerder van een standaard aan een versie toekent: in ontwikkeling (nog niet vastgesteld), in gebruik (een geldende versie), einde ondersteuning (geldt nog, wordt niet meer onderhouden), teruggetrokken (geldt niet meer). De catalogus neemt de waarden over uit de GEMMA; de betekenis per waarde is *afgeleid*. *Andere termen:* Eerder in de wiki: Status standaardversie | GEMMA | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); besluit van de redacteur, 2026-12-03; besluit van de redacteur, 2026-12-12 (naam) |
| Beheerstatus: In ontwikkeling | De versie is nog niet vastgesteld. | | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); besluit van de redacteur, 2026-12-03; besluit van de redacteur, 2026-12-12 (naam) |
| Beheerstatus: In gebruik | Een geldende versie. | | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); besluit van de redacteur, 2026-12-03; besluit van de redacteur, 2026-12-12 (naam) |
| Beheerstatus: Einde ondersteuning | De versie geldt nog, maar wordt niet meer onderhouden. | | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); besluit van de redacteur, 2026-12-03; besluit van de redacteur, 2026-12-12 (naam) |
| Beheerstatus: Teruggetrokken | De versie geldt niet meer. | | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); besluit van de redacteur, 2026-12-03; besluit van de redacteur, 2026-12-12 (naam) |
| Doelgroep | GEMMA-concept: ordening van applicatieservices naar de groep gebruikers, zoals inwoners en ondernemers. Waarden uit de GEMMA. *Andere termen:* GEMMA: `GEMMA subtype=Doelgroep` (wordt uitgefaseerd) | GEMMA | [#146](../../bronduidingen/issues/146.md) r3 |
| Verbindingsrol | Verplicht, aanbevolen. | GEMMA | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (`Verbindingsrol`) |
| Verbindingsrol: Verplicht | De standaard is verplicht voor de referentiecomponent. | | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (`Verbindingsrol`) |
| Verbindingsrol: Aanbevolen | De standaard is aanbevolen voor de referentiecomponent. | | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (`Verbindingsrol`) |

## Waardenlijsten

Elke waardenlijst noemt haar beheer (besluit van de redacteur, 2026-12-03). *Vast*: de waarden hebben werking in de eisen, en een wijziging is een nieuwe stand van het model. *Functioneel beheerder*: hij beheert de lijst in de catalogus en stelt de beginwaarden vast, uitgaande van de beginlijst in het model; een vaste waarde in zo'n lijst (Testrapport) verwijdert hij niet (besluit van de redacteur, 2026-12-02; [Beheren content en configuratie 23](../eisen/beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen)). *GEMMA*: de lijst volgt de GEMMA; dat zijn de lijsten die in het model bij de referentiearchitectuur horen ([Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)).

Nog open: de bevestiging van BIV-niveau, een vraag aan de product owner ([todo](../../todo.md)).

## Overzicht van alle domeinen

Alle objecttypen en relaties tussen de domeinen, zonder attributen; een keuze staat er helemaal of niet op.

![Overzicht van het GIV-Gemeenten](platen/overzicht.svg)

## Wijzigingen

Wijzigingen ten opzichte van het informatiemodel van 2026-12-08 (vrijgave `softwarecatalogus-organisatie-en-toegangsbeveiliging`). Het model werd een zuiver conceptueel model, het GIV-Gemeenten: de termen van de gebruiker, met de vastlegging apart (besluiten van de redacteur, 2026-12-10).

| Datum | Wijziging | Reden |
|---|---|---|
| 2026-12-16 | Een applicatie is geschikt voor minstens één referentiecomponent. Een dienst heeft een Leverbaarheid, met een datum als zij niet meer leverbaar is. Een hostingdienst mag er zijn zonder dat er software op draait (R4). | Zonder referentiecomponent kan geen gemeente haar gebruik van de applicatie registreren, en een aanbieder kan een hostingdienst pas kiezen als zij er is. Uit het indikken van [Aanbod](../eisen/aanbod.md#acceptatiecriteria-aanbod-vastleggen); over de leverbaarheid een besluit van de redacteur, 2026-12-16. |
| 2026-12-16 | Gebruik heeft een Toelichting om te delen, naast de interne notitie. Welke software intermediair van een koppeling kan zijn, volgt uit de GEMMA-view *Definitie intermediaircomponenten*, ook voor technologiecomponenten. | Gemeenten delen zo hun ervaring met een applicatie, dienst of koppeling, en de keuzelijst voor de intermediair komt uit de GEMMA. Besluiten van de redacteur, 2026-12-16. |
| 2026-12-16 | De registrator verandert als zijn organisatie bij het samenvoegen opgaat in een andere: dan is de resulterende organisatie de registrator. | De oude organisatie bestaat na het samenvoegen niet meer. Uit het indikken van [Organisatie](../eisen/organisatie.md#8-organisaties-samenvoegen-functioneel-beheerder-pve-65), 2026-12-16. |
| 2026-12-16 | De accountkoppeling heeft een Functie: de functie van een contactpersoon bij die organisatie, niet verplicht. | Iemand kan bij meer organisaties horen, met bij elke een andere functie. Besluit van de redacteur, 2026-12-16. |
| 2026-12-16 | Een organisatie heeft een Reden van Inactief, verplicht bij die status. Een aanbieder met registratiebeheerder Derde heeft geen contactpersoon. | De functioneel beheerder ziet de reden bij de organisatie, ook als de logging is opgeschoond. Een aanbieder die een derde registreerde, heeft nog geen accounts. Besluiten van de redacteur, 2026-12-16. |
| 2026-12-15 | De aanbodstatus van een versie is gesplitst: Softwareproduct heeft een Leverbaarheid (leverbaar, niet meer leverbaar), Softwareversie een Ondersteuningsstatus (ondersteund, einde ondersteuning); *in ontwikkeling* en *teruggetrokken* vervallen. Een dienst heeft geen prijsvorm meer, en advies is een diensttype dat altijd bij een softwareproduct of koppeling hoort (R4, R14). | Of je software nog kunt afnemen, geldt voor het product; of zij ondersteund wordt, voor de versie. Besluiten van de product owner, 2026-12-15. |
| 2026-12-15 | Samenwerkingtype heeft zeven beginwaarden: sociaal domein, archiefdienst, ambtelijke fusie en meerdere domeinen zijn toegevoegd. | De lijst noemt het werkgebied, niet de rechtsvorm; de functioneel beheerder beheert haar. Besluit van de product owner, 2026-12-15. |
| 2026-12-14 | Het model is zuiver conceptueel. Organisatietype en organisatierol zijn de specialisaties soort organisatie (Gemeente, Leverancier, Samenwerking, Community, Koepelorganisatie) en deelname (Aanbieder, Afnemer); Softwaretype is Applicatie en Systeemsoftware; Referentieconcept heeft zes soorten; Hostingdienst is een specialisatie van Dienst; Document en Overeenkomst staan in het domein [Documentatie](#documentatie). | De gebruiker zegt "een gemeente", "een aanbieder"; de soorten hebben eigen gegevens, relaties en regels. Besluiten van de redacteur, 2026-12-10 tot en met 2026-12-12. |
| 2026-12-14 | Elke relatie heeft uiteinden, kardinaliteiten en een naam als zin in beide richtingen; er zijn regels R1–R19. Namen zijn expliciet (Organisatienaam, Softwareproduct, Gebruikersaccount, Licentievorm, Ondersteunende pagina). | Een naam moet buiten zijn context te begrijpen zijn; de YAML is leidend en het Archi-model wordt niet meer bijgehouden. |
| 2026-12-14 | De pagina heet GIV-Gemeenten en bevat eis 93; elk element heeft een afbeelding op het GIV; vorm en technische gegevens staan op [Afbeelding op het GIV](afbeelding-op-het-giv.md) en [Eisen aan het logisch model](eisen-aan-het-logisch-model.md); [Begrippen](begrippen.md) vult het model alleen aan. | Het GIV-Gemeenten is conceptueel (MIM niveau 2); het logisch model maakt de leverancier. |
| 2026-12-14 | Aanspreekpunt en contactpersoon zijn één rol, Contactpersoon: Organisatie, Softwareproduct, Dienst en Gebruik *heeft contactpersoon* Gebruikersaccount (organisatie: minstens één); naam en telefoonnummer staan bij het account, een contactpersoon is zichtbaar zoals datgene waarvoor hij contactpersoon is (R8, R9, R19). | Een contactpersoon is een rol van een persoon namens een organisatie, geen object. |
| 2026-12-14 | Een koppeling heeft geen eigenaar. Koppeling is een relatieklasse op *heeft interne of externe koppeling met*, één per combinatie van kanten, richting en intermediair (R10). Een betrokken aanbieder *geeft ondersteuning aan* een koppeling met een Ondersteuningsniveau (Niet ondersteund, Werkt nu, Onderdeel van het product; R15); de koppelingstatus volgt uit gebruik en ondersteuning (R16). Nieuw objecttype [Aansluiting](#aansluiting) met Protocol, Maatwerk en ondersteunde standaardversies per kant (R17); een gebruik van een koppeling legt zelf standaardversies, protocol en maatwerk vast (R18); Buitengemeentelijke voorziening *realiseert* Standaard. | Een koppeling is gedeelde kennis: een gebruik bewijst dat zij bestaat en elke betrokken aanbieder zegt hoe hij haar ondersteunt; afnemers gebruiken op dezelfde koppeling verschillende standaarden. Besluiten van de redacteur, 2026-12-12 en 2026-12-13. |
| 2026-12-14 | Softwareproduct en Gebruik *draaien op* een hostingdienst, die de beschikbare Hostinglocatie en Jurisdictie heeft (R12, R13); een SaaS-softwareproduct zonder hostingdienst is pas onvolledig zodra de wensen Aanbod 14 en 15 zijn opgeleverd. Een afgenomen dienst is een eigen gebruik (R14), een Overeenkomst is optioneel en betreft alleen gebruiken, en *wordt gebruikt voor* is alleen verplicht bij een gebruik van een softwareproduct (R11). | Uit de analyse van de impact van het GIV-Gemeenten op de eisen; Aanbod 14 en 15 zijn wensen. Besluiten van de redacteur, 2026-12-12. |
| 2026-12-14 | Referentiecomponent heeft een BIV-referentie uit de GEMMA, naast de eigen BIV-classificatie van een gebruik; Referentieconcept heeft Definitie, Toelichting en Architectuurstatus; Standaard heeft Beheerder, URL en Toetsing; de status van een standaardversie heet Beheerstatus; een compliancy heeft geen ondersteuningsindicatie en een testrapport is een link of bestand. | De referentie van de GEMMA en de classificatie van de gemeente waren niet te onderscheiden. Besluit van de redacteur, 2026-12-12. |

## Eis uit het PvE

### 93 Gebaseerd op het informatiemodel

| Kenmerk | Waarde |
|---|---|
| PvE 93 | "De Softwarecatalogus en de Softwarecatalogus API worden gebaseerd op het informatiemodel voorzieningencatalogus" Rol en organisatie: geen. |
| Omschrijving | De catalogus, zijn formulieren, datalaag en API's gebruiken de entiteiten, relaties, attributen en waardenlijsten van het GIV-Gemeenten: hoe gemeenten het GIV (het informatiemodel voorzieningencatalogus) gebruiken. Waar het van het GIV afwijkt, is dat een bewuste keuze met een reden. De leverancier zet het om naar het GIV, breidt het GIV waar nodig uit en neemt er voor de sector gemeenten de termen, attributen en waardenlijsten in op; VNG keurt de omzetting goed. |
| Informatiemodel | Het hele GIV-Gemeenten, met de [afbeelding op het GIV](afbeelding-op-het-giv.md) en de [eisen aan het logisch model](eisen-aan-het-logisch-model.md). |
| Type | Niet-functioneel — informatiemodel |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 93](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#96](../../bronduidingen/issues/96.md) (goedgekeurd); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

- De catalogus en zijn API worden gebaseerd op het informatiemodel voorzieningencatalogus, het [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) ([PvE 93](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het ontwerp volgt een model dat op het GIV is gebaseerd, "met daarin de gewenste terminologie en een aanzet van waardenlijsten", "ook van de formulieren en API's" ([#96](../../bronduidingen/issues/96.md) r6). Dat model is het GIV-Gemeenten, voor entiteiten, relaties, attributen en waardenlijsten; het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) is een bron en wordt niet meer bijgehouden (besluit van de redacteur, 2026-12-10).
- VNG levert het GIV-Gemeenten, met per element de definitie, de attributen, de waardenlijsten en de afbeelding op het GIV.
- Elk object, elk gegeven en elke waardenlijst van de API's, de datalaag en de formulieren heeft een tegenhanger in het GIV-Gemeenten, met dezelfde naam. Buiten het model vallen het ingelezen ArchiMate-model zelf (views en hun eigenschappen, [Referentiearchitectuur 73](../eisen/referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren)), content en configuratie ([Beheren content en configuratie](../eisen/beheren-content-en-configuratie.md)), logging en gebeurtenissen, authenticatie, identificatie en historie, en de vaste eigenschappen van een exportbestand: die staan in de eisen of zijn van de opdrachtnemer.
- Elk objecttype van het GIV komt terug in het GIV-Gemeenten, of het model legt een bewuste afwijking met reden vast ([afbeelding op het GIV](afbeelding-op-het-giv.md)).
- De leverancier zet het GIV-Gemeenten om naar het GIV: per entiteit, relatie, attribuut en waardenlijst de tegenhanger in het GIV of een uitbreiding van het GIV, en de termen, attributen en waardenlijsten voor de sector gemeenten in het GIV. VNG keurt de omzetting goed. Het logische en technische model (datatypes, identificatie, historie, API-schema's, datalaag) zijn van de leverancier en volgen de omzetting.
- De leverancier gaat uit van een stand van het GIV-Gemeenten die VNG vaststelt en bij de gunning meelevert. Een latere wijziging is een nieuwe stand met een wijzigingslijst, die via het wijzigingsbeheer van het contract de bouw bereikt.
- Een afwijking van het GIV is een *bewuste afwijking*, met een reden; zo zijn het ontbreken van een KvK-nummer en het registreren van gebruik en koppelingen op het niveau van de applicatie bewuste afwijkingen ([GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md#conflicten), Conflicten 1 en 2).

**Conflicten**

- **Afwijkingen van het GIV zonder reden.** Het [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) heeft Kwetsbaarheid, Review en de rol van een aanbieder (producent, leverancier, beheerder); het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#ontbrekend-en-verbeteringen) had ze niet, en legt alleen voor de rol van een aanbieder een reden vast. Gevolg: op die punten voldoet de catalogus niet aantoonbaar aan PvE 93 ([#96](../../bronduidingen/issues/96.md), Conflicten). Reviews zijn een vraag aan de product owner ([Aanbod 18](../eisen/aanbod.md#18-dienstverleners-beoordelen)); Kwetsbaarheid komt bij de IBD-wensen (PvE 59–61, overgeslagen); de rol van een aanbieder is een bewuste afwijking van het GIV: zij volgt uit *is eigenaar van* en uit het diensttype van de diensten die de aanbieder aanbiedt ([Aanbieder](#aanbieder); besluit van de redacteur, 2026-12-03).

**Open vragen**

Geen.
