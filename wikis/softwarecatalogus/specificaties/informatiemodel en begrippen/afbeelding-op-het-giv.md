---
id: afbeelding-op-het-giv
type: specificaties
bijgewerkt: 2026-12-17
---

<!-- Gegenereerd uit werkwijze/informatiemodel/*.yaml met tools/informatiemodel.py render; niet met de hand bewerken. -->

# Afbeelding op het GIV

Per element van het [GIV-Gemeenten](giv-gemeenten.md) het element van het [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), *ontbreekt in het GIV*, of een *bewuste afwijking* met de reden. Een verschil in vorm, zoals een specialisatie in het GIV-Gemeenten en een codelijst in het GIV, is een afbeelding en geen afwijking. De opdrachtnemer gebruikt de tabel om het GIV-Gemeenten om te zetten naar het GIV ([93](giv-gemeenten.md#93-gebaseerd-op-het-informatiemodel)) (afspraak met de opdrachtnemer, 2026-12-10).

De waardenlijsten van het GIV zijn voorbeelden. Waar een element van het GIV-Gemeenten is afgebeeld op een waarde die het GIV niet definieert, zoals Systeemsoftware op voorzieningstype `infrastructuur` en Verbindingsrol op de `Grondslaglijst`, heeft de afbeelding een wijziging van het GIV tot gevolg; de opdrachtnemer neemt die op in de omzetting (besluit van de redacteur, 2026-12-12).

| Element | GIV |
|---|---|
| Aanbieder | `Leveranciersorganisatie` — *bewuste afwijking:* geen leveranciersrol (producent, leverancier, beheerder): de rol volgt uit *is eigenaar van* en uit het diensttype (besluit van de redacteur, 2026-12-03) |
| Aanbieder biedt aan voor Sector | `Organisatie behoort tot Sector` |
| Aanbieder geeft ondersteuning aan Koppeling | *ontbreekt in het GIV* |
| Aanbieder is eigenaar van Dienst | `Leveranciersorganisatie heeft Voorzieningaanbod` |
| Aanbieder is eigenaar van Softwareproduct | `Leveranciersorganisatie heeft Voorzieningaanbod` |
| Aanbieder is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Aanbieder sluit Overeenkomst | `Contract wordt afgesloten door Leveranciersorganisatie` — *bewuste afwijking:* één aanbieder per overeenkomst in plaats van een of meer: de overeenkomst is "tussen aanbieder en afnemer" |
| Aanbieder: Ondersteunende pagina: Link-URL | *ontbreekt in het GIV* |
| Aanbieder: Ondersteunende pagina: Linknaam | *ontbreekt in het GIV* |
| Aanbieder: Registratiebeheerder | *ontbreekt in het GIV* |
| Aansluiting | *ontbreekt in het GIV* |
| Aansluiting ondersteunt Standaardversie | *ontbreekt in het GIV* |
| Aansluiting: Beschrijving maatwerk | *ontbreekt in het GIV* |
| Aansluiting: Kant | *ontbreekt in het GIV* |
| Aansluiting: Maatwerk | *ontbreekt in het GIV* |
| Aansluiting: Protocol | `typeKoppeling` |
| Accountstatus | *ontbreekt in het GIV* |
| Afnemer | `Gebruikersorganisatie` |
| Afnemer behoort tot Sector | `Organisatie behoort tot Sector` |
| Afnemer registreert Gebruik | `Gebruikersorganisatie registreert Voorzieninggebruik` |
| Afnemer sluit Overeenkomst | `Contract wordt afgesloten door Gebruikersorganisatie` — *bewuste afwijking:* één afnemer per overeenkomst in plaats van een of meer: bij een raamovereenkomst registreert elke afnemer haar eigen overeenkomst ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie)) |
| Alle objecten: GEMMA type | `referentieconcepttype` |
| Alle objecten: Mutatiedatum | `mutatiedatum` — *bewuste afwijking:* bij elk object in plaats van alleen bij Voorzieninggebruik (besluit van de redacteur, 2026-12-03) |
| Applicatie | `Voorzieningstypelijst: software` |
| Applicatie beheert of raadpleegt Bedrijfsobject | *ontbreekt in het GIV* |
| Applicatie heeft externe koppeling met Buitengemeentelijke voorziening | *ontbreekt in het GIV* |
| Applicatie heeft interne koppeling met Applicatie | `Voorzieningversie heeft koppeling met Voorzieningversie` |
| Applicatie is geschikt voor Referentiecomponent | `Referentieconcept beschrijft Voorzieningversie` |
| Applicatieservice | `Referentieconcepttypelijst: applicatieservice` |
| Architectuurstatus | `Statuslijst` |
| Bedrijfsfunctie | `Referentieconcepttypelijst: bedrijfsfunctie` |
| Bedrijfsobject | `Referentieconcepttypelijst: bedrijfsobject` |
| Beheerstatus | `Statuslijst` — *bewuste afwijking:* de statussen van de GEMMA in plaats van archief, geldend, in behandeling en in ontwikkeling (besluit van de redacteur, 2026-12-03) |
| Betreft versie: Datum versiestatus | `datumInwerktreding` |
| Betreft versie: Versiestatus | `status` |
| Bevestigingsstatus | *ontbreekt in het GIV* |
| BIV-niveau | `BIV-classificatiegegevens` |
| Buitengemeentelijke voorziening | *ontbreekt in het GIV* |
| Buitengemeentelijke voorziening realiseert Standaard | *ontbreekt in het GIV* |
| Cloud dienstverleningsmodel | *ontbreekt in het GIV* |
| Community | `Organisatietype` |
| Compliancy | `Voorzieningversie ondersteunt Standaardversie` — *bewuste afwijking:* een objecttype tussen softwareproduct en standaardversie, waarover een testrapport gaat, in plaats van een relatie vanaf de voorzieningversie (besluiten van de redacteur, 2026-12-02 en 2026-12-03) |
| Compliancy betreft Standaardversie | `Voorzieningversie ondersteunt Standaardversie` |
| Dienst | `Voorzieningaanbod` |
| Dienst heeft contactpersoon Gebruikersaccount | *ontbreekt in het GIV* |
| Dienst is aangeboden voor Koppeling | `Voorzieningaanbod heeft betrekking op Voorzieningversie` |
| Dienst is aangeboden voor Softwareproduct | `Voorzieningaanbod heeft betrekking op Voorzieningversie` |
| Dienst is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Dienst maakt gebruik van Dienst | `Voorzieningaanbod omvat Voorzieningaanbod` |
| Dienst: Datum niet meer leverbaar | *ontbreekt in het GIV* |
| Dienst: Dienstnaam | `naam` |
| Dienst: Diensttype | `leveranciersorganisatierol` |
| Dienst: Leverbaarheid | *ontbreekt in het GIV* |
| Dienst: Omschrijving | `omschrijving` |
| Dienst: Registratiebeheerder | *ontbreekt in het GIV* |
| Diensttype | `Leveranciersroltypelijst` — *bewuste afwijking:* soorten dienst in plaats van de rollen producent, leverancier en beheerder: de rol van de aanbieder volgt uit het diensttype (besluit van de redacteur, 2026-12-03) |
| Document | *ontbreekt in het GIV* |
| Document gaat over Compliancy | *ontbreekt in het GIV* |
| Document gaat over Dienst | *ontbreekt in het GIV* |
| Document gaat over Gebruik | *ontbreekt in het GIV* |
| Document gaat over Organisatie | *ontbreekt in het GIV* |
| Document gaat over Softwareproduct | *ontbreekt in het GIV* |
| Document: Auteur | *ontbreekt in het GIV* |
| Document: Bestand | *ontbreekt in het GIV* |
| Document: Documentdatum | *ontbreekt in het GIV* |
| Document: Documentnaam | *ontbreekt in het GIV* |
| Document: Documenttype | *ontbreekt in het GIV* |
| Document: Gedeeld | *ontbreekt in het GIV* |
| Document: Link | *ontbreekt in het GIV* |
| Document: Toelichting | *ontbreekt in het GIV* |
| Documenttype | *ontbreekt in het GIV* |
| Doelgroep | *ontbreekt in het GIV* |
| Draait op: Hostinglocatie | *ontbreekt in het GIV* |
| Draait op: Hostinglocatie | *ontbreekt in het GIV* |
| Draait op: Jurisdictie | *ontbreekt in het GIV* |
| Draait op: Jurisdictie | *ontbreekt in het GIV* |
| Gaat op in: Ingangsdatum | *ontbreekt in het GIV* |
| Gebruik | `Voorzieninggebruik` — *bewuste afwijking:* over een softwareproduct, een dienst of een koppeling met nul of meer versies in plaats van over één versie; zonder `beheerder` (de afnemer en de contactpersoon dekken het); `isPrivacygevoeligeVoorziening`, `isBedrijfskritisch` en de BBN-score komen bij de IBD-wensen ([todo](../../todo.md)) (besluit van de redacteur, 2026-12-03) |
| Gebruik betreft Dienst | *ontbreekt in het GIV* |
| Gebruik betreft Koppeling | `Voorzieninggebruik heeft betrekking op Voorzieningversie` |
| Gebruik betreft Softwareproduct | `Voorzieninggebruik heeft betrekking op Voorzieningversie` |
| Gebruik betreft versie Softwareversie | `Voorzieninggebruik heeft betrekking op Voorzieningversie` — *bewuste afwijking:* nul of meer versies in plaats van precies één (besluit van de redacteur, 2026-12-03) |
| Gebruik draait op Hostingdienst | *ontbreekt in het GIV* |
| Gebruik heeft contactpersoon Gebruikersaccount | *ontbreekt in het GIV* |
| Gebruik implementeert Standaardversie | *ontbreekt in het GIV* |
| Gebruik is afgenomen voor Gebruik | *ontbreekt in het GIV* |
| Gebruik is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Gebruik is voor deelnemer Gemeente | *ontbreekt in het GIV* |
| Gebruik wordt gebruikt voor Referentieconcept | `Referentieconcept beschrijft Voorzieninggebruik` |
| Gebruik: Bevestigingsstatus | *ontbreekt in het GIV* |
| Gebruik: BIV-classificatie: Beschikbaarheid | `beschikbaarheid` |
| Gebruik: BIV-classificatie: Integriteit | `integriteit` |
| Gebruik: BIV-classificatie: Vertrouwelijkheid | `vertrouwelijkheid` |
| Gebruik: Datum gebruiksstatus | `datumInwerktreding` |
| Gebruik: Eigen gebruik | *ontbreekt in het GIV* |
| Gebruik: Gebruiksstatus | `status` |
| Gebruik: Gemeente van herkomst | *ontbreekt in het GIV* |
| Gebruik: Hostingoptie | *ontbreekt in het GIV* |
| Gebruik: IBP-risicoanalyse: Maatregel | `maatregelBeschrijving` |
| Gebruik: IBP-risicoanalyse: Risico | `risicobeschrijving` |
| Gebruik: Interne notitie | *ontbreekt in het GIV* |
| Gebruik: Maatwerk | *ontbreekt in het GIV* |
| Gebruik: Protocol | *ontbreekt in het GIV* |
| Gebruik: Toelichting | *ontbreekt in het GIV* |
| Gebruikersaccount | `Gebruikersaccount` — *bewuste afwijking:* zonder `wachtwoord`: authenticatie valt buiten het model |
| Gebruikersaccount is gekoppeld aan Organisatie | `Gebruikersrol` |
| Gebruikersaccount: Accountstatus | *ontbreekt in het GIV* |
| Gebruikersaccount: E-mailadres | `email, gebruikersnaam` |
| Gebruikersaccount: Naam: Achternaam | `achternaam` |
| Gebruikersaccount: Naam: Tussenvoegsel | `tussenvoegsel` |
| Gebruikersaccount: Naam: Voornaam | `voornaam` |
| Gebruikersaccount: Telefoonnummer | *ontbreekt in het GIV* |
| Gebruikersrol | `Roltypelijst` — *bewuste afwijking:* vijf gebruikersrollen in plaats van administrator, beheerder en raadpleger (besluiten van de redacteur, 2026-12-02) |
| Gebruiksstatus | `Gebruikstatuslijst` — *bewuste afwijking:* gepland is toegevoegd; niet meer in gebruik is uitgefaseerd in het GIV |
| Geeft ondersteuning aan: Datum bevestiging | *ontbreekt in het GIV* |
| Geeft ondersteuning aan: Ondersteuningsniveau | *ontbreekt in het GIV* |
| Geeft ondersteuning aan: Toelichting | *ontbreekt in het GIV* |
| Gemeente | `Organisatietype` |
| Gemeente gaat op in Gemeente | *ontbreekt in het GIV* |
| Gemeente is deelnemer van Samenwerking | `is onderdeel van` |
| Gemeente is lid van Community | `is onderdeel van` |
| Gemeente: CBS-nummer | *ontbreekt in het GIV* |
| GEMMA-domein | *ontbreekt in het GIV* |
| GEMMA-domein is afkomstig uit Referentiearchitectuur | *ontbreekt in het GIV* |
| GEMMA-domein: Domeinnaam | *ontbreekt in het GIV* |
| Hostingdienst | `Voorzieningaanbod` |
| Hostingdienst: Hostinglocatie | *ontbreekt in het GIV* |
| Hostingdienst: Jurisdictie | *ontbreekt in het GIV* |
| Hostinglocatie | *ontbreekt in het GIV* |
| Is gekoppeld aan: Functie | *ontbreekt in het GIV* |
| Is gekoppeld aan: Gebruikersrol | `roltype` |
| Jurisdictie | *ontbreekt in het GIV* |
| Kant | *ontbreekt in het GIV* |
| Koepelorganisatie | `Organisatietype` |
| Koppeling | `Koppeling` |
| Koppeling heeft aansluiting Aansluiting | *ontbreekt in het GIV* |
| Koppeling is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Koppeling loopt via Softwareproduct | *ontbreekt in het GIV* |
| Koppeling wisselt uit Bedrijfsobject | *ontbreekt in het GIV* |
| Koppeling: Koppelingstatus | *ontbreekt in het GIV* |
| Koppeling: Registratiebeheerder | *ontbreekt in het GIV* |
| Koppeling: Richting | *ontbreekt in het GIV* |
| Koppeling: Toelichting | *ontbreekt in het GIV* |
| Koppelingstatus | *ontbreekt in het GIV* |
| Leverancier | `Organisatietype` |
| Leverancier is lid van Community | `is onderdeel van` |
| Leverbaarheid | *ontbreekt in het GIV* |
| Licentie | *ontbreekt in het GIV* |
| Licentievorm | *ontbreekt in het GIV* |
| Ondersteuningsniveau | *ontbreekt in het GIV* |
| Ondersteuningsstatus | *ontbreekt in het GIV* |
| Organisatie | `Organisatie` — *bewuste afwijking:* geen `kvk-nummer` als unieke aanduiding: een community is geen rechtspersoon, en de keuze tussen holding en werkmaatschappij verdwijnt (besluit van de redacteur, 2026-12-01) |
| Organisatie heeft contactpersoon Gebruikersaccount | `Gebruikersrol, isAanspreekpunt` |
| Organisatie: Contactgegevens: Algemeen e-mailadres | *ontbreekt in het GIV* |
| Organisatie: Contactgegevens: Telefoonnummer | *ontbreekt in het GIV* |
| Organisatie: Contactgegevens: Website | *ontbreekt in het GIV* |
| Organisatie: Korte beschrijving | *ontbreekt in het GIV* |
| Organisatie: Lange beschrijving | *ontbreekt in het GIV* |
| Organisatie: Logo | *ontbreekt in het GIV* |
| Organisatie: Organisatienaam | `organisatienaam` |
| Organisatie: Reden van Inactief | *ontbreekt in het GIV* |
| Organisatie: Registratiestatus | *ontbreekt in het GIV* |
| Overeenkomst | `Contract` |
| Overeenkomst betreft Gebruik | `Contract betreft Voorzieninggebruik` — *bewuste afwijking:* een of meer gebruiken in plaats van één ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie)) |
| Overeenkomst: Datum ondertekening | *ontbreekt in het GIV* |
| Overeenkomst: Gedeeld | *ontbreekt in het GIV* |
| Overeenkomst: Kenmerk | `contractnummer` |
| Overeenkomst: Looptijd: Afloopdatum | `afloopdatum` |
| Overeenkomst: Looptijd: Ingangsdatum | `ingangsdatum` |
| Overeenkomst: Ondertekende overeenkomst: Bestand | *ontbreekt in het GIV* |
| Overeenkomst: Ondertekende overeenkomst: Link | *ontbreekt in het GIV* |
| Overeenkomst: Overeenkomstnaam | `titel` |
| Overeenkomst: Overeenkomststatus | *ontbreekt in het GIV* |
| Overeenkomst: Overeenkomsttype | *ontbreekt in het GIV* |
| Overeenkomst: Prijs: Eenmalige kosten | *ontbreekt in het GIV* |
| Overeenkomst: Prijs: Jaarlijkse kosten | *ontbreekt in het GIV* |
| Overeenkomst: Verlengingsopties | *ontbreekt in het GIV* |
| Overeenkomst: Volgende beoordelingsdatum | *ontbreekt in het GIV* |
| Overeenkomststatus | *ontbreekt in het GIV* |
| Overeenkomsttype | *ontbreekt in het GIV* |
| Protocol | *ontbreekt in het GIV* |
| Referentiearchitectuur | `Referentiearchitectuur` |
| Referentiearchitectuur behoort tot Sector | `Referentiearchitectuur behoort tot Sector` |
| Referentiearchitectuur: Referentiearchitectuurnaam | `referentiearchitectuurNaam` — *bewuste afwijking:* vrije tekst in plaats van een naam uit een vaste lijst (NORA, GEMMA, FORA, …): de catalogus leest de naam in met het model |
| Referentiearchitectuur: Release: Datum | *ontbreekt in het GIV* |
| Referentiearchitectuur: Release: Versie | *ontbreekt in het GIV* |
| Referentiecomponent | `Referentieconcepttypelijst: referentiecomponent` |
| Referentiecomponent vraagt Standaard | *ontbreekt in het GIV* |
| Referentiecomponent: BIV-referentie: Beschikbaarheid | *ontbreekt in het GIV* |
| Referentiecomponent: BIV-referentie: Integriteit | *ontbreekt in het GIV* |
| Referentiecomponent: BIV-referentie: Reden: Beschikbaarheid | *ontbreekt in het GIV* |
| Referentiecomponent: BIV-referentie: Reden: Integriteit | *ontbreekt in het GIV* |
| Referentiecomponent: BIV-referentie: Reden: Vertrouwelijkheid | *ontbreekt in het GIV* |
| Referentiecomponent: BIV-referentie: Vertrouwelijkheid | *ontbreekt in het GIV* |
| Referentieconcept | `Referentieconcept` — *bewuste afwijking:* de catalogus leest alleen de actuele release (besluit van de redacteur, 2026-12-03); de status van een concept in die release is de Architectuurstatus (besluit van de redacteur, 2026-12-12); ook standaarden en buitengemeentelijke voorzieningen (besluit van de redacteur, 2026-12-10) |
| Referentieconcept is afkomstig uit Referentiearchitectuur | `Referentieconcept afkomstig uit Referentiearchitectuur` |
| Referentieconcept is ingedeeld in GEMMA-domein | *ontbreekt in het GIV* |
| Referentieconcept: Applicatieservice | *ontbreekt in het GIV* |
| Referentieconcept: Architectuurstatus | `status` |
| Referentieconcept: Bedrijfsfunctie | *ontbreekt in het GIV* |
| Referentieconcept: Conceptnaam | `naam` |
| Referentieconcept: Definitie | `omschrijving` |
| Referentieconcept: Doelgroep | *ontbreekt in het GIV* |
| Referentieconcept: Externe URL | `externeURL` |
| Referentieconcept: Toelichting | *ontbreekt in het GIV* |
| Registratiebeheerder | *ontbreekt in het GIV* |
| Registratiestatus | *ontbreekt in het GIV* |
| Richting gegevensuitwisseling | *ontbreekt in het GIV* |
| Samenwerking | `Organisatietype` |
| Samenwerking is lid van Community | `is onderdeel van` |
| Samenwerking: Samenwerkingtype | *ontbreekt in het GIV* |
| Samenwerkingtype | *ontbreekt in het GIV* |
| Sector | `Sector` — *bewuste afwijking:* zonder `omschrijving`: geen eis gebruikt haar (besluit van de redacteur, 2026-12-03) |
| Sector: Sectornaam | `volledigeNaam` |
| Softwareproduct | `Voorziening` |
| Softwareproduct draait op Hostingdienst | `Voorzieningaanbod heeft betrekking op Voorzieningversie` |
| Softwareproduct heeft Compliancy | `Voorzieningversie ondersteunt Standaardversie` |
| Softwareproduct heeft contactpersoon Gebruikersaccount | *ontbreekt in het GIV* |
| Softwareproduct heeft versie Softwareversie | `Voorziening wordt uitgegeven als Voorzieningversie` |
| Softwareproduct is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Softwareproduct omvat Softwareproduct | `Voorzieningversie omvat Voorzieningversie` |
| Softwareproduct: Cloud dienstverleningsmodel | *ontbreekt in het GIV* |
| Softwareproduct: Datum niet meer leverbaar | *ontbreekt in het GIV* |
| Softwareproduct: Leverbaarheid | *ontbreekt in het GIV* |
| Softwareproduct: Licentie: Licentienaam | *ontbreekt in het GIV* |
| Softwareproduct: Licentie: Licentietekst | *ontbreekt in het GIV* |
| Softwareproduct: Licentie: Licentievorm | *ontbreekt in het GIV* |
| Softwareproduct: Logo | *ontbreekt in het GIV* |
| Softwareproduct: Omschrijving | `objectomschrijving` |
| Softwareproduct: Productnaam | `voorzieningnaam` |
| Softwareproduct: Registratiebeheerder | *ontbreekt in het GIV* |
| Softwareproduct: URL productpagina | `externeURLProductpagina` |
| Softwareversie | `Voorzieningversie` — *bewuste afwijking:* daar staat de voorzieningversie centraal en is een gebruik van precies één versie; hier staat het softwareproduct centraal, heeft een softwareproduct in het aanbod minstens één versie, en heeft een gebruik nul of meer versies (besluit van de redacteur, 2026-12-03) |
| Softwareversie: Datum per ondersteuningsstatus: Einde ondersteuning | `einddatumOndersteuning` |
| Softwareversie: Datum per ondersteuningsstatus: Ondersteund | `productieDatum` |
| Softwareversie: Omschrijving | `versieomschrijving` — *bewuste afwijking:* samengevoegd met `releaseNotes` (besluit van de redacteur, 2026-12-03) |
| Softwareversie: Ondersteuningsstatus | *ontbreekt in het GIV* |
| Softwareversie: Versienaam | `versienaam` — *bewuste afwijking:* `versienummer` niet overgenomen: één aanduiding per versie volstaat (besluit van de redacteur, 2026-12-03) |
| Standaard | `Standaard` — *bewuste afwijking:* zonder standaardtype, grondslag, modelverwijzing en de statusgegevens van Forum Standaardisatie: geen eis gebruikt ze (besluit van de redacteur, 2026-12-03) |
| Standaard heeft versie Standaardversie | `Standaard wordt uitgegeven als Standaardversie` |
| Standaard: Beheerder | `beheerorganisatie` |
| Standaard: Compliancy: Toetsing | `compliancy-instrument` — *bewuste afwijking:* bij de standaard in plaats van bij de standaardversie, zoals in de GEMMA |
| Standaard: Compliancy: Toetsing-URL | `compliancy-instrument` — *bewuste afwijking:* bij de standaard in plaats van bij de standaardversie, zoals in de GEMMA |
| Standaard: URL | *ontbreekt in het GIV* |
| Standaardversie | `Standaardversie` — *bewuste afwijking:* zonder `testrapportMoetGecontroleerdWorden`: geen eis gebruikt het (besluit van de redacteur, 2026-12-03); het compliancy-instrument is de Toetsing bij de standaard |
| Standaardversie: Beheerstatus | `Statusgegevens` — *bewuste afwijking:* de status van de beheerder, zoals de GEMMA haar opgeeft, in plaats van de statussen van Forum Standaardisatie (besluit van de redacteur, 2026-12-03) |
| Standaardversie: Versieaanduiding | `standaardversie` |
| Systeemsoftware | `Voorzieningstypelijst: infrastructuur` |
| Systeemsoftware is geschikt voor Technologiecomponent | `Referentieconcept beschrijft Voorzieningversie` |
| Technologiecomponent | *ontbreekt in het GIV* |
| Verbindingsrol | `Grondslaglijst` — *bewuste afwijking:* zonder de waarde *geen* |
| Versiestatus | `Gebruikstatuslijst` — *bewuste afwijking:* vier statussen in plaats van inGebruik en uitgefaseerd, zoals het Archi-model |
| Vraagt: Verbindingsrol | `grondslag` — *bewuste afwijking:* bij de relatie met een referentiecomponent in plaats van bij de standaard: dezelfde standaard kan bij de ene verplicht en bij de andere aanbevolen zijn (besluit van de redacteur, 2026-12-03) |
