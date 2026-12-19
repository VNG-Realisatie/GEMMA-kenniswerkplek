---
id: gemma-ggm-relatienamen
type: lijst
titel: Vervangende BO-relaties
---

# Vervangende BO-relaties

<!-- Gegenereerd door tools/gemma_ggm.py uit relatienamen.yaml. Wijzig het register, niet deze pagina. -->

Een GGM-relatie tussen twee bedrijfsobjecten gaat ongewijzigd mee (451 relaties). Staat er een ongemarkeerd data-object tussen twee bedrijfsobjecten, dan wordt één van de twee relaties de vervanger; niets of meer dan één vervanger wordt gemeld.

## Te kiezen

| Data-object | Bedrijfsobjecten | Keuze of reden |
|---|---|---|
| Aanvraag verlenging Inburgeringstermijn | Inburgeringstermijn (beoordeling Aanvraag) · Inburgeraar (heeft) | open |
| Activiteit | Reservering (heeft) · Programma (bestaat uit) | open |
| Activiteit Omgevingswet | Heffinggrondslag (heeft) · VTHzaak (Heeft) | open |
| Bankrekening | Aflossing (Aflossing is gedaan vanuit Bankrekening) · Client (bezit) | open |
| Bedrijfsprocestype | Zaaktype (heeft) · Bedrijfsproces (is van) | open |
| Beheerobject | Melding (betreft) · IMGeo-object (verwijst naar) | open |
| Belijning | Binnenlocatie (heeft) · Veld (heeft) | open |
| CPV-code | Aanbesteding Inhuur (valt onder) · Aanbesteding (valt onder) | open |
| Categorie | Leverancier (gekwalificeerd) · Aanbesteding Inhuur (valt binnen) | open |
| Contact | NatuurlijkPersoon (met) · Vestiging (bij) | open |
| Elektriciteitskast | Weginrichtingsobject (heeft deel) · Sensor (is verbonden met) | open |
| Formuliersoort | Zaaktype (is aanleiding voor) · AanvraagOfMelding (aanvraag met ) | open |
| Gemeente | Schuldhulptraject (onder verantwoordelijkheid van) · Asielstatushouder (is gekoppeld aan ) | open |
| GenotenOpleiding | Opleiding (soort opleiding) · Werknemer (heeft genoten) | heeft genoten |
| Informering | Incident (informering) · NatuurlijkPersoon (informering) | open |
| Kwalificatie | Leverancier (heeft) · Aanbesteding (betreft) | open |
| Leveringscomponent | Vordering (Leveringscomponent levert Vordering) · Kostenplaats (heeft) | open |
| Locatie | Route (gaat langs) · Container (heeft) | open |
| LocatieaanduidingWozObject | Nummeraanduiding (verwijst naar) · WOZ-object (heeft) | open |
| Locatieonroerendezaak | AdresseerbaarObject (heeft Adresseerbaar object) · KadastraleOnroerendeZaak (heeft adres) | open |
| Objectrelatie | Vastgoedobject (heeft) · Rechtspersoon (heeft) | open |
| Omgevingswaarderegel | Omgevingsnorm (beschrijft) · Omgevingswaarde (beschrijft) | open |
| Onderwijsloopbaan | Leerling (heeft) · School (kent) | open |
| Paalconstructie | Bord (is verbonden met) · Sensor (is verbonden met) | open |
| Pand | Vastgoedobject (betreft) · Beschermde Status (betreft) | open |
| Prijsregel | Fractie (betreft) · Prijsafspraak (heeft) | betreft |
| Product | Leverancier (leverancier) · Balieverkoop (betreft) | open |
| Productie-eenheid | Leverancier (betreft) · Reservering (betreft) | open |
| Profiel | Client (heeft) · Vermogenscomponent (bevat) | open |
| Regeltekst | Omgevingsdocument (bevat) · Juridische Regel (is opgenomen in) | open |
| Schuldhulporganisatie | Contactpersoon (heeft) · Schuldhulptraject (voert traject uit) | open |
| Tarief | Contract (bevat) · Voorziening (heeft) | open |
| Uithouder | Bord (is verbonden met) · Sensor (is verbonden met) | open |
| Uitnodiging | Leverancier (gericht aan) · Aanbesteding Inhuur (betreft) | open |
| Uitvoerende instantie | Verzoek (behandelaar) · Medewerker (werkt bij) | open |
| Video-opname | Vergadering (betreft) · Erfgoed Object (betreft) | open |
| Virtuele ruimte | Leiding (heeft deel) · Bouwwerk (heeft deel) | open |
| Wandarm | Sensor (is verbonden met) · Bord (is verbonden met) | open |
| Zaal | Tentoonstelling (–) · Reservering (betreft) | open |
| Zorgelijke Situatie | Zorgmelding (naar aanleiding van) · Incident (berust op) | open |

