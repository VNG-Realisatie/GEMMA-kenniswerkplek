---
id: gemma-ggm-markering
type: lijst
titel: Markering GGM-entiteiten
---

# Markering GGM-entiteiten

<!-- Gegenereerd door tools/gemma_ggm.py uit markering.yaml. Wijzig het register, niet deze pagina. -->

Per entiteit van het GGM (2026-vng-ggm-3-0-0) of zij een GEMMA-bedrijfsobject wordt, volgens het plan [GGM 3.0.0 als GEMMA-GGM-model](../../../plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md). De bronnen: de oude markering in het [GEMMA-GGM-model](../bronduidingen/model/2026-vng-gemma-ggm-2024-12-13.md), de match vanuit deze wiki en de [Bedrijfsarchitectuur-wiki](../bronduidingen/overig/2026-vng-bedrijfsobjectenwiki-bedrijfsobjecten.md).

## Stand

| Grond | BO | Geen BO | Open |
|---|---|---|---|
| besluit van de redacteur | 1 | 0 | 0 |
| filter | 0 | 1437 | 0 |
| match vanuit deze wiki | 9 | 0 | 0 |
| oude markering, bevestigd door de Bedrijfsarchitectuur-wiki | 177 | 103 | 0 |
| Bedrijfsarchitectuur-wiki | 26 | 82 | 0 |
| oordeel van de AI | 99 | 426 | 0 |

## Bedrijfsobjecten per beleidsdomein

### 1 Veiligheid en Vergunningen

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| BOA | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Bevinding | ja | oordeel van de AI | uitkomst van een inspectie die de gemeente bij toezicht vastlegt en opvolgt; de Bedrijfsarchitectuur-wiki ziet het ook als BO |
| Heffinggrondslag | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Heffingsverordening | ja | match vanuit deze wiki |  |
| Indiener | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Inspectie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Ligplaatsontheffing | ja | oordeel van de AI | ontheffing die de gemeente verleent, met een eigen looptijd (stickernummer) |
| MORAanvraagOfMelding | ja | oordeel van de AI | melding openbare ruimte (MOR): een eigen begrip met een eigen werkwijze, niet alleen een soort aanvraag |
| OpenbareActiviteit | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Precario | nee | oordeel van de AI | een soort belasting zonder attributen; het object waarmee de gemeente werkt is de aanslag |
| VOMAanvraagOfMelding | ja | oordeel van de AI | aanvraag of melding voor een vergunning of ontheffing (VOM), met dossiernummer en eigen behandeling |
| VTH-Melding | ja | oordeel van de AI | melding over vergunningen, toezicht of handhaving, met eigen afhandeling (sepot) en relaties met object en BOA |
| VTHzaak | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Vaartuig | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| WoonfraudeAanvraagOfMelding | nee | oordeel van de AI | melding van woonfraude: een soort aanvraag of melding zonder eigen gegevens of relaties |
| WoonoverlastAanvraagOfMelding | nee | oordeel van de AI | melding over woonoverlast: een soort aanvraag of melding zonder eigen gegevens of relaties |

### 10 Dienstverlening

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| AanvraagOfMelding | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Aanvraagdata | nee | oordeel van de AI | veldwaarde van een aanvraagformulier (definitie is een tabelnaam) |
| Afspraakstatus | nee | oordeel van de AI | status van een balieafspraak |
| Artikel | nee | oordeel van de AI | geen attributen of relaties; het GGM laat geen gemeentelijk gebruik zien |
| Balieafspraak | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Onderwerp | nee | oordeel van de AI | indeling van aanvragen en meldingen naar onderwerp |
| ProductOfDienst | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Telefoononderwerp | nee | oordeel van de AI | indeling van telefooncontacten naar onderwerp |
| Telefoontje | nee | oordeel van de AI | registratie van het telefoonsysteem; het gesprek mondt uit in een Klantcontact, dat het BO is |

### 3 Economie

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Hotel | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Hotelbezoek | nee | oordeel van de AI | statistisch gegeven over hotelverblijf, geen object dat de gemeente behandelt |
| Verkooppunt | nee | oordeel van de AI | een vestiging waar iets wordt verkocht; alleen het attribuut winkelformule |
| Werkgelegenheid | nee | oordeel van de AI | kengetal van een vestiging (aantallen werkzame personen) |

### 99 Kern

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Foto | nee | oordeel van de AI | beeldbestand bij andere objecten (VTH-melding, monument, erfgoed); geen eigen begrip in het gemeentelijk werk |
| Locatie | nee | oordeel van de AI | ruimtelijke afbakening van een ander object (regel, activiteit, verzoek); in Onderwijs is Locatie al geen BO |
| Periode | nee | oordeel van de AI | tijdsduur van een ander object |
| Video-opname | nee | oordeel van de AI | beeldbestand bij andere objecten (vergadering, erfgoed); geen eigen begrip in het gemeentelijk werk |

### Afval

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Container | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Fractie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Locatie | nee | oordeel van de AI | halteplaats op een inzamelroute |
| Melding | nee | oordeel van de AI | afvalmelding: een soort aanvraag of melding |
| Milieustraat | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Ophaalmoment | nee | oordeel van de AI | een stop tijdens een rit, met alleen tijdstip en gewicht |
| Pas | ja | oordeel van de AI | afvalpas die de gemeente aan een huishouden verstrekt en die toegang geeft tot de milieustraat |
| Prijsafspraak | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Rit | nee | oordeel van de AI | uitvoering van een inzamelroute; het BO is de Route |
| Route | ja | oordeel van de AI | inzamelroute die de gemeente of haar inzamelaar plant en beheert |
| Storting | nee | oordeel van de AI | één keer afval wegbrengen met een pas; een registratie bij de Pas |
| Vuilniswagen | nee | oordeel van de AI | materieel van de inzamelaar, geen object van de gemeentelijke taak |

### Archeologie

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Archeologiebesluit | ja | oordeel van de AI | besluit over archeologie in een project (zoals een selectiebesluit) dat de gemeente neemt |
| Artefact | ja | oordeel van de AI | voorwerp uit een opgraving dat de gemeente in haar archeologisch depot registreert en beheert |
| Doos | nee | oordeel van de AI | opbergmiddel in het depot |
| Kaart | nee | oordeel van de AI | geen relaties; het GGM laat geen gemeentelijk gebruik zien |
| Magazijnlocatie | nee | oordeel van de AI | vak in een stelling van het depot |
| Magazijnplaatsing | nee | oordeel van de AI | plaatsing van een doos of artefact op een magazijnlocatie |
| Project | nee | oordeel van de AI | duplicaat: dezelfde definitie als Project in Organisatie-indeling, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| Put | nee | oordeel van de AI | put in een opgraving, onderdeel van het project |
| Spoor | nee | oordeel van de AI | spoor in een vlak van een put, onderdeel van de opgraving |
| Stelling | nee | oordeel van de AI | opbergsysteem in het depot |
| Vindplaats | ja | oordeel van de AI | archeologische vindplaats die de gemeente registreert (archeologische waardenkaart) |
| Vlak | nee | oordeel van de AI | vlak in een put, onderdeel van de opgraving |
| Vondst | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Vulling | nee | oordeel van de AI | vulling van een spoor, onderdeel van de opgraving |
| boring | nee | oordeel van de AI | grondmonster in een project |
| locatie | nee | oordeel van de AI | plaats van een put of project |

