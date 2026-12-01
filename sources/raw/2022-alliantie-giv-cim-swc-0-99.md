Catalogus conceptueel model: Conceptueel informatiemodel SWC

Het MIM conceptuele informatiemodel (CIM) Softwarecatalogus (SWC) beschrijft de gegevensdefinitie van het informatiedomein van de gemeenschappelijke softwarecatalogus van de Alliantie. De De Alliantie bestaat uit de partijen: het Nederlands Instituut Publieke Veiligheid, GGD GHOR Nederland, Kennisnet, Het Waterschapshuis en VNG Realisatie. Een conceptueel model is geheel technologie onafhankelijk en bevat alleen voor alle alliantie partijen gemeenschappelijke modelelementen. Hiermee wordt bedoeld dat er bijvoorbeeld geen extra attribuutsoorten worden opgenomen die afhankelijk zijn van specifiek beleid binnen een sector. Het model is modulair in domeinen opgezet zodat het ruimte biedt voor uitbreiding. Er is gekozen om gebruik te maken van relatieklassen, de inhoud van deze klassen staan beschreven binnen de specifiekere domeinmodellen. Het CIM SWC is bedoeld als communicatiemiddel om de scope van de SWC verder af te bakenen. Met behulp van dit model kunnen gesprekken worden gevoerd over de inhoud en kan een softwareontwikkelaar bepalen of deze scope bouwbaar is. Op zichzelf is het CIM SCW niet een volledige en bouwbare beschrijving, maar het kan worden doorontwikkeld tot een MIM logisch informatiemodel die dat wel is.

Deze documentatie van het conceptueel model is laatst bijgewerkt op October 11, 2022 at 15:27:37.

# Proloog

De softwarecatalogus (SWC) wordt momenteel gebruikt door meerdere publieke organisaties. Het
onderliggende softwareplatform (Drupal 7) is echter end-of-life per november 2023 (met eventuele
optie tot verlenging). Overzetten naar een nieuwere versie van Drupal zou in de praktijk een
complete herbouw betekenen.

Het Nederlands Instituut Publieke Veiligheid, GGD GHOR Nederland, Kennisnet, Het Waterschapshuis
en VNG Realisatie, hierna te noemen de Alliantie, die gebruik maken van de huidige
softwarecatalogus, zijn een samenwerking aangegaan en hebben daarbinnen in de periode oktober
2021 – mei 2022 een onderzoek laten uitvoeren naar mogelijkheden voor een toekomstige
softwarecatalogus. Het resultaat van het onderzoek is tijdens een stuurgroepoverleg in mei 2022
goedgekeurd.

Eén van de belangrijkste conclusies uit het onderzoek is dat de SWC-use-case vooral een dataintegratie
vraagstuk betreft. In de situatie van de huidige Softwarecatalogus is de (meta)data
verzameld op één plek, nl. de SWC zelf. Echter, op heel veel plekken in de verschillende sectoren
wordt ook relevante informatie over applicaties verzameld en opgeslagen om diverse redenen, zoals
ten behoeve van operationeel beheer, informatiebeveiliging, privacywetgeving en bedrijfsvoering.
Niet alleen de gebruikende organisaties zoals gemeenten (in hun CMDB’s), maar ook de leveranciers
hebben relevante informatie beschikbaar over hun producten. Het richtinggevende advies in het
onderzoek is dan ook: kies voor een ecosysteem op basis van een vijflaags-architectuur met
(waarschijnlijk) een soort Softwarecatalogus als centrale component.

De Alliantie stelt voor een afsprakenstelsel op te zetten om knelpunten in de gegevensuitwisseling op
te lossen met richtlijnen ten aanzien van de te gebruiken gemeenschappelijke taal
(gemeenschappelijk informatiemodel) en ook ten aanzien van de andere architectuurlagen.
Bijvoorbeeld hoe data beschikbaar te stellen, wie welke data mag bewerken; maar ook bijv. hoe de
toegang te regelen tot de gegevens (richtlijnen voor elke architectuurlaag)
Als eerste stap heeft de Stuurgroep van de Alliantie besloten tot het ontwikkelen van een
gemeenschappelijk informatiemodel conform de MIM-standaard.

## Gegevensdefinitie

Deze tekst is normatief.

### Model Conceptueel informatiemodel SWC

01 CIM SWC Kernobjecten - overzicht

Het MIM conceptuele informatiemodel (CIM) Softwarecatalogus (SWC) beschrijft de gegevensdefinitie
van het informatiedomein van de gemeenschappelijke softwarecatalogus van de Alliantie.
De De Alliantie bestaat uit de partijen: het Nederlands Instituut Publieke Veiligheid,
GGD GHOR Nederland, Kennisnet, Het Waterschapshuis en VNG Realisatie. Een conceptueel
model is geheel technologie onafhankelijk en bevat alleen voor alle alliantie partijen
gemeenschappelijke modelelementen. Hiermee wordt bedoeld dat er bijvoorbeeld geen
extra attribuutsoorten worden opgenomen die afhankelijk zijn van specifiek beleid
binnen een sector. Het model is modulair in domeinen opgezet zodat het ruimte biedt
voor uitbreiding. Er is gekozen om gebruik te maken van relatieklassen, de inhoud
van deze klassen staan beschreven binnen de specifiekere domeinmodellen. Het CIM SWC
is bedoeld als communicatiemiddel om de scope van de SWC verder af te bakenen. Met
behulp van dit model kunnen gesprekken worden gevoerd over de inhoud en kan een softwareontwikkelaar
bepalen of deze scope bouwbaar is. Op zichzelf is het CIM SCW niet een volledige en
bouwbare beschrijving, maar het kan worden doorontwikkeld tot een MIM logisch informatiemodel
die dat wel is.

De kernobjecten van het CIM SWC staan weergegeven in dit diagram om een overzicht
te bieden van de samenhang binnen het model. In verschillende domein diagrammen worden
deze modelelementen verder toegelicht. Bovenaan de plaat staat de Organisatie die
een voorziening binnen de SWC aanbiedt of gebruikt. Dit aanbod en gebruik kan worden
gerelateerd aan referentieconcepten en standaarden. Op deze manier kunnen vergelijkbare
voorzieningen worden ge&#239;dentificeerd en kunnen het verschillen tussen aanbod
en gebruik zichtbaar worden.

### Domein Organisatie

02 CIM SWC Organisatie - overzicht

Een Organisatie kan opereren als Leveranciersorganisatie of Gebruikersorganisatie
binnen het informatiedomein van de SWC. Ten behoeve van identificatie, authenticatie
en autorisatie, worden per organisatie Gebruikers geregistreerd. Deze kunnen in de
rol van beheerder of raadpleger behoren tot een organisatie. Aan deze rollen zitten
verschillende rechten verbonden.

Iedere organisatie heeft een benaderbaar contactpersoon die zaken rondom de softwarecatalogus
regelt. Niet iedere afdeling hoeft hierdoor zicht te registreren als losse organisatie.
Organisaties maken deel uit van een bepaalde sector, zoals bijvoorbeeld het Hoger
onderwijs, dat weer deel kan uitmaken van de Onderwijssector overkoepelend.

#### Objecttypen

##### Sector

Naam
Sector

Herkomst
CIM SWC

Definitie

Inhoudelijk verwante verzameling van publieke dienstverlening.

Herkomst definitie
CIM SWC

Datum opname
20220725

Unieke aanduiding

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

omschrijving

Tekstuele omschrijving van een Standaard beperkt tot de lengte van maximaal een aantal
zinnen.

Character­String

1

volledige­Naam

Kort tekstueel label van een standaard.

Character­String

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Sector
[ 1 ]

omvat

Sector

[ 0 .. * ]

Een Publieke dienstverleningssector kan 1 of meer andere sectoren omvatten.

Organisatie

[ 1 ]

is standaardisatieauthoriteit van

Sector
[ 0 .. * ]

Een organisatie kan standaardisatieauthoriteit van 1 of meerdere sectoren.

Organisatie

[ 0 .. * ]

behoort tot

Sector
[ 0 .. * ]

Geen of meerdere organisatie horen bij een of meerdere Publieke dienstverleningssector.

Organisatietype

[ 0 .. * ]

hoort bij

Sector
[ 1 .. * ]

Meerdere organisatietypes kunnen horen bij een sector, maar er bestaan ook organisatietypes
die bij meerdere sectoren horen.

Referentiearchitectuur

[ 1 ]

behoort tot

Sector
[ 0 .. * ]

##### Gebruikersaccount

Naam
Gebruikersaccount

Herkomst
CIM SWC

Definitie

Digitale identiteit van een persoon die de SWC gebruikt.

Herkomst definitie
CIM SWC

Datum opname
20220804

Unieke aanduiding

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

gebruikersnaam

Korte unieke aanduiding voor een gebruiker van de SWC.

Character­String

1

wachtwoord

Character­String

1

persoonsgegevens
:

De persoonsgegevens van een Gebruiker van de softwarecatalogus.

Contactgegevens

1

achternaam

Familienaam van een contactpersoon.

Character­String

0 .. 1

email

Persoonlijke emailadres van een persoon die gebruik maakt van een Gebruikersaccount.

Character­String

1

tussenvoegsel

Tussenvoegsel tussen voornaam en achternaam in.

Character­String

0 .. 1

voornaam

Voornaam van een persoon.

Character­String

0 .. 1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Gebruikersaccount
[ 1 ]

behoort tot

Organisatie

[ 1 ]

Een Gebruiker binnen een organisatie krijgt een Rol toegewezen.

Gebruikersaccount
[ 1 ]

plaatst

Review

[ 0 .. * ]

Een Gebruiker plaatst een review over een specifiek gebruik.

Gebruikersaccount
[ 1 ]

plaatst

Kwetsbaarheid

[ 0 .. * ]

Een Gebruiker plaatst een IBP-Risico over een specifieke Voorziening.

##### Organisatie

Naam
Organisatie

Herkomst
CIM SWC

Definitie

Een organisatie is een bedrijf, instelling of vereniging die in staat is actief gedrag
te vertonen.

Herkomst definitie
GEMMA en WILMA

Datum opname
20220725

Unieke aanduiding
kvk-nummer

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

kvk-nummer

Universele unieke identificatiecode voor een organisatie.

Character­String

1

organisatienaam

Kort tekstueel label van een organisatie.

Character­String

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Organisatie
[ 1 ]

is standaardisatieauthoriteit van

Sector

[ 0 .. * ]

Een organisatie kan standaardisatieauthoriteit van 1 of meerdere sectoren.

Organisatie
[ 0 .. * ]

behoort tot

Sector

[ 0 .. * ]

Geen of meerdere organisatie horen bij een of meerdere Publieke dienstverleningssector.

Organisatie
[ 1 ]

wordt opgehaald uit

Externe Bronnenlijst

[ 0 .. 1 ]

Een voorzieninggebruik kan worden opgehaald vanuit een externe bron.

Organisatie
[ 0 .. * ]

is onderdeel van

Organisatie

[ 0 .. * ]

Een organisatie kan samenwerken met andere organisaties op het gebied van software.

Organisatie
[ 1 .. * ]

behoort tot

Organisatietype

[ 1 ]

Een organisatie behoort tot een organisatietype.

Gebruikersaccount

[ 1 ]

behoort tot

Organisatie
[ 1 ]

Een Gebruiker binnen een organisatie krijgt een Rol toegewezen.

###### Toelichting

Bijvoorbeeld een GGD, Kennisnet, een gemeente, een waterschap, een softwareleverancier
of een veiligheidsregio.

##### Organisatietype

Naam
Organisatietype

Herkomst
CIM SWC

Definitie

Een typering van een organisatie die tot een bepaalde sector behoort.

Herkomst definitie
CIM SWC

Datum opname
20220929

Unieke aanduiding

Populatie
Bijvoorbeeld een gemeente of hogeronderijsinstelling

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

organisatietype­Naam

Een typering van een organisatie, -afdeling of persoon die in staat is bepaald (actief)
gedrag te vertonen.

