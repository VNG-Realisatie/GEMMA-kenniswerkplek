---
id: api
type: specificaties
functiegebied: API
pve:
- '86'
- '104'
- '105'
- '106'
- '107'
bijgewerkt: 2026-12-17
---

# API

Specificaties voor de niet-functionele eis *API* (86) en de functionaliteitgroep *API's* (104–107) van het PvE. Eis 86 is de technische norm voor elke API van de catalogus; 104–107 zeggen welke gegevens externe toepassingen via een API lezen of schrijven. Uitleg: [Leeswijzer](../leeswijzer.md). De eis *Informatiemodel* (93) staat in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#93-gebaseerd-op-het-informatiemodel).

Elders: de ArchiMate-API in [Referentiearchitectuur 74](referentiearchitectuur.md#74-gemma-concepten-ontsluiten), het uitwisselen met een CMDB in [Gebruik 44](gebruik.md#44-gegevens-uitwisselen-met-externe-bronnen), en wat een gebruiker in het scherm mag zien en doen bij [Aanbod](aanbod.md), [Gebruik](gebruik.md), [Organisatie](organisatie.md) en [Toegangsbeveiliging](toegangsbeveiliging.md).

## Proces

Swimlane van het werken met de API's, met per taak de PvE-eis. Bron van de plaat: [api-proces.bpmn](../processen/api-proces.bpmn). De *Externe toepassing* is een toepassing buiten de catalogus, zoals een CMDB of de productcatalogus van een aanbieder; hoe zij een autorisatie krijgt, is nog niet beslist ([105](#105-het-gebruik-lezen-via-een-besloten-api)). De applicatie Softwarecatalogus gebruikt dezelfde API's ([86](#86-api-first-volgens-de-nl-api-strategie)).

![Swimlane: API](../processen/api-proces.svg)

## Bronnen

Wat elke bron hier levert (zie de [Leeswijzer](../leeswijzer.md#bronnen)):

- [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis): de vier API's van 104–107 als interfaces van de catalogus, met een *Externe toepassing* van een *Ontwikkelaar*, en de eisen 86 en 93, maar niet 104–107.
- [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md): wat de API's leveren en ontvangen. Het [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) is het model waarop PvE 93 de catalogus baseert; het GIV-Gemeenten wijkt er bewust van af waar gemeenten eigen keuzes maken.
- [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md): kent de standaarden van PvE 86 niet.
- [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (concept): de afscherming van gegevens geldt ook voor API's (§6.3); de autorisatiematrix (§12, voorlopig) heeft één regel voor de API's.
- Geen document werkt de API's uit; de issues vullen aan waar het model zwijgt. Alle vier de API's zijn een eis, want ze scheiden de datalaag van de serviceslaag en de catalogus gebruikt ze zelf ([86](#86-api-first-volgens-de-nl-api-strategie)); het PvE gaf 105 als Wens en 106 en 107 als *Could have*.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [86](#86-api-first-volgens-de-nl-api-strategie) | API-first volgens de NL API-strategie | Standaarden | Eis | aanvullend | voorgesteld |
| [104](#104-het-aanbod-lezen-via-een-publieke-api) | Het aanbod lezen via een publieke API | Raadplegen aanbod API | Eis | aanvullend | voorgesteld |
| [105](#105-het-gebruik-lezen-via-een-besloten-api) | Het gebruik lezen via een besloten API | Raadplegen gebruik API | Eis | gewijzigd | voorgesteld |
| [106](#106-aanbod-registreren-via-een-besloten-api) | Aanbod registreren via een besloten API | Registreren aanbod API | Eis | gewijzigd | voorgesteld |
| [107](#107-gebruik-registreren-via-een-besloten-api) | Gebruik registreren via een besloten API | Registreren gebruik API | Eis | gewijzigd | voorgesteld |

Hoe de issues van deze eisen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../../docs/issues.md); die pagina is geen onderdeel van de specificatie.

## API

### 86 API-first volgens de NL API-strategie

| Kenmerk | Waarde |
|---|---|
| PvE 86 | "We ontwikkelen API-first in lijn met de NL API strategie en de recent gepubliceerde API standaarden bij het forum standaardisatie. - Dit zijn de OpenAPI Specification (https://www.forumstandaardisatie.nl/open-standaarden/openapi-specification) en - de REST-API Design Rules (https://www.forumstandaardisatie.nl/open-standaarden/rest-api-design-rules)." Rol en organisatie: geen. |
| Omschrijving | De catalogus wordt API-first ontwikkeld, in lijn met de NL API-strategie: API's scheiden de datalaag van de serviceslaag, en de applicatie Softwarecatalogus doet alles via die API's, net als eventueel andere toepassingen. Elke API, ook de ArchiMate-API en de API's voor aanbod en gebruik, heeft een openbare beschrijving volgens de OpenAPI Specification en volgt de REST-API Design Rules, in de actuele versie op de lijst van het Forum Standaardisatie. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — standaarden (API), architectuur |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 86](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#103](../../bronduidingen/issues/103.md) (niet-goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis) (beperking *Open API standaard*, gerealiseerd door de Softwarecatalogus API en de ArchiMate API); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) |

**Acceptatiecriteria**

- [C14 API-beschrijving raadplegen](#c14-api-beschrijving-raadplegen)
- [C15 API aan de standaarden houden](#c15-api-aan-de-standaarden-houden)
- [C16 Hetzelfde kunnen als op het scherm](#c16-hetzelfde-kunnen-als-op-het-scherm)

**Conflicten**

Geen.

**Open vragen**

- **Termijn voor een nieuwe versie.** Binnen welke termijn voert de opdrachtnemer een nieuwe versie van de OpenAPI Specification of de REST-API Design Rules door, nadat die op de lijst van het Forum Standaardisatie staat? Voorstel: de termijn staat in het contract, bijvoorbeeld twaalf maanden. *Vraag aan ArchiXL* ([todo](../../todo.md)).

## API's

### 104 Het aanbod lezen via een publieke API

| Kenmerk | Waarde |
|---|---|
| PvE 104 | "Als ontwikkelaar wil ik via een veilige, publieke API toegang hebben tot aanbodinformatie uit de Softwarecatalogus—zoals aanbiedende organisaties, aangeboden softwarepakketten, ondersteunde standaarden en andere relevante eigenschappen—zodat ik deze informatie in mijn eigen toepassingen kan integreren en benutten." Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie. |
| Omschrijving | Een ontwikkelaar leest via een publieke API het aanbod uit de catalogus, om het in een eigen toepassing te gebruiken: de aanbieders, hun applicaties met versies, diensten, de aangeboden koppelingen met de ondersteuningsniveaus en de aansluitingen, de ondersteunde standaardversies en de overige eigenschappen van het aanbod. De API levert wat een bezoeker in de catalogus ziet, waaronder het aantal afnemers, niet meer, en leest alleen; iedereen gebruikt haar zonder aanmelding, met een grens aan het aantal verzoeken. |
| Informatiemodel | Aanbieder; Softwareproduct met Softwareversie, Licentie, Cloud dienstverleningsmodel, *draait op* Hostingdienst met Hostinglocatie en Jurisdictie, *is geschikt voor* en Compliancy; Dienst met Diensttype; Koppeling met Koppelingstatus en *heeft aansluiting* Aansluiting, en Aanbieder *geeft ondersteuning aan* Koppeling; *heeft contactpersoon* Gebruikersaccount ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)). |
| Type | Functioneel — raadplegen; API |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 104](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#85](../../bronduidingen/issues/85.md) (geen-specificatie); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis) (de eis, gerealiseerd door de *Raadplegen aanbod API* en de *Organisatie API*); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- [C17 Aanbod opvragen](#c17-aanbod-opvragen)

**Conflicten**

- **Wie de API mag gebruiken.** PvE 104 (baseline) vraagt een "publieke API"; de autorisatiematrix in het [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (§12) geeft "Raadplegen aanbod API" alleen aan de functioneel beheerder ([#85](../../bronduidingen/issues/85.md), Conflicten). Het PvE gaat voor (besluit van de redacteur, 2026-12-02); de criteria en de matrix in [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) volgen het PvE.

**Open vragen**

Geen.

### 105 Het gebruik lezen via een besloten API

| Kenmerk | Waarde |
|---|---|
| PvE 105 | "Als ontwikkelaar wil ik via een beveiligde, besloten API toegang hebben tot gebruiksinformatie uit de Softwarecatalogus - zoals organisaties die de software gebruiken, gebruikte softwarepakketten, koppelingen en andere relevante eigenschappen - zodat ik deze informatie in mijn eigen toepassingen kan integreren en benutten." Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie. Gerelateerde story: 8. |
| Omschrijving | Een externe toepassing leest via een besloten API het gebruik uit de catalogus: de afnemers, hun gebruik van applicaties, diensten en koppelingen, en de koppelingen tussen applicaties. Alleen met een geldige autorisatie, en met precies de inzage die de organisatie namens welke de toepassing werkt ook in het scherm heeft. Het PvE gaf deze eis als Wens; zij is een eis, omdat de API's de datalaag van de serviceslaag scheiden ([86](#86-api-first-volgens-de-nl-api-strategie)). |
| Informatiemodel | Afnemer; Gebruik met Gebruiksstatus, *betreft versie* met Versiestatus, BIV-classificatie, IBP-risicoanalyse, *heeft contactpersoon* Gebruikersaccount en *wordt gebruikt voor*; Koppeling ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik); [GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie); [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)). Uitzondering: het API-account van een toepassing staat niet in het GIV-Gemeenten. |
| Type | Functioneel — raadplegen; API |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 105](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#84](../../bronduidingen/issues/84.md) (twijfel); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis) (de eis, gerealiseerd door de *Raadplegen gebruik API*); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3, §12 |

**Acceptatiecriteria**

- [C18 Toepassing toegang geven](#c18-toepassing-toegang-geven)
- [C19 Gebruik opvragen](#c19-gebruik-opvragen)
- [C20 Wijzigingen ophalen](#c20-wijzigingen-ophalen)

**Conflicten**

Geen.

**Open vragen**

- **Toepassingen van andere bouwers.** Een bouwer die gegevens van de catalogus wil lezen, of een eigen invoerscherm biedt, krijgt later toegang van de functioneel beheerder, in overleg met de bouwer (besluit van de redacteur, 2026-12-17). Hoe, en met welke rechten, is nog uit te werken.

### 106 Aanbod registreren via een besloten API

| Kenmerk | Waarde |
|---|---|
| PvE 106 | "Als ontwikkelaar wil ik via een beveiligde, besloten API aanbodinformatie in de Softwarecatalogus kunnen registreren, zodat ik deze informatie vanuit bestaande bronnen kan repliceren of bijwerken" Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie; prioriteit: Could have. |
| Omschrijving | Een aanbieder die zijn productinformatie al elders bijhoudt, laat een externe toepassing via een besloten API het aanbod in de catalogus registreren en bijwerken, zodat hij het niet twee keer invoert. Via de API kan alles wat in het scherm kan, met dezelfde controles, behalve dat aanbod zonder een verplicht gegeven binnenkomt als onvolledig; het wordt pas gedeeld als het is aangevuld. Het PvE gaf deze eis als *Could have*; zij is een eis, omdat de API's de datalaag van de serviceslaag scheiden ([86](#86-api-first-volgens-de-nl-api-strategie)). |
| Informatiemodel | Softwareproduct met Softwareversie, Dienst en Compliancy van een Aanbieder; Aanbieder *geeft ondersteuning aan* Koppeling, met Ondersteuningsniveau, en Koppeling *heeft aansluiting* Aansluiting ([GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — registreren; API |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 106](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis) (de eis, gerealiseerd door de *Registreren aanbod API*, die de *Externe toepassing* bedient) |

**Acceptatiecriteria**

- [C18 Toepassing toegang geven](#c18-toepassing-toegang-geven)
- [C21 Aanbod leveren](#c21-aanbod-leveren)
- [C23 Antwoord op een levering krijgen](#c23-antwoord-op-een-levering-krijgen)
- [C24 Onvolledige gegevens aanvullen](#c24-onvolledige-gegevens-aanvullen)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 107 Gebruik registreren via een besloten API

| Kenmerk | Waarde |
|---|---|
| PvE 107 | "Als ontwikkelaar wil ik via een beveiligde, besloten API gebruiksinformatie in de Softwarecatalogus kunnen registreren, zodat ik deze informatie vanuit bestaande bronnen kan repliceren of bijwerken" Rol: Ontwikkelaar; organisatie: Geïnteresseerde organisatie; prioriteit: Could have. Gerelateerde story: 8. |
| Omschrijving | Een gemeente of samenwerking laat een externe toepassing, zoals haar CMDB, via een besloten API het eigen gebruik in de catalogus bijwerken, zodat zij het niet twee keer invoert. Met de API van [105](#105-het-gebruik-lezen-via-een-besloten-api) is dit het uitwisselen van gegevens met een CMDB ([Gebruik 44](gebruik.md#44-gegevens-uitwisselen-met-externe-bronnen)): het bronsysteem leidt voor de gegevens die het levert, de catalogus voor de rest. Een gebruik zonder verplicht gegeven komt binnen als onvolledig. Het PvE gaf deze eis als *Could have*; zij is een eis, omdat de API's de datalaag van de serviceslaag scheiden ([86](#86-api-first-volgens-de-nl-api-strategie)). |
| Informatiemodel | Gebruik van een Afnemer, ook van een Koppeling, met *implementeert* Standaardversie, Protocol en Maatwerk; Gebruik *is voor deelnemer* Gemeente ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik); [GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)). |
| Type | Functioneel — registreren; API |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 107](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#151](../../bronduidingen/issues/151.md) (niet-goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#apis) (de eis, gerealiseerd door de *Registreren gebruik API*, die de *Externe toepassing* bedient) |

**Acceptatiecriteria**

- [C18 Toepassing toegang geven](#c18-toepassing-toegang-geven)
- [C20 Wijzigingen ophalen](#c20-wijzigingen-ophalen)
- [C22 Gebruik leveren](#c22-gebruik-leveren)
- [C23 Antwoord op een levering krijgen](#c23-antwoord-op-een-levering-krijgen)
- [C24 Onvolledige gegevens aanvullen](#c24-onvolledige-gegevens-aanvullen)
- [C25 Geleverde gegevens op het scherm wijzigen](#c25-geleverde-gegevens-op-het-scherm-wijzigen)

**Conflicten**

Geen.

**Open vragen**

Geen.

## Acceptatiecriteria

De eisen hierboven noemen elk hun criteria; hoe je een criterium leest, staat in de [Leeswijzer](../leeswijzer.md#criteria-in-clusters). De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../testdatabase/testdatabase.md) en de labels uit [UX-teksten](ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

Wat in cluster 1, 2 en 3 staat, doet alleen een functioneel beheerder, zonder ontwikkelaar en zonder nieuwe oplevering. *Content* is een pagina of nieuwsbericht van VNG. Een *toepassing* is een systeem buiten de catalogus dat een API gebruikt, zoals een CMDB of de productcatalogus van een aanbieder; een *levering* is wat zij via een API registreert. Een testregel met een API voert de tester uit met een API-programma, volgens de beschrijving van de API.

### 5. Wat voor elke API geldt (ontwikkelaar en bouwer; PvE 86)

Dekt: [API-first volgens de NL API-strategie (86)](#86-api-first-volgens-de-nl-api-strategie).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3; [#70](../../bronduidingen/issues/70.md) r18; [#103](../../bronduidingen/issues/103.md); [GEMMA-architectuurmodel, release 2026-10-02](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md).

Dit geldt voor de API's voor het aanbod en het gebruik, en voor de GEMMA-API (Referentiearchitectuur C27).

#### C14 API-beschrijving raadplegen

Iedereen, ook zonder account, raadpleegt van elke API een beschrijving volgens de OpenAPI Specification, zo volledig dat een ontwikkelaar de API met alleen die beschrijving gebruikt. Ook de beschrijving van een besloten API is openbaar; de gegevens zijn dat niet.

<dl><dd><small><em>Test</em>

- Bezoeker: open de beschrijvingen van de API's → Een voor het lezen en een voor het registreren van het aanbod, hetzelfde voor het gebruik, en een voor de GEMMA; zij mogen in één document staan.

</small>
</dd></dl>

#### C15 API aan de standaarden houden

De bouwer houdt elke API aan de standaarden, in lijn met de NL API-strategie *(automatisch)*:

- de OpenAPI Specification en de REST-API Design Rules, in de actuele versie op de lijst van het Forum Standaardisatie;
- dat hij aan de REST-API Design Rules voldoet, toont hij aan met de toetsing die de beheerder van die standaard aanbiedt;
- komt er een nieuwe versie op de lijst, dan voert hij die door binnen de termijn die in het contract staat.

<dl><dd><small><em>Test</em>

- Testrapport: per API de gebruikte versies van beide standaarden, en het resultaat van de toetsing aan de REST-API Design Rules, zonder fouten.

</small>
</dd></dl>

#### C16 Hetzelfde kunnen als op het scherm

Alles wat een gebruiker op het scherm doet, loopt via de API's van de catalogus, met dezelfde rechten, afscherming en controles. Het scherm en andere toepassingen komen alleen via een API bij de opgeslagen gegevens *(automatisch)*.

<dl><dd><small><em>Test</em>

- Testrapport: het scherm haalt en bewaart gegevens alleen via de beschreven API's; een verzoek buiten het scherm om dat op het scherm niet mag, wordt geweigerd.

</small>
</dd></dl>

### 6. Gegevens lezen via een API (ontwikkelaar en beheerder; PvE 104, 105, 106, 107)

Dekt: [Het aanbod lezen via een publieke API (104)](#104-het-aanbod-lezen-via-een-publieke-api), [Het gebruik lezen via een besloten API (105)](#105-het-gebruik-lezen-via-een-besloten-api), en het toegang geven voor [Aanbod registreren via een besloten API (106)](#106-aanbod-registreren-via-een-besloten-api) en [Gebruik registreren via een besloten API (107)](#107-gebruik-registreren-via-een-besloten-api).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6.3; [#84](../../bronduidingen/issues/84.md); [#85](../../bronduidingen/issues/85.md).

#### C17 Aanbod opvragen

Iedereen vraagt via een publieke API het aanbod op, zonder account, aanmelding of sleutel, en wijzigt er niets mee. Hij krijgt wat een bezoeker in de catalogus ziet, niet meer:

- de aanbieders en hun software, met versies, licentie, hostingopties, ondersteunde standaardversies en de referentiecomponenten of technologiecomponenten waarvoor zij geschikt is;
- de hostingdiensten waarop zij draait, met hostinglocatie en jurisdictie *(wens: [Aanbod 14](aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie))*, en de aangeboden diensten *(wens: [Aanbod 16](aanbod.md#16-diensten-bij-een-applicatie))*;
- de aangeboden koppelingen, met hun aansluitingen en de ondersteuningsniveaus van de betrokken aanbieders;
- van contactpersonen alleen de voornaam en achternaam, en van het gebruik alleen het aantal afnemers;
- ook software en diensten die niet meer leverbaar zijn, met hun leverbaarheid;
- een concept uit de GEMMA met zijn naam en Object ID; de rest staat in de GEMMA-API.

Er is een grens aan het aantal verzoeken per afzender, die in de beschrijving staat; erboven krijgt hij een duidelijke foutmelding (HTTP 429) *(automatisch)*. Een ID van een organisatie of applicatie die is samengevoegd, verwijst door naar die welke bleef *(automatisch)*.

<dl><dd><small><em>Test</em>

- Bezoeker: vraag de aanbieders op → Onder meer Leverancier Noord en Gemeente Dal; niet Leverancier Nieuw (ter beoordeling), Leverancier Ver (bijgehouden door een derde) en Leverancier Oud (inactief).
- Bezoeker: vraag Zaaksysteem op → Onder meer versies 1.0 en 2.0, StUF ZKN 3.10, Hosting Noord, koppelingen 1 en 2, 2 afnemers zonder naam, en Sanne Berg zonder e-mailadres; niet koppeling 3.
- Bezoeker: vraag Archiefpakket op → Niet meer leverbaar.
- Bezoeker: vraag Burgerloket op → Niet gevonden.
- Bezoeker: stuur een wijziging van Zaaksysteem → Geweigerd.
- Testrapport: de grens aan het aantal verzoeken, en het opvragen met het ID van een samengevoegde organisatie en applicatie.

</small>
</dd></dl>

#### C18 Toepassing toegang geven

De beheerder van een organisatie geeft een toepassing, zoals een CMDB, toegang tot de besloten API's met een API-account. Dat werkt zoals een collega toegang geven op het scherm ([Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven)):

- hij maakt het API-account aan met een naam en één gebruikersrol, uit de rollen die hij ook aan collega's mag geven;
- het werkt alleen namens zijn organisatie, en ziet en doet via de API wat een gebruiker met die rol op het scherm mag;
- hij krijgt de toegangsgegevens één keer te zien; daarmee meldt de toepassing zich aan volgens OAuth 2.0, met het NL GOV Assurance profile, zoals de [NL API-strategie](https://docs.geostandaarden.nl/api/API-Strategie-mod-access-control/) vraagt *(aanmelden: automatisch)*;
- op het scherm inloggen met een API-account kan niet;
- de functioneel beheerder krijgt een signaal in zijn werkvoorraad als een API-account is aangemaakt;
- de beheerder trekt elk API-account apart in, en dat werkt direct;
- zonder geldige toegang, en namens een organisatie die Inactief is, geeft een besloten API niets;
- elke aanroep wordt vastgelegd, met het API-account en de organisatie, en is als API-account te herkennen *(automatisch)*.

De functioneel beheerder kan dit voor elke organisatie.

<dl><dd><small><em>Test</em>

- Pieter: registreer voor Gemeente Oost de toepassing CMDB Oost → Te kiezen zijn alleen Gebruik-beheerder en Gebruik-raadpleger.
- Pieter: kies Gebruik-beheerder en sla op → Je ziet de toegangsgegevens, met de melding dat je ze maar één keer ziet.
- Fatima: open de werkvoorraad → Een signaal over het API-account CMDB Oost van Gemeente Oost.
- Ria: zoek een manier om een toepassing te registreren → Die is er niet.
- Bezoeker: vraag het gebruik van Gemeente Oost op, zonder toegangsgegevens → Geweigerd.
- Pieter: vraag met CMDB Oost Burgerloket op → Gevonden, met *Gegevens bijgehouden door* Derde: een gemeente ziet dit aanbod ook op het scherm.
- Wim: registreer voor Gemeente West CMDB West met de rol Gebruik-raadpleger, en vraag met haar het gebruik van West op → Onder meer Burgerloket.
- Wim: trek de toegang van CMDB West in en doe dezelfde vraag → Geweigerd.
- Testrapport: het aanmelden volgens het profiel, een toepassing van een inactieve organisatie, en de vastgelegde aanroepen.

</small>
</dd></dl>

#### C19 Gebruik opvragen

Een toepassing met toegang vraagt via een besloten API het gebruik op: de gemeenten en samenwerkingen, hun gebruik van software, koppelingen en diensten *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))* met al zijn gegevens, ook waar het draait *(wens: [Aanbod 15](aanbod.md#15-waar-een-gebruikte-applicatie-draait))*, en de koppelingen. Zij krijgt precies wat haar organisatie met die rol op het scherm ziet:

- namens een gemeente, samenwerking of VNG het gebruik van alle gemeenten en samenwerkingen;
- interne gegevens en overeenkomsten die niet gedeeld zijn, alleen van de eigen organisatie;
- namens een leverancier of community alleen welke afnemers haar eigen software en diensten gebruiken.

<dl><dd><small><em>Test</em>

- Pieter: vraag met CMDB Oost het gebruik van Gemeente Oost op → Zaaksysteem, Belastingsysteem, en koppelingen 1 en 3; bij Zaaksysteem de *Interne notitie* en Verwerkersovereenkomst Zaaksysteem.
- Wim: registreer CMDB West opnieuw met de rol Gebruik-raadpleger, en vraag het gebruik van Gemeente Oost op → Dezelfde vier; bij Zaaksysteem geen *Interne notitie*, risico, DPIA Oost of Verwerkersovereenkomst Zaaksysteem.
- Sanne: registreer voor Leverancier Noord de toepassing Productcatalogus Noord met de rol Aanbod-beheerder, en vraag de afnemers van Zaaksysteem op → Gemeente Oost en Gemeente West.
- Sanne: vraag met Productcatalogus Noord het gebruik van Gemeente Oost op → Alleen Zaaksysteem, zonder de andere gebruiken.

</small>
</dd></dl>

#### C20 Wijzigingen ophalen

Een toepassing vraagt op wat er sinds een tijdstip in de catalogus is gewijzigd, zodat een bronsysteem zijn eigen gegevens bijwerkt:

- elk object in de API's heeft een mutatiedatum, met het tijdstip;
- wat sindsdien is verwijderd, staat er ook bij, als verwijderd en zonder verdere gegevens.

<dl><dd><small><em>Test</em>

- Pieter: noteer het tijdstip, en kies op het scherm bij het gebruik van Belastingsysteem *Status van het gebruik* In gebruik → Opgeslagen.
- Pieter: verwijder op het scherm je gebruik van koppeling 1 → Verwijderd.
- Pieter: vraag met CMDB Oost op welk gebruik van Gemeente Oost sinds het genoteerde tijdstip is gewijzigd → Alleen Belastingsysteem, met In gebruik, en het gebruik van koppeling 1, als verwijderd.

</small>
</dd></dl>

### 7. Gegevens leveren via een API (toepassing en beheerder; PvE 106, 107)

Dekt: [Aanbod registreren via een besloten API (106)](#106-aanbod-registreren-via-een-besloten-api), [Gebruik registreren via een besloten API (107)](#107-gebruik-registreren-via-een-besloten-api).

Bronnen: [#151](../../bronduidingen/issues/151.md).

#### C21 Aanbod leveren

Een aanbieder laat een toepassing het aanbod registreren dat hij al elders bijhoudt. Met de rol aanbod-beheerder voegt zij toe, wijzigt en beëindigt zij wat hij op het scherm ook kan:

- software met haar versies en ondersteunde standaardversies, en diensten *(wens: [Aanbod 16](aanbod.md#16-diensten-bij-een-applicatie))*;
- de ondersteuningsniveaus van zijn organisatie, en de koppelingen, aansluitingen en gegevens van koppelingen die zij bijhoudt.

Nieuw aanbod dat onvolledig is, ziet alleen de aanbieder zelf, tot het is aangevuld; ook de publieke API geeft het niet. Met de rol gebruik-beheerder registreert een toepassing alleen een ontbrekende applicatie namens haar aanbieder, zoals op het scherm.

<dl><dd><small><em>Test</em>

- Sanne: lever met Productcatalogus Noord bij Zaaksysteem versie 3.0, Ondersteund → Verwerkt.
- Bezoeker: open Zaaksysteem → Versies 1.0, 2.0 en 3.0.
- Sanne: lever met Productcatalogus Noord de applicatie Subsidiesysteem, met Subsidiecomponent, On-premises (self managed), Gesloten en Leverbaar, zonder omschrijving → Het antwoord zegt dat zij onvolledig is, en dat de omschrijving ontbreekt.
- Bezoeker: zoek Subsidiesysteem op het scherm en vraag haar op via de publieke API → Beide keren niet gevonden.
- Sanne: lever met Productcatalogus Noord een wijziging van Belastingsysteem → Geweigerd: het is van Leverancier Zuid.

</small>
</dd></dl>

#### C22 Gebruik leveren

Een gemeente of samenwerking laat een toepassing, zoals haar CMDB, het eigen gebruik bijhouden. Met de rol gebruik-beheerder voegt zij toe, wijzigt en beëindigt zij wat op het scherm ook kan:

- gebruik van software, koppelingen en diensten *(wens: [Aanbod 17](aanbod.md#17-afgenomen-diensten-registreren))*, en nieuwe koppelingen;
- voor een samenwerking ook het gebruik voor haar deelnemers.

Gebruik dat onvolledig is, wordt gedeeld zoals elk gebruik, met de markering onvolledig. Met de rol aanbod-beheerder stelt een toepassing alleen een gebruik voor aan een afnemer, zoals op het scherm.

<dl><dd><small><em>Test</em>

- Pieter: lever met CMDB Oost het gebruik van Servicebus, met In gebruik, zonder te zeggen waarvoor Gemeente Oost het gebruikt → Het antwoord zegt dat het gebruik onvolledig is, en wat er ontbreekt.
- Wim: open het applicatieoverzicht van Gemeente Oost → Servicebus, met de markering onvolledig.
- Pieter: lever met CMDB Oost een gebruik voor Gemeente West → Geweigerd.
- Wim: lever met CMDB West een gebruik van Archiefpakket → Geweigerd: de rol Gebruik-raadpleger registreert niet.
- Testrapport: een samenwerking levert een gebruik voor een deelnemer, en een aanbieder een voorstel.

</small>
</dd></dl>

#### C23 Antwoord op een levering krijgen

Een toepassing krijgt op elke levering een antwoord. Dezelfde rechten en controles gelden als op het scherm, en daarna gebeurt hetzelfde, zoals het versturen van signalen:

- bij een fout weigert de catalogus het object, en noemt het antwoord per gegeven wat er mis is;
- ontbreekt een verplicht gegeven, dan slaat de catalogus het object toch op, als onvolledig, en noemt het antwoord wat er ontbreekt;
- een object dat niet te herkennen is, weigert de catalogus wel: software of een dienst zonder naam, een koppeling zonder kanten of richting, en een gebruik van iets dat de catalogus niet kent;
- ook een levering die een verplicht gegeven leegmaakt dat al is ingevuld, weigert de catalogus;
- een waarschuwing die het scherm zou geven, staat in het antwoord, en de levering gaat door;
- het antwoord geeft het Object ID, waarmee de toepassing het object later bijwerkt; levert zij een gebruik van iets dat de organisatie al gebruikt, dan werkt dat het bestaande gebruik bij.

<dl><dd><small><em>Test</em>

- Sanne: lever met Productcatalogus Noord voor Subsidiesysteem de licentievorm Shareware → Geweigerd; het antwoord noemt de licentievorm.
- Sanne: lever met Productcatalogus Noord een lege omschrijving voor Zaaksysteem → Geweigerd; Zaaksysteem is niet gewijzigd.
- Pieter: lever met CMDB Oost het gebruik van Applicatie Onbekend → Geweigerd: de catalogus kent haar niet.
- Pieter: lever met CMDB Oost nog een keer het gebruik van Servicebus, zonder Object ID, met Niet meer in gebruik → Het bestaande gebruik is bijgewerkt; er is geen tweede.
- Pieter: lever met CMDB Oost het gebruik van Archiefpakket, met In gebruik en Archiefbeheercomponent → Verwerkt, met de waarschuwing dat Archiefpakket niet meer leverbaar is.

</small>
</dd></dl>

#### C24 Onvolledige gegevens aanvullen

De aanbod-beheerder of gebruik-beheerder ziet wat er van zijn organisatie onvolledig is en wat er ontbreekt, in het blok *Aan te vullen* op zijn dashboard *(plaats: wens 26)*:

- de organisatie zelf, en het aanbod en het gebruik waarvan zij de gegevens bijhoudt, uit een levering of na de data-migratie;
- niet wat zij voor een ontbrekende aanbieder registreerde: dat vult de aanbieder aan;
- vult hij alles aan, dan vervalt de markering, verdwijnt het uit het blok, en is aanbod te zien zoals ander aanbod.

<dl><dd><small><em>Test</em>

- Pieter: open het dashboard → Bij Aan te vullen staat het gebruik van Servicebus, met *Gebruikt voor*.
- Pieter: kies Gemeentelijke servicebuscomponent en sla op → Servicebus is niet meer onvolledig, en staat niet meer bij Aan te vullen.
- Sanne: vul bij Subsidiesysteem *Omschrijving* in en sla op → Het staat niet meer bij Aan te vullen.
- Bezoeker: zoek Subsidiesysteem → Gevonden.

</small>
</dd></dl>

#### C25 Geleverde gegevens op het scherm wijzigen

Het bronsysteem leidt voor de gegevens die het levert, de catalogus voor de rest:

- bij aanbod en gebruik dat een toepassing bijhoudt, ziet de eigen organisatie de naam van die toepassing;
- wijzigt een beheerder een gegeven dat zij levert, dan waarschuwt de catalogus dat de volgende levering het overschrijft;
- een levering overschrijft alleen de gegevens die erin staan; de andere houdt de beheerder zelf bij;
- trekt de beheerder de toegang van de toepassing in, dan vervallen de naam en de waarschuwing; de gegevens blijven.

<dl><dd><small><em>Test</em>

- Pieter: open het gebruik van Servicebus om te wijzigen → CMDB Oost staat erbij.
- Pieter: vul een *Interne notitie* in en sla op → Opgeslagen, zonder waarschuwing.
- Pieter: kies *Status van het gebruik* Gepland → Een waarschuwing dat de volgende levering van CMDB Oost dit overschrijft; sla op.
- Pieter: lever met CMDB Oost voor Servicebus alleen In gebruik → Op het scherm staat In gebruik; *Gebruikt voor* en de *Interne notitie* zijn gebleven.
- Wim: open in het applicatieoverzicht van Gemeente Oost het gebruik van Servicebus → CMDB Oost staat er niet bij.
- Pieter: trek de toegang van CMDB Oost in en open het gebruik van Servicebus om te wijzigen → Het gebruik is er nog, zonder CMDB Oost.

</small>
</dd></dl>

## Wijzigingen

| Datum | Eis | Wijziging | Reden |
|---|---|---|---|
| 2026-12-17 | [105](#105-het-gebruik-lezen-via-een-besloten-api), [106](#106-aanbod-registreren-via-een-besloten-api), [107](#107-gebruik-registreren-via-een-besloten-api) | Een organisatiebeheerder geeft een toepassing toegang met een API-account, met de rollen die hij ook aan collega's mag geven. De functioneel beheerder krijgt een signaal, en elke aanroep wordt vastgelegd; dat is geen wens meer. | Besluiten van de product owner en de redacteur, 2026-12-17. |