### Archief

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Aanvraag | ja | match vanuit deze wiki |  |
| Archief | ja | oordeel van de AI | archief(bestand) dat het gemeentearchief beheert, met openbaarheidsbeperking en rechthebbende |
| Archiefstuk | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Auteur | nee | oordeel van de AI | persoon die een archiefstuk heeft gemaakt: een rol van een (historisch) persoon |
| Bezoeker | nee | oordeel van de AI | rol van een persoon die het archief bezoekt |
| Depot | nee | oordeel van de AI | bewaarplaats in het archief; de inrichting van het depot |
| Kast | nee | oordeel van de AI | opbergmiddel in het depot |
| Nadere Toegang | nee | oordeel van de AI | ontsluiting van archiefstukken, zonder eigen gegevens |
| Rechthebbende | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Stelling | nee | oordeel van de AI | opbergsysteem in het depot |
| Uitgever | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Vindplaats | nee | oordeel van de AI | plaats van een archiefstuk in depot, kast of plank; zonder eigen gegevens |

### BAG

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| AdresseerbaarObject | ja | oordeel van de AI | abstract supertype dat gemeenten als begrip kennen (adresseerbaar object in de BAG) |
| BinnenlandsAdres | nee | oordeel van de AI | adresgegevens; het BO is Nummeraanduiding |
| Buurt | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Gemeente | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Ligplaats | ja | oordeel van de AI | BAG-object dat de gemeente registreert; in het oude model alleen als data-object, de Bedrijfsarchitectuur-wiki ziet het als BO |
| Nummeraanduiding | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| OpenbareRuimte | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Pand | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Standplaats | ja | oordeel van de AI | BAG-object dat de gemeente registreert; in het oude model alleen als data-object, de Bedrijfsarchitectuur-wiki ziet het als BO |
| Verblijfsobject | ja | oordeel van de AI | BAG-object dat de gemeente registreert; neemt het oude BO over van de archiefkopie in RSGB |
| Wijk | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Woonplaats | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### Beheer Openbare Ruimte

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Aansluiting | nee | oordeel van de AI | huisaansluiting als onderdeel van het rioolstelsel |
| Absoluut rioolstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Actie | nee | oordeel van de AI | een soort melding in het beheer openbare ruimte |
| Afvalwatersysteem | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Afwateringsysteem | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Apparaat | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Areaal | ja | oordeel van de AI | beheergebied in de openbare ruimte, met geometrie, schouwrondes en ligging in wijk en buurt |
| Bak | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Bebouwingskern | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Bedrijfslocatie | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Begroeiing | nee | oordeel van de AI | verzamelbegrip; de beheerobjecten zijn Groenobject en Vegetatieobject |
| Benoemde plaats | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Bodem | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Bord | ja | oordeel van de AI | IMBOR-hoofdgroep: bord in de openbare ruimte dat de gemeente beheert; 16 soorten in GGM-specialisaties |
| Bouwblokdrainage | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Bouwwerk | ja | oordeel van de AI | IMBOR-hoofdgroep: bouwwerk in de openbare ruimte (geen pand of kunstwerk) dat de gemeente beheert; 9 soorten |
| CROW-Melding | nee | oordeel van de AI | melding volgens de CROW-standaard: een soort melding |
| Constructielaag | nee | oordeel van de AI | laag onder begroeiing of verharding |
| Constructieonderdeel | nee | oordeel van de AI | onderdeel van een ander beheerobject (volgens de eigen definitie) |
| Cunetdrainage | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Drainage transportstelsel | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Drainage/infiltratie transportstelsel | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Drainagestelsel | ja | oordeel van de AI | IMBOR-hoofdgroep: drainage die de gemeente voor haar grondwaterzorgplicht aanlegt en beheert |
| Drukriolering | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Duikerstelsel | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| FunctioneelGebied | nee | oordeel van de AI | IMBOR-kopie van FunctioneelGebied, dat in de BGT een soort IMGeo-object is |
| Functionele zonering | ja | oordeel van de AI | IMBOR-hoofdgroep: zone in de openbare ruimte met een functie die de gemeente aanwijst en beheert; 36 soorten |
| Gebouw | nee | oordeel van de AI | in de BAG is Pand het BO |
| Gebouwcomponent | nee | oordeel van de AI | onderdeel van een gebouw |
| Gebouwzone | nee | oordeel van de AI | deel van een gebouw |
| Gemeentegrens | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Gemengd rioolstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Gescheiden systeem | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Gestuwd rioolstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Groeiplaats | nee | oordeel van de AI | groeiplaats van een boom |
| Groenobject | ja | oordeel van de AI | IMBOR-hoofdgroep: groenobject dat de gemeente beheert; 18 soorten in GGM-specialisaties |
| Grondbeheerder | nee | oordeel van de AI | rol van een rechtspersoon die grond beheert |
| Grondwatermeetnet | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Grondwatersysteem | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Hemelwaterstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Horizontale drainage | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Hybride drukriolering | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| IMGeo-object | ja | oordeel van de AI | object uit de BGT/IMGeo die de gemeente als bronhouder bijhoudt; supertype van 20 objecten |
| Infiltratiestelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Inspectie | nee | oordeel van de AI | een soort melding: inspectie van een beheerobject |
| Installatie | ja | oordeel van de AI | IMBOR-hoofdgroep: technische installatie in de openbare ruimte (zoals een gemaal) die de gemeente beheert; 14 soorten |
| KadastraleMutatie | ja | oordeel van de AI | wijziging in de kadastrale registratie die de gemeente ontvangt en verwerkt (onder andere voor de WOZ) |
| Kast | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Komgrens | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Kunstwerk | ja | oordeel van de AI | IMBOR-hoofdgroep: kunstwerk (brug, tunnel, duiker, kademuur) dat de gemeente beheert; 19 soorten |
| Kunstwerkdeel | nee | oordeel van de AI | onderdeel van een kunstwerk |
| Kwaliteitscatalogus Openbare Ruimte | nee | oordeel van de AI | landelijke catalogus van CROW die de gemeente alleen raadpleegt |
| Landschappelijk gebied | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Leiding | ja | oordeel van de AI | IMBOR-hoofdgroep: leiding (riool, kabel) die de gemeente beheert |
| Leidingelement | nee | oordeel van de AI | onderdeel van een leiding |
| Logboek | nee | oordeel van de AI | registratie van gebeurtenissen bij een beheerobject |
| Luchtpersriolering | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| MOOR-melding | ja | oordeel van de AI | melding van werkzaamheden aan kabels en leidingen (MOOR), met eigen behandeling en goedkeuring |
| Markering | nee | oordeel van de AI | tekens op het wegdek; beheerd met de verharding |
| Mast | nee | oordeel van de AI | draagconstructie, beheerd met wat erop zit (verlichting, installatie) |
| Mechanisch drainagestelsel | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Mechanisch rioolstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Meetinrichting | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Melding | ja | oordeel van de AI | melding in het beheer openbare ruimte, met status, advies en uitvoerder; supertype van 5 soorten |
| MeldingOngeval | nee | oordeel van de AI | een soort melding: aangifte van een ongeval |
| Meubilair | nee | oordeel van de AI | verzamelbegrip; het BO is Straatmeubilair |
| Natuurgebied | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Nummeraanduiding | nee | oordeel van de AI | IMBOR-kopie van de BAG-nummeraanduiding, die BO is |
| Omgevingsvergunning | ja | oordeel van de AI | vergunning als bedoeld in de Omgevingswet, die de gemeente verleent |
| Onbegroeid terreindeel | nee | oordeel van de AI | het BO is Terreindeel |
| Onderbemaling | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Opbreking | ja | oordeel van de AI | opbreking van de weg, die de gemeente bij een MOOR-melding behandelt |
| Openbaar hemelwaterstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Openbaar ontwateringsstelsel | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Openbaar vuilwaterstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Openbare ruimtegrens | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Oppervlaktewater | ja | oordeel van de AI | IMBOR-hoofdgroep: oppervlaktewater dat de gemeente beheert |
| Oppervlaktewatersysteem | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Paalconstructie | nee | oordeel van de AI | draagconstructie, beheerd met wat erop zit (bord, installatie) |
| Persleidingstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Privédrainage | nee | oordeel van de AI | drainage op particulier terrein; de gemeente is er volgens de definitie niet verantwoordelijk voor |
| Proces-verbaal-MOOR-melding | nee | oordeel van de AI | verslag bij een MOOR-melding |
| Project | nee | oordeel van de AI | begrenzing van een project |
| Put | nee | oordeel van de AI | put als onderdeel van een riool- of drainagestelsel |
| RTC-sturing | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Recreatiebedrijf | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Regelinrichting | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Reliëfzone | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Riooldrainage | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Rioolstelsel | ja | oordeel van de AI | IMBOR-hoofdgroep: rioolstelsel dat de gemeente voor haar zorgplicht aanlegt en beheert; de soorten rioolstelsel staan in GGM-specialisaties |
| Ruimte | nee | oordeel van de AI | ruimte in een gebouw |
| RuimtelijkGebied | nee | oordeel van de AI | abstracte tussenlaag van IMBOR |
| Scheiding | nee | oordeel van de AI | in de BGT een soort IMGeo-object (Scheiding) |
| Schouwronde | ja | oordeel van de AI | schouwronde waarin de gemeente controleert of de opdrachtnemer de afspraken nakomt |
| Sensor | ja | oordeel van de AI | IMBOR-hoofdgroep: sensor in de openbare ruimte die de gemeente beheert; 18 soorten |
| Spoorverkeerruimte | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Sport- en speldrainage | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Stelsel | nee | oordeel van de AI | abstract begrip uit IMBOR (netwerk van leidingen) |
| Storing | nee | oordeel van de AI | een soort melding: storing |
| Straatmeubilair | ja | oordeel van de AI | IMBOR-hoofdgroep: straatmeubilair dat de gemeente beheert; 51 soorten in GGM-specialisaties |
| Streek | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Systeem | nee | oordeel van de AI | abstract begrip uit IMBOR (samenstelling van stelsels) |
| Terreindeel | ja | oordeel van de AI | IMBOR-hoofdgroep: terreindeel dat de gemeente beheert |
| Terreinriolering | nee | oordeel van de AI | riolering op particulier terrein |
| Transportstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Transportsysteem | nee | oordeel van de AI | abstract begrip uit IMBOR (systemen voor watertransport) |
| Tunneldeel | nee | oordeel van de AI | onderdeel van een tunnel (kunstwerk) |
| Tunnelobject | nee | oordeel van de AI | onderdeel van een tunnel (kunstwerk) |
| Uitvoerder Graafwerkzaamheden | nee | oordeel van de AI | rol van een leverancier die graafwerkzaamheden uitvoert |
| Vacuümriolering | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Vegetatieobject | ja | oordeel van de AI | IMBOR-hoofdgroep: vegetatieobject (zoals een boom of haag) dat de gemeente beheert; 6 soorten |
| Verbeterd gemengd rioolstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Verbeterd gescheiden systeem | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Verbeterd hemelwaterstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Verblijfsobject | nee | oordeel van de AI | IMBOR-kopie van het BAG-verblijfsobject, dat BO is |
| Verharding | nee | oordeel van de AI | het BO is Verhardingsobject |
| Verhardingsobject | ja | oordeel van de AI | IMBOR-hoofdgroep: verhardingsobject (weg, pad, plein) dat de gemeente beheert |
| Verlichtingsobject | ja | oordeel van de AI | IMBOR-hoofdgroep: object van de openbare verlichting dat de gemeente beheert |
| Vertikale drainage | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Verzameldrainage | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Vrijverval drainagestelsel | nee | oordeel van de AI | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Vrijverval rioolstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Vrijverval transportstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Vuilwaterstelsel | nee | oordeel van de AI | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Warmtewinningsnet | nee | oordeel van de AI | warmtenet; de gemeente beheert het niet zelf |
| Waterinrichtingsobject | nee | oordeel van de AI | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Waterobject | nee | oordeel van de AI | het BO is Oppervlaktewater |
| Waterverplaatsingsruimte | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Wegconstructie | nee | oordeel van de AI | opbouw van een weg |
| Weginrichtingsobject | ja | oordeel van de AI | IMBOR-hoofdgroep: object voor de inrichting van de openbare weg (zoals een verkeersdrempel) dat de gemeente beheert; 8 soorten |
| Wegverkeerruimte | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Woonplaatsgrens | nee | oordeel van de AI | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |

### Bouwen en Wonen

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Gebouw | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Plan | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Projectleider | nee | oordeel van de AI | rol van een natuurlijk persoon in een plan |
| Projectontwikkelaar | nee | oordeel van de AI | rol van een niet-natuurlijk persoon in een plan |

### Dak- en thuislozen

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Dakloosheid | ja | oordeel van de AI | periode van dakloosheid van een cliënt, waarop briefadres en nachtopvang steunen; de Bedrijfsarchitectuur-wiki ziet het als BO |

### Diensten

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Aanvraag | ja | oordeel van de AI | aanvraag om dienstverlening onder de Participatiewet, met eigen behandeling tot besluit |
| Beschikking | ja | oordeel van de AI | beschikking: het besluit op schrift, met bezwaar- en beroepsmogelijkheden |
| Besluit | ja | oordeel van de AI | beslissing in een individueel geval, grondslag voor het recht en de dienst |
| Dienst | ja | oordeel van de AI | dienst die een burger afneemt onder de Participatiewet (bijvoorbeeld een uitkering), met looptijd |
| Leveringscomponent | nee | oordeel van de AI | samenstellend deel van een Dienst |
| Leveringsspecificatie | nee | oordeel van de AI | specificatie van de levering van een Dienst |
| Periodiek dienst Bijz. bijstand | nee | oordeel van de AI | volgens de GGM-definitie zelf redundant met leveringscomponenten |
| Regeling | nee | oordeel van de AI | de wet of regeling waaronder een diensttype valt |
| Uitsluitingsgrond | nee | oordeel van de AI | soort voorwaarde bij het recht op een dienst |
| Verstrekkingsvorm | nee | oordeel van de AI | vorm van verstrekking (gift, lening) |
| Voorwaarde | nee | oordeel van de AI | conclusie over een voorwaarde, onderdeel van het recht op een dienst |

### Financien

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Activa | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Bankafschrift | ja | oordeel van de AI | bankafschrift dat de gemeente in haar financiële administratie verwerkt |
| Bankrekening | ja | oordeel van de AI | bankrekening van de gemeente of van een betrokkene, met tenaamstelling |
| Batch | nee | oordeel van de AI | verzameling posten voor automatische verwerking |
| Batchregel | nee | oordeel van de AI | regel van een batch |
| Begroting | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Begrotingregel | nee | oordeel van de AI | regel van een begroting |
| Debiteur | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Doelstelling | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Factuur | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Hoofdrekening | nee | oordeel van de AI | grootboekrekening: indeling van mutaties naar kostensoort |
| Hoofdstuk | nee | oordeel van de AI | onderdeel van een begroting |
| Inkooporder | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Inkooporderregel | nee | oordeel van de AI | regel van een inkooporder |
| Kostenplaats | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Mutatie | ja | oordeel van de AI | boeking in de financiële administratie van de gemeente |
| Opdrachtgever | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Opdrachtnemer | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Product | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Referentiegrootboekrekening | nee | oordeel van de AI | landelijke standaardindeling (RGS), van buiten |
| Taakveld | nee | oordeel van de AI | landelijke indeling van de begroting (BBV); classificatie van kostenplaatsen |
| Verbijzondering | nee | oordeel van de AI | kenmerk van een mutatie |
| Verdeelkenmerk | nee | oordeel van de AI | waarde van een verdeelsleutel voor een kostenplaats |
| Verdeelregel | nee | oordeel van de AI | regel voor de kostenverdeling tussen kostenplaatsen |
| Verdeelsleutel | nee | oordeel van de AI | maatstaf voor de kostenverdeling |
| Werkorder | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### Gemeentebegrafenissen

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Gemeentebegrafenis | ja | match vanuit deze wiki |  |