Organisatietypelijst

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Organisatietype
[ 0 .. * ]

hoort bij

Sector

[ 1 .. * ]

Meerdere organisatietypes kunnen horen bij een sector, maar er bestaan ook organisatietypes
die bij meerdere sectoren horen.

Organisatie

[ 1 .. * ]

behoort tot

Organisatietype
[ 1 ]

Een organisatie behoort tot een organisatietype.

###### Toelichting

Een typering is als los objecttype toegevoegd om de relatie per type organisatie met
één of meer bijbehorende sectoren te leggen. Uitwerking is nog niet perfect door een
dubbele relatie, kan in een logisch model verder worden uitgewerkt.

#### Relatieklassen

##### Relatieklasse Gebruikersrol

Naam
Gebruikersrol

Definitie

De verantwoordelijkheid en daarbij benodigde toegangsrechten waar een gebruiker aan
toegewezen kan worden

Relatiesoort
Gebruikersaccount behoort tot Organisatie

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

is­Aanspreekpunt

Indicatie of een Gebruikersaccount de contactpersoon is die een Organisatie vertegenwoordigd
bij de Softwarecatalogus.

Boolean

1

roltype

Typering van een rol met bijbehorende gebruikersrechten.

Roltypelijst

1

#### Gegevensgroeptypen

##### Gegevensgroep Contactgegevens

Naam
Contactgegevens

Herkomst
CIM SWC

Definitie

Persoonlijke gegevens van een contact van de Softwarecatalogus.

Herkomst definitie
CIM SWC

Datum opname
20220810

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

achternaam

Familienaam van een contactpersoon.

Character­String

0 .. 1

email

Persoonlijke emailadres van een persoon die gebruik maakt van een Gebruikersaccount.

Character­String

1

tussenvoegsel

Tussenvoegsel tussen voornaam en achternaam in.

Character­String

0 .. 1

voornaam

Voornaam van een persoon.

Character­String

0 .. 1

#### Codelijsten

Organisatietypelijst

Externe lijst van onderkende typeringen van Organisatie binnen het domein van de SWC.

#### Enumeraties

Roltypelijst

Lijst met door de SWC erkende waarden voor roltype.

#### Attribuut- en relatiesoort details

##### Objecttype details

###### Sector

Attribuutsoort details Sector omschrijving

Naam
omschrijving

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Tekstuele omschrijving van een Standaard beperkt tot de lengte van maximaal een aantal
zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Sector volledige­Naam

Naam
volledige­Naam

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Kort tekstueel label van een standaard.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Sector omvat

Naam
omvat

Gerelateerd objecttype

Sector

Herkomst
CIM SWC

Definitie

Een Publieke dienstverleningssector kan 1 of meer andere sectoren omvatten.

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek
Overig

Regels

###### Gebruikersaccount

Attribuutsoort details Gebruikersaccount gebruikersnaam

Naam
gebruikersnaam

Herkomst
CIM SWC

Definitie

Korte unieke aanduiding voor een gebruiker van de SWC.

Herkomst definitie
CIM SWC

Datum opname
20220817

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Gegevensgroep Gebruikersaccount persoonsgegevens

Naam
persoonsgegevens

Herkomst
CIM SWC

Definitie

De persoonsgegevens van een Gebruiker van de softwarecatalogus.

Herkomst definitie
CIM SWC

Datum opname
20220810

Mogelijk geen waarde

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Contactgegevens

Patroon

Gegevensgroeptype Contactgegevens

Attribuutsoort details Contactgegevens achternaam

Naam
achternaam

Herkomst
CIM SWC

Definitie

Familienaam van een contactpersoon.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Niet verplicht om de organisatie de optie te geven opslag van persoonsgegevens te
minimaliseren.

Attribuutsoort details Contactgegevens email

Naam
email

Herkomst
GEMMA Softwarecatalogus

Definitie

Persoonlijke emailadres van een persoon die gebruik maakt van een Gebruikersaccount.

Herkomst definitie
GEMMA Softwarecatalogus

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Contactgegevens tussenvoegsel

Naam
tussenvoegsel

Herkomst
CIM SWC

Definitie

Tussenvoegsel tussen voornaam en achternaam in.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Niet verplicht om de organisatie de optie te geven opslag van persoonsgegevens te
minimaliseren.

Attribuutsoort details Contactgegevens voornaam

Naam
voornaam

Herkomst
CIM SWC

Definitie

Voornaam van een persoon.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Niet verplicht om de organisatie de optie te geven opslag van persoonsgegevens te
minimaliseren.

Attribuutsoort details Gebruikersaccount wachtwoord

Naam
wachtwoord

Herkomst

Definitie

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek

Regels

Formaat

Character­String

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben, oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Relatiesoort details Gebruikersaccount behoort tot

Naam
behoort tot

Gerelateerd objecttype

Organisatie

Herkomst

Definitie

Een Gebruiker binnen een organisatie krijgt een Rol toegewezen.

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek

Regels

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Relatiesoort details Gebruikersaccount plaatst

Naam
plaatst

Gerelateerd objecttype

Review

Herkomst

Definitie

Een Gebruiker plaatst een review over een specifiek gebruik.

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek

Regels

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Relatiesoort details Gebruikersaccount plaatst

Naam
plaatst

Gerelateerd objecttype

Kwetsbaarheid

Herkomst
CIM SWC

Definitie

Een Gebruiker plaatst een IBP-Risico over een specifieke Voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220920

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek
Overig

Regels

###### Organisatie

Attribuutsoort details Organisatie kvk-nummer

Naam
kvk-nummer

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Universele unieke identificatiecode voor een organisatie.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Organisatie organisatienaam

Naam
organisatienaam

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Kort tekstueel label van een organisatie.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Organisatie is standaardisatieauthoriteit van

Naam
is standaardisatieauthoriteit van

Gerelateerd objecttype

Sector

Herkomst
CIM SWC

Definitie

Een organisatie kan standaardisatieauthoriteit van 1 of meerdere sectoren.

Herkomst definitie
CIM SWC

Datum opname
20220920

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek
Overig

Regels

Relatiesoort details Organisatie behoort tot

Naam
behoort tot

Gerelateerd objecttype

Sector

Herkomst
CIM SWC

Definitie

Geen of meerdere organisatie horen bij een of meerdere Publieke dienstverleningssector.

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek
Overig

Regels

Toelichting Er kunnen sectoren bestaan waar nog geen orginisaties van geregistreerd zijn en koepelorganisaties
kunnen sectoroverstijgend opereren.

Relatiesoort details Organisatie is onderdeel van

Naam
is onderdeel van

Gerelateerd objecttype

Organisatie

Herkomst
CIM SWC

Definitie

Een organisatie kan samenwerken met andere organisaties op het gebied van software.

Herkomst definitie
CIM SWC

Datum opname
20220817

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek
Overig

Regels

Relatiesoort details Organisatie behoort tot

Naam
behoort tot

Gerelateerd objecttype

Organisatietype

Herkomst
CIM SWC

Definitie

Een organisatie behoort tot een organisatietype.

Herkomst definitie
CIM SWC

Datum opname
20220929

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

###### Organisatietype

Attribuutsoort details Organisatietype organisatietype­Naam

Naam
organisatietype­Naam

Herkomst
CIM SWC

Definitie

Een typering van een organisatie, -afdeling of persoon die in staat is bepaald (actief)
gedrag te vertonen.

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Organisatietypelijst

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Organisatietype hoort bij

Naam
hoort bij

Gerelateerd objecttype

Sector

Herkomst
CIM SWC

Definitie

Meerdere organisatietypes kunnen horen bij een sector, maar er bestaan ook organisatietypes
die bij meerdere sectoren horen.

Herkomst definitie
CIM SWC

Datum opname
20220929

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1 .. *

Indicatie authentiek
Overig

Regels

##### Gegevensgroeptype details

###### Gegevensgroeptype Contactgegevens

Attribuutsoort details Contactgegevens achternaam

Naam
achternaam

Herkomst
CIM SWC

Definitie

Familienaam van een contactpersoon.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Niet verplicht om de organisatie de optie te geven opslag van persoonsgegevens te
minimaliseren.

Attribuutsoort details Contactgegevens email

Naam
email

Herkomst
GEMMA Softwarecatalogus

Definitie

Persoonlijke emailadres van een persoon die gebruik maakt van een Gebruikersaccount.

Herkomst definitie
GEMMA Softwarecatalogus

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Contactgegevens tussenvoegsel

Naam
tussenvoegsel

Herkomst
CIM SWC

Definitie

Tussenvoegsel tussen voornaam en achternaam in.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Niet verplicht om de organisatie de optie te geven opslag van persoonsgegevens te
minimaliseren.

Attribuutsoort details Contactgegevens voornaam

Naam
voornaam

Herkomst
CIM SWC

Definitie

Voornaam van een persoon.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Niet verplicht om de organisatie de optie te geven opslag van persoonsgegevens te
minimaliseren.

##### Relatieklasse details

###### Relatieklasse Gebruikersrol

Attribuutsoort details Gebruikersrol is­Aanspreekpunt

Naam
is­Aanspreekpunt

Herkomst

Definitie

Indicatie of een Gebruikersaccount de contactpersoon is die een Organisatie vertegenwoordigd
bij de Softwarecatalogus.

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek

Regels

Formaat

Boolean

Patroon
De verzameling van waarden die gegevens van dit attribuutsoort kunnen hebben, dat
wil zeggen het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de toepassing van het informatie-element.

Attribuutsoort details Gebruikersrol roltype

Naam
roltype

Herkomst

Definitie

Typering van een rol met bijbehorende gebruikersrechten.

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek

Regels

Formaat

Roltypelijst

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben, oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

##### Enumeratie

###### Enumeratie details Roltypelijst

Lijst met door de SWC erkende waarden voor roltype.

Waarde
Omschrijving

administrator

beheerder

raadpleger

### Domein Aanbod

03 CIM SWC Aanbod - overzicht

Aanbod is het totaal aan voorzieningen dat in een bepaald geografisch gebied gedurende
een bepaalde periode wordt aangeboden. Wanneer een organisatie een voorziening aanbiedt,
staat deze bekend als een Leveranciersorganisatie. Dit onderscheid is met name relevant
door de relatie die in dit geval bestaat tussen de Leveranciersorganisatie en de Voorzieningaanbod.
Dit aanbod bevat extra informatie rondom de manier waarop een voorzieningsversie wordt
aangeboden. Dit is nodig om onderscheid te kunnen uitdrukken dat een leveranciersorganisatie
een producent kan zijn van de ene voorziening en leverancier van een andere tegelijkertijd.
Binnen een voorzieningaanbod kan een leveranciersorganisatie zich aanbieden in de
rol van leverancier. De discussie of Voorzieningsversie en Voorziening wel twee losse
objecttypen zijn, is gevoerd tijdens de werkgroepen. De meeste moderne software is
Cloudsoftware en heeft daarom maar 1 versie, maar bij meer traditionele software,
kan het voorkomen dat meerdere versies van de voorziening tegelijkertijd naast elkaar
bestaan. Daarom is gekozen om de opdeling tussen de Voorziening en -versie te maken
in het model.

Het kan ook voorkomen dat een voorziening bestaat uit meerdere andere Voorzieningen,
bijvoorbeeld wanneer 2 voorzieningen worden geleverd met een koppeling daartussen
door een leverancier. In dit geval bestaat de Voorziening uit 3 andere voorzieningen,
want een koppeling zelf kan ook worden gezien als een Voorziening vanuit het aanbodperspectief.

Naast gebruikerservaringen, worden ook informatiebeveiliging en privacy steeds belangrijker.
De SWC biedt de mogelijkheid om kennis over kwetsbaarheden te delen via het platform.
Deze Kwetsbaarheden kunnen relatie hebben met een specifieke Voorzieningversie.

#### Objecttypen

##### Koppeling

Naam
Koppeling

Herkomst
CIM SWC

Definitie