## Gemeld

| Data-object | Bedrijfsobjecten | Keuze of reden |
|---|---|---|
| Aankondiging | Aanbesteding (mondt uit) → Medewerker, Zaak | lang pad via meer ongemarkeerde data-objecten |
| Aanmelding | Schuldhulptraject (bevat) → Schuldregeling, Contactpersoon | lang pad via meer ongemarkeerde data-objecten |
| AanvraagOfMelding | Leerling (betreft) · Beslissing (leidt tot) · School (betreft) | meer dan twee BO-buren |
| Aanvraagdata | AanvraagOfMelding (heeft data) → Zaaktype | lang pad via meer ongemarkeerde data-objecten |
| Aanvraagtype | Aanvraag (beschrijft) → Dienst, Besluit, Vordering, Beschikking, Kostenplaats | lang pad via meer ongemarkeerde data-objecten |
| Adresaanduiding | Nummeraanduiding (verwijst naar) → Pand, KadastraalPerceel, Woonplaats, Vastgoedobject, Briefadres, Beschermde Status, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Verblijfsobject, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Ligplaats, Schuldhulptraject, Standplaats, AdresseerbaarObject, Areaal, KadastraleOnroerendeZaak, NatuurlijkPersoon, Besluit, Vestiging, OpenbareRuimte, Ingezetene, Vaartuig, VTH-Melding, Huishouden | lang pad via meer ongemarkeerde data-objecten |
| Aflossingsafspraak | Aflossing (Aflossingsafspraak bevat Aflossing) · Vordering (Aflossingsafspraak betreft Vordering) · Aflossingsplan (bevat) | meer dan twee BO-buren |
| Afvalwatersysteem | Rioolstelsel (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Agendapunt | Stemming (hoort bij) · Vergadering (heeft) · Raadsstuk (behandelt) | meer dan twee BO-buren |
| Apparaat | Installatie (is verbonden met) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Armatuur | Installatie (heeft deel) · Kunstwerk (heeft deel) · Bouwwerk (heeft deel) · Straatmeubilair (heeft deel) | meer dan twee BO-buren |
| Bankafschriftregel | Bankafschrift (heeft) · Mutatie (leidt tot) · Betaling (komt voor op) | meer dan twee BO-buren |
| Batch | Applicatie (heeft herkomst) → Mutatie | lang pad via meer ongemarkeerde data-objecten |
| Batchregel | Mutatie (leidt tot) → Applicatie | lang pad via meer ongemarkeerde data-objecten |
| Begrotingregel | Doelstelling (betreft) · Product (betreft) · Kostenplaats (betreft) · Begroting (heeft) | meer dan twee BO-buren |
| Betrokkene | Zaak (oefent uit) · NatuurlijkPersoon (is) · Klantcontact (heeft klantcontacten) · OrganisatorischeEenheid (is) · NietNatuurlijkPersoon (is) · Medewerker (is) | meer dan twee BO-buren |
| Bibliotheek | Samenwerkomgeving (heeft bibliotheken) → Medewerker | lang pad via meer ongemarkeerde data-objecten |
| Boom | Groenobject (is verbonden met) · Weginrichtingsobject (is verbonden met) · Oppervlaktewater (is verbonden met) | meer dan twee BO-buren |
| Bouwdeelelement | Werkbon (betreft) → Vastgoedobject, MJOP | lang pad via meer ongemarkeerde data-objecten |
| Buurt | Pand (zonder verblijfsobject ligt in) · Areaal (ligt in) · OpenbareRuimte (ligt in) | meer dan twee BO-buren |
| Compartiment | Sensor (bevat) · Sensor (is onderdeel van) → Functionele zonering, Bord, Leiding, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Constructielaag | Drainagestelsel (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Containertype | Container (soort) → Route, Fractie | lang pad via meer ongemarkeerde data-objecten |
| Declaratieregel | Toewijzing (is op basis van) · Client (betreft) · Beschikking (is voor) · Declaratie (valt binnen) | meer dan twee BO-buren |
| Deelproces | Bedrijfsproces (is deel van) → Zaak, Zaaktype, VTHzaak | lang pad via meer ongemarkeerde data-objecten |
| Deur | Kunstwerk (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Diensttype | Dienst (beschrijft) → Besluit, Vordering, Beschikking, Aanvraag, Kostenplaats | lang pad via meer ongemarkeerde data-objecten |
| Domein/Taakveld | Dienst (valt binnen) → Zaaktype | lang pad via meer ongemarkeerde data-objecten |
| Doos | Artefact (zit in) → Document, Archeologiebesluit, Vindplaats, Vondst | lang pad via meer ongemarkeerde data-objecten |
| Drain | Drainagestelsel (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Examenonderdeel | Examen (–) · Vrijstelling (vrijstelling voor) · Ontheffing (ontheffing voor) | meer dan twee BO-buren |
| Factuurregel | Heffing (in rekening gebracht op) · Mutatie (leidt tot) · Factuur (heeft) | meer dan twee BO-buren |
| FormulierInhuur | Document (–) · Kostenplaats (heeft) · Aanbesteding Inhuur (mondt uit in) · Medewerker (aanvrager) | meer dan twee BO-buren |
| FormulierVerlengingInhuur | Medewerker (aanvrager) · Inkooporder (betreft) · Document (–) · Leverancier (ingehuurd via) · Medewerker (betreft) | meer dan twee BO-buren |
| Foto | Beschermde Status (monument fotos) · VTH-Melding (heeft) · Erfgoed Object (betreft) | meer dan twee BO-buren |
| Fundering | Kunstwerk (heeft deel) · Leiding (heeft deel) · Bouwwerk (heeft deel) | meer dan twee BO-buren |
| GeboorteIngeschrevenNatuurlijkPersoon | Woonplaats (heeft plaatsgevonden in) → Pand, KadastraalPerceel, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Verblijfsobject, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Ligplaats, Schuldhulptraject, Standplaats, AdresseerbaarObject, Areaal, KadastraleOnroerendeZaak, NatuurlijkPersoon, Besluit, Vestiging, OpenbareRuimte, Ingezetene, Vaartuig, VTH-Melding, Huishouden | lang pad via meer ongemarkeerde data-objecten |
| Gebouwcomponent | Bouwwerk (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair | lang pad via meer ongemarkeerde data-objecten |
| Gemaal | Drainagestelsel (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Groeiplaats | Weginrichtingsobject (is verbonden met) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Grondwatersysteem | Drainagestelsel (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Historisch Persoon | Museumobject (heeft verbinding) · Erfgoed Object (speelt rol in) · Tentoonstelling (is gewijd aan) | meer dan twee BO-buren |
| Holle leiding | Functionele zonering (heeft deel) → Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Hoofdrekening | Kostenplaats (heeft) · Mutatie (van) · Activa (heeft) · Mutatie (naar) · Inkooporder (wordt geschreven op) · Werkorder (heeft) | meer dan twee BO-buren |
| Hoofdstuk | Doelstelling (heeft) → Product, Archiefstuk, Werkorder, Activa, Inkooporder, Heffing, Begroting, Mutatie, Kostenplaats, Archief, Factuur | lang pad via meer ongemarkeerde data-objecten |
| Idealisatie | Juridische Regel (heeft idealisatie) → Norm, Toepasbare Regel, Gebiedsaanwijzing, Document, Zaak, Activiteit, Verzoek, Omgevingsdocument | lang pad via meer ongemarkeerde data-objecten |
| Infiltratiereservoir | Drainagestelsel (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| InformatieEnAdvies | Schuldhulptraject (bevat) → Schuldregeling, Contactpersoon | lang pad via meer ongemarkeerde data-objecten |
| Inkooppakket | Inkooporder (heeft) → Aanbesteding Inhuur, Aanbesteding | lang pad via meer ongemarkeerde data-objecten |
| Intake | Schuldhulptraject (bevat) → Schuldregeling, Contactpersoon | lang pad via meer ongemarkeerde data-objecten |
| Interventieverzoek | Interventie (initieert) → Vordering, Aflossing, Aflossingsplan | lang pad via meer ongemarkeerde data-objecten |
| Kaartlezer | Installatie (is verbonden met) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Kanaal | Samenwerkomgeving (heeft kanalen) → Medewerker | lang pad via meer ongemarkeerde data-objecten |
| Kandidaat | Gunning (betreft) · Leverancier (biedt aan) · NatuurlijkPersoon (betreft) · Aanbesteding Inhuur (ingediend voor) | meer dan twee BO-buren |
| Klantbeoordeling | OrganisatorischeEenheid (heeft) · Zaak (heeft) · ProductOfDienst (heeft) | meer dan twee BO-buren |
| Klimplant | Straatmeubilair (is verbonden met) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Kunstwerkdeel | Bouwwerk (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair | lang pad via meer ongemarkeerde data-objecten |
| Leefsituatie | WSNP-traject (heeft) · Ondernemer (is) · Client (heeft financiele situatie) | meer dan twee BO-buren |
| Leverancier | Toewijzing (levert voorziening) · Contract (heeft) · Verzoek om Toewijzing (leverancier) · Levering (leverde prestatie) · Declaratie (Ingediend door) | meer dan twee BO-buren |
| Leveringsopdracht | Dienst (in kader van) → Besluit, Vordering, Beschikking, Aanvraag, Kostenplaats | lang pad via meer ongemarkeerde data-objecten |
| Locatie | Verzoek (betreft) · Activiteit (is verbonden met) · Toepasbare Regel (betreft) · Juridische Regel (werkingsgebied) · Gebiedsaanwijzing (verwijst naar) | meer dan twee BO-buren |
| Logboek | Melding (bevat) → IMGeo-object | lang pad via meer ongemarkeerde data-objecten |
| Magazijnplaatsing | Artefact (vindbaar op) → Document, Archeologiebesluit, Vindplaats, Vondst | lang pad via meer ongemarkeerde data-objecten |
| Mechanische afsluiter | Kunstwerk (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Meetinrichting | Sensor (heeft deel) → Functionele zonering, Bord, Leiding, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Melding | Fractie (betreft) → Route, Container | lang pad via meer ongemarkeerde data-objecten |
| Nazorg | Schuldhulptraject (bevat) → Schuldregeling, Contactpersoon | lang pad via meer ongemarkeerde data-objecten |
| Normwaarde | Norm (bevat) → Toepasbare Regel, Gebiedsaanwijzing, Document, Zaak, Activiteit, Verzoek, Juridische Regel, Omgevingsdocument | lang pad via meer ongemarkeerde data-objecten |
| Nummeraanduiding | Briefadres (–) · Vestiging (heeft als locatie-adres) · Huishouden (heeft als adres) | meer dan twee BO-buren |
| Object | MaatschappelijkeActiviteit (is) · NietNatuurlijkPersoon (is) · Huishouden (is) · Ligplaats (is) · Zaak (betreft) · Buurt (is) · Standplaats (is) · KadastraalPerceel (is) · Vaartuig (is) · Ingezetene (Is) · KadastraleOnroerendeZaak (is) · Voertuig (is) · OpenbareRuimte (is) · Besluit (is) · Pand (is) · NatuurlijkPersoon (is) · VTH-Melding (betreft) | meer dan twee BO-buren |
| Onderdeel beschikking | Beschikking (bevat) → Dienst, Besluit, Vordering, Aanvraag, Kostenplaats | lang pad via meer ongemarkeerde data-objecten |
| Onderwerp | Dienst (heeft) → Zaaktype | lang pad via meer ongemarkeerde data-objecten |
| Onderzoek | Standplaats (objectidentificatie) · Pand (objectidentificatie) · Nummeraanduiding (objectidentificatie) · Ligplaats (objectidentificatie) · OpenbareRuimte (objectidentificatie) · Verblijfsobject (objectidentificatie) · Woonplaats (objectidentificatie) | meer dan twee BO-buren |
| OntbindingHuwelijk/geregistreerdPartnerschap | Woonplaats (is ontbonden in) → Pand, KadastraalPerceel, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Verblijfsobject, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Ligplaats, Schuldhulptraject, Standplaats, AdresseerbaarObject, Areaal, KadastraleOnroerendeZaak, NatuurlijkPersoon, Besluit, Vestiging, OpenbareRuimte, Ingezetene, Vaartuig, VTH-Melding, Huishouden | lang pad via meer ongemarkeerde data-objecten |
| OpenbareRuimte | Beschermde Status (betreft) → Pand, KadastraalPerceel, Woonplaats, Vastgoedobject, Briefadres, Nummeraanduiding, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Verblijfsobject, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Ligplaats, Schuldhulptraject, Standplaats, AdresseerbaarObject, Areaal, KadastraleOnroerendeZaak, NatuurlijkPersoon, Besluit, Vestiging, OpenbareRuimte, Ingezetene, Vaartuig, VTH-Melding, Huishouden | lang pad via meer ongemarkeerde data-objecten |
| Ophaalmoment | Container (gelost) → Route, Fractie | lang pad via meer ongemarkeerde data-objecten |
| OverlijdenIngeschrevenNatuurlijkPersoon | Woonplaats (heeft plaatsegevonden in) → Pand, KadastraalPerceel, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Verblijfsobject, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Ligplaats, Schuldhulptraject, Standplaats, AdresseerbaarObject, Areaal, KadastraleOnroerendeZaak, NatuurlijkPersoon, Besluit, Vestiging, OpenbareRuimte, Ingezetene, Vaartuig, VTH-Melding, Huishouden | lang pad via meer ongemarkeerde data-objecten |
| Paal | Straatmeubilair (is verbonden met) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Periode | Begroting (valt binnen) · Archief (stamt uit) · Archiefstuk (stamt uit) | meer dan twee BO-buren |
| Permanent water | Oppervlaktewater (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Kunstwerk, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Persleidingstelsel | Installatie (heeft deel) → Functionele zonering, Bord, Leiding, Sensor, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Postadres | Woonplaats (heeft als correspondentieadres postadres in) → Pand, KadastraalPerceel, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Verblijfsobject, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Ligplaats, Schuldhulptraject, Standplaats, AdresseerbaarObject, Areaal, KadastraleOnroerendeZaak, NatuurlijkPersoon, Besluit, Vestiging, OpenbareRuimte, Ingezetene, Vaartuig, VTH-Melding, Huishouden | lang pad via meer ongemarkeerde data-objecten |
| Prijs | Balieverkoop (tegen prijs) → Leverancier | lang pad via meer ongemarkeerde data-objecten |
| Proces-verbaal-MOOR-melding | MOOR-melding (betreft) · Document (heeft) · Medewerker (verleent) | meer dan twee BO-buren |
| Producttype | VTHzaak (Heeft) · Zaak (heeft product) · Zaaktype (heeft) | meer dan twee BO-buren |
| Project | Document (vastlegging) · Archeologiebesluit (heeft) · Vindplaats (hoort bij) | meer dan twee BO-buren |
| Projectlocatie | Verzoek (betreft) → Norm, Toepasbare Regel, Gebiedsaanwijzing, Document, Zaak, Activiteit, Juridische Regel, Omgevingsdocument | lang pad via meer ongemarkeerde data-objecten |
| Rapportagemoment | Document (heeft) · Subsidie (heeft) · Rechtspersoon (projectleider) | meer dan twee BO-buren |
| Recht | Besluit (is grondslag voor) → Dienst, Vordering, Beschikking, Aanvraag, Kostenplaats | lang pad via meer ongemarkeerde data-objecten |
| Regel voor Iedereen | Omgevingsnorm (beschrijft norm) · Gebiedsaanwijzing (beschrijft gebiedsaanwijzing) · Activiteit (beschrijft activiteit) | meer dan twee BO-buren |
| Regelinrichting | Sensor (heeft deel) → Functionele zonering, Bord, Leiding, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Relatie | Client (heeft relatie) · Huishouden (maakt onderdeel van) · SociaalTeamDossier (heeft betrokkenen) | meer dan twee BO-buren |
| Rijbaan | Functionele zonering (heeft deel) → Verhardingsobject | lang pad via meer ongemarkeerde data-objecten |
| Rioleringsgebied | Rioolstelsel (is onderdeel van) → Functionele zonering, Bord, Leiding, Sensor, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Rioolput | Sensor (is onderdeel van) → Functionele zonering, Bord, Leiding, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Rit | Route (volgens) → Container, Fractie | lang pad via meer ongemarkeerde data-objecten |
| Rol | Werknemer (heeft) → Formatieplaats, Aanstellingscontract, Functie | lang pad via meer ongemarkeerde data-objecten |
| Rondleiding | Tentoonstelling (voor) → Reservering, Programma | lang pad via meer ongemarkeerde data-objecten |
| SluitingOfAangaanHuwelijkOfGeregistreerdPartnerschap | Woonplaats (is gesloten/aangegaan in) → Pand, KadastraalPerceel, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Verblijfsobject, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Ligplaats, Schuldhulptraject, Standplaats, AdresseerbaarObject, Areaal, KadastraleOnroerendeZaak, NatuurlijkPersoon, Besluit, Vestiging, OpenbareRuimte, Ingezetene, Vaartuig, VTH-Melding, Huishouden | lang pad via meer ongemarkeerde data-objecten |
| Sollicitant | Sollicitatie (solliciteert op functie) → Werknemer | lang pad via meer ongemarkeerde data-objecten |
| Specificatie | Verzoek (bevat) → Norm, Toepasbare Regel, Gebiedsaanwijzing, Document, Zaak, Activiteit, Juridische Regel, Omgevingsdocument | lang pad via meer ongemarkeerde data-objecten |
| StartformulierAanbesteden | Zaak (betreft) · Medewerker (dient in) · Aanbesteding (mondt uit) | meer dan twee BO-buren |
| Status | Zaak (heeft) → Zaaktype | lang pad via meer ongemarkeerde data-objecten |
| Statustype | Zaaktype (heeft) → Zaak | lang pad via meer ongemarkeerde data-objecten |
| Stelsel | Sensor (heeft deel) → Functionele zonering, Bord, Leiding, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Storting | Pas (uitgevoerde storting) · Fractie (fractie) · Milieustraat (bij) | meer dan twee BO-buren |
| Strook | Functionele zonering (heeft deel) → Verhardingsobject | lang pad via meer ongemarkeerde data-objecten |
| SubProducttype | VTHzaak (Heeft) → Zaak, Zaaktype, Bedrijfsproces | lang pad via meer ongemarkeerde data-objecten |
| Subrekening | Kostenplaats (heeft) → Product, Doelstelling, Archiefstuk, Werkorder, Activa, Inkooporder, Heffing, Begroting, Mutatie, Archief, Factuur | lang pad via meer ongemarkeerde data-objecten |
| Team | Samenwerkomgeving (heeft samenwerkomgevingen) → Medewerker | lang pad via meer ongemarkeerde data-objecten |
| Teamlid | Medewerker (is medewerker) → Samenwerkomgeving | lang pad via meer ongemarkeerde data-objecten |
| Terugvorderingsverzoek | Dienst (Terugvorderingsverzoek betreft Dienst) · Vordering (leidt tot) · Client (betreft) | meer dan twee BO-buren |
| Thema | Juridische Regel (heeft thema) → Norm, Toepasbare Regel, Gebiedsaanwijzing, Document, Zaak, Activiteit, Verzoek, Omgevingsdocument | lang pad via meer ongemarkeerde data-objecten |
| VLogInfo | Sensor (gegenereerd door) → Functionele zonering, Bord, Leiding, Rioolstelsel, Drainagestelsel, Kunstwerk, Oppervlaktewater, Weginrichtingsobject, Installatie, Groenobject, Straatmeubilair, Bouwwerk | lang pad via meer ongemarkeerde data-objecten |
| Vastgoedcontractregel | Verhuurbaar Eenheid (betreft) · Vastgoedobject (heeft) · Vastgoed Contract (heeft) | meer dan twee BO-buren |
| VerblijfadresIngeschrevenNatuurlijkPersoon | Ligplaats (verblijft op) · AdresseerbaarObject (is ingeschreven op) · Standplaats (verblijft op) · Woonplaats (verblijft op) · Verblijfsobject (verblijft in) | meer dan twee BO-buren |
| Verblijfsobject | Binnenlocatie (is gevestigd in) → Pand, KadastraalPerceel, Woonplaats, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Verblijfsobject, Asielstatushouder, Zaak, Voertuig, Huishouden, Ligplaats, Schuldhulptraject, Standplaats, AdresseerbaarObject, Areaal, KadastraleOnroerendeZaak, NatuurlijkPersoon, Besluit, Vestiging, OpenbareRuimte, Ingezetene, Vaartuig, VTH-Melding, Huishouden | lang pad via meer ongemarkeerde data-objecten |
| Verplichting Wmo Jeugd | AOM_AanvraagWmoJeugd (–) · Client (heeft) · Beschikte Voorziening (–) | meer dan twee BO-buren |
| VestigingVanZaakbehandelendeOrganisatie | OrganisatorischeEenheid (is gehuisvest in) · Aanstellingscontract (is op vestiging) · Klantcontact (locatie) · Balieafspraak (locatie) | meer dan twee BO-buren |
| Vorderingscomponent | Vordering (Vordering bevat Vorderingscomponent) → Dienst, Client | lang pad via meer ongemarkeerde data-objecten |
| Vulling | Vondst (heeft) → Artefact, Document, Archeologiebesluit, Vindplaats | lang pad via meer ongemarkeerde data-objecten |
| Waterbeheergebied | Leiding (bevat) · Rioolstelsel (heeft deel) · Kunstwerk (bevat) · Kunstwerk (heeft deel) · Bouwwerk (bevat) | meer dan twee BO-buren |
| Weg | Functionele zonering (heeft deel) → Verhardingsobject | lang pad via meer ongemarkeerde data-objecten |
| Wegvak | Verhardingsobject (is onderdeel van) → Functionele zonering | lang pad via meer ongemarkeerde data-objecten |
| Wijk | Binnenlocatie (bedient) · Areaal (valt binnen) · Woonplaats (ligt in) | meer dan twee BO-buren |
| Zakelijk Recht | Huurder (heeft huurrecht) · Kostenplaats (heeft) · Pachter (pacht) · Eigenaar (heeft eigenaar) · Vastgoedobject (betreft) | meer dan twee BO-buren |