### Generiek Jeugd en Wmo

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| AOM_AanvraagWmoJeugd | ja | oordeel van de AI | aanvraag om ondersteuning onder de Wmo of de Jeugdwet, met eigen behandeling (gesprek, plan, beschikking) |
| Beperking | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Beschikking | ja | match vanuit deze wiki |  |
| Beschikte Voorziening | ja | oordeel van de AI | voorziening waarover een beschikking is gedaan, met omvang, looptijd en toewijzing |
| Declaratie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Leefgebied | nee | oordeel van de AI | indeling van de zelfredzaamheidmatrix |
| Levering | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Melding Eigen bijdrage | ja | oordeel van de AI | melding voor de eigen bijdrage bij een beschikking, met begin en einde |
| PGB-Toekenning | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Score | nee | oordeel van de AI | score in een zelfredzaamheidmatrix |
| Tarief | nee | oordeel van de AI | bedrag bij een voorziening of contract |
| Team | nee | oordeel van de AI | onderdeel van de organisatie, zonder eigen gegevens behalve naam |
| Toewijzing | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Verplichting Wmo Jeugd | nee | oordeel van de AI | verplichting tegenover een zorgaanbieder: een soort inkooporder |
| Verzoek om Toewijzing | ja | oordeel van de AI | verzoek om toewijzing van een zorgaanbieder (iWmo/iJw) dat de gemeente behandelt |
| Voorziening | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Zelfredzaamheidmatrix | nee | oordeel van de AI | meetinstrument; de scores zijn het gegeven |

### Generieke Entiteiten Erfgoed

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Erfgoed Object | ja | oordeel van de AI | erfgoedobject dat de gemeente registreert; supertype van monument en museumobject |
| Historisch Persoon | nee | oordeel van de AI | natuurlijk persoon uit het verleden: een soort natuurlijk persoon |
| Objectclassificatie | nee | oordeel van de AI | indeling van erfgoedobjecten |

### Griffie

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Aanwezige Deelnemer | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Agendapunt | nee | oordeel van de AI | onderwerp van een vergadering |
| Collegelid | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Dossier | nee | oordeel van de AI | verzameling stukken bij een raadsstuk, alleen een naam |
| Indiener | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Raadscommissie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Raadslid | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Raadsstuk | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Stemming | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Taakveld | nee | oordeel van de AI | landelijke indeling van de begroting (BBV) |
| Vergadering | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### HR

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Aanstellingscontract | ja | oordeel van de AI | aanstelling van een werknemer: abstract supertype van arbeids-, inhuur- en overige overeenkomsten dat gemeenten als begrip kennen |
| Arbeidsovereenkomst | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Beoordeling | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Declaratie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Disciplinaire Maatregel | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Formatieplaats | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Functie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Functiehuis | nee | oordeel van de AI | verzameling functiebeschrijvingen; het BO is de Functie |
| Geweldsincident | ja | oordeel van de AI | incident met agressie of geweld tegen een werknemer, dat de gemeente registreert |
| Individueel Keuzebudget | ja | oordeel van de AI | individueel keuzebudget van een werknemer, met toekenning en besteding |
| Inhuurovereenkomst | nee | oordeel van de AI | een soort aanstellingscontract |
| Looncomponent | nee | oordeel van de AI | bestanddeel van de loonsom van een arbeidsovereenkomst |
| Onderwijsinstituut | nee | oordeel van de AI | een soort niet-natuurlijk persoon |
| Opleiding | ja | oordeel van de AI | opleiding die de gemeente aanbiedt of vergoedt, met prijs en instituut |
| Opleidingsbudget | nee | oordeel van de AI | begroot bedrag van een organisatorische eenheid |
| OverigeAanstelling | nee | oordeel van de AI | een soort aanstellingscontract |
| Relatie | nee | oordeel van de AI | kind of partner van een werknemer: een rol van een natuurlijk persoon |
| Rol | nee | oordeel van de AI | taak van een werknemer in een organisatorische eenheid |
| Sollicitant | nee | oordeel van de AI | rol van een natuurlijk persoon die solliciteert |
| Sollicitatie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Sollicitatiegesprek | nee | oordeel van de AI | gesprek in het kader van een sollicitatie |
| Vacature | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Verlof | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Verzuim | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Werknemer | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### ICT

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Aanvraag | nee | oordeel van de AI | geen attributen of relaties; zegt te weinig |
| Applicatie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| CMDB-item | ja | oordeel van de AI | configuratie-item dat de ICT-afdeling beheert; supertype van 8 soorten |
| Database | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Dienst | ja | oordeel van de AI | dienst uit de dienstencatalogus die een zaaktype start |
| Domein/Taakveld | nee | oordeel van de AI | indeling van diensten en producten |
| Externe Bron | nee | oordeel van de AI | bron van gegevens in het gegevensbeheer |
| Gegeven | nee | oordeel van de AI | element van een gegevensmodel (stereotype, ea_guid) |
| Generalisatie | nee | oordeel van de AI | element van een gegevensmodel (generalisatie, ea_guid) |
| Hardware | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Inventaris | nee | oordeel van de AI | een soort CMDB-item, zonder eigen gegevens |
| Koppeling | ja | oordeel van de AI | koppeling tussen systemen die de ICT-afdeling als configuratie-item beheert; de Bedrijfsarchitectuur-wiki ziet het als BO |
| Licentie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Linkbaar CMDB-item | nee | oordeel van de AI | abstracte tussenlaag van CMDB-item zonder eigen gegevens |
| Log | nee | oordeel van de AI | wijzigingslog van een CMDB-item |
| Melding | nee | oordeel van de AI | geen attributen of relaties in dit beleidsdomein |
| Netwerkcomponent | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Notitie | nee | oordeel van de AI | aantekening bij een applicatie |
| Package | nee | oordeel van de AI | bestand of map van een applicatie |
| Product | nee | oordeel van de AI | duplicaat: dezelfde definitie als Product in Financien, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| Server | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Software | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Storing | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Telefoniegegevens | nee | oordeel van de AI | geen attributen of relaties |
| Toegangsmiddel | nee | oordeel van de AI | een soort CMDB-item, zonder eigen gegevens |
| Versie | nee | oordeel van de AI | versie van een applicatie |
| Vervoersmiddel | nee | oordeel van de AI | een soort CMDB-item, zonder eigen gegevens |
| Wijzigingsverzoek | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### Inburgering

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Asielstatushouder | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Brede Intake | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Examen | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Gezinsmigrant en Overige migrant | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Inburgeraar | ja | oordeel van de AI | inburgeringsplichtige die de gemeente begeleidt: een eigen begrip met een eigen werkwijze (brede intake, PIP) |
| InburgeringsAanbod | ja | Bedrijfsarchitectuur-wiki |  |
| Inburgeringsplicht | ja | Bedrijfsarchitectuur-wiki |  |
| Inburgeringstermijn | ja | Bedrijfsarchitectuur-wiki |  |
| Inburgeringstraject | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Leerroute | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| MAP | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Ontheffing | ja | Bedrijfsarchitectuur-wiki |  |
| PIP | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| PVT | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Subdoel Aandachtspunt | nee | oordeel van de AI | deel van het persoonlijk plan inburgering |
| Subdoel Ontwikkelwens | nee | oordeel van de AI | deel van het persoonlijk plan inburgering |
| Verblijfplaats AZC | nee | oordeel van de AI | verblijfsadres in een AZC |
| Voorbereiding op Inburgering | ja | Bedrijfsarchitectuur-wiki |  |
| Vreemdeling | nee | oordeel van de AI | natuurlijk persoon zonder Nederlandse nationaliteit; de gemeente werkt met de specialisatie Inburgeraar |
| Vrijstelling | ja | Bedrijfsarchitectuur-wiki |  |