Een specifieke uitgave van een voorziening van het type koppeling die aan afnemers
wordt aangeboden.

Herkomst definitie
CIM SWC

Datum opname
20220920

Unieke aanduiding

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

is­Intermediair

Boolean

1

type­Koppeling

Beschrijving van het soort koppeling dat is gebruikt.

Character­String

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Koppeling
is specialisatie van

Voorzieningversie

Een specifieke instantie in de tijd van een voorziening.

###### Toelichting

De keuze is gemaakt een koppeling te zien als een soort voorziening, aangezien deze
ook kan worden aangeboden door een leverancier of tussenpartij. Een voorziening van
het type koppeling heeft een relatie met de objecttype die deze koppeling met elkaar
verbind. Hierdoor blijft het model ook meer overzichtelijk.

##### Leveranciersorganisatie

Naam
Leveranciersorganisatie

Herkomst
CIM SWC

Definitie

Een organisatie die bekend is bij de SWC als leverancier van een voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220804

Unieke aanduiding

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Leveranciersorganisatie
[ 0 .. * ]

heeft

Voorzieningaanbod

[ 1 .. * ]

Leveranciersorganisaties bieden één of meerdere voorzieningen aan.

Contract

[ 0 .. * ]

wordt afgesloten door

Leveranciersorganisatie
[ 1 .. * ]

Een Contract wordt afgesloten door een Leveranciersorganisatie en een Gebruikersorganisatie.

Leveranciersorganisatie
is specialisatie van

Organisatie

Een organisatie is een bedrijf, instelling of vereniging die in staat is actief gedrag
te vertonen.

##### Voorzieningaanbod

Naam
Voorzieningaanbod

Herkomst
CIM SWC

Definitie

De hoedanigheid waarin een Voorzieningen door een leveranciersorganisatie kan worden
geproduceerd, geleverd of beheerd.

Herkomst definitie
CIM SWC

Datum opname
20220920

Unieke aanduiding

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

leveranciersorganisatierol

De rol die een leveranciersorganisatie speelt bij het aanbieden van een voorziening.

Leveranciersroltypelijst

1

naam

Kort tekstueel label van een Aanbod.

Character­String

1

omschrijving

Tekstuele omschrijving van een Aanbod beperkt tot de lengte van maximaal een aantal
zinnen.

Character­String

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Voorzieningaanbod
[ 1 ]

heeft betrekking op

Voorzieningversie

[ 1 ]

Leveranciersorganisatie

[ 0 .. * ]

heeft

Voorzieningaanbod
[ 1 .. * ]

Leveranciersorganisaties bieden één of meerdere voorzieningen aan.

Contract

[ 0 .. * ]

betreft

Voorzieningaanbod
[ 1 .. * ]

Een Contract betreft een Voorzieningaanbod.

###### Toelichting

Is een koppeltabel vvergelijkbaar met gebruik aan de andere kant

##### Voorzieningversie

Naam
Voorzieningversie

Herkomst
CIM SWC

Definitie

Een specifieke instantie in de tijd van een voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220817

Unieke aanduiding
versienummer

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

einddatum­Ondersteuning

Datum waarop de voorziening niet meer ondersteund wordt.

Datum

0 .. 1

productie­Datum

Datum vanaf waarop de voorzienningsversie uitgebracht is.

Datum

1

release­Notes

Beschrijving van wat is veranderd in deze versie van de voorziening.

Character­String

1

versienaam

Kort tekstueel label van een voorzieningversie.

Character­String

1

versienummer

Volgnummer waarmee een voorzieningversie uitgegeven wordt.

Character­String

1

versieomschrijving

Tekstuele omschrijving van een versie van een Voorziening beperkt tot de lengte van
maximaal een aantal zinnen.

Character­String

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Voorzieningversie
[ 0 .. * ]

heeft koppeling met

Voorzieningversie

[ 1 .. * ]

Er kunnen meerdere voorzieningen zijn die koppelen met 1 of meerdere andere voorzieningen.

Voorzieningversie
[ 0 .. 1 ]

omvat

Voorzieningversie

[ 1 .. * ]

Een Voorziening kan 1 of meer andere voorzieningen omvatten.

Voorzieningversie
[ 0 .. * ]

ondersteunt

Standaardversie

[ 0 .. * ]

Een versie van een voorziening kan meerdere versies van verschillende standaarden
ondersteunen.

Voorzieningversie
[ 1 ]

wordt opgehaald uit

Externe Bronnenlijst

[ 0 .. 1 ]

Een voorzieningversie kan worden opgehaald vanuit een externe bron.

Voorzieningaanbod

[ 1 ]

heeft betrekking op

Voorzieningversie
[ 1 ]

Kwetsbaarheid

[ 1 .. * ]

heeft betrekking op

Voorzieningversie
[ 0 .. * ]

Meerdere IBP-Risico's kunnen betrekking hebben op meerdere Voorzieningen.

Voorziening

[ 1 ]

wordt uitgegeven als

Voorzieningversie
[ 1 .. * ]

Een voorzieningversie is een uitgave van een voorziening.

Voorzieninggebruik

[ 0 .. * ]

heeft betrekking op

Voorzieningversie
[ 1 ]

Een voorzieninggebruik heeft betrekking op 1 voorzieningversie.

Referentieconcept

[ 1 .. * ]

beschrijft

Voorzieningversie
[ 0 .. * ]

Meerdere referentie concepten kunnen worden gebruikt om de inhoud van een Voorzieningversie
te beschrijven.

###### Toelichting

Wanneer de voorziening in kwestie cloudsoftware is, wordt maar 1 voorzieningsversie
bijgehouden

##### Kwetsbaarheid

Naam
Kwetsbaarheid

Herkomst
CIM SWC

Definitie

Een algemeen bekende informatiebeveiligingszwakte.

Herkomst definitie
CIM SWC

Datum opname
20220725

Unieke aanduiding

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

kwetsbaarheidbeschrijving

Beschrijving van een kwetsbaarheid op het gebied van informatie beveiliging.

Character­String

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Kwetsbaarheid
[ 1 .. * ]

heeft betrekking op

Voorzieningversie

[ 0 .. * ]

Meerdere IBP-Risico's kunnen betrekking hebben op meerdere Voorzieningen.

Kwetsbaarheid
[ 1 ]

wordt opgehaald uit

Externe Bronnenlijst

[ 0 .. 1 ]

Een kwetsbaarheid kan worden opgehaald vanuit een externe bron.

Gebruikersaccount

[ 1 ]

plaatst

Kwetsbaarheid
[ 0 .. * ]

Een Gebruiker plaatst een IBP-Risico over een specifieke Voorziening.

###### Toelichting

Uitwerking van kwetsbaarheden, hoe deze op te halen en in te vullen is nog niet volledig.
Bij de uitwerking van een logisch model kan dit worden opgepakt.

##### Voorziening

Naam
Voorziening

Herkomst
CIM SWC

Definitie

Groepering van services die aan afnemers worden aangeboden, met als doel het bevorderen
van uniformiteit en efficiëntie.

Herkomst definitie
NORA

Datum opname
20220725

Unieke aanduiding

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

externe­URLProductpagina

URL van productpagina waar de beschrijving van de voorziening te vinden is.

Character­String

0 .. 1

objectomschrijving

Tekstuele omschrijving van een voorziening beperkt tot de lengte van maximaal een
aantal zinnen.

Character­String

1

voorzieningnaam

Kort tekstueel label van een voorziening.

Character­String

1

voorzieningstype

Typering van een voorziening.

Voorzieningstypelijst

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Voorziening
[ 1 ]

wordt uitgegeven als

Voorzieningversie

[ 1 .. * ]

Een voorzieningversie is een uitgave van een voorziening.

#### Enumeraties

Leveranciersroltypelijst

Lijst met mogelijke organisatierollen die een leverancier kan vervullen.

Voorzieningstypelijst

Lijst van onderkende typeringen van Voorzieningen binnen het domein van de SWC.

#### Attribuut- en relatiesoort details

##### Objecttype details

###### Koppeling

Attribuutsoort details Koppeling is­Intermediair

Naam
is­Intermediair

Herkomst

Definitie

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek

Regels

Formaat

Boolean

Patroon
De verzameling van waarden die gegevens van dit attribuutsoort kunnen hebben, dat
wil zeggen het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de toepassing van het informatie-element.

Attribuutsoort details Koppeling type­Koppeling

Naam
type­Koppeling

Herkomst
CIM SWC

Definitie

Beschrijving van het soort koppeling dat is gebruikt.

Herkomst definitie
CIM SWC

Datum opname
20220920

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon
vb API, bestandsoverdracht etc.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Bijvoorbeeld een API of een bestandsoverdracht etc.

###### Leveranciersorganisatie

Relatiesoort details Leveranciersorganisatie heeft

Naam
heeft

Gerelateerd objecttype

Voorzieningaanbod

Herkomst
CIM SWC

Definitie

Leveranciersorganisaties bieden één of meerdere voorzieningen aan.

Herkomst definitie
CIM SWC

Datum opname
20220920

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1 .. *

Indicatie authentiek
Overig

Regels

###### Voorzieningaanbod

Attribuutsoort details Voorzieningaanbod leveranciersorganisatierol

Naam
leveranciersorganisatierol

Herkomst
CIM SWC

Definitie

De rol die een leveranciersorganisatie speelt bij het aanbieden van een voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220905

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Leveranciersroltypelijst

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben, oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Is een relatieklasse omdat dit perm voorziening kan verschillen en het dan niet conceptueel
een andere organisatie is, wanneer deze een andere rol vervult.

Attribuutsoort details Voorzieningaanbod naam

Naam
naam

Herkomst
CIM SWC

Definitie

Kort tekstueel label van een Aanbod.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorzieningaanbod omschrijving

Naam
omschrijving

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Tekstuele omschrijving van een Aanbod beperkt tot de lengte van maximaal een aantal
zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Voorzieningaanbod heeft betrekking op

Naam
heeft betrekking op

Gerelateerd objecttype

Voorzieningversie

Herkomst
CIM SWC

Definitie

Herkomst definitie
CIM SWC

Datum opname
20220920

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

###### Voorzieningversie

Attribuutsoort details Voorzieningversie einddatum­Ondersteuning

Naam
einddatum­Ondersteuning

Herkomst
CIM SWC

Definitie

Datum waarop de voorziening niet meer ondersteund wordt.

Herkomst definitie
CIM SWC

Datum opname
20220902

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Date

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorzieningversie productie­Datum

Naam
productie­Datum

Herkomst
CIM SWC

Definitie

Datum vanaf waarop de voorzienningsversie uitgebracht is.

Herkomst definitie
CIM SWC

Datum opname
20220902

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Date

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorzieningversie release­Notes

Naam
release­Notes

Herkomst
CIM SWC

Definitie

Beschrijving van wat is veranderd in deze versie van de voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorzieningversie versienaam

Naam
versienaam

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Kort tekstueel label van een voorzieningversie.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorzieningversie versienummer

Naam
versienummer

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Volgnummer waarmee een voorzieningversie uitgegeven wordt.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorzieningversie versieomschrijving

Naam
versieomschrijving

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Tekstuele omschrijving van een versie van een Voorziening beperkt tot de lengte van
maximaal een aantal zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Voorzieningversie heeft koppeling met

Naam
heeft koppeling met

Gerelateerd objecttype

Voorzieningversie

Herkomst
CIM SWC

Definitie

Er kunnen meerdere voorzieningen zijn die koppelen met 1 of meerdere andere voorzieningen.

Herkomst definitie
CIM SWC

Datum opname
20220920

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1 .. *

Indicatie authentiek
Overig

Regels

Toelichting Sommige koppelingen worden aangeboden als voorzieningen door leveranciersorganisaties.
Bijvoorbeeld federatieve toegangsvoorzieningen, vanaf hier wordt de toegang voor meerdere
voorzieningen centraal geregeld vanuit 1 voorziening. Een geferatieve toegangsvoorziening
is daaromvan het type koppeling.

