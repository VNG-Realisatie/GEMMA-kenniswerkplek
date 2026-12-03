---
id: data-migratie-omzetting
type: specificaties
functiegebied: Data-migratie
pve:
- '30'
bijgewerkt: 2026-12-03
---

# Data-migratie: omzettingstabellen

Bijlage bij [Data-migratie 30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren): per gegeven van de huidige catalogus waar het naartoe gaat in het [Informatiemodel](informatiemodel.md), en per waardenlijst welke huidige waarde welke waarde wordt. Een waarde zonder regel wordt niet geraden: het object komt met de waarde in het migratieverslag. De huidige namen zijn die van de exporttabellen en nodes die de [SQL-scripts van de datamigratie](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) lezen.

De kolom *Basis* zegt waar een regel vandaan komt:

- **besluit**: vastgesteld in de specificatie of het informatiemodel.
- **SQL**: zo zetten de scripts om, en niets spreekt het tegen.
- **voorstel**: nog niet beslist; zie [Open vragen](#open-vragen). Tot het besluit geldt de regel niet.

## Algemeen

| Huidig | Naar | Basis |
|---|---|---|
| GUID van een node | herleiding in het migratieverslag; elk object krijgt een eigen Object ID | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| GUID van een GEMMA-concept (`field_guid`, referentiecomponent-ID) | Object ID van het GEMMA-object | besluit, [Alle objecten](informatiemodel.md#alle-objecten) |
| Meer revisies van een node | de laatste revisie; verwijderde nodes gaan niet mee | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `created` van een node | geen gegeven in het model (historie is van de opdrachtnemer) | besluit, [93](api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel) |
| `mutatiedatum_pakket`, `mutatiedatum_pakketversie`, `mutatiedatum_applicatieportfolio` | Mutatiedatum | voorstel, [V1](#open-vragen) |
| Lege waarde of `.`, `-`, `?`, `n.v.t.`, `nvt`, `n.t.b.`, `nakijken`, `nnb`, `nb`, `onbekend`, `xx`, `xxx` | geen waarde; ontbreekt een verplicht gegeven, dan is het object *onvolledig* | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md); besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

## Organisatie

Bron: de nodes municipality, collaboration en supplier, en de leveranciers van externe pakketten.

| Huidig | Naar | Basis |
|---|---|---|
| municipality | Organisatie, Organisatietype Gemeente, organisatierol afnemer | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| collaboration | Organisatie, Organisatietype Samenwerking, organisatierol afnemer | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| supplier | Organisatie, Organisatietype Leverancier, organisatierol aanbieder | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| leverancier van een extern product zonder supplier | Organisatie, Leverancier, aanbieder, *geregistreerd door* de gemeente of samenwerking | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `title` | Naam | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `field_url` | Contactgegevens: Website | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `field_contact_email` | Contactgegevens: Algemeen e-mailadres | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `field_contact_tel` | Contactgegevens: Telefoonnummer | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `field_contact` | Contactpersoon met Aanspreekpunt ja | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `field_cbs_code` | CBS-nummer (alleen Gemeente) | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `field_collaboration_type` | Samenwerkingtype, zie hieronder | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `organisations_id` van een samenwerking | *is deelnemer van* | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| (geen) | Registratiestatus Actief, Sector gemeenten | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

Een samenwerking zonder type gaat mee zonder Samenwerkingtype en is *onvolledig* (de scripts laten haar weg; besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren): alle organisaties gaan mee).

### Waarden: samenwerkingstype

| Huidig | Naar | Basis |
|---|---|---|
| ICT (bijvoorbeeld Shared Service Center) | ICT-samenwerking | voorstel, [V2](#open-vragen) |
| Shared Service Center | ICT-samenwerking | voorstel, [V2](#open-vragen) |
| Belastingsamenwerking | belastingsamenwerking | voorstel, [V2](#open-vragen) |
| Omgevingsdienst | omgevingsdienst | voorstel, [V2](#open-vragen) |
| Gemeenschappelijke Regeling; Gemeenschappelijke Regeling (samenwerking meerdere domeinen) | nieuwe waarde gemeenschappelijke regeling | voorstel, [V2](#open-vragen) |
| Ambtelijke fusie; Sociaal Domein samenwerking; Uitvoeringsorganisatie; Bedrijfsvoeringsorganisatie; Archiefdienst (regionaal); Gemeentelijke herindeling (gepland); Centrumgemeenteregeling; DVO | nieuwe waarde met dezelfde naam in de lijst van de functioneel beheerder | voorstel, [V2](#open-vragen) |

## Account, accountkoppeling en contactpersoon

Welke accounts meegaan en hoe zij worden geactiveerd, is een vraag aan de product owner ([todo](../todo.md)).

| Huidig | Naar | Basis |
|---|---|---|
| `mail` | Account: E-mailadres | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `name` | Account: Voornaam, Tussenvoegsel, Achternaam; is `name` gelijk aan het e-mailadres van de organisatie, dan de naam uit `field_contact` | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| telefoonnummer van de organisatie | niet als Account: Telefoonnummer: het is niet van de persoon | voorstel, [V3](#open-vragen) |
| `field_gemeente`, `field_leverancier`, `field_collaborations` | Accountkoppeling, één per organisatie | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `mail` gelijk aan `field_contact_email` van de organisatie | Contactpersoon met Aanspreekpunt ja | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `field_notification_subscribe` | geen gegeven in het model | voorstel, [V4](#open-vragen) |

### Waarden: rol

| Huidig | Naar | Basis |
|---|---|---|
| 5, 10 | Gebruikersrol gebruik-beheerder | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| 6 | gebruik-raadpleger | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| 7 | functioneel beheerder | voorstel, [V5](#open-vragen) |
| 8 | VNG-raadpleger | voorstel, [V5](#open-vragen) |
| 9 | aanbod-beheerder | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| 2 | geen gebruikersrol | voorstel, [V5](#open-vragen) |
| 3, 4 | geen regel in de scripts | voorstel, [V5](#open-vragen) |

## Software en softwareversie

Bron: software product en product version (pakketten van leveranciers) en external product (door een gemeente of samenwerking opgevoerd).

| Huidig | Naar | Basis |
|---|---|---|
| software product | Software | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `pakket_naam` | Naam | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `pakket_beschrijving` | Omschrijving, ongesplitst | besluit, [Software](informatiemodel.md#software) |
| `pakket_url_productpagina` | URL productpagina | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| *provides product* | supplier is eigenaar van de software | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| (geen) | Softwaretype applicatie | voorstel, [V6](#open-vragen) |
| (geen) | Licentie: Vorm | voorstel, [V7](#open-vragen) |
| `pakketversie_ondersteunde_technologieën` | Cloud dienstverleningsmodel, zie [Waarden: ondersteunde technologie](#waarden-ondersteunde-technologie) | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| *covers reference component* (`referentiecomponent_id_leverancier`) | *geschikt voor*, van de laatste versie van de leverancier | voorstel, [V8](#open-vragen) |
| product version | Softwareversie | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `pakketversie_naam` | Versienaam | besluit, [Softwareversie](informatiemodel.md#softwareversie) |
| `pakketversie_beschrijving` | Softwareversie: Omschrijving | besluit, [Softwareversie](informatiemodel.md#softwareversie) |
| `pakketversie_status` | Aanbodstatus, zie hieronder | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `start_ontwikkeling` | Datum per aanbodstatus: In ontwikkeling | besluit, [Softwareversie](informatiemodel.md#softwareversie) |
| `start_test` | In ontwikkeling; zijn beide datums gevuld, dan de vroegste | besluit (veld), voorstel, [V9](#open-vragen) (keuze bij twee datums) |
| `start_distributie` | Datum per aanbodstatus: In gebruik | besluit, [Softwareversie](informatiemodel.md#softwareversie) |
| einde ondersteuning (datum) | Datum per aanbodstatus: Einde ondersteuning; de scripts halen haar niet op | voorstel, [V10](#open-vragen) |

### Waarden: status van een pakketversie

| Huidig | Naar | Basis |
|---|---|---|
| In ontwikkeling | in ontwikkeling | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| In gebruik | in gebruik | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| Einde ondersteuning | einde ondersteuning | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| Teruggetrokken | teruggetrokken | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| leeg | geen waarde; *onvolledig* | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

### Waarden: ondersteunde technologie

| Huidig | Naar | Basis |
|---|---|---|
| Dienst - Software as a Service (SAAS) | SaaS (Object ID `923290ab-8e22-46a5-bca3-7b8f496f4121`) | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| On-premise | On-premises (self managed) (Object ID `cd244bb7-596f-493c-9859-e57b54b73af2`) | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| Database - Oracle; Database - Microsoft SQL server; Database - PostgreSQL; Database - Oracle MySQL; Database - Overig | vervalt, met vermelding in het migratieverslag | voorstel, [V11](#open-vragen) |
| OS - Windows server; OS - Linux en overige open source (server); OS - iSeries (OS/400); OS - Overig | vervalt, met vermelding in het migratieverslag | voorstel, [V11](#open-vragen) |
| Desktop - Microsoft Windows; Desktop - Mac OS; Desktop - Linux | vervalt, met vermelding in het migratieverslag | voorstel, [V11](#open-vragen) |
| Mobile - Apple iOS; Mobile - Google Android; Mobile - Microsoft Windows Phone | vervalt, met vermelding in het migratieverslag | voorstel, [V11](#open-vragen) |

### Externe pakketten

| Huidig | Naar | Basis |
|---|---|---|
| `leverancier_naam`, `pakket_naam`, `pakket_versie` | Organisatie, Software en Softwareversie, na het ontdubbelen | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `pakket_versie` met online, n.v.t., actueel, geen, of met portaal, cloud, saas of web erin; `pakket_naam` met saas, cloud of portaal | Versienaam Cloud, als voorbewerking van het ontdubbelen | voorstel, [V12](#open-vragen) |
| lege versie | Versienaam onbekend | voorstel, [V12](#open-vragen) |
| (geen) | Overnamestatus niet overgenomen, *geregistreerd door* de gemeente of samenwerking | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `gebruik_status` In productie, Uit te faseren | Aanbodstatus in gebruik | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `gebruik_status` Gepland, Uitgefaseerd, leeg | geen Aanbodstatus; *onvolledig* | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `referentiecomponenten_id` | *gebruikt voor* van het gebruik, niet *geschikt voor* van de software (de scripts doen beide) | voorstel, [V13](#open-vragen) |

Een versie die een gemeente of samenwerking opvoerde, vervalt als de leverancier dezelfde versie registreerde (besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)).

## Compliancy en testrapport

Bron: de relatie *supports*.

| Huidig | Naar | Basis |
|---|---|---|
| *supports* (pakketversie, standaardversie) | Compliancy van de software met de standaardversie | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| compliancy van meer versies van een pakket | die van de laatste versie | voorstel, [V8](#open-vragen) |
| `compliancy_indicated` j | Ondersteuningsindicatie ja | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `compliancy_indicated` n | Ondersteuningsindicatie nee | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `testrapport_url` | Document met Documenttype testrapport bij de compliancy, als Link | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `testrapport_url` naar www.softwarecatalogus.nl | het bestand ophalen en als Bestand bewaren, want de oude site verdwijnt | voorstel, [V14](#open-vragen) |
| beschrijving, opmerking, toelichting, bestand van *supports* | Document: Toelichting en Bestand; de scripts halen ze niet op | voorstel, [V15](#open-vragen) |

## Gebruik

Bron: het applicatieportfolio (*Gemma uses product*).

| Huidig | Naar | Basis |
|---|---|---|
| rij met een gemeente zonder samenwerking | Gebruik van de gemeente | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| rij met een samenwerking zonder gemeente | Gebruik van de samenwerking, Eigen gebruik ja als zij ook voor deelnemers registreert | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| rij met een samenwerking en een gemeente | Gebruik van de samenwerking met *registreert voor deelnemer* die gemeente (de scripts maken de gemeente de afnemer) | voorstel, [V16](#open-vragen) |
| `pakket_id` | Gebruik *van* software | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `pakketversie_id` | versie van het gebruik | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| rij zonder organisatie of zonder pakket | gaat niet mee; in het migratieverslag | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `gebruik_status` | Gebruiksstatus, zie hieronder | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `gebruik_datum_ingang_status` | Datum gebruiksstatus | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `gebruik_omschrijving` | Interne notitie; bij samenvoegen alle teksten onder elkaar | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) (veld), voorstel, [V17](#open-vragen) (samenvoegen) |
| `pakketversie_gebruik_technologie` | Hostingoptie, zelfde waarden als bij [ondersteunde technologie](#waarden-ondersteunde-technologie) | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| *Gemma uses reference component* (`referentiecomponenten_id`) | *gebruikt voor*, alle van de samengevoegde regels | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| beschrijving van de oplossing bij die relatie | Interne notitie; de scripts halen haar niet op | voorstel, [V18](#open-vragen) |
| *gemma product reference component* | geen eigen gegeven: de verbinding tussen gebruik en referentiecomponent, die in *gebruikt voor* zit | voorstel, [V18](#open-vragen) |
| (geen) | Bevestigingsstatus leeg: het gebruik is bevestigd | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

### Waarden: gebruiksstatus

| Huidig | Naar | Basis |
|---|---|---|
| Gepland | gepland | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| In productie | in productie | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| Uit te faseren | uit te faseren | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| Uitgefaseerd | uitgefaseerd | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| leeg | geen waarde; *onvolledig* | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |

Samenvoegen per afnemer en pakket, ook de status: [Data-migratie 30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren).

## Koppeling

| Huidig | Naar | Basis |
|---|---|---|
| `product_version_id_1` | Koppeling: de eerste software (A) | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `product_version_id_2`, een pakketversie | de tweede software (B); interne koppeling | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `product_version_id_2`, een external component | buitengemeentelijke voorziening op `field_guid`; externe koppeling | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| `product_version_id_intermediair` | *gerealiseerd met intermediair*, op de software van die versie | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `connection_direction` | Richting, zie hieronder | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `connection_protocol` | Protocol, zie hieronder | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `norm_version_id` | Standaardversie *implementeert* de koppeling, op `field_guid` van de node norm version | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `connection_state` | Gebruiksstatus van het gebruik van de koppeling, zie [Waarden: gebruiksstatus](#waarden-gebruiksstatus) | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `state_date` | Datum gebruiksstatus; Datum aanbodstatus: de vroegste datum | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `connection_state` In productie of Uit te faseren bij een van de gebruiken | Koppeling: Aanbodstatus in gebruik | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `connection_state` alleen Gepland, Uitgefaseerd of leeg | geen Aanbodstatus; *onvolledig* | voorstel, [V19](#open-vragen) |
| `additionial_information` | Interne notitie van het gebruik, niet de Toelichting van de koppeling: het is de tekst van de afnemer | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| `organisation_id`, `samenwerking_id` | afnemer: eigenaar, *geregistreerd door* en gebruik | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| type norm, custom, unknown | niet migreren; Koppelingtype volgt uit wat de koppeling verbindt | besluit, [Koppelingtype](informatiemodel.md#waardenlijsten-in-aanbod) |

### Waarden: richting

| Huidig | Naar | Basis |
|---|---|---|
| left_to_right | rechts (van A naar B) | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| right_to_left | links (van B naar A) | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |
| bidirection | links en rechts | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |

### Waarden: transportprotocol

| Huidig | Naar | Basis |
|---|---|---|
| Webservices | webservice | voorstel, [V20](#open-vragen) |
| Digikoppeling-WUS | webservice | voorstel, [V20](#open-vragen) |
| Digikoppeling-ebMS | message queue | voorstel, [V20](#open-vragen) |
| Digikoppeling-grote-berichten | file-transfer | voorstel, [V20](#open-vragen) |
| Bestandsoverdracht | file-transfer | voorstel, [V20](#open-vragen) |
| Upload naar portaal | file-transfer | voorstel, [V20](#open-vragen) |
| Message Queue | message queue | voorstel, [V20](#open-vragen) |
| Database koppeling | databasekoppeling | voorstel, [V20](#open-vragen) |
| leeg | geen Protocol (optioneel) | [SQL](../bronduidingen/documenten/datamigratie-sql-2026-12-03.md) |

## Addendum en overig

| Huidig | Naar | Basis |
|---|---|---|
| addendum met *has signed* (datum) | Document met Documenttype addendum bij de organisatie, met de datum van ondertekening; de scripts halen het niet op | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren); ophalen: voorstel, [V15](#open-vragen) |
| reference component, norm, norm version, external component | niet migreren: uit de GEMMA-import | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| diensten | niet in de huidige catalogus | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| korte en lange beschrijving, logo en links van een organisatie | blijven leeg | besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) |
| historische gegevens | alle versies, ook einde ondersteuning en teruggetrokken, uitgefaseerd gebruik en de datums per status; geen eerdere revisies van nodes | voorstel, [V21](#open-vragen) |

## Verouderde GEMMA-concepten

De verwijzingen uit de huidige gegevens die niet voorkomen in de [GEMMA-release van 2026-10-02](../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md). Zonder opvolger vervalt de verwijzing (besluit, [30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)). Vóór de definitieve migratie wordt de lijst opnieuw bepaald tegen de dan actuele release.

| Soort | Huidig concept | Opvolger (voorstel, [V22](#open-vragen)) |
|---|---|---|
| Referentiecomponent | Wkpb-component | geen |
| Referentiecomponent | Regelbeheercomponent | Toepasbare regelscomponent |
| Referentiecomponent | Sonderingenregistercomponent | BRO-beheercomponent |
| Buitengemeentelijke voorziening | DSO-LV | geen |
| Buitengemeentelijke voorziening | LVBB | geen |
| Standaardversie | StUF Geo IMGeo (actueel) | geen; de standaard StUF Geo IMGeo heeft genummerde versies |
| Standaardversie | Samenwerken (actueel) | Samenwerkfunctionaliteit API-standaard (actueel) |
| Standaardversie | StUF LVBAG 2.06 | geen |

## Open vragen

Per vraag het voorstel in de tabellen hierboven.

| ID | Vraag |
|---|---|
| V1 | Gaat de huidige mutatiedatum mee als Mutatiedatum, of krijgt elk object de datum van de migratie? |
| V2 | Welke samenwerkingstypen komen in de beginlijst, en welke huidige typen vallen samen? |
| V3 | Blijft het telefoonnummer van een account leeg? De scripts vullen het met dat van de organisatie. |
| V4 | Vervalt de notificatievoorkeur? |
| V5 | De rollen functioneel beheerder en VNG-raadpleger bestaan alleen bij een koepelorganisatie, terwijl de huidige accounts ook aan andere organisaties hangen: gaan die rollen naar een accountkoppeling met VNG? En wat betekenen de rollen 2, 3 en 4? Hoort bij de vraag over gebruikers en rollen aan de product owner. |
| V6 | Zijn alle huidige pakketten applicaties? De bron onderscheidt systeemsoftware niet. |
| V7 | De bron kent geen licentie. De scripts maken van elk pakket gesloten, behalve met *open source* in een naam; dat is raden. Voorstel: open source alleen bij die naam, de rest leeg en *onvolledig*. |
| V8 | Compliancy en referentiecomponenten hangen nu aan een versie, in het model aan de software. Alleen de laatste versie, zoals de scripts, laat gegevens vallen. Alternatief: de vereniging van alle versies die niet teruggetrokken zijn. |
| V9 | Welke datum geldt bij ontwikkeling én test? |
| V10 | Staat er in de exportdatabase een datum einde ondersteuning? Zo ja, ophalen. |
| V11 | Mogen database, besturingssysteem, desktop en mobiel platform vervallen? Het model heeft er geen gegeven voor, en de migratie moet zonder verlies. Alternatief: opnemen in de Omschrijving van de versie, of als technologiecomponent. |
| V12 | Past de ontdubbeling deze naamregels toe, of laat de migratie de namen ongewijzigd? |
| V13 | Alleen *gebruikt voor*, omdat *geschikt voor* de opgave van de aanbieder is? Dan heeft een extern pakket geen *geschikt voor* tot de aanbieder het overneemt. |
| V14 | Testrapporten op de oude site ophalen en bewaren? |
| V15 | De scripts uitbreiden met addendum en de overige velden van *supports*? |
| V16 | Past een gebruik van een samenwerking voor een deelnemer bij die deelnemer als afnemer (scripts) of bij de samenwerking met *registreert voor deelnemer* (model)? |
| V17 | Teksten onder elkaar bij samenvoegen, of alleen de laatste? |
| V18 | De scripts uitbreiden met de beschrijving van de oplossing, en haar in de Interne notitie zetten? Klopt de duiding van *gemma product reference component* (na te gaan in de exportdatabase)? |
| V19 | Of: alleen Gepland geeft in ontwikkeling, alleen Uitgefaseerd einde ondersteuning? |
| V20 | Klopt de omzetting per transportprotocol? Geen huidige waarde wordt API. |
| V21 | Is dit wat Bijlage 1.1 met historische gegevens bedoelt? |
| V22 | Kloppen de opvolgers? Te bevestigen door wie de GEMMA beheert; de voorstellen steunen alleen op de naam. |