### Inkoop

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Aanbesteding | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Aanbesteding Inhuur | ja | oordeel van de AI | aanbesteding voor inhuur, met publicatie, kandidaten en gunning |
| Aankondiging | nee | oordeel van de AI | publicatie van een aanbesteding |
| Aanvraag Inkooporder | ja | oordeel van de AI | aanvraag voor een inkooporder die als zaak wordt afgehandeld |
| CPV-code | nee | oordeel van de AI | Europese codelijst |
| Contract | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Gunning | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Inkooppakket | nee | oordeel van de AI | indeling van uitgaven in pakketten (met CPV-codes) |
| Inschrijving | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Kandidaat | nee | oordeel van de AI | persoon die een leverancier aanbiedt bij een inhuuraanbesteding |
| Leverancier | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Offerte | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Offerteaanvraag | ja | oordeel van de AI | offerteaanvraag aan leveranciers, met eigen sluitingsdatum |
| Uitnodiging | nee | oordeel van de AI | uitnodiging in een inhuuraanbesteding |

### Jeugdbescherming en reclassering

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Informering | nee | oordeel van de AI | vastlegging van het informeren bij een incident; definitie ontbreekt |
| Leefgebied | nee | oordeel van de AI | indeling van zorgen naar leefgebied |
| Zorgelijke Situatie | nee | oordeel van de AI | situatieschets bij een zorgmelding |
| Zorgmelding | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### Leerplicht en Leerlingenvervoer

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Aanvraag Leerlingenvervoer | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| AanvraagOfMelding | nee | oordeel van de AI | aanvraag of verzuimmelding in de leerplicht: een soort aanvraag of melding |
| Beschikking Leerlingenvervoer | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Beslissing | ja | oordeel van de AI | beslissing van de leerplichtambtenaar over een leerling; supertype van 5 soorten |
| Doorgeleiding OM | nee | oordeel van de AI | een soort beslissing in de leerplicht |
| HALT-verwijzing | nee | oordeel van de AI | een soort beslissing in de leerplicht |
| Klacht Leerlingenvervoer | ja | oordeel van de AI | klacht over het leerlingenvervoer die de gemeente behandelt |
| Leerplichtambtenaar | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Procesverbaal Onderwijs | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Vervoerder | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Verzuimmelding | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Vrijstelling | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Ziekmelding Leerlingenvervoer | ja | oordeel van de AI | ziekmelding die het leerlingenvervoer van een leerling stopt |

### Mobiliteit

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Stremming | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Strooiroute | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Verkeersbesluit | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Verkeerstelling | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### Model Inkomen

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Inkomensvoorziening | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Regeling | ja | oordeel van de AI | regeling voor inkomensondersteuning die aan een cliënt is toegekend, met looptijd |

### Monumenten

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Ambacht | nee | oordeel van de AI | kenmerk van een monument |
| Beschermde Status | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Bouwactiviteit | nee | oordeel van de AI | kenmerk van een monument (bouwjaar) |
| Bouwstijl | nee | oordeel van de AI | kenmerk van een monument |

### Musea

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Activiteit | nee | oordeel van de AI | onderdeel van een museumprogramma |
| Balieverkoop | ja | oordeel van de AI | verkoop aan de balie van een museum, met prijs en kanaal |
| Balieverkoop Entreekaart | nee | oordeel van de AI | een soort balieverkoop |
| Belanghebbende | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Bruikleen | ja | oordeel van de AI | bruikleen van een museumobject, met aanvraag, toestemming en looptijd |
| Collectie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Doelgroep | nee | oordeel van de AI | indeling van museumrelaties |
| Entreekaart | nee | oordeel van de AI | een soort museumproduct; Product in Musea is zelf geen BO (duplicaat) |
| Incident | ja | oordeel van de AI | incident met schade aan een museumobject, dat het museum registreert |
| Lener | nee | oordeel van de AI | rol van een rechtspersoon die iets leent |
| Mailing | nee | oordeel van de AI | verzending aan museumrelaties |
| Museumobject | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Museumrelatie | nee | oordeel van de AI | rol van een rechtspersoon in relatie tot het museum |
| Prijs | nee | oordeel van de AI | prijs van een product |
| Product | nee | oordeel van de AI | duplicaat: dezelfde definitie als Product in Financien, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| Programma | ja | oordeel van de AI | programma van een museum in een periode, met activiteiten en kostenplaats |
| Reservering | ja | oordeel van de AI | reservering van een zaal, voorziening of activiteit |
| Rondleiding | nee | oordeel van de AI | onderdeel van een museumactiviteit |
| Samensteller | nee | oordeel van de AI | rol van een medewerker die een tentoonstelling samenstelt |
| Standplaats | nee | oordeel van de AI | plaats van een museumobject |
| Tentoonstelling | ja | oordeel van de AI | tentoonstelling van een museum, met looptijd, bruiklenen en samensteller |
| Voorziening | nee | oordeel van de AI | reserveerbaar middel van het museum |
| Winkelverkoopgroep | nee | oordeel van de AI | groepering van verkopen, zonder gegevens |
| Zaal | nee | oordeel van de AI | ruimte in een museumgebouw |

### Normafwijking

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Boete | ja | Bedrijfsarchitectuur-wiki |  |
| Maatregel | ja | Bedrijfsarchitectuur-wiki |  |
| Normafwijking | ja | Bedrijfsarchitectuur-wiki |  |

### Omgevingswet

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Activiteit | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Bevoegd Gezag | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Conclusie | nee | oordeel van de AI | een soort toepasbare regel |
| Gebiedsaanwijzing | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Gemachtigde | nee | oordeel van de AI | rol van een persoon die een initiatiefnemer vertegenwoordigt |
| Idealisatie | nee | oordeel van de AI | interpretatie van de begrenzing van een locatie |
| Indieningsvereisten | nee | oordeel van de AI | een soort toepasbare regel |
| Initiatiefnemer | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Instructieregel | nee | oordeel van de AI | een soort juridische regel |
| Juridische Regel | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Maatregelen | nee | oordeel van de AI | een soort toepasbare regel |
| Norm | ja | oordeel van de AI | omgevingswaarde of omgevingsnorm die de gemeente in het omgevingsplan vastlegt |
| Normwaarde | nee | oordeel van de AI | waarde van een norm |
| Omgevingsdocument | ja | oordeel van de AI | omgevingsdocument (zoals het omgevingsplan) dat de gemeente vaststelt |
| Omgevingsnorm | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Omgevingswaarde | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Omgevingswaarderegel | nee | oordeel van de AI | een soort juridische regel |
| Project | nee | oordeel van de AI | duplicaat: dezelfde definitie als Project in Organisatie-indeling, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| Projectlocatie | nee | oordeel van de AI | plaats van een project |
| Regel voor Iedereen | nee | oordeel van de AI | een soort juridische regel |
| Toepasbare Regel | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Uitvoerende instantie | nee | oordeel van de AI | onderdeel van het bevoegd gezag |
| Uitvoeringsregel | nee | oordeel van de AI | uitwerking van een toepasbare regel |
| Verzoek | ja | oordeel van de AI | verzoek aan het bevoegd gezag (aanvraag of melding via het Omgevingsloket), met eigen behandeling |

