---
id: ux-teksten
type: specificaties
bijgewerkt: 2026-12-17
---

<!-- Gegenereerd uit werkwijze/informatiemodel/*.yaml met tools/informatiemodel.py render; niet met de hand bewerken. -->

# UX-teksten

De teksten die de catalogus bij elk gegeven toont: het label, de toelichting en de aanvullende uitleg ([UX 88d](ux.md#88d-teksten-en-terminologie); vorm en plaats: [Formulieren en invoer](ux-formulier-richtlijnen.md#teksten)). Op elk formulier en elke pagina staat per gegeven dezelfde tekst. Dit is de beginstand voor de functioneel beheerder, die ze kan wijzigen ([Beheren content en configuratie 23](beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen)).

Per onderwerp een tabel met de velden in de volgorde van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md): eerst de attributen, dan de relaties, met bij een relatie naar het onderwerp de terugnaam. Een veld is verplicht, tenzij er *(niet verplicht)* achter staat, zoals op het formulier. Staat er *(verplicht bij …)*, dan is het in dat geval verplicht en anders niet; het formulier toont *(niet verplicht)* alleen zolang dat klopt. Verplicht en invoer volgen uit het model. Wijkt een label af van de naam in het model, dan staat die naam erachter. In de kolom *Tekst* staat de toelichting, en na *Uitleg:* de aanvullende uitleg. Het label van een waarde is haar naam; een andere naam vraagt een andere waarde in het model. Een lege cel: geen tekst nodig. Wat nog openstaat (bestandssoorten van een logo, btw bij kosten, wie een gedeeld document ziet), ligt bij de product owner ([todo](../../todo.md)).

## Aanbod

### Applicatie of systeemsoftware *(model: Softwareproduct)*

| Veld | Invoer | Tekst |
|---|---|---|
| Soort software *(model: Soort softwareproduct)* | keuze uit Applicatie, Systeemsoftware | *Uitleg:* <br>*Applicatie:* Software die functionaliteit biedt voor gebruikers of andere applicaties, bijvoorbeeld een zaaksysteem of belastingsysteem.<br>*Systeemsoftware:* Software die een omgeving biedt waarin andere software kan draaien of gegevens kunnen worden opgeslagen, gebruikt en uitgewisseld, bijvoorbeeld een besturingssysteem, database, applicatieplatform of servicebus. |
| Productnaam | tekst | De naam waaronder de software bekendstaat, zonder versienummer. |
| Omschrijving | tekst | Beschrijf kort wat de software doet. |
| Productpagina (niet verplicht) *(model: URL productpagina)* | URL | De pagina waarop je de software beschrijft. |
| Logo (niet verplicht) | document | PNG, JPG of WebP, maximaal 2 MB. |
| Hostingopties *(model: Cloud dienstverleningsmodel)* | keuze uit Cloud dienstverleningsmodel (meer dan één) | Kies alle manieren waarop je de software levert. *Uitleg:* Op servers van de afnemer (on-premises) of in de cloud (IaaS, PaaS of SaaS). *Uitleg per waarde:* [Cloud dienstverleningsmodel](#cloud-dienstverleningsmodel) |
| Licentie: Licentievorm | keuze uit Licentievorm | *Uitleg per waarde:* [Licentievorm](#licentievorm) |
| Licentie (verplicht bij open source) *(model: Licentie: Licentienaam)* | keuze uit Licentie | Bijvoorbeeld MIT of GPL. *Uitleg per waarde:* [Licentie](#licentie) |
| Licentievoorwaarden (niet verplicht) *(model: Licentie: Licentietekst)* | URL | Link naar de tekst van de licentievoorwaarden. |
| Leverbaarheid | keuze uit Leverbaarheid | Kun je deze software nog aan nieuwe klanten leveren? *Uitleg per waarde:* [Leverbaarheid](#leverbaarheid) |
| Datum niet meer leverbaar (verplicht bij niet meer leverbaar) | datum | Mag in de toekomst liggen. |
| Gegevens bijgehouden door *(model: Registratiebeheerder)* | keuze uit Registratiebeheerder | *Uitleg:* Wie deze gegevens bijhoudt. *Uitleg per waarde:* [Registratiebeheerder](#registratiebeheerder) |
| Versies *(model: Heeft versie)* | keuze uit Softwareversie (meer dan één) | |
| Onderdelen (niet verplicht) *(model: Omvat)* | keuze uit Applicatie of systeemsoftware (meer dan één) | *Uitleg:* Een suite bestaat uit meer applicaties of systeemsoftware. |
| Onderdeel van (niet verplicht) *(model: Maakt deel uit van)* | keuze uit Applicatie of systeemsoftware (meer dan één) | *Uitleg:* De suite waarvan deze software deel uitmaakt. |
| Diensten (niet verplicht) *(model: Heeft dienst)* | keuze uit Dienst (meer dan één) | |
| Hostingdiensten (verplicht bij SaaS) *(model: Draait op)* | keuze uit Hostingdienst (meer dan één) | De hostingdiensten waarop de software draait. |
| Hostingdiensten: Hostinglocatie *(model: Draait op: Hostinglocatie)* | keuze uit Hostinglocatie (meer dan één) | Kies de gebieden waar de software op deze hostingdienst wordt gehost. *Uitleg per waarde:* [Hostinglocatie](#hostinglocatie) |
| Hostingdiensten: Jurisdictie *(model: Draait op: Jurisdictie)* | keuze uit Jurisdictie (meer dan één) | *Uitleg:* Onder welk recht de gegevens vallen, zoals Nederlands of Amerikaans recht. *Uitleg per waarde:* [Jurisdictie](#jurisdictie) |
| Ondersteunde standaarden (niet verplicht) *(model: Heeft)* | keuze uit Ondersteunde standaard (meer dan één) | |
| Intermediair voor (niet verplicht) *(model: Is intermediair van)* | keuze uit Koppeling (meer dan één) | *Uitleg:* De koppelingen waarvoor deze software gegevens tussen applicaties doorgeeft. |
| Contactpersonen aanbieder (niet verplicht) *(model: Heeft contactpersoon)* | keuze uit Gebruiker (meer dan één) | Personen bij de aanbieder die vragen over deze software kunnen beantwoorden. |
| Geregistreerd door *(model: Is geregistreerd door)* | keuze uit Organisatie | |
| Gebruik door afnemers (niet verplicht) *(model: Heeft gebruik)* | keuze uit Gebruik (meer dan één) | |
| Aanbieder *(model: Is van)* | keuze uit Aanbieder | |
| Documenten (niet verplicht) *(model: Heeft document)* | keuze uit Document (meer dan één) | |

### Applicatie

| Veld | Invoer | Tekst |
|---|---|---|
| Referentiecomponenten *(model: Is geschikt voor)* | keuze uit Referentiecomponent (meer dan één) | Kies de referentiecomponenten waarvoor de applicatie geschikt is. *Uitleg:* Een referentiecomponent beschrijft een soort applicatie in de GEMMA, zoals een zaaksysteem. |
| Bedrijfsobjecten (niet verplicht) *(model: Beheert of raadpleegt)* | keuze uit Bedrijfsobject (meer dan één) | Kies de soorten gegevens die de applicatie beheert of raadpleegt. *Uitleg:* Een bedrijfsobject is in de GEMMA een soort gegevens, zoals Zaak of Natuurlijk persoon. |
| Koppelingen met applicaties (niet verplicht) *(model: Heeft interne koppeling met)* | keuze uit Applicatie (meer dan één) | |
| Koppelingen met buitengemeentelijke voorzieningen (niet verplicht) *(model: Heeft externe koppeling met)* | keuze uit Buitengemeentelijke voorziening (meer dan één) | |

### Systeemsoftware

| Veld | Invoer | Tekst |
|---|---|---|
| Technologiecomponenten (niet verplicht) *(model: Is geschikt voor)* | keuze uit Technologiecomponent (meer dan één) | Kies de technologiecomponenten waarvoor de systeemsoftware geschikt is. |

### Softwareversie

| Veld | Invoer | Tekst |
|---|---|---|
| Versienaam | tekst | Bijvoorbeeld 2024.1, of Cloud als er één doorlopende versie is. |
| Omschrijving (niet verplicht) | tekst | Beschrijf wat er in deze versie is veranderd. |
| Ondersteuning van de versie *(model: Ondersteuningsstatus)* | keuze uit Ondersteuningsstatus | *Uitleg per waarde:* [Ondersteuningsstatus](#ondersteuningsstatus) |
| Datum ondersteund (niet verplicht) *(model: Datum per ondersteuningsstatus: Ondersteund)* | datum | Mag in de toekomst liggen. |
| Datum einde ondersteuning (verplicht bij einde ondersteuning) *(model: Datum per ondersteuningsstatus: Einde ondersteuning)* | datum | Mag in de toekomst liggen. |
| Versie van *(model: Is versie van)* | keuze uit Applicatie of systeemsoftware | |
| Gebruik door afnemers (niet verplicht) *(model: Heeft gebruik)* | keuze uit Gebruik (meer dan één) | |

### Dienst

| Veld | Invoer | Tekst |
|---|---|---|
| Soort dienst *(model: Soort dienst en Diensttype)* | keuze uit Diensttype, Hostingdienst | Kies de soort die het best beschrijft welke dienst je aanbiedt. *Uitleg:* <br>*Hostingdienst:* Infrastructuur of platform waarop software draait, zoals Azure. *Uitleg per waarde:* [Diensttype](#diensttype) |
| Dienstnaam | tekst | De naam waaronder je de dienst aanbiedt. |
| Omschrijving | tekst | Beschrijf kort wat de dienst inhoudt. |
| Leverbaarheid | keuze uit Leverbaarheid | Kun je deze dienst nog aan nieuwe klanten leveren? *Uitleg per waarde:* [Leverbaarheid](#leverbaarheid) |
| Datum niet meer leverbaar (verplicht bij niet meer leverbaar) | datum | Mag in de toekomst liggen. |
| Gegevens bijgehouden door *(model: Registratiebeheerder)* | keuze uit Registratiebeheerder | *Uitleg:* Wie deze gegevens bijhoudt. *Uitleg per waarde:* [Registratiebeheerder](#registratiebeheerder) |
| Aangeboden voor (verplicht zonder koppeling, behalve bij een hostingdienst) *(model: Is aangeboden voor)* | keuze uit Applicatie of systeemsoftware (meer dan één) | De software of koppelingen waarvoor je de dienst levert. |
| Aangeboden voor (verplicht zonder software, behalve bij een hostingdienst) *(model: Is aangeboden voor)* | keuze uit Koppeling (meer dan één) | De software of koppelingen waarvoor je de dienst levert. |
| Onderliggende diensten (niet verplicht) *(model: Maakt gebruik van)* | keuze uit Dienst (meer dan één) | *Uitleg:* Andere diensten die je gebruikt om deze dienst te leveren, ook van een andere aanbieder. |
| Gebruikt door diensten (niet verplicht) *(model: Wordt gebruikt door)* | keuze uit Dienst (meer dan één) | *Uitleg:* Andere diensten die op deze dienst steunen, ook van een andere aanbieder. |
| Contactpersonen aanbieder (niet verplicht) *(model: Heeft contactpersoon)* | keuze uit Gebruiker (meer dan één) | Personen bij de aanbieder die vragen over deze dienst kunnen beantwoorden. |
| Geregistreerd door *(model: Is geregistreerd door)* | keuze uit Organisatie | |
| Gebruik door afnemers (niet verplicht) *(model: Heeft gebruik)* | keuze uit Gebruik (meer dan één) | |
| Aanbieder *(model: Is van)* | keuze uit Aanbieder | |
| Documenten (niet verplicht) *(model: Heeft document)* | keuze uit Document (meer dan één) | |

### Hostingdienst

| Veld | Invoer | Tekst |
|---|---|---|
| Hostinglocatie | keuze uit Hostinglocatie (meer dan één) | Kies alle gebieden waar de dienst kan worden gehost. *Uitleg per waarde:* [Hostinglocatie](#hostinglocatie) |
| Jurisdictie | keuze uit Jurisdictie (meer dan één) | *Uitleg:* Onder welk recht de gegevens vallen, zoals Nederlands of Amerikaans recht. *Uitleg per waarde:* [Jurisdictie](#jurisdictie) |
| Software op deze dienst (niet verplicht) *(model: Is hosting voor)* | keuze uit Applicatie of systeemsoftware (meer dan één) | |
| Gebruik op deze dienst (niet verplicht) *(model: Is hosting voor)* | keuze uit Gebruik (meer dan één) | |

### Ondersteunde standaard *(model: Compliancy)*

| Veld | Invoer | Tekst |
|---|---|---|
| Software *(model: Is van)* | keuze uit Applicatie of systeemsoftware | |
| Standaardversie *(model: Betreft)* | keuze uit Standaardversie | Kies de standaard en versie die de software ondersteunt. |
| Documenten (niet verplicht) *(model: Heeft document)* | keuze uit Document (meer dan één) | |

### Koppeling

| Veld | Invoer | Tekst |
|---|---|---|
| Richting van de gegevens *(model: Richting)* | keuze uit Richting gegevensuitwisseling | *Uitleg per waarde:* [Richting gegevensuitwisseling](#richting-gegevensuitwisseling) |
| Toelichting (niet verplicht) | tekst | |
| Status van de koppeling *(model: Koppelingstatus)* | keuze uit Koppelingstatus (meer dan één) | *Uitleg per waarde:* [Koppelingstatus](#koppelingstatus) |
| Gegevens bijgehouden door *(model: Registratiebeheerder)* | keuze uit Registratiebeheerder | *Uitleg:* Wie deze gegevens bijhoudt. *Uitleg per waarde:* [Registratiebeheerder](#registratiebeheerder) |
| Aansluitingen (niet verplicht) *(model: Heeft aansluiting)* | keuze uit Aansluiting (meer dan één) | *Uitleg:* Hoe elke kant gegevens uitwisselt: protocol, standaarden en maatwerk. |
| Diensten (niet verplicht) *(model: Heeft dienst)* | keuze uit Dienst (meer dan één) | |
| Intermediair (niet verplicht) *(model: Loopt via)* | keuze uit Applicatie of systeemsoftware | De software die gegevens tussen applicaties doorgeeft, zoals een servicebus; laat leeg als applicaties rechtstreeks koppelen. |
| Uitgewisselde gegevens (niet verplicht) *(model: Wisselt uit)* | keuze uit Bedrijfsobject (meer dan één) | Kies welke bedrijfsobjecten de koppeling uitwisselt. |
| Geregistreerd door *(model: Is geregistreerd door)* | keuze uit Organisatie | |
| Gebruik door afnemers (niet verplicht) *(model: Heeft gebruik)* | keuze uit Gebruik (meer dan één) | |
| Ondersteuning door aanbieders (niet verplicht) *(model: Heeft ondersteuning van)* | keuze uit Aanbieder (meer dan één) | *Uitleg:* Per aanbieder of en hoe die de koppeling ondersteunt: werkt zij nu, en blijft zij werken bij nieuwe releases van de software aan beide kanten en nieuwe versies van standaarden. |

### Aansluiting

| Veld | Invoer | Tekst |
|---|---|---|
| Kant | keuze uit Kant | *Uitleg per waarde:* [Kant](#kant) |
| Protocol (niet verplicht) | keuze uit Protocol (meer dan één) | Bijvoorbeeld API of bestandsoverdracht. *Uitleg per waarde:* [Protocol](#protocol) |
| Worden ook gegevens uitgewisseld die niet in een standaard zijn beschreven? *(model: Maatwerk)* | ja/nee | |
| Beschrijving van het maatwerk (verplicht bij maatwerk) *(model: Beschrijving maatwerk)* | tekst | |
| Is aansluiting van | keuze uit Koppeling | *Uitleg:* De koppeling waarvan deze aansluiting deel uitmaakt. |
| Standaarden (verplicht zonder maatwerk) *(model: Ondersteunt)* | keuze uit Standaardversie (meer dan één) | Kies de standaardversies die deze aansluiting ondersteunt. |

## Gebruik

### Gebruik

| Veld | Invoer | Tekst |
|---|---|---|
| Status van het gebruik *(model: Gebruiksstatus)* | keuze uit Gebruiksstatus | *Uitleg per waarde:* [Gebruiksstatus](#gebruiksstatus) |
| Datum bij de status (niet verplicht) *(model: Datum gebruiksstatus)* | datum | Bij Gepland: vanaf wanneer je organisatie het wil gebruiken. Bij Niet meer in gebruik: vanaf wanneer je organisatie stopt of stopte. |
| Bevestiging (niet verplicht) *(model: Bevestigingsstatus)* | keuze uit Bevestigingsstatus | *Uitleg:* Een aanbieder kan voorstellen dat je organisatie dit gebruik registreert. Het gebruik telt pas mee nadat je het hebt bevestigd. *Uitleg per waarde:* [Bevestigingsstatus](#bevestigingsstatus) |
| Gemeente van herkomst (niet verplicht) | tekst | *Uitleg:* De gemeente die dit gebruik vóór de herindeling registreerde. |
| Protocol (niet verplicht) | keuze uit Protocol (meer dan één) | Hoe de koppeling gegevens uitwisselt, bijvoorbeeld via een API. *Uitleg per waarde:* [Protocol](#protocol) |
| Wisselt de koppeling ook gegevens uit die niet in een standaard zijn beschreven? (niet verplicht) *(model: Maatwerk)* | ja/nee | |
| Hostingoptie (niet verplicht) | keuze uit Cloud dienstverleningsmodel | Kies hoe je organisatie de software afneemt: op eigen servers of in de cloud. *Uitleg per waarde:* [Cloud dienstverleningsmodel](#cloud-dienstverleningsmodel) |
| BIV-classificatie: Beschikbaarheid (niet verplicht) | keuze uit BIV-niveau | Maak een eigen inschatting van dit gebruik. Gebruik de GEMMA-referentiewaarde als uitgangspunt. *Uitleg per waarde:* [BIV-niveau](#biv-niveau) |
| BIV-classificatie: Integriteit (niet verplicht) | keuze uit BIV-niveau | Maak een eigen inschatting van dit gebruik. Gebruik de GEMMA-referentiewaarde als uitgangspunt. *Uitleg per waarde:* [BIV-niveau](#biv-niveau) |
| BIV-classificatie: Vertrouwelijkheid (niet verplicht) | keuze uit BIV-niveau | Maak een eigen inschatting van dit gebruik. Gebruik de GEMMA-referentiewaarde als uitgangspunt. *Uitleg per waarde:* [BIV-niveau](#biv-niveau) |
| IBP-risicoanalyse: Risico (niet verplicht) | tekst (meer dan één) | Beschrijf een risico voor informatiebeveiliging of privacy bij dit gebruik. |
| IBP-risicoanalyse: Maatregel (niet verplicht) | tekst (meer dan één) | Beschrijf welke maatregel dit risico beperkt. |
| Toelichting op het gebruik (niet verplicht) *(model: Toelichting)* | tekst | Deel een ervaring of tip met andere gemeenten en samenwerkingen. |
| Interne notitie (niet verplicht) | tekst | Alleen te zien voor je eigen organisatie, en bij een samenwerking ook voor de gemeenten voor wie dit gebruik geldt. |
| Gebruikt de samenwerking dit zelf ook? (verplicht bij deelnemende gemeenten) *(model: Eigen gebruik)* | ja/nee | |
| Applicatie of systeemsoftware (niet verplicht) *(model: Betreft)* | keuze uit Applicatie of systeemsoftware | |
| Dienst (niet verplicht) *(model: Betreft)* | keuze uit Dienst | |
| Koppeling (niet verplicht) *(model: Betreft)* | keuze uit Koppeling | |
| Standaarden (verplicht bij een koppeling zonder maatwerk, tenzij je weet ik niet kiest) *(model: Implementeert)* | keuze uit Standaardversie (meer dan één) | Kies de standaardversies waarmee je organisatie de koppeling heeft gebouwd, of kies *weet ik niet*. |
| Versies in gebruik (niet verplicht) *(model: Betreft versie)* | keuze uit Softwareversie (meer dan één) | Kies de versies die je organisatie gebruikt. |
| Versies in gebruik: Status van de versie *(model: Betreft versie: Versiestatus)* | keuze uit Versiestatus | *Uitleg per waarde:* [Versiestatus](#versiestatus) |
| Versies in gebruik: Datum bij de versie (niet verplicht) *(model: Betreft versie: Datum versiestatus)* | datum | Wanneer de status ingaat of inging; bij Uit te faseren de dag waarop je van de versie af wilt zijn. |
| Gebruikt voor (verplicht bij een applicatie of systeemsoftware) *(model: Wordt gebruikt voor)* | keuze uit GEMMA-concept (meer dan één) | Kies waarvoor je organisatie de software gebruikt. *Uitleg:* Referentiecomponenten bij een applicatie, technologiecomponenten bij systeemsoftware. |
| Deelnemende gemeenten (niet verplicht) *(model: Is voor deelnemer)* | keuze uit Gemeente (meer dan één) | Kies de deelnemende gemeenten voor wie de samenwerking dit gebruik registreert. |
| Hostingdienst (verplicht bij IaaS, PaaS en SaaS) *(model: Draait op)* | keuze uit Hostingdienst | De hostingdienst waarop de software voor je organisatie draait. |
| Hostingdienst: Hostinglocatie *(model: Draait op: Hostinglocatie)* | keuze uit Hostinglocatie (meer dan één) | Kies de gebieden waar de software voor je organisatie wordt gehost. *Uitleg per waarde:* [Hostinglocatie](#hostinglocatie) |
| Hostingdienst: Jurisdictie *(model: Draait op: Jurisdictie)* | keuze uit Jurisdictie (meer dan één) | *Uitleg:* Onder welk recht de gegevens vallen, zoals Nederlands of Amerikaans recht. *Uitleg per waarde:* [Jurisdictie](#jurisdictie) |
| Afgenomen voor (verplicht bij een dienst) *(model: Is afgenomen voor)* | keuze uit Gebruik (meer dan één) | De applicatie of koppeling waarvoor je organisatie de dienst afneemt. |
| Afgenomen diensten (niet verplicht) *(model: Heeft afgenomen dienst)* | keuze uit Gebruik (meer dan één) | *Uitleg:* De diensten die je organisatie afneemt voor dit gebruik. |
| Contactpersonen afnemer (niet verplicht) *(model: Heeft contactpersoon)* | keuze uit Gebruiker (meer dan één) | Personen bij de afnemer die vragen over dit gebruik kunnen beantwoorden. |
| Geregistreerd door *(model: Is geregistreerd door)* | keuze uit Organisatie | |
| Afnemer *(model: Is van)* | keuze uit Afnemer | |
| Documenten (niet verplicht) *(model: Heeft document)* | keuze uit Document (meer dan één) | |
| Overeenkomsten (niet verplicht) *(model: Heeft overeenkomst)* | keuze uit Overeenkomst (meer dan één) | |

## Organisatie

### Organisatie

| Veld | Invoer | Tekst |
|---|---|---|
| Soort organisatie | keuze uit Gemeente, Leverancier, Samenwerking, Community, Koepelorganisatie | *Uitleg:* Vereniging, stichting en gemeenschappelijke regeling zijn rechtsvormen, geen soort organisatie. Kies wat je organisatie vertegenwoordigt, meestal een community of samenwerking.<br>*Gemeente:* Een Nederlandse gemeente.<br>*Leverancier:* Een bedrijf dat software of diensten levert.<br>*Samenwerking:* Een samenwerkingsverband van gemeenten, bijvoorbeeld voor ICT of belastingen.<br>*Community:* Een groep organisaties die samen software ontwikkelt of beheert. Een community hoeft geen rechtspersoon te zijn.<br>*Koepelorganisatie:* Een organisatie die de belangen van gemeenten vertegenwoordigt, zoals VNG. |
| Wat doet je organisatie in de catalogus? *(model: Deelname)* | keuze uit Aanbieder, Afnemer (meer dan één) | Je kunt beide kiezen. *Uitleg:* Bij een koepelorganisatie mag je dit leeg laten.<br>*Aanbieder:* Je organisatie biedt software of diensten aan.<br>*Afnemer:* Je organisatie registreert welke software zij gebruikt. |
| Organisatienaam | tekst | De naam waaronder je organisatie bekendstaat. |
| Registratiestatus | keuze uit Registratiestatus | *Uitleg per waarde:* [Registratiestatus](#registratiestatus) |
| Reden van Inactief (niet verplicht) | tekst | Waarom deze organisatie niet meer deelneemt. Alleen VNG ziet dit. *Uitleg:* Verplicht bij Inactief; bij een andere registratiestatus is het veld er niet. |
| Contactgegevens: Website | URL | Bijvoorbeeld www.voorbeeld.nl. |
| Contactgegevens: Algemeen e-mailadres | e-mailadres | Een adres van de organisatie, niet van een persoon, bijvoorbeeld info@voorbeeld.nl. |
| Algemeen telefoonnummer (niet verplicht) *(model: Contactgegevens: Telefoonnummer)* | telefoonnummer | |
| Korte beschrijving (niet verplicht) | tekst | Beschrijf kort wat je organisatie doet; deze tekst verschijnt in zoekresultaten. |
| Lange beschrijving (niet verplicht) | tekst | Geef meer informatie over je organisatie; deze tekst verschijnt op de organisatiepagina. |
| Logo (niet verplicht) | document | PNG, JPG of WebP, maximaal 2 MB. |
| Registraties (niet verplicht) *(model: Heeft geregistreerd)* | keuze uit Applicatie of systeemsoftware (meer dan één) | |
| Registraties (niet verplicht) *(model: Heeft geregistreerd)* | keuze uit Dienst (meer dan één) | |
| Registraties (niet verplicht) *(model: Heeft geregistreerd)* | keuze uit Koppeling (meer dan één) | |
| Registraties (niet verplicht) *(model: Heeft geregistreerd)* | keuze uit Gebruik (meer dan één) | |
| Registraties (niet verplicht) *(model: Heeft geregistreerd)* | keuze uit Aanbieder (meer dan één) | |
| Contactpersonen organisatie (niet verplicht) *(model: Heeft contactpersoon)* | keuze uit Gebruiker (meer dan één) | Personen die vragen over je organisatie kunnen beantwoorden. *Uitleg:* Minstens één, behalve zolang een derde de gegevens van de organisatie bijhoudt. |
| Gebruikers (niet verplicht) *(model: Heeft account)* | keuze uit Gebruiker (meer dan één) | *Uitleg:* De gebruikers die toegang hebben tot deze organisatie in de catalogus. |
| Documenten (niet verplicht) *(model: Heeft document)* | keuze uit Document (meer dan één) | |

### Gemeente

| Veld | Invoer | Tekst |
|---|---|---|
| Gemeentecode (CBS) *(model: CBS-nummer)* | tekst | Vier cijfers, bijvoorbeeld 0344 voor Utrecht. |
| Gebruik via samenwerking (niet verplicht) *(model: Heeft gebruik via samenwerking)* | keuze uit Gebruik (meer dan één) | |
| Gaat op in (niet verplicht) | keuze uit Gemeente (meer dan één) | *Uitleg:* De nieuwe gemeente waarin deze gemeente bij een herindeling opgaat. |
| Gaat op in: Ingangsdatum van de herindeling *(model: Gaat op in: Ingangsdatum)* | datum | |
| Ontstaat uit (niet verplicht) | keuze uit Gemeente (meer dan één) | *Uitleg:* De gemeenten die bij een herindeling in deze gemeente opgaan. |
| Samenwerkingen (niet verplicht) *(model: Is deelnemer van)* | keuze uit Samenwerking (meer dan één) | |
| Communities (niet verplicht) *(model: Is lid van)* | keuze uit Community (meer dan één) | |

### Leverancier

| Veld | Invoer | Tekst |
|---|---|---|
| Communities (niet verplicht) *(model: Is lid van)* | keuze uit Community (meer dan één) | |

### Samenwerking

| Veld | Invoer | Tekst |
|---|---|---|
| Soort samenwerking *(model: Samenwerkingtype)* | keuze uit Samenwerkingtype | *Uitleg per waarde:* [Samenwerkingtype](#samenwerkingtype) |
| Deelnemende gemeenten (niet verplicht) *(model: Heeft deelnemer)* | keuze uit Gemeente (meer dan één) | |
| Communities (niet verplicht) *(model: Is lid van)* | keuze uit Community (meer dan één) | |

### Community

| Veld | Invoer | Tekst |
|---|---|---|
| Leden (niet verplicht) *(model: Heeft lid)* | keuze uit Gemeente (meer dan één) | |
| Leden (niet verplicht) *(model: Heeft lid)* | keuze uit Leverancier (meer dan één) | |
| Leden (niet verplicht) *(model: Heeft lid)* | keuze uit Samenwerking (meer dan één) | |

### Aanbieder

| Veld | Invoer | Tekst |
|---|---|---|
| Gegevens bijgehouden door *(model: Registratiebeheerder)* | keuze uit Registratiebeheerder | *Uitleg:* Wie deze gegevens bijhoudt. *Uitleg per waarde:* [Registratiebeheerder](#registratiebeheerder) |
| Naam van de pagina (niet verplicht) *(model: Ondersteunende pagina: Linknaam)* | tekst (meer dan één) | Bijvoorbeeld Supportportaal of Handleiding. |
| Adres van de pagina (niet verplicht) *(model: Ondersteunende pagina: Link-URL)* | URL (meer dan één) | |
| Applicaties en systeemsoftware (niet verplicht) *(model: Is eigenaar van)* | keuze uit Applicatie of systeemsoftware (meer dan één) | |
| Diensten (niet verplicht) *(model: Is eigenaar van)* | keuze uit Dienst (meer dan één) | |
| Ondersteunde koppelingen (niet verplicht) *(model: Geeft ondersteuning aan)* | keuze uit Koppeling (meer dan één) | *Uitleg:* Per aanbieder of en hoe die de koppeling ondersteunt: werkt zij nu, en blijft zij werken bij nieuwe releases van de software aan beide kanten en nieuwe versies van standaarden. |
| Ondersteunde koppelingen: Ondersteuningsniveau *(model: Geeft ondersteuning aan: Ondersteuningsniveau)* | keuze uit Ondersteuningsniveau | Kies hoe je de koppeling ondersteunt. *Uitleg per waarde:* [Ondersteuningsniveau](#ondersteuningsniveau) |
| Ondersteunde koppelingen: Bevestigd op (niet verplicht) *(model: Geeft ondersteuning aan: Datum bevestiging)* | datum | *Uitleg:* Wanneer de aanbieder voor het laatst bevestigde dat de koppeling werkt. |
| Ondersteunde koppelingen: Toelichting op de ondersteuning (niet verplicht) *(model: Geeft ondersteuning aan: Toelichting)* | tekst | |
| Biedt aan voor (verplicht nog niet beslist) | keuze uit Sector (meer dan één) | |
| Geregistreerd door (niet verplicht) *(model: Is geregistreerd door)* | keuze uit Organisatie | |
| Overeenkomsten (niet verplicht) *(model: Sluit)* | keuze uit Overeenkomst (meer dan één) | |

### Afnemer

| Veld | Invoer | Tekst |
|---|---|---|
| Gebruik (niet verplicht) *(model: Registreert)* | keuze uit Gebruik (meer dan één) | |
| Overeenkomsten (niet verplicht) *(model: Sluit)* | keuze uit Overeenkomst (meer dan één) | |

### Sector

| Veld | Invoer | Tekst |
|---|---|---|
| Sectornaam | tekst | |
| Heeft aanbieder (niet verplicht) | keuze uit Aanbieder (meer dan één) | |
| Heeft referentiearchitectuur (niet verplicht) | keuze uit Referentiearchitectuur (meer dan één) | |

## Toegangsbeveiliging

### Gebruiker *(model: Gebruikersaccount)*

| Veld | Invoer | Tekst |
|---|---|---|
| Naam: Voornaam (niet verplicht) | tekst | |
| Naam: Tussenvoegsel (niet verplicht) | tekst | |
| Naam: Achternaam (niet verplicht) | tekst | |
| E-mailadres | e-mailadres | Je persoonlijke werkadres waarmee je inlogt. |
| Telefoonnummer (niet verplicht) | telefoonnummer | |
| Status van het account *(model: Accountstatus)* | keuze uit Accountstatus | *Uitleg per waarde:* [Accountstatus](#accountstatus) |
| Contactpersoon voor (niet verplicht) *(model: Is contactpersoon voor)* | keuze uit Applicatie of systeemsoftware (meer dan één) | |
| Contactpersoon voor (niet verplicht) *(model: Is contactpersoon voor)* | keuze uit Dienst (meer dan één) | |
| Contactpersoon voor (niet verplicht) *(model: Is contactpersoon voor)* | keuze uit Gebruik (meer dan één) | |
| Contactpersoon voor (niet verplicht) *(model: Is contactpersoon voor)* | keuze uit Organisatie (meer dan één) | *Uitleg:* Waarvoor deze persoon contactpersoon is. |
| Organisaties *(model: Is gekoppeld aan)* | keuze uit Organisatie (meer dan één) | *Uitleg:* De organisaties waarvoor deze gebruiker toegang heeft. |
| Organisaties: Rollen *(model: Is gekoppeld aan: Gebruikersrol)* | keuze uit Gebruikersrol (meer dan één) | Kies één of meer rollen bij deze organisatie. *Uitleg per waarde:* [Gebruikersrol](#gebruikersrol) |
| Organisaties: Functie (niet verplicht) *(model: Is gekoppeld aan: Functie)* | tekst | De functie bij deze organisatie, bijvoorbeeld informatiemanager. |

## Documentatie

### Document

| Veld | Invoer | Tekst |
|---|---|---|
| Soort document *(model: Documenttype)* | keuze uit Documenttype | *Uitleg per waarde:* [Documenttype](#documenttype) |
| Documentnaam | tekst | Bijvoorbeeld DPIA zaaksysteem 2025. |
| Toelichting (niet verplicht) | tekst | Beschrijf waar het document over gaat als dat niet uit de naam blijkt. |
| Datum van het document (niet verplicht) *(model: Documentdatum)* | datum | |
| Auteur (niet verplicht) | tekst | |
| Link (niet verplicht) | URL | Geef een link of voeg een bestand toe. |
| Bestand (niet verplicht) | document | |
| Delen met andere afnemers? (niet verplicht) *(model: Gedeeld)* | ja/nee | |
| Gaat over (niet verplicht) | keuze uit Ondersteunde standaard | |
| Gaat over (niet verplicht) | keuze uit Dienst | |
| Gaat over (niet verplicht) | keuze uit Gebruik | |
| Gaat over (niet verplicht) | keuze uit Organisatie | |
| Gaat over (niet verplicht) | keuze uit Applicatie of systeemsoftware | |

### Overeenkomst

| Veld | Invoer | Tekst |
|---|---|---|
| Soort overeenkomst *(model: Overeenkomsttype)* | keuze uit Overeenkomsttype | *Uitleg per waarde:* [Overeenkomsttype](#overeenkomsttype) |
| Looptijd: Ingangsdatum | datum | |
| Looptijd: Afloopdatum (niet verplicht) | datum | |
| Prijs: Eenmalige kosten (niet verplicht) | bedrag | |
| Prijs: Jaarlijkse kosten (niet verplicht) | bedrag | |
| Verlengingsopties (niet verplicht) | tekst | Bijvoorbeeld: twee keer stilzwijgend met een jaar verlengen. |
| Overeenkomstnaam | tekst | Een herkenbare naam voor de overeenkomst, ook als deze voor meerdere applicaties geldt. |
| Kenmerk | tekst | Bijvoorbeeld het nummer uit je contractregister of zaaksysteem. |
| Status van de overeenkomst *(model: Overeenkomststatus)* | keuze uit Overeenkomststatus | *Uitleg per waarde:* [Overeenkomststatus](#overeenkomststatus) |
| Datum ondertekening (verplicht behalve bij In voorbereiding) | datum | |
| Volgende beoordelingsdatum (niet verplicht) | datum | Wanneer je organisatie wil nagaan of de afspraken nog kloppen. |
| Ondertekende overeenkomst: Link (niet verplicht) | URL | Geef een link of voeg een bestand toe. |
| Ondertekende overeenkomst: Bestand (niet verplicht) | document | |
| Delen met andere afnemers? *(model: Gedeeld)* | ja/nee | |
| Gebruik *(model: Betreft)* | keuze uit Gebruik (meer dan één) | Kies het gebruik waarvoor de overeenkomst geldt. |
| Aanbieder *(model: Is gesloten door)* | keuze uit Aanbieder | |
| Afnemer *(model: Is gesloten door)* | keuze uit Afnemer | |

## Referentiearchitectuur

### Referentiearchitectuur

| Veld | Invoer | Tekst |
|---|---|---|
| Referentiearchitectuurnaam | tekst | |
| Release: Versie | tekst | |
| Release: Datum | datum | |
| Bevat (niet verplicht) | keuze uit GEMMA-concept (meer dan één) | |
| Behoort tot | keuze uit Sector | |
| Bevat (niet verplicht) | keuze uit GEMMA-domein (meer dan één) | |

### GEMMA-concept *(model: Referentieconcept)*

| Veld | Invoer | Tekst |
|---|---|---|
| Soort referentieconcept (niet verplicht) | keuze uit Referentiecomponent, Technologiecomponent, Bedrijfsobject, Standaard, Standaardversie, Buitengemeentelijke voorziening | *Uitleg:* <br>*Buitengemeentelijke voorziening:* Een voorziening buiten de gemeente, zoals de BRP of de BAG. |
| Conceptnaam | tekst | |
| Definitie (niet verplicht) | tekst | |
| Toelichting (niet verplicht) | tekst | |
| Status in de GEMMA (niet verplicht) *(model: Architectuurstatus)* | keuze uit Architectuurstatus | *Uitleg per waarde:* [Architectuurstatus](#architectuurstatus) |
| Pagina op GEMMA Online *(model: Externe URL)* | URL | |
| Applicatieservice (niet verplicht) | keuze uit Applicatieservice (meer dan één) | |
| Bedrijfsfunctie (niet verplicht) | keuze uit Bedrijfsfunctie (meer dan één) | |
| Doelgroep (niet verplicht) | keuze uit Doelgroep (meer dan één) | |
| Gebruik door afnemers (niet verplicht) *(model: Heeft gebruik)* | keuze uit Gebruik (meer dan één) | *Uitleg:* Het gebruik door afnemers van software hiervoor, applicaties bij een referentiecomponent en systeemsoftware bij een technologiecomponent. |
| Is afkomstig uit | keuze uit Referentiearchitectuur | |
| GEMMA-domeinen (niet verplicht) *(model: Is ingedeeld in)* | keuze uit GEMMA-domein (meer dan één) | |

### Referentiecomponent

| Veld | Invoer | Tekst |
|---|---|---|
| BIV-referentie: Beschikbaarheid (niet verplicht) | keuze uit BIV-niveau | *Uitleg:* De referentiewaarde van de GEMMA: het startpunt voor de eigen inschatting van een afnemer. *Uitleg per waarde:* [BIV-niveau](#biv-niveau) |
| BIV-referentie: Reden: Beschikbaarheid (niet verplicht) | tekst | |
| BIV-referentie: Integriteit (niet verplicht) | keuze uit BIV-niveau | *Uitleg:* De referentiewaarde van de GEMMA: het startpunt voor de eigen inschatting van een afnemer. *Uitleg per waarde:* [BIV-niveau](#biv-niveau) |
| BIV-referentie: Reden: Integriteit (niet verplicht) | tekst | |
| BIV-referentie: Vertrouwelijkheid (niet verplicht) | keuze uit BIV-niveau | *Uitleg:* De referentiewaarde van de GEMMA: het startpunt voor de eigen inschatting van een afnemer. *Uitleg per waarde:* [BIV-niveau](#biv-niveau) |
| BIV-referentie: Reden: Vertrouwelijkheid (niet verplicht) | tekst | |
| Geschikte applicaties (niet verplicht) *(model: Heeft geschikte applicatie)* | keuze uit Applicatie (meer dan één) | *Uitleg:* Een referentiecomponent beschrijft een soort applicatie in de GEMMA, zoals een zaaksysteem. |
| Gevraagde standaarden (niet verplicht) *(model: Vraagt)* | keuze uit Standaard (meer dan één) | |
| Gevraagde standaarden: Verplicht of aanbevolen *(model: Vraagt: Verbindingsrol)* | keuze uit Verbindingsrol | *Uitleg per waarde:* [Verbindingsrol](#verbindingsrol) |

### Technologiecomponent

| Veld | Invoer | Tekst |
|---|---|---|
| Geschikte systeemsoftware (niet verplicht) *(model: Heeft geschikte systeemsoftware)* | keuze uit Systeemsoftware (meer dan één) | |

### Bedrijfsobject

| Veld | Invoer | Tekst |
|---|---|---|
| Applicaties (niet verplicht) *(model: Wordt beheerd of geraadpleegd door)* | keuze uit Applicatie (meer dan één) | *Uitleg:* Een bedrijfsobject is in de GEMMA een soort gegevens, zoals Zaak of Natuurlijk persoon. |
| Uitgewisseld in koppelingen (niet verplicht) *(model: Wordt uitgewisseld door)* | keuze uit Koppeling (meer dan één) | |

### Standaard

| Veld | Invoer | Tekst |
|---|---|---|
| Beheerder (niet verplicht) | tekst | |
| Website van de standaard (niet verplicht) *(model: URL)* | URL | |
| Hoe naleving wordt getoetst (niet verplicht) *(model: Compliancy: Toetsing)* | tekst | |
| Link naar de toetsvoorziening (niet verplicht) *(model: Compliancy: Toetsing-URL)* | URL | |
| Buitengemeentelijke voorzieningen (niet verplicht) *(model: Wordt gerealiseerd door)* | keuze uit Buitengemeentelijke voorziening (meer dan één) | |
| Gevraagd door referentiecomponenten (niet verplicht) *(model: Wordt gevraagd door)* | keuze uit Referentiecomponent (meer dan één) | |
| Versies *(model: Heeft versie)* | keuze uit Standaardversie (meer dan één) | |

### Standaardversie

| Veld | Invoer | Tekst |
|---|---|---|
| Versie *(model: Versieaanduiding)* | tekst | |
| Status van de standaardversie *(model: Beheerstatus)* | keuze uit Beheerstatus | *Uitleg per waarde:* [Beheerstatus](#beheerstatus) |
| Heeft compliancy (niet verplicht) | keuze uit Ondersteunde standaard (meer dan één) | |
| Ondersteund in aansluitingen (niet verplicht) *(model: Wordt ondersteund door)* | keuze uit Aansluiting (meer dan één) | |
| Gebruikt in koppelingen (niet verplicht) *(model: Wordt geïmplementeerd door)* | keuze uit Gebruik (meer dan één) | |
| Versie van *(model: Is versie van)* | keuze uit Standaard | |

### Buitengemeentelijke voorziening

| Veld | Invoer | Tekst |
|---|---|---|
| Koppelingen met applicaties (niet verplicht) *(model: Heeft externe koppeling met)* | keuze uit Applicatie (meer dan één) | |
| Standaarden (niet verplicht) *(model: Realiseert)* | keuze uit Standaard (meer dan één) | |

### GEMMA-domein

| Veld | Invoer | Tekst |
|---|---|---|
| Domeinnaam | tekst | |
| Is afkomstig uit | keuze uit Referentiearchitectuur | |
| GEMMA-concepten (niet verplicht) *(model: Omvat)* | keuze uit GEMMA-concept (meer dan één) | |

## Waarden

### Accountstatus

| Waarde | Aanvullende uitleg |
|---|---|
| Uitgenodigd | Het account is aangemaakt, maar nog niet geactiveerd. |
| Actief | Je kunt inloggen en de catalogus gebruiken. |
| Geblokkeerd | VNG heeft het account geblokkeerd. |

### Architectuurstatus

| Waarde | Aanvullende uitleg |
|---|---|
| In ontwikkeling | Nog geen vastgesteld onderdeel van de GEMMA. |
| In gebruik | Vastgesteld en actueel onderdeel van de GEMMA. |
| Einde ondersteuning | Wordt niet meer aanbevolen. |

### Beheerstatus

| Waarde | Aanvullende uitleg |
|---|---|
| In ontwikkeling | Nog niet vastgesteld. |
| In gebruik | Geldende versie. |
| Einde ondersteuning | De versie geldt nog, maar wordt niet meer onderhouden. |
| Teruggetrokken | De versie geldt niet meer. |

### Bevestigingsstatus

| Waarde | Aanvullende uitleg |
|---|---|
| Voorgesteld | Een aanbieder stelde dit gebruik voor; je organisatie heeft het nog niet bevestigd. |
| Bevestigd | Je organisatie heeft het gebruik bevestigd; het telt mee. |
| Afgewezen | Je organisatie heeft het voorgestelde gebruik afgewezen. |

### BIV-niveau

| Waarde | Aanvullende uitleg |
|---|---|
| Laag | Een verstoring of fout heeft beperkte gevolgen. |
| Midden | Een verstoring of fout heeft merkbare gevolgen. |
| Hoog | Een verstoring of fout heeft ernstige gevolgen. |

### Cloud dienstverleningsmodel

| Waarde | Aanvullende uitleg |
|---|---|
| On-premises (self managed) | De afnemer installeert en beheert de software op eigen servers. |
| IaaS | De software draait op gehuurde servers in de cloud; de afnemer beheert de rest. |
| PaaS | De aanbieder van de cloud beheert de servers en het platform, zoals een database; de afnemer beheert de software die erop draait. |
| SaaS | De aanbieder levert de software als dienst; de afnemer gebruikt haar via internet. |

### Diensttype

| Waarde | Aanvullende uitleg |
|---|---|
| Functioneel beheer | Beheer van de inrichting en het gebruik van de software. |
| Applicatiebeheer | Beheer van de software zelf: installatie, updates en configuratie. |
| Technisch beheer | Beheer van de techniek waarop de software draait. |
| Implementatieondersteuning | Hulp bij het invoeren van de software. |
| Opleidingen | Trainingen voor gebruikers of beheerders. |
| Licentiereseller | Verkoop van licenties van een andere aanbieder. |
| Informatiebeveiliging | Diensten om de software en gegevens te beveiligen. |
| Helpdesk en support | Hulp bij vragen en storingen. |
| Advies | Advies over de software, bijvoorbeeld over de inrichting of een aanbesteding. |

### Documenttype

| Waarde | Aanvullende uitleg |
|---|---|
| Testrapport | Een rapport dat aantoont dat de software een standaardversie ondersteunt. |

### Gebruikersrol

| Waarde | Aanvullende uitleg |
|---|---|
| Aanbod-beheerder | Beheert aanbod- en organisatiegegevens. |
| Gebruik-beheerder | Registreert en beheert gebruik. |
| Gebruik-raadpleger | Bekijkt geregistreerd gebruik. |
| Functioneel beheerder | Beheert de catalogus namens VNG. |
| VNG-raadpleger | Bekijkt organisatiegegevens namens VNG. |

### Gebruiksstatus

| Waarde | Aanvullende uitleg |
|---|---|
| Gepland | Nog niet in gebruik. |
| In gebruik | Je organisatie gebruikt het. |
| Niet meer in gebruik | Je organisatie gebruikt het niet meer, of stopt op de datum die je invult. |

### Hostinglocatie

| Waarde | Aanvullende uitleg |
|---|---|
| Nederland | In een datacenter in Nederland. |
| Ander EU-land | In een datacenter in een ander land van de EU. |
| Verenigde Staten | In een datacenter in de Verenigde Staten. |
| Ander land buiten de EU | In een datacenter buiten de EU, niet in de Verenigde Staten. |

### Jurisdictie

| Waarde | Aanvullende uitleg |
|---|---|
| Nederlands recht | De gegevens vallen onder het recht van Nederland. |
| Recht van een ander EU-land | De gegevens vallen onder het recht van een ander land van de EU. |
| Amerikaans recht | De gegevens vallen onder het recht van de Verenigde Staten, ook als ze in de EU worden gehost. |
| Ander recht buiten de EU | De gegevens vallen onder het recht van een land buiten de EU, niet de Verenigde Staten. |

### Kant

| Waarde | Aanvullende uitleg |
|---|---|
| Links | De aansluiting geldt voor de linker kant van de koppeling. |
| Rechts | De aansluiting geldt voor de rechter kant van de koppeling. |
| Beide | De aansluiting geldt voor beide kanten, omdat er geen intermediair is. |

### Koppelingstatus

| Waarde | Aanvullende uitleg |
|---|---|
| In gebruik | Minstens één afnemer gebruikt de koppeling. |
| Aangeboden | Een aanbieder biedt de koppeling aan. |

### Leverbaarheid

| Waarde | Aanvullende uitleg |
|---|---|
| Leverbaar | Je kunt deze software of dienst nieuw afnemen. |
| Niet meer leverbaar | Nieuwe klanten kunnen deze software of dienst niet meer afnemen. Neem je haar al af, dan kan je gebruik doorgaan. Of je voor software nog ondersteuning krijgt, zie je bij je versie. |

### Licentie

| Waarde | Aanvullende uitleg |
|---|---|
| MIT | Een ruime open-sourcelicentie: hergebruik mag, ook in gesloten software. |
| GPL | Een open-sourcelicentie waarbij afgeleide software ook onder de GPL valt. |
| Apache | Een ruime open-sourcelicentie met afspraken over octrooien. |
| BSD | Een ruime open-sourcelicentie: hergebruik mag, met naamsvermelding. |
| EUPL | De open-sourcelicentie van de Europese Unie, geschikt voor overheden. |

### Licentievorm

| Waarde | Aanvullende uitleg |
|---|---|
| Open source | De broncode is openbaar en mag onder de licentievoorwaarden worden hergebruikt. |
| Gesloten | De broncode is niet openbaar; gebruik mag volgens de voorwaarden van de aanbieder. |

### Ondersteuningsniveau

| Waarde | Aanvullende uitleg |
|---|---|
| Niet ondersteund | De aanbieder kent de koppeling, maar werkt er niet aan mee. |
| Werkt nu | De aanbieder bevestigde op de getoonde datum dat de koppeling werkt; over latere releases zegt hij niets. |
| Onderdeel van het product | De aanbieder onderhoudt de koppeling als deel van zijn product. Hij test haar bij elke release, neemt meldingen erover aan en kondigt wijzigingen die haar raken vooraf aan. |

### Ondersteuningsstatus

| Waarde | Aanvullende uitleg |
|---|---|
| Ondersteund | De aanbieder onderhoudt deze versie. |
| Einde ondersteuning | De aanbieder onderhoudt deze versie niet meer. |

### Overeenkomststatus

| Waarde | Aanvullende uitleg |
|---|---|
| In voorbereiding | De overeenkomst is nog niet ondertekend. |
| Van kracht | De overeenkomst is ondertekend en geldt. |
| Beëindigd | De overeenkomst geldt niet meer. |

### Overeenkomsttype

| Waarde | Aanvullende uitleg |
|---|---|
| Gebruiksrecht | Het recht om de software te gebruiken, zoals een licentie. |
| Abonnement | Een doorlopende afname tegen een vast bedrag per periode. |
| Verwerkersovereenkomst | Afspraken over de verwerking van persoonsgegevens: je organisatie is de verwerkingsverantwoordelijke, de aanbieder de verwerker. |
| Dienstverleningsovereenkomst | Afspraken over een dienst, zoals beheer of hosting. |

### Protocol

| Waarde | Aanvullende uitleg |
|---|---|
| File-transfer | Gegevens gaan als bestand van de ene naar de andere kant. |
| API | Gegevens gaan via een programmeerinterface, zoals een REST-API. |
| Webservice | Gegevens gaan via berichten over het web, zoals SOAP of Digikoppeling. |
| Message queue | Gegevens gaan als berichten via een wachtrij. |
| Databasekoppeling | De ene kant leest of schrijft rechtstreeks in de database van de andere. |

### Registratiebeheerder

| Waarde | Aanvullende uitleg |
|---|---|
| Aanbieder | De aanbieder houdt de gegevens zelf bij; bij een koppeling de aanbieders die haar ondersteunen. |
| Derde | Een andere organisatie heeft de gegevens geregistreerd en houdt ze bij, tot de aanbieder ze overneemt. |
| VNG | VNG houdt de gegevens bij, bijvoorbeeld omdat de aanbieder niet meer deelneemt. |
| Afnemer | Een afnemer heeft de koppeling geregistreerd en houdt haar bij, zolang geen aanbieder haar ondersteunt. |

### Registratiestatus

| Waarde | Aanvullende uitleg |
|---|---|
| Ter beoordeling | Je aanmelding wacht op beoordeling door VNG. |
| Actief | Je organisatie neemt deel aan de catalogus. |
| Inactief | Je organisatie neemt niet meer deel; de gegevens blijven bewaard. |

### Richting gegevensuitwisseling

| Waarde | Aanvullende uitleg |
|---|---|
| Rechts | Gegevens gaan van de linker naar de rechter kant. |
| Links | Gegevens gaan van de rechter naar de linker kant. |
| Links en rechts | Gegevens gaan in beide richtingen. |

### Samenwerkingtype

| Waarde | Aanvullende uitleg |
|---|---|
| Belastingsamenwerking | Gemeenten die samen belastingen heffen en innen. |
| ICT-samenwerking | Gemeenten die samen ICT inkopen of beheren, zoals Dimpact. |
| Omgevingsdienst | Een dienst die voor gemeenten vergunningen, toezicht en handhaving uitvoert. |
| Sociaal domein | Gemeenten die samen taken in het sociaal domein uitvoeren, zoals jeugdzorg of werk en inkomen. |
| Archiefdienst | Een regionale dienst die de archieven van gemeenten beheert. |
| Ambtelijke fusie | Zelfstandige gemeenten met samen één ambtelijke organisatie. |
| Meerdere domeinen | Gemeenten die op meer dan één gebied samenwerken. |

### Verbindingsrol

| Waarde | Aanvullende uitleg |
|---|---|
| Verplicht | De GEMMA verplicht deze standaard voor dit soort applicatie. |
| Aanbevolen | De GEMMA raadt deze standaard aan voor dit soort applicatie. |

### Versiestatus

| Waarde | Aanvullende uitleg |
|---|---|
| Gepland | Je organisatie stapt over op deze versie. |
| In productie | Je organisatie gebruikt deze versie. |
| Uit te faseren | Je organisatie gebruikt deze versie nog, maar stapt ervan af. |
| Uitgefaseerd | Je organisatie gebruikt deze versie niet meer. |
