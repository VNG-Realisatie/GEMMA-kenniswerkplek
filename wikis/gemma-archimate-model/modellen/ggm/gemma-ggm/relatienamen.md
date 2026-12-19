---
id: gemma-ggm-relatienamen
type: lijst
titel: Vervangende BO-relaties
---

# Vervangende BO-relaties

<!-- Gegenereerd door tools/gemma_ggm.py uit relatienamen.yaml. Wijzig het register, niet deze pagina. -->

Een GGM-relatie tussen twee bedrijfsobjecten gaat ongewijzigd mee (292 relaties). Staat er een ongemarkeerd data-object tussen twee bedrijfsobjecten, dan wordt één van de twee relaties de vervanger; niets of meer dan één vervanger wordt gemeld.

## Te kiezen

| Data-object | Bedrijfsobjecten | Keuze of reden |
|---|---|---|
| AanvraagOfMelding | Leerling (betreft) · School (betreft) | open |
| Activiteit Omgevingswet | Heffinggrondslag (heeft) · VTHzaak (Heeft) | open |
| Archief | Archiefstuk (is onderdeel van) · Rechthebbende (heeft) | open |
| Bankrekening | Aflossing (Aflossing is gedaan vanuit Bankrekening) · Client (bezit) | open |
| Belijning | Binnenlocatie (heeft) · Veld (heeft) | open |
| Buurt | Pand (zonder verblijfsobject ligt in) · OpenbareRuimte (ligt in) | open |
| Contact | NatuurlijkPersoon (met) · Vestiging (bij) | open |
| Factuurregel | Heffing (in rekening gebracht op) · Factuur (heeft) | open |
| Gebruik | Factuur (leidt tot) · Sportlocatie (betreft) | open |
| Gemeente | Schuldhulptraject (onder verantwoordelijkheid van) · Asielstatushouder (is gekoppeld aan ) | open |
| Gezagsverhouding | IngeschrevenPersoon (gezaghebbende) · IngeschrevenPersoon (betreft) · NietNatuurlijkPersoon (gezaghebbende) | open |
| Inburgeraar | InburgeringsAanbod (voor) · Inburgeringsplicht (heeft een) | open |
| KadastraleMutatie | ZakelijkRecht (heeft betrekking op) · Rechtspersoon (betrokkenen) | open |
| Klacht Leerlingenvervoer | Leerling (betreft) · Vervoerder (betreft) | open |
| Kwalificatie | Leverancier (heeft) · Aanbesteding (betreft) | open |
| Leveringscomponent | Vordering (Leveringscomponent levert Vordering) · Kostenplaats (heeft) | open |
| LocatieaanduidingWozObject | Nummeraanduiding (verwijst naar) · WOZ-object (heeft) | open |
| Nummeraanduiding | Briefadres (–) · Vestiging (heeft als locatie-adres) | open |
| Objectrelatie | Vastgoedobject (heeft) · Rechtspersoon (heeft) | open |
| Offerteaanvraag | Aanbesteding (betreft) · Leverancier (gericht aan) | open |
| Omgevingswaarderegel | Omgevingsnorm (beschrijft) · Omgevingswaarde (beschrijft) | open |
| Onderwijsloopbaan | Leerling (heeft) · School (kent) | open |
| Pand | Vastgoedobject (betreft) · Beschermde Status (betreft) | open |
| Periode | Begroting (valt binnen) · Archiefstuk (stamt uit) | open |
| Prijsregel | Fractie (betreft) · Prijsafspraak (heeft) | betreft |
| Proces-verbaal-MOOR-melding | Document (heeft) · Medewerker (verleent) | open |
| Profiel | Client (heeft) · Vermogenscomponent (bevat) | open |
| Rooster | Sportlocatie (beschrijft gebruik van) · OrganisatorischeEenheid (wordt onderhouden door) | open |
| Schuldhulporganisatie | Contactpersoon (heeft) · Schuldhulptraject (voert traject uit) | open |
| Subsidieprogramma | OrganisatorischeEenheid (verantwoordelijk voor) · Subsidie (gaat over) | open |
| Tarief | Contract (bevat) · Voorziening (heeft) | open |
| Terugvorderingsverzoek | Vordering (leidt tot) · Client (betreft) | open |
| WOZ-Belang | WOZ-object (heeft) · Rechtspersoon (heeft) | open |
| Wijk | Binnenlocatie (bedient) · Woonplaats (ligt in) | open |