### Onderwijs

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Inschrijving | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Leerjaar | nee | oordeel van de AI | codering van het leerjaar |
| Leerling | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Loopbaanstap | nee | oordeel van de AI | stap in een onderwijsloopbaan |
| Onderwijsloopbaan | nee | oordeel van de AI | verzameling loopbaanstappen van een leerling |
| Onderwijsniveau | nee | oordeel van de AI | niveau van onderwijs |
| Ouder Of Verzorger | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| School | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Startkwalificatie | nee | oordeel van de AI | kenmerk van een leerling (diploma behaald) |
| Uitschrijving | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### Organisatie-indeling

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Programma | ja | oordeel van de AI | programma dat samenhangende projecten coördineert |
| Project | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### Parkeren

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Belprovider | nee | oordeel van de AI | rol van een leverancier van mobiele parkeerdiensten |
| MulderFeit | ja | oordeel van de AI | administratieve sanctie (Wet Mulder) voor parkeren, die de gemeente oplegt; de Bedrijfsarchitectuur-wiki ziet het als BO |
| Naheffing | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Parkeergarage | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Parkeerrecht | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Parkeerscan | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Parkeervergunning | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Parkeervlak | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Parkeerzone | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Voertuig | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### RGBZPlus

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Bedrijfsproces | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Besluit | ja | match vanuit deze wiki |  |
| Betaling | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Betrokkene | nee | oordeel van de AI | rol van een persoon of organisatie in een zaak |
| Document | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Heffing | ja | match vanuit deze wiki |  |
| Klantcontact | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Medewerker | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Object | nee | oordeel van de AI | abstract verzamelbegrip voor elk object waarop een zaak betrekking kan hebben |
| Offerte | nee | oordeel van de AI | duplicaat: dezelfde definitie als Offerte in Inkoop, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| OrganisatorischeEenheid | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Status | nee | oordeel van de AI | status van een zaak |
| VestigingVanZaakbehandelendeOrganisatie | nee | oordeel van de AI | vestiging van de eigen organisatie; het begrip is Vestiging |
| ZAAK - Origineel | nee | oordeel van de AI | kopie van Zaak uit het RGBZ (naam "Origineel"), zonder relaties |
| Zaak | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Zaaktype | ja | oordeel van de AI | zaaktype uit de zaaktypecatalogus die de gemeente beheert, met eigen versies; de Bedrijfsarchitectuur-wiki ziet het als BO |

### RSGBPlus

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| AdresseerbaarObjectAanduiding | nee | oordeel van de AI | archiefkopie in RSGB archief; RSGB-supertype met dezelfde definitie als Nummeraanduiding |
| Appartementsrecht | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Appartementsrechtsplitsing | nee | oordeel van de AI | splitsing van een kadastrale onroerende zaak in appartementsrechten |
| BegroeidTerreindeel | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| BenoemdObject | nee | oordeel van de AI | archiefkopie in RSGB archief; abstract RSGB-supertype (gebouwd object of benoemd terrein) |
| BenoemdTerrein | nee | oordeel van de AI | archiefkopie in RSGB archief; abstract RSGB-supertype (standplaats, ligplaats, overig benoemd terrein) |
| Briefadres | ja | match vanuit deze wiki |  |
| Buurt | nee | oordeel van de AI | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| FunctioneelGebied | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| GebouwdObject | nee | oordeel van de AI | archiefkopie in RSGB archief; abstract RSGB-supertype (verblijfsobject of overig gebouwd object) |
| Gebouwinstallatie | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Gemeente | nee | oordeel van de AI | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| Huishouden | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| IngeschrevenPersoon | ja | match vanuit deze wiki |  |
| Ingezetene | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Inrichtingselement | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| KadastraalPerceel | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| KadastraleGemeente | nee | oordeel van de AI | landelijke tabel van het Kadaster |
| KadastraleOnroerendeZaak | ja | oordeel van de AI | kadastrale onroerende zaak: een begrip dat gemeenten kennen (WOZ, grondzaken); supertype van perceel en appartementsrecht |
| KadastraleOnroerendeZaakAantekening | nee | oordeel van de AI | aantekening bij een kadastrale onroerende zaak |
| Kunstwerkdeel | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Land | nee | oordeel van de AI | landelijke tabel (Landentabel) |
| LandOfgebied | nee | oordeel van de AI | landelijke tabel (Landentabel) |
| MaatschappelijkeActiviteit | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Nationaliteit | ja | oordeel van de AI | nationaliteit van een natuurlijk persoon in de BRP, met verkrijging en verlies |
| Nationaliteit | nee | oordeel van de AI | landelijke tabel (Nationaliteitentabel) |
| NatuurlijkPersoon | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| NederlandseNationaliteitIngeschrevenPersoon | ja | oordeel van de AI | het goedgekeurde wiki-element Nederlanderschap matcht hierop; het GGM heeft het als groepattribuutsoort, maar de wiki ziet het als BO |
| NietNatuurlijkPersoon | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Nummeraanduiding | nee | oordeel van de AI | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| ObjecttypeA | nee | oordeel van de AI | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeB | nee | oordeel van de AI | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeC | nee | oordeel van de AI | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeD | nee | oordeel van de AI | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeE | nee | oordeel van de AI | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeF | nee | oordeel van de AI | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeG | nee | oordeel van de AI | voorbeeldobject uit de tekenwijze van het RSGB |
| OnbegroeidTerreindeel | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Onbestemd Adres | nee | oordeel van de AI | adres zonder vastgesteld adresseerbaar object; een bijzonder geval van een adres |
| OndersteunendWaterdeel | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| OndersteunendWegdeel | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| OpenbareRuimte | nee | oordeel van de AI | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| Overbruggingsdeel | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| OverigBenoemdTerrein | nee | oordeel van de AI | RSGB-object (overig benoemd terrein): een soort adresseerbaar object |
| OverigBouwwerk | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| OverigGebouwdObject | nee | oordeel van de AI | RSGB-object (overig gebouwd object): een soort adresseerbaar object |
| OverigeAdresseerbaarObjectAanduiding | nee | oordeel van de AI | aanduiding van een overig gebouwd object of benoemd terrein: een soort nummeraanduiding |
| OverigeScheiding | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Pand | nee | oordeel van de AI | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| Partij | nee | oordeel van de AI | landelijke tabel van de BRP |
| Provincie | nee | oordeel van de AI | landelijke tabel; geen relaties |
| Rechtspersoon | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Reisdocument | ja | match vanuit deze wiki |  |
| Scheiding | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Spoor | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Tenaamstelling | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Tunneldeel | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Vegetatieobject | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| VerblijfadresIngeschrevenPersoon | ja | oordeel van de AI | het goedgekeurde wiki-element Verblijfplaats matcht hierop; het GGM heeft het als groepattribuutsoort, maar de wiki ziet het als BO |
| Verblijfsobject | nee | oordeel van de AI | archiefkopie in RSGB archief; de levende kopie Verblijfsobject in BAG wordt BO en neemt het oude BO over |
| Verblijfstitel | ja | oordeel van de AI | verblijfstitel van een vreemdeling in de BRP, met ingang en einde |
| Vestiging | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| WOZ-Waarde | ja | oordeel van de AI | WOZ-waarde die de gemeente per peildatum vaststelt en beschikt, met eigen bezwaar; de Bedrijfsarchitectuur-wiki ziet het als BO |
| WOZ-deelobject | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| WOZ-object | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Waterdeel | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Wegdeel | nee | oordeel van de AI | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Wijk | nee | oordeel van de AI | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| Woonplaats | nee | oordeel van de AI | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| ZakelijkRecht | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Zekerheidsrecht | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### Reden aanvraag

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Andere reden afwijkende startdatum | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Andere reden verzoek | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopt betaald werk | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopt of verkocht eigen bedrijf | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopte bijstanduitkering | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopte detentie | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopte of verlaagde alimentatie | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopte studiefinanciering | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopte uitkering | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Ingang bijstandsuitkering | nee | oordeel van de AI | gegevens over de ingangsdatum bij een aanvraag om levensonderhoud |
| Levenssituatie::Levenssituatie | nee | oordeel van de AI | abstracte reden zonder gegevens |
| Opname instelling | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Overleden partner | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Verbroken relatie | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Vertrek uit asielzoekerscentrum | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Wachten DigiD | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Wachten beslissing instantie | nee | oordeel van de AI | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |

