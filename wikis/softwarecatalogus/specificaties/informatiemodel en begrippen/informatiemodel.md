---
id: informatiemodel
type: specificaties
bijgewerkt: 2026-12-10
---

<!-- Gegenereerd uit werkwijze/informatiemodel/*.yaml met tools/informatiemodel.py render; niet met de hand bewerken. -->

# GIV-Gemeenten

Het GIV-Gemeenten is het conceptueel informatiemodel (MIM niveau 2) van hoe gemeenten de Softwarecatalogus gebruiken: objecttypen, specialisaties, relaties, attributen, waardenlijsten en regels, in de termen van de gebruiker; die termen zijn de labels en teksten van de catalogus. Het legt vast wat de bronnen en de besluiten zeggen, en is de bron voor de structuur; het [Archi-model Softwarecatalogus](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) is een bron en wordt niet meer bijgehouden. Het [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) is het vastgestelde alliantiemodel en verandert niet; de afbeelding van elk element op het GIV, en wat de vastlegging nodig heeft (formaat, lengte, codes, identificatie), staan op de pagina [Vastlegging](vastlegging.md). De opdrachtnemer maakt het logisch model en zet het GIV-Gemeenten om naar het GIV ([API en informatiemodel 93](api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel)) (besluiten van de redacteur, 2026-12-03 en 2026-12-10).

Waar het model geen definitie geeft, komt die uit een document, het GIV of het PvE; een definitie zonder citaat is *afgeleid*, met de redenering. Begrippen die geen deel zijn van het informatiemodel (rollen als personen, handelingen, schermen, migratie en API's) staan in [Begrippen](begrippen.md). Buiten het model vallen het ingelezen ArchiMate-model zelf (views en hun eigenschappen), content en configuratie, logging en gebeurtenissen, authenticatie, identificatie en historie, en de vaste eigenschappen van een exportbestand ([API en informatiemodel 93](api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel)).

Een plaat per informatiedomein toont de structuur; de overzichtsplaat toont de samenhang tussen de domeinen, zonder attributen. Per domein heeft elke entiteit en specialisatie een eigen kop, met de definitie, een tabel met de attributen in alfabetische volgorde en de regels die erbij horen; daarna volgen de relaties en de waardenlijsten, elk in een alfabetische tabel, met de waarden van een lijst direct onder de lijst. Soort: *entiteit*, *specialisatie* (van een entiteit, met de naam van de keuze, disjunct of overlappend, en volledig of niet), *relatie*, *gegeven* (nog niet ingedeeld), *waardenlijst*, *waarde* (van een waardenlijst) of *regel* (genummerd, bij een entiteit of specialisatie). Een relatie leest als zin in beide richtingen, met de kardinaliteit bij elk uiteinde. Type van een attribuut: tekst, getal, bedrag, datum, ja/nee, URL, e-mailadres, telefoonnummer, document of waardenlijst. Kardinaliteit: `1` precies één, `0..1` optioneel, `1..*` een of meer, `0..*` nul of meer; `?` is de kant die nog niet is beslist (`?..1`). *Open* betekent: nog niet beslist. Verplicht geldt voor de eindtoestand.

![Overzicht van het GIV-Gemeenten](platen/overzicht.svg)

## Organisatie

Drie onderscheidingen zijn de sleutel (besluiten van de redacteur, 2026-12-01, 2026-12-02 en 2026-12-10): de **soort organisatie** (gemeente, leverancier, samenwerking, community, koepelorganisatie) bepaalt welke gegevens een organisatie mag inzien, de **deelname** (aanbieder, afnemer) welke functie zij in de catalogus vervult, de **gebruikersrol** welke rechten een gebruiker binnen de organisatie heeft. Toegangsrechten worden primair bepaald door de soort van de organisatie waaraan het account is gekoppeld; elke accountkoppeling geeft de inzage van die soort, en de inzage en de rechten volgen de actieve organisatie. Het PvE haalt deze onderscheidingen door elkaar: het noemt de persoon naar zijn gebruikersrol (aanbod-beheerder) en de organisatie naar haar soort (Leverancier). Zo is een *aanbod-beheerder* een persoon met een gebruikersrol bij een *aanbieder*, en is niet elke aanbieder een *leverancier*.

![Plaat van Organisatie](platen/organisatie.svg)

### Organisatie

*Entiteit.* "Rechtspersoon die diensten of applicaties aanbiedt of gebruikt. Uitzondering is de community, dit hoeft geen rechtspersoon". Is van precies één soort, en aanbieder, afnemer of beide (R2).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Organisatie; [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Contactgegevens: Algemeen e-mailadres | Algemeen contactadres; vervangt het aanspreekpunt niet. De contactgegevens van de organisatie zijn niet de contactpersoon van software, een dienst of een gebruik. *Andere termen:* Archi-model: Contactgegevens organisatie | e-mailadres, 1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie) |
| Contactgegevens: Telefoonnummer | Algemeen telefoonnummer. *Andere termen:* Document Registratie: geen telefoonnummer | telefoonnummer, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie); besluit van de product owner, 2026-12-08 (kardinaliteit) |
| Contactgegevens: Website | Website van de organisatie. | URL, 1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie) |
| Korte beschrijving | Beschrijving van de organisatie in een paar zinnen, voor overzichten en zoekresultaten. *Andere termen:* Document Registratie: Beschrijving | tekst, 0..1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie) |
| Lange beschrijving | Uitgebreide beschrijving van de organisatie. | tekst, 0..1 | [#66](../../bronduidingen/issues/66.md) r8, r18; [Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie) |
| Logo | Logo van de organisatie. | document, 0..1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [Organisatie 68](../eisen/organisatie.md#68-overzicht-van-aanbieders) |
| Organisatienaam | Naam waaronder de organisatie herkenbaar is in de catalogus. | tekst, 1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Registratiestatus | Status van de deelname aan de catalogus. *Andere termen:* Archi-model: ontbreekt | waardenlijst Registratiestatus, 1 | [document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §8; [Organisatie 64](../eisen/organisatie.md#64-aanmeldingen-beoordelen-en-activeren) |

#### Regels

| Regel | Definitie | Bron |
|---|---|---|
| R1: Een afnemer is een gemeente of een samenwerking | Een leverancier, community of koepelorganisatie kan aanbieder zijn, geen afnemer. | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3; besluiten van de redacteur, 2026-12-01 (regel) en 2026-12-10 (een regel, geen tussenbegrip) |
| R2: Elke organisatie behalve een koepelorganisatie is aanbieder, afnemer of beide | Een koepelorganisatie kan aanbieder zijn, maar hoeft niet. | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3, §4; besluit van de redacteur, 2026-12-02 (koepelorganisatie) |

### Gemeente

*Specialisatie.* Organisatie van een gemeente; neemt deel als afnemer, aanbieder of beide.

Specialisatie van Organisatie in de keuze *soort organisatie* (disjunct en volledig).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §2

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| CBS-nummer | Het nummer van de gemeente bij het CBS; een bewuste uitzondering op "geen KvK-nummer of ander extern nummer". | tekst, 1 | [Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md); besluit van de redacteur, 2026-12-02 ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)); besluiten van de redacteur, 2026-12-03 en 2026-12-10 (kardinaliteit, bij Gemeente) |

### Leverancier

*Specialisatie.* Bedrijf dat softwareproducten of diensten aanbiedt. Een soort organisatie, geen deelname: ook een gemeente of community kan aanbieder zijn.

Specialisatie van Organisatie in de keuze *soort organisatie* (disjunct en volledig).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §2

Andere termen: Niet: *Leveranciersorganisatie* in het GIV; dat is Aanbieder

### Samenwerking

*Specialisatie.* Gemeentelijke samenwerkingsorganisatie die voor haar gezamenlijke bedrijfsvoering of dienstverlening deelneemt, zoals een gezamenlijke ICT-organisatie. Voorbeeld: Dimpact (Coöperatie Dimpact U.A.), een coöperatieve vereniging van 45 gemeenten die samen hun digitale dienstverlening verbeteren; Dimpact ontwikkelt en biedt oplossingen aan, zoals iBurgerzaken, Open Online en Open Formulieren, en is daarmee een samenwerking die aanbieder is.

Specialisatie van Organisatie in de keuze *soort organisatie* (disjunct en volledig).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §2; redacteur, 2026-12-01 (Dimpact); [dimpact.nl, Over ons](https://www.dimpact.nl/over-ons/), [organisaties.overheid.nl](https://organisaties.overheid.nl/27908856/Cooperatie_Dimpact_UA)

Andere termen: PvE: Samenwerkingsverband. Document: Dimpact als *Vereniging of stichting* ([todo](../../todo.md))

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Samenwerkingtype | Soort samenwerking. | waardenlijst Samenwerkingtype, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie); besluiten van de redacteur, 2026-12-03 en 2026-12-10 (kardinaliteit, bij Samenwerking) |

### Community

*Specialisatie.* Groep organisaties en betrokkenen die gezamenlijk werkt aan de ontwikkeling, het beheer of de beschikbaarstelling van software, ook als die alleen uit gemeenten bestaat; hoeft geen rechtspersoon te zijn. Toets tegen samenwerking: wat vertegenwoordigt de registratie?

Specialisatie van Organisatie in de keuze *soort organisatie* (disjunct en volledig).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §2; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md), Organisatie

Andere termen: PvE 71: open source community. [#139](../../bronduidingen/issues/139.md) r11: beperkt tot gemeenten (vervangen door het document)

### Koepelorganisatie

*Specialisatie.* Organisatie die de gemeenten als geheel vertegenwoordigt, zoals VNG (juridisch een vereniging). VNG staat als koepelorganisatie in de catalogus: zij is opdrachtgever van de catalogus, en haar werkorganisatie VNG Realisatie voert het functioneel beheer. Kan aanbieder zijn, nooit afnemer (R1, R2); de inzage: [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten). Alleen in een accountkoppeling met een koepelorganisatie bestaan de gebruikersrollen functioneel beheerder en VNG-raadpleger.

Specialisatie van Organisatie in de keuze *soort organisatie* (disjunct en volledig).

Bron: besluit van de redacteur, 2026-12-02

Andere termen: Document (vervangen): VNG als *Vereniging of stichting*. PvE: organisatie VNGR

### Aanbieder

*Specialisatie.* Organisatie die softwareproducten of diensten aanbiedt: "De organisatie biedt softwareproducten of diensten aan". Haar rol (in het GIV producent, leverancier of beheerder) volgt uit *is eigenaar van* en uit het diensttype van de diensten die zij aanbiedt, zoals hosting.

Specialisatie van Organisatie in de keuze *deelname* (overlappend).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md), Aanbieder (leveranciersorganisatie)

Andere termen: PvE: "organisaties die pakketten of diensten aanbieden" (68)

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Ondersteunende link: Link-URL | Adres van de ondersteunende pagina. | URL, 0..* | [PvE 71](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie) |
| Ondersteunende link: Linknaam | Naam van een ondersteunende pagina, zoals een support-portaal of handleiding. Een link heeft een linknaam en een link-URL. | tekst, 0..* | [PvE 71](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie) |
| Registratiebeheerder | Wie de registratie van de aanbieder nu beheert. | waardenlijst Registratiebeheerder, 1 | besluit van de product owner, 2026-12-08 ([Organisatie 64](../eisen/organisatie.md#64-aanmeldingen-beoordelen-en-activeren), [67](../eisen/organisatie.md#67-een-ontbrekende-aanbieder-registreren)); besluit van de redacteur, 2026-12-10 (bij Aanbieder) |

### Afnemer

*Specialisatie.* Organisatie die softwaregebruik registreert: "De organisatie registreert softwaregebruik"; ook voor deelnemers (een samenwerking voor haar gemeenten). Alleen een gemeente of samenwerking (R1).

Specialisatie van Organisatie in de keuze *deelname* (overlappend).

Bron: [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md), Afnemer (gebruikersorganisatie)

Andere termen: PvE: "organisaties die pakketten of diensten gebruiken" (69); vaak "gemeente"

### Sector

*Entiteit.* Sector van een organisatie; een referentiearchitectuur hoort bij een sector (voor gemeenten de GEMMA).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Sector, en map *AMEFF export*; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md)

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Sectornaam | Naam van de sector, zoals gemeenten. | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

### Relaties in Organisatie

| Relatie | Definitie | Bron |
|---|---|---|
| Behoort tot | Afnemer (0..*) behoort tot Sector (1). Terug: Sector omvat Afnemer. De sector van de afnemer bepaalt welke referentiearchitectuur haar export bevat ([Referentiearchitectuur](../eisen/referentiearchitectuur.md)). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Sector, en map *AMEFF export*; besluit van de redacteur, 2026-12-02 (kardinaliteit) |
| Biedt aan voor | Aanbieder (0..*) biedt aan voor Sector (?..*). Terug: Sector heeft aanbieder Aanbieder. De sectoren waarvoor een aanbieder aanbiedt, een of meer. *Open:* hoe een aanbieder ze kiest, en of het er minstens één is ([Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren)). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Sector; [PvE 2](../../bronduidingen/documenten/pve-bijlage-1-2.md) |
| Is deelnemer van | Gemeente (0..*) is deelnemer van Samenwerking (0..*). Terug: Samenwerking heeft deelnemer Gemeente. Een gemeente neemt deel in een samenwerking; de samenwerking kan gebruik registreren voor haar deelnemers (*registreert voor deelnemer*). *Andere termen:* AMEFF-export: *heeft deelnemers*. Document (vervangen): deelnemende gemeenten als aanvullende vraag | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Organisatie |
| Is eigenaar van | Aanbieder (1) is eigenaar van Software (0..*). Terug: Software is van Aanbieder. De aanbieder die de software aanbiedt; staat los van wie haar registreerde. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *is eigenaar van*; [Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren) |
| Is eigenaar van | Aanbieder (1) is eigenaar van Dienst (0..*). Terug: Dienst is van Aanbieder. De aanbieder die de dienst aanbiedt; staat los van wie haar registreerde. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *is eigenaar van* |
| Is eigenaar van | Aanbieder (0..1) is eigenaar van Koppeling (0..*). Terug: Koppeling is van Aanbieder. De aanbieder die de koppeling aanbiedt (R3). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *is eigenaar van*; besluit van de redacteur, 2026-12-02 ([Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |
| Is eigenaar van | Afnemer (0..1) is eigenaar van Koppeling (0..*). Terug: Koppeling is van Afnemer. De afnemer die de koppeling zelf realiseerde (R3). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *is eigenaar van*; besluit van de redacteur, 2026-12-02 ([Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |
| Is geregistreerd door | Aanbieder (0..*) is geregistreerd door Organisatie (0..1). Terug: Organisatie heeft geregistreerd Aanbieder. De organisatie die een ontbrekende aanbieder registreerde, alleen als een derde dat deed; verandert nooit, ook niet als de aanbieder de registratie later in beheer neemt. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Organisatie; besluit van de redacteur, 2026-12-01 ([Organisatie 67](../eisen/organisatie.md#67-een-ontbrekende-aanbieder-registreren)) |
| Is lid van | Organisatie (0..*) is lid van Community (0..*). Terug: Community heeft lid Organisatie. Een organisatie werkt in een community mee aan software; een community heeft leden. *Andere termen:* AMEFF-export: *is lid van* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Organisatie; besluit van de redacteur, 2026-12-03 (lid en leden bij een community) |
| Registreert | Afnemer (1) registreert Gebruik (0..*). Terug: Gebruik is van Afnemer. De afnemer van wie het gebruik is; één gebruik per applicatie, dienst of koppeling ([Gebruik 35](../eisen/gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht)). Een samenwerking registreert ook voor haar deelnemers (*registreert voor deelnemer*). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *registreert*; besluit van de redacteur, 2026-12-03 (één gebruik per afnemer) |

### Waardenlijsten in Organisatie

| Waardenlijst en waarden | Definitie | Beheer | Bron |
|---|---|---|---|
| Registratiestatus | Status van de deelname van een organisatie aan de catalogus, niet van haar bestaan: Ter beoordeling, Actief, Inactief. Een registratie die niet is ingestuurd, wordt niet bewaard. *Andere termen:* Archi-model: ontbreekt. Document (vervangen): ook Concept, een registratie die nog niet is ingediend | vast | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §8; besluiten van de redacteur, 2026-12-02 (alleen organisaties; geen Concept) |
| Registratiestatus: Ter beoordeling | Ingestuurde aanmelding die wacht op beoordeling door functioneel beheer. *Andere termen:* PvE 64 en #139 r5: 'concept' | | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §8 |
| Registratiestatus: Actief | Goedgekeurd en geregistreerd voor deelname aan de catalogus. *Andere termen:* #139 r5: geaccepteerd | | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §8 |
| Registratiestatus: Inactief | Neemt niet langer actief deel; de registratie blijft behouden. *Andere termen:* #140 r4: Deactief | | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §8 |
| Samenwerkingtype | Belastingsamenwerking, ICT-samenwerking (zoals Dimpact), omgevingsdienst; een beginlijst, die de functioneel beheerder aanvult. De migratie voegt de huidige typen toe die er niet in staan ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren), [omzetting](../data-migratie/data-migratie-omzetting.md#waarden-samenwerkingstype)). | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Samenwerkingtype |

## Account, accountkoppeling en contactpersoon

### Account

*Entiteit.* Digitale identiteit van een persoon die de catalogus gebruikt; is via een of meer accountkoppelingen met organisaties verbonden ([Toegangsbeveiliging 81](../eisen/toegangsbeveiliging.md#81-altijd-gekoppeld-aan-een-organisatie)).

Bron: [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), Gebruikersaccount; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Account (Gebruikersaccount); [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §10

Andere termen: PvE: gebruikersaccount

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Accountstatus | Status van het account. | waardenlijst Accountstatus, 1 | [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven); besluit van de redacteur, 2026-12-03 |
| E-mailadres | Persoonlijk e-mailadres; is de gebruikersnaam. *Andere termen:* GIV: `email`, `gebruikersnaam` | e-mailadres, 1 | [#65](../../bronduidingen/issues/65.md) r6; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (alleen e-mail verplicht) |
| Functie | Functie van de persoon. | tekst, 0..1 | [#65](../../bronduidingen/issues/65.md) r6; besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Laatste inlog | Moment van de laatste inlog; wie het ziet: [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven). Afgeleid: uit het inloggen. | datum, 0..1 | [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §3.5; besluit van de redacteur, 2026-12-02 ([Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven)); besluit van de redacteur, 2026-12-03 (gegeven) |
| Naam: Achternaam | Familienaam van de persoon. | tekst, 0..1 | [#65](../../bronduidingen/issues/65.md) r6; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Naam: Tussenvoegsel | Tussenvoegsel van de achternaam. | tekst, 0..1 | [#65](../../bronduidingen/issues/65.md) r6; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Naam: Voornaam | Voornaam van de persoon. | tekst, 0..1 | [#65](../../bronduidingen/issues/65.md) r6; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven) |
| Telefoonnummer | Telefoonnummer van de persoon. | telefoonnummer, 0..1 | [#65](../../bronduidingen/issues/65.md) r6; besluit van de redacteur, 2026-12-03 (kardinaliteit) |

### Contactpersoon

*Entiteit.* Persoon die vragen beantwoordt over software, een dienst of een gebruik; hoort bij een account en heeft geen eigen gegevens: naam, e-mailadres, telefoonnummer en functie komen van het account (besluit van de redacteur, 2026-12-03).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Contactpersoon

Andere termen: PvE 70: contactpersonen gekoppeld aan pakketten

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Aanspreekpunt | Of de contactpersoon benaderd kan worden over de organisatieregistratie. Elke organisatie heeft minstens één aanspreekpunt. *Andere termen:* GIV: `isAanspreekpunt`, "contactpersoon die een Organisatie vertegenwoordigd". Document §6 stap 7: contactpersoon. [#73](../../bronduidingen/issues/73.md) r9: term onduidelijk ([todo](../../todo.md)) | ja/nee, 1 | [document](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), `isAanspreekpunt`; besluit van de redacteur, 2026-12-01 |

### Relaties in Account, accountkoppeling en contactpersoon

| Relatie | Definitie | Bron |
|---|---|---|
| Accountkoppeling | De verbinding tussen een account en een organisatie, met de gebruikersrollen die voor die organisatie zijn toegekend (één of meer). Eén account kan aan meer organisaties gekoppeld zijn, ook aan een leverancier en een gemeente tegelijk; elke organisatie besluit zelf of zij een bestaand account koppelt of een nieuw account aanmaakt. In tekst altijd voluit, niet *koppeling*. *Andere termen:* Archi-model: *behoort tot*, sinds 2026-12-03 een relatie in plaats van een data-object. Document: organisatiekoppeling. GIV: Gebruikersrol, de relatieklasse tussen gebruikersaccount en organisatie, met `roltype` en `isAanspreekpunt` | [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §2, §3.3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), *behoort tot* (Account naar Organisatie); besluiten van de redacteur, 2026-12-01 en 2026-12-02 (naam; [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)); besluit van de redacteur, 2026-12-03 (relatie, geen entiteit) |

#### Attributen van Accountkoppeling

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Gebruikersrol | De rollen die voor de organisatie zijn toegekend. *Andere termen:* GIV: `roltype` | waardenlijst Gebruikersrol, 1..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie); [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) |
| Laatste activiteit | Laatste activiteit van het account voor deze organisatie; wie het ziet: [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven). Afgeleid: uit het gebruik van de catalogus. | datum, 0..1 | [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §3.5; besluit van de redacteur, 2026-12-02 ([Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven)); besluit van de redacteur, 2026-12-03 (gegeven) |

### Waardenlijsten in Account, accountkoppeling en contactpersoon

| Waardenlijst en waarden | Definitie | Beheer | Bron |
|---|---|---|---|
| Accountstatus | Uitgenodigd (het account is aangemaakt, de activatielink is nog niet gebruikt), actief, geblokkeerd (door de functioneel beheerder). Wat bij elke status mag: [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven). *Andere termen:* Archi-model: ontbreekt | vast | [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven); besluit van de redacteur, 2026-12-03 |
| Gebruikersrol | Welke rechten een gebruiker binnen een organisatie heeft: "De verantwoordelijkheid en daarbij benodigde toegangsrechten die aan een gebruiker toegewezen kunnen worden"; één of meer per accountkoppeling. Vijf waarden, met de betekenis uit [Begrippen](begrippen.md): aanbod-beheerder, gebruik-beheerder en gebruik-raadpleger (organisatiegebonden), functioneel beheerder en VNG-raadpleger (voorzieningsbreed: alleen in een accountkoppeling met een koepelorganisatie; wie ze toekent: [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)). Bezoeker is geen gebruikersrol: het is de toegang zonder rol, zonder account of met een account zonder accountkoppeling. CISO en IBD-beheerder komen bij de IBD-wensen. *Andere termen:* GIV: Roltypelijst (administrator, beheerder, raadpleger). Document (vervangen): zes rollen, met bezoeker. PvE: ook aanbod-raadpleger (de bezoeker), CISO en IBD-beheerder | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie), Gebruikersrol, en map *Business/Alliantiemodel*, Gebruikersrol (definitie); [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §2, §3.3; besluiten van de redacteur, 2026-12-02 (rol vervalt als entiteit, [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)) |

## Aanbod

![Plaat van Aanbod](platen/aanbod.svg)

### Software

*Entiteit.* Applicatie of systeemsoftware die een aanbieder als eenheid aanbiedt; kan andere software omvatten (suite). Wat het PvE een *pakket* noemt; in lopende tekst heet het een applicatie, en software waar applicatie en systeemsoftware naast elkaar staan of het verschil ertoe doet (besluit van de redacteur, 2026-12-03). Heeft een optioneel logo ([#4](../../bronduidingen/issues/4.md) r10).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Software; besluiten van de redacteur, 2026-12-03 (naam, definitie; Product vervalt)

Andere termen: Archi-model tot 2026-12-03: Module, naast *Product (voorziening)*. PvE: pakket. GIV: Voorziening. #66, #73: applicatie

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Cloud dienstverleningsmodel | Hoe de applicatie wordt geleverd. | waardenlijst Cloud dienstverleningsmodel, 1..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [#9](../../bronduidingen/issues/9.md) r11 |
| Hostinglocatie | Waar de applicatie wordt gehost. Minstens één bij cloud dienstverleningsmodel IaaS, PaaS of SaaS ([Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie)). | waardenlijst Hostinglocatie, jurisdictie, 0..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Jurisdictie | Onder welk recht de applicatie wordt gehost. Minstens één bij cloud dienstverleningsmodel IaaS, PaaS of SaaS ([Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie)). | waardenlijst Hostinglocatie, jurisdictie, 0..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Licentie: Naam | Naam van de licentie. Verplicht bij licentievorm open source. | waardenlijst Licentie, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 5](../eisen/aanbod.md#5-licentievorm); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Licentie: Verwijzing | Verwijzing naar de licentietekst. | URL, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 5](../eisen/aanbod.md#5-licentievorm); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Licentie: Vorm | Open source of gesloten. | waardenlijst Licentievorm, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 5](../eisen/aanbod.md#5-licentievorm) |
| Logo | Logo van de applicatie. | document, 0..1 | [#4](../../bronduidingen/issues/4.md) r10; [Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren) |
| Naam | Korte naam van de applicatie. *Andere termen:* GIV: `voorzieningnaam` | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Aanbod 10](../eisen/aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder) |
| Omschrijving | Beschrijving in een aantal zinnen. *Andere termen:* GIV: `objectomschrijving` | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Registratiebeheerder | Wie de registratie van de applicatie nu beheert. | waardenlijst Registratiebeheerder, 1 | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)) |
| Softwaretype | Applicatie of systeemsoftware. *Andere termen:* GIV: `voorzieningstype` | waardenlijst Softwaretype, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren) |
| URL productpagina | Webpagina met de beschrijving van de applicatie. *Andere termen:* GIV: `externeURLProductpagina` | URL, 0..1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

### Softwareversie

*Entiteit.* Versie van software, met een aanbodstatus en een datum per aanbodstatus. "Software heeft minimaal één versie (default de 'actuele versie')"; meer versies alleen als de afnemer de applicatie zelf kan hosten (afgeleid: [#4](../../bronduidingen/issues/4.md) r10). De omzetting van de huidige statussen staat bij de migratie.

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Softwareversie, Conflicten 5; besluit van de redacteur, 2026-12-03 (naam)

Andere termen: Archi-model tot 2026-12-03: Moduleversie. GIV: Voorzieningversie. PvE: versie. Bewuste afwijking van het GIV: daar staat de voorzieningversie centraal en is een gebruik van precies één versie; hier staat software centraal, heeft software in het aanbod minstens één versie, en heeft een gebruik nul of meer versies (besluit van de redacteur, 2026-12-03)

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Aanbodstatus | Status volgens de aanbieder. | waardenlijst Aanbodstatus, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren) |
| Datum per aanbodstatus: Einde ondersteuning | Datum waarop de versie de aanbodstatus *einde ondersteuning* kreeg of krijgt; mag in de toekomst liggen. *Andere termen:* GIV: `einddatumOndersteuning`. Eerder in de wiki: Einddatum ondersteuning | datum, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (datum per status, zoals de huidige catalogus en het GIV) |
| Datum per aanbodstatus: In gebruik | Datum waarop de versie de aanbodstatus *in gebruik* kreeg of krijgt; mag in de toekomst liggen. *Andere termen:* GIV: `productieDatum`. Huidige catalogus: `start_distributie` | datum, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (datum per status, zoals de huidige catalogus en het GIV) |
| Datum per aanbodstatus: In ontwikkeling | Datum waarop de versie de aanbodstatus *in ontwikkeling* kreeg of krijgt; mag in de toekomst liggen. *Andere termen:* Huidige catalogus: `start_ontwikkeling`; `start_test` gaat naar in ontwikkeling | datum, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (datum per status, zoals de huidige catalogus en het GIV) |
| Datum per aanbodstatus: Teruggetrokken | Datum waarop de versie de aanbodstatus *teruggetrokken* kreeg of krijgt; mag in de toekomst liggen. | datum, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (datum per status, zoals de huidige catalogus en het GIV) |
| Omschrijving | Beschrijving van de versie, zoals wat erin is veranderd. *Andere termen:* GIV: `versieomschrijving` en `releaseNotes`, samengevoegd. Huidige catalogus: `pakketversie_beschrijving` | tekst, 0..1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren); besluit van de redacteur, 2026-12-03 (overnemen) |
| Versienaam | Naam waarmee de aanbieder de versie aanduidt, zoals 2024.1 of cloud. Heeft software geen eigen versies, dan is er de actuele versie. *Andere termen:* GIV: `versienaam`; `versienummer` niet overgenomen, één aanduiding per versie volstaat. Huidige catalogus: `pakketversie_naam` | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Aanbod 10](../eisen/aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder); besluit van de redacteur, 2026-12-03 (één aanduiding) |

### Dienst

*Entiteit.* "Een afgebakende prestatie van een persoon of organisatie (de dienstverlener), die voorziet in een behoefte van haar omgeving", aangeboden voor een of meer applicaties en koppelingen, met een diensttype, een omschrijving en een prijsmodel.

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Dienst (voorzieningaanbod); besluit van de redacteur, 2026-12-02 (omschrijving, prijsmodel, [Aanbod 16](../eisen/aanbod.md#16-diensten-bij-een-applicatie)); besluit van de redacteur, 2026-12-03 (een of meer, [Aanbod 21](../eisen/aanbod.md#21-applicaties-vergelijken))

Andere termen: GIV: Voorzieningaanbod. #144 r4: dienstverlener (geen organisatietype)

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Diensttype | Soort dienst. | waardenlijst Diensttype, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 16](../eisen/aanbod.md#16-diensten-bij-een-applicatie) |
| Naam | Korte naam van de dienst, zoals Azure voor een hostingdienst; zonder naam is een dienst niet te kiezen ([Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie)). *Andere termen:* GIV: Voorzieningaanbod `naam` | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (overgenomen uit het GIV) |
| Omschrijving | Beschrijving van de dienst in een aantal zinnen. | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Aanbod 16](../eisen/aanbod.md#16-diensten-bij-een-applicatie) |
| Prijsmodel | Prijsvorm van de dienst. | waardenlijst Prijsmodel, 1 | [Aanbod 16](../eisen/aanbod.md#16-diensten-bij-een-applicatie) |
| Registratiebeheerder | Wie de registratie van de dienst nu beheert. | waardenlijst Registratiebeheerder, 1 | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)) |

### Document

*Entiteit.* Document over een organisatie, software, dienst, compliancy of gebruik, met documenteigenschappen (naam, toelichting, datum, auteur), als link of als bestand, en een documenttype; nul of meer per object. Bij een gebruik gedeeld met andere afnemers of intern. Breder dan een verklaring: "zoals een verklaring, certificaat, testrapport of architectuurplaat".

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Document; besluiten van de redacteur, 2026-12-02 (naam; bijlagen bij een gebruik, [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties))

Andere termen: Archi-model tot 2026-12-03: Verklaring, "Eenzijdige formele mededeling gerelateerd aan gebruik of levering". #144 r4: gedeelde verklaringen, certificaten, verwerkersovereenkomsten. Eerder in de wiki: bijlage (bij een gebruik). Niet: een document als bron van de wiki

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Auteur | Wie het document opstelde. | tekst, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Bestand | Het document als bestand. | document, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten) |
| Datum | Datum van het document. | datum, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Documenttype | Soort document. | waardenlijst Documenttype, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik) |
| Gedeeld | Of het document met andere afnemers wordt gedeeld of intern is. Precies één bij een document over een gebruik; wie een intern document ziet: [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties). | ja/nee, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Link | Adres waar het document staat. Een document is een link of een bestand. | URL, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten) |
| Naam | Naam van het document. | tekst, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Toelichting | Toelichting op het document. | tekst, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (kardinaliteit) |

### Koppeling

*Entiteit.* Verbinding tussen twee applicaties (interne koppeling), of tussen een applicatie en een buitengemeentelijke voorziening (externe koppeling); een eigen object met een eigenaar: een aanbieder, of een afnemer die haar zelf realiseerde. Heeft een richting, een protocol, een aanbodstatus met datum, een registratiebeheerder, een toelichting, of zij is afgewezen, en kan *gerealiseerd zijn met intermediair* en bedrijfsobjecten uitwisselen (*gegevensuitwisseling van*).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), Koppeling; [PvE 41](../../bronduidingen/documenten/pve-bijlage-1-2.md) (toelichting); besluit van de redacteur, 2026-12-02 (eigenaar, [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren))

Andere termen: GIV: subtype van Voorziening. PvE 40: koppelingen tussen applicaties en/of buitengemeentelijke voorzieningen. Huidige export: binnen- en buitengemeentelijk

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Aanbodstatus | Status volgens de eigenaar. | waardenlijst Aanbodstatus, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren) |
| Afgewezen | Of de koppeling is afgewezen door de aanbieder van een gekoppelde applicatie die niet de eigenaar van de koppeling is. Voorbeeld: aanbieder A registreert een koppeling tussen haar applicatie A en applicatie B van aanbieder B; aanbieder A is eigenaar van de koppeling, en aanbieder B wijst haar af. Wat er daarna gebeurt, staat in [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren). | ja/nee, 1 | besluit van de redacteur, 2026-12-03 ([Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |
| Datum aanbodstatus | Datum waarop de status inging. | datum, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Koppelingtype | Intern of extern. Afgeleid: uit wat de koppeling verbindt: twee applicaties, of een applicatie en een buitengemeentelijke voorziening. *Andere termen:* GIV: `typeKoppeling` (API, bestandsoverdracht) | waardenlijst Koppelingtype, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren) |
| Protocol | Protocol van de gegevensuitwisseling. | waardenlijst Protocol, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Registratiebeheerder | Wie de registratie van de koppeling nu beheert. | waardenlijst Registratiebeheerder, 1 | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)) |
| Richting | Richting van de gegevensuitwisseling. | waardenlijst Richting gegevensuitwisseling, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Toelichting | Vrije tekst bij de koppeling. | tekst, 0..1 | [PvE 41](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling) |

#### Regels

| Regel | Definitie | Bron |
|---|---|---|
| R3: Een koppeling heeft precies één eigenaar | Een aanbieder, of een afnemer die de koppeling zelf realiseerde. | besluit van de redacteur, 2026-12-02 ([Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)) |

### Relaties in Aanbod

| Relatie | Definitie | Bron |
|---|---|---|
| Beheerd of geraadpleegd | De bedrijfsobjecten die een applicatie beheert of raadpleegt; de opgave van de aanbieder, nul of meer per applicatie. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *wordt beheerd of geraadpleegd*; [Aanbod 21](../eisen/aanbod.md#21-applicaties-vergelijken); besluit van de redacteur, 2026-12-03 |
| Compliancy | Software ondersteunt een standaardversie, met een ondersteuningsindicatie (true, false) en een testrapport als document. *Andere termen:* [#6](../../bronduidingen/issues/6.md): ondersteunde standaarden | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Compliancy; besluit van de redacteur, 2026-12-02 ([Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten)) |
| Gegevensuitwisseling van | De bedrijfsobjecten die een koppeling uitwisselt, nul of meer per koppeling; met de richting en het protocol de gegevenskenmerken van een informatiestroom ([Gebruik 45](../eisen/gebruik.md#45-koppelingendiagram)). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *gegevensuitwisseling van*; [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren); besluit van de redacteur, 2026-12-03 |
| Geschikt voor | Een applicatie is geschikt voor referentiecomponenten, systeemsoftware voor technologiecomponenten; de opgave van de aanbieder, meer per software; bij een applicatie met registratiebeheerder derde de opgave van die derde, tot de aanbieder de registratie in beheer neemt ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)). *Andere termen:* PvE 2: classificeren. AMEFF-export: *is geschikt voor* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur); [#4](../../bronduidingen/issues/4.md) r5 |
| Implementeert (standaardversie) | Een standaardversie *implementeert* een koppeling; wie de koppeling registreerde of er eigenaar van is, legt haar vast. Zonder standaardversie is een koppeling maatwerk ([Begrippen](begrippen.md)). *Andere termen:* Archi-model tot 2026-12-03: "Leverancier registreert" | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); besluit van de redacteur, 2026-12-02 ([Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling)) |
| Intermediair | Software waarlangs een koppeling loopt, met een applicatie die geschikt is voor een intermediaire referentiecomponent, zoals een gemeentelijke servicebus of een gegevensdistributiecomponent. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *gerealiseerd met intermediair*; view *Definitie intermediaircomponenten* |
| Is geregistreerd door | Software (0..*) is geregistreerd door Organisatie (1). Terug: Organisatie heeft geregistreerd Software. De organisatie die de software registreerde (de registrator); verandert nooit en staat los van wie er eigenaar van is. Wie de registrator ziet: [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten). *Andere termen:* #143: plaatsvervangend registreren | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *geregistreerd door* |
| Is geregistreerd door | Dienst (0..*) is geregistreerd door Organisatie (1). Terug: Organisatie heeft geregistreerd Dienst. De organisatie die de dienst registreerde (de registrator); verandert nooit en staat los van wie er eigenaar van is. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), *geregistreerd door* |
| Is geregistreerd door | Koppeling (0..*) is geregistreerd door Organisatie (1). Terug: Organisatie heeft geregistreerd Koppeling. De organisatie die de koppeling registreerde (de registrator); verandert nooit en staat los van wie er eigenaar van is. | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), *geregistreerd door* |

#### Attributen van Compliancy

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Ondersteuningsindicatie | Of de applicatie de standaardversie ondersteunt. *Andere termen:* Archi-model: `ondersteuningIndicatie` | ja/nee, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten) |

### Waardenlijsten in Aanbod

| Waardenlijst en waarden | Definitie | Beheer | Bron |
|---|---|---|---|
| Aanbodstatus | Status van een softwareversie of een koppeling volgens de aanbieder, met de datum waarop zij inging (bij een softwareversie een datum per status): in ontwikkeling, in gebruik, einde ondersteuning, teruggetrokken. *In gebruik* betekent dat de aanbieder de versie of koppeling levert, niet dat een afnemer haar gebruikt (zie Gebruiksstatus). Een applicatie is teruggetrokken als al haar versies teruggetrokken zijn ([Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren)). *Andere termen:* Archi-model tot 2026-12-03: Status en datum aanbod | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Aanbodstatus; besluit van de redacteur, 2026-12-02 (naam); besluit van de redacteur, 2026-12-03 (teruggetrokken applicatie) |
| Cloud dienstverleningsmodel | Hoe een applicatie wordt geleverd: On-premises (self managed), IaaS, PaaS, SaaS; één of meer per applicatie. Waarden uit de GEMMA. *Andere termen:* PvE 7: on-premise of cloud. [#9](../../bronduidingen/issues/9.md) r4: hosting. [#38](../../bronduidingen/issues/38.md) r11: opties voor hosting | GEMMA | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Cloud dienstverleningsmodel; [#9](../../bronduidingen/issues/9.md) r11 (meerdere) |
| Diensttype | Functioneel beheer, applicatiebeheer, technisch beheer, implementatieondersteuning, opleidingen, licentiereseller, consultancy/advies, informatiebeveiliging, helpdesk en support, en hosting; alle tien vormen de beginlijst. Het diensttype bepaalt de rol van de aanbieder (zie Aanbieder). Hosting is een vaste waarde: de cloudprovider hangt ervan af. *Andere termen:* [#36](../../bronduidingen/issues/36.md) r8: type ondersteuning, ondersteunende diensten (voor het label in het formulier). [#36](../../bronduidingen/issues/36.md) r6: "de eerste zes" als beginlijst | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype (leveranciersorganisatierol); besluit van de redacteur, 2026-12-02; besluit van de redacteur, 2026-12-03 (beginlijst, vaste waarde) |
| Diensttype: Hosting | Diensttype van een dienst die de infrastructuur levert waarop software draait. De aanbieder van een hostingdienst is de *cloudprovider*: een rol, geen organisatietype en geen eigen begrip; elke organisatie kan het zijn, zoals een leverancier (Azure), een gemeente of een samenwerking. Bestaande relaties, semantisch minder zuiver maar eenvoudiger: de hostingdienst wordt *aangeboden voor* software (PvE 14, ook vast te leggen door de aanbieder van de software), en een gebruik van software kan ook *van* de hostingdienst zijn (PvE 15). Alleen bij IaaS, PaaS of SaaS. *Andere termen:* PvE 14: cloud-provider | | [#38](../../bronduidingen/issues/38.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Diensttype; besluiten van de redacteur, 2026-12-02 (PvE 14 in scope, [Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie)) en 2026-12-03 (hostingdienst) |
| Documenttype | ISO-certificering, DPIA, AI-verklaring, testrapport, leveringsvoorwaarden, addendum (het addendum dat een leverancier tekende) en overig. Testrapport is een vaste waarde: de compliancy hangt ervan af. *Andere termen:* Archi-model tot 2026-12-03: Verklaringtype | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Documenttype; [Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md), *Mapping overig* ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)); besluit van de redacteur, 2026-12-02 (naam, overig); besluit van de redacteur, 2026-12-03 (addendum, vaste waarde) |
| Documenttype: Testrapport | Document van het type testrapport, als bewijs dat software een standaardversie ondersteunt, gekoppeld aan de compliancy; geen los gegeven van de compliancy. *Andere termen:* PvE 4 | | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Compliancy, Documenttype; besluit van de redacteur, 2026-12-02 ([Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten)) |
| Hostinglocatie, jurisdictie | Waar een applicatie wordt gehost en onder welk recht; elk: Nederland, overige EU, VS, overig buiten EU. | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik) (EU, US); [#38](../../bronduidingen/issues/38.md) r11, [#54](../../bronduidingen/issues/54.md) r6; besluit van de redacteur, 2026-12-02 ([Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie)) |
| Koppelingtype | Intern, extern. *Andere termen:* Huidige export: type norm, custom, unknown (wordt niet gemigreerd) | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), Koppelingtype |
| Licentie | "Een toestemming om onder voorwaarden gebruik te maken van een recht, vaak eigendom of intellectueel eigendom". De lijst noemt licentiefamilies zonder versie; open source minstens: MIT, GPL, Apache, BSD, EUPL. *Andere termen:* PvE 5: licentievorm. [#4](../../bronduidingen/issues/4.md) r10: Open Source, Closed Source | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Licentie; [#7](../../bronduidingen/issues/7.md) r11 |
| Licentievorm | Open source, gesloten. | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Aanbod 5](../eisen/aanbod.md#5-licentievorm) |
| Prijsmodel | De prijsvorm van een dienst; de beginwaarden zijn een vraag aan de product owner ([todo](../../todo.md)). | functioneel beheerder | besluit van de redacteur, 2026-12-02 |
| Protocol | File-transfer, API, webservice, message queue, databasekoppeling; de migratie voegt de transportprotocollen van de huidige export toe die er niet in staan ([omzetting](../data-migratie/data-migratie-omzetting.md#waarden-transportprotocol)). *Andere termen:* Huidige export: transportprotocol | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen); besluit van de redacteur, 2026-12-03 (message queue, databasekoppeling) |
| Registratiebeheerder | Aanbieder, derde, VNG. Aanbieder: de eigenaar van het aanbod beheert de registratie zelf. Derde: een andere organisatie registreerde namens de aanbieder, die de registratie nog niet in beheer nam. VNG: de functioneel beheerder, als de aanbieder niet meer deelneemt of de registratie weigerde. Welke vermelding daarbij hoort: [Begrippen](begrippen.md#aanbod); wie het aanbod dan ziet: [Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten). *Andere termen:* PvE 10: concept-status; PvE 9: concept-pakket. Archi-model: ontbreekt. Eerder in de wiki: Overnamestatus (niet overgenomen, overgenomen, geweigerd) | vast | PvE 10 (geciteerd in [#12](../../bronduidingen/issues/12.md)); besluit van de product owner, 2026-12-08 ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen)) |
| Richting gegevensuitwisseling | Links, rechts, links en rechts. *Andere termen:* Huidige export: left_to_right, right_to_left, bidirection | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen) |
| Softwaretype | Applicatie, systeemsoftware; in het Archi-model de specialisaties Applicatie en Systeemsoftware van Software. *Andere termen:* Archi-model tot 2026-12-03: waardenlijst Moduletype. [#4](../../bronduidingen/issues/4.md) r10: applicatietype (overbodig genoemd) | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 |

## Gebruik

![Plaat van Gebruik](platen/gebruik.svg)

### Gebruik

*Entiteit.* "Feitelijke afname of inzet van een product". Een afnemer registreert het; het is van software, een dienst of een koppeling, met nul of meer versies van die software (een gebruik van software kan ook van een hostingdienst zijn, zie Hosting), en heeft een gebruiksstatus met datum. Een afnemer heeft één gebruik per applicatie, dienst of koppeling ([Gebruik 35](../eisen/gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht)).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Gebruik (voorzieninggebruik); besluit van de redacteur, 2026-12-03 (nul of meer versies; één gebruik per afnemer)

Andere termen: GIV: Voorzieninggebruik, over één versie (bewuste afwijking, zie [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), Conflicten 2). PvE: gebruikte pakketten. AMEFF-export: *is afnemer van*, afgeleid uit het gebruik. GIV: ook `beheerder`, niet overgenomen (de afnemer en de contactpersoon dekken het); `isPrivacygevoeligeVoorziening`, `isBedrijfskritisch` en de BBN-score komen bij de IBD-wensen ([todo](../../todo.md)) (besluit van de redacteur, 2026-12-03)

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Bevestigingsstatus | Of de afnemer een door een aanbieder voorgesteld gebruik heeft bevestigd; het telt pas mee na bevestiging. Alleen bij een gebruik dat een aanbieder voorstelde. | waardenlijst Bevestigingsstatus, 0..1 | [PvE 8](../../bronduidingen/documenten/pve-bijlage-1-2.md); besluit van de redacteur, 2026-12-02 ([Aanbod 8](../eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren), [Gebruik 38](../eisen/gebruik.md#38-voorgestelde-gebruiken-bevestigen)) |
| BIV-classificatie: Beschikbaarheid | Classificatie van de beschikbaarheid. | waardenlijst BIV-niveau, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties); besluit van de redacteur, 2026-12-03 (waardenlijst) |
| BIV-classificatie: Integriteit | Classificatie van de integriteit. | waardenlijst BIV-niveau, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties); besluit van de redacteur, 2026-12-03 (waardenlijst) |
| BIV-classificatie: Vertrouwelijkheid | Classificatie van de vertrouwelijkheid. | waardenlijst BIV-niveau, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties); besluit van de redacteur, 2026-12-03 (waardenlijst) |
| Bronsysteem | Naam van de externe toepassing die het gebruik via de API bijhoudt; zij leidt voor de gegevens die zij levert. Afgeleid: uit de toepassing die het gebruik via de API levert; wordt een relatie als een toepassing een eigen object wordt ([todo](../../todo.md), *Autorisatie van een toepassing*). *Andere termen:* PvE 44: externe bron, CMDB | tekst, 0..1 | besluiten van de redacteur, 2026-12-02 ([API en informatiemodel 107](api-en-informatiemodel.md#107-gebruik-registreren-via-een-besloten-api); naam); besluit van de redacteur, 2026-12-03 (gegeven) |
| Datum gebruiksstatus | Datum waarop de status inging of ingaat. *Andere termen:* GIV: `datumInwerktreding` | datum, 0..1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Eigen gebruik | Of de samenwerking die het gebruik voor haar deelnemers registreert, de applicatie, de dienst of de koppeling ook zelf gebruikt. Precies één bij een gebruik met *registreert voor deelnemer*. | ja/nee, 0..1 | [#105](../../bronduidingen/issues/105.md) r5; [Gebruik 39](../eisen/gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten); besluit van de redacteur, 2026-12-03 |
| Gebruiksstatus | Status van het gebruik volgens de afnemer. *Andere termen:* GIV: `status` | waardenlijst Gebruiksstatus, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties) |
| IBP-risicoanalyse: Maatregel | Maatregel tegen het risico. Hoort bij een risico. | tekst, 0..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| IBP-risicoanalyse: Risico | Beschrijving van een IBP-risico. Een gebruik heeft nul of meer risico's, elk met een maatregel; wie ze ziet: [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties). | tekst, 0..* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Interne notitie | Vrije tekst bij het gebruik voor de eigen organisatie; wie haar ziet: [Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties). *Andere termen:* Archi-model: ontbreekt | tekst, 0..1 | [#59](../../bronduidingen/issues/59.md) r3; besluit van de redacteur, 2026-12-02 ([Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties)) |

### Overeenkomst

*Entiteit.* "Bindende afspraak tussen aanbieder en afnemer over rechten en verplichtingen met betrekking tot levering en gebruik van een product"; betreft een gebruik, software of een dienst. Eén overeenkomst kan meer gebruiken van dezelfde afnemer betreffen (1..*). Wie de contractinformatie ziet: [Gebruik 36](../eisen/gebruik.md#36-contractinformatie).

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik), Overeenkomst (Contract); PvE 36 (geciteerd in [#17](../../bronduidingen/issues/17.md)); besluit van de redacteur, 2026-12-02 ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie))

Andere termen: GIV: Contract, met contractnummer, titel, ingangs- en afloopdatum. PvE 36: contractinformatie. GIV: `contractnummer` niet overgenomen: geen eis gebruikt het (besluit van de redacteur, 2026-12-03)

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Looptijd: Afloopdatum | Einde van de looptijd. | datum, 0..1 | [PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Looptijd: Ingangsdatum | Begin van de looptijd. | datum, 1 | [PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Naam | Naam waaronder de afnemer de overeenkomst herkent, om haar bij meer gebruiken te kiezen. *Andere termen:* GIV: `titel` | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 (overgenomen uit het GIV) |
| Overeenkomsttype | Soort overeenkomst. | waardenlijst Overeenkomsttype, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie) |
| Prijs: Eenmalige kosten | Bedrag. | bedrag, 0..1 | [PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Prijs: Jaarlijkse kosten | Bedrag per jaar. | bedrag, 0..1 | [PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Verlengingsopties | Mogelijkheden om de overeenkomst te verlengen. | tekst, 0..1 | [PvE 36](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruik 36](../eisen/gebruik.md#36-contractinformatie); besluit van de redacteur, 2026-12-03 (kardinaliteit) |

### Buitengemeentelijke voorziening

*Entiteit.* Voorziening buiten de gemeente, zoals BAG of BRP, waarmee een applicatie een externe koppeling heeft; de lijst komt uit de GEMMA.

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), Buitengemeentelijke voorziening; [#56](../../bronduidingen/issues/56.md) r4; [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md)

Andere termen: [#56](../../bronduidingen/issues/56.md) r3: landelijke voorziening

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Naam | Naam van de voorziening, zoals BAG of BRP. | tekst, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen) |

### Relaties in Gebruik

| Relatie | Definitie | Bron |
|---|---|---|
| Gebruikt voor | De referentieconcepten waarvoor de afnemer de applicatie gebruikt, minstens één per gebruik (1..*); naast *geschikt voor*, de opgave van de aanbieder. *Andere termen:* Huidige export en AMEFF-export: *wordt gebruikt voor* | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Gebruik; [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md): "bij het gebruik geeft een organisatie aan welke daarvan zij werkelijk gebruikt"; besluit van de redacteur, 2026-12-02 ([Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties)) |
| Hostingoptie | Precies één cloud dienstverleningsmodel, uit die van de software; bij IaaS, PaaS of SaaS ook de hostingdienst (zie Hosting). *Andere termen:* AMEFF-export: *wordt afgenomen als* | [PvE 15](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *wordt afgenomen als*; besluit van de redacteur, 2026-12-02 ([Aanbod 15](../eisen/aanbod.md#15-waar-een-gebruikte-applicatie-draait)) |
| Is geregistreerd door | Gebruik (0..*) is geregistreerd door Organisatie (1). Terug: Organisatie heeft geregistreerd Gebruik. De organisatie die het gebruik registreerde; de afnemer zelf, of een aanbieder die het voorstelde ([Aanbod 8](../eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren)). | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *geregistreerd door* |
| Registreert voor deelnemer | Een samenwerking registreert een gebruik voor de gemeenten die deelnemer van haar zijn: een relatie van het gebruik met elke gekozen deelnemer, nul of meer per gebruik. Beëindigt een deelnemer haar deelname, dan vervalt haar relatie ([Gebruik 39](../eisen/gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten)); of de samenwerking het zelf gebruikt, zegt Eigen gebruik. *Andere termen:* [#57](../../bronduidingen/issues/57.md) r3: deelneming | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), *registreert voor deelnemer*; PvE 39 (geciteerd in [#57](../../bronduidingen/issues/57.md)); besluit van de redacteur, 2026-12-03 (per deelnemer) |

### Waardenlijsten in Gebruik

| Waardenlijst en waarden | Definitie | Beheer | Bron |
|---|---|---|---|
| Bevestigingsstatus | Voorgesteld, bevestigd, afgewezen. *Andere termen:* PvE 8: "als concept". Archi-model: ontbreekt. Zie *voorgesteld gebruik* ([Begrippen](begrippen.md)) | vast | [PvE 8](../../bronduidingen/documenten/pve-bijlage-1-2.md); besluit van de redacteur, 2026-12-02 ([Aanbod 8](../eisen/aanbod.md#8-afnemers-van-een-applicatie-registreren), [Gebruik 38](../eisen/gebruik.md#38-voorgestelde-gebruiken-bevestigen)) |
| BIV-niveau | Niveau van beschikbaarheid, integriteit en vertrouwelijkheid in een BIV-classificatie: laag, midden, hoog. *Afgeleid:* het GIV heeft vrije tekst, en laag, midden, hoog is een gangbare indeling; ter bevestiging aan de product owner ([todo](../../todo.md)). *Andere termen:* GIV: BIV-classificatiegegevens, als tekst | functioneel beheerder | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); besluit van de redacteur, 2026-12-03 |
| Gebruiksstatus | Status van een gebruik volgens de afnemer, met de datum waarop zij inging: gepland, in productie, uit te faseren, uitgefaseerd. *Andere termen:* Archi-model tot 2026-12-03: Status en datum gebruik | vast | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#gebruik), Gebruiksstatus; besluit van de redacteur, 2026-12-02 (naam) |
| Overeenkomsttype | Gebruiksrecht, abonnement, verwerkersovereenkomst, dienstverleningsovereenkomst (een overeenkomst kan een dienst betreffen). Contract is geen type: het is de GIV-naam van de hele overeenkomst. *Andere termen:* Archi-model tot 2026-12-03: ook Contract, als groep boven gebruiksrecht en abonnement | functioneel beheerder | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#aanbod-view-informatiedomein-aanbod-en-gebruik); besluit van de redacteur, 2026-12-03 (Contract vervalt); besluit van de redacteur, 2026-12-03 (dienstverleningsovereenkomst) |

## Referentiearchitectuur

### Referentiearchitectuur

*Entiteit.* Architectuur van een sector met de referentieconcepten waaraan software wordt gekoppeld; voor gemeenten de GEMMA. De catalogus leest haar in als ArchiMate-model, met een eigen model-ID, zodat meer referentiearchitecturen naast elkaar kunnen bestaan.

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [#148](../../bronduidingen/issues/148.md) (`model-id`)

Andere termen: GIV: naam uit een vaste lijst (NORA, GEMMA, FORA, …). #148: ArchiMate-model

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Naam | Naam van de referentiearchitectuur, zoals GEMMA. *Andere termen:* GIV: `referentiearchitectuurNaam` | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Release: Datum | Datum van de actuele release. | datum, 1 | [document Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md), PvE 72, 73; [#148](../../bronduidingen/issues/148.md) (eigenschap *Release*) ([Referentiearchitectuur 73](../eisen/referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren)); besluit van de redacteur, 2026-12-02 (naam) |
| Release: Versie | Versie van de actuele release. Precies één actuele release per referentiearchitectuur. *Andere termen:* GEMMA: eigenschap Release (#148). Specificaties: GEMMA-release. Document: GEMMA-versie | tekst, 1 | [document Acceptatiecriteria referentiearchitectuur](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md), PvE 72, 73; [#148](../../bronduidingen/issues/148.md) (eigenschap *Release*) ([Referentiearchitectuur 73](../eisen/referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren)); besluit van de redacteur, 2026-12-02 (naam) |

### Referentieconcept

*Entiteit.* Concept uit een referentiearchitectuur waaraan software wordt gekoppeld, "ingedeeld in applicatieservices, bedrijfsfuncties, GEMMA-domeinen". Specialisaties: referentiecomponent, technologiecomponent, bedrijfsobject. De catalogus is voorbereid op meer soorten dan de referentiecomponent.

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Referentieconcept; [document](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md)

Andere termen: GIV: Referentieconcept. PvE 74: GEMMA architectuurconcepten. GIV: ook `status`, niet overgenomen: de catalogus leest alleen de actuele release (besluit van de redacteur, 2026-12-03)

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Applicatieservice | Applicatieservices waarin het concept is ingedeeld. | waardenlijst Applicatieservice, 0..* | [#146](../../bronduidingen/issues/146.md) r3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Referentieconcept |
| Bedrijfsfunctie | Bedrijfsfuncties waarin het concept is ingedeeld. | waardenlijst Bedrijfsfunctie, 0..* | [#146](../../bronduidingen/issues/146.md) r3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Referentieconcept |
| Doelgroep | Doelgroepen van het concept. Afgeleid: uit de applicatieservices. | waardenlijst Doelgroep, 0..* | [#146](../../bronduidingen/issues/146.md) r3 |
| Externe URL | Link naar de pagina van het concept op GEMMA Online. Afgeleid: uit de basis-URL en het Object ID. *Andere termen:* Zie *basis-URL GEMMA Online* ([Begrippen](begrippen.md)) | URL, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (`externeURL`) ([Referentiearchitectuur 76](../eisen/referentiearchitectuur.md#76-doorverwijzen-naar-gemma-online)); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| GEMMA type | Welk soort GEMMA-concept een element is (Referentiecomponent, Standaard, Bedrijfsfunctie, …); met het ArchiMate-type de basis voor de filters. *Andere termen:* *GEMMA subtype* (Doelgroep, Domein): wordt uitgefaseerd ([#146](../../bronduidingen/issues/146.md) r4) | tekst, 1 | [#146](../../bronduidingen/issues/146.md) r3, r4; [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); besluit van de redacteur, 2026-12-03 (kardinaliteit) |
| Naam | Naam van het concept. | tekst, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |
| Omschrijving | Definitie uit het ingelezen model. | tekst, 0..1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Referentiearchitectuur 75](../eisen/referentiearchitectuur.md#75-uitleg-bij-gemma-concepten); besluit van de redacteur, 2026-12-03 (kardinaliteit) |

### Referentiecomponent

*Specialisatie.* Referentieconcept uit de GEMMA waarvoor een applicatie *geschikt* is; meer per applicatie.

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [#4](../../bronduidingen/issues/4.md) r5

Andere termen: PvE 2: classificeren op referentiearchitecturen

### Technologiecomponent

*Specialisatie.* Referentieconcept waarvoor systeemsoftware *geschikt* is.

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)

### Bedrijfsobject

*Specialisatie.* Referentieconcept voor een soort gegevens, zoals Zaak, Natuurlijk persoon of AdresseerbaarObject, afgeleid van het GGM; een applicatie beheert of raadpleegt het (*beheerd of geraadpleegd*), een koppeling wisselt het uit (*gegevensuitwisseling van*). Open: komt de lijst uit de GEMMA-release of uit het GGM ([todo](../../todo.md))?

Bron: [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen), Bedrijfsobject (afgeleid van GGM); besluit van de redacteur, 2026-12-03

Andere termen: Archi-model: Bedrijfsobject (afgeleid van GGM)

### GEMMA-domein

*Entiteit.* "Groepering van bedrijfsfuncties uit de GEMMA: de top van hun hiërarchie; een eigen filter in de catalogus." Hoort bij een referentiearchitectuur; een referentieconcept is erin *ingedeeld*, een afgeleide relatie zoals *Domeinfilter* van een referentiecomponent.

Bron: [document](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md), PvE 74; [#146](../../bronduidingen/issues/146.md) r3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), GEMMA-domein; besluiten van de redacteur, 2026-12-02 (begrip, naam)

Andere termen: GEMMA: `GEMMA subtype=Domein`. Document: domein

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Naam | Naam van het domein. | tekst, 1 | [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur) |

### Standaard, Standaardversie

*Entiteit.* Standaard uit de GEMMA, met versies die elk een eigen status hebben. Software ondersteunt een standaardversie (Compliancy); verplicht of aanbevolen is een eigenschap van de relatie tussen referentiecomponent en standaard (*Standaard van referentiecomponent*).

Bron: [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Standaardversie

Andere termen: PvE 1, 4: standaarden. GIV: ook beheerorganisatie, standaardtype, grondslag, modelverwijzing, compliancy-instrument en de statusgegevens van Forum Standaardisatie, niet overgenomen: geen eis gebruikt ze (besluit van de redacteur, 2026-12-03)

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Externe URL | Link naar de pagina van de standaard of standaardversie op GEMMA Online. Afgeleid: uit de basis-URL en het Object ID. | URL, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (`externeURL`); [Referentiearchitectuur 76](../eisen/referentiearchitectuur.md#76-doorverwijzen-naar-gemma-online); besluit van de redacteur, 2026-12-03 |
| Naam | Naam van de standaard of standaardversie, overgenomen uit de GEMMA. De catalogus stelt de naam van een standaardversie niet samen uit de naam van de standaard en de versie: in de GEMMA wijkt zij daar soms van af, zoals *SimplerInvoicing-UBL 1.0* bij de standaard *Peppol en SimplerInvoicing (e-Factureren)*. *Andere termen:* GIV: `volledigeNaam` | tekst, 1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [#284](../../bronduidingen/issues/284.md); besluit van de redacteur, 2026-12-03 (naam van de versie) |
| Omschrijving | Definitie uit het ingelezen model. | tekst, 0..1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Referentiearchitectuur 75](../eisen/referentiearchitectuur.md#75-uitleg-bij-gemma-concepten); besluit van de redacteur, 2026-12-03 |
| Status | Status van de standaardversie in de GEMMA. | waardenlijst Status standaardversie, 1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [Aanbod 1](../eisen/aanbod.md#1-zoeken-en-filteren-op-standaarden); besluit van de redacteur, 2026-12-03 (waardenlijst) |
| Versie | Aanduiding van de standaardversie. | tekst, 1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

### Relaties in Referentiearchitectuur

| Relatie | Definitie | Bron |
|---|---|---|
| Standaard van referentiecomponent | Een referentiecomponent vraagt een standaard, verplicht of aanbevolen; dezelfde standaard kan bij de ene referentiecomponent verplicht en bij de andere aanbevolen zijn. Uit de GEMMA. *Andere termen:* Archi-model: associatie *Aanbevolen/verplicht* | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); [Aanbod 1](../eisen/aanbod.md#1-zoeken-en-filteren-op-standaarden); besluit van de redacteur, 2026-12-03 |

#### Attributen van Standaard van referentiecomponent

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| Verbindingsrol | Of de standaard bij de referentiecomponent verplicht of aanbevolen is. | waardenlijst Verbindingsrol, 1 | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (`Verbindingsrol`); [Aanbod 1](../eisen/aanbod.md#1-zoeken-en-filteren-op-standaarden), [4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten) |

### Waardenlijsten in Referentiearchitectuur

| Waardenlijst en waarden | Definitie | Beheer | Bron |
|---|---|---|---|
| Applicatieservice | GEMMA-concept waarin referentieconcepten zijn ingedeeld: functionaliteit die referentiecomponenten leveren; een hiërarchie met de doelgroepen als wortel. Waarden uit de GEMMA. | GEMMA | [#146](../../bronduidingen/issues/146.md) r3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Referentieconcept |
| Bedrijfsfunctie | GEMMA-concept waarin referentieconcepten zijn ingedeeld: wat een gemeente doet; een hiërarchie onder de GEMMA-domeinen. Waarden uit de GEMMA. | GEMMA | [#146](../../bronduidingen/issues/146.md) r3; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur), Referentieconcept |
| Doelgroep | GEMMA-concept: ordening van applicatieservices naar de groep gebruikers, zoals inwoners en ondernemers. Waarden uit de GEMMA. *Andere termen:* GEMMA: `GEMMA subtype=Doelgroep` (wordt uitgefaseerd) | GEMMA | [#146](../../bronduidingen/issues/146.md) r3 |
| Status standaardversie | Status van een standaardversie in de GEMMA: in ontwikkeling, in gebruik, einde ondersteuning, teruggetrokken. *Andere termen:* GIV: Statuslijst (archief, geldend, in behandeling, in ontwikkeling) | GEMMA | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); besluit van de redacteur, 2026-12-03 |
| Verbindingsrol | Verplicht, aanbevolen. | GEMMA | [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (`Verbindingsrol`) |

## Alle objecten

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| ArchiMate-type | Het type van een element of relatie uit de GEMMA in het ingelezen ArchiMate-model, zoals ApplicationComponent (referentiecomponent), Constraint (standaard) of Association (relatie). Elk element en elke relatie uit de GEMMA heeft er een, ook een standaard; elementen zijn er met het GEMMA type op te filteren, relaties op het ArchiMate-type zelf. | tekst, 1 | [#146](../../bronduidingen/issues/146.md) r3; [#148](../../bronduidingen/issues/148.md) ([Referentiearchitectuur 74](../eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten)); besluit van de redacteur, 2026-12-03 (alle elementen en relaties uit de GEMMA) |
| Mutatiedatum | Datum van de laatste wijziging van het object in de catalogus; met haar haalt een bronsysteem de wijzigingen op ([API en informatiemodel 105](api-en-informatiemodel.md#105-het-gebruik-lezen-via-een-besloten-api)). Afgeleid: uit de laatste wijziging. *Andere termen:* GIV: `mutatiedatum`, bij Voorzieninggebruik | datum, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [API en informatiemodel 105](api-en-informatiemodel.md#105-het-gebruik-lezen-via-een-besloten-api); [Aanbod 20](../eisen/aanbod.md#20-statistieken); besluit van de redacteur, 2026-12-03 (alle objecten) |
| Object ID | Stabiele sleutel van een object. Bij een GEMMA-object (referentieconcept, standaard, standaardversie, cloud dienstverleningsmodel, buitengemeentelijke voorziening) een GUID die de GEMMA beheert: de sleutel voor de relatie van een applicatie met een referentieconcept over releases heen, voor de link naar GEMMA Online en voor deeplinks. Bij een object van de catalogus een sleutel die de catalogus toekent en die bij roundtrippen gelijk blijft. Ook een relatie heeft een Object ID als de catalogus haar als eigen object uitwisselt: in de AMEFF-export, zoals *gebruikt voor* en *geschikt voor*, en in de spreadsheet ([Aanbod 12a](../eisen/aanbod.md#12a-exporteren-naar-een-spreadsheet)). *Andere termen:* Niet te verwarren met het ArchiMate-ID (*identifier* in AMEFF), dat Archi genereert ([#148](../../bronduidingen/issues/148.md)) | tekst, 1 | [#148](../../bronduidingen/issues/148.md); [#69](../../bronduidingen/issues/69.md) r8; [document](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md), PvE 73; besluit van de redacteur, 2026-12-02 (roundtrippen, [Referentiearchitectuur 72](../eisen/referentiearchitectuur.md#72-applicatieoverzicht-exporteren-als-ameff-bestand)); besluit van de redacteur, 2026-12-03 (relaties) |
| Onvolledig | Markering van een object waaraan een gegeven ontbreekt dat de catalogus verplicht maakt, zoals een gemigreerd object of een gebruik dat via de API binnenkwam. Wanneer de beheerder het moet aanvullen: [Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) en [API en informatiemodel 107](api-en-informatiemodel.md#107-gebruik-registreren-via-een-besloten-api). Afgeleid: uit de ontbrekende verplichte gegevens. | ja/nee, 1 | besluit van de redacteur, 2026-12-02 ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren), [API en informatiemodel 107](api-en-informatiemodel.md#107-gebruik-registreren-via-een-besloten-api)); besluit van de redacteur, 2026-12-03 (gegeven) |

## Waardenlijsten

Elke waardenlijst noemt haar beheer (besluit van de redacteur, 2026-12-03). *Vast*: de waarden hebben werking in de eisen, en een wijziging is een nieuwe stand van het model. *Functioneel beheerder*: hij beheert de lijst in de catalogus en stelt de beginwaarden vast, uitgaande van de beginlijst in het model; een vaste waarde in zo'n lijst (Hosting, Testrapport) verwijdert hij niet (besluit van de redacteur, 2026-12-02; [Beheren content en configuratie 23](../eisen/beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen)). *GEMMA*: de lijst volgt de GEMMA; dat zijn de lijsten die in het model bij de referentiearchitectuur horen ([Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#referentiearchitectuur-view-informatiedomein-referentiearchitectuur)).

Nog open: de beginwaarden van Prijsmodel en de bevestiging van BIV-niveau, vragen aan de product owner ([todo](../../todo.md)).
