---
id: 2022-alliantie-giv-cim-swc-0-99
type: bronduiding
bronnen:
- 2022-alliantie-giv-cim-swc-0-99
- 2022-alliantie-giv-cim-swc-0-99-mim
- 2022-alliantie-giv-cim-swc-0-99-overzicht-bronnen
status: baseline
pve:
- '79'
- '93'
raakt_ook:
- '1'
- '2'
- '3'
- '4'
- '12'
- '16'
- '35'
- '36'
- '39'
- '40'
- '44'
- '46'
- '49'
- '50'
- '59'
- '61'
- '63'
- '68'
- '69'
- '70'
- '74'
- '76'
- '81'
- '83'
bijgewerkt: 2026-12-01
---

# Gemeenschappelijk Informatiemodel voor Voorzieningen (CIM SWC 0.99)

Bron: [tekst](../../../../sources/raw/2022-alliantie-giv-cim-swc-0-99.md) · [origineel (html)](../../../../sources/raw/2022-alliantie-giv-cim-swc-0-99.html) · [online](https://alliantie.github.io/voorzieningencatalogus/) · MIM-serialisatie: [origineel (xml)](../../../../sources/modellen/2022-alliantie-giv-cim-swc-0-99-mim.xml) · [omzetting (json)](../../../../sources/modellen/2022-alliantie-giv-cim-swc-0-99-mim.json) · Overzicht bronnen: [origineel (xlsx)](../../../../sources/modellen/2022-alliantie-giv-cim-swc-0-99-overzicht-bronnen.xlsx) · [omzetting (json)](../../../../sources/modellen/2022-alliantie-giv-cim-swc-0-99-overzicht-bronnen.json)

## Kern

Het GIV is het conceptuele informatiemodel van de Alliantie (NIPV, GGD GHOR Nederland, Kennisnet, Het Waterschapshuis, VNG Realisatie) voor een gemeenschappelijke softwarecatalogus. Het PvE noemt het bij naam: de catalogus en zijn API "worden gebaseerd op het informatiemodel voorzieningencatalogus" (PvE 93), en de gebruikersrollen verwijzen ernaar (PvE 79). Het model legt de begrippen vast die de catalogus minstens moet kennen, in vijf domeinen: Organisatie, Aanbod, Gebruik, Referentiearchitectuur en Externe bronnen. Het is bewust beperkt tot wat alle sectoren gemeen hebben en "niet een volledige en bouwbare beschrijving" (tekst, regel 43); een logisch model moet nog volgen. Voor de requirements is het daarmee een ondergrens en een gemeenschappelijke taal, geen bouwtekening.

## Inhoud

Vindplaats: objecttypen, attributen en relaties in de MIM-serialisatie (json); de relatieklassen en de toelichting per domein in de ReSpec-tekst (regel = regelnummer in de tekst); de externe bronnen in het Overzicht bronnen (werkblad).

### Domein Organisatie (tekst, regel 71)

- **Organisatie** — "een bedrijf, instelling of vereniging die in staat is actief gedrag te vertonen", met `organisatienaam` en `kvk-nummer` als unieke aanduiding, beide verplicht (regel 325). Een organisatie behoort tot precies één **Organisatietype** (een codelijst zonder vastgelegde waarden; voorbeelden: gemeente, hogeronderwijsinstelling) en tot nul of meer **Sectoren**; een organisatie kan *onderdeel zijn van* een andere organisatie, gedefinieerd als samenwerken op het gebied van software.
- **Leveranciersorganisatie** en **Gebruikersorganisatie** zijn subtypen van Organisatie: een organisatie heet zo zodra zij een voorziening aanbiedt of gebruikt (regel 1990, 3645).
- **Gebruikersaccount** — "digitale identiteit van een persoon die de SWC gebruikt", met gebruikersnaam, wachtwoord en **Contactgegevens** (voornaam, tussenvoegsel, achternaam, e-mail; alleen e-mail verplicht).
- **Gebruikersrol** (relatieklasse, alleen in de tekst, regel 533) — een account *behoort tot* een organisatie in een rol: `roltype` uit de **Roltypelijst** (administrator, beheerder, raadpleger) en `isAanspreekpunt`, de "contactpersoon die een Organisatie vertegenwoordigd bij de Softwarecatalogus". De toelichting: "Iedere organisatie heeft een benaderbaar contactpersoon", zodat niet iedere afdeling zich als losse organisatie hoeft te registreren (regel 71).

### Domein Aanbod (tekst, regel 1892)

- **Voorziening** — "groepering van services die aan afnemers worden aangeboden", met naam, omschrijving, optionele URL van de productpagina en een `voorzieningstype` uit de **Voorzieningstypelijst**: software, dienst, infrastructuur, koppeling, extern pakket.
- **Voorzieningversie** — "een specifieke instantie in de tijd van een voorziening", met versienummer (unieke aanduiding), versienaam, omschrijving, productiedatum, releasenotes en optioneel de einddatum van ondersteuning. Een voorziening heeft één of meer versies. De keuze is toegelicht: cloudsoftware heeft meestal één versie, traditionele software soms meerdere tegelijk (regel 1892).
- **Voorzieningaanbod** — de hoedanigheid waarin een leveranciersorganisatie een voorzieningversie aanbiedt, met een rol uit de **Leveranciersroltypelijst**: producent, leverancier, beheerder. Zo kan één organisatie producent zijn van de ene voorziening en leverancier van een andere.
- Een voorzieningversie kan andere versies *omvatten* (een suite, of twee voorzieningen met een koppeling ertussen), *heeft koppeling met* andere versies en *ondersteunt* nul of meer **Standaardversies**.
- **Koppeling** is een subtype van Voorziening ("een specifieke uitgave van een voorziening van het type koppeling"), met `isIntermediair` en `typeKoppeling` (bijvoorbeeld API, bestandsoverdracht).
- **Kwetsbaarheid** — "een algemeen bekende informatiebeveiligingszwakte", met een beschrijving, gekoppeld aan voorzieningversies en op te halen uit een externe bron.

### Domein Gebruik (tekst, regel 3619)

- **Voorzieninggebruik** — het gebruik van precies één voorzieningversie, geregistreerd door één of meer gebruikersorganisaties samen (zoals een samenwerking voor haar gemeenten, PvE 39). Attributen: beheerder (de organisatie of afdeling die het gebruik in de catalogus beheert), datum van inwerkingtreding, status (**Gebruikstatuslijst**: in gebruik, uitgefaseerd), mutatiedatum, of er een versie is opgegeven, privacygevoelig (verplicht), bedrijfskritisch, BBN-score uit de baselinetoets van de BIO, een **BIV-classificatie** (beschikbaarheid, integriteit, vertrouwelijkheid) en nul of meer **IBP-risico's** (risico en maatregel).
- **Contract** — tussen een leveranciers- en een gebruikersorganisatie, over een voorzieningaanbod en een voorzieninggebruik, met contractnummer, titel, ingangsdatum en afloopdatum.
- **Review** — "een kritisch waardeoordeel over het gebruik van een voorziening of dienst", met titel, tekst en optioneel een URL van een testrapport; een gebruikersaccount plaatst reviews en kwetsbaarheden.
- De tekst noemt het **Archetype** (een typische groepering van voorzieningen om een landschap snel te vullen) als functionele wens, niet als objecttype (regel 3619).

### Domein Referentiearchitectuur (tekst, regel 5858)

- **Referentiearchitectuur** met een naam uit een vaste lijst (NORA, GEMMA, FORA, WILMA, VeRa, MORA, HORA, ROSA, PURA), per sector.
- **Referentieconcept** — een ArchiMate-concept uit een referentiearchitectuur, van een type uit de **Referentieconcepttypelijst** (onder meer referentiecomponent, applicatieservice, applicatiefunctie, bedrijfsfunctie, bedrijfsproces, bedrijfsobject, data-object), met naam, omschrijving en een verplichte `externeURL` naar de wikipagina. Referentieconcepten *beschrijven* voorzieningversies (het aanbod) en voorzieninggebruik (het gebruik).
- De tekst geeft de werking: een voorzieningversie wordt geclassificeerd met referentiecomponenten en de applicatieservices die zij levert; bij het gebruik geeft een organisatie aan welke daarvan zij werkelijk gebruikt (regel 5858).
- **Standaard** en **Standaardversie** zijn gescheiden, omdat organisaties verschillende versies tegelijk toepassen. Een standaardversie heeft een compliancy-instrument (verplicht) met URL, een indicatie dat een testrapport gecontroleerd moet worden, en **Statusgegevens** "afgestemd op de manier zoals het Forum Standaardisatie dit doet": lijststatus, Europese status, functioneel toepassingsgebied en organisatorisch werkingsgebied (regel 6484).
- **Toepassing Standaard** (relatieklasse, alleen in de tekst, regel 6455) — een referentieconcept *wordt geassocieerd met* een standaard, met `indicatieVerplicht` (ja/nee).

### Domein Externe bronnen (tekst, regel 8709; Overzicht bronnen)

- De catalogus haalt gegevens op uit externe bronnen en koppelt ze aan wat erin staat; de tekst noemt Linked Data als passende techniek.
- Het Overzicht bronnen noemt per domein mogelijke bronnen: standaarden (Forum Standaardisatie, Edustandaard, Nictiz, IHE, GitHub, developer.overheid.nl), kwetsbaarheden (CVE, IRPA, NCSC-advisories, de laatste met een RSS-feed), gebruik (Topdesk, ServiceNow, Zendesk, Jira), organisaties (KVK, RIO), contracten (onder meer AFAS, Decos JOIN, Corsa, Topdesk) en referentiearchitecturen (GEMMA Online, WILMA Online, VeRA Online, FORA, MORA, HORA, ROSA). De meeste velden over API en bronkwaliteit staan op "?": een inventarisatie, geen keuze.

## Inzichten

- **Een rol hoort bij de koppeling tussen account en organisatie.** Rol en aanspreekpunt staan in de Gebruikersrol, niet in het account. *Afgeleid:* één account kan bij meerdere organisaties een rol hebben (PvE 83), en zonder organisatie heeft een account geen rol (PvE 81).
- **Aanbieder en afnemer zijn hoedanigheden, geen soorten.** Leveranciers- en Gebruikersorganisatie zijn subtypen die volgen uit wat een organisatie doet, los van het organisatietype. Dit is dezelfde scheiding als type en deelname in het [document Registratie van organisaties](../documenten/registratie-van-organisaties-0.1.md).
- **Voorziening en versie zijn gescheiden, en gebruik gaat over een versie.** In het GIV heeft een voorzieninggebruik betrekking op precies één voorzieningversie, en een koppeling verbindt versies. *Afgeleid:* daarmee wordt elke registratie van gebruik en koppelingen een registratie op versieniveau.
- **Wie wat levert, is een eigen object.** Het Voorzieningaanbod maakt het mogelijk dat de producent, de leverancier en de beheerder van een voorziening verschillende organisaties zijn. *Afgeleid:* daar passen diensten van andere aanbieders bij een pakket (PvE 12, 16).
- **Een koppeling is ook een voorziening.** Vanuit het aanbod kan een koppeling worden aangeboden en geleverd, met een eigen versie. *Afgeleid:* het onderscheid tussen een geregistreerde koppeling in een landschap (PvE 40) en een aangeboden koppeling als product moet in de requirements expliciet worden.
- **Classificeren via referentieconcepten, uit meerdere architecturen.** Een voorziening wordt beschreven met referentieconcepten uit de architectuur van elke sector. Dit is precies wat PvE 2 vraagt (classificeren op de referentiearchitecturen van de relevante sectoren). Voor gemeenten is de GEMMA de bron ([GEMMA-model](2026-vng-gemma-2026-10-02.md)); de `externeURL` ondersteunt PvE 76.
- **Verplicht als ja of nee.** De Toepassing Standaard kent alleen `indicatieVerplicht`; het GEMMA-model kent Verplicht en Aanbevolen als rol van de relatie. De **Grondslaglijst** in de MIM-serialisatie (verplicht, aanbevolen, geen) past bij de GEMMA, maar wordt door geen attribuut gebruikt. *Afgeleid:* voor PvE 1 is de GEMMA de maat, en de Grondslaglijst de waardenlijst.
- **Informatieveiligheid zit in het gebruik.** BIV-classificatie, BBN-score, risico's en maatregelen zijn eigenschappen van het voorzieninggebruik, niet van de voorziening. Dat past bij PvE 50 (de CISO classificeert de pakketten in het eigen overzicht) en 51 (eigen maatregelen); de maatregelen van de leverancier (PvE 49) hebben in het GIV geen plek.
- **Gegevens ophalen in plaats van invoeren.** Het GIV ziet de catalogus als knooppunt in een netwerk van bronnen (proloog: "de SWC-use-case [betreft] vooral een data-integratievraagstuk"). Dat ondersteunt PvE 44 (bijwerken vanuit een CMDB) en 61 (een ID op basis van CVE), en het ophalen van gemeenten en standaarden uit registers.

## Conflicten

Een voorstel is het oordeel van de AI, geen besluit; het blijft een open vraag tot de redacteur beslist.

**1. KvK-nummer als identiteit — bewuste afwijking van het GIV.** Het GIV maakt het kvk-nummer de verplichte unieke aanduiding van een organisatie (regel 325). Het [document Registratie van organisaties](../documenten/registratie-van-organisaties-0.1.md) vraagt geen KvK-nummer en geeft elke organisatie een intern ID (§4, §9), bevestigd in [#139](../../bronnen/github/2026-11-26/issues/139.md) r5. Dit is een *bewuste afwijking van het GIV*, met reden (besluit van de redacteur, 2026-12-01): een community is geen rechtspersoon en de keuze tussen holding en werkmaatschappij verdwijnt.

**2. Gebruik en koppelingen op versieniveau.** In het GIV gaat een gebruik over één voorzieningversie en verbindt een koppeling versies. PvE 40 (baseline) zegt: "registreren op versies geeft veel beheer en weinig extra inzicht". Het [Archi-model](softwarecatalogus-archi-2026-11-26.md) registreert gebruik en koppelingen op het niveau van de module, met een versie als optie. Gevolg: een catalogus die het GIV letterlijk volgt, vraagt gemeenten bij elke upgrade hun registraties bij te werken. *Voorstel:* de keuze van het Archi-model volgen en in de specificatie vastleggen als *bewuste afwijking van het GIV*, met PvE 40 als reden.

**3. Rollen.** Het GIV kent drie roltypen (administrator, beheerder, raadpleger); het PvE onderscheidt aanbod-beheerder, gebruik-beheerder, aanbod-raadpleger, gebruik-raadpleger, functioneel beheerder, CISO en IBD-beheerder, en verwijst daarbij naar het GIV (PvE 79). Gevolg: het GIV is voor PvE 79 te grof. *Voorstel:* de rollen van het PvE als waardenlijst nemen; in het GIV-model past dat als een roltype per organisatie, waarbij aanbod- of gebruik- volgt uit de hoedanigheid van de organisatie.

**4. Contractgegevens.** PvE 36 vraagt looptijd, prijs en verlengingsopties, zichtbaar alleen voor gemeenten, samenwerkingen en VNG. Het GIV-contract heeft nummer, titel, ingangs- en afloopdatum, en geen prijs of verlenging. Geen tegenspraak, wel een aanvulling: het PvE gaat verder dan de baseline.

## Ontbrekend en verbeteringen

- **Wat ontbreekt voor het PvE.** Het GIV heeft geen plek voor de licentievorm (PvE 5), on-premise of cloud en de cloudprovider (PvE 7, 14, 15), contactpersonen per pakket (PvE 3, 70), de beveiligingsmaatregelen van de leverancier (PvE 49), verklaringen en documenten (PvE 53–56), de status van een organisatie (PvE 64) en het samenvoegen van organisaties (PvE 65). *Voorstel:* deze komen uit het [Archi-model](softwarecatalogus-archi-2026-11-26.md) en de uitwerkingsdocumenten; de specificatie noemt ze als aanvulling op het GIV.
- **Fouten in het model.** Het attribuut `grondslag` van Standaard heeft de Statuslijst als type, terwijl de Grondslaglijst bestaat; Standaard heeft een tekstattribuut `standaardversie` naast het objecttype Standaardversie; de definities bij Sector zijn overgenomen van Standaard ("omschrijving van een Standaard"); `testrapportURL` staat bij Review in plaats van bij de ondersteuning van een standaardversie; `datumInwerktreding` en `mutatiedatum` zijn tekst in plaats van datum; het kenmerk `testrapportMoetGecontroleerdWorden*` heeft geen definitie. *Voorstel:* melden bij de beheerder van het GIV; de specificaties volgen de bedoeling, niet de fout.
- **Relatieklassen ontbreken in de export.** Gebruikersrol, Referentierelatie en Toepassing Standaard staan alleen in de ReSpec-tekst. Wie het GIV als bron voor een logisch model gebruikt, moet ze daaruit overnemen.
- **Organisatietypelijst is leeg.** Het model noemt een codelijst, maar geen waarden. Voor gemeenten zijn die in het document Registratie van organisaties vastgelegd (Leverancier, Community, Vereniging of stichting, Gemeente, Samenwerking).
- **Kardinaliteit van Contract.** Een contract *betreft* precies één voorzieninggebruik, maar wordt afgesloten door één of meer organisaties aan elke kant. Een raamcontract voor meerdere gemeenten of pakketten past daar niet in. *Voorstel (open vraag):* bij PvE 36 vastleggen of een contract meerdere gebruiken kan betreffen.
- **Reviews.** Het GIV neemt reviews op (PvE 18 en 46, beide Wens); een aantekening in het [Archi-model](softwarecatalogus-archi-2026-11-26.md) stelt dat reviews extern kunnen worden ondergebracht. Open vraag: blijft een review een functie van de catalogus?

## Verantwoording

Status **baseline**: het GIV is het vastgestelde gemeenschappelijke model van de Alliantie, vaststellingspakket van 2022-10-11, en geldt voor alle sectoren. Het is conceptueel, niet volledig en niet bouwbaar. Een concept met de gemeentelijke blik (het [Archi-model](softwarecatalogus-archi-2026-11-26.md), een uitwerkingsdocument) mag er bewust van afwijken, met een reden. Eén bronduiding voor drie bronnen in de gedeelde bronnen: de MIM-serialisatie (objecttypen, attributen, relaties), de ReSpec-publicatie (definities, toelichting per domein, de relatieklassen die de export mist) en het Overzicht bronnen (externe bronnen). De proloog (aanleiding: het einde van Drupal 7, het advies voor een ecosysteem) is context en niet als eis overgenomen. Het GIV en het Archi-model zijn in GitHub-issues als referentie gebruikt ([#38](../../bronnen/github/2026-11-26/issues/38.md) r9, [#96](../../bronnen/github/2026-11-26/issues/96.md) r6, [#148](../../bronnen/github/2026-11-26/issues/148.md)); die issues zijn nog niet beoordeeld (blok 3).