Relatiesoort details Voorzieningversie omvat

Naam
omvat

Gerelateerd objecttype

Voorzieningversie

Herkomst
CIM SWC

Definitie

Een Voorziening kan 1 of meer andere voorzieningen omvatten.

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1 .. *

Indicatie authentiek
Overig

Regels

Relatiesoort details Voorzieningversie ondersteunt

Naam
ondersteunt

Gerelateerd objecttype

Standaardversie

Herkomst
CIM SWC

Definitie

Een versie van een voorziening kan meerdere versies van verschillende standaarden
ondersteunen.

Herkomst definitie
CIM SWC

Datum opname
20220817

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek
Overig

Regels

###### Kwetsbaarheid

Attribuutsoort details Kwetsbaarheid kwetsbaarheidbeschrijving

Naam
kwetsbaarheidbeschrijving

Herkomst
CIM SWC

Definitie

Beschrijving van een kwetsbaarheid op het gebied van informatie beveiliging.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Kwetsbaarheid heeft betrekking op

Naam
heeft betrekking op

Gerelateerd objecttype

Voorzieningversie

Herkomst

Definitie

Meerdere IBP-Risico's kunnen betrekking hebben op meerdere Voorzieningen.

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek

Regels

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

###### Voorziening

Attribuutsoort details Voorziening externe­URLProductpagina

Naam
externe­URLProductpagina

Herkomst
CIM SWC

Definitie

URL van productpagina waar de beschrijving van de voorziening te vinden is.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben, oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Attribuutsoort details Voorziening objectomschrijving

Naam
objectomschrijving

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Tekstuele omschrijving van een voorziening beperkt tot de lengte van maximaal een
aantal zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorziening voorzieningnaam

Naam
voorzieningnaam

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Kort tekstueel label van een voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorziening voorzieningstype

Naam
voorzieningstype

Herkomst
CIM SWC

Definitie

Typering van een voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Voorzieningstypelijst

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Voorziening wordt uitgegeven als

Naam
wordt uitgegeven als

Gerelateerd objecttype

Voorzieningversie

Herkomst

Definitie

Een voorzieningversie is een uitgave van een voorziening.

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1 .. *

Indicatie authentiek

Regels

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

##### Enumeratie

###### Enumeratie details Leveranciersroltypelijst

Lijst met mogelijke organisatierollen die een leverancier kan vervullen.

Waarde
Omschrijving

beheerder

leverancier

producent

###### Enumeratie details Voorzieningstypelijst

Lijst van onderkende typeringen van Voorzieningen binnen het domein van de SWC.

Waarde
Omschrijving

dienst

extern­Pakket

Een simpele entiteit om pakketten toe te kunnen voegen die niet door een leverancier
zijn opgevoerd. Denkaan MS Office en dergelijke.

infrastructuur

koppeling

Voorziening is een koppeling tussen twee of meer andere voorzieningen.

software

### Domein Gebruik

04 CIM SWC Gebruik - overzicht

Een organisatie kan binnen de SWC aangeven van welke voorzieningen deze Gebruik maakt.
Zo wordt het voor iedereen inzichtelijk welke organisatie gebruik maakt van welke
voorzieningen. Ook biedt de SWC de optie om kennis over en ervaringen met het gebruik
van voorzieningen met elkaar te delen. Objecttypen die hiermee te maken hebben worden
verder toegelicht in het domein Kennisdelingplatform. De duur en voorwaarden van een
gebruik van een voorziening wordt vastgelegd in een Contract.

Kennis delen over het gebruik van voorzieningen staat centraal in de softwarecatalogus.
Een Archetype is een veel voorkomende typische groepering van (versies van) voorzieningen
die als eenmalige grondslag kan dienen voor het versneld vullen van gebruikte voorzieningen
door een organisatie. Dit objecttype zit niet meer in de SWC. Het is wel een functionele
wens om een Archetype te kunnen samenstellen. De SWC biedt de mogelijkheid om per
sector Archetypen samen te stellen zodat deze makkelijk herbruikt kunnen worden. Een
Gebruiker kan ook reviews achterlaten op het platform om zo ervaringen te delen over
een specifiek gebruik.

De SWC moet gebruikersorganisaties helpen met IBP zaken. Zo kunnen per gebruik meerdere
onderkende IBP risico's invoeren en ook is het mogelijk een BIV-classificatie vast
te leggen.

#### Objecttypen

##### Gebruikersorganisatie

Naam
Gebruikersorganisatie

Herkomst

Definitie

Een organisatie die bekend is bij de SWC als gebruiker van een voorziening.

Herkomst definitie

Datum opname

Unieke aanduiding

Populatie
Voor objecttypen die deel uitmaken van een (basis)registratie betreft dit de beschrijving
van de exemplaren van het gedefinieerde objecttype die in de desbetreffende (basis)Â­registratie
voorhanden zijn.

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Gebruikersorganisatie
[ 1 .. * ]

registreert

Voorzieninggebruik

[ 0 .. * ]

Een of meerdere gebruikersorganisaties samen registreren, wanneer deze bekend is,
één of meerdere Gebruiken in de Softwarecatalogus.

Contract

[ 0 .. * ]

wordt afgesloten door

Gebruikersorganisatie
[ 1 .. * ]

Een Contract wordt afgesloten door een Leveranciersorganisatie en een Gebruikersorganisatie.

Gebruikersorganisatie
is specialisatie van

Organisatie

Een organisatie is een bedrijf, instelling of vereniging die in staat is actief gedrag
te vertonen.

###### Toelichting

Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

##### Review

Naam
Review

Herkomst
CIM SWC

Definitie

Een kritisch waardeoordeel over het gebruik van een voorziening of dienst.

Herkomst definitie
CIM SWC

Datum opname
20220725

Unieke aanduiding

Populatie
Voor objecttypen die deel uitmaken van een (basis)registratie betreft dit de beschrijving
van de exemplaren van het gedefinieerde objecttype die in de desbetreffende (basis)Â­registratie
voorhanden zijn.

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

reviewtekst

Tekstuele inhoud van een Review.

Character­String

1

testrapport­URL

Verwijzing naar locatie waar het testrapport van de succesvolle test is te downloaden

Character­String

0 .. 1

titel

Kort tekstueel label van een Review.

Character­String

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Review
[ 0 .. * ]

heeft betrekking op

Voorzieninggebruik

[ 1 ]

Een review bevat een beoordeling met betrekking op een Gebruik.

Gebruikersaccount

[ 1 ]

plaatst

Review
[ 0 .. * ]

Een Gebruiker plaatst een review over een specifiek gebruik.

###### Toelichting

Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

##### Voorzieninggebruik

Naam
Voorzieninggebruik

Herkomst
CIM SWC

Definitie

De bekwaamheid om de waarde van "een voorziening" te benutten, in bezit te hebben,
toe te passen of te exploiteren.

Herkomst definitie
ROSA

Datum opname
20220725

Unieke aanduiding

Populatie
Voor objecttypen die deel uitmaken van een (basis)registratie betreft dit de beschrijving
van de exemplaren van het gedefinieerde objecttype die in de desbetreffende (basis)Â­registratie
voorhanden zijn.

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

BBN-score

Score die uit de baselinetoets komt conform BIO.

Integer

0 .. 1

beheerder

Naam van de organisatie/afdeling die in naam van de Gebruikersorganisatie het item
in de Softwarecatalogus beheerd.

Character­String

1

datum­Inwerktreding

Datum waarop de gebruik status van een Voorziening of in gaat of in is gegaan.

Character­String

1

is­Bedrijfskritisch

Geeft aan als hoe kritiek een Voorzieningen kan worden aangemerkt.

Character­String

0 .. 1

is­Privacygevoelige­Voorziening

Indicatie of een Voorziening privacygevoelig is.

Boolean

1

mutatiedatum

Datum laatste wijziging door de Gebruikersorganisatie van een Voorziening.

Character­String

0 .. 1

opgave­Pakketversie

Indicatie of bij registratie van het pakket een Voorzieningversie geregistreerd is.

Boolean

1

status

Lifecycle status van een door een gemeente geregistreerd Voorzieningversie.

Gebruikstatuslijst

0 .. 1

biv-classificatie
:

Classificatie op het gebied van beschikbaarheid, integriteit en vertrouwelijkheid
volgens het BIV-classificatieraamwerk van een gebruiker.

BIV-classificatiegegevens

0 .. 1

beschikbaarheid

Classificatie mbt. de van beschikbaarheid van een voorziening.

Character­String

1

integriteit

Classificatie mbt. de integriteit van een voorziening.

Character­String

1

vertrouwelijkheid

Classificatie mbt. de vertrouwelijkheid van gegevens in een voorziening.

Character­String

1

IBP-risico
:

Attribuutsoorten die de optie bieden per voorzieninggebruik meerdere ririco's op het
gebied van IBP te onderkennen en om mitigatiemaatregelingen kenbaar te maken.

Risicoanalyse

0 .. *

maatregel­Beschrijving

Tekstuele beschrijving van de maatregel die genomen is om een IBP-ririco te mitigeren,
beperkt tot de lengte van maximaal een aantal zinnen.

Character­String

0 .. 1

risicobeschrijving

Tekstuele beschrijving van een IBP-ririco beperkt tot de lengte van maximaal een aantal
zinnen.

Character­String

0 .. 1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Voorzieninggebruik
[ 0 .. * ]

heeft betrekking op

Voorzieningversie

[ 1 ]

Een voorzieninggebruik heeft betrekking op 1 voorzieningversie.

Voorzieninggebruik
[ 1 ]

wordt opgehaald uit

Externe Bronnenlijst

[ 0 .. 1 ]

Een voorzieninggebruik kan worden opgehaald vanuit een externe bron.

Gebruikersorganisatie

[ 1 .. * ]

registreert

Voorzieninggebruik
[ 0 .. * ]

Een of meerdere gebruikersorganisaties samen registreren, wanneer deze bekend is,
één of meerdere Gebruiken in de Softwarecatalogus.

Review

[ 0 .. * ]

heeft betrekking op

Voorzieninggebruik
[ 1 ]

Een review bevat een beoordeling met betrekking op een Gebruik.

Contract

[ 0 .. 1 ]

betreft

Voorzieninggebruik
[ 1 ]

Een Contract betreft een Gebruik.

Referentieconcept

[ 1 ]

beschrijft

Voorzieninggebruik
[ 1 ]

Meerdere referentie concepten kunnen worden gebruikt om een Voorzieninggebruik te
beschrijven.

###### Toelichting

Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

##### Contract

Naam
Contract

Herkomst
CIM SWC

Definitie

Een contract vertegenwoordigt een formele of informele specificatie van een overeenkomst
tussen een aanbieder en een consument.

Herkomst definitie
Archi­Mate

Datum opname
20220725

Unieke aanduiding
contractnummer

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

afloopdatum

Datum waarop de contactduur afgelopen is.

Datum

0 .. 1

contractnummer

Identificatiecode waarmee een contract geidentificeerd wordt.

Character­String

1

ingangsdatum

Datum vanaf waarop het contract geldig is.

Datum

1

titel

Kort tekstueel label van een Contract.

Character­String

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Contract
[ 0 .. * ]

wordt afgesloten door

Leveranciersorganisatie

[ 1 .. * ]

Een Contract wordt afgesloten door een Leveranciersorganisatie en een Gebruikersorganisatie.

Contract
[ 1 ]

wordt opgehaald uit

Externe Bronnenlijst

[ 0 .. 1 ]

Een contract kan worden opgehaald vanuit een externe bron.

Contract
[ 0 .. 1 ]

betreft

Voorzieninggebruik

[ 1 ]

Een Contract betreft een Gebruik.

Contract
[ 0 .. * ]

betreft

Voorzieningaanbod

[ 1 .. * ]

Een Contract betreft een Voorzieningaanbod.

Contract
[ 0 .. * ]

wordt afgesloten door

Gebruikersorganisatie

[ 1 .. * ]