### Samenwerkomgeving

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| AgendaItem | nee | oordeel van de AI | afspraak in de mailbox van een team |
| Bestand | nee | oordeel van de AI | bestand in de samenwerkomgeving |
| Bibliotheek | nee | oordeel van de AI | groepering van bestanden in de samenwerkomgeving |
| Chatbericht | nee | oordeel van de AI | bericht in een kanaal |
| Emailbericht | nee | oordeel van de AI | bericht in de mailbox van een team |
| Kanaal | nee | oordeel van de AI | onderdeel van de samenwerkomgeving |
| Kolom | nee | oordeel van de AI | veld van een lijst |
| Lijst | nee | oordeel van de AI | lijst in de samenwerkomgeving |
| Lijstitem | nee | oordeel van de AI | waarde in een lijst |
| Mailbox | nee | oordeel van de AI | mailbox van een team |
| Samenwerkomgeving | ja | oordeel van de AI | digitale werkomgeving van een team (zoals een Teams- of SharePoint-site) die de gemeente beheert en archiveert |
| Team | nee | oordeel van de AI | groep leden van een samenwerkomgeving |
| Teamlid | nee | oordeel van de AI | medewerker of externe persoon als lid van een team |
| Teamlidmaatschap | nee | oordeel van de AI | lidmaatschap van een teamlid |
| Teamtaak | nee | oordeel van de AI | taak in de mailbox van een team |

### Schuldhulpverlening

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Aanmelding | nee | oordeel van de AI | fase van het schuldhulptraject |
| Begeleiding | nee | oordeel van de AI | fase van het schuldhulptraject |
| Contactpersoon | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Crisisinterventie | nee | oordeel van de AI | fase van het schuldhulptraject |
| InformatieEnAdvies | nee | oordeel van de AI | fase van het schuldhulptraject |
| Inkomen | nee | oordeel van de AI | inkomen in de leefsituatie van een cliënt |
| Intake | nee | oordeel van de AI | fase van het schuldhulptraject |
| Leefsituatie | nee | oordeel van de AI | financiële en sociale situatie van een cliënt op een moment |
| Moratorium | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Nazorg | nee | oordeel van de AI | fase van het schuldhulptraject |
| Ondernemer | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Oplossing | nee | oordeel van de AI | fase van het schuldhulptraject (de schuldregeling of kwijtschelding) |
| Partner | nee | oordeel van de AI | rol van een natuurlijk persoon in de leefsituatie van een cliënt |
| PlanVanAanpak | ja | oordeel van de AI | plan van aanpak in de schuldhulpverlening, dat de Wgs voorschrijft en dat de gemeente vaststelt |
| Schuld | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Schuldeiser | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Schuldhulporganisatie | nee | oordeel van de AI | een soort niet-natuurlijk persoon |
| Schuldhulptraject | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Schuldregeling | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Stabilisatie | nee | oordeel van de AI | fase van het schuldhulptraject |
| Uitstroom | nee | oordeel van de AI | gegevens over de beëindiging van een schuldhulptraject |
| VoorlopigeVoorziening | nee | oordeel van de AI | tijdelijke regeling binnen een schuldhulptraject |
| WSNP-traject | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| WSNP-verklaring | nee | oordeel van de AI | document in een schuldhulptraject, zonder gegevens of relaties |
| Woningbezit | nee | oordeel van de AI | woningbezit in de leefsituatie van een cliënt |

### Sociaal Domein Generiek

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Alimentatie | nee | oordeel van de AI | een soort inkomstencomponent |
| Ander inkomen | nee | oordeel van de AI | een soort inkomstencomponent |
| Bankrekening | nee | oordeel van de AI | bankrekening als vermogensbestanddeel van een cliënt |
| Beslag op inkomen | nee | oordeel van de AI | een soort kostencomponent |
| Betaald werk | nee | oordeel van de AI | een soort inkomstencomponent |
| Client | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Clientbegeleider | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Dertiende maand - eindejaarsuitkering | nee | oordeel van de AI | een soort inkomstencomponent |
| Draagkracht | ja | Bedrijfsarchitectuur-wiki |  |
| Eigen bedrijf | nee | oordeel van de AI | een soort inkomstencomponent |
| Eigen bijdrage | ja | Bedrijfsarchitectuur-wiki |  |
| Gerechtelijke uitspraak | nee | oordeel van de AI | grondslag van een gezagsverhouding, zonder eigen gegevens |
| Gezagsverhouding | ja | oordeel van de AI | gezag of curatele over een persoon, met ingang en einde, dat de gemeente registreert |
| Heffingskorting | nee | oordeel van de AI | een soort inkomstencomponent |
| Hobby | nee | oordeel van de AI | een soort inkomstencomponent |
| Huishouden → Feitelijk huishouden | ja | oordeel van de AI | eigen definitie: de personen die in een woning samen een huishouden voeren en dezelfde voorzieningen gebruiken, wat het sociaal domein vaststelt; Huishouden in RSGBPlus is de geregistreerde samenlevingsvorm op een adres. Overwogen namen: Feitelijk huishouden, Leefeenheid |
| Hypotheek | nee | oordeel van de AI | een soort vermogenscomponent |
| Incident | ja | oordeel van de AI | incident waarop een zorgelijke situatie berust, met tijd, plaats en informering van betrokkenen |
| Inkomstencomponent | ja | oordeel van de AI | inkomsten van een cliënt die de gemeente vastlegt en controleert voor het recht op een dienst; supertype van alle soorten inkomsten |
| Inkomstenverhouding | nee | oordeel van de AI | groepering van inkomstencomponenten van een cliënt |
| Inkomstenvermindering | nee | oordeel van de AI | een soort inkomstencomponent |
| Kostencomponent | ja | oordeel van de AI | kosten van een cliënt die het berekende inkomen verlagen en die de gemeente vastlegt; supertype van 4 soorten |
| Leverancier | nee | oordeel van de AI | duplicaat: dezelfde definitie als Leverancier in Inkoop, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| Loonbeslag | nee | oordeel van de AI | een soort inkomstencomponent |
| Maaltijdvergoeding | nee | oordeel van de AI | een soort inkomstencomponent |
| Motorvoertuig | nee | oordeel van de AI | een soort vermogenscomponent |
| Onderhoudsplicht | nee | oordeel van de AI | wettelijke plicht binnen een onderhoudsverhouding |
| Onderhoudsverhouding | nee | oordeel van de AI | verhouding tussen onderhoudsplichtige en onderhoudsgerechtigde |
| Onkostenvergoeding | nee | oordeel van de AI | een soort inkomstencomponent |
| Onroerend goed | nee | oordeel van de AI | een soort vermogenscomponent |
| Pensioen | nee | oordeel van de AI | een soort inkomstencomponent |
| Primair inkomstencomponent | nee | oordeel van de AI | tussenlaag van Inkomstencomponent zonder eigen gegevens |
| Profiel | nee | oordeel van de AI | bundeling van gegevens van een cliënt; definitie ontbreekt |
| Reiskosten naar het werk | nee | oordeel van de AI | een soort kostencomponent |
| Reiskostenvergoeding | nee | oordeel van de AI | een soort inkomstencomponent |
| Relatie | nee | oordeel van de AI | rol van een natuurlijk persoon tegenover een cliënt |
| Secundair inkomstencomponent | nee | oordeel van de AI | tussenlaag van Inkomstencomponent zonder eigen gegevens |
| Sociale Groep | nee | oordeel van de AI | groep waartoe een persoon behoort |
| Sociale Relatie | nee | oordeel van de AI | relatie tussen personen |
| Stadspas | ja | besluit van de redacteur |  |
| Stage | nee | oordeel van de AI | een soort inkomstencomponent |
| Studiefinanciering | nee | oordeel van de AI | een soort inkomstencomponent |
| Te betalen alimentatie | nee | oordeel van de AI | een soort kostencomponent |
| Uitkering | nee | oordeel van de AI | een soort inkomstencomponent |
| Vakantiegeld | nee | oordeel van de AI | een soort inkomstencomponent |
| Vergoeding | nee | oordeel van de AI | een soort inkomstencomponent |
| Vergoeding in natura | nee | oordeel van de AI | een soort inkomstencomponent |
| Vermogenscomponent | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Vrijlating inkomsten | nee | oordeel van de AI | deel van de inkomsten dat bij de berekening buiten beschouwing blijft |
| Waardepeiling | nee | oordeel van de AI | waarde van een vermogenscomponent op een peilmoment |

