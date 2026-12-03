---
id: softwarecatalogus-archi-2026-12-03b
type: bronduiding
model: Softwarecatalogus (Archi-model)
datum: 2026-12-03
status: concept
pve:
- '93'
raakt_ook:
- '3'
- '4'
- '5'
- '6'
- '7'
- '10'
- '12'
- '14'
- '15'
- '16'
- '30'
- '36'
- '39'
- '40'
- '41'
- '45'
- '46'
- '50'
- '53'
- '55'
- '63'
- '67'
- '70'
- '72'
- '78'
- '79'
- '83'
- '86'
- '104'
- '105'
- '106'
- '107'
bijgewerkt: 2026-12-03
---

# Archi-model Softwarecatalogus, werkbestand 2026-12-03 (tweede stand)

Bron: [origineel (archimate)](../../bronnen/modellen/softwarecatalogus-archi-2026-12-03b/softwarecatalogus.archimate) · [omzetting (json)](../../bronnen/modellen/softwarecatalogus-archi-2026-12-03b/softwarecatalogus.json) · [manifest](../../bronnen/modellen/softwarecatalogus-archi-2026-12-03b/manifest.json) · [GitHub](https://github.com/VNG-Realisatie/Softwarecatalogus-Archi-repository) · [gepubliceerde views](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/)

## Kern

Het Archi-model bevat het informatiemodel van de vernieuwde catalogus met de gemeentelijke blik: de view *Informatiemodel Softwarecatalogus gemeenten* en de drie views per informatiedomein (aanbod en gebruik, organisatie, referentiearchitectuur). Het is gemaakt "op basis van het informatiemodel Voorzieningencatalogus" ([#96](../issues/96.md) r6), dus het [GIV](2022-alliantie-giv-cim-swc-0-99.md), en het [document Registratie van organisaties](../documenten/registratie-van-organisaties-0.1.md) verwijst ernaar voor het informatiedomein organisatie. Het vult het GIV aan met wat het PvE vraagt en het GIV niet heeft: licentie, cloudmodel, hostinglocatie, diensten met een diensttype (ook hosting), contactpersonen per softwarepakket, documenten en overeenkomsten, en koppelingen met richting, protocol en intermediair. De grootste modelkeuze is dat gebruik en koppelingen over *software* gaan, niet over een versie. Deze stand verwerkt de besluiten van de redacteur over de todo *Archi-model aanpassen* (2026-12-02 en 2026-12-03): onder meer Module heet Software, Product vervalt, een account heeft per organisatie een accountkoppeling met gebruikersrollen, en de eisen 104–107 staan in het model.

## Inhoud

Vindplaats: de views en elementen in het origineel (archimate). De omzetting (json) bevat de elementen en relaties, maar niet de views; een view wordt genoemd met haar naam.

### Wijzigingen ten opzichte van het GIV (aanvullend)

De documentatie van de view *Informatiemodel Softwarecatalogus gemeenten* noemt zelf drie wijzigingen: "Relatie Dienst (voorzieningaanbod) omvat Dienst"; "GEMMA Buitengemeentelijke voorziening toegevoegd. In de implementatie zouden deze ingelezen kunnen worden als voorziening van type=buitengemeentelijk"; en "naamgeving gericht op gemeenten". Verder: "Verklaring kan toegevoegd worden aan ieder object van Informatiedomein Aanbod" (in het model heet de verklaring nu Document).

| Archi-model (gemeenten) | GIV | Definitie in het Archi-model |
|---|---|---|
| Software, met Softwareversie | Voorziening, Voorzieningversie | "Applicatie of systeemsoftware die een aanbieder als eenheid aanbiedt; kan andere software omvatten (suite)."; "Software heeft minimaal één versie (default de 'actuele versie')." |
| Dienst (voorzieningaanbod) | Voorzieningaanbod | "Een afgebakende prestatie van een persoon of organisatie (de dienstverlener), die voorziet in een behoefte van haar omgeving" |
| Gebruik (voorzieninggebruik) | Voorzieninggebruik | "Feitelijke afname of inzet van een product" |
| Aanbieder, Afnemer | Leveranciers-, Gebruikersorganisatie | specialisaties van Organisatie; bij Aanbieder: "De rol van een aanbieder (producent, leverancier, beheerder in het GIV) volgt uit is eigenaar van en uit het diensttype van de diensten die zij aanbiedt; bewuste afwijking van het GIV." |
| Organisatie | Organisatie | "Rechtspersoon die diensten of applicaties aanbiedt of gebruikt. Uitzondering is de community, dit hoeft geen rechtspersoon" |
| Overeenkomst (Contract) | Contract | "Bindende afspraak tussen aanbieder en afnemer over rechten en verplichtingen met betrekking tot levering en gebruik van een product" |
| Account (Gebruikersaccount), *behoort tot* Organisatie met Gebruikersrol | Gebruikersaccount, Gebruikersrol (relatieklasse) | "De verbinding tussen een account en een organisatie, met de gebruikersrollen die voor die organisatie zijn toegekend (één of meer)." |
| Koppeling | Koppeling (subtype van Voorziening) | eigen object, niet langer een voorziening |

### Aanbod (view *Informatiedomein aanbod en gebruik*)

- Een **Aanbieder** *is eigenaar van* software, diensten en koppelingen; een **Afnemer** *is eigenaar van* een koppeling die zij zelf realiseerde ("Een afnemer die een koppeling zelf realiseerde."). Software, een dienst en een koppeling zijn *geregistreerd door* een organisatie. Een aanbieder *biedt aan voor* een of meer sectoren.
- **Software** heeft de specialisaties **Applicatie** en **Systeemsoftware** (*is een*), een **Licentie** ("open source (GPL, EUPL, ..)", "gesloten", met licentienaam en verwijzing), *wordt geleverd als* een **Cloud dienstverleningsmodel** (On-premises/self managed, IaaS, PaaS, SaaS), *heeft waardenlijst* **Hostinglocatie** en **Jurisdictie** (elk EU of US), en een contactpersoon. Software kan andere software *omvatten* ("Een suite omvat meerdere applicaties").
- **Softwareversie** maakt deel uit van software en heeft een **Aanbodstatus**, "Met de datum waarop de status inging": in ontwikkeling, in gebruik, einde ondersteuning, teruggetrokken.
- **Dienst** wordt aangeboden *voor* software ("Een dienst die voor de software wordt aangeboden, ook de hostingdienst waarop zij draait.") of een koppeling, heeft een **Diensttype** en een contactpersoon. Diensttypen: functioneel beheer, applicatiebeheer, technisch beheer, implementatieondersteuning, opleidingen, licentiereseller, consultancy/advies, informatiebeveiliging, helpdesk en support, en hosting ("de infrastructuur waarop software draait").
- **Compliancy** — "Software ondersteunt een standaardversie, met een ondersteuningsindicatie en een testrapport als document"; software *is compliant*, met een `ondersteuningIndicatie` (true/false).
- **Document** — "Document over een organisatie, software, dienst, compliancy of gebruik, zoals een verklaring, certificaat, testrapport of architectuurplaat", met documenteigenschappen (naam, toelichting, datum, auteur) en een **Documenttype**: ISO-certificering (betreft organisatie), DPIA (gebruik of aanbod), AI-verklaring (gebruik of aanbod), testrapport (betreft compliancy), leveringsvoorwaarden, overig.
- **Overeenkomst** heeft een **Overeenkomsttype** (gebruiksrecht, abonnement, verwerkersovereenkomst) en *betreft* een dienst, software of gebruik; aanbieder en afnemer *sluiten* haar.

### Gebruik

- Een **Afnemer** *registreert* een gebruik, of *registreert voor deelnemer* een gebruik (een samenwerking voor haar gemeenten). Een gebruik is *van* software, een dienst of een koppeling, en optioneel *met versie* een softwareversie. Bij *van* een dienst: "Ook de hostingdienst waarop het gebruikte pakket draait." Een gebruik kan *geregistreerd door* een andere organisatie zijn: "Een aanbieder stelt een gebruik voor dat de afnemer bevestigt of afwijst (PvE 8)."
- Een gebruik heeft een **Gebruiksstatus** met datum (gepland, in productie, uit te faseren, uitgefaseerd), een **BIV-classificatie** (beschikbaarheid, integriteit, vertrouwelijkheid), een **IBP-risicoanalyse** (risico, maatregel) en een contactpersoon, *wordt afgenomen als* een cloud dienstverleningsmodel, en is *gebruikt voor* referentieconcepten (referentiecomponenten, technologiecomponenten).

### Koppelingen

- Een **Koppeling** is intern (*interne koppeling*, tussen twee softwarepakketten) of extern (*externe koppeling*, tussen een softwarepakket en een **Buitengemeentelijke voorziening** zoals BAG of BRP); **Koppelingtype**: intern, extern.
- Een koppeling heeft een **Richting gegevensuitwisseling** (links, rechts, links en rechts), een **Protocol** (file-transfer, API, webservice), een aanbodstatus met datum, en kan *gerealiseerd zijn met intermediair* een softwarepakket. Toelichting: "Intermediair zijn voorzieningen met een applicatie geschikt voor referentiecomponent - gemeentelijke servicebus - datadistributie - gegevensmagazijn". De view *Definitie intermediaircomponenten* legt vast welke referentiecomponenten intermediair kunnen zijn (onder meer Gemeentelijke servicebuscomponent, Gegevensdistributiecomponent).
- Een **Standaardversie** *implementeert* een koppeling: "Wie de koppeling registreerde of er eigenaar van is, legt vast op welke standaardversie zij is gerealiseerd."
- Een **Bedrijfsobject (afgeleid van GGM)** (AdresseerbaarObject, Natuurlijk persoon, Zaak, Document) is *gegevensuitwisseling van* een koppeling en wordt *beheerd of geraadpleegd* door een applicatie.

### Organisatie (view *Informatiedomein organisatie*)

- **Organisatie** heeft een **Organisatietype** (Gemeente, Leverancier, Samenwerking, Community, Koepelorganisatie), bij een samenwerking een **Samenwerkingtype** (belastingsamenwerking, ICT-samenwerking, omgevingsdienst), **Contactgegevens organisatie** ("website, e-mail en telefoonnummer") en een sector. Een organisatie *is deelnemer van* en *is lid van* een andere organisatie, en kan *geregistreerd door* een andere organisatie zijn: "Een gebruik-beheerder registreert een ontbrekende aanbieder (PvE 67)."
- Een **Account** *behoort tot* een of meer organisaties; die relatie (de accountkoppeling in het informatiemodel) heeft "de gebruikersrollen die voor die organisatie zijn toegekend", met de waardenlijst **Gebruikersrol**: aanbod-beheerder, gebruik-beheerder, gebruik-raadpleger, functioneel beheerder, VNG-raadpleger. Een account *heeft* een **Contactpersoon** met `isAanspreekpunt` (ja, nee). Een contactpersoon hoort bij software, een dienst of een gebruik.
- Er is geen KvK-nummer of ander extern nummer.

### Referentiearchitectuur (view *Informatiedomein referentiearchitectuur*)

- Een **Referentieconcept** komt *uit* een referentiearchitectuur (bij een sector), "Ingedeeld in applicatieservices, bedrijfsfuncties, GEMMA-domeinen". Specialisaties: **Referentiecomponent** (*geschikt voor* een applicatie), **Technologiecomponent** (*geschikt voor* systeemsoftware) en Bedrijfsobject.
- **GEMMA-domein** — "Groepering van bedrijfsfuncties uit de GEMMA: de top van hun hiërarchie; een eigen filter in de catalogus." Het hoort bij een referentiearchitectuur; een referentieconcept is erin *ingedeeld*: "Afgeleide relatie, zoals Domeinfilter in het voorbeeld (VTH-component)."
- Een referentiecomponent heeft een associatie *Aanbevolen/verplicht* met een **Standaard**: de Verbindingsrol uit de GEMMA.
- Standaard met haar Standaardversies, Cloud dienstverleningsmodel en Buitengemeentelijke voorziening horen bij de referentiearchitectuur: ze komen uit de GEMMA.
- De view *Cloud dienstverleningsmodel* legt per model vast welke lagen de aanbieder beheert en welke de gemeente, met een toelichting per keuze (bijvoorbeeld "Kies SaaS als je snel en efficiënt gebruik wilt maken van standaardoplossingen met minimale beheerlast").

### API's

Vindplaats: de views *Softwarecatalogus Pakket van Eisen*, *Aanbod*, *Gebruik* en *Softwarecatalogus Non-functionals*, en de map *Softwarecatalogus pakket van eisen*.

- **Vier API's naast de schermen.** De view *Softwarecatalogus Pakket van Eisen* (documentatie: "Overzicht van eisen en wensen voor vernieuwing Softwarecatalogus") heeft de applicatie-interfaces *Raadplegen aanbod API*, *Raadplegen gebruik API*, *Registreren aanbod API* en *Registreren gebruik API*, en het applicatiecomponent *Externe toepassing*. De applicatieservice *Raadplegen aanbod* bedient de *Raadplegen aanbod API*, *Raadplegen gebruik* de *Raadplegen gebruik API*; alle vier API's bedienen de *Externe toepassing*, die met de rol *Ontwikkelaar* is verbonden. In de views *Aanbod* en *Gebruik* staat dezelfde relatie voor het raadplegen.
- **Ontwikkelaar van een geïnteresseerde organisatie.** De actor *Geïnteresseerde organisatie* is toegewezen aan de rol *Ontwikkelaar*, zoals in de kolommen Rol en Organisatie van PvE 104–107.
- **Eén Softwarecatalogus API.** De *Softwarecatalogus API* omvat de vier API's, gegroepeerd in een *Aanbod API* en een *Gebruik API*, en een *Organisatie API*; de *ArchiMate API* voor de referentiearchitectuur (PvE 74) staat ernaast. Beide realiseren de beperking *Open API standaard*.
- **Eisen 86, 93 en 104–107.** De view *Softwarecatalogus Non-functionals* heeft de eisen *NL API strategie standaarden* (ReqID 86, groep API) en *Gebruik informatiemodel voorzieningencatalogus* (ReqID 93, groep Informatiemodel), met de tekst van het PvE. De eisen 104–107 staan in de map met eisen, met de naam en tekst van het PvE, prioriteit Eis en functionaliteitgroep API; elke eis wordt *gerealiseerd* door haar API (104 Raadplegen aanbod API, 105 Raadplegen gebruik API, 106 Registreren aanbod API, 107 Registreren gebruik API). Op een view staan ze niet; een view met de scheiding van datalaag en serviceslaag is niet nodig (besluit van de redacteur, 2026-12-03).

### AMEFF-export van de huidige catalogus (PvE 72)

De views *Softwarecatalogus modellering pakketten* en *Softwarecatalogus modellering koppelingen* beschrijven de ArchiMate-export van de huidige catalogus, per element met de eigenschappen in het exportbestand:

- **Pakket** en **Pakketversie** als applicatiecomponent; een pakketversie *is geschikt voor* referentiecomponenten en applicatieservices (opgave van de leverancier), *wordt gebruikt voor* referentiecomponenten en applicatieservices (opgave van de gemeente), en *ondersteunt* standaardversies. Eigenschappen: GUID, naam, versieaanduiding, voor de leverancier de status (in ontwikkeling, in test, distributie, einde ondersteuning) met data en de ondersteunde technologie; voor de gemeente extern pakket (ja/nee), gebruiksstatus (gepland, in productie, uit te faseren, uitgefaseerd), datum en mutatiedatum.
- **Gemeente**, **Samenwerkingsverband** (*heeft deelnemers* gemeenten) en **Leverancier** als actor; pakket *gebruikt door* en *heeft klant* gemeente of samenwerking.
- **Koppeling** als flow-relatie, binnengemeentelijk (tussen pakketversies) of buitengemeentelijk (naar een buitengemeentelijke component), met naam, toelichting, datum, intermediair, richting (left_to_right, right_to_left, bidirection), type (norm, custom, unknown), standaardversie, status en transportprotocol (Message Queue, Webservices, Upload naar portaal, Digikoppeling-WUS, Digikoppeling-grote-berichten, Digikoppeling-ebMS, Database koppeling, Bestandsoverdracht).

### AMEFF-export, in ontwikkeling (map *5. AMEFF export*)

De map *5. AMEFF export* werkt de export van de nieuwe catalogus uit (PvE 72), in de termen van het informatiemodel; zij is in ontwikkeling. Elke view noemt in haar documentatie de voor- en nadelen. Vier varianten staan in de submap *Archief* (epic aanbod, epic gebruik, aanbod en gebruik - één organisatie, aanbod en gebruik - relatie met afnemer); actief zijn de epics organisatie en referentiearchitectuur en de variant met expliciete scheiding van aanbod en gebruik, in de views *gebruik 1 gemeente* en *gebruik meerdere gemeenten*, Hun documentatie begint met "Gekozen variant (besluit 2026-12-03)" en "wordt gebruikt voor is een specialisatie"; die van *gebruik 1 gemeente*: "Deze view toont de export voor één afnemer: het aanbod dat zij gebruikt, en haar gebruik als eigen elementen met haar naam als postfix, zoals Applicatie (<naam afnemer>)".

- **Per informatiedomein:** *AMEFF export epic referentiearchitectuur* (referentiecomponent, technologiecomponent, bedrijfsobject, standaardversie, cloud dienstverleningsmodel, buitengemeentelijke voorziening), *AMEFF export epic organisatie* (gemeente, samenwerking, leverancier en community in de rol van aanbieder of afnemer, die *behoren tot* een sector, met deelnemers en, bij een community, leden (*is lid van*); groep "Opnemen in AMEFF export"), *AMEFF export epic aanbod* ("geschikt voor analyses" van het volledige aanbod) en *AMEFF export epic gebruik* (gebruik "zonder expliciet aanbod").
- **Varianten voor aanbod en gebruik van één organisatie** (de eerste twee in *Archief*): *AMEFF export epic aanbod en gebruik - één organisatie* (het gebruik impliciet, door het gebruikte deel van het aanbod op te nemen: "simpel", maar "niet geschikt voor meerdere organisaties"), *AMEFF export epic aanbod en gebruik - relatie met afnemer* (het gebruik als relaties: "staat dicht bij informatiemodel", "geschikt voor meerdere organisatie", maar "complex om mee te modelleren"), *AMEFF export gebruik 1 gemeente* en *AMEFF export gebruik meerdere gemeenten* ("expliciete scheiding en registratie van aanbod en gebruik", met dubbele relaties en namen met de organisatienaam als postfix).
- **Elementen en relaties** (variant *gebruik 1 gemeente*): applicatie en applicatieversie, systeemsoftware en systeemsoftware-versie, dienst, intermediair; *is geschikt voor* en *wordt gebruikt voor* (specialisatie) een referentiecomponent of technologiecomponent, *ondersteunt* een standaardversie, *wordt geleverd als* en *wordt afgenomen als* een cloud dienstverleningsmodel, *is eigenaar van*, *is afnemer van*, en koppelingen als flow: "interne koppeling aanbod" tussen applicaties en "externe koppeling aanbod" met een buitengemeentelijke voorziening; "interne koppeling heeft dezelfde relaties met intermediair en standaard als de externe koppeing".
- **Afspraken in notities:** "De export voor een organisatie bevat uitsluitend de referentiearchitectuur die hoort bij de sector waartoe die organisatie behoort." (epic referentiearchitectuur); "Een AMEFF bestand van een samenwerking bevat zowel de gebruiksrelaties van de samenwerking als die van de deelnemers." (relatie met afnemer); "Nog te bepalen hoe 'wordt gebruikt voor' gemodelleerd wordt", met als "Huidige oplossing ... de specialisatie-relatie" (relatie met afnemer, in *Archief*).

### Overige inhoud

- **Alliantiemodel** (map en views *BOM*, *BOM met bronnen*): het bedrijfsobjectmodel van de Alliantie dat aan het GIV voorafging, met per begrip de *Voorstel SWC definitie* en de vergelijking met GEMMA, FORA, WILMA en NORA, en mogelijke externe bronnen (CMDB-registratie, contractadministratie, MITRE, IRPA, Forum Standaardisatie). Een aantekening bij Review: "Een review (of recensie) kan extern gemodelleerd worden, waarmee we aangeven dat dit geen functionaliteit is om zelf in te voozien".
- **Wizards** (views *Wizard applicatie*, *Wizard koppeling*, *Wizard dienst*): de stappen van het registreren voor aanbod- en gebruik-beheerder. Bij een applicatie: applicatie selecteren of toevoegen, leverancier selecteren of nieuw toevoegen, applicatie-informatie, versie, hosting en licentie, referentiecomponenten, standaarden, koppelingen, gebruiksinformatie, deelnemers (alleen voor samenwerkingen), controleren, publiceren, en "Applicatie namens leverancier publiceren". Koppeling en dienst volgen hetzelfde patroon. De wizards beginnen op het dashboard van de gebruik-beheerder (gebeurtenissen *Dashboard Applicatie toevoegen*, *Dashboard Dienst toevoegen*, *Dashboard Koppeling toevoegen*); zie [#26](../issues/26.md) (beginschermen) en [#29](../issues/29.md) (toelichtende teksten).
- **Eisen**: de 69 PvE-eisen met prioriteit Eis, met dezelfde tekst als het PvE, gekoppeld aan applicatieservices per functionaliteit.
- **GEMMA-elementen**: referentiecomponenten, applicatieservices, standaarden en technologiecomponenten, gesynchroniseerd uit de GEMMA (eigenschap *Latest Sync Date*), bij 44 referentiecomponenten met een BIV-classificatie en BBN-niveau.

## Inzichten

- **Gebruik en koppelingen op het niveau van software.** Een gebruik is *van* software, *met versie* is optioneel; een koppeling verbindt softwarepakketten. Dit volgt PvE 40: "registreren op versies geeft veel beheer en weinig extra inzicht". *Afgeleid:* een gemeente hoeft bij een upgrade niets te wijzigen; wie de versie wil vastleggen, kan dat.
- **Een koppeling is een object met een eigenaar, geen voorziening.** Ze kan van een aanbieder zijn of van een afnemer die haar zelf realiseerde, een dienst kan ervoor worden aangeboden, en een gebruik kan erover gaan. *Afgeleid:* dezelfde koppeling kan door een leverancier worden aangeboden en door gemeenten worden geregistreerd als gebruikt; dat maakt kennisdeling over koppelingen mogelijk (PvE 40, 41).
- **Registreren namens een ander.** *Geregistreerd door* staat los van *is eigenaar van*, en leest van het geregistreerde object naar de organisatie. *Afgeleid:* dit is de modelbasis voor PvE 6 (de aanbieder ziet wat gemeenten onder zijn naam registreerden en neemt het over), 8 (een aanbieder stelt een gebruik voor), 10 (een gemeente voert een ontbrekend softwarepakket op namens de aanbieder) en 67 (een gemeente registreert een ontbrekende aanbieder), en voor "Applicatie namens leverancier publiceren" in de wizard.
- **Diensten zijn een tweede soort aanbod.** Met diensttypen en de relatie *aanbieden voor* software kan een andere organisatie dan de eigenaar diensten bij een softwarepakket aanbieden (PvE 12, 16, 17). Het GIV legde de rol in het aanbod vast (producent, leverancier, beheerder); het Archi-model maakt van het aanbod een dienst met een type, en documenteert dat als bewuste afwijking van het GIV.
- **Hosting is een eigenschap van software, de hoster biedt een dienst.** Cloudmodel, hostinglocatie en jurisdictie zitten bij de software, met waarden uit de GEMMA. Dit volgt de conclusie dat hosting "net als een applicatie, een voorziening is", met de definities van de cloudservicemodellen uit de GEMMA ([#38](../issues/38.md) r9); het model laat hosting als eigen voorziening varen. De organisatie die host, biedt een dienst met diensttype hosting aan voor de software, en een gebruik kan *van* die dienst zijn. *Afgeleid:* PvE 7 (on-premise of cloud) wordt een keuze uit het Cloud dienstverleningsmodel, PvE 14 en 15 (cloudprovider, waar het draait) een hostingdienst bij de software en bij het gebruik.
- **Contactpersoon tussen account en object.** Een contactpersoon hoort bij een account en wordt aan software, een dienst of een gebruik gekoppeld; `isAanspreekpunt` maakt hem het aanspreekpunt van de organisatie. *Afgeleid:* dat dekt PvE 3 en 70 (contactpersonen per pakket) en de scheiding tussen aanspreekpunt en contactpersoon die het document Registratie van organisaties openlaat.
- **Documenten generiek.** Eén Document met een type, te hangen aan een organisatie, elk aanbodobject, een compliancy of een gebruik, dekt PvE 53 en 55 (verwerkersovereenkomst, TPM, DPIA, pentest) en het testrapport bij compliancy (PvE 4).
- **Rollen per organisatie.** Met de relatie *behoort tot* tussen account en organisatie (de accountkoppeling) heeft een account per organisatie eigen gebruikersrollen, zoals de relatieklasse Gebruikersrol in het GIV. *Afgeleid:* één persoon kan bij een leverancier aanbod-beheerder zijn en bij een gemeente gebruik-raadpleger (PvE 83).
- **De huidige export als vertrekpunt.** De beschrijving van de AMEFF-export van de huidige catalogus is de concrete inhoud van PvE 72 en van de data-migratie (PvE 30): welke elementen, relaties en eigenschappen er nu zijn. *Afgeleid:* de nieuwe export moet minstens deze informatie leveren, in de termen van het nieuwe model. De migratie zet de elementen om naar het nieuwe model; een besluitnemer gebruikte daarvoor al de termen van het model ([#23](../issues/23.md) r19). De applicatieservice Data-migratie *bedient* Aanbod, Gebruik, Organisatie en Toegangsbeveiliging: ook accounts gaan mee ([#23](../issues/23.md), Inzichten).

## Conflicten

Een voorstel is het oordeel van de AI, geen besluit; het blijft een open vraag tot de redacteur beslist.

**1. Organisatietypen.** Het Archi-model kent vier typen (Gemeente, Leverancier, Samenwerking, Community); het [document Registratie van organisaties](../documenten/registratie-van-organisaties-0.1.md) vijf, met *Vereniging of stichting* (§2). Besluit van de redacteur (2026-12-01): het Archi-model is leidend; vereniging en stichting zijn rechtsvormen van een community of samenwerking, net als de gemeenschappelijke regeling, en geen organisatietype. Het document is vervangen door de [specificatie Organisatie](../../specificaties/organisatie.md) (besluit van de redacteur, 2026-12-03).

**2. Contactgegevens van een organisatie.** Het model noemt website, e-mail en telefoonnummer; het document maakt website en algemeen e-mailadres verplicht en noemt geen telefoonnummer (§4). Het Archi-model is leidend (besluit van de redacteur, 2026-12-01): het telefoonnummer is een contactgegeven; de verplichtheid is een vraag aan de product owner ([todo](../../todo.md), *Verplichte gegevens*).

**3. Rollen.** Opgelost sinds de eerste stand van 2026-12-03. In de stand van 2026-11-26 hoorde een rol bij het account, met de waarden Aanbodbeheerder, Gebruikbeheerder en CISO, "en meer"; zo kon één account niet bij verschillende organisaties een verschillende rol hebben (PvE 83). Het model volgt nu het GIV en het [document Gebruikers en autorisatie](../documenten/gebruikers-en-autorisatie-2026-11-26.md): een accountkoppeling per organisatie met de vijf gebruikersrollen, sinds deze stand een relatie *behoort tot* in plaats van een data-object (besluit van de redacteur, 2026-12-03) van de specificaties (besluiten van de redacteur, 2026-12-01 en 2026-12-02). CISO en IBD-beheerder komen bij de IBD-wensen.

**4. Reviews.** Het GIV heeft een Review; het informatiemodel van gemeenten niet, en de aantekening in het Alliantiemodel noemt reviews iets om extern te organiseren. PvE 18 en 46 (Wens) vragen ratings en testimonials. *Voorstel (open vraag):* vastleggen of reviews in scope zijn; zo niet, dan zijn PvE 18 en 46 vervallen, met besluit.

**5. Statussen van versies.** De aanbodstatus van een softwareversie gebruikt de statussen van GEMMA-standaardversies (in ontwikkeling, in gebruik, einde ondersteuning, teruggetrokken); de huidige export kent in ontwikkeling, in test, distributie, einde ondersteuning, en het GIV alleen productiedatum en einddatum van ondersteuning. Geen tegenspraak in de eis, wel in de waarden. *Voorstel:* de waarden van het model volgen en voor de migratie (PvE 30) een omzetting vastleggen.

**Afwijkingen van het GIV.** Het KvK-nummer en de versie als drager van gebruik en koppelingen zijn *bewuste afwijkingen van het GIV*, met reden: zie het [GIV](2022-alliantie-giv-cim-swc-0-99.md), Conflicten 1 en 2. Het weglaten van de Leveranciersroltypelijst is een bewuste afwijking, en het model zegt het nu zelf bij Aanbieder (besluit van de redacteur, 2026-12-03): de rol van een aanbieder volgt uit *is eigenaar van* en uit het diensttype. Het weglaten van Kwetsbaarheid en Review heeft in het model geen reden en is een open vraag (zie hieronder).

## Ontbrekend en verbeteringen

- **Afwijkingen zonder reden.** Het informatiemodel van gemeenten mist Kwetsbaarheid (PvE 59–61) en Review (PvE 18, 46) uit het GIV. *Voorstel:* per afwijking vastleggen of ze bewust is, met reden, of dat het begrip terugkomt. De rol van een aanbieder is een bewuste afwijking (besluit van de redacteur, 2026-12-03, zie hierboven).
- **Attributen.** Het model noemt objecten en waardenlijsten, maar zelden attributen, verplichtheid of kardinaliteit (uitgezonderd het document en de huidige export). Besluit van de redacteur (2026-12-02): dat hoeft niet; het model is conceptueel, en de gegevens, waarden en kardinaliteiten staan in [Informatiemodel](../../specificaties/informatiemodel.md).
- **Protocollen.** Het Protocol van een koppeling (file-transfer, API, webservice) en het transportprotocol van de huidige export (onder meer Digikoppeling-varianten) zijn niet op elkaar afgestemd; de omzetting staat in de todo van de data-migratie ([todo](../../todo.md)).
- **Waardenlijsten afgekapt.** Documenttype, Overeenkomsttype en enkele andere lijsten eindigen op "...". De waarden staan in [Informatiemodel](../../specificaties/informatiemodel.md), met per lijst of hij vast is of door functioneel beheer te beheren (PvE 23, 25).
- **Hostinglocatie en jurisdictie.** Het model noemt alleen EU en US; [Informatiemodel](../../specificaties/informatiemodel.md) heeft Nederland, overige EU, VS en overig buiten EU (besluit van de redacteur, 2026-12-02). Waarden horen in het informatiemodel, niet in het conceptuele model.
- **Gepubliceerde views.** De issues verwijzen naar views op de publicatiesite (zoals *Informatiemodel en terminologie*, [#96](../issues/96.md) r6) die in dit werkbestand een andere naam hebben of ontbreken. De momentopname geldt; de publicatiesite kan ouder zijn.

## Verantwoording

Status **concept**: informatiemodel met de gemeentelijke blik bovenop het GIV, telt als een uitwerkingsdocument. Werkbestand van 2026-12-03 18:15, gelijk aan de gepushte commit 861699db in de Archi-repository (manifest); modeleigenschap *Publiceren: Niet*. Deze stand volgt op de [eerste stand van 2026-12-03](../../bronnen/modellen/softwarecatalogus-archi-2026-12-03/manifest.json) en verwerkt de laatste punten van de todo *Archi-model aanpassen*, door de redacteur in Archi uitgevoerd: *Standaard van referentiecomponent* (associatie *Aanbevolen/verplicht*), de namen in de AMEFF-export, *is lid van* tussen organisaties en de documentatie van Gebruik *van* Dienst; daarnaast is de Accountkoppeling geen data-object meer maar de relatie *behoort tot* van Account naar Organisatie. De vergelijking van de twee omzettingen klopt met de besluiten; de todo heeft geen open punten meer. Overgenomen: de informatiemodelviews (*Informatiemodel Softwarecatalogus gemeenten*, de drie views *Informatiedomein*), de API's en eisen in de views over het PvE (de interfaces, niet hun uitwerking in de realisatie), de wizards, de *Cloud dienstverleningsmodel*, *Definitie intermediaircomponenten* de beschrijving van de huidige AMEFF-export en de map *5. AMEFF export* (besluit van de redacteur, 2026-12-02: die map bepaalt de inhoud van de nieuwe export, niet de pagina op GEMMA Online, die de export van de huidige catalogus beschrijft). Kort genoemd: het Alliantiemodel (voorloper van het GIV, dat zelf baseline is), de PvE-eisen (gelijk aan het PvE) en de GEMMA-elementen (het [GEMMA-model](2026-vng-gemma-2026-10-02.md) is daarvoor de referentie). Niet overgenomen: de realisatie van toen (de views over hosting, DevOps, Nextcloud, Open Registers, OpenCatalogi, de technische architectuur en de eigenaren), conform de regels voor de bronduiding. Persoonsnamen in de documentatie van het Alliantiemodel zijn weggelaten. Van de GitHub-issues die naar het model verwijzen, zijn [#4](../issues/4.md), [#14](../issues/14.md), [#36](../issues/36.md), [#37](../issues/37.md), [#38](../issues/38.md) en [#96](../issues/96.md) beoordeeld; [#114](../issues/114.md) is vervallen.