Een Contract wordt afgesloten door een Leveranciersorganisatie en een Gebruikersorganisatie.

#### Gegevensgroeptypen

##### Gegevensgroep Risicoanalyse

Naam
Risicoanalyse

Herkomst

Definitie

Gegevens die een door de gebruiker bepaald IBP risico beschrijven.

Herkomst definitie
CIM SWC

Datum opname
20220929

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

maatregel­Beschrijving

Tekstuele beschrijving van de maatregel die genomen is om een IBP-ririco te mitigeren,
beperkt tot de lengte van maximaal een aantal zinnen.

Character­String

0 .. 1

risicobeschrijving

Tekstuele beschrijving van een IBP-ririco beperkt tot de lengte van maximaal een aantal
zinnen.

Character­String

0 .. 1

##### Gegevensgroep BIV-classificatiegegevens

Naam
BIV-classificatiegegevens

Herkomst

Definitie

Een verzameling van attribuutsoorten m.b.t. een BIV classificatie.

Herkomst definitie

Datum opname

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

beschikbaarheid

Classificatie mbt. de van beschikbaarheid van een voorziening.

Character­String

1

integriteit

Classificatie mbt. de integriteit van een voorziening.

Character­String

1

vertrouwelijkheid

Classificatie mbt. de vertrouwelijkheid van gegevens in een voorziening.

Character­String

1

#### Enumeraties

Gebruikstatuslijst

Lijst met mogelijke gebruikstatussen.

#### Attribuut- en relatiesoort details

##### Objecttype details

###### Gebruikersorganisatie

Relatiesoort details Gebruikersorganisatie registreert

Naam
registreert

Gerelateerd objecttype

Voorzieninggebruik

Herkomst
CIM SWC

Definitie

Een of meerdere gebruikersorganisaties samen registreren, wanneer deze bekend is,
één of meerdere Gebruiken in de Softwarecatalogus.

Herkomst definitie
CIM SWC

Datum opname
20220810

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek

Regels

###### Review

Attribuutsoort details Review reviewtekst

Naam
reviewtekst

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Tekstuele inhoud van een Review.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Review testrapport­URL

Naam
testrapport­URL

Herkomst
GEMMA Softwarecatalogus

Definitie

Verwijzing naar locatie waar het testrapport van de succesvolle test is te downloaden

Herkomst definitie
GEMMA Softwarecatalogus

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Review titel

Naam
titel

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Kort tekstueel label van een Review.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Review heeft betrekking op

Naam
heeft betrekking op

Gerelateerd objecttype

Voorzieninggebruik

Herkomst
CIM SWC

Definitie

Een review bevat een beoordeling met betrekking op een Gebruik.

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

###### Voorzieninggebruik

Attribuutsoort details Voorzieninggebruik BBN-score

Naam
BBN-score

Herkomst
CIM SWC

Definitie

Score die uit de baselinetoets komt conform BIO.

Herkomst definitie
CIM SWC

Datum opname
20220929

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Integer

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Voor overheden is het vanaf 1 januari 2020 verplicht om te werken volgens de BIO.

Attribuutsoort details Voorzieninggebruik beheerder

Naam
beheerder

Herkomst
GEMMA Softwarecatalogus

Definitie

Naam van de organisatie/afdeling die in naam van de Gebruikersorganisatie het item
in de Softwarecatalogus beheerd.

Herkomst definitie
GEMMA Softwarecatalogus

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Gegevensgroep Voorzieninggebruik biv-classificatie

Naam
biv-classificatie

Herkomst
CIM SWC

Definitie

Classificatie op het gebied van beschikbaarheid, integriteit en vertrouwelijkheid
volgens het BIV-classificatieraamwerk van een gebruiker.

Herkomst definitie
CIM SWC

Datum opname
20220905

Mogelijk geen waarde

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

BIV-classificatiegegevens

Patroon

Toelichting Mogelijk kunnen er door de alliantie afspraken worden gemaakt over het BIV classificatie
raamwerk dat wordt toegepast.

Gegevensgroeptype BIV-classificatiegegevens

Attribuutsoort details BIV-classificatiegegevens beschikbaarheid

Naam
beschikbaarheid

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Classificatie mbt. de van beschikbaarheid van een voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220905

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details BIV-classificatiegegevens integriteit

Naam
integriteit

Herkomst
CIM SWC

Definitie

Classificatie mbt. de integriteit van een voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220905

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details BIV-classificatiegegevens vertrouwelijkheid

Naam
vertrouwelijkheid

Herkomst
CIM SWC

Definitie

Classificatie mbt. de vertrouwelijkheid van gegevens in een voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorzieninggebruik datum­Inwerktreding

Naam
datum­Inwerktreding

Herkomst
GEMMA Softwarecatalogus

Definitie

Datum waarop de gebruik status van een Voorziening of in gaat of in is gegaan.

Herkomst definitie
GEMMA Softwarecatalogus

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Gegevensgroep Voorzieninggebruik IBP-risico

Naam
IBP-risico

Herkomst
CIM SWC

Definitie

Attribuutsoorten die de optie bieden per voorzieninggebruik meerdere ririco's op het
gebied van IBP te onderkennen en om mitigatiemaatregelingen kenbaar te maken.

Herkomst definitie
CIM SWC

Datum opname
20220929

Mogelijk geen waarde

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek
Overig

Regels

Formaat

Risicoanalyse

Patroon

Toelichting Uitwerking van IBP-risico's kan onvolledig zijn. Verdere discussie is vereist bij
doorontwikkeling.

Gegevensgroeptype Risicoanalyse

Attribuutsoort details Risicoanalyse maatregel­Beschrijving

Naam
maatregel­Beschrijving

Herkomst
CIM SWC

Definitie

Tekstuele beschrijving van de maatregel die genomen is om een IBP-ririco te mitigeren,
beperkt tot de lengte van maximaal een aantal zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Risicoanalyse risicobeschrijving

Naam
risicobeschrijving

Herkomst
CIM SWC

Definitie

Tekstuele beschrijving van een IBP-ririco beperkt tot de lengte van maximaal een aantal
zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorzieninggebruik is­Bedrijfskritisch

Naam
is­Bedrijfskritisch

Herkomst
CIM SWC

Definitie

Geeft aan als hoe kritiek een Voorzieningen kan worden aangemerkt.

Herkomst definitie
CIM SWC

Datum opname
20220902

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorzieninggebruik is­Privacygevoelige­Voorziening

Naam
is­Privacygevoelige­Voorziening

Herkomst

Definitie

Indicatie of een Voorziening privacygevoelig is.

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek

Regels

Formaat

Boolean

Patroon
De verzameling van waarden die gegevens van dit attribuutsoort kunnen hebben, dat
wil zeggen het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de toepassing van het informatie-element.

Attribuutsoort details Voorzieninggebruik mutatiedatum

Naam
mutatiedatum

Herkomst
GEMMA Softwarecatalogus

Definitie

Datum laatste wijziging door de Gebruikersorganisatie van een Voorziening.

Herkomst definitie
GEMMA Softwarecatalogus

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorzieninggebruik opgave­Pakketversie

Naam
opgave­Pakketversie

Herkomst
GEMMA Softwarecatalogus

Definitie

Indicatie of bij registratie van het pakket een Voorzieningversie geregistreerd is.

Herkomst definitie
GEMMA Softwarecatalogus

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Boolean

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Voorzieninggebruik status

Naam
status

Herkomst
GEMMA Softwarecatalogus

Definitie

Lifecycle status van een door een gemeente geregistreerd Voorzieningversie.

Herkomst definitie
GEMMA Softwarecatalogus

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Gebruikstatuslijst

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Voorzieninggebruik heeft betrekking op

Naam
heeft betrekking op

Gerelateerd objecttype

Voorzieningversie

Herkomst
CIM SWC

Definitie

Een voorzieninggebruik heeft betrekking op 1 voorzieningversie.

Herkomst definitie
CIM SWC

Datum opname
20220802

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

###### Contract

Attribuutsoort details Contract afloopdatum

Naam
afloopdatum

Herkomst
CIM SWC

Definitie

Datum waarop de contactduur afgelopen is.

Herkomst definitie
CIM SWC

Datum opname
20220902

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Date

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Contract contractnummer

Naam
contractnummer

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Identificatiecode waarmee een contract geidentificeerd wordt.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Contract ingangsdatum

Naam
ingangsdatum

Herkomst
CIM SWC

Definitie

Datum vanaf waarop het contract geldig is.

Herkomst definitie
CIM SWC

Datum opname
20220902

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Date

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Contract titel

Naam
titel

Herkomst
CIM SWC

Definitie

Kort tekstueel label van een Contract.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Contract wordt afgesloten door

Naam
wordt afgesloten door

Gerelateerd objecttype

Leveranciersorganisatie

Herkomst

Definitie

Een Contract wordt afgesloten door een Leveranciersorganisatie en een Gebruikersorganisatie.

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1 .. *

Indicatie authentiek

Regels

Toelichting Een inhoudelijke toelichting op de toepassing van het informatie-element.

Relatiesoort details Contract betreft

Naam
betreft

Gerelateerd objecttype

Voorzieninggebruik

Herkomst
CIM SWC

Definitie

Een Contract betreft een Gebruik.

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Relatiesoort details Contract betreft

Naam
betreft

Gerelateerd objecttype

Voorzieningaanbod

Herkomst
CIM SWC

Definitie

Een Contract betreft een Voorzieningaanbod.

Herkomst definitie
CIM SWC

Datum opname
20220920

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1 .. *

Indicatie authentiek
Overig

Regels

Relatiesoort details Contract wordt afgesloten door

Naam
wordt afgesloten door

Gerelateerd objecttype

Gebruikersorganisatie

Herkomst
CIM SWC

Definitie

Een Contract wordt afgesloten door een Leveranciersorganisatie en een Gebruikersorganisatie.

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1 .. *

Indicatie authentiek

Regels

##### Gegevensgroeptype details

###### Gegevensgroeptype Risicoanalyse

Attribuutsoort details Risicoanalyse maatregel­Beschrijving

Naam
maatregel­Beschrijving

Herkomst
CIM SWC

Definitie

Tekstuele beschrijving van de maatregel die genomen is om een IBP-ririco te mitigeren,
beperkt tot de lengte van maximaal een aantal zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Risicoanalyse risicobeschrijving

Naam
risicobeschrijving

Herkomst
CIM SWC

Definitie

Tekstuele beschrijving van een IBP-ririco beperkt tot de lengte van maximaal een aantal
zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

###### Gegevensgroeptype BIV-classificatiegegevens

Attribuutsoort details BIV-classificatiegegevens beschikbaarheid

Naam
beschikbaarheid

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Classificatie mbt. de van beschikbaarheid van een voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220905

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details BIV-classificatiegegevens integriteit

Naam
integriteit

Herkomst
CIM SWC

Definitie

Classificatie mbt. de integriteit van een voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220905

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details BIV-classificatiegegevens vertrouwelijkheid

Naam
vertrouwelijkheid

Herkomst
CIM SWC

Definitie

Classificatie mbt. de vertrouwelijkheid van gegevens in een voorziening.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

##### Enumeratie

###### Enumeratie details Gebruikstatuslijst

Lijst met mogelijke gebruikstatussen.

Waarde
Omschrijving

in­Gebruik

De voorziening wordt actief gebruikt.

uitgefaseerd

Voorzieninggebruik is niet meer van toepassing of vervangen door een ander voorzieninggebruik.

### Domein Referentiearchitectuur

05 CIM SWC Referentiearchitectuur - overzicht