### Sociale Teams

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Behandeling | nee | oordeel van de AI | onderdeel van een sociaal-teamdossier |
| Bijzonderheid | nee | oordeel van de AI | onderdeel van een sociaal-teamdossier |
| Caseaanmelding | nee | oordeel van de AI | aanmelding binnen een sociaal-teamdossier, alleen een datum |
| Doelstelling | nee | oordeel van de AI | onderdeel van een sociaal-teamdossier |
| SociaalTeamDossier | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |

### Sport

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Afnemer | nee | oordeel van de AI | rol van een persoon die een sportlocatie gebruikt |
| Belijning | nee | oordeel van de AI | onderdeel van een sportveld |
| Bezetting | nee | oordeel van de AI | aantal deelnemers |
| Binnenlocatie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Gebruik | ja | oordeel van de AI | gebruik van een sportlocatie door een afnemer in een periode, dat tot een factuur leidt |
| Onderhoudskosten | nee | oordeel van de AI | bedrag |
| Rooster | ja | oordeel van de AI | rooster van een sportlocatie dat een organisatorische eenheid onderhoudt, met status en looptijd |
| Roosteractiviteit | nee | oordeel van de AI | activiteit in een rooster |
| Sportlocatie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Sportmateriaal | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Sportpark | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Sportvereniging | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Veld | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Zwembad | nee | oordeel van de AI | bassin in een zwembadgebouw op een sportlocatie |

### Subsidies

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Rapportagemoment | nee | oordeel van de AI | moment van verantwoording bij een subsidie |
| Sector | nee | oordeel van de AI | indeling van subsidies naar sector |
| Subsidie | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Subsidieaanvraag | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Subsidiebeschikking | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Subsidieprogramma | ja | oordeel van de AI | subsidieprogramma waaruit de gemeente samenhangende subsidies verleent, met looptijd en begroting |
| Taak | nee | oordeel van de AI | activiteiten in het kader van een subsidie |

### Terug- en invordering

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Aflossing | ja | Bedrijfsarchitectuur-wiki |  |
| Aflossingsplan | ja | Bedrijfsarchitectuur-wiki |  |
| Afschrijving | ja | Bedrijfsarchitectuur-wiki |  |
| Debiteur → Invorderingsdebiteur | ja | oordeel van de AI | eigen definitie: een persoon op wie de gemeente vorderingen heeft in de terug- en invordering, met aflossingsplan en leenbijstand; Debiteur in Financien is iemand aan wie de gemeente heeft geleverd. Overwogen namen: Invorderingsdebiteur, Terugvorderingsdebiteur |
| Interventie | ja | Bedrijfsarchitectuur-wiki |  |
| Kwijtschelding | ja | Bedrijfsarchitectuur-wiki |  |
| Loonbeslagafspraak | nee | oordeel van de AI | een soort aflossingsafspraak, onderdeel van een aflossingsplan; Aflossingsafspraak is geen BO |
| Restitutie | ja | Bedrijfsarchitectuur-wiki |  |
| Vordering | ja | Bedrijfsarchitectuur-wiki |  |

### Vastgoed

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Aanbesteding Vastgoed | nee | oordeel van de AI | een soort aanbesteding |
| CultuurOnbebouwd | nee | oordeel van de AI | soort cultuur van een onroerende zaak |
| Eigenaar | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Gebruiksdoel | nee | oordeel van de AI | gebruiksdoel van een gebouwd object |
| Huurder | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Inspectie | ja | oordeel van de AI | inspectie van een vastgoedobject die tot een meerjarenonderhoudsplan leidt |
| LocatieaanduidingWozObject | nee | oordeel van de AI | nadere locatie van een WOZ-object |
| MJOP | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Offerte | nee | oordeel van de AI | duplicaat: dezelfde definitie als Offerte in Inkoop, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| Pachter | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Vastgoed Contract | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Vastgoedobject | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Verhuurbaar Eenheid | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| WOZ-Belang | ja | oordeel van de AI | belang van een persoon bij een WOZ-object (eigenaar of gebruiker), waarop de WOZ-beschikking steunt; de Bedrijfsarchitectuur-wiki ziet het als BO |
| Werkbon | ja | oude markering, bevestigd door de Bedrijfsarchitectuur-wiki |  |
| Zakelijk Recht | nee | oordeel van de AI | een soort zakelijk recht |

### Vroegsignalering

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Contactpersoon | nee | oordeel van de AI | contactgegevens van een aanleverende organisatie |
| Contactpoging | ja | Bedrijfsarchitectuur-wiki |  |
| Signaalpartner | ja | Bedrijfsarchitectuur-wiki |  |
| Vroegsignaal | ja | Bedrijfsarchitectuur-wiki |  |
| Vroegsignaalzaak | ja | Bedrijfsarchitectuur-wiki |  |

### Werk

| Entiteit | BO | Grond | Reden of regel |
|---|---|---|---|
| Flexibiliteit | nee | oordeel van de AI | kenmerk van een werkzoekende |
| Loonkostensubsidie | ja | Bedrijfsarchitectuur-wiki |  |
| Ontheffing | ja | Bedrijfsarchitectuur-wiki |  |
| Opleidingsnaam | nee | oordeel van de AI | naam van een opleiding |
| OpleidingsnaamGecodeerd | nee | oordeel van de AI | codering van een opleidingsnaam |
| OpleidingsnaamOngecodeerd | nee | oordeel van de AI | naam van een opleiding als tekst |
| Reintegratievoorziening | ja | Bedrijfsarchitectuur-wiki |  |
| Vaardigheidsvaststelling | nee | oordeel van de AI | vastgestelde vaardigheid van een werkzoekende |
| Werkzaamheden als mantelzorger | nee | oordeel van de AI | werkzaamheden van een werkzoekende naast arbeid |
| Werkzoekende | ja | Bedrijfsarchitectuur-wiki |  |

## Gefilterd

| Regel | Betekenis | Aantal |
|---|---|---|
| enumeratie | waardelijst, geen object | 838 |
| geen-objecttype | class zonder stereotype Objecttype: techniek of tekenhulp | 43 |
| technisch-package | attribuutgroep, codetabel, verouderd of extern | 60 |
| imbor-bovenlaag | abstracte indeling van IMBOR, geen beheerobject | 6 |
| imbor-subtype | IMBOR onder het hoofdgroepniveau: staat in GGM-specialisaties van zijn hoofdgroep | 442 |
| typering | naam van een typering (-type, -soort, Soort, Type, Categorie) | 48 |
