---
id: ux-teksten
type: specificaties
bijgewerkt: 2026-12-13
---

<!-- Gegenereerd uit werkwijze/informatiemodel/*.yaml met tools/informatiemodel.py render; niet met de hand bewerken. -->

# UX-teksten

De teksten die de catalogus bij elk gegeven toont: het label, de toelichting en de aanvullende uitleg ([UX 88d](ux.md#88d-teksten-en-terminologie); vorm en plaats: [Formulieren en invoer](ux-formulier-richtlijnen.md#teksten)). Op elk formulier en elke pagina staat per gegeven dezelfde tekst. Dit is de beginstand voor de functioneel beheerder, die ze kan wijzigen ([Beheren content en configuratie 23](beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen)).

Per onderwerp een tabel met de velden in de volgorde van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md): eerst de attributen, dan de relaties, met bij een relatie naar het onderwerp de terugnaam. *Verplicht* en *soort invoer* volgen uit het model. Wijkt een label af van de naam in het model, dan staat die naam erachter. Het label van een waarde is haar naam; een andere naam vraagt een andere waarde in het model. Een lege cel: geen tekst nodig. Wat nog openstaat (bestandssoorten van een logo, btw bij kosten, wie een gedeeld document ziet), ligt bij de product owner ([todo](../../todo.md)).

## Aanbod

### Applicatie of systeemsoftware *(model: Softwareproduct)*

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Soort software *(model: Soort softwareproduct)* | ja | keuze uit Applicatie, Systeemsoftware | | *Applicatie:* Software die gemeentelijke taken ondersteunt, zoals een zaaksysteem. *Systeemsoftware:* Software waarop andere software draait of waarlangs zij communiceert, zoals een database of servicebus. |
| Productnaam | ja | tekst | De naam waaronder de software bekendstaat, zonder versienummer. | |
| Omschrijving | ja | tekst | Beschrijf kort wat de software doet. | |
| Productpagina *(model: URL productpagina)* | nee | URL | De pagina waarop je de software beschrijft. | |
| Logo | nee | document | | |
| Hostingopties *(model: Cloud dienstverleningsmodel)* | ja | keuze uit Cloud dienstverleningsmodel (meer dan één) | Kies alle manieren waarop je de software levert. | Op servers van de afnemer (on-premises) of in de cloud (IaaS, PaaS of SaaS). |
| Licentie: Licentievorm | ja | keuze uit Licentievorm | | |
| Licentie *(model: Licentie: Licentienaam)* | nee | keuze uit Licentie | Bijvoorbeeld MIT of GPL. | |
| Licentie: Licentietekst | nee | URL | | |
| Gegevens bijgehouden door *(model: Registratiebeheerder)* | ja | keuze uit Registratiebeheerder | | Wie deze gegevens bijhoudt: de aanbieder zelf, een andere organisatie, VNG of een afnemer. |
| Versies *(model: Heeft versie)* | ja | keuze uit Softwareversie (meer dan één) | | |
| Onderdelen *(model: Omvat)* | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | Een suite bestaat uit meer applicaties of systeemsoftware. |
| Onderdeel van *(model: Maakt deel uit van)* | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | Een suite bestaat uit meer applicaties of systeemsoftware. |
| Diensten *(model: Heeft dienst)* | nee | keuze uit Dienst (meer dan één) | | |
| Hostingdiensten *(model: Draait op)* | nee | keuze uit Hostingdienst (meer dan één) | De hostingdiensten waarop de software draait. | |
| Draait op: Hostinglocatie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | | |
| Draait op: Jurisdictie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | | |
| Ondersteunde standaarden *(model: Heeft)* | nee | keuze uit Ondersteunde standaard (meer dan één) | | |
| Intermediair voor *(model: Is intermediair van)* | nee | keuze uit Koppeling (meer dan één) | | |
| Contactpersonen *(model: Heeft contactpersoon)* | nee | keuze uit Gebruiker (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Geregistreerd door *(model: Is geregistreerd door)* | ja | keuze uit Organisatie | | |
| Gebruik door afnemers *(model: Heeft gebruik)* | nee | keuze uit Gebruik (meer dan één) | | |
| Aanbieder *(model: Is van)* | ja | keuze uit Aanbieder | | |
| Documenten *(model: Heeft document)* | nee | keuze uit Document (meer dan één) | | |

### Applicatie

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Referentiecomponenten *(model: Is geschikt voor)* | nee | keuze uit Referentiecomponent (meer dan één) | Kies de referentiecomponenten waarvoor de applicatie geschikt is. | Een referentiecomponent beschrijft een soort applicatie in de GEMMA, zoals een zaaksysteem. |
| Bedrijfsobjecten *(model: Beheert of raadpleegt)* | nee | keuze uit Bedrijfsobject (meer dan één) | Kies de soorten gegevens die de applicatie beheert of raadpleegt. | Een bedrijfsobject is in de GEMMA een soort gegevens, zoals Zaak of Natuurlijk persoon. |
| Koppelingen met applicaties *(model: Heeft interne koppeling met)* | nee | keuze uit Applicatie (meer dan één) | | |
| Koppelingen met buitengemeentelijke voorzieningen *(model: Heeft externe koppeling met)* | nee | keuze uit Buitengemeentelijke voorziening (meer dan één) | | |

### Systeemsoftware

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Technologiecomponenten *(model: Is geschikt voor)* | nee | keuze uit Technologiecomponent (meer dan één) | Kies de technologiecomponenten waarvoor de systeemsoftware geschikt is. | |

### Softwareversie

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Versienaam | ja | tekst | Bijvoorbeeld 2024.1, of Cloud als er één doorlopende versie is. | |
| Omschrijving | nee | tekst | Beschrijf wat er in deze versie is veranderd. | |
| Status van de versie *(model: Aanbodstatus)* | ja | keuze uit Aanbodstatus | | In ontwikkeling: de aanbieder levert deze versie nog niet. Beschikbaar: de aanbieder levert deze versie. Einde ondersteuning: de aanbieder onderhoudt deze versie niet meer. Teruggetrokken: de aanbieder levert deze versie niet meer. |
| Datum in ontwikkeling *(model: Datum per aanbodstatus: In ontwikkeling)* | nee | datum | Mag in de toekomst liggen. | |
| Datum beschikbaar *(model: Datum per aanbodstatus: Beschikbaar)* | nee | datum | Mag in de toekomst liggen. | |
| Datum einde ondersteuning *(model: Datum per aanbodstatus: Einde ondersteuning)* | nee | datum | Mag in de toekomst liggen. | |
| Datum teruggetrokken *(model: Datum per aanbodstatus: Teruggetrokken)* | nee | datum | Mag in de toekomst liggen. | |
| Versie van *(model: Is versie van)* | ja | keuze uit Applicatie of systeemsoftware | | |
| Gebruik door afnemers *(model: Heeft gebruik)* | nee | keuze uit Gebruik (meer dan één) | | |

### Dienst

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Soort dienst | nee | keuze uit Hostingdienst, Adviesdienst | | *Hostingdienst:* Infrastructuur of platform waarop software draait, zoals Azure. *Adviesdienst:* Advies, bijvoorbeeld bij de keuze van software of een aanbesteding. |
| Dienstnaam | ja | tekst | De naam waaronder je de dienst aanbiedt. | |
| Diensttype | nee | keuze uit Diensttype | | |
| Omschrijving | ja | tekst | Beschrijf kort wat de dienst inhoudt. | |
| Prijsmodel | ja | keuze uit Prijsmodel | | |
| Gegevens bijgehouden door *(model: Registratiebeheerder)* | ja | keuze uit Registratiebeheerder | | Wie deze gegevens bijhoudt: de aanbieder zelf, een andere organisatie, VNG of een afnemer. |
| Aangeboden voor *(model: Is aangeboden voor)* | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | De software of koppelingen waarvoor je de dienst levert. | |
| Aangeboden voor *(model: Is aangeboden voor)* | nee | keuze uit Koppeling (meer dan één) | De software of koppelingen waarvoor je de dienst levert. | |
| Onderliggende diensten *(model: Maakt gebruik van)* | nee | keuze uit Dienst (meer dan één) | | Andere diensten die je gebruikt om deze dienst te leveren, ook van een andere aanbieder. |
| Gebruikt door diensten *(model: Wordt gebruikt door)* | nee | keuze uit Dienst (meer dan één) | | Andere diensten die je gebruikt om deze dienst te leveren, ook van een andere aanbieder. |
| Contactpersonen *(model: Heeft contactpersoon)* | nee | keuze uit Gebruiker (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Geregistreerd door *(model: Is geregistreerd door)* | ja | keuze uit Organisatie | | |
| Gebruik door afnemers *(model: Heeft gebruik)* | nee | keuze uit Gebruik (meer dan één) | | |
| Aanbieder *(model: Is van)* | ja | keuze uit Aanbieder | | |
| Documenten *(model: Heeft document)* | nee | keuze uit Document (meer dan één) | | |

### Hostingdienst

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Hostinglocatie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | Kies alle gebieden waar de dienst kan worden gehost. | |
| Jurisdictie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | | Onder welk recht de gegevens vallen, zoals Nederlands of Amerikaans recht. |
| Software op deze dienst *(model: Is hosting voor)* | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | |
| Gebruik op deze dienst *(model: Is hosting voor)* | nee | keuze uit Gebruik (meer dan één) | | |

### Ondersteunde standaard *(model: Compliancy)*

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Software *(model: Is van)* | ja | keuze uit Applicatie of systeemsoftware | | |
| Standaardversie *(model: Betreft)* | ja | keuze uit Standaardversie | Kies de standaard en versie die de software ondersteunt. | |
| Documenten *(model: Heeft document)* | nee | keuze uit Document (meer dan één) | | |

### Koppeling

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Richting van de gegevens *(model: Richting)* | ja | keuze uit Richting gegevensuitwisseling | | |
| Toelichting | nee | tekst | | |
| Status van de koppeling *(model: Koppelingstatus)* | ja | keuze uit Koppelingstatus (meer dan één) | | In gebruik: minstens één afnemer gebruikt de koppeling. Aangeboden: een aanbieder biedt de koppeling aan. |
| Gegevens bijgehouden door *(model: Registratiebeheerder)* | ja | keuze uit Registratiebeheerder | | Wie deze gegevens bijhoudt: de aanbieder zelf, een andere organisatie, VNG of een afnemer. |
| Aansluitingen *(model: Heeft aansluiting)* | nee | keuze uit Aansluiting (meer dan één) | | Hoe elke kant gegevens uitwisselt: protocol, standaarden en maatwerk. |
| Diensten *(model: Heeft dienst)* | nee | keuze uit Dienst (meer dan één) | | |
| Intermediair *(model: Loopt via)* | nee | keuze uit Applicatie of systeemsoftware | De software die gegevens tussen applicaties doorgeeft, zoals een servicebus; laat leeg als applicaties rechtstreeks koppelen. | |
| Uitgewisselde gegevens *(model: Wisselt uit)* | nee | keuze uit Bedrijfsobject (meer dan één) | Kies welke bedrijfsobjecten de koppeling uitwisselt. | |
| Geregistreerd door *(model: Is geregistreerd door)* | ja | keuze uit Organisatie | | |
| Gebruik door afnemers *(model: Heeft gebruik)* | nee | keuze uit Gebruik (meer dan één) | | |
| Zekerheid van aanbieders *(model: Heeft zekerheid van)* | nee | keuze uit Aanbieder (meer dan één) | | |

### Aansluiting

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Kant | ja | keuze uit Kant | | |
| Protocol | nee | keuze uit Protocol (meer dan één) | Bijvoorbeeld API of bestandsoverdracht. | |
| Worden ook gegevens uitgewisseld die niet in een standaard zijn beschreven? *(model: Maatwerk)* | ja | ja/nee | | |
| Beschrijving van het maatwerk *(model: Beschrijving maatwerk)* | nee | tekst | | |
| Is aansluiting van | ja | keuze uit Koppeling | | Hoe elke kant gegevens uitwisselt: protocol, standaarden en maatwerk. |
| Standaarden *(model: Ondersteunt)* | nee | keuze uit Standaardversie (meer dan één) | Kies de standaardversies die deze aansluiting ondersteunt. | |

## Gebruik

### Gebruik

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Status van het gebruik *(model: Gebruiksstatus)* | ja | keuze uit Gebruiksstatus | | Gepland: nog niet in gebruik. In productie: in gebruik. Uit te faseren: wordt afgebouwd. Uitgefaseerd: niet meer in gebruik. |
| Datum waarop de status ingaat *(model: Datum gebruiksstatus)* | nee | datum | Mag in het verleden of in de toekomst liggen. | |
| Bevestiging *(model: Bevestigingsstatus)* | nee | keuze uit Bevestigingsstatus | | Een aanbieder kan voorstellen dat je organisatie dit gebruik registreert. Het gebruik telt pas mee nadat je het hebt bevestigd. |
| Protocol | nee | keuze uit Protocol (meer dan één) | Hoe de koppeling gegevens uitwisselt, bijvoorbeeld via een API. | |
| Wisselt de koppeling ook gegevens uit die niet in een standaard zijn beschreven? *(model: Maatwerk)* | nee | ja/nee | | |
| Hostingoptie | nee | keuze uit Cloud dienstverleningsmodel | Hoe je organisatie de software afneemt. | |
| BIV-classificatie: Beschikbaarheid | nee | keuze uit BIV-niveau | | Maak een eigen inschatting voor dit gebruik; gebruik de GEMMA-referentiewaarde als uitgangspunt. |
| BIV-classificatie: Integriteit | nee | keuze uit BIV-niveau | | Maak een eigen inschatting voor dit gebruik; gebruik de GEMMA-referentiewaarde als uitgangspunt. |
| BIV-classificatie: Vertrouwelijkheid | nee | keuze uit BIV-niveau | | Maak een eigen inschatting voor dit gebruik; gebruik de GEMMA-referentiewaarde als uitgangspunt. |
| IBP-risicoanalyse: Risico | nee | tekst (meer dan één) | Beschrijf een risico voor informatiebeveiliging of privacy. | |
| IBP-risicoanalyse: Maatregel | nee | tekst (meer dan één) | Beschrijf welke maatregel dit risico beperkt. | |
| Interne notitie | nee | tekst | Een notitie voor je eigen organisatie. | |
| Gebruikt de samenwerking dit zelf ook? *(model: Eigen gebruik)* | nee | ja/nee | | |
| Applicatie of systeemsoftware *(model: Betreft)* | nee | keuze uit Applicatie of systeemsoftware | | |
| Dienst *(model: Betreft)* | nee | keuze uit Dienst | | |
| Koppeling *(model: Betreft)* | nee | keuze uit Koppeling | | |
| Standaarden *(model: Implementeert)* | nee | keuze uit Standaardversie (meer dan één) | Kies de standaardversies waarmee je organisatie de koppeling heeft gebouwd. | |
| Versies in gebruik *(model: Betreft versie)* | nee | keuze uit Softwareversie (meer dan één) | Kies de versies die je organisatie gebruikt. | |
| Gebruikt voor *(model: Wordt gebruikt voor)* | nee | keuze uit GEMMA-concept (meer dan één) | Kies waarvoor je organisatie de software gebruikt. | Referentiecomponenten bij een applicatie, technologiecomponenten bij systeemsoftware. |
| Voor gemeenten *(model: Is voor deelnemer)* | nee | keuze uit Gemeente (meer dan één) | Kies de deelnemende gemeenten voor wie de samenwerking dit gebruik registreert. | |
| Hostingdienst *(model: Draait op)* | nee | keuze uit Hostingdienst | De hostingdienst waarop de software voor je organisatie draait. | |
| Draait op: Hostinglocatie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | | |
| Draait op: Jurisdictie | ja | keuze uit Hostinglocatie, jurisdictie (meer dan één) | | |
| Afgenomen voor *(model: Is afgenomen voor)* | nee | keuze uit Gebruik (meer dan één) | De applicatie of koppeling waarvoor je organisatie de dienst afneemt. | |
| Afgenomen diensten *(model: Heeft afgenomen dienst)* | nee | keuze uit Gebruik (meer dan één) | | |
| Contactpersonen *(model: Heeft contactpersoon)* | nee | keuze uit Gebruiker (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Geregistreerd door *(model: Is geregistreerd door)* | ja | keuze uit Organisatie | | |
| Afnemer *(model: Is van)* | ja | keuze uit Afnemer | | |
| Documenten *(model: Heeft document)* | nee | keuze uit Document (meer dan één) | | |
| Overeenkomsten *(model: Heeft overeenkomst)* | nee | keuze uit Overeenkomst (meer dan één) | | |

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
| Registraties *(model: Heeft geregistreerd)* | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | |
| Registraties *(model: Heeft geregistreerd)* | nee | keuze uit Dienst (meer dan één) | | |
| Registraties *(model: Heeft geregistreerd)* | nee | keuze uit Koppeling (meer dan één) | | |
| Registraties *(model: Heeft geregistreerd)* | nee | keuze uit Gebruik (meer dan één) | | |
| Registraties *(model: Heeft geregistreerd)* | nee | keuze uit Aanbieder (meer dan één) | | |
| Contactpersonen *(model: Heeft contactpersoon)* | ja | keuze uit Gebruiker (meer dan één) | Wie gebruikers met vragen kunnen benaderen. | |
| Gebruikers *(model: Heeft account)* | nee | keuze uit Gebruiker (meer dan één) | | De organisaties waarvoor deze gebruiker toegang heeft. |
| Documenten *(model: Heeft document)* | nee | keuze uit Document (meer dan één) | | |

### Gemeente

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Gemeentecode (CBS) *(model: CBS-nummer)* | ja | tekst | Vier cijfers, bijvoorbeeld 0344 voor Utrecht. | |
| Gebruik via samenwerking *(model: Heeft gebruik via samenwerking)* | nee | keuze uit Gebruik (meer dan één) | | |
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
| Applicaties en systeemsoftware *(model: Is eigenaar van)* | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | |
| Diensten *(model: Is eigenaar van)* | nee | keuze uit Dienst (meer dan één) | | |
| Zekerheid over koppelingen *(model: Geeft zekerheid over)* | nee | keuze uit Koppeling (meer dan één) | | |
| Geeft zekerheid over: Zekerheidsniveau | ja | keuze uit Zekerheidsniveau | | |
| Zekerheid over koppelingen: Toelichting op de zekerheid *(model: Geeft zekerheid over: Toelichting)* | nee | tekst | | |
| Biedt aan voor | nog niet beslist | keuze uit Sector (meer dan één) | | |
| Geregistreerd door *(model: Is geregistreerd door)* | nee | keuze uit Organisatie | | |
| Overeenkomsten *(model: Sluit)* | nee | keuze uit Overeenkomst (meer dan één) | | |

### Afnemer

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Gebruik *(model: Registreert)* | nee | keuze uit Gebruik (meer dan één) | | |
| Behoort tot | ja | keuze uit Sector | | |
| Overeenkomsten *(model: Sluit)* | nee | keuze uit Overeenkomst (meer dan één) | | |

### Sector

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Sectornaam | ja | tekst | | |
| Omvat | nee | keuze uit Afnemer (meer dan één) | | |
| Heeft aanbieder | nee | keuze uit Aanbieder (meer dan één) | | |
| Heeft referentiearchitectuur | nee | keuze uit Referentiearchitectuur (meer dan één) | | |

## Toegangsbeveiliging

### Gebruiker *(model: Gebruikersaccount)*

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Naam: Voornaam | nee | tekst | | |
| Naam: Tussenvoegsel | nee | tekst | | |
| Naam: Achternaam | nee | tekst | | |
| E-mailadres | ja | e-mailadres | Je persoonlijke werkadres waarmee je inlogt. | |
| Telefoonnummer | nee | telefoonnummer | | |
| Status van het account *(model: Accountstatus)* | ja | keuze uit Accountstatus | | Uitgenodigd: het account is aangemaakt, maar nog niet geactiveerd. Actief: je kunt inloggen en de catalogus gebruiken. Geblokkeerd: VNG heeft het account geblokkeerd. |
| Contactpersoon voor *(model: Is contactpersoon voor)* | nee | keuze uit Applicatie of systeemsoftware (meer dan één) | | |
| Contactpersoon voor *(model: Is contactpersoon voor)* | nee | keuze uit Dienst (meer dan één) | | |
| Contactpersoon voor *(model: Is contactpersoon voor)* | nee | keuze uit Gebruik (meer dan één) | | |
| Contactpersoon voor *(model: Is contactpersoon voor)* | nee | keuze uit Organisatie (meer dan één) | | |
| Organisaties *(model: Is gekoppeld aan)* | ja | keuze uit Organisatie (meer dan één) | | De organisaties waarvoor deze gebruiker toegang heeft. |
| Organisaties: Rollen *(model: Is gekoppeld aan: Gebruikersrol)* | ja | keuze uit Gebruikersrol (meer dan één) | Kies één of meer rollen bij deze organisatie. | |

## Documentatie

### Document

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Soort document *(model: Documenttype)* | ja | keuze uit Documenttype | | |
| Documentnaam | ja | tekst | Bijvoorbeeld DPIA zaaksysteem 2025. | |
| Toelichting | nee | tekst | Beschrijf waar het document over gaat als dat niet uit de naam blijkt. | |
| Datum van het document *(model: Documentdatum)* | nee | datum | | |
| Auteur | nee | tekst | | |
| Link | nee | URL | Geef een link of voeg een bestand toe. | |
| Bestand | nee | document | | |
| Delen met andere afnemers? *(model: Gedeeld)* | nee | ja/nee | | |
| Gaat over | nee | keuze uit Ondersteunde standaard | | |
| Gaat over | nee | keuze uit Dienst | | |
| Gaat over | nee | keuze uit Gebruik | | |
| Gaat over | nee | keuze uit Organisatie | | |
| Gaat over | nee | keuze uit Applicatie of systeemsoftware | | |

### Overeenkomst

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Soort overeenkomst *(model: Overeenkomsttype)* | ja | keuze uit Overeenkomsttype | | |
| Looptijd: Ingangsdatum | ja | datum | | |
| Looptijd: Afloopdatum | nee | datum | | |
| Prijs: Eenmalige kosten | nee | bedrag | | |
| Prijs: Jaarlijkse kosten | nee | bedrag | | |
| Verlengingsopties | nee | tekst | Bijvoorbeeld: twee keer stilzwijgend met een jaar verlengen. | |
| Overeenkomstnaam | ja | tekst | Een herkenbare naam voor de overeenkomst, ook als deze voor meerdere applicaties geldt. | |
| Delen met andere afnemers? *(model: Gedeeld)* | ja | ja/nee | | |
| Gebruik *(model: Betreft)* | ja | keuze uit Gebruik (meer dan één) | Kies het gebruik waarvoor de overeenkomst geldt. | |
| Aanbieder *(model: Is gesloten door)* | ja | keuze uit Aanbieder | | |
| Afnemer *(model: Is gesloten door)* | ja | keuze uit Afnemer | | |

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
| Soort referentieconcept | nee | keuze uit Referentiecomponent, Technologiecomponent, Bedrijfsobject, Standaard, Standaardversie, Buitengemeentelijke voorziening | | *Buitengemeentelijke voorziening:* Een voorziening buiten de gemeente, zoals de BRP of de BAG. |
| Conceptnaam | ja | tekst | | |
| Definitie | nee | tekst | | |
| Toelichting | nee | tekst | | |
| Status in de GEMMA *(model: Architectuurstatus)* | nee | keuze uit Architectuurstatus | | In ontwikkeling: nog geen vastgesteld onderdeel van de GEMMA. In gebruik: vastgesteld en actueel onderdeel van de GEMMA. Einde ondersteuning: wordt niet meer aanbevolen. |
| Pagina op GEMMA Online *(model: Externe URL)* | ja | URL | | |
| Applicatieservice | nee | keuze uit Applicatieservice (meer dan één) | | |
| Bedrijfsfunctie | nee | keuze uit Bedrijfsfunctie (meer dan één) | | |
| Doelgroep | nee | keuze uit Doelgroep (meer dan één) | | |
| Gebruik door afnemers *(model: Heeft gebruik)* | nee | keuze uit Gebruik (meer dan één) | | Referentiecomponenten bij een applicatie, technologiecomponenten bij systeemsoftware. |
| Is afkomstig uit | ja | keuze uit Referentiearchitectuur | | |
| GEMMA-domeinen *(model: Is ingedeeld in)* | nee | keuze uit GEMMA-domein (meer dan één) | | |

### Referentiecomponent

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| BIV-referentie: Beschikbaarheid | nee | keuze uit BIV-niveau | | De referentiewaarde van de GEMMA: het startpunt voor de eigen inschatting van een afnemer. |
| BIV-referentie: Reden: Beschikbaarheid | nee | tekst | | |
| BIV-referentie: Integriteit | nee | keuze uit BIV-niveau | | De referentiewaarde van de GEMMA: het startpunt voor de eigen inschatting van een afnemer. |
| BIV-referentie: Reden: Integriteit | nee | tekst | | |
| BIV-referentie: Vertrouwelijkheid | nee | keuze uit BIV-niveau | | De referentiewaarde van de GEMMA: het startpunt voor de eigen inschatting van een afnemer. |
| BIV-referentie: Reden: Vertrouwelijkheid | nee | tekst | | |
| Geschikte applicaties *(model: Heeft geschikte applicatie)* | nee | keuze uit Applicatie (meer dan één) | | Een referentiecomponent beschrijft een soort applicatie in de GEMMA, zoals een zaaksysteem. |
| Gevraagde standaarden *(model: Vraagt)* | nee | keuze uit Standaard (meer dan één) | | |
| Gevraagde standaarden: Verplicht of aanbevolen *(model: Vraagt: Verbindingsrol)* | ja | keuze uit Verbindingsrol | | |

### Technologiecomponent

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Geschikte systeemsoftware *(model: Heeft geschikte systeemsoftware)* | nee | keuze uit Systeemsoftware (meer dan één) | | |

### Bedrijfsobject

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Applicaties *(model: Wordt beheerd of geraadpleegd door)* | nee | keuze uit Applicatie (meer dan één) | | Een bedrijfsobject is in de GEMMA een soort gegevens, zoals Zaak of Natuurlijk persoon. |
| Uitgewisseld in koppelingen *(model: Wordt uitgewisseld door)* | nee | keuze uit Koppeling (meer dan één) | | |

### Standaard

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Beheerder | nee | tekst | | |
| Website van de standaard *(model: URL)* | nee | URL | | |
| Hoe naleving wordt getoetst *(model: Compliancy: Toetsing)* | nee | tekst | | |
| Link naar de toetsvoorziening *(model: Compliancy: Toetsing-URL)* | nee | URL | | |
| Buitengemeentelijke voorzieningen *(model: Wordt gerealiseerd door)* | nee | keuze uit Buitengemeentelijke voorziening (meer dan één) | | |
| Gevraagd door referentiecomponenten *(model: Wordt gevraagd door)* | nee | keuze uit Referentiecomponent (meer dan één) | | |
| Versies *(model: Heeft versie)* | ja | keuze uit Standaardversie (meer dan één) | | |

### Standaardversie

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Versie *(model: Versieaanduiding)* | ja | tekst | | |
| Status van de standaardversie *(model: Beheerstatus)* | ja | keuze uit Beheerstatus | | In ontwikkeling: nog niet vastgesteld. In gebruik: geldende versie. Einde ondersteuning: de versie geldt nog, maar wordt niet meer onderhouden. Teruggetrokken: de versie geldt niet meer. |
| Heeft compliancy | nee | keuze uit Ondersteunde standaard (meer dan één) | | |
| Ondersteund in aansluitingen *(model: Wordt ondersteund door)* | nee | keuze uit Aansluiting (meer dan één) | | |
| Gebruikt in koppelingen *(model: Wordt geïmplementeerd door)* | nee | keuze uit Gebruik (meer dan één) | | |
| Versie van *(model: Is versie van)* | ja | keuze uit Standaard | | |

### Buitengemeentelijke voorziening

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Koppelingen met applicaties *(model: Heeft externe koppeling met)* | nee | keuze uit Applicatie (meer dan één) | | |
| Standaarden *(model: Realiseert)* | nee | keuze uit Standaard (meer dan één) | | |

### GEMMA-domein

| Veld | Verplicht | Soort invoer | Toelichting | Aanvullende uitleg |
|---|---|---|---|---|
| Domeinnaam | ja | tekst | | |
| Is afkomstig uit | ja | keuze uit Referentiearchitectuur | | |
| GEMMA-concepten *(model: Omvat)* | nee | keuze uit GEMMA-concept (meer dan één) | | |

## Waarden

### Documenttype

| Waarde | Aanvullende uitleg |
|---|---|
| Testrapport | Een rapport dat aantoont dat de software een standaardversie ondersteunt. |

### Gebruikersrol

| Waarde | Aanvullende uitleg |
|---|---|
| Aanbod-beheerder | Beheert aanbod en organisatiegegevens. |
| Gebruik-beheerder | Registreert en beheert gebruik. |
| Gebruik-raadpleger | Bekijkt geregistreerd gebruik. |
| Functioneel beheerder | Beheert de catalogus namens VNG. |
| VNG-raadpleger | Bekijkt organisatiegegevens namens VNG. |

### Registratiestatus

| Waarde | Aanvullende uitleg |
|---|---|
| Ter beoordeling | Je aanmelding wacht op beoordeling door VNG. |
| Actief | Je organisatie neemt deel aan de catalogus. |
| Inactief | Je organisatie neemt niet meer deel; de gegevens blijven bewaard. |

### Zekerheidsniveau

| Waarde | Aanvullende uitleg |
|---|---|
| Niet ondersteund | De aanbieder kent de koppeling, maar werkt er niet aan mee. |
| Bevestiging | De aanbieder bevestigt dat de koppeling nu werkt. |
| Inspanningsverklaring | De aanbieder spant zich in om de koppeling werkend te houden. |
| Toezegging | De aanbieder houdt de koppeling werkend bij nieuwe versies. |