Om een voorziening en het gebruik ervan, verder af te bakenen, kan gebruik worden
gemaakt van architectuurelementen / referentieconcepten afkomstig uit een referentiearchitectuur
horende bij een bepaalde sector. In de namenlijst wordt bijgehouden welke referentiearchitecturen
worden ondersteund. In een referentiearchitectuur zitten referentieconcepten zoals
een referentiecomponent, een bedrijfsproces of een applicatieservice. Een referentiecomponent
is een generiek beschreven applicatie en kan bijvoorbeeld worden gebruikt om een voorzieningsversie
te classificeren. Een Voorzieningversie kan worden geclassificeerd / beschreven via
een selectie van &#233;&#233;n of meer referentiecomponenten en een selectie van (door
de referentiecomponenten geleverde) applicatieservices die door de Voorzieningversie
worden geleverd. Aan de kant van het Gebruik door een Organisatie kan middels een
selectie van de door een Voorzieningversie geleverde referentiecomponenten en applicatieservices
worden aangegeven waarvan daadwerkelijk gebruik wordt gemaakt.

Bij standaard is, vergelijkbaar met Voorziening, de beslissing gemaakt deze op te
delen in Standaard en Standaardversie. Dit is gedaan omdat meerdere versies van een
standaard tegelijkertijd kunnen worden toegepast in verschillende organisaties. Een
Leveranciersorganisatie kan de SWC gebruiken om precies aan te geven aan welke standaarden
wordt voldaan. De status van een standaard is afgestemd op de manier zoals het Forum
Standaardisatie dit doet.

#### Objecttypen

##### Referentiearchitectuur

Naam
Referentiearchitectuur

Herkomst
CIM SWC

Definitie

Herbruikbare architecturen, die gebaseerd zijn op best-practices.

Herkomst definitie
CIm SWC

Datum opname
20220725

Unieke aanduiding

Populatie
"GEMMA", "FORA", "WILMA", "NORA".

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

referentiearchitectuur­Naam

Referentiearchitectuur Namenlijst

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Referentiearchitectuur
[ 1 ]

wordt opgehaald uit

Externe Bronnenlijst

[ 0 .. 1 ]

Referentiearchitectuur
[ 1 ]

behoort tot

Sector

[ 0 .. * ]

Referentieconcept

[ 1 .. * ]

afkomstig uit

Referentiearchitectuur
[ 1 ]

Een of meerdere Referentieconcepten zijn afkomstig uit een referentiearchitectuur.

###### Toelichting

Zij bieden een sjabloon voor het opstellen van specifieke enterprise-architecturen
en oplossingsarchitecturen (''solution architectures'').

##### Referentieconcept

Naam
Referentieconcept

Herkomst
CIM SWC

Definitie

Een specifieke vorm van een Archi­Mate, of daarvan afgeleid, concept die een binnen
de sectorspecifieke informatievoorziening herkenbare waarde kan leveren.

Herkomst definitie
CIM SWC

Datum opname
20220725

Unieke aanduiding

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

datum­Wijziging­Status

Datum

0 .. 1

externe­URL

URL van wikipagina waar de beschrijving van het referentieconcept te vinden is.

Character­String

1

naam

Kort tekstueel label van een referentieobject.

Character­String

1

omschrijving

Tekstuele omschrijving van het referentieconcept beperkt tot de lengte van maximaal
een aantal zinnen.

Character­String

1

referentieconcepttype

Een typering van een concept afkomstig uit een referentiearchitectuur.

Referentieconcepttypelijst

1

status

Wel of niet in gebruik bij de referentiearchitectuur.

Boolean

0 .. 1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Referentieconcept
[ 1 ]

beschrijft

Voorzieninggebruik

[ 1 ]

Meerdere referentie concepten kunnen worden gebruikt om een Voorzieninggebruik te
beschrijven.

Referentieconcept
[ 1 .. * ]

beschrijft

Voorzieningversie

[ 0 .. * ]

Meerdere referentie concepten kunnen worden gebruikt om de inhoud van een Voorzieningversie
te beschrijven.

Referentieconcept
[ 0 .. * ]

heeft relatie met

Referentieconcept

[ 1 .. * ]

Referentieconcepten kunnen met elkaar relaties hebben in referentiearchitectuurmodellen.

Referentieconcept
[ 1 .. * ]

wordt geassocieerd met

Standaard

[ 0 .. * ]

Een referentieconcept kan met meerdere standaarden geassocieerd worden.

Referentieconcept
[ 1 .. * ]

afkomstig uit

Referentiearchitectuur

[ 1 ]

Een of meerdere Referentieconcepten zijn afkomstig uit een referentiearchitectuur.

##### Standaardversie

Naam
Standaardversie

Herkomst

Definitie

Een specifieke instantie in de tijd van een standaard.

Herkomst definitie

Datum opname

Unieke aanduiding

Populatie
Voor objecttypen die deel uitmaken van een (basis)registratie betreft dit de beschrijving
van de exemplaren van het gedefinieerde objecttype die in de desbetreffende (basis)Â­registratie
voorhanden zijn.

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

compliancy­Instrument

Beschrijving van het instrument waarmee compliancy aan deze standaard wordt getoetst.

Character­String

1

compliancy­Instrument­URL

URL van webpagina waar de beschrijving van het Compliancy instrument te vinden is.

Character­String

0 .. 1

datum­Wijziging­Status

Datum waarop de status van de standaardversie is gewijzigd.

Datum

0 .. 1

externe­URL

URL van wikipagina waar de beschrijving van de standaard te vinden is.

Character­String

0 .. 1

testrapport­Moet­Gecontroleerd­Worden*

Boolean

1

versieomschrijving

Tekstuele omschrijving van een versie van een standaard beperkt tot de lengte van
maximaal een aantal zinnen.

Character­String

1

status
:

Attributen met betrekking tot de gebruiksstatus van een standaardversie, die is toegekend
door een autoriteit op het gebied van standaarden.

Statusgegevens

0 .. 1

europese­Status

‘Ja’ betekent dat de standaard is erkend door het Multi Stakeholder Platform on ICT
Standardisation van de Europese Commissie.

Boolean

1

functioneel­Toepassingsgebied

Beschrijft de toepassing(en) waarvoor het gebruik van de standaard verplicht is of
aanbevolen wordt (afhankelijk van de lijststatus).

Character­String

0 .. 1

lijst­Status

Status toegekend aan een standaard door een autoriteit op het gebied van standaarden.

Statuslijst

0 .. 1

organisatorisch­Werkingsgebied

Beschrijft de toepassing(en) waarvoor het gebruik van de standaard verplicht is of
aanbevolen wordt (afhankelijk van de lijststatus).

Character­String

0 .. 1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Standaardversie
[ 1 ]

wordt opgehaald uit

Externe Bronnenlijst

[ 0 .. 1 ]

Een standaardversie kan worden opgehaald vanuit een externe bron.

Voorzieningversie

[ 0 .. * ]

ondersteunt

Standaardversie
[ 0 .. * ]

Een versie van een voorziening kan meerdere versies van verschillende standaarden
ondersteunen.

Standaard

[ 1 ]

wordt uitgegeven als

Standaardversie
[ 1 .. * ]

Een standaardversie is een uitgave van een standaard.

###### Toelichting

Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

##### Standaard

Naam
Standaard

Herkomst
CIM SWC

Definitie

Een specifieke vorm van een Beperking, bestaande uit een document dat een set van
regels bevat die beschrijven hoe mensen materialen, producten, diensten, technologieën,
taken, processen en systemen dienen te ontwikkelen en beheren.

Herkomst definitie
NORA en GEMMA

Datum opname
20220725

Unieke aanduiding

Populatie

Kwaliteit

Indicatie abstract object
Nee

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

beheerorganisatie

Character­String

1

grondslag

Grondslag toegekend aan een standaard door een autoriteit op het gebied van standaarden.

Statuslijst

0 .. 1

model­Referentie

Verwijzing naar een URL waar het achterliggende model op te vinden valt.

Character­String

0 .. 1

omschrijving

Tekstuele omschrijving van een Standaard beperkt tot de lengte van maximaal een aantal
zinnen.

Character­String

1

standaardtype

Een typering van een standaard.

Standaardtypelijst

1

standaardversie

Een standaardversie geeft de volgorde aan waarin de standaard in de tijd is gewijzigd.

Character­String

1

volledige­Naam

Kort tekstueel label van een standaard.

Character­String

1

###### Overzicht relaties

Relatienaam met kardinaliteiten
Definitie

Standaard
[ 1 ]

wordt uitgegeven als

Standaardversie

[ 1 .. * ]

Een standaardversie is een uitgave van een standaard.

Referentieconcept

[ 1 .. * ]

wordt geassocieerd met

Standaard
[ 0 .. * ]

Een referentieconcept kan met meerdere standaarden geassocieerd worden.

#### Relatieklassen

##### Relatieklasse Referentierelatie

Naam
Referentierelatie

Definitie

Een specifieke vorm van een Archi­Mate-, of daarvan afgeleid, relatie dat een binnen
de sectorspecifieke informatievoorziening herkenbare waarde kan leveren.

Relatiesoort
Referentieconcept heeft relatie met Referentieconcept

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

naam

Kort tekstueel label van een referentierelatie.

Character­String

1

object­ID

Unieke identificatiecode van het Referentieconcept afkomstig uit de publicatieomgeving
van de referentiearechitectuur waaruit deze is opgehaald.

Character­String

1

omschrijving

Tekstuele omschrijving van de Referentierelatie beperkt tot de lengte van maximaal
een aantal zinnen.

Character­String

1

referentierelatietype

Naam van het type referentierelatie.

Referentierelatietypelijst

1

###### Toelichting

Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

##### Relatieklasse Toepassing Standaard

Naam
Toepassing Standaard

Definitie

Attribuutsoorten relevant bij toepassing van een standaard.

Relatiesoort
Referentieconcept wordt geassocieerd met Standaard

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

indicatie­Verplicht

Indicatie of een standaard verplicht is om toe te passen bij een Referentieconcept.

Boolean

1

#### Gegevensgroeptypen

##### Gegevensgroep Statusgegevens

Naam
Statusgegevens

Herkomst

Definitie

Gegevens met betrekking tot de status van een standaard.

Herkomst definitie

Datum opname

###### Overzicht attributen

Attribuutnaam
Definitie
Formaat
Card

europese­Status

‘Ja’ betekent dat de standaard is erkend door het Multi Stakeholder Platform on ICT
Standardisation van de Europese Commissie.

Boolean

1

functioneel­Toepassingsgebied

Beschrijft de toepassing(en) waarvoor het gebruik van de standaard verplicht is of
aanbevolen wordt (afhankelijk van de lijststatus).

Character­String

0 .. 1

lijst­Status

Status toegekend aan een standaard door een autoriteit op het gebied van standaarden.

Statuslijst

0 .. 1

organisatorisch­Werkingsgebied

Beschrijft de toepassing(en) waarvoor het gebruik van de standaard verplicht is of
aanbevolen wordt (afhankelijk van de lijststatus).

Character­String

0 .. 1

#### Enumeraties

Statuslijst

Referentieconcepttypelijst

Lijst met typeringen van referentieconcepten die binnen het domein van de SWC worden
gebruikt.

Referentiearchitectuur Namenlijst

Lijst met namen van referentiearchitecturen waar de SWC referentieconcepten uit ophaalt.

Referentierelatietypelijst

Lijst met mogelijke type relaties vertaald uit de Archi­Mate specificatie.

Standaardtypelijst

Lijst met typeringen van standaarden die binnen het domein van de SWC worden erkend.

Grondslaglijst

#### Attribuut- en relatiesoort details

##### Objecttype details

###### Referentiearchitectuur

Attribuutsoort details Referentiearchitectuur referentiearchitectuur­Naam

Naam
referentiearchitectuur­Naam

Herkomst

Definitie

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek

Regels

Formaat

Referentiearchitectuur Namenlijst

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben, oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Relatiesoort details Referentiearchitectuur behoort tot

Naam
behoort tot

Gerelateerd objecttype

Sector

Herkomst
CIM SWC

Definitie

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek
Overig

Regels

###### Referentieconcept

Attribuutsoort details Referentieconcept datum­Wijziging­Status

Naam
datum­Wijziging­Status

Herkomst
CIM SWC

Definitie

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Date

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Referentieconcept externe­URL

Naam
externe­URL