## Gemeld

| Data-object | Bedrijfsobjecten | Keuze of reden |
|---|---|---|
| Aanbesteding Inhuur | Gunning (mondt uit) · Medewerker (eigenaar) · Document (–) | meer dan twee BO-buren |
| Aankondiging | Aanbesteding (mondt uit) → Medewerker, Zaak | lang pad via meer ongemarkeerde data-objecten |
| Aanmelding | Schuldhulptraject (bevat) → Schuldregeling, Contactpersoon | lang pad via meer ongemarkeerde data-objecten |
| Aanstellingscontract | Werknemer (heeft aanstellingscontract) · Functie (conform functie) · Formatieplaats (toegewezen aan) | meer dan twee BO-buren |
| Aanvraag | Client (doet aanvraag) → Vordering, Kostenplaats | lang pad via meer ongemarkeerde data-objecten |
| Aanvraag Inkooporder | Document (–) · Zaak (afhandeling) · Leverancier (betreft) · OrganisatorischeEenheid (afgehandeld door) · Medewerker (vraagt aan) · Contract (betreft) · Inkooporder (mondt uit in ) · Medewerker (ingediend bij) | meer dan twee BO-buren |
| Aanvraag verlenging Inburgeringstermijn | Inburgeringstermijn (beoordeling Aanvraag) → InburgeringsAanbod, Inburgeringsplicht | lang pad via meer ongemarkeerde data-objecten |
| Aanvraagdata | AanvraagOfMelding (heeft data) → Medewerker, Heffinggrondslag, Zaak, VTHzaak, OrganisatorischeEenheid, Bedrijfsproces | lang pad via meer ongemarkeerde data-objecten |
| Adresaanduiding | Nummeraanduiding (verwijst naar) → Pand, Wijk, Medewerker, KadastraalPerceel, Woonplaats, Vergadering, Vastgoedobject, Briefadres, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| AdresseerbaarObject | WOZ-deelobject (bestaat uit) · Nummeraanduiding (Heeft als hoofdadres) · Vestiging (heeft nevenlocatie in of op) · Nummeraanduiding (Heeft als Nevenadres) · Vestiging (heeft hoofdlocatie in of op) | meer dan twee BO-buren |
| Aflossingsafspraak | Aflossing (Aflossingsafspraak bevat Aflossing) · Vordering (Aflossingsafspraak betreft Vordering) · Aflossingsplan (bevat) | meer dan twee BO-buren |
| Agendapunt | Stemming (hoort bij) · Vergadering (heeft) · Raadsstuk (behandelt) | meer dan twee BO-buren |
| Artefact | Vondst (bevat) → Document | lang pad via meer ongemarkeerde data-objecten |
| Bankafschriftregel | Betaling (komt voor op) → Product, Doelstelling, Archiefstuk, Werkorder, Activa, Rechthebbende, Applicatie, Inkooporder, Heffing, Begroting, Kostenplaats, Factuur | lang pad via meer ongemarkeerde data-objecten |
| Bankrekening | Betaling (van) · Betaling (naar) → Product, Doelstelling, Archiefstuk, Werkorder, Activa, Rechthebbende, Applicatie, Inkooporder, Heffing, Begroting, Kostenplaats, Factuur | lang pad via meer ongemarkeerde data-objecten |
| Batch | Applicatie (heeft herkomst) → Product, Doelstelling, Archiefstuk, Werkorder, Activa, Rechthebbende, Inkooporder, Heffing, Begroting, Kostenplaats, Factuur, Betaling | lang pad via meer ongemarkeerde data-objecten |
| Bedrijfsprocestype | Bedrijfsproces (is van) → Medewerker, Heffinggrondslag, Zaak, VTHzaak, AanvraagOfMelding, OrganisatorischeEenheid | lang pad via meer ongemarkeerde data-objecten |
| Begrotingregel | Doelstelling (betreft) · Product (betreft) · Kostenplaats (betreft) · Begroting (heeft) | meer dan twee BO-buren |
| Beschikte Voorziening | Voorziening (is voorziening) · Beschikking (heeft voorzieningen) · Toewijzing (Toegewezen Product) · PGB-Toekenning (betreft) | meer dan twee BO-buren |
| Beslissing | Leerling (betreft) · Leerplichtambtenaar (behandelaar) · School (betreft) | meer dan twee BO-buren |
| Betrokkene | Zaak (oefent uit) · NatuurlijkPersoon (is) · Klantcontact (heeft klantcontacten) · OrganisatorischeEenheid (is) · NietNatuurlijkPersoon (is) · Medewerker (is) | meer dan twee BO-buren |
| Bouwdeelelement | Werkbon (betreft) → Vastgoedobject, MJOP | lang pad via meer ongemarkeerde data-objecten |
| Bruikleen | Museumobject (betreft) → Pand, Wijk, Medewerker, KadastraalPerceel, Woonplaats, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| CPV-code | Aanbesteding (valt onder) → Medewerker, Gunning, Document, NatuurlijkPersoon, Inkooporder, Kostenplaats, Leverancier | lang pad via meer ongemarkeerde data-objecten |
| Categorie | Leverancier (gekwalificeerd) → Medewerker, Gunning, Aanbesteding, Document, NatuurlijkPersoon, Inkooporder, Kostenplaats | lang pad via meer ongemarkeerde data-objecten |
| Containertype | Container (soort) → Fractie | lang pad via meer ongemarkeerde data-objecten |
| Debiteur | Vordering (Debiteur heeft Vordering) · Aflossingsplan (heeft) · Client (verwijst) | meer dan twee BO-buren |
| Declaratieregel | Toewijzing (is op basis van) · Client (betreft) · Beschikking (is voor) · Declaratie (valt binnen) | meer dan twee BO-buren |
| Deelproces | Bedrijfsproces (is deel van) → Medewerker, Heffinggrondslag, Zaak, VTHzaak, AanvraagOfMelding, OrganisatorischeEenheid | lang pad via meer ongemarkeerde data-objecten |
| Dienst | Client (neemt dienst af) → Vordering, Kostenplaats | lang pad via meer ongemarkeerde data-objecten |
| Examenonderdeel | Examen (–) · Vrijstelling (vrijstelling voor) · Ontheffing (ontheffing voor) | meer dan twee BO-buren |
| FormulierInhuur | Document (–) · Kostenplaats (heeft) · Medewerker (aanvrager) | meer dan twee BO-buren |
| FormulierVerlengingInhuur | Medewerker (aanvrager) · Inkooporder (betreft) · Document (–) · Leverancier (ingehuurd via) · Medewerker (betreft) | meer dan twee BO-buren |
| Formuliersoort | AanvraagOfMelding (aanvraag met ) → Medewerker, Heffinggrondslag, Zaak, VTHzaak, OrganisatorischeEenheid, Bedrijfsproces | lang pad via meer ongemarkeerde data-objecten |
| Foto | Beschermde Status (monument fotos) → Pand, Wijk, Medewerker, KadastraalPerceel, Woonplaats, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| GeboorteIngeschrevenNatuurlijkPersoon | Woonplaats (heeft plaatsgevonden in) → Pand, Wijk, Medewerker, KadastraalPerceel, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Gemachtigde | Initiatiefnemer (is gemachtigd door) → Toepasbare Regel, Medewerker, Gebiedsaanwijzing, Document, Zaak, Activiteit, Juridische Regel, Bevoegd Gezag | lang pad via meer ongemarkeerde data-objecten |
| Historisch Persoon | Museumobject (heeft verbinding) → Pand, Wijk, Medewerker, KadastraalPerceel, Woonplaats, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Hoofdrekening | Kostenplaats (heeft) · Activa (heeft) · Inkooporder (wordt geschreven op) · Werkorder (heeft) | meer dan twee BO-buren |
| Hoofdstuk | Doelstelling (heeft) → Product, Archiefstuk, Werkorder, Activa, Rechthebbende, Applicatie, Inkooporder, Heffing, Begroting, Kostenplaats, Factuur, Betaling | lang pad via meer ongemarkeerde data-objecten |
| Huishouden | Client (maakt onderdeel uit van) · NatuurlijkPersoon (maakt onderdeel uit van) · Nummeraanduiding (heeft als adres) | meer dan twee BO-buren |
| Idealisatie | Juridische Regel (heeft idealisatie) → Toepasbare Regel, Medewerker, Gebiedsaanwijzing, Document, Zaak, Activiteit, Initiatiefnemer, Bevoegd Gezag | lang pad via meer ongemarkeerde data-objecten |
| Indeling | Archiefstuk (valt binnen) → Product, Doelstelling, Werkorder, Activa, Rechthebbende, Applicatie, Inkooporder, Heffing, Begroting, Kostenplaats, Factuur, Betaling | lang pad via meer ongemarkeerde data-objecten |
| InformatieEnAdvies | Schuldhulptraject (bevat) → Schuldregeling, Contactpersoon | lang pad via meer ongemarkeerde data-objecten |
| Informering | NatuurlijkPersoon (informering) → Zorgmelding | lang pad via meer ongemarkeerde data-objecten |
| Inkooppakket | Inkooporder (heeft) → Medewerker, Gunning, Aanbesteding, Document, NatuurlijkPersoon, Kostenplaats, Leverancier | lang pad via meer ongemarkeerde data-objecten |
| Intake | Schuldhulptraject (bevat) → Schuldregeling, Contactpersoon | lang pad via meer ongemarkeerde data-objecten |
| Interventieverzoek | Interventie (initieert) → Vordering, Aflossing, Aflossingsplan | lang pad via meer ongemarkeerde data-objecten |
| Invorderingsbasis | Aflossingsplan (is gebaseerd op) → Vordering, Client | lang pad via meer ongemarkeerde data-objecten |
| Inzet | Functie (inzet voor functie) → Balieafspraak, Formatieplaats, OrganisatorischeEenheid, Klantcontact, Werknemer | lang pad via meer ongemarkeerde data-objecten |
| KadastraleOnroerendeZaak | Vastgoedobject (betreft) · ZakelijkRecht (rust op) · Zekerheidsrecht (rust op) · Beschermde Status (betreft) · WOZ-object (bevat) | meer dan twee BO-buren |
| Kandidaat | Gunning (betreft) · Leverancier (biedt aan) · NatuurlijkPersoon (betreft) | meer dan twee BO-buren |
| Klantbeoordeling | OrganisatorischeEenheid (heeft) · Zaak (heeft) · ProductOfDienst (heeft) | meer dan twee BO-buren |
| Leefsituatie | WSNP-traject (heeft) · Ondernemer (is) · Client (heeft financiele situatie) | meer dan twee BO-buren |
| Leverancier | Toewijzing (levert voorziening) · Contract (heeft) · Levering (leverde prestatie) · Declaratie (Ingediend door) | meer dan twee BO-buren |
| Locatie | Activiteit (is verbonden met) · Toepasbare Regel (betreft) · Juridische Regel (werkingsgebied) · Gebiedsaanwijzing (verwijst naar) | meer dan twee BO-buren |
| Locatie | Container (heeft) → Fractie | lang pad via meer ongemarkeerde data-objecten |
| Melding | Fractie (betreft) → Container | lang pad via meer ongemarkeerde data-objecten |
| Melding | Medewerker (melder) · NatuurlijkPersoon (melder) · Leverancier (uitvoerder) · Medewerker (uitvoerder) | meer dan twee BO-buren |
| Mutatie | Kostenplaats (heeft betrekking op) → Product, Doelstelling, Archiefstuk, Werkorder, Activa, Rechthebbende, Applicatie, Inkooporder, Heffing, Begroting, Factuur, Betaling | lang pad via meer ongemarkeerde data-objecten |
| Nazorg | Schuldhulptraject (bevat) → Schuldregeling, Contactpersoon | lang pad via meer ongemarkeerde data-objecten |
| Object | MaatschappelijkeActiviteit (is) · NietNatuurlijkPersoon (is) · Huishouden (is) · Zaak (betreft) · Buurt (is) · KadastraalPerceel (is) · Vaartuig (is) · Ingezetene (Is) · Voertuig (is) · OpenbareRuimte (is) · Besluit (is) · Pand (is) · NatuurlijkPersoon (is) | meer dan twee BO-buren |
| Omgevingsvergunning | Plan (betrekking op) → Medewerker, Document | lang pad via meer ongemarkeerde data-objecten |
| Onderzoek | Pand (objectidentificatie) · Nummeraanduiding (objectidentificatie) · OpenbareRuimte (objectidentificatie) · Woonplaats (objectidentificatie) | meer dan twee BO-buren |
| OntbindingHuwelijk/geregistreerdPartnerschap | Woonplaats (is ontbonden in) → Pand, Wijk, Medewerker, KadastraalPerceel, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| OpenbareRuimte | Beschermde Status (betreft) → Pand, Wijk, Medewerker, KadastraalPerceel, Woonplaats, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Ophaalmoment | Container (gelost) → Fractie | lang pad via meer ongemarkeerde data-objecten |
| OrganisatorischeEenheidHR | Formatieplaats (onderdeel van) → Balieafspraak, OrganisatorischeEenheid, Klantcontact, Werknemer, Functie | lang pad via meer ongemarkeerde data-objecten |
| OverlijdenIngeschrevenNatuurlijkPersoon | Woonplaats (heeft plaatsegevonden in) → Pand, Wijk, Medewerker, KadastraalPerceel, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Pas | Milieustraat (geldig voor) → Fractie | lang pad via meer ongemarkeerde data-objecten |
| Postadres | Woonplaats (heeft als correspondentieadres postadres in) → Pand, Wijk, Medewerker, KadastraalPerceel, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Productie-eenheid | Leverancier (betreft) → Pand, Wijk, Medewerker, KadastraalPerceel, Woonplaats, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Programma | Kostenplaats (heeft) → Pand, Wijk, Medewerker, KadastraalPerceel, Woonplaats, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Project | Zaak (betreft) → Toepasbare Regel, Medewerker, Gebiedsaanwijzing, Document, Activiteit, Juridische Regel, Initiatiefnemer, Bevoegd Gezag | lang pad via meer ongemarkeerde data-objecten |
| Project | Document (vastlegging) → Vondst | lang pad via meer ongemarkeerde data-objecten |
| Projectactiviteit | Document (heeft betrekking op) → Toepasbare Regel, Medewerker, Gebiedsaanwijzing, Zaak, Activiteit, Juridische Regel, Initiatiefnemer, Bevoegd Gezag | lang pad via meer ongemarkeerde data-objecten |
| Rapportagemoment | Document (heeft) · Subsidie (heeft) · Rechtspersoon (projectleider) | meer dan twee BO-buren |
| Regel voor Iedereen | Omgevingsnorm (beschrijft norm) · Gebiedsaanwijzing (beschrijft gebiedsaanwijzing) · Activiteit (beschrijft activiteit) | meer dan twee BO-buren |
| Regeltekst | Juridische Regel (is opgenomen in) → Toepasbare Regel, Medewerker, Gebiedsaanwijzing, Document, Zaak, Activiteit, Initiatiefnemer, Bevoegd Gezag | lang pad via meer ongemarkeerde data-objecten |
| Rol | Werknemer (heeft) → Balieafspraak, Formatieplaats, OrganisatorischeEenheid, Klantcontact, Functie | lang pad via meer ongemarkeerde data-objecten |
| Route | Fractie (ophalen) → Container | lang pad via meer ongemarkeerde data-objecten |
| Schouwronde | Medewerker (voert uit) → Pand, Wijk, KadastraalPerceel, Woonplaats, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| SluitingOfAangaanHuwelijkOfGeregistreerdPartnerschap | Woonplaats (is gesloten/aangegaan in) → Pand, Wijk, Medewerker, KadastraalPerceel, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Sollicitant | Sollicitatie (solliciteert op functie) → Werknemer | lang pad via meer ongemarkeerde data-objecten |
| StartformulierAanbesteden | Zaak (betreft) · Medewerker (dient in) · Aanbesteding (mondt uit) | meer dan twee BO-buren |
| Status | Zaak (heeft) → Medewerker, Heffinggrondslag, VTHzaak, AanvraagOfMelding, OrganisatorischeEenheid, Bedrijfsproces | lang pad via meer ongemarkeerde data-objecten |
| SubProducttype | VTHzaak (Heeft) → Medewerker, Heffinggrondslag, Zaak, AanvraagOfMelding, OrganisatorischeEenheid, Bedrijfsproces | lang pad via meer ongemarkeerde data-objecten |
| Subrekening | Kostenplaats (heeft) → Product, Doelstelling, Archiefstuk, Werkorder, Activa, Rechthebbende, Applicatie, Inkooporder, Heffing, Begroting, Factuur, Betaling | lang pad via meer ongemarkeerde data-objecten |
| Tentoonstelling | Museumobject (onderdeel) → Pand, Wijk, Medewerker, KadastraalPerceel, Woonplaats, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Thema | Juridische Regel (heeft thema) → Toepasbare Regel, Medewerker, Gebiedsaanwijzing, Document, Zaak, Activiteit, Initiatiefnemer, Bevoegd Gezag | lang pad via meer ongemarkeerde data-objecten |
| Uitnodiging | Leverancier (gericht aan) → Medewerker, Gunning, Aanbesteding, Document, NatuurlijkPersoon, Inkooporder, Kostenplaats | lang pad via meer ongemarkeerde data-objecten |
| Uitvoerende instantie | Medewerker (werkt bij) → Toepasbare Regel, Gebiedsaanwijzing, Document, Zaak, Activiteit, Juridische Regel, Initiatiefnemer, Bevoegd Gezag | lang pad via meer ongemarkeerde data-objecten |
| VTH-Melding | BOA (verbalisant) → Pand, Wijk, Medewerker, KadastraalPerceel, Woonplaats, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Vastgoedcontractregel | Verhuurbaar Eenheid (betreft) · Vastgoedobject (heeft) · Vastgoed Contract (heeft) | meer dan twee BO-buren |
| VerblijfadresIngeschrevenNatuurlijkPersoon | Woonplaats (verblijft op) → Pand, Wijk, Medewerker, KadastraalPerceel, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Verblijfsobject | Pand (Maakt deel uit van) · Binnenlocatie (is gevestigd in) · Vastgoedobject (heeft) | meer dan twee BO-buren |
| Verblijfsobject | Binnenlocatie (is gevestigd in) → Pand, Wijk, Medewerker, KadastraalPerceel, Woonplaats, Vergadering, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Verplichting Wmo Jeugd | Client (heeft) → Toewijzing, Declaratie, Beschikking, PGB-Toekenning, Contract, Voorziening, Levering | lang pad via meer ongemarkeerde data-objecten |
| Verzoek | Activiteit (betreft) · Zaak (leidt tot) · Bevoegd Gezag (verantwoordelijke) · Document (heeft bijlagen) · Initiatiefnemer (heeft als verantwoordelijke) | meer dan twee BO-buren |
| Verzoek om Toewijzing | Voorziening (betreft) · Client (betreft) · Beschikking (leidt tot) | meer dan twee BO-buren |
| VestigingVanZaakbehandelendeOrganisatie | OrganisatorischeEenheid (is gehuisvest in) · Klantcontact (locatie) · Balieafspraak (locatie) | meer dan twee BO-buren |
| Video-opname | Vergadering (betreft) → Pand, Wijk, Medewerker, KadastraalPerceel, Woonplaats, Vastgoedobject, Briefadres, Nummeraanduiding, Beschermde Status, Stemming, Zekerheidsrecht, Buurt, NietNatuurlijkPersoon, MaatschappelijkeActiviteit, Raadsstuk, Asielstatushouder, Zaak, Binnenlocatie, Voertuig, Huishouden, Schuldhulptraject, ZakelijkRecht, BOA, Rechtspersoon, NatuurlijkPersoon, SociaalTeamDossier, Besluit, Vestiging, Museumobject, OpenbareRuimte, Ingezetene, WOZ-object, Vaartuig, Kostenplaats, Client, Leverancier, WOZ-deelobject | lang pad via meer ongemarkeerde data-objecten |
| Vorderingscomponent | Vordering (Vordering bevat Vorderingscomponent) → Kostenplaats, Client | lang pad via meer ongemarkeerde data-objecten |
| Vulling | Vondst (heeft) → Document | lang pad via meer ongemarkeerde data-objecten |
| Zaaktype | Zaak (is van) · Heffinggrondslag (heeft) · OrganisatorischeEenheid (is verantwoordelijke voor) · Medewerker (is verantwoordelijke voor) | meer dan twee BO-buren |
| Zakelijk Recht | Huurder (heeft huurrecht) · Kostenplaats (heeft) · Pachter (pacht) · Eigenaar (heeft eigenaar) · Vastgoedobject (betreft) | meer dan twee BO-buren |
| Zorgelijke Situatie | Zorgmelding (naar aanleiding van) → NatuurlijkPersoon | lang pad via meer ongemarkeerde data-objecten |
