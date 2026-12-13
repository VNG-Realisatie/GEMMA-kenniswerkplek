---
id: ux-teksten
type: specificaties
bijgewerkt: 2026-12-13
---

<!-- Gegenereerd uit werkwijze/informatiemodel/*.yaml met tools/informatiemodel.py render; niet met de hand bewerken. -->

# UX-teksten

De teksten die de catalogus bij elk gegeven toont: het label, de toelichting en de aanvullende uitleg ([UX 88b](ux.md#88b-teksten)). Op elk formulier en elke pagina staat per gegeven dezelfde tekst. Dit is de beginstand voor de functioneel beheerder, die ze kan wijzigen ([Beheren content en configuratie 23](beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen)).

Per onderwerp een tabel met de velden in de volgorde van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md): eerst de attributen, dan de relaties, met bij een relatie naar het onderwerp de terugnaam. *Verplicht* en *soort invoer* volgen uit het model. Wijkt een label af van de naam in het model, dan staat die naam erachter. Het label van een waarde is haar naam; een andere naam vraagt een andere waarde in het model.

*Werk in uitvoering:* de teksten worden per onderwerp geschreven ([plan](../../werkwijze/plannen/2026-12-13-ux-teksten-uit-het-informatiemodel.md)); een lege cel is nog niet geschreven of niet nodig.

## Aanbod

### Applicatie of systeemsoftware *(model: Softwareproduct)*

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Soort softwareproduct | ja | keuze uit Applicatie, Systeemsoftware | | |
| Productnaam | ja | tekst | | |
| Omschrijving | ja | tekst | | |
| URL productpagina | nee | URL | | |
| Logo | nee | document | | |
| Cloud dienstverleningsmodel | ja | keuze uit Cloud dienstverleningsmodel (meer dan één) | | |
| Licentie: Licentievorm | ja | keuze uit Licentievorm | | |
| Licentie: Licentienaam | nee | keuze uit Licentie | | |
| Licentie: Licentietekst | nee | URL | | |
| Gegevens bijgehouden door *(model: Registratiebeheerder)* | ja | keuze uit Registratiebeheerder | | Wie deze gegevens bijhoudt: de aanbieder zelf, een andere organisatie, VNG of een afnemer. |
| Heeft versie | ja | keuze uit Softwareversie (meer dan één) | | |
| Omvat | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | |
| Maakt deel uit van | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | |
| Heeft dienst | nee | keuze uit Dienst (meer dan één) | | |
| Draait op | nee | keuze uit Hostingdienst (meer dan één) | | |
| Draait op: Hostinglocatie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | | |
| Draait op: Jurisdictie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | | |
| Heeft | nee | keuze uit Compliancy (meer dan één) | | |
| Is intermediair van | nee | keuze uit Koppeling (meer dan één) | | |
| Contactpersonen *(model: Heeft contactpersoon)* | nee | keuze uit Gebruikersaccount (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Is geregistreerd door | ja | keuze uit Organisatie | | |
| Heeft gebruik | nee | keuze uit Gebruik (meer dan één) | | |
| Is van | ja | keuze uit Aanbieder | | |
| Heeft document | nee | keuze uit Document (meer dan één) | | |

### Applicatie

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Is geschikt voor | nee | keuze uit Referentiecomponent (meer dan één) | | |
| Beheert of raadpleegt | nee | keuze uit Bedrijfsobject (meer dan één) | | |
| Heeft interne koppeling met | nee | keuze uit Applicatie (meer dan één) | | |
| Heeft externe koppeling met | nee | keuze uit Buitengemeentelijke voorziening (meer dan één) | | |

### Systeemsoftware

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Is geschikt voor | nee | keuze uit Technologiecomponent (meer dan één) | | |

### Softwareversie

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Versienaam | ja | tekst | | |
| Omschrijving | nee | tekst | | |
| Aanbodstatus | ja | keuze uit Aanbodstatus | | |
| Datum per aanbodstatus: In ontwikkeling | nee | datum | | |
| Datum per aanbodstatus: Beschikbaar | nee | datum | | |
| Datum per aanbodstatus: Einde ondersteuning | nee | datum | | |
| Datum per aanbodstatus: Teruggetrokken | nee | datum | | |
| Is versie van | ja | keuze uit Applicatie of systeemsoftware | | |
| Heeft gebruik | nee | keuze uit Gebruik (meer dan één) | | |

### Dienst

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Soort dienst | nee | keuze uit Hostingdienst, Adviesdienst | | |
| Dienstnaam | ja | tekst | | |
| Diensttype | nee | keuze uit Diensttype | | |
| Omschrijving | ja | tekst | | |
| Prijsmodel | ja | keuze uit Prijsmodel | | |
| Gegevens bijgehouden door *(model: Registratiebeheerder)* | ja | keuze uit Registratiebeheerder | | Wie deze gegevens bijhoudt: de aanbieder zelf, een andere organisatie, VNG of een afnemer. |
| Is aangeboden voor | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | |
| Is aangeboden voor | nee | keuze uit Koppeling (meer dan één) | | |
| Maakt gebruik van | nee | keuze uit Dienst (meer dan één) | | |
| Wordt gebruikt door | nee | keuze uit Dienst (meer dan één) | | |
| Contactpersonen *(model: Heeft contactpersoon)* | nee | keuze uit Gebruikersaccount (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Is geregistreerd door | ja | keuze uit Organisatie | | |
| Heeft gebruik | nee | keuze uit Gebruik (meer dan één) | | |
| Is van | ja | keuze uit Aanbieder | | |
| Heeft document | nee | keuze uit Document (meer dan één) | | |

### Hostingdienst

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Hostinglocatie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | | |
| Jurisdictie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | | |
| Is hosting voor | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | |
| Is hosting voor | nee | keuze uit Gebruik (meer dan één) | | |

### Compliancy

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Is van | ja | keuze uit Applicatie of systeemsoftware | | |
| Betreft | ja | keuze uit Standaardversie | | |
| Heeft document | nee | keuze uit Document (meer dan één) | | |

### Koppeling

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Richting | ja | keuze uit Richting gegevensuitwisseling | | |
| Toelichting | nee | tekst | | |
| Koppelingstatus | ja | keuze uit Koppelingstatus (meer dan één) | | |
| Gegevens bijgehouden door *(model: Registratiebeheerder)* | ja | keuze uit Registratiebeheerder | | Wie deze gegevens bijhoudt: de aanbieder zelf, een andere organisatie, VNG of een afnemer. |
| Heeft aansluiting | nee | keuze uit Aansluiting (meer dan één) | | |
| Heeft dienst | nee | keuze uit Dienst (meer dan één) | | |
| Intermediair *(model: Loopt via)* | nee | keuze uit Applicatie of systeemsoftware | | |
| Wisselt uit | nee | keuze uit Bedrijfsobject (meer dan één) | | |
| Is geregistreerd door | ja | keuze uit Organisatie | | |
| Heeft gebruik | nee | keuze uit Gebruik (meer dan één) | | |
| Heeft zekerheid van | nee | keuze uit Aanbieder (meer dan één) | | |

### Aansluiting

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Kant | ja | keuze uit Kant | | |
| Protocol | nee | keuze uit Protocol (meer dan één) | | |
| Maatwerk | ja | ja/nee | | |
| Beschrijving maatwerk | nee | tekst | | |
| Is aansluiting van | ja | keuze uit Koppeling | | |
| Ondersteunt | nee | keuze uit Standaardversie (meer dan één) | | |

## Gebruik

### Gebruik

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Gebruiksstatus | ja | keuze uit Gebruiksstatus | | |
| Datum gebruiksstatus | nee | datum | | |
| Bevestigingsstatus | nee | keuze uit Bevestigingsstatus | | |
| Protocol | nee | keuze uit Protocol (meer dan één) | | |
| Maatwerk | nee | ja/nee | | |
| Hostingoptie | nee | keuze uit Cloud dienstverleningsmodel | | |
| BIV-classificatie: Beschikbaarheid | nee | keuze uit BIV-niveau | | |
| BIV-classificatie: Integriteit | nee | keuze uit BIV-niveau | | |
| BIV-classificatie: Vertrouwelijkheid | nee | keuze uit BIV-niveau | | |
| IBP-risicoanalyse: Risico | nee | tekst (meer dan één) | | |
| IBP-risicoanalyse: Maatregel | nee | tekst (meer dan één) | | |
| Interne notitie | nee | tekst | | |
| Eigen gebruik | nee | ja/nee | | |
| Betreft | nee | keuze uit Applicatie of systeemsoftware | | |
| Betreft | nee | keuze uit Dienst | | |
| Betreft | nee | keuze uit Koppeling | | |
| Implementeert | nee | keuze uit Standaardversie (meer dan één) | | |
| Betreft versie | nee | keuze uit Softwareversie (meer dan één) | | |
| Wordt gebruikt voor | nee | keuze uit GEMMA-concept (meer dan één) | | |
| Is voor deelnemer | nee | keuze uit Gemeente (meer dan één) | | |
| Draait op | nee | keuze uit Hostingdienst | | |
| Draait op: Hostinglocatie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | | |
| Draait op: Jurisdictie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | | |
| Is afgenomen voor | nee | keuze uit Gebruik (meer dan één) | | |
| Heeft afgenomen dienst | nee | keuze uit Gebruik (meer dan één) | | |
| Contactpersonen *(model: Heeft contactpersoon)* | nee | keuze uit Gebruikersaccount (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Is geregistreerd door | ja | keuze uit Organisatie | | |
| Is van | ja | keuze uit Afnemer | | |
| Heeft document | nee | keuze uit Document (meer dan één) | | |
| Heeft overeenkomst | nee | keuze uit Overeenkomst (meer dan één) | | |

## Organisatie

### Organisatie

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Soort organisatie | ja | keuze uit Gemeente, Leverancier, Samenwerking, Community, Koepelorganisatie | | *Leverancier:* Een bedrijf dat software of diensten levert. *Samenwerking:* Een samenwerkingsverband van gemeenten, bijvoorbeeld voor ICT of belastingen. *Community:* Een groep organisaties die samen software ontwikkelt of beheert. Een community hoeft geen rechtspersoon te zijn. *Koepelorganisatie:* Een organisatie die de belangen van gemeenten vertegenwoordigt, zoals VNG. |
| Wat doet je organisatie in de catalogus? *(model: Deelname)* | nee | keuze uit Aanbieder, Afnemer (meer dan één) | Je kunt beide kiezen. | *Aanbieder:* Je organisatie biedt software of diensten aan. *Afnemer:* Je organisatie registreert welke software zij gebruikt. |
| Organisatienaam | ja | tekst | De naam waaronder je organisatie bekendstaat. | |
| Registratiestatus | ja | keuze uit Registratiestatus | | |
| Contactgegevens: Website | ja | URL | Bijvoorbeeld www.voorbeeld.nl. | |
| Contactgegevens: Algemeen e-mailadres | ja | e-mailadres | Een adres van de organisatie, niet van een persoon, bijvoorbeeld info@voorbeeld.nl. | |
| Algemeen telefoonnummer *(model: Contactgegevens: Telefoonnummer)* | nee | telefoonnummer | | |
| Korte beschrijving | nee | tekst | Beschrijf kort wat je organisatie doet; deze tekst verschijnt in zoekresultaten. | |
| Lange beschrijving | nee | tekst | Geef meer informatie over je organisatie; deze tekst verschijnt op de organisatiepagina. | |
| Logo | nee | document | | |
| Heeft geregistreerd | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | |
| Heeft geregistreerd | nee | keuze uit Dienst (meer dan één) | | |
| Heeft geregistreerd | nee | keuze uit Koppeling (meer dan één) | | |
| Heeft geregistreerd | nee | keuze uit Gebruik (meer dan één) | | |
| Heeft geregistreerd | nee | keuze uit Aanbieder (meer dan één) | | |
| Contactpersonen *(model: Heeft contactpersoon)* | ja | keuze uit Gebruikersaccount (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Heeft account | nee | keuze uit Gebruikersaccount (meer dan één) | | |
| Heeft document | nee | keuze uit Document (meer dan één) | | |

### Gemeente

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Gemeentecode (CBS) *(model: CBS-nummer)* | ja | tekst | Vier cijfers, bijvoorbeeld 0344 voor Utrecht. | |
| Heeft gebruik via samenwerking | nee | keuze uit Gebruik (meer dan één) | | |
| Samenwerkingen *(model: Is deelnemer van)* | nee | keuze uit Samenwerking (meer dan één) | | |
| Communities *(model: Is lid van)* | nee | keuze uit Community (meer dan één) | | |

### Leverancier

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Communities *(model: Is lid van)* | nee | keuze uit Community (meer dan één) | | |

### Samenwerking

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Soort samenwerking *(model: Samenwerkingtype)* | ja | keuze uit Samenwerkingtype | | |
| Deelnemende gemeenten *(model: Heeft deelnemer)* | nee | keuze uit Gemeente (meer dan één) | | |
| Communities *(model: Is lid van)* | nee | keuze uit Community (meer dan één) | | |

### Community

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Leden *(model: Heeft lid)* | nee | keuze uit Gemeente (meer dan één) | | |
| Leden *(model: Heeft lid)* | nee | keuze uit Leverancier (meer dan één) | | |
| Leden *(model: Heeft lid)* | nee | keuze uit Samenwerking (meer dan één) | | |

### Aanbieder

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Gegevens bijgehouden door *(model: Registratiebeheerder)* | ja | keuze uit Registratiebeheerder | | Wie deze gegevens bijhoudt: de aanbieder zelf, een andere organisatie, VNG of een afnemer. |
| Naam van de pagina *(model: Ondersteunende pagina: Linknaam)* | nee | tekst (meer dan één) | Bijvoorbeeld Supportportaal of Handleiding. | |
| Adres van de pagina *(model: Ondersteunende pagina: Link-URL)* | nee | URL (meer dan één) | | |
| Is eigenaar van | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | |
| Is eigenaar van | nee | keuze uit Dienst (meer dan één) | | |
| Geeft zekerheid over | nee | keuze uit Koppeling (meer dan één) | | |
| Geeft zekerheid over: Zekerheidsniveau | ja | keuze uit Zekerheidsniveau | | |
| Geeft zekerheid over: Toelichting | nee | tekst | | |
| Biedt aan voor | nog niet beslist | keuze uit Sector (meer dan één) | | |
| Is geregistreerd door | nee | keuze uit Organisatie | | |
| Sluit | nee | keuze uit Overeenkomst (meer dan één) | | |

### Afnemer

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Registreert | nee | keuze uit Gebruik (meer dan één) | | |
| Behoort tot | ja | keuze uit Sector | | |
| Sluit | nee | keuze uit Overeenkomst (meer dan één) | | |

### Sector

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Sectornaam | ja | tekst | | |
| Omvat | nee | keuze uit Afnemer (meer dan één) | | |
| Heeft aanbieder | nee | keuze uit Aanbieder (meer dan één) | | |
| Heeft referentiearchitectuur | nee | keuze uit Referentiearchitectuur (meer dan één) | | |

## Toegangsbeveiliging

### Gebruikersaccount

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Naam: Voornaam | nee | tekst | | |
| Naam: Tussenvoegsel | nee | tekst | | |
| Naam: Achternaam | nee | tekst | | |
| E-mailadres | ja | e-mailadres | | |
| Telefoonnummer | nee | telefoonnummer | | |
| Accountstatus | ja | keuze uit Accountstatus | | |
| Contactpersoon voor *(model: Is contactpersoon voor)* | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Contactpersoon voor *(model: Is contactpersoon voor)* | nee | keuze uit Dienst (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Contactpersoon voor *(model: Is contactpersoon voor)* | nee | keuze uit Gebruik (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Contactpersoon voor *(model: Is contactpersoon voor)* | nee | keuze uit Organisatie (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Is gekoppeld aan | ja | keuze uit Organisatie (meer dan één) | | |
| Is gekoppeld aan: Gebruikersrol | ja | keuze uit Gebruikersrol (meer dan één) | | |

## Documentatie

### Document

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Documenttype | ja | keuze uit Documenttype | | |
| Documentnaam | ja | tekst | | |
| Toelichting | nee | tekst | | |
| Documentdatum | nee | datum | | |
| Auteur | nee | tekst | | |
| Link | nee | URL | | |
| Bestand | nee | document | | |
| Gedeeld | nee | ja/nee | | |
| Gaat over | nee | keuze uit Compliancy | | |
| Gaat over | nee | keuze uit Dienst | | |
| Gaat over | nee | keuze uit Gebruik | | |
| Gaat over | nee | keuze uit Organisatie | | |
| Gaat over | nee | keuze uit Applicatie of systeemsoftware | | |

### Overeenkomst

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Overeenkomsttype | ja | keuze uit Overeenkomsttype | | |
| Looptijd: Ingangsdatum | ja | datum | | |
| Looptijd: Afloopdatum | nee | datum | | |
| Prijs: Eenmalige kosten | nee | bedrag | | |
| Prijs: Jaarlijkse kosten | nee | bedrag | | |
| Verlengingsopties | nee | tekst | | |
| Overeenkomstnaam | ja | tekst | | |
| Gedeeld | ja | ja/nee | | |
| Betreft | ja | keuze uit Gebruik (meer dan één) | | |
| Is gesloten door | ja | keuze uit Aanbieder | | |
| Is gesloten door | ja | keuze uit Afnemer | | |

## Referentiearchitectuur

### Referentiearchitectuur

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Referentiearchitectuurnaam | ja | tekst | | |
| Release: Versie | ja | tekst | | |
| Release: Datum | ja | datum | | |
| Bevat | nee | keuze uit GEMMA-concept (meer dan één) | | |
| Behoort tot | ja | keuze uit Sector | | |
| Bevat | nee | keuze uit GEMMA-domein (meer dan één) | | |

### GEMMA-concept *(model: Referentieconcept)*

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Soort referentieconcept | nee | keuze uit Referentiecomponent, Technologiecomponent, Bedrijfsobject, Standaard, Standaardversie, Buitengemeentelijke voorziening | | |
| Conceptnaam | ja | tekst | | |
| Definitie | nee | tekst | | |
| Toelichting | nee | tekst | | |
| Architectuurstatus | nee | keuze uit Architectuurstatus | | |
| Externe URL | ja | URL | | |
| Applicatieservice | nee | keuze uit Applicatieservice (meer dan één) | | |
| Bedrijfsfunctie | nee | keuze uit Bedrijfsfunctie (meer dan één) | | |
| Doelgroep | nee | keuze uit Doelgroep (meer dan één) | | |
| Heeft gebruik | nee | keuze uit Gebruik (meer dan één) | | |
| Is afkomstig uit | ja | keuze uit Referentiearchitectuur | | |
| Is ingedeeld in | nee | keuze uit GEMMA-domein (meer dan één) | | |

### Referentiecomponent

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| BIV-referentie: Beschikbaarheid | nee | keuze uit BIV-niveau | | |
| BIV-referentie: Reden: Beschikbaarheid | nee | tekst | | |
| BIV-referentie: Integriteit | nee | keuze uit BIV-niveau | | |
| BIV-referentie: Reden: Integriteit | nee | tekst | | |
| BIV-referentie: Vertrouwelijkheid | nee | keuze uit BIV-niveau | | |
| BIV-referentie: Reden: Vertrouwelijkheid | nee | tekst | | |
| Heeft geschikte applicatie | nee | keuze uit Applicatie (meer dan één) | | |
| Vraagt | nee | keuze uit Standaard (meer dan één) | | |
| Vraagt: Verbindingsrol | ja | keuze uit Verbindingsrol | | |

### Technologiecomponent

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Heeft geschikte systeemsoftware | nee | keuze uit Systeemsoftware (meer dan één) | | |

### Bedrijfsobject

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Wordt beheerd of geraadpleegd door | nee | keuze uit Applicatie (meer dan één) | | |
| Wordt uitgewisseld door | nee | keuze uit Koppeling (meer dan één) | | |

### Standaard

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Beheerder | nee | tekst | | |
| URL | nee | URL | | |
| Compliancy: Toetsing | nee | tekst | | |
| Compliancy: Toetsing-URL | nee | URL | | |
| Wordt gerealiseerd door | nee | keuze uit Buitengemeentelijke voorziening (meer dan één) | | |
| Wordt gevraagd door | nee | keuze uit Referentiecomponent (meer dan één) | | |
| Heeft versie | ja | keuze uit Standaardversie (meer dan één) | | |

### Standaardversie

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Versieaanduiding | ja | tekst | | |
| Beheerstatus | ja | keuze uit Beheerstatus | | |
| Heeft compliancy | nee | keuze uit Compliancy (meer dan één) | | |
| Wordt ondersteund door | nee | keuze uit Aansluiting (meer dan één) | | |
| Wordt geïmplementeerd door | nee | keuze uit Gebruik (meer dan één) | | |
| Is versie van | ja | keuze uit Standaard | | |

### Buitengemeentelijke voorziening

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Heeft externe koppeling met | nee | keuze uit Applicatie (meer dan één) | | |
| Realiseert | nee | keuze uit Standaard (meer dan één) | | |

### GEMMA-domein

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Domeinnaam | ja | tekst | | |
| Is afkomstig uit | ja | keuze uit Referentiearchitectuur | | |
| Omvat | nee | keuze uit GEMMA-concept (meer dan één) | | |

## Waarden

### Documenttype

| Waarde | Aanvullende uitleg |
|---|---|
| Testrapport | |

### Gebruikersrol

| Waarde | Aanvullende uitleg |
|---|---|
| Aanbod-beheerder | |
| Gebruik-beheerder | |
| Gebruik-raadpleger | |
| Functioneel beheerder | |
| VNG-raadpleger | |

### Registratiestatus

| Waarde | Aanvullende uitleg |
|---|---|
| Ter beoordeling | Je aanmelding wacht op beoordeling door VNG. |
| Actief | Je organisatie neemt deel aan de catalogus. |
| Inactief | Je organisatie neemt niet meer deel; de gegevens blijven bewaard. |

### Zekerheidsniveau

| Waarde | Aanvullende uitleg |
|---|---|
| Niet ondersteund | |
| Bevestiging | |
| Inspanningsverklaring | |
| Toezegging | |