Herkomst
CIM SWC

Definitie

URL van wikipagina waar de beschrijving van het referentieconcept te vinden is.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben, oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Attribuutsoort details Referentieconcept naam

Naam
naam

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Kort tekstueel label van een referentieobject.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Kan worden ingevuld aan de hand van een naam, label etc. uit een aangesloten referentiearchitectuur.

Attribuutsoort details Referentieconcept omschrijving

Naam
omschrijving

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Tekstuele omschrijving van het referentieconcept beperkt tot de lengte van maximaal
een aantal zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Deze tekst kan worden gebaseerd op bijvoorbeeld een GEMMA definitite, FORA of VERA
Documentatie etc.

Attribuutsoort details Referentieconcept referentieconcepttype

Naam
referentieconcepttype

Herkomst

Definitie

Een typering van een concept afkomstig uit een referentiearchitectuur.

Herkomst definitie

Datum opname

Mogelijk geen waarde
Nee

Indicatie formele historie

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek

Regels

Formaat

Referentieconcepttypelijst

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben, oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Attribuutsoort details Referentieconcept status

Naam
status

Herkomst
CIM SWC

Definitie

Wel of niet in gebruik bij de referentiearchitectuur.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Boolean

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Referentieconcept beschrijft

Naam
beschrijft

Gerelateerd objecttype

Voorzieninggebruik

Herkomst
CIM SWC

Definitie

Meerdere referentie concepten kunnen worden gebruikt om een Voorzieninggebruik te
beschrijven.

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Toelichting Uit d beschrijvingen in de vorm van referentieconcepten, wordt duidelijk wat het verschil
is tussen aanbod en gebruik van een voorziening.

Relatiesoort details Referentieconcept beschrijft

Naam
beschrijft

Gerelateerd objecttype

Voorzieningversie

Herkomst
CIM SWC

Definitie

Meerdere referentie concepten kunnen worden gebruikt om de inhoud van een Voorzieningversie
te beschrijven.

Herkomst definitie
CIM SWC

Datum opname
20220929

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek
Overig

Regels

Toelichting Uit d beschrijvingen in de vorm van referentieconcepten, wordt duidelijk wat het verschil
is tussen aanbod en gebruik van een voorziening.

Relatiesoort details Referentieconcept heeft relatie met

Naam
heeft relatie met

Gerelateerd objecttype

Referentieconcept

Herkomst
CIM SWC

Definitie

Referentieconcepten kunnen met elkaar relaties hebben in referentiearchitectuurmodellen.

Herkomst definitie
CIM SWC

Datum opname
20220817

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1 .. *

Indicatie authentiek
Overig

Regels

Relatiesoort details Referentieconcept wordt geassocieerd met

Naam
wordt geassocieerd met

Gerelateerd objecttype

Standaard

Herkomst
CIM SWC

Definitie

Een referentieconcept kan met meerdere standaarden geassocieerd worden.

Herkomst definitie
CIM SWC

Datum opname
20220817

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. *

Indicatie authentiek
Overig

Regels

Toelichting Bijvoorbeeld een voorziening die is gebouwd om te voldoen aan een standaard, of een
referentiecomponent waarbij wordt verwacht dat een standaard wordt toegepast.

Relatiesoort details Referentieconcept afkomstig uit

Naam
afkomstig uit

Gerelateerd objecttype

Referentiearchitectuur

Herkomst
CIM SWC

Definitie

Een of meerdere Referentieconcepten zijn afkomstig uit een referentiearchitectuur.

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek

Regels

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

###### Standaardversie

Attribuutsoort details Standaardversie compliancy­Instrument

Naam
compliancy­Instrument

Herkomst
CIM SWC

Definitie

Beschrijving van het instrument waarmee compliancy aan deze standaard wordt getoetst.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Standaardversie compliancy­Instrument­URL

Naam
compliancy­Instrument­URL

Herkomst
CIM SWC

Definitie

URL van webpagina waar de beschrijving van het Compliancy instrument te vinden is.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Standaardversie datum­Wijziging­Status

Naam
datum­Wijziging­Status

Herkomst
CIM SWC

Definitie

Datum waarop de status van de standaardversie is gewijzigd.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Date

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Standaardversie externe­URL

Naam
externe­URL

Herkomst
CIM SWC

Definitie

URL van wikipagina waar de beschrijving van de standaard te vinden is.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben, oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Gegevensgroep Standaardversie status

Naam
status

Herkomst
CIM SWC

Definitie

Attributen met betrekking tot de gebruiksstatus van een standaardversie, die is toegekend
door een autoriteit op het gebied van standaarden.

Herkomst definitie
CIM SWC

Datum opname
20220905

Mogelijk geen waarde

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Statusgegevens

Patroon

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Gegevensgroeptype Statusgegevens

Attribuutsoort details Statusgegevens europese­Status

Naam
europese­Status

Herkomst
Forum Standaardisatie

Definitie

‘Ja’ betekent dat de standaard is erkend door het Multi Stakeholder Platform on ICT
Standardisation van de Europese Commissie.

Herkomst definitie
Forum Standaardisatie

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Boolean

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Statusgegevens functioneel­Toepassingsgebied

Naam
functioneel­Toepassingsgebied

Herkomst
Forum Standaardisatie

Definitie

Beschrijft de toepassing(en) waarvoor het gebruik van de standaard verplicht is of
aanbevolen wordt (afhankelijk van de lijststatus).

Herkomst definitie
Forum Standaardisatie

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Statusgegevens lijst­Status

Naam
lijst­Status

Herkomst
Forum Standaardisatie

Definitie

Status toegekend aan een standaard door een autoriteit op het gebied van standaarden.

Herkomst definitie
Forum Standaardisatie

Datum opname
20220905

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Landelijk kerngegeven

Regels

Formaat

Statuslijst

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een authoriteit op het gebied van standaarden is bijvoorbeeld het Forum Standaardisatie,
Edustandaard of de VNG.

Attribuutsoort details Statusgegevens organisatorisch­Werkingsgebied

Naam
organisatorisch­Werkingsgebied

Herkomst
Forum Standaardisatie

Definitie

Beschrijft de toepassing(en) waarvoor het gebruik van de standaard verplicht is of
aanbevolen wordt (afhankelijk van de lijststatus).

Herkomst definitie
Forum Standaardisatie

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Standaardversie testrapport­Moet­Gecontroleerd­Worden*

Naam
testrapport­Moet­Gecontroleerd­Worden*

Herkomst
CIM SWC

Definitie

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Boolean

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben, oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Attribuutsoort details Standaardversie versieomschrijving

Naam
versieomschrijving

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Tekstuele omschrijving van een versie van een standaard beperkt tot de lengte van
maximaal een aantal zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

###### Standaard

Attribuutsoort details Standaard beheerorganisatie

Naam
beheerorganisatie

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben, oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een inhoudelijke toelichting op de definitie, ter verheldering of nadere duiding.

Attribuutsoort details Standaard grondslag

Naam
grondslag

Herkomst
Forum Standaardisatie

Definitie

Grondslag toegekend aan een standaard door een autoriteit op het gebied van standaarden.

Herkomst definitie
Forum Standaardisatie

Datum opname
20220905

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Landelijk kerngegeven

Regels

Formaat

Statuslijst

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een authoriteit op het gebied van standaarden is bijvoorbeeld het Forum Standaardisatie,
Edustandaard of de VNG.

Attribuutsoort details Standaard model­Referentie

Naam
model­Referentie

Herkomst
CIM SWC

Definitie

Verwijzing naar een URL waar het achterliggende model op te vinden valt.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Standaard omschrijving

Naam
omschrijving

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Tekstuele omschrijving van een Standaard beperkt tot de lengte van maximaal een aantal
zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Standaard standaardtype

Naam
standaardtype

Herkomst
CIM SWC

Definitie

Een typering van een standaard.

Herkomst definitie
CIM SWC

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Standaardtypelijst

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Standaard standaardversie

Naam
standaardversie

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Een standaardversie geeft de volgorde aan waarin de standaard in de tijd is gewijzigd.

Herkomst definitie
WILMA

Datum opname
20220725

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben, oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting

Een standaardversie is het resultaat van een proces waarin een standaard is gerealiseerd
of gewijzigd.

Attribuutsoort details Standaard volledige­Naam

Naam
volledige­Naam

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Kort tekstueel label van een standaard.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Relatiesoort details Standaard wordt uitgegeven als

Naam
wordt uitgegeven als

Gerelateerd objecttype

Standaardversie

Herkomst
CIM SWC

Definitie

Een standaardversie is een uitgave van een standaard.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1 .. *

Indicatie authentiek
Overig

Regels

##### Gegevensgroeptype details

###### Gegevensgroeptype Statusgegevens

Attribuutsoort details Statusgegevens europese­Status

Naam
europese­Status

Herkomst
Forum Standaardisatie

Definitie

‘Ja’ betekent dat de standaard is erkend door het Multi Stakeholder Platform on ICT
Standardisation van de Europese Commissie.

Herkomst definitie
Forum Standaardisatie

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Boolean

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Statusgegevens functioneel­Toepassingsgebied

Naam
functioneel­Toepassingsgebied

Herkomst
Forum Standaardisatie

Definitie

Beschrijft de toepassing(en) waarvoor het gebruik van de standaard verplicht is of
aanbevolen wordt (afhankelijk van de lijststatus).

Herkomst definitie
Forum Standaardisatie

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Attribuutsoort details Statusgegevens lijst­Status

Naam
lijst­Status

Herkomst
Forum Standaardisatie

Definitie

Status toegekend aan een standaard door een autoriteit op het gebied van standaarden.

Herkomst definitie
Forum Standaardisatie

Datum opname
20220905

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Landelijk kerngegeven

Regels

Formaat

Statuslijst

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Een authoriteit op het gebied van standaarden is bijvoorbeeld het Forum Standaardisatie,
Edustandaard of de VNG.

Attribuutsoort details Statusgegevens organisatorisch­Werkingsgebied

Naam
organisatorisch­Werkingsgebied

Herkomst
Forum Standaardisatie

Definitie

Beschrijft de toepassing(en) waarvoor het gebruik van de standaard verplicht is of
aanbevolen wordt (afhankelijk van de lijststatus).

Herkomst definitie
Forum Standaardisatie

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
0 .. 1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

##### Relatieklasse details

###### Relatieklasse Referentierelatie

Attribuutsoort details Referentierelatie naam

Naam
naam

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Kort tekstueel label van een referentierelatie.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Kan worden ingevuld aan de hand van een naam, label etc. uit een aangesloten referentiearchitectuur.

Attribuutsoort details Referentierelatie object­ID

Naam
object­ID

Herkomst
Wiki­XL

Definitie

Unieke identificatiecode van het Referentieconcept afkomstig uit de publicatieomgeving
van de referentiearechitectuur waaruit deze is opgehaald.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Ieder referentieobject krijgt een Object_ID wanneer deze wordt geupload in een publicatieomgeving.
Herleidbaarheid naar het originele element uit de referentiearchituur blijft bewaard
door deze op te slaan.

Attribuutsoort details Referentierelatie omschrijving

Naam
omschrijving

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Tekstuele omschrijving van de Referentierelatie beperkt tot de lengte van maximaal
een aantal zinnen.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Ja

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Character­String

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Deze tekst kan worden gebaseerd op bijvoorbeeld een GEMMA definitite, FORA of VERA
Documentatie etc.

Attribuutsoort details Referentierelatie referentierelatietype

Naam
referentierelatietype

Herkomst
AMP Rijk Datamodel 2.0

Definitie

Naam van het type referentierelatie.

Herkomst definitie
CIM SWC

Datum opname
20220728

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Referentierelatietypelijst

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

###### Relatieklasse Toepassing Standaard

Attribuutsoort details Toepassing Standaard indicatie­Verplicht

Naam
indicatie­Verplicht

Herkomst
CIM SWC

Definitie

Indicatie of een standaard verplicht is om toe te passen bij een Referentieconcept.

