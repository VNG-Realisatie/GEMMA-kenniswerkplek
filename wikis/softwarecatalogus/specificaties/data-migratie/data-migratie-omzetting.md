---
id: data-migratie-omzetting
type: specificaties
functiegebied: Data-migratie
pve:
- '30'
bijgewerkt: 2026-12-17
---

# Data-migratie: omzettingstabellen

Bijlage bij [Data-migratie 30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren): per gegeven van de huidige catalogus waar het naartoe gaat in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md), en per waardenlijst welke huidige waarde welke waarde wordt. Een waarde zonder regel wordt niet geraden: het object komt met de waarde in het migratieverslag. De huidige namen zijn die van de exporttabellen en nodes die de [SQL-scripts van de datamigratie](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) lezen. Deze bijlage geldt; de scripts zijn alleen een vindplaats, en waar ze afwijken volgt de migratie de bijlage (besluit van de redacteur, 2026-12-03).

De kolom *Basis* zegt waar een regel vandaan komt:

- **besluit**: vastgesteld in de specificatie of het informatiemodel, of door de redacteur in deze bijlage (zonder link).
- **SQL**: zo zetten de scripts om, en niets spreekt het tegen.
- **voorstel**: nog niet beslist; zie [Open vragen](#open-vragen). Tot het besluit geldt de regel niet.

## Algemeen

| Huidig | Naar | Basis |
|---|---|---|
| GUID van een node | herleiding in het migratieverslag; elk object krijgt een eigen Object ID | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| GUID van een GEMMA-concept (`field_guid`, referentiecomponent-ID) | Object ID van het GEMMA-object | besluit, [Technische gegevens](../informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md#technische-gegevens) |
| Meer revisies van een node | de laatste revisie; verwijderde nodes gaan niet mee | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `created` van een node | geen gegeven in het model (historie is van de opdrachtnemer) | besluit, [93](../informatiemodel%20en%20begrippen/giv-gemeenten.md#93-gebaseerd-op-het-informatiemodel) |
| `mutatiedatum_pakket`, `mutatiedatum_pakketversie`, `mutatiedatum_applicatieportfolio` | Mutatiedatum; een object zonder huidige mutatiedatum krijgt de datum van de migratie | besluit |
| Lege waarde of `.`, `-`, `?`, `n.v.t.`, `nvt`, `n.t.b.`, `nakijken`, `nnb`, `nb`, `onbekend`, `xx`, `xxx` | geen waarde; ontbreekt een verplicht gegeven, dan is het object *onvolledig* | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md); besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

## Organisatie

Bron: de nodes municipality, collaboration en supplier, en de leveranciers van externe applicaties.

| Huidig | Naar | Basis |
|---|---|---|
| municipality | Gemeente, Afnemer | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| collaboration | Samenwerking, Afnemer | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| supplier | Leverancier, Aanbieder | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| leverancier van een extern product zonder supplier | Leverancier, Aanbieder, *is geregistreerd door* de gemeente of samenwerking | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `title` | Organisatienaam | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `field_url` | Contactgegevens: Website | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `field_contact_email` | Contactgegevens: Algemeen e-mailadres | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `field_contact_tel` | Contactgegevens: Telefoonnummer | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `field_contact` | Organisatie *heeft contactpersoon* Gebruikersaccount (het account met het e-mailadres uit `field_contact_email`, hieronder) | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `field_cbs_code` | CBS-nummer (alleen Gemeente) | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `field_collaboration_type` | Samenwerkingtype, zie hieronder | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `organisations_id` van een samenwerking | *is deelnemer van* | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| (geen) | Registratiestatus Actief, Sector gemeenten | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

Een samenwerking zonder type gaat mee zonder Samenwerkingtype en is *onvolledig* (de scripts laten haar weg; besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren): alle organisaties gaan mee).

### Waarden: samenwerkingstype

| Huidig | Naar | Basis |
|---|---|---|
| ICT (bijvoorbeeld Shared Service Center); Shared Service Center | ICT-samenwerking | besluit van de product owner, 2026-12-15 |
| Belastingsamenwerking | Belastingsamenwerking | besluit van de product owner, 2026-12-15 |
| Omgevingsdienst | Omgevingsdienst | besluit van de product owner, 2026-12-15 |
| Sociaal Domein samenwerking | Sociaal domein | besluit van de product owner, 2026-12-15 |
| Archiefdienst (regionaal) | Archiefdienst | besluit van de product owner, 2026-12-15 |
| Ambtelijke fusie | Ambtelijke fusie | besluit van de product owner, 2026-12-15 |
| Gemeenschappelijke Regeling (samenwerking meerdere domeinen) | Meerdere domeinen | besluit van de product owner, 2026-12-15 |
| Gemeenschappelijke Regeling; Uitvoeringsorganisatie; Bedrijfsvoeringsorganisatie; Centrumgemeenteregeling; DVO; Gemeentelijke herindeling (gepland) | geen waarde: de samenwerking gaat mee als *onvolledig* en kiest een type bij de eerstvolgende wijziging; het huidige type staat in het migratieverslag | besluit van de product owner, 2026-12-15; de waarde zegt niets over het werkgebied |

## Gebruikersaccount, accountkoppeling en contactpersoon

Hoe een account wordt geactiveerd: zie [Data-migratie 30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren).

| Huidig | Naar | Basis |
|---|---|---|
| account dat in de 3 jaar vóór de definitieve migratie niet heeft ingelogd (`last_access`) | gaat niet mee; in het migratieverslag | besluit |
| account zonder organisatie | gaat niet mee; in het migratieverslag | afgeleid: een account heeft altijd een organisatie ([Toegangsbeveiliging 81](../eisen/toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie)) |
| `mail` | Gebruikersaccount: E-mailadres | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `name` | Gebruikersaccount: Voornaam, Tussenvoegsel, Achternaam; is `name` gelijk aan het e-mailadres van de organisatie, dan de naam uit `field_contact` | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `field_contact_tel` van de organisatie | Gebruikersaccount: Telefoonnummer, alleen bij het account van de contactpersoon van de organisatie (`mail` gelijk aan `field_contact_email`): in de huidige catalogus heeft een gebruiker geen eigen telefoonnummer, en het nummer bij de organisatie is dat van de contactpersoon (de scripts geven het aan elk account) | besluit |
| `field_gemeente`, `field_leverancier`, `field_collaborations` | Accountkoppeling, één per organisatie | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `mail` gelijk aan `field_contact_email` van de organisatie | Organisatie *heeft contactpersoon* dit Gebruikersaccount | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `field_notification_subscribe` | gaat niet mee: de catalogus kent geen notificaties waarop een gebruiker zich abonneert | besluit |

### Waarden: rol

| Huidig | Naar | Basis |
|---|---|---|
| 5, 10 | Gebruikersrol gebruik-beheerder | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| 6 | gebruik-raadpleger | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| 7 | functioneel beheerder, in een accountkoppeling met VNG als koepelorganisatie | besluit |
| 8 | VNG-raadpleger, in een accountkoppeling met VNG als koepelorganisatie | besluit |
| 9 | aanbod-beheerder | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| 2, 3, 4 | geen gebruikersrol; het account in het migratieverslag | besluit |

## Softwareproduct en softwareversie

Bron: software product en product version (applicaties van leveranciers) en external product (door een gemeente of samenwerking opgevoerd).

| Huidig | Naar | Basis |
|---|---|---|
| software product | Softwareproduct | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `pakket_naam` | Productnaam | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `pakket_beschrijving` | Omschrijving, ongesplitst | besluit, [Softwareproduct](../informatiemodel%20en%20begrippen/giv-gemeenten.md#softwareproduct) |
| `pakket_url_productpagina` | URL productpagina | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| *provides product* | Aanbieder (de supplier) *is eigenaar van* het Softwareproduct | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| (geen) | Applicatie (het soort softwareproduct) | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| (geen) | Licentievorm open source bij *open source* in de naam van leverancier, applicatie of versie, anders gesloten | besluit |
| `pakketversie_ondersteunde_technologieën` | Cloud dienstverleningsmodel, zie [Waarden: ondersteunde technologie](#waarden-ondersteunde-technologie) | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| *covers reference component* (`referentiecomponent_id_leverancier`) | *is geschikt voor*: de referentiecomponenten van alle versies van de leverancier die niet teruggetrokken zijn | besluit |
| product version | Softwareversie | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `pakketversie_naam` | Versienaam | besluit, [Softwareversie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#softwareversie) |
| `pakketversie_beschrijving` | Softwareversie: Omschrijving | besluit, [Softwareversie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#softwareversie) |
| `pakketversie_status` | Ondersteuningsstatus van de versie en Leverbaarheid van het softwareproduct, zie hieronder | besluit van de product owner, 2026-12-15 |
| `start_ontwikkeling`, `start_test` | gaan niet mee: de status in ontwikkeling bestaat niet meer | besluit van de product owner, 2026-12-15 |
| `start_distributie` | Datum per ondersteuningsstatus: Ondersteund | besluit, [Softwareversie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#softwareversie) |
| einde ondersteuning (datum) | Datum per ondersteuningsstatus: Einde ondersteuning; de scripts halen haar niet op, de migratie wel; heeft de exportdatabase haar niet, dan staat dat in het migratieverslag | besluit |

### Waarden: status van een pakketversie

| Huidig | Naar | Basis |
|---|---|---|
| In ontwikkeling, in gebruik bij minstens één gemeente of samenwerking | ondersteund; het softwareproduct is leverbaar | besluit van de product owner, 2026-12-15 |
| In ontwikkeling, bij niemand in gebruik | gaat niet mee; in het migratieverslag. De gevolgen zijn een open vraag bij [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) | besluit van de product owner, 2026-12-15 |
| In gebruik | ondersteund | besluit van de product owner, 2026-12-15 |
| Einde ondersteuning | einde ondersteuning | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| Teruggetrokken | einde ondersteuning | besluit van de product owner, 2026-12-15 |
| leeg | geen waarde; *onvolledig* | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

Een softwareproduct waarvan alle versies Teruggetrokken zijn, wordt *niet meer leverbaar*, elk ander softwareproduct *leverbaar* (besluit van de product owner, 2026-12-15).

### Waarden: ondersteunde technologie

| Huidig | Naar | Basis |
|---|---|---|
| Dienst - Software as a Service (SAAS) | SaaS (Object ID `923290ab-8e22-46a5-bca3-7b8f496f4121`) | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| On-premise | On-premises (self managed) (Object ID `cd244bb7-596f-493c-9859-e57b54b73af2`) | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| Database - Oracle; Database - Microsoft SQL server; Database - PostgreSQL; Database - Oracle MySQL; Database - Overig | vervalt, met vermelding in het migratieverslag | besluit |
| OS - Windows server; OS - Linux en overige open source (server); OS - iSeries (OS/400); OS - Overig | vervalt, met vermelding in het migratieverslag | besluit |
| Desktop - Microsoft Windows; Desktop - Mac OS; Desktop - Linux | vervalt, met vermelding in het migratieverslag | besluit |
| Mobile - Apple iOS; Mobile - Google Android; Mobile - Microsoft Windows Phone | vervalt, met vermelding in het migratieverslag | besluit |

### Externe applicaties

| Huidig | Naar | Basis |
|---|---|---|
| `leverancier_naam`, `pakket_naam`, `pakket_versie` | Leverancier, Softwareproduct en Softwareversie, na het ontdubbelen | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `pakket_versie` met online, n.v.t., actueel, geen, of met portaal, cloud, saas of web erin; `pakket_naam` met saas, cloud of portaal | Versienaam Cloud, als voorbewerking van het ontdubbelen | besluit |
| lege versie | Versienaam onbekend | besluit |
| (geen) | Registratiebeheerder derde, *is geregistreerd door* de gemeente of samenwerking | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `gebruik_status` In productie, Uit te faseren | Ondersteuningsstatus ondersteund | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `gebruik_status` Gepland, Uitgefaseerd, leeg | geen Ondersteuningsstatus; *onvolledig* | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `referentiecomponenten_id` | *wordt gebruikt voor* van het gebruik en *is geschikt voor* van de applicatie | besluit |

Een versie die een gemeente of samenwerking opvoerde, vervalt als de leverancier dezelfde versie registreerde (besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)).

## Compliancy en testrapport

Bron: de relatie *supports*.

| Huidig | Naar | Basis |
|---|---|---|
| *supports* (pakketversie, standaardversie) | Compliancy van het softwareproduct met de standaardversie | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| compliancy van meer versies van een applicatie | de compliancy met elke standaardversie van alle versies die niet teruggetrokken zijn; verschilt de ondersteuning (`compliancy_indicated` j of n) tussen de versies, dan telt die van de laatste versie; de testrapporten van al die versies | besluit |
| `compliancy_indicated` j | Compliancy | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `compliancy_indicated` n | geen Compliancy: zonder ondersteuning is er geen compliancy ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#compliancy)) | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `testrapport_url` | Document met Documenttype testrapport bij de compliancy, als Link | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `testrapport_url` naar www.softwarecatalogus.nl | het bestand ophalen en als Bestand bewaren, want de oude site verdwijnt | besluit |
| beschrijving, opmerking, toelichting, bestand van *supports* | Document: Toelichting en Bestand; de scripts halen ze niet op, de migratie wel | besluit |

## Gebruik

Bron: het applicatieportfolio (*Gemma uses product*).

| Huidig | Naar | Basis |
|---|---|---|
| rij met een gemeente zonder samenwerking | Gebruik van de gemeente | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| rij met een samenwerking zonder gemeente | Gebruik van de samenwerking, Eigen gebruik ja als zij ook voor deelnemers registreert | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| rijen met een samenwerking en een gemeente | één Gebruik van de samenwerking per applicatie, met *is voor deelnemer* naar elke gemeente uit die rijen; Eigen gebruik ja als er ook een rij met alleen de samenwerking is, anders nee; een gemeente die geen deelnemer van de samenwerking is, in het migratieverslag (de scripts maken de gemeente de afnemer) | besluit |
| `pakket_id` | Gebruik *betreft* Softwareproduct | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `pakketversie_id` | Gebruik *betreft versie* Softwareversie | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| rij zonder organisatie of zonder applicatie | gaat niet mee; in het migratieverslag | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `gebruik_status` | Versiestatus van de versie, en de Gebruiksstatus, zie hieronder | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `gebruik_datum_ingang_status` | Datum versiestatus; bij Gepland en Niet meer in gebruik ook Datum gebruiksstatus | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `gebruik_omschrijving` | Interne notitie; bij samenvoegen die van de rij met de laatste mutatiedatum, de andere in het migratieverslag | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `pakketversie_gebruik_technologie` | Hostingoptie, zelfde waarden als bij [ondersteunde technologie](#waarden-ondersteunde-technologie) | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| *Gemma uses reference component* (`referentiecomponenten_id`) | *wordt gebruikt voor*, alle van de samengevoegde regels | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| beschrijving van de oplossing bij die relatie | Interne notitie; de scripts halen haar niet op, de migratie wel | besluit |
| *gemma product reference component* | niet migreren: de scripts gebruiken haar niet | besluit |
| (geen) | Bevestigingsstatus leeg: het gebruik is bevestigd | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

### Waarden: gebruiksstatus

| Huidig | Versiestatus | Gebruiksstatus | Basis |
|---|---|---|---|
| Gepland | gepland | gepland | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md); besluit van de redacteur, 2026-12-17 |
| In productie | in productie | in gebruik | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md); besluit van de redacteur, 2026-12-17 |
| Uit te faseren | uit te faseren | in gebruik | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md); besluit van de redacteur, 2026-12-17 |
| Uitgefaseerd | uitgefaseerd | niet meer in gebruik | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md); besluit van de redacteur, 2026-12-17 |
| leeg | geen waarde; *onvolledig* | geen waarde; *onvolledig* | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

Zonder versie, en bij een koppeling, is er alleen een gebruiksstatus. De huidige datum bij Uit te faseren gaat ongewijzigd mee, ook al is dat in het nieuwe model de geplande einddatum; de afnemer past haar zo nodig aan.

Samenvoegen per afnemer en applicatie, ook de status: [Data-migratie 30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren).

## Koppeling

| Huidig | Naar | Basis |
|---|---|---|
| `product_version_id_1` | de applicatie links in de koppeling (A): zij *heeft interne* of *externe koppeling met* wat rechts staat | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `product_version_id_2`, een pakketversie | Applicatie A *heeft interne koppeling met* de tweede applicatie (B), met de Koppeling als relatieklasse | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `product_version_id_2`, een external component | Applicatie A *heeft externe koppeling met* de Buitengemeentelijke voorziening op `field_guid`, met de Koppeling als relatieklasse | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `product_version_id_intermediair` | Koppeling *loopt via* het Softwareproduct van die versie | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `connection_direction` | Richting, zie hieronder | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `connection_protocol` | Protocol van het gebruik van de koppeling door die afnemer, zie hieronder | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `norm_version_id` | Het gebruik van de koppeling door die afnemer *implementeert* de Standaardversie op `field_guid` van de node norm version (besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)); de koppeling krijgt geen aansluiting | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `connection_state` | Gebruiksstatus van het gebruik van de koppeling, zie [Waarden: gebruiksstatus](#waarden-gebruiksstatus) | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `state_date` | Datum gebruiksstatus, alleen bij Gepland en Niet meer in gebruik | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `additionial_information` | Interne notitie van het gebruik, niet de Toelichting van de koppeling: het is de tekst van de afnemer | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `organisation_id`, `samenwerking_id` | Gebruik van de Koppeling door die afnemer; registraties met dezelfde kanten, richting en intermediair, ook met A en B omgewisseld en de richting omgekeerd, worden één Koppeling (R10), zonder ondersteuningsniveaus, met als registrator VNG en Registratiebeheerder VNG (R3) | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| type norm, custom, unknown | niet migreren: het is afgeleid uit `norm_version_id` (met standaardversie norm, zonder custom). Maatwerk van het gebruik volgt dezelfde regel: met standaardversie nee, zonder ja | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

### Waarden: richting

| Huidig | Naar | Basis |
|---|---|---|
| left_to_right | rechts (van A naar B) | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| right_to_left | links (van B naar A) | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| bidirection | links en rechts | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |

### Waarden: transportprotocol

| Huidig | Naar | Basis |
|---|---|---|
| Webservices; Digikoppeling-WUS; Digikoppeling-ebMS; Digikoppeling-grote-berichten; Bestandsoverdracht; Upload naar portaal; Message Queue; Database koppeling | een waarde met dezelfde naam, die de migratie aan de waardenlijst toevoegt; elk gebruik houdt het protocol van de eigen registratie | besluit |
| leeg | geen Protocol (optioneel) | [SQL](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |

## Addendum en overig

| Huidig | Naar | Basis |
|---|---|---|
| addendum met *has signed* (datum) | Document met Documenttype addendum bij de organisatie, met de datum van ondertekening; de scripts halen het niet op, de migratie wel | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| reference component, norm, norm version, external component | niet migreren: uit de GEMMA-import | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| diensten | niet in de huidige catalogus | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| korte en lange beschrijving, logo en links van een organisatie | blijven leeg | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| historische gegevens | alle versies, ook einde ondersteuning en teruggetrokken, uitgefaseerd gebruik en de datums per status; geen eerdere revisies van nodes | besluit |

## Verouderde GEMMA-concepten

De verwijzingen uit de huidige gegevens die niet voorkomen in de [GEMMA-release van 2026-10-02](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md). Geen ervan krijgt een opvolger: de verwijzing vervalt en staat in het migratieverslag, zoals in de scripts (besluit). Vóór de definitieve migratie wordt de lijst opnieuw bepaald tegen de dan actuele release.

| Soort | Huidig concept |
|---|---|
| Referentiecomponent | Wkpb-component |
| Referentiecomponent | Regelbeheercomponent |
| Referentiecomponent | Sonderingenregistercomponent |
| Buitengemeentelijke voorziening | DSO-LV |
| Buitengemeentelijke voorziening | LVBB |
| Standaardversie | StUF Geo IMGeo (actueel) |
| Standaardversie | Samenwerken (actueel) |
| Standaardversie | StUF LVBAG 2.06 |

## Open vragen

Geen.