Herkomst definitie
CIM SWC

Datum opname
20220817

Mogelijk geen waarde
Nee

Indicatie formele historie
Nee

Indicatie in onderzoek

Aanduiding strijdigheid/nietigheid

Indicatie kardinaliteit
1

Indicatie authentiek
Overig

Regels

Formaat

Boolean

Patroon

Indicatie afleidbaar

Waarde afleidbaar
Nee

Toelichting Indien dit waar is, is de standaard verplicht, indien niet waar is deze aanbevolen.

##### Enumeratie

###### Enumeratie details Statuslijst

Waarde
Omschrijving

archief

‘Archief’ betekent in het verleden op de lijst gestaan heeft of in behandeling geweest
is en nu niet (meer) verplicht of aanbevolen is.

geldend

in­Behandeling

‘In behandeling’ wil zeggen dat de standaard wordt getoetst voor opname op de lijst.

in­Ontwikkeling

De standaard heeft geen status bij het Forum standaardisatie, maar wel andere statusgegevens.

###### Enumeratie details Referentieconcepttypelijst

Lijst met typeringen van referentieconcepten die binnen het domein van de SWC worden
gebruikt.

Waarde
Omschrijving

applicatiecomponent

Een modulair, zelfstandig inzetbaar en vervangbaar deel van een informatiesysteem
dat bepaalde functionaliteit kan leveren.

applicatiefunctie

Een samenhangende groep interne gedragingen van een applicatiecomponent.

applicatieinterface

Een API is een door een (Applicatie)component aangeboden interface waar (andere) (Applicatie)componenten,
Nodes of Actoren Applicatieservices kunnen gebruiken.

applicatieservice

Functionaliteit gebundeld in een service die gebruikt kan worden middels één of meerdere
Applicatie-interfaces.

bedrijfsfunctie

Taak of verantwoordelijkheid, waarvoor vergelijkbare kennis, competenties of bedrijfsmiddelen
ingezet worden, die door een Organisatie in een bepaalde Organisatierol wordt ingevuld.

bedrijfsobject

Een concept dat binnen een bepaald domein wordt gebruikt en betekenis heeft.

bedrijfsproces

Een keten van activiteiten om een product of dienst te leveren die bijdraagt aan de
doelstellingen of bedrijfsfuncties van de organisatie.

data-object

Samenhangende set gegevens die geautomatiseerd kan worden verwerkt.

referentiecomponent

Een specifieke vorm van een Applicatiecomponent, of daarvan afgeleid, concept die
een herkenbare waarde kan leveren, en als zelfstandige, concrete voorziening kan worden
afgenomen of toegepast of geïnstalleerd, beheerd en/of gebruikt.

###### Enumeratie details Referentiearchitectuur Namenlijst

Lijst met namen van referentiearchitecturen waar de SWC referentieconcepten uit ophaalt.

Waarde
Omschrijving

FORA

Funderend Onderwijs Referentie Architectuur

GEMMA

GEMMA staat voor de GEMeentelijke Model Architectuur. Dit is de landelijke referentiearchitectuur
voor gemeenten. GEMMA helpt gemeenten om (ICT-)ontwikkelingen in samenhang aan te
sturen.

HORA

HORA (Hoger Onderwijs Referentie Architectuur) is een verzameling van instrumenten
voor het inrichten van de organisatie en informatiehuishouding van Nederlandse instellingen
voor Hoger Onderwijs.

MORA

MORA is de referentie architectuur voor de MBO-sector die duidelijk maakt hoe een
MBO-school werkt.

NORA

De Nederlandse Overheid Referentie Architectuur biedt principes, definities en modellen
voor het ontwerp en de inrichting van de informatievoorziening van de overheid en
de dienstverlening aan burgers en bedrijven.

PURA

Publieke gezondheid Referentie Architectuur biedt een gedeelde basis om samen te bouwen
aan een vraaggerichte informatievoorziening binnen de Publieke Gezondheid.

ROSA

ROSA is de ketenreferentiearchitectuur voor het gehele onderwijsdomein.

Ve­Ra

De referentiearchitectuur voor veiligheidsregio’s geeft regio’s een richtlijn voor
de inrichting van de integrale informatiehuishouding. Zonder informatiedeling kan
de veiligheidsregio haar inwoners niet goed tegen risico’s beschermen.

WILMA

Waterschaps Informatie en Logische Model Architectuur (WILMA). De waterschappen willen
beter en efficiënter samenwerken met elkaar en in de keten. Concrete kaders helpen
bij het sturen van gemeenschappelijke ontwikkelingen zoals bijvoorbeeld de Omgevingswet.
Architectuur is een strategisch hulpmiddel bij het opzetten en (continu) doorontwikkelen
van de informatiehuishouding van een organisatie.

###### Enumeratie details Referentierelatietypelijst

Lijst met mogelijke type relaties vertaald uit de Archi­Mate specificatie.

Waarde
Omschrijving

compositierelatie

aggregatierelatie

toewijzingrelatie

realisatierelatie

diendende relatie

toegangsrelatie

invloedsrelatie

associatierelatie

triggerende relatie

specialisatierelatie

stroomrelatie

groepering

###### Enumeratie details Standaardtypelijst

Lijst met typeringen van standaarden die binnen het domein van de SWC worden erkend.

Waarde
Omschrijving

###### Enumeratie details Grondslaglijst

Waarde
Omschrijving

aanbevolen

‘Aanbevolen’ betekent dat dit een gangbare of opkomende standaard is waarvan het Forum
Standaardisatie het gebruik aanbeveelt.

geen

De standaard heeft geen status bij het Forum standaardisatie, maar wel andere statusgegevens.

verplicht

‘Verplicht (pas toe of leg uit’) betekent dat de standaard verplicht moet worden uitgevraagd
en toegepast volgens de Instructie rijksdienst bij aanschaf ICT-diensten of ICT-producten.

### Domein Externe bronnen

06 CIM SWC Externe bronnen - overzicht

De Softwarecatalogus haalt gegevens op vanuit verschillende bronnen. Deze gegevens
kunnen worden gebruikt om voorzieningen te beschrijven in de vorm van gestructureerde
blokken. Bijvoorbeeld een concept uit een referentiearchitectuur, zoals een generiek
beschreven bedrijfsproces waarbij een voorziening kan worden gebruikt, of een standaard
waaraan een voorziening voldoet. Ook kunnen kwetsbaarheden worden opgehaald vanaf
externe databases. Zoals te zien in het diagram kan zo een soort netwerk-structuur
ontstaat, waar externe bronnen worden gekoppeld met wat in de SWC staat. Een technologie
als Linked Data zou zich goed kunnen lenen om een dergelijke datastructuur te realiseren.

#### Referentielijsten

##### Referentielijst Externe Bronnenlijst

Naam
Externe Bronnenlijst

Herkomst
CIm SWC

Definitie

Een externe lijst waar alle mogelijke externe bronnen van de SWC worden beheerd.

Herkomst definitie

Datum opname
20221011

Data locatie
Overzicht bronnen.xlsx

Unieke aanduiding

###### Overzicht referentie elementen

Referentie element
Definitie
Formaat
Card

bronnaam

Kort tekstueel label van een externe bron.

Character­String

1

toelichting

Langere tekstuele beschrijving over een externe bron.

Character­String

1

beheerorganisatie

Korte aanduiding voor de beheerorganisatie van een externe bron.

Character­String

1

bron­Locatie

Locatie waarop documentatie van een externe bron te vinden is.

Character­String

1

api­Beschikbaarheid

Indicatie of een API beschikbaar is om de externe bron via te benaderen.

Boolean

1

api­Locatie

Locatie waarop de API van een externe bron kan worden benaderd.

Character­String

1

api­Beschrijving­Beschikbaarheid

Indicatie of de beschrijving van een API beschikbaar is.

Boolean

1

gegevensstandaard­Naam

Naam van een gegevensstandaard/uitwisselformaat waarin de bron gegevens uitwisselt.

Character­String

1

gegevensstandaard­Beschikbaarheid

Indicatie of er een gegevensstandaard/standaard uitwisselformaat beschikbaar is voor
de bron.

Boolean

1

bronkwaliteit

Kwaliteit van een bron beschreven in tekst.

Character­String

1

###### Toelichting

Lijst moet ergens op een vast plek beheerd worden buiten het IM.

#### Attribuut- en relatiesoort details

##### Referentielijst

###### Referentielijst Externe Bronnenlijst

Referentie element Externe Bronnenlijst bronnaam

Naam
bronnaam

Herkomst

Definitie

Kort tekstueel label van een externe bron.

Herkomst definitie

Datum opname
20221011

Indicatie kardinaliteit
1

Formaat

Character­String

Patroon

Referentie element Externe Bronnenlijst toelichting

Naam
toelichting

Herkomst

Definitie

Langere tekstuele beschrijving over een externe bron.

Herkomst definitie

Datum opname

Indicatie kardinaliteit
1

Formaat

Character­String

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Toelichting Een inhoudelijke toelichting op de toepassing van het informatie-element.

Referentie element Externe Bronnenlijst beheerorganisatie

Naam
beheerorganisatie

Herkomst

Definitie

Korte aanduiding voor de beheerorganisatie van een externe bron.

Herkomst definitie

Datum opname
20221011

Indicatie kardinaliteit
1

Formaat

Character­String

Patroon

Referentie element Externe Bronnenlijst bron­Locatie

Naam
bron­Locatie

Herkomst

Definitie

Locatie waarop documentatie van een externe bron te vinden is.

Herkomst definitie

Datum opname

Indicatie kardinaliteit
1

Formaat

Character­String

Patroon
heeft vaak de vorm van een URL

Referentie element Externe Bronnenlijst api­Beschikbaarheid

Naam
api­Beschikbaarheid

Herkomst

Definitie

Indicatie of een API beschikbaar is om de externe bron via te benaderen.

Herkomst definitie

Datum opname
20221011

Indicatie kardinaliteit
1

Formaat

Boolean

Patroon

Referentie element Externe Bronnenlijst api­Locatie

Naam
api­Locatie

Herkomst

Definitie

Locatie waarop de API van een externe bron kan worden benaderd.

Herkomst definitie

Datum opname
20221011

Indicatie kardinaliteit
1

Formaat

Character­String

Patroon
heeft de vorm van een URL

Referentie element Externe Bronnenlijst api­Beschrijving­Beschikbaarheid

Naam
api­Beschrijving­Beschikbaarheid

Herkomst

Definitie

Indicatie of de beschrijving van een API beschikbaar is.

Herkomst definitie

Datum opname
20221011

Indicatie kardinaliteit
1

Formaat

Boolean

Patroon

Referentie element Externe Bronnenlijst gegevensstandaard­Naam

Naam
gegevensstandaard­Naam

Herkomst

Definitie

Naam van een gegevensstandaard/uitwisselformaat waarin de bron gegevens uitwisselt.

Herkomst definitie

Datum opname
20221011

Indicatie kardinaliteit
1

Formaat

Character­String

Patroon

Referentie element Externe Bronnenlijst gegevensstandaard­Beschikbaarheid

Naam
gegevensstandaard­Beschikbaarheid

Herkomst

Definitie

Indicatie of er een gegevensstandaard/standaard uitwisselformaat beschikbaar is voor
de bron.

Herkomst definitie

Datum opname
20221011

Indicatie kardinaliteit
1

Formaat

Boolean

Patroon

Referentie element Externe Bronnenlijst bronkwaliteit

Naam
bronkwaliteit

Herkomst

Definitie

Kwaliteit van een bron beschreven in tekst.

Herkomst definitie

Datum opname
20221011

Indicatie kardinaliteit
1

Formaat

Character­String

Patroon
De verzameling van waarden die gegevens van deze attribuutsoort kunnen hebben oftewel
het waardenbereik, uitgedrukt in een specifieke structuur.

Toelichting Een inhoudelijke toelichting op de toepassing van het informatie-element.

# Epiloog

Epiloog conceptueel model hier.
