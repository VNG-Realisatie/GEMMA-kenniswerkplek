---
id: gemma-ggm-relatienamen
type: lijst
titel: BO-relaties
---

# BO-relaties

<!-- Gegenereerd door tools/gemma_ggm.py uit relatienamen.yaml. Wijzig het register, niet deze pagina. -->

De relaties tussen de bedrijfsobjecten van het GGM (2026-vng-ggm-3-0-0), afgeleid volgens besluit 1 van het plan [GGM 3.0.0 als GEMMA-GGM-model](../../../plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md). Een GGM-relatie tussen twee bedrijfsobjecten gaat mee. Elk data-object dat geen bedrijfsobject is, krijgt een type dat zegt wat er met zijn relaties gebeurt. Variant, Overerving en Uiteinde beslist het script, Opgaan, Schakel en Gedeeld de AI.

## Stand

| Type | Wat | Data-objecten |
|---|---|---|
| Variant | specialisatie, duplicaat of archiefkopie van één BO: de relaties gaan naar dat BO | zie [markering](markering.md) |
| Overerving | supertype met BO's als subtype: de relaties gaan naar de dichtstbijzijnde BO-subtypen (`naar`) | 10 |
| Opgaan | regel, onderdeel, fase, eigenschap of verzoek van één BO (`in`): dat BO neemt de relaties over | 63 |
| Schakel | per paar BO-buren dat de toets doorstaat één relatie (`relaties`) | 17 |
| Gedeeld | meer BO-buren, geen paar doorstaat de toets: vervalt met zijn relaties | 73 |
| Uiteinde | één BO-buur: vervalt met zijn relaties | 209 |

| Herkomst van de relatie | Aantal |
|---|---|
| rechtstreeks | 447 |
| variant | 148 |
| overerving | 60 |
| opgaan | 57 |
| schakel | 50 |

## Schakel

| Data-object | Beleidsdomein | Markering | BO-buren | Uitkomst | Grond en reden |
|---|---|---|---|---|---|
| Contact | 3 Economie | Gebeurtenis | NatuurlijkPersoon (met) · Vestiging (bij) | Vestiging – heeft contactpersoon – NatuurlijkPersoon | oordeel van de AI: contactpersoon van een vestiging |
| Informering | Jeugdbescherming en reclassering | Deel | Incident (informering) · NatuurlijkPersoon (informering) | Incident – informering aan – NatuurlijkPersoon | oordeel van de AI: de persoon die over dit incident is geïnformeerd |
| Invorderingsbasis | Terug- en invordering | Eigenschap | Debiteur (Debiteur heeft Invorderingsbasis) · Aflossingsplan (is gebaseerd op) | Aflossingsplan – betreft – Debiteur | oordeel van de AI: het aflossingsplan van deze debiteur |
| Inzet | HR | Koppeling | OrganisatorischeEenheid (inzet bij) · Aanstellingscontract (heeft inzet) · Functie (inzet voor functie) | Aanstellingscontract – inzet bij – OrganisatorischeEenheidHR; Aanstellingscontract – inzet voor functie – Functie | oordeel van de AI: inzet op grond van dit contract bij deze eenheid en in deze functie; eenheid–functie volgt er niet uit |
| Kandidaat | Inkoop | Koppeling | Gunning (betreft) · Leverancier (biedt aan) · NatuurlijkPersoon (betreft) · Aanbesteding Inhuur (ingediend voor) | Leverancier – biedt kandidaat aan voor – Aanbesteding Inhuur; Leverancier – biedt aan – NatuurlijkPersoon; Gunning – betreft – NatuurlijkPersoon | oordeel van de AI: kandidaat die deze leverancier voor deze aanbesteding aanbiedt, en de gegunde persoon |
| Krediethypotheek | Terug- en invordering | Deel | Vordering (is origine van) · Debiteur (Debiteur heeft afgesloten Krediethypotheek) | Debiteur – heeft – Vordering | oordeel van de AI: de vordering uit de krediethypotheek van deze debiteur |
| Kwalificatie | Inkoop | Eigenschap | Leverancier (heeft) · Aanbesteding (betreft) | Leverancier – is gekwalificeerd voor – Aanbesteding | oordeel van de AI: kwalificatie van deze leverancier voor deze aanbesteding |
| Leenbijstand | Terug- en invordering | Deel | Vordering (is origine van) · Debiteur (Debiteur heeft aangegaan Leenbijstand) | Debiteur – heeft – Vordering | oordeel van de AI: de vordering uit de leenbijstand van deze debiteur |
| Locatieonroerendezaak | Vastgoed | Eigenschap | AdresseerbaarObject (heeft Adresseerbaar object) · KadastraleOnroerendeZaak (heeft adres) | KadastraleOnroerendeZaak – heeft Adresseerbaar object – AdresseerbaarObject | oordeel van de AI: het adresseerbaar object op de locatie van deze onroerende zaak |
| Magazijnplaatsing | Archeologie | Koppeling | Artefact (vindbaar op) · Project (hoort bij) | Artefact – hoort bij – Project | oordeel van de AI: het artefact uit dit project |
| Object | RGBZPlus | Verzamelbegrip | MaatschappelijkeActiviteit (is) · NietNatuurlijkPersoon (is) · IMGeo-object (is) · Huishouden (is) · Ligplaats (is) · Zaak (betreft) · Buurt (is) · Pand (is) · IMGeo-object (is) · Standplaats (is) · KadastraalPerceel (is) · Vaartuig (is) · Ingezetene (Is) · KadastraleOnroerendeZaak (is) · Voertuig (is) · IMGeo-object (is) · OpenbareRuimte (is) · OpenbareRuimte (is) · Besluit (is) · Pand (is) · Buurt (is) · NatuurlijkPersoon (is) · VTH-Melding (betreft) → AdresseerbaarObject, Verblijfsobject, Woonplaats | Zaak – betreft – MaatschappelijkeActiviteit; VTH-Melding – betreft – MaatschappelijkeActiviteit; Zaak – betreft – NietNatuurlijkPersoon; VTH-Melding – betreft – NietNatuurlijkPersoon; Zaak – betreft – Inrichtingselement; VTH-Melding – betreft – Inrichtingselement; Zaak – betreft – Huishouden; VTH-Melding – betreft – Huishouden; Zaak – betreft – Ligplaats; VTH-Melding – betreft – Ligplaats; Zaak – betreft – Buurt; VTH-Melding – betreft – Buurt; Zaak – betreft – Pand; VTH-Melding – betreft – Pand; Zaak – betreft – Waterdeel; VTH-Melding – betreft – Waterdeel; Zaak – betreft – Standplaats; VTH-Melding – betreft – Standplaats; Zaak – betreft – KadastraalPerceel; VTH-Melding – betreft – KadastraalPerceel; Zaak – betreft – Vaartuig; VTH-Melding – betreft – Vaartuig; Zaak – betreft – Ingezetene; VTH-Melding – betreft – Ingezetene; Zaak – betreft – KadastraleOnroerendeZaak; VTH-Melding – betreft – KadastraleOnroerendeZaak; Zaak – betreft – Voertuig; VTH-Melding – betreft – Voertuig; Zaak – betreft – Kunstwerkdeel; VTH-Melding – betreft – Kunstwerkdeel; Zaak – betreft – OpenbareRuimte; VTH-Melding – betreft – OpenbareRuimte; Zaak – betreft – OpenbareRuimte; VTH-Melding – betreft – OpenbareRuimte; Zaak – betreft – Besluit; VTH-Melding – betreft – Besluit; Zaak – betreft – Pand; VTH-Melding – betreft – Pand; Zaak – betreft – Buurt; VTH-Melding – betreft – Buurt; Zaak – betreft – NatuurlijkPersoon; VTH-Melding – betreft – NatuurlijkPersoon | besluit van de redacteur: zaakobject als keuze-constructie, geen echt supertype; voorgelegd |
| Objectrelatie | Vastgoed | Koppeling | Vastgoedobject (heeft) · Rechtspersoon (heeft) | Rechtspersoon – heeft relatie met – Vastgoedobject | oordeel van de AI: relatie van deze rechtspersoon met dit vastgoedobject |
| Rol | HR | Koppeling | Werknemer (heeft) · OrganisatorischeEenheid (hoort bij) | Werknemer – heeft rol in – OrganisatorischeEenheidHR | oordeel van de AI: rol van deze werknemer in deze eenheid |
| Storting | Afval | Gebeurtenis | Pas (uitgevoerde storting) · Fractie (fractie) · Milieustraat (bij) | Pas – gebruikt bij – Milieustraat; Milieustraat – neemt in – Fractie | oordeel van de AI: storting met deze pas bij deze milieustraat, van een fractie die die milieustraat inneemt |
| Straatsectie | Parkeren | Indeling | Parkeervlak (bevat) · Parkeerzone (bevat) | Parkeerzone – bevat – Parkeervlak | oordeel van de AI: de parkeerzone bevat de parkeervlakken van haar straatsecties |
| Tarief | Generiek Jeugd en Wmo | Eigenschap | Contract (bevat) · Voorziening (heeft) · Leverancier (heeft) | Contract – bevat tarief voor – Voorziening | oordeel van de AI: het contract bevat het tarief voor deze voorziening |
| Zorgelijke Situatie | Jeugdbescherming en reclassering | Deel | Zorgmelding (naar aanleiding van) · Incident (berust op) | Zorgmelding – berust op – Incident | oordeel van de AI: de zorgmelding berust op dit incident |

## Opgaan

| Data-object | Beleidsdomein | Markering | BO-buren | Uitkomst | Grond en reden |
|---|---|---|---|---|---|
| Aankondiging | Inkoop | Deel | Aanbesteding (mondt uit) · Aanbesteding (mondt uit) | in Aanbesteding | oordeel van de AI: publicatie van een aanbesteding |
| Aanmelding | Schuldhulpverlening | Deel | Schuldhulptraject (resulteert in) · Schuldhulptraject (bevat) | in Schuldhulptraject | oordeel van de AI: fase van het schuldhulptraject |
| Aansluiting | Beheer Openbare Ruimte | Deel | Rioolstelsel (heeft deel) · Rioolstelsel (heeft deel) · Leiding (heeft deel) · Rioolstelsel (heeft deel) · Rioolstelsel (heeft deel) · Rioolstelsel (heeft deel) · Leiding (heeft deel) · Rioolstelsel (heeft deel) · Rioolstelsel (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Oppervlaktewater, Pand, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject | in Rioolstelsel | oordeel van de AI: huisaansluiting, onderdeel van het rioolstelsel |
| Aanvraag verlenging Inburgeringstermijn | Inburgering | Deel | Inburgeringstermijn (beoordeling Aanvraag) · Inburgeraar (heeft) | in Inburgeringstermijn | oordeel van de AI: verzoek dat tot verlenging van de inburgeringstermijn leidt |
| Activiteit | Musea | Deel | Programma (heeft) · Reservering (heeft) · Programma (bestaat uit) | in Programma | oordeel van de AI: onderdeel van het programma van een museum |
| Aflossingsafspraak | Terug- en invordering | Deel | Aflossing (Aflossingsafspraak bevat Aflossing) · Vordering (Aflossingsafspraak betreft Vordering) · Aflossingsplan (bevat) · Interventie (heeft betrekking op) | in Aflossingsplan | oordeel van de AI: onderdeel van het aflossingsplan |
| Agendapunt | Griffie | Deel | Stemming (hoort bij) · Vergadering (heeft) · Raadsstuk (behandelt) → Erfgoed Object | in Vergadering | oordeel van de AI: onderwerp van een vergadering |
| Bankafschriftregel | Financien | Deel | Bankafschrift (heeft) · Mutatie (leidt tot) · Betaling (komt voor op) | in Bankafschrift | oordeel van de AI: regel van een bankafschrift (oud afgeleid: leidt tot) |
| Begeleiding | Schuldhulpverlening | Deel | Schuldhulptraject (resulteert in) · Schuldhulptraject (bevat) · Schuldhulptraject (resulteert in) · Schuldhulptraject (resulteert in) · Schuldregeling (resulteert in) → NietNatuurlijkPersoon | in Schuldhulptraject | oordeel van de AI: fase van het schuldhulptraject |
| Begrotingregel | Financien | Deel | Doelstelling (betreft) · Product (betreft) · Kostenplaats (betreft) · Begroting (heeft) · Begroting (betreft) → Activa, Inkooporder, Mutatie, Werkorder | in Begroting | oordeel van de AI: regel van een begroting |
| Bouwdeel | Vastgoed | Deel | Vastgoedobject (bestaat uit) · Vastgoedobject (bestaat uit) · Werkbon (betreft) · MJOP (betreft) | in Vastgoedobject | oordeel van de AI: deel van een vastgoedobject |
| Bouwdeelelement | Vastgoed | Deel | Werkbon (betreft) · Vastgoedobject (bestaat uit) · MJOP (betreft) | in Vastgoedobject | oordeel van de AI: onderdeel van een bouwdeel van een vastgoedobject |
| Buisdeel | Beheer Openbare Ruimte | IMBOR-subtype | Leiding (heeft deel) · Leiding (heeft deel) | in Leiding | oordeel van de AI: segment van een leiding |
| Declaratieregel | Generiek Jeugd en Wmo | Deel | Toewijzing (is op basis van) · Client (betreft) · Beschikking (is voor) · Declaratie (valt binnen) | in Declaratie | oordeel van de AI: regel van een declaratie (oud afgeleid: betreft, betreft) |
| Drainageput | Beheer Openbare Ruimte | IMBOR-subtype | Functionele zonering (bevat) · Drainagestelsel (heeft deel) | in Drainagestelsel | oordeel van de AI: put in een drainagestelsel |
| Examenonderdeel | Inburgering | Deel | Examen (–) · Vrijstelling (vrijstelling voor) · Ontheffing (ontheffing voor) | in Examen | oordeel van de AI: onderdeel van een examen |
| Factuurregel | Financien | Deel | Inkooporder (betreft) · Heffing (in rekening gebracht op) · Mutatie (leidt tot) · Factuur (heeft) | in Factuur | oordeel van de AI: regel van een factuur (oud afgeleid: leidt tot) |
| Filterput | Beheer Openbare Ruimte | IMBOR-subtype | Functionele zonering (bevat) · Drainagestelsel (heeft deel) · Drainagestelsel (heeft deel) → Bord, Bouwwerk, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject | in Drainagestelsel | oordeel van de AI: put in een drainagestelsel |
| FormulierInhuur | Inkoop | Hulpmiddel | Document (–) · Kostenplaats (heeft) · Aanbesteding Inhuur (mondt uit in) · Medewerker (aanvrager) | in Aanbesteding Inhuur | oordeel van de AI: aanvraagformulier dat tot de aanbesteding inhuur leidt |
| FormulierVerlengingInhuur | Inkoop | Hulpmiddel | Medewerker (aanvrager) · Inkooporder (betreft) · Document (–) · Leverancier (ingehuurd via) · Medewerker (betreft) | in Inkooporder | oordeel van de AI: aanvraagformulier voor verlenging van een inhuur (inkooporder) |
| GenotenOpleiding | HR | Eigenschap | Opleiding (soort opleiding) · Werknemer (heeft genoten) | in Werknemer | oordeel van de AI: opleiding die een werknemer heeft gevolgd (oud afgeleid: heeft genoten) |
| Groeiplaats | Beheer Openbare Ruimte | Deel | Weginrichtingsobject (is verbonden met) · Vegetatieobject (is verbonden met) · Straatmeubilair (is verbonden met) | in Vegetatieobject | oordeel van de AI: groeiplaats van een boom |
| Hoofdstuk | Financien | Deel | Begroting (betreft) · Doelstelling (heeft) → Archief, Archiefstuk | in Begroting | oordeel van de AI: onderdeel van een begroting |
| Idealisatie | Omgevingswet | Eigenschap | Omgevingsdocument (heeft idealisatie) · Juridische Regel (heeft idealisatie) | in Juridische Regel | oordeel van de AI: interpretatie van de locatie van een juridische regel |
| InformatieEnAdvies | Schuldhulpverlening | Deel | Schuldhulptraject (resulteert in) · Schuldhulptraject (bevat) | in Schuldhulptraject | oordeel van de AI: fase van het schuldhulptraject |
| Inkomstenverhouding | Sociaal Domein Generiek | Deel | Inkomstencomponent (Inkomstenverhouding bevat Primair inkomstencompone) · Client (bevat) | in Client | oordeel van de AI: groepering van de inkomsten van een cliënt |
| Inkooporderregel | Financien | Deel | Kostenplaats (heeft) · Factuur (betreft) · Inkooporder (heeft) → Activa, Begroting, Mutatie, Werkorder | in Inkooporder | oordeel van de AI: regel van een inkooporder |
| Intake | Schuldhulpverlening | Deel | Schuldhulptraject (resulteert in) · Schuldhulptraject (resulteert in) · Schuldhulptraject (resulteert in ) · Schuldhulptraject (resulteert in) · Schuldhulptraject (bevat) | in Schuldhulptraject | oordeel van de AI: fase van het schuldhulptraject |
| Interventieverzoek | Terug- en invordering | Deel | Interventie (initieert) · Aflossingsplan (heeft betrekking op) | in Interventie | oordeel van de AI: verzoek dat tot een interventie leidt |
| Leveringscomponent | Diensten | Deel | Vordering (Leveringscomponent levert Vordering) · Kostenplaats (heeft) → Aanvraag, Beschikking, Besluit, Dienst | in Dienst | oordeel van de AI: samenstellend deel van een dienst |
| Lining | Beheer Openbare Ruimte | IMBOR-subtype | Leiding (heeft deel) · Leiding (heeft deel) | in Leiding | oordeel van de AI: bekleding van een leiding |
| LocatieaanduidingWozObject | Vastgoed | Eigenschap | Nummeraanduiding (verwijst naar) · WOZ-object (heeft) | in WOZ-object | oordeel van de AI: nadere locatie van een WOZ-object |
| MJOP-Item | Vastgoed | Deel | MJOP (bestaat uit) · Vastgoedobject (betreft) · Vastgoedobject (betreft) · Vastgoedobject (betreft) | in MJOP | oordeel van de AI: onderdeel van een MJOP |
| Nazorg | Schuldhulpverlening | Deel | Schuldhulptraject (resulteert in) · Schuldhulptraject (resulteert in) · Schuldhulptraject (bevat) | in Schuldhulptraject | oordeel van de AI: fase van het schuldhulptraject |
| Onderwijsloopbaan | Onderwijs | Deel | Leerling (heeft) · School (kent) | in Leerling | oordeel van de AI: loopbaan van een leerling |
| Ontluchter | Beheer Openbare Ruimte | IMBOR-subtype | Leiding (heeft deel) · Leiding (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject | in Leiding | oordeel van de AI: toestel aan een leiding |
| Ontspanningsventiel | Beheer Openbare Ruimte | IMBOR-subtype | Leiding (heeft deel) · Leiding (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject | in Leiding | oordeel van de AI: ventiel aan een persleiding |
| Ophaalmoment | Afval | Gebeurtenis | Route (heeft) · Container (gelost) → AanvraagOfMelding | in Rit | oordeel van de AI: stop tijdens een rit |
| Oplossing | Schuldhulpverlening | Deel | Schuldhulptraject (bevat) · Schuldregeling (resulteert in) · Schuldhulptraject (resulteert in) → NietNatuurlijkPersoon | in Schuldhulptraject | oordeel van de AI: fase van het schuldhulptraject |
| Prijsregel | Afval | Deel | Fractie (betreft) · Prijsafspraak (heeft) | in Prijsafspraak | oordeel van de AI: regel van een prijsafspraak (oud afgeleid: betreft) |
| Proces-verbaal-MOOR-melding | Beheer Openbare Ruimte | Deel | MOOR-melding (betreft) · Document (heeft) · Medewerker (verleent) | in MOOR-melding | oordeel van de AI: verslag bij een MOOR-melding |
| Profiel | Sociaal Domein Generiek | Deel | Client (heeft) · Client (bevat) · Vermogenscomponent (bevat) | in Client | oordeel van de AI: bundeling van gegevens van een cliënt |
| Projectactiviteit | Omgevingswet | Deel | Project (heeft) · Project (uitgevoerd op) · Document (heeft betrekking op) · Verzoek (gedefinieerd door) · Verzoek (betreft) | in Project | oordeel van de AI: activiteit binnen een project |
| Projectlocatie | Omgevingswet | Eigenschap | Project (heeft) · Project (uitgevoerd op) · Verzoek (betreft) → Activiteit, Gebiedsaanwijzing, Juridische Regel, Norm, Omgevingsdocument, Toepasbare Regel | in Project | oordeel van de AI: locatie van een project |
| Put | Archeologie | Deel | Project (heeft locatie) · Project (heeft) · Project (heeft) | in Project | oordeel van de AI: put in een opgraving (project) |
| Rapportagemoment | Subsidies | Deel | Document (heeft) · Subsidie (heeft) · Rechtspersoon (projectleider) | in Subsidie | oordeel van de AI: verantwoordingsmoment van een subsidie |
| Regeltekst | Omgevingswet | Deel | Omgevingsdocument (bevat) · Juridische Regel (is opgenomen in) · Juridische Regel (heeft idealisatie) → Activiteit, Gebiedsaanwijzing, Norm, Project, Toepasbare Regel, Verzoek | in Omgevingsdocument | oordeel van de AI: artikel of lid van een omgevingsdocument |
| Rit | Afval | Gebeurtenis | Route (volgens) · Route (heeft) → AanvraagOfMelding, Container | in Route | oordeel van de AI: uitvoering van een inzamelroute |
| Rondleiding | Musea | Deel | Programma (heeft) · Tentoonstelling (voor) | in Programma | oordeel van de AI: onderdeel van het programma van een museum |
| Sollicitatiegesprek | HR | Deel | Sollicitatie (in kader van) · Werknemer (doet sollicitatiegesprek) · NatuurlijkPersoon (kandidaat) | in Sollicitatie | oordeel van de AI: gesprek in het kader van een sollicitatie |
| Specificatie | Omgevingswet | Deel | Verzoek (bevat) · Project (gedefinieerd door) | in Verzoek | oordeel van de AI: opgave van de onderdelen van een verzoek |
| Spoor | Archeologie | Deel | Project (heeft) · Project (heeft) | in Vlak | oordeel van de AI: spoor in een vlak |
| Stabilisatie | Schuldhulpverlening | Deel | Schuldhulptraject (resulteert in) · Schuldhulptraject (bevat) · Schuldhulptraject (resulteert in ) · Schuldregeling (resulteert in) | in Schuldhulptraject | oordeel van de AI: fase van het schuldhulptraject |
| StartformulierAanbesteden | Inkoop | Hulpmiddel | Zaak (betreft) · Medewerker (dient in) · Aanbesteding (mondt uit) · Aanbesteding (mondt uit) | in Aanbesteding | oordeel van de AI: startformulier dat tot de aanbesteding leidt |
| Taak | Subsidies | Deel | Rechtspersoon (projectleider) · Subsidie (heeft) | in Subsidie | oordeel van de AI: activiteiten in het kader van een subsidie |
| Team | Samenwerkomgeving | Deel | Samenwerkomgeving (heeft samenwerkomgevingen) → Medewerker | in Samenwerkomgeving | oordeel van de AI: groep leden van een samenwerkomgeving |
| Terugvorderingsverzoek | Terug- en invordering | Deel | Dienst (Terugvorderingsverzoek betreft Dienst) · Vordering (leidt tot) · Client (betreft) | in Vordering | oordeel van de AI: verzoek dat tot een vordering leidt |
| Uitnodiging | Inkoop | Deel | Leverancier (gericht aan) · Aanbesteding Inhuur (betreft) | in Aanbesteding Inhuur | oordeel van de AI: uitnodiging in een aanbesteding inhuur |
| Vastgoedcontractregel | Vastgoed | Deel | Verhuurbaar Eenheid (betreft) · Vastgoedobject (heeft) · Vastgoed Contract (heeft) | in Vastgoed Contract | oordeel van de AI: regel van een vastgoedcontract (oud afgeleid: heeft, heeft) |
| Vlak | Archeologie | Deel | Project (heeft) · Project (heeft) | in Put | oordeel van de AI: vlak in een put |
| Vulling | Archeologie | Deel | Vondst (heeft) · Project (heeft) | in Spoor | oordeel van de AI: vulling van een spoor |
| Zwembad | Sport | Deel | Pand (is onderdeel van) · Sportlocatie (ligt op) | in Pand | oordeel van de AI: bassin in een zwembadgebouw |
| locatie | Archeologie | Eigenschap | Project (heeft locatie) · Project (wordt begrensd door) | in Project | oordeel van de AI: plaats van een put of opgraving |

## Gedeeld

| Data-object | Beleidsdomein | Markering | BO-buren | Uitkomst | Grond en reden |
|---|---|---|---|---|---|
| Adresaanduiding | RSGBPlus | Techniek | Nummeraanduiding (verwijst naar) · Nummeraanduiding (verwijst naar) |  | oordeel van de AI: gegevensgroep met twee relaties naar Nummeraanduiding; de self loop zegt niets |
| Afsluiter | Beheer Openbare Ruimte | IMBOR-subtype | Functionele zonering (bevat) · Leiding (is verbonden met) |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Apparaat | Beheer Openbare Ruimte | Verzamelbegrip | Rioolstelsel (heeft deel) · Installatie (is verbonden met) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Kunstwerk, Leiding, Oppervlaktewater, Pand, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-systeembegrip zonder eigen beheer; uit A–X–B volgt niets over dít A en dít B |
| Armatuur | Beheer Openbare Ruimte | IMBOR-subtype | Installatie (heeft deel) · Pand (heeft deel) · Bord (heeft deel) · Kunstwerk (heeft deel) · Bord (heeft deel) · Bouwwerk (heeft deel) · Vegetatieobject (is verbonden met) · Bord (heeft deel) · Bord (heeft deel) · Leiding (is verbonden met) · Bord (heeft deel) · Straatmeubilair (heeft deel) · Bord (heeft deel) · Bord (heeft deel) → Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Oppervlaktewater, Rioolstelsel, Sensor, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Bedrijfsprocestype | RGBZPlus | Indeling | Zaaktype (heeft) · Bedrijfsproces (is van) → VTHzaak, Zaak |  | oordeel van de AI: typering; uit de gedeelde indeling volgt niets over dít bedrijfsproces en dít zaaktype |
| Begeleidingssoort | Schuldhulpverlening | Indeling | NietNatuurlijkPersoon (dienstverlening) · Schuldhulptraject (soort) |  | oordeel van de AI: typering van begeleiding, gedeeld |
| Belijning | Sport | Deel | Binnenlocatie (heeft) · Veld (heeft) |  | oordeel van de AI: onderdeel van een veld of binnenlocatie, gedeeld |
| CPV-code | Inkoop | Referentie | Aanbesteding Inhuur (valt onder) · Aanbesteding (valt onder) → Inkooporder |  | oordeel van de AI: Europese codelijst, gedeeld referentiegegeven |
| Categorie | Inkoop | Indeling | Leverancier (gekwalificeerd) · Aanbesteding Inhuur (valt binnen) |  | oordeel van de AI: gedeelde indeling van leveranciers en aanbestedingen |
| Categorie | Afval | Indeling | AanvraagOfMelding (hoofdcategorie) · AanvraagOfMelding (subcategorie) |  | oordeel van de AI: indeling van meldingen; de self loop zegt niets |
| Constructielaag | Beheer Openbare Ruimte | Deel | Groenobject (heeft deel) · Drainagestelsel (heeft deel) → Bord, Bouwwerk, Functionele zonering, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Constructieonderdeel | Beheer Openbare Ruimte | Deel | Bouwwerk (heeft deel) · Leiding (heeft deel) · Leiding (heeft deel) · Bouwwerk (heeft deel) · Rioolstelsel (heeft deel) · Leiding (heeft deel) · Bouwwerk (heeft deel) · Bouwwerk (heeft deel) · Groenobject (heeft deel) · Bouwwerk (heeft deel) · Leiding (heeft deel) · Bouwwerk (heeft deel) · Leiding (heeft deel) · Leiding (heeft deel) · Oppervlaktewater (heeft deel) · Installatie (heeft deel) · Drainagestelsel (heeft deel) · Bouwwerk (heeft deel) → Bord, Functionele zonering, IMGeo-object, Kunstwerk, Pand, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Containertype | Afval | Indeling | Container (soort) · AanvraagOfMelding (betreft) → Route |  | oordeel van de AI: typering van containers, gedeeld |
| Deur | Beheer Openbare Ruimte | IMBOR-subtype | Pand (heeft deel) · IMGeo-object (heeft deel) · Kunstwerk (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, Installatie, Leiding, Oppervlaktewater, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Domein/Taakveld | ICT | Indeling | Dienst (valt binnen) · Product (valt binnen) |  | oordeel van de AI: gedeelde indeling van diensten en producten |
| Elektriciteitskast | Beheer Openbare Ruimte | IMBOR-subtype | Weginrichtingsobject (heeft deel) · Leiding (is verbonden met) · Leiding (is verbonden met) · Sensor (is verbonden met) · Leiding (is verbonden met) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Oppervlaktewater, Pand, Rioolstelsel, Straatmeubilair, Vegetatieobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Formuliersoort | 10 Dienstverlening | Indeling | Zaaktype (is aanleiding voor) · AanvraagOfMelding (aanvraag met ) |  | oordeel van de AI: typering van formulieren, gedeeld |
| Foto | 99 Kern | Hulpmiddel | Beschermde Status (monument fotos) · VTH-Melding (heeft) · Erfgoed Object (betreft) |  | oordeel van de AI: beeldbestand bij verschillende objecten, gedeeld |
| Fundering | Beheer Openbare Ruimte | IMBOR-subtype | Oppervlaktewater (heeft deel) · Kunstwerk (heeft deel) · Functionele zonering (heeft deel) · Leiding (heeft deel) · Pand (heeft deel) · Groenobject (heeft deel) · Bouwwerk (heeft deel) → Bord, Drainagestelsel, IMGeo-object, Installatie, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| FysiekObject | Beheer Openbare Ruimte | IMBOR-bovenlaag | → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: abstracte IMBOR-indeling; Overerving zou haar algemene ruimtelijke relaties (heeft deel, bevat) over alle hoofdgroepen uitsmeren, en die zeggen niets over dít A en dít B |
| Gebied | RSGBPlus | Indeling | Buurt (komt overeen) · Nummeraanduiding (ligt in) · Nummeraanduiding (ligt in) · Buurt (komt overeen) |  | oordeel van de AI: gedeelde gebiedsindeling |
| GeboorteIngeschrevenNatuurlijkPersoon | RSGBPlus | Techniek | Woonplaats (heeft plaatsgevonden in ) · Woonplaats (heeft plaatsgevonden in) |  | oordeel van de AI: gegevensgroep met twee relaties naar Woonplaats; de self loop zegt niets |
| Gebouwcomponent | Beheer Openbare Ruimte | Deel | Bouwwerk (heeft deel) · Pand (heeft deel) → Bord, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: onderdeel van een gebouw of bouwwerk, gedeeld |
| Gebruiksdoel | Vastgoed | Indeling | Verblijfsobject (heeft) · AdresseerbaarObject (heeft) |  | oordeel van de AI: indeling van gebouwde objecten, gedeeld |
| Geo-object | Beheer Openbare Ruimte | IMBOR-bovenlaag | Straatmeubilair (staat op) |  | oordeel van de AI: abstracte IMBOR-indeling; Overerving zou haar algemene ruimtelijke relaties (heeft deel, bevat) over alle hoofdgroepen uitsmeren, en die zeggen niets over dít A en dít B |
| Grondwatersysteem | Beheer Openbare Ruimte | Verzamelbegrip | Functionele zonering (heeft deel) · Drainagestelsel (heeft deel) |  | oordeel van de AI: IMBOR-systeembegrip zonder eigen beheer; uit A–X–B volgt niets over dít A en dít B |
| Hoofdrekening | Financien | Indeling | Kostenplaats (heeft) · Mutatie (van) · Begroting (betreft) · Inkooporder (wordt geschreven op) · Activa (heeft) · Mutatie (naar) · Inkooporder (wordt geschreven op) · Werkorder (heeft) |  | oordeel van de AI: grootboekrekening, een indeling van de boekhouding die veel objecten delen |
| Indeling | Archief | Indeling | Archiefstuk (valt binnen) · Archief (hoort bij) |  | oordeel van de AI: indeling van een archief, gedeeld |
| Inlaat | Beheer Openbare Ruimte | IMBOR-subtype | Rioolstelsel (heeft deel) · Leiding (heeft deel) · Leiding (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Oppervlaktewater, Pand, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Kast | Beheer Openbare Ruimte | Verzamelbegrip | Rioolstelsel (heeft deel) · Installatie (is verbonden met) · Rioolstelsel (heeft deel) · Leiding (is verbonden met) · Leiding (is verbonden met) · Leiding (is verbonden met) · Rioolstelsel (heeft deel) · Rioolstelsel (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Kunstwerk, Oppervlaktewater, Pand, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-systeembegrip zonder eigen beheer; uit A–X–B volgt niets over dít A en dít B |
| Klantbeoordeling | 10 Dienstverlening | Eigenschap | OrganisatorischeEenheid (heeft) · Zaak (heeft) · ProductOfDienst (heeft) · Rechtspersoon (doet) |  | oordeel van de AI: oordeel over zaak, eenheid of product; geen paar volgt eruit |
| Kolk | Beheer Openbare Ruimte | IMBOR-subtype | Kunstwerk (heeft deel) · Functionele zonering (bevat) · Rioolstelsel (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Groenobject, IMGeo-object, Installatie, Leiding, Oppervlaktewater, Pand, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Kunstwerkdeel | Beheer Openbare Ruimte | Deel | Kunstwerk (heeft deel) · Kunstwerk (heeft deel) · Kunstwerk (heeft deel) · Bouwwerk (heeft deel) · Pand (heeft deel) · Kunstwerk (heeft deel) · Kunstwerk (heeft deel) · Kunstwerk (heeft deel) · Kunstwerk (heeft deel) |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Ligplaats | RSGBPlus | Archiefkopie | → AdresseerbaarObject, Besluit, Buurt, Huishouden, IMGeo-object, Ingezetene, KadastraalPerceel, KadastraleOnroerendeZaak, Ligplaats, MaatschappelijkeActiviteit, NatuurlijkPersoon, NietNatuurlijkPersoon, OpenbareRuimte, Pand, Standplaats, VTH-Melding, Vaartuig, Verblijfsobject, Voertuig, Woonplaats, Zaak |  | oordeel van de AI: archiefkopie zonder levende kopie in de markering |
| Locatie | 99 Kern | Eigenschap | Verzoek (betreft) · Activiteit (is verbonden met) · Toepasbare Regel (betreft) · Project (betreft) · Juridische Regel (werkingsgebied) · Gebiedsaanwijzing (verwijst naar) · Omgevingsdocument (werkingsgebied) → Norm |  | oordeel van de AI: ruimtelijke afbakening die veel objecten delen |
| Locatie | Afval | Deel | Route (gaat langs) · AanvraagOfMelding (betreft) · Route (gestopt op) · Container (heeft) |  | oordeel van de AI: halteplaats die route, melding en container delen; geen paar volgt eruit |
| Logboek | Beheer Openbare Ruimte | Deel | Melding (bevat) · IMGeo-object (heeft) · Pand (heeft) · Nummeraanduiding (heeft) · Functionele zonering (heeft) · Bord (heeft) · Leiding (heeft) · Verblijfsobject (heeft) · Verhardingsobject (heeft) · Sensor (heeft) · Rioolstelsel (heeft) · Drainagestelsel (heeft) · Kunstwerk (heeft) · Vegetatieobject (heeft) · Oppervlaktewater (heeft) · Weginrichtingsobject (heeft) · Verlichtingsobject (heeft) · Installatie (heeft) · Groenobject (heeft) · Straatmeubilair (heeft) · Terreindeel (heeft) · Bouwwerk (heeft) |  | oordeel van de AI: logboek van een beheerobject; Melding betreft Beheerobject dekt het paar al |
| Mechanische afsluiter | Beheer Openbare Ruimte | IMBOR-subtype | Leiding (is verbonden met) · Kunstwerk (heeft deel) · Bouwwerk (is onderdeel van) → Bord, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Meetinrichting | Beheer Openbare Ruimte | Verzamelbegrip | Leiding (heeft deel) · Sensor (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Oppervlaktewater, Pand, Rioolstelsel, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-systeembegrip zonder eigen beheer; uit A–X–B volgt niets over dít A en dít B |
| Notitie | ICT | Eigenschap | Medewerker (auteur) · Applicatie (heeft notities) |  | oordeel van de AI: aantekening; uit applicatie en auteur volgt geen relatie |
| Onderzoek | BAG | Eigenschap | Standplaats (objectidentificatie) · Pand (objectidentificatie) · Nummeraanduiding (objectidentificatie) · Ligplaats (objectidentificatie) · OpenbareRuimte (objectidentificatie) · Verblijfsobject (objectidentificatie) · Woonplaats (objectidentificatie) |  | oordeel van de AI: status 'in onderzoek' die alle BAG-objecten delen |
| OntbindingHuwelijk/geregistreerdPartnerschap | RSGBPlus | Techniek | Woonplaats (is ontbonden in) · Woonplaats (is ontbonden in) |  | oordeel van de AI: gegevensgroep met twee relaties naar Woonplaats; de self loop zegt niets |
| Oplossingssoort | Schuldhulpverlening | Indeling | NietNatuurlijkPersoon (dienstverlening) · Schuldhulptraject (soort) |  | oordeel van de AI: typering van oplossingen, gedeeld |
| Oppervlaktewatersysteem | Beheer Openbare Ruimte | Verzamelbegrip | Oppervlaktewater (heeft deel) · Leiding (heeft deel) · Functionele zonering (heeft deel) · Leiding (heeft deel) |  | oordeel van de AI: IMBOR-systeembegrip zonder eigen beheer; uit A–X–B volgt niets over dít A en dít B |
| OverlijdenIngeschrevenNatuurlijkPersoon | RSGBPlus | Techniek | Woonplaats (heeft plaatsegevonden in) · Woonplaats (heeft plaatsgevonden in) |  | oordeel van de AI: gegevensgroep met twee relaties naar Woonplaats; de self loop zegt niets |
| Overstortconstructie | Beheer Openbare Ruimte | IMBOR-subtype | Bouwwerk (heeft deel) · Bouwwerk (heeft deel) · Leiding (heeft deel) → Bord, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Paalconstructie | Beheer Openbare Ruimte | Deel | Bord (is verbonden met) · Sensor (is verbonden met) → Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: draagconstructie die bord en sensor delen |
| Periode | 99 Kern | Eigenschap | Begroting (binnen) · Begroting (valt binnen) · Archief (stamt uit) · Archiefstuk (stamt uit) |  | oordeel van de AI: tijdsduur die veel objecten delen |
| Postadres | RSGBPlus | Techniek | Woonplaats (heeft als correspondentieadres postadres in) · Woonplaats (heeft als correspondentieadres postadres in) |  | oordeel van de AI: gegevensgroep met twee relaties naar Woonplaats; de self loop zegt niets |
| Prijs | Musea | Eigenschap | Product (heeft prijs) · Balieverkoop (tegen prijs) |  | oordeel van de AI: prijs die product en balieverkoop delen; geen paar volgt eruit |
| Productie-eenheid | Musea | Hulpmiddel | Leverancier (betreft) · Reservering (betreft) |  | oordeel van de AI: productiemiddel; uit reservering en leverancier volgt geen relatie |
| Producttype | 1 Veiligheid en Vergunningen | Indeling | VTHzaak (Heeft) · Zaak (heeft product) · Zaaktype (heeft) → Bedrijfsproces |  | oordeel van de AI: typering van producten, gedeeld |
| Put | Beheer Openbare Ruimte | Deel | Installatie (is verbonden met) · Sensor (is onderdeel van) · Leiding (is verbonden met) · Sensor (is onderdeel van) · Bouwwerk (heeft deel) · Rioolstelsel (heeft deel) · Functionele zonering (bevat) · Sensor (is onderdeel van) · Rioolstelsel (heeft deel) → Bord, Drainagestelsel, Groenobject, IMGeo-object, Kunstwerk, Oppervlaktewater, Pand, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Regelinrichting | Beheer Openbare Ruimte | Verzamelbegrip | Sensor (heeft deel) · Leiding (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Oppervlaktewater, Pand, Rioolstelsel, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-systeembegrip zonder eigen beheer; uit A–X–B volgt niets over dít A en dít B |
| ReëelObject | Beheer Openbare Ruimte | IMBOR-bovenlaag | → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: abstracte IMBOR-indeling; Overerving zou haar algemene ruimtelijke relaties (heeft deel, bevat) over alle hoofdgroepen uitsmeren, en die zeggen niets over dít A en dít B |
| Rioleringsgebied | Beheer Openbare Ruimte | IMBOR-subtype | Functionele zonering (heeft deel) · Rioolstelsel (is onderdeel van) |  | oordeel van de AI: IMBOR-gebiedsindeling; uit waterbeheergebied en rioolstelsel volgt niets |
| Rioolput | Beheer Openbare Ruimte | IMBOR-subtype | Drainagestelsel (heeft deel) · Rioolstelsel (heeft deel) · Rioolstelsel (heeft deel) · Leiding (is verbonden met) · Drainagestelsel (heeft deel) · Installatie (heeft deel) · Rioolstelsel (heeft deel) · Sensor (is onderdeel van) · Functionele zonering (heeft deel) · Rioolstelsel (heeft deel) · Functionele zonering (bevat) · Rioolstelsel (heeft deel) → Bord, Bouwwerk, Groenobject, IMGeo-object, Kunstwerk, Oppervlaktewater, Pand, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| RuimtelijkGebied | Beheer Openbare Ruimte | Verzamelbegrip |  |  | oordeel van de AI: abstract IMBOR-begrip; de self loop heeft deel zou alle combinaties van subtypen verbinden |
| SluitingOfAangaanHuwelijkOfGeregistreerdPartnerschap | RSGBPlus | Techniek | Woonplaats (is gesloten/aangegaan in) · Woonplaats (is gesloten/aangegaan in ) |  | oordeel van de AI: gegevensgroep met twee relaties naar Woonplaats; de self loop zegt niets |
| Standplaats | RSGBPlus | Archiefkopie | → AdresseerbaarObject, Besluit, Buurt, Huishouden, IMGeo-object, Ingezetene, KadastraalPerceel, KadastraleOnroerendeZaak, Ligplaats, MaatschappelijkeActiviteit, NatuurlijkPersoon, NietNatuurlijkPersoon, OpenbareRuimte, Pand, Standplaats, VTH-Melding, Vaartuig, Verblijfsobject, Voertuig, Woonplaats, Zaak |  | oordeel van de AI: archiefkopie zonder levende kopie in de markering |
| Stelsel | Beheer Openbare Ruimte | Verzamelbegrip | Sensor (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-systeembegrip zonder eigen beheer; uit A–X–B volgt niets over dít A en dít B |
| Thema | Omgevingswet | Indeling | Juridische Regel (heeft thema) · Omgevingsdocument (heeft thema) |  | oordeel van de AI: thema dat juridische regels en regelteksten delen |
| Transportsysteem | Beheer Openbare Ruimte | Verzamelbegrip | Rioolstelsel (is onderdeel van) · Functionele zonering (heeft deel) · Rioolstelsel (heeft deel) |  | oordeel van de AI: IMBOR-systeembegrip zonder eigen beheer; uit A–X–B volgt niets over dít A en dít B |
| Uithouder | Beheer Openbare Ruimte | IMBOR-subtype | Bord (is verbonden met) · Sensor (is verbonden met) → Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Uitvoerende instantie | Omgevingswet | Deel | Verzoek (behandelaar) · Medewerker (werkt bij) |  | oordeel van de AI: organisatieonderdeel; uit verzoek en medewerker volgt geen relatie |
| VerblijfadresIngeschrevenNatuurlijkPersoon | RSGBPlus | Techniek | Ligplaats (verblijft op) · AdresseerbaarObject (is ingeschreven op) · Verblijfsobject (verblijft in) · Standplaats (verblijft op) · Verblijfsobject (is ingeschreven op) · AdresseerbaarObject (is ingeschreven op) · Woonplaats (verblijft op) · Woonplaats (verblijft op locatie in) · Verblijfsobject (verblijft in) → Besluit, Buurt, Huishouden, IMGeo-object, Ingezetene, KadastraalPerceel, KadastraleOnroerendeZaak, MaatschappelijkeActiviteit, NatuurlijkPersoon, NietNatuurlijkPersoon, OpenbareRuimte, Pand, VTH-Melding, Vaartuig, Voertuig, Zaak |  | oordeel van de AI: gegevensgroep met de verblijfplaats van een ingeschrevene; geen paar volgt eruit |
| VestigingVanZaakbehandelendeOrganisatie | RGBZPlus | Hulpmiddel | OrganisatorischeEenheid (is gehuisvest in) · Aanstellingscontract (is op vestiging) · Klantcontact (locatie) · Balieafspraak (locatie) |  | oordeel van de AI: vestiging die veel objecten delen |
| Video-opname | 99 Kern | Hulpmiddel | Vergadering (betreft) · Erfgoed Object (betreft) · Vergadering (betreft) |  | oordeel van de AI: beeldbestand bij verschillende objecten, gedeeld |
| Virtuele ruimte | Beheer Openbare Ruimte | IMBOR-bovenlaag | Leiding (heeft deel) · Bouwwerk (heeft deel) · Functionele zonering (heeft deel) · Rioolstelsel (heeft deel) → Bord, Drainagestelsel, Groenobject, IMGeo-object, Installatie, Kunstwerk, Oppervlaktewater, Pand, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: abstracte IMBOR-indeling; Overerving zou haar algemene ruimtelijke relaties (heeft deel, bevat) over alle hoofdgroepen uitsmeren, en die zeggen niets over dít A en dít B |
| Wandarm | Beheer Openbare Ruimte | IMBOR-subtype | Sensor (is verbonden met) · Pand (is verbonden met) · Bord (is verbonden met) → Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Rioolstelsel, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Waterslagvoorziening | Beheer Openbare Ruimte | IMBOR-subtype | Rioolstelsel (heeft deel) · Bouwwerk (heeft deel) |  | oordeel van de AI: IMBOR-onderdeel dat bij veel beheerobjecten hoort; uit A–X–B volgt niets over dít A en dít B |
| Winkelvloeroppervlak | 3 Economie | Eigenschap | Verblijfsobject (heeft) · AdresseerbaarObject (heeft) · AdresseerbaarObject (heeft) |  | oordeel van de AI: eigenschap van een gebouwd object; Opgaan zou Verblijfsobject–AdresseerbaarObject maken |
| Zaal | Musea | Hulpmiddel | Tentoonstelling (–) · Reservering (betreft) |  | oordeel van de AI: zaal die tentoonstelling en reservering delen; geen paar volgt eruit |

## Overerving

| Data-object | Beleidsdomein | Markering | BO-buren | Uitkomst | Grond en reden |
|---|---|---|---|---|---|
| AdresseerbaarObjectAanduiding | RSGBPlus | Verzamelbegrip |  | AdresseerbaarObject, Verblijfsobject | script |
| Beheerobject | Beheer Openbare Ruimte | IMBOR-subtype |  | Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Nummeraanduiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Terreindeel, Vegetatieobject, Verblijfsobject, Verhardingsobject, Verlichtingsobject, Weginrichtingsobject | script |
| BenoemdObject | RSGBPlus | Verzamelbegrip |  | AdresseerbaarObject, Verblijfsobject | script |
| Constructie | Beheer Openbare Ruimte | IMBOR-bovenlaag |  | Bord, Bouwwerk, IMGeo-object, Installatie, Kunstwerk, Leiding, Pand, Sensor, Straatmeubilair, Weginrichtingsobject | script |
| GebouwdObject | RSGBPlus | Verzamelbegrip |  | AdresseerbaarObject, Verblijfsobject | script |
| Linkbaar CMDB-item | ICT | Verzamelbegrip |  | Applicatie, Database, Server | script |
| Meubilair | Beheer Openbare Ruimte | Verzamelbegrip |  | Straatmeubilair | script |
| Object | Beheer Openbare Ruimte | IMBOR-bovenlaag |  | Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Nummeraanduiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Terreindeel, Vegetatieobject, Verblijfsobject, Verhardingsobject, Verlichtingsobject, Weginrichtingsobject | script |
| Primair inkomstencomponent | Sociaal Domein Generiek | Verzamelbegrip |  | Inkomstencomponent | script |
| Secundair inkomstencomponent | Sociaal Domein Generiek | Verzamelbegrip |  | Inkomstencomponent | script |

## Uiteinde

| Data-object | Beleidsdomein | Markering | BO-buren | Uitkomst | Grond en reden |
|---|---|---|---|---|---|
| AOMStatus | 1 Veiligheid en Vergunningen | Eigenschap | AanvraagOfMelding (heeft) |  | script |
| Aandachtspunt | Inburgering | Eigenschap | Inburgeraar (heeft) |  | script |
| Aansluitput | Beheer Openbare Ruimte | IMBOR-subtype | Functionele zonering (bevat) |  | script |
| Aantekening | RSGBPlus | Deel | Tenaamstelling (–) |  | script |
| Aanvraagdata | 10 Dienstverlening | Deel | AanvraagOfMelding (heeft data) → Zaaktype |  | script |
| Aanvraagtype | Diensten | Indeling | Aanvraag (beschrijft) → Beschikking, Besluit, Dienst |  | script |
| Activasoort | Financien | Indeling | Activa (is soort) |  | script |
| Activiteitsoort | Musea | Indeling | Programma (van soort) |  | script |
| AdresBuitenland | RSGBPlus | Eigenschap | Rechtspersoon (heeft) |  | script |
| Adresaanduiding | Vastgoed | Eigenschap | KadastraleOnroerendeZaak (heeft adres) |  | script |
| Afspraakstatus | 10 Dienstverlening | Eigenschap | Balieafspraak (heeft) |  | script |
| Ambacht | Monumenten | Eigenschap | Beschermde Status (monument ambacht) |  | script |
| Arbeidsmarktkwalificaties | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Arbeidsverhouding | Werk | Koppeling | Werkzoekende (–) |  | script |
| Arbeidsvermogen | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Archiefcategorie | Archief | Indeling | Archief (valt binnen) |  | script |
| Artefactsoort | Archeologie | Indeling | Artefact (is van soort) |  | script |
| Asfaltverharding | Beheer Openbare Ruimte | IMBOR-subtype | Weginrichtingsobject (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject |  | script |
| Batch | Financien | Hulpmiddel | Applicatie (heeft herkomst) → Mutatie |  | script |
| Batchregel | Financien | Deel | Mutatie (leidt tot) → Applicatie |  | script |
| Behandeling | Sociale Teams | Deel | SociaalTeamDossier (heeft behandeling) |  | script |
| Beluchter | Beheer Openbare Ruimte | IMBOR-subtype | Leiding (heeft deel) |  | script |
| Bemiddelingsactiviteit | Werk | Gebeurtenis | Werkzoekende (–) |  | script |
| Bemiddelingsberoep | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Beperkingscategorie | Generiek Jeugd en Wmo | Indeling | Beperking (is een) |  | script |
| Beperkingscore | Generiek Jeugd en Wmo | Eigenschap | Beperking (–) |  | script |
| BeschikbaarVoorArbeid | Werk | Eigenschap | Werkzoekende (–) |  | script |
| BeschikbaarVoorBemiddeling | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Besluittype | RGBZPlus | Indeling | Besluit (is van) |  | script |
| Betalingsblokkade | Diensten | Eigenschap | Dienst (ondergaat) |  | script |
| Bibliotheek | Samenwerkomgeving | Hulpmiddel | Samenwerkomgeving (heeft bibliotheken) → Medewerker |  | script |
| Bijzonderheid | Sociale Teams | Deel | SociaalTeamDossier (heeft bijzonderheid) |  | script |
| Bodem | Beheer Openbare Ruimte | Verzamelbegrip | Leiding (is verbonden met) |  | script |
| Bouwactiviteit | Monumenten | Eigenschap | Beschermde Status (monument bouwactiviteit) |  | script |
| Bouwlaag | Beheer Openbare Ruimte | IMBOR-subtype | Pand (heeft deel) |  | script |
| Bouwstijl | Monumenten | Eigenschap | Beschermde Status (monument bouwstijl) |  | script |
| Bouwtype | Monumenten | Indeling | Beschermde Status (monument bouwtype) |  | script |
| Budgetuitputting | Generiek Jeugd en Wmo | Eigenschap | PGB-Toekenning (betreft) |  | script |
| Caseaanmelding | Sociale Teams | Deel | SociaalTeamDossier (heeft aanmelding) |  | script |
| Categorie | Griffie | Indeling | Raadsstuk (heeft) |  | script |
| Component | Model Inkomen | Deel | Inkomensvoorziening (is opgebouwd uit) |  | script |
| Conservatoir beslag | Terug- en invordering | Deel | Vordering (Vordering is gerelateerd aan Conservatoir beslag) |  | script |
| Container | Beheer Openbare Ruimte | IMBOR-subtype | Sensor (is verbonden met) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | script |
| Correctie | Terug- en invordering | Gebeurtenis | Vordering (Vordering bevat Correctie) |  | script |
| Crisisinterventie | Schuldhulpverlening | Deel | Schuldhulptraject (kan hebben) |  | script |
| CultuurOnbebouwd | Vastgoed | Indeling | KadastraleOnroerendeZaak (heeft) |  | script |
| Declaratiesoort | HR | Indeling | Declaratie (soort declaratie) |  | script |
| Deelproces | RGBZPlus | Deel | Bedrijfsproces (is deel van) → VTHzaak, Zaak, Zaaktype |  | script |
| Deksel | Beheer Openbare Ruimte | IMBOR-subtype | Sensor (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | script |
| Diensttype | Diensten | Indeling | Dienst (beschrijft) → Aanvraag, Beschikking, Besluit |  | script |
| DigitaalBestand | Archief | Hulpmiddel | Archiefstuk (heeft) |  | script |
| Diplomawaardering | Inburgering | Eigenschap | Asielstatushouder (heeft aangevraagd) |  | script |
| Documenttype | RGBZPlus | Indeling | Document (is van) |  | script |
| DoelReintegratievoorziening | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Doelgroep | Musea | Indeling | Rechtspersoon (valt binnen) |  | script |
| Doelgroep | Werk | Indeling | Client (valt binnen) |  | script |
| Doelgroepenregister | Werk | Referentie | Werkzoekende (–) |  | script |
| Doelstelling | Sociale Teams | Deel | SociaalTeamDossier (heeft doelstelling) |  | script |
| Doos | Archeologie | Hulpmiddel | Artefact (zit in) → Project |  | script |
| Dossier | Griffie | Deel | Raadsstuk (hoort bij) |  | script |
| Draagkrachtregime | Sociaal Domein Generiek | Deel | Draagkracht (Draagkracht heeft Draagkrachtregime) |  | script |
| Duikerstelsel | Beheer Openbare Ruimte | Verzamelbegrip | Leiding (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | script |
| Educatie | Inburgering | Eigenschap | Asielstatushouder (heeft gevolgd) |  | script |
| Externe overstortput | Beheer Openbare Ruimte | IMBOR-subtype | Rioolstelsel (heeft deel) |  | script |
| Flexibiliteit | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Gebruikstype | Sport | Indeling | Gebruik (is van) |  | script |
| Gegeven | ICT | Verzamelbegrip | Applicatie (bevat) |  | script |
| Gerechtelijke uitspraak | Sociaal Domein Generiek | Deel | Gezagsverhouding (basis van) |  | script |
| Hoofddoel | Inburgering | Deel | Inburgeraar (heeft) |  | script |
| Hotelbezoek | 3 Economie | Referentie | Hotel (heeft) |  | script |
| Huisvestingsoort | Model Inkomen | Indeling | Inkomensvoorziening (soortHuisvesting) |  | script |
| ICT-Vaardigheid | Inburgering | Eigenschap | Asielstatushouder (bezit) |  | script |
| Identificatiekenmerk | RGBZPlus | Eigenschap | Document (heeft kenmerk) |  | script |
| Individuele plicht | Diensten | Deel | Dienst (vereist) |  | script |
| Infiltratieput | Beheer Openbare Ruimte | IMBOR-subtype | Functionele zonering (bevat) |  | script |
| Inkomen | Schuldhulpverlening | Eigenschap | Leefsituatie (heeft) |  | script |
| Inkomensvoorzieningsoort | Model Inkomen | Indeling | Inkomensvoorziening (is soort voorziening) |  | script |
| Inkooppakket | Inkoop | Indeling | Inkooporder (heeft) → Aanbesteding, Aanbesteding Inhuur |  | script |
| Introductiemodule | Inburgering | Deel | Voorbereiding op Inburgering (bestaat uit) |  | script |
| Kabelarmatuur | Beheer Openbare Ruimte | IMBOR-subtype | Leiding (is verbonden met) |  | script |
| KadastraleOnroerendeZaakAantekening | RSGBPlus | Deel | KadastraleOnroerendeZaak (heeft betrekking op) |  | script |
| Kanaal | Samenwerkomgeving | Hulpmiddel | Samenwerkomgeving (heeft kanalen) → Medewerker |  | script |
| KenmerkenZaak | RGBZPlus | Techniek | Zaak (heeft kenmerken) |  | script |
| KeuzebudgetBesteding | HR | Gebeurtenis | Individueel Keuzebudget (besteding) |  | script |
| KoopsomKadastraleOnroerendeZaak | RSGBPlus | Techniek | KadastraleOnroerendeZaak (–) |  | script |
| KpBetrokkenBij | Vastgoed | Koppeling | ZakelijkRecht (is betrokken bij) |  | script |
| KpOnstaanUit | Vastgoed | Koppeling | ZakelijkRecht (is ontstaan uit) |  | script |
| Kwaliteitscatalogus Openbare Ruimte | Beheer Openbare Ruimte | Referentie | Melding (conform) |  | script |
| Lanceerpunt | Beheer Openbare Ruimte | IMBOR-subtype | Installatie (heeft deel) |  | script |
| Leveringscomponenttype | Diensten | Indeling | Dienst (beschrijft) → Aanvraag, Beschikking, Besluit |  | script |
| Leveringsopdracht | Diensten | Hulpmiddel | Dienst (in kader van) → Aanvraag, Beschikking, Besluit |  | script |
| Leveringsspecificatie | Diensten | Deel | Dienst (bestaat uit) → Aanvraag, Beschikking, Besluit |  | script |
| Leveringsvorm | Generiek Jeugd en Wmo | Indeling | Beschikte Voorziening (heeft) |  | script |
| Lichtbron | Beheer Openbare Ruimte | IMBOR-subtype | Bord (heeft deel) → Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | script |
| Lijst | Samenwerkomgeving | Hulpmiddel | Samenwerkomgeving (heeft lijsten) |  | script |
| LocatieKadastraleOnroerendeZaak | RSGBPlus | Techniek | KadastraleOnroerendeZaak (–) |  | script |
| Log | ICT | Deel | CMDB-item (heeft changelog) |  | script |
| Looncomponent | HR | Deel | Arbeidsovereenkomst (hoort bij) |  | script |
| Loopbaanstap | Onderwijs | Deel | Leerling (–) |  | script |
| Mailbox | Samenwerkomgeving | Hulpmiddel | Samenwerkomgeving (heeft mailbox) → Medewerker |  | script |
| Mailing | Musea | Gebeurtenis | Rechtspersoon (versturen aan) |  | script |
| Markering | Beheer Openbare Ruimte | Deel | Weginrichtingsobject (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject |  | script |
| Mast | Beheer Openbare Ruimte | Deel | Functionele zonering (bevat) → Bord, Bouwwerk, Drainagestelsel, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | script |
| Mobiliteit | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Nadere Toegang | Archief | Deel | Archiefstuk (heeft) |  | script |
| NormProfiel | HR | Referentie | Functie (gebaseerd op) |  | script |
| Normwaarde | Omgevingswet | Deel | Norm (bevat) → Activiteit, Gebiedsaanwijzing, Juridische Regel, Omgevingsdocument, Project, Toepasbare Regel, Verzoek |  | script |
| Objectclassificatie | Generieke Entiteiten Erfgoed | Indeling | Erfgoed Object (valt binnen) |  | script |
| Omzetgroep | Musea | Indeling | Product (valt binnen) |  | script |
| Onderdeel beschikking | Diensten | Deel | Beschikking (bevat) → Aanvraag, Besluit, Dienst |  | script |
| Onderwerp | ICT | Indeling | Dienst (heeft) → Product |  | script |
| Onderwerp | 10 Dienstverlening | Indeling | AanvraagOfMelding (betreft) |  | script |
| Onderwijssoort | Onderwijs | Indeling | School (heeft) |  | script |
| Ontwikkelwens | Inburgering | Eigenschap | Inburgeraar (heeft) |  | script |
| OorspronkelijkeFunctie | Monumenten | Eigenschap | Beschermde Status (monument functie) |  | script |
| Opleidingsbudget | HR | Eigenschap | OrganisatorischeEenheid (begroot voor) |  | script |
| Opleidingsniveau | Werk | Indeling | Werkzoekende (–) |  | script |
| Ordeningsschema | Archief | Indeling | Archiefstuk (heeft) |  | script |
| Paal | Beheer Openbare Ruimte | IMBOR-subtype | Straatmeubilair (is verbonden met) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Vegetatieobject, Weginrichtingsobject |  | script |
| Package | ICT | Hulpmiddel | Applicatie (heeft packages) |  | script |
| Prijzenboek | ICT | Referentie | Product (heeft prijs) |  | script |
| Prijzenboekitem | Vastgoed | Referentie | MJOP (op basis van) |  | script |
| Productgroep | Parkeren | Indeling | Parkeervergunning (soort) |  | script |
| Productgroep | Musea | Indeling | Product (valt binnen) |  | script |
| Productsoort | Parkeren | Indeling | Parkeervergunning (soort) |  | script |
| Programma | Griffie | Indeling | Raadsstuk (hoort bij) |  | script |
| Programmasoort | Musea | Indeling | Programma (voor) |  | script |
| Putdeksel | Beheer Openbare Ruimte | IMBOR-subtype | Bouwwerk (heeft deel) → Bord, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | script |
| RTC-sturing | Beheer Openbare Ruimte | Verzamelbegrip | Rioolstelsel (is verbonden met) → Functionele zonering |  | script |
| Recht | Diensten | Deel | Besluit (is grondslag voor) → Aanvraag, Beschikking, Dienst |  | script |
| Rechtmaand | Terug- en invordering | Deel | Vordering (Terugvorderingsverzoek bevat Rechtmaand) |  | script |
| Reden aanvraag | Reden aanvraag | Indeling | Client (bevat) |  | script |
| RedenBlokkering | Model Inkomen | Indeling | Inkomensvoorziening (redenBlokkering) |  | script |
| RedenInstroom | Model Inkomen | Indeling | Inkomensvoorziening (redenInstroom) |  | script |
| RedenUitstroom | Model Inkomen | Indeling | Inkomensvoorziening (redenUitstroom) |  | script |
| Referteperiode | Diensten | Eigenschap | Dienst (heeft) |  | script |
| Regelingsoort | Model Inkomen | Indeling | Regeling (is regelingsoort) |  | script |
| Relatiesoort | Sociaal Domein Generiek | Indeling | NatuurlijkPersoon (is soort) |  | script |
| Rijbewijs /Certificaat | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Rooster | Beheer Openbare Ruimte | IMBOR-subtype | Leiding (heeft deel) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Oppervlaktewater, Pand, Rioolstelsel, Sensor, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | script |
| Roosteractiviteit | Sport | Deel | Rooster (bevat) |  | script |
| SBIActiviteitVestiging | RSGBPlus | Techniek | Vestiging (–) |  | script |
| Schutkolk | Beheer Openbare Ruimte | IMBOR-subtype | Kunstwerk (heeft deel) |  | script |
| Score | Generiek Jeugd en Wmo | Deel | Client (heeft) |  | script |
| Sector | Subsidies | Indeling | Subsidie (valt binnen) |  | script |
| Sluisdeur | Beheer Openbare Ruimte | IMBOR-subtype | Kunstwerk (heeft deel) |  | script |
| SociaalteamDossiersoort | Sociale Teams | Indeling | SociaalTeamDossier (heeft soort) |  | script |
| Sociale Groep | Sociaal Domein Generiek | Eigenschap | NatuurlijkPersoon (maakt deel uit van) |  | script |
| Sociale Relatie | Sociaal Domein Generiek | Koppeling | NatuurlijkPersoon (heeft) |  | script |
| SoortDisciplinaireMaatregel | HR | Indeling | Disciplinaire Maatregel (soort maatregel) |  | script |
| SoortFunctioneelGebied | RSGBPlus | Techniek | IMGeo-object (–) |  | script |
| SoortKunstwerk | RSGBPlus | Techniek | IMGeo-object (–) |  | script |
| SoortOverigBouwwerk | RSGBPlus | Techniek | IMGeo-object (–) |  | script |
| SoortScheiding | RSGBPlus | Techniek | IMGeo-object (–) |  | script |
| SoortSpoor | RSGBPlus | Techniek | IMGeo-object (–) |  | script |
| Sportterrein | Beheer Openbare Ruimte | IMBOR-subtype | Functionele zonering (is onderdeel van) |  | script |
| Standplaats | Musea | Eigenschap | Museumobject (locatie) |  | script |
| Startkwalificatie | Onderwijs | Eigenschap | Leerling (heeft) |  | script |
| Status | RGBZPlus | Eigenschap | Zaak (heeft) → Zaaktype |  | script |
| Statustype | RGBZPlus | Indeling | Zaaktype (heeft) → Zaak |  | script |
| StrooirouteUitvoering | Mobiliteit | Gebeurtenis | Strooiroute (volgens) |  | script |
| SubProducttype | 1 Veiligheid en Vergunningen | Indeling | VTHzaak (Heeft) → Bedrijfsproces, Zaak, Zaaktype |  | script |
| Subrekening | Financien | Deel | Kostenplaats (heeft) → Activa, Begroting, Inkooporder, Mutatie, Werkorder |  | script |
| Subsidiecomponent | Subsidies | Deel | Kostenplaats (heeft) |  | script |
| Taakveld | Griffie | Referentie | Raadsstuk (heeft) |  | script |
| Taakveld | Financien | Referentie | Kostenplaats (heeft) |  | script |
| Taalbeheersing | Werk | Eigenschap | Werkzoekende (–) |  | script |
| TaalbeheersingNederlands | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Taalvaardigheid | Inburgering | Eigenschap | Asielstatushouder (heeft) |  | script |
| Team | Generiek Jeugd en Wmo | Deel | Clientbegeleider (maakt onderdeel uit van) |  | script |
| Teamlid | Samenwerkomgeving | Koppeling | Medewerker (is medewerker) → Samenwerkomgeving |  | script |
| Teamlidmaatschap | Samenwerkomgeving | Koppeling | Samenwerkomgeving (in team) → Medewerker |  | script |
| Telefoononderwerp | 10 Dienstverlening | Indeling | Klantcontact (heeft) |  | script |
| Telefoontje | 10 Dienstverlening | Deel | Klantcontact (mondt uit in) |  | script |
| ToepasbareRegelBestand | Omgevingswet | Hulpmiddel | Toepasbare Regel (heeft) |  | script |
| Training | Inburgering | Eigenschap | Asielstatushouder (heeft gevolgd) |  | script |
| Uitstel aflossing | Terug- en invordering | Deel | Aflossingsplan (Aflossingsplan ondergaat Uitstel aflossing) |  | script |
| Uitstroom | Schuldhulpverlening | Deel | Schuldhulptraject (uitstroom) |  | script |
| Uitvoeringsregel | Omgevingswet | Deel | Toepasbare Regel (heeft) |  | script |
| Uren | HR | Eigenschap | Aanstellingscontract (aantal volgens inzet) |  | script |
| VLogInfo | Mobiliteit | Hulpmiddel | Sensor (gegenereerd door) → Bord, Bouwwerk, Drainagestelsel, Functionele zonering, Groenobject, IMGeo-object, Installatie, Kunstwerk, Leiding, Oppervlaktewater, Pand, Rioolstelsel, Straatmeubilair, Vegetatieobject, Weginrichtingsobject |  | script |
| Verbijzondering | Financien | Eigenschap | Mutatie (heeft) |  | script |
| Verblijfplaats AZC | Inburgering | Eigenschap | Asielstatushouder (verblijft) |  | script |
| Verdeelkenmerk | Financien | Eigenschap | Kostenplaats (heeft verdeelkenmerk) |  | script |
| Verdeelregel | Financien | Deel | Kostenplaats (verdeelt kosten van) |  | script |
| Verharding | Beheer Openbare Ruimte | Verzamelbegrip | Vegetatieobject (is verbonden met) |  | script |
| Verlengingsgrond | Inburgering | Indeling | Inburgeringstermijn (–) |  | script |
| Vermindering terugvordering | Terug- en invordering | Deel | Vordering (Vordering bevat Vermindering terugvordering) |  | script |
| Versie | ICT | Eigenschap | Applicatie (heeft versies) |  | script |
| Vindplaats | Archief | Eigenschap | Archiefstuk (heeft) |  | script |
| Voorkeur | Werk | Eigenschap | Werkzoekende (–) |  | script |
| VoorlopigeVoorziening | Schuldhulpverlening | Deel | Schuldhulptraject (heeft) |  | script |
| Voorziening | Musea | Hulpmiddel | Reservering (betreft) |  | script |
| Voorzieningsoort | Generiek Jeugd en Wmo | Indeling | Voorziening (valt binnen) |  | script |
| Vorderingscomponent | Terug- en invordering | Deel | Vordering (Vordering bevat Vorderingscomponent) |  | script |
| VrijstellingArbeidsplicht | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Vuilniswagen | Afval | Hulpmiddel | Route (uitgevoerd met) → AanvraagOfMelding, Container |  | script |
| Vulgraadmeting | Afval | Eigenschap | Container (heeft) |  | script |
| Waardepeiling | Sociaal Domein Generiek | Eigenschap | Vermogenscomponent (Vermogenscomponent is gewaardeerd met Waardepeilin) |  | script |
| Warmtewinningsnet | Beheer Openbare Ruimte | Referentie | Leiding (heeft deel) |  | script |
| Waterinrichtingsobject | Beheer Openbare Ruimte | Verzamelbegrip | Kunstwerk (heeft deel) |  | script |
| Werk | Inburgering | Eigenschap | Asielstatushouder (–) |  | script |
| Werkervaring | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Werkgelegenheid | 3 Economie | Eigenschap | Vestiging (heeft) |  | script |
| Werkzaamheden anders dan in arbeidsverhouding | Werk | Eigenschap | Werkzoekende (–) |  | script |
| Winkelvoorraaditem | Musea | Eigenschap | Product (betreft) |  | script |
| Woningbezit | Schuldhulpverlening | Eigenschap | Leefsituatie (heeft) |  | script |
| ZelfredzaamheidScore | Werk | Eigenschap | Werkzoekende (–) |  | script |
| boring | Archeologie | Deel | Project (heeft) |  | script |

## Afgeleide relaties

| Bron | Relatie | Doel | Type | Herkomst | Via |
|---|---|---|---|---|---|
| Aanbesteding Inhuur | – | Document | Association | opgaan | FormulierInhuur |
| Aanbesteding Inhuur | heeft | Kostenplaats | Association | opgaan | FormulierInhuur |
| Aanbesteding Inhuur | gericht aan | Leverancier | Association | opgaan | Uitnodiging |
| Aanbesteding Inhuur | aanvrager | Medewerker | Association | opgaan | FormulierInhuur |
| Aflossingsplan | bevat | Aflossing | Association | opgaan | Aflossingsafspraak |
| Aflossingsplan | betreft | Vordering | Association | opgaan | Aflossingsafspraak |
| Bankafschrift | leidt tot | Mutatie | Association | opgaan | Bankafschriftregel |
| Begroting | betreft | Doelstelling | Association | opgaan | Begrotingregel |
| Begroting | heeft | Doelstelling | Association | opgaan | Hoofdstuk |
| Begroting | betreft | Kostenplaats | Association | opgaan | Begrotingregel |
| Begroting | betreft | Product | Association | opgaan | Begrotingregel |
| Betaling | komt voor op | Bankafschrift | Association | opgaan | Bankafschriftregel |
| Client | heeft | Inkomstencomponent | Association | opgaan | Inkomstenverhouding, Primair inkomstencomponent |
| Client | heeft | Vermogenscomponent | Association | opgaan | Profiel |
| Declaratie | is voor | Beschikking | Association | opgaan | Declaratieregel |
| Declaratie | betreft | Client | Association | opgaan | Declaratieregel |
| Dienst | heeft | Kostenplaats | Association | opgaan | Leveringscomponent |
| Dienst | levert | Vordering | Association | opgaan | Leveringscomponent |
| Factuur | betreft | Inkooporder | Association | opgaan | Factuurregel, Inkooporderregel |
| Factuur | leidt tot | Mutatie | Association | opgaan | Factuurregel |
| Functionele zonering | bevat | Drainagestelsel | Association | opgaan | Waterbeheergebied, Drainageput |
| Heffing | in rekening gebracht op | Factuur | Association | opgaan | Factuurregel |
| Inburgeraar | heeft | Inburgeringstermijn | Association | opgaan | Aanvraag verlenging Inburgeringstermijn |
| Inkooporder | – | Document | Association | opgaan | FormulierVerlengingInhuur |
| Inkooporder | heeft | Kostenplaats | Association | opgaan | Inkooporderregel |
| Inkooporder | ingehuurd via | Leverancier | Association | opgaan | FormulierVerlengingInhuur |
| Inkooporder | aanvrager | Medewerker | Association | opgaan | FormulierVerlengingInhuur |
| Inkooporder | betreft | Medewerker | Association | opgaan | FormulierVerlengingInhuur |
| Interventie | heeft betrekking op | Aflossingsplan | Association | opgaan | Interventieverzoek, Aflossingsafspraak |
| Juridische Regel | is opgenomen in | Omgevingsdocument | Association | opgaan | Regeltekst |
| MOOR-melding | heeft | Document | Association | opgaan | Proces-verbaal-MOOR-melding |
| Medewerker | start | Aanbesteding | Association | opgaan | StartformulierAanbesteden |
| Medewerker | maakt proces-verbaal op van | MOOR-melding | Association | opgaan | Proces-verbaal-MOOR-melding |
| Nummeraanduiding | verwijst naar | WOZ-object | Association | opgaan | LocatieaanduidingWozObject |
| Omgevingsdocument | bevat | Juridische Regel | Association | opgaan | Regeltekst, Idealisatie |
| Ontheffing | ontheffing voor | Examen | Association | opgaan | Examenonderdeel |
| Prijsafspraak | betreft | Fractie | Association | opgaan | Prijsregel |
| Programma | heeft | Reservering | Association | opgaan | Activiteit |
| Programma | voor | Tentoonstelling | Association | opgaan | Rondleiding |
| Project | heeft betrekking op | Document | Association | opgaan | Projectactiviteit |
| Project | heeft | Vondst | Association | opgaan | Vulling |
| Rechtspersoon | is projectleider van | Subsidie | Association | opgaan | Rapportagemoment |
| Route | leegt | Container | Association | opgaan | Ophaalmoment |
| School | kent | Leerling | Association | opgaan | Onderwijsloopbaan |
| Schuldhulptraject | resulteert in | Schuldregeling | Association | opgaan | Stabilisatie |
| Schuldregeling | hoort bij | Schuldhulptraject | Association | opgaan | Oplossing |
| Sollicitatie | kandidaat | NatuurlijkPersoon | Association | opgaan | Sollicitatiegesprek, Sollicitant |
| Sollicitatie | voert gesprek met | Werknemer | Association | opgaan | Sollicitatiegesprek |
| Stemming | hoort bij | Vergadering | Association | opgaan | Agendapunt |
| Subsidie | projectleider | Rechtspersoon | Association | opgaan | Taak |
| Toewijzing | is op basis van | Declaratie | Association | opgaan | Declaratieregel |
| Vastgoedobject | heeft | Vastgoed Contract | Association | opgaan | Vastgoedcontractregel |
| Verhuurbaar Eenheid | betreft | Vastgoed Contract | Association | opgaan | Vastgoedcontractregel |
| Vordering | betreft | Client | Association | opgaan | Terugvorderingsverzoek |
| Vordering | betreft | Dienst | Association | opgaan | Terugvorderingsverzoek |
| Vrijstelling | vrijstelling voor | Examen | Association | opgaan | Examenonderdeel |
| Werknemer | heeft genoten | Opleiding | Association | opgaan | GenotenOpleiding |
| AdresseerbaarObject | is ontstaan uit / overgegaan in | AdresseerbaarObject | Association | overerving | BenoemdObject |
| AdresseerbaarObject | is ontstaan uit / overgegaan in | Verblijfsobject | Association | overerving | BenoemdObject |
| Applicatie | – | CMDB-item | Generalization | overerving | Linkbaar CMDB-item |
| Applicatie | link van | Koppeling | Association | overerving | Linkbaar CMDB-item |
| Database | – | CMDB-item | Generalization | overerving | Linkbaar CMDB-item |
| Database | link van | Koppeling | Association | overerving | Linkbaar CMDB-item |
| IMGeo-object | verwijst naar | Bord | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Bouwwerk | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Drainagestelsel | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Functionele zonering | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Groenobject | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Installatie | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Kunstwerk | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Leiding | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Nummeraanduiding | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Oppervlaktewater | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Pand | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Rioolstelsel | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Sensor | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Straatmeubilair | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Terreindeel | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Vegetatieobject | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Verblijfsobject | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Verhardingsobject | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Verlichtingsobject | Association | overerving | Beheerobject |
| IMGeo-object | verwijst naar | Weginrichtingsobject | Association | overerving | Beheerobject |
| Koppeling | link naar | Applicatie | Association | overerving | Linkbaar CMDB-item |
| Koppeling | link naar | Database | Association | overerving | Linkbaar CMDB-item |
| Koppeling | link naar | Server | Association | overerving | Linkbaar CMDB-item |
| Melding | betreft | Bord | Association | overerving | Beheerobject |
| Melding | betreft | Bouwwerk | Association | overerving | Beheerobject |
| Melding | betreft | Drainagestelsel | Association | overerving | Beheerobject |
| Melding | betreft | Functionele zonering | Association | overerving | Beheerobject |
| Melding | betreft | Groenobject | Association | overerving | Beheerobject |
| Melding | betreft | IMGeo-object | Association | overerving | Beheerobject |
| Melding | betreft | Installatie | Association | overerving | Beheerobject |
| Melding | betreft | Kunstwerk | Association | overerving | Beheerobject |
| Melding | betreft | Leiding | Association | overerving | Beheerobject |
| Melding | betreft | Nummeraanduiding | Association | overerving | Beheerobject |
| Melding | betreft | Oppervlaktewater | Association | overerving | Beheerobject |
| Melding | betreft | Pand | Association | overerving | Beheerobject |
| Melding | betreft | Rioolstelsel | Association | overerving | Beheerobject |
| Melding | betreft | Sensor | Association | overerving | Beheerobject |
| Melding | betreft | Straatmeubilair | Association | overerving | Beheerobject |
| Melding | betreft | Terreindeel | Association | overerving | Beheerobject |
| Melding | betreft | Vegetatieobject | Association | overerving | Beheerobject |
| Melding | betreft | Verblijfsobject | Association | overerving | Beheerobject |
| Melding | betreft | Verhardingsobject | Association | overerving | Beheerobject |
| Melding | betreft | Verlichtingsobject | Association | overerving | Beheerobject |
| Melding | betreft | Weginrichtingsobject | Association | overerving | Beheerobject |
| Nummeraanduiding | heeft als hoofdadres | AdresseerbaarObject | Association | overerving | Nummeraanduiding, AdresseerbaarObjectAanduiding |
| Nummeraanduiding | heeft als nevenadres | AdresseerbaarObject | Association | overerving | Nummeraanduiding, AdresseerbaarObjectAanduiding |
| Nummeraanduiding | heeft als hoofdadres | Verblijfsobject | Association | overerving | Nummeraanduiding, AdresseerbaarObjectAanduiding |
| Nummeraanduiding | heeft als nevenadres | Verblijfsobject | Association | overerving | Nummeraanduiding, AdresseerbaarObjectAanduiding |
| Server | – | CMDB-item | Generalization | overerving | Linkbaar CMDB-item |
| Server | link van | Koppeling | Association | overerving | Linkbaar CMDB-item |
| Verblijfsobject | is ontstaan uit / overgegaan in | AdresseerbaarObject | Association | overerving | BenoemdObject |
| Verblijfsobject | is ontstaan uit / overgegaan in | Verblijfsobject | Association | overerving | BenoemdObject |
| Vestiging | heeft nevenlocatie in of op | Verblijfsobject | Association | overerving | BenoemdObject |
| Vestiging | heeft hoofdlocatie in of op | Verblijfsobject | Association | overerving | BenoemdObject |
| Aanstellingscontract | inzet voor functie | Functie | Association | schakel | Inzet |
| Aanstellingscontract | inzet bij | OrganisatorischeEenheid | Association | schakel | Inzet |
| Aflossingsplan | betreft | Debiteur | Association | schakel | Invorderingsbasis |
| Artefact | hoort bij | Project | Association | schakel | Magazijnplaatsing |
| Contract | bevat tarief voor | Voorziening | Association | schakel | Tarief |
| Debiteur | heeft | Vordering | Association | schakel | Leenbijstand |
| Gunning | betreft | NatuurlijkPersoon | Association | schakel | Kandidaat |
| Incident | informering aan | NatuurlijkPersoon | Association | schakel | Informering |
| KadastraleOnroerendeZaak | heeft Adresseerbaar object | AdresseerbaarObject | Association | schakel | Locatieonroerendezaak |
| Leverancier | is gekwalificeerd voor | Aanbesteding | Association | schakel | Kwalificatie |
| Leverancier | biedt kandidaat aan voor | Aanbesteding Inhuur | Association | schakel | Kandidaat |
| Leverancier | biedt aan | NatuurlijkPersoon | Association | schakel | Kandidaat |
| Milieustraat | neemt in | Fractie | Association | schakel | Storting |
| Pas | gebruikt bij | Milieustraat | Association | schakel | Storting |
| Rechtspersoon | heeft relatie met | Vastgoedobject | Association | schakel | Objectrelatie |
| VTH-Melding | betreft | Besluit | Association | schakel | Object |
| VTH-Melding | betreft | Buurt | Association | schakel | Object |
| VTH-Melding | betreft | Huishouden | Association | schakel | Object |
| VTH-Melding | betreft | IMGeo-object | Association | schakel | Object |
| VTH-Melding | betreft | Ingezetene | Association | schakel | Object |
| VTH-Melding | betreft | KadastraalPerceel | Association | schakel | Object |
| VTH-Melding | betreft | KadastraleOnroerendeZaak | Association | schakel | Object |
| VTH-Melding | betreft | Ligplaats | Association | schakel | Object |
| VTH-Melding | betreft | MaatschappelijkeActiviteit | Association | schakel | Object |
| VTH-Melding | betreft | NatuurlijkPersoon | Association | schakel | Object |
| VTH-Melding | betreft | NietNatuurlijkPersoon | Association | schakel | Object |
| VTH-Melding | betreft | OpenbareRuimte | Association | schakel | Object |
| VTH-Melding | betreft | Pand | Association | schakel | Object |
| VTH-Melding | betreft | Standplaats | Association | schakel | Object |
| VTH-Melding | betreft | Vaartuig | Association | schakel | Object |
| VTH-Melding | betreft | Voertuig | Association | schakel | Object |
| Vestiging | heeft contactpersoon | NatuurlijkPersoon | Association | schakel | Contact |
| Werknemer | heeft rol in | OrganisatorischeEenheid | Association | schakel | Rol |
| Zaak | betreft | Besluit | Association | schakel | Object |
| Zaak | betreft | Buurt | Association | schakel | Object |
| Zaak | betreft | Huishouden | Association | schakel | Object |
| Zaak | betreft | IMGeo-object | Association | schakel | Object |
| Zaak | betreft | Ingezetene | Association | schakel | Object |
| Zaak | betreft | KadastraalPerceel | Association | schakel | Object |
| Zaak | betreft | KadastraleOnroerendeZaak | Association | schakel | Object |
| Zaak | betreft | Ligplaats | Association | schakel | Object |
| Zaak | betreft | MaatschappelijkeActiviteit | Association | schakel | Object |
| Zaak | betreft | NatuurlijkPersoon | Association | schakel | Object |
| Zaak | betreft | NietNatuurlijkPersoon | Association | schakel | Object |
| Zaak | betreft | OpenbareRuimte | Association | schakel | Object |
| Zaak | betreft | Pand | Association | schakel | Object |
| Zaak | betreft | Standplaats | Association | schakel | Object |
| Zaak | betreft | Vaartuig | Association | schakel | Object |
| Zaak | betreft | Voertuig | Association | schakel | Object |
| Zorgmelding | berust op | Incident | Association | schakel | Zorgelijke Situatie |
| Aanbesteding | uitvoering van | Werkbon | Association | variant | Aanbesteding Vastgoed |
| Aanstellingscontract | vastgelegd in | Contract | Association | variant | Inhuurovereenkomst |
| Aanstellingscontract | geleverd via | Leverancier | Association | variant | Inhuurovereenkomst |
| Aanstellingscontract | onderdeel van | OrganisatorischeEenheid | Association | variant | OrganisatorischeEenheidHR |
| Aanvraag | leidt tot | Besluit | Aggregation | variant | Aanvraag, Besluit |
| AanvraagOfMelding | leidt tot | Beslissing | Association | variant | AanvraagOfMelding |
| AanvraagOfMelding | heeft | Client | Association | variant | AOMMeldingWmoJeugd |
| AanvraagOfMelding | betreft | Fractie | Association | variant | Melding |
| AanvraagOfMelding | betreft | Leerling | Association | variant | AanvraagOfMelding |
| AanvraagOfMelding | betreft | School | Association | variant | AanvraagOfMelding |
| Activiteit | Heeft | VTHzaak | Association | variant | Activiteit Omgevingswet |
| AdresseerbaarObject | – | IMGeo-object | Generalization | variant | OverigBenoemdTerrein |
| AdresseerbaarObject | heeft als equivalent | IMGeo-object | Association | variant | OverigGebouwdObject, OverigBouwwerk |
| AdresseerbaarObject | heeft als officieel adres | Nummeraanduiding | Association | variant | OverigGebouwdObject, OverigeAdresseerbaarObjectAanduiding |
| Aflossing | Aflossing is gedaan vanuit Bankrekening | Vermogenscomponent | Aggregation | variant | Bankrekening |
| Asielstatushouder | is gekoppeld aan | Gemeente | Association | variant | Gemeente |
| Balieverkoop | betreft | Product | Association | variant | Product |
| Beschermde Status | betreft | Pand | Association | variant | Pand |
| Beschikking | betreft | AanvraagOfMelding | Association | variant | AOMMeldingWmoJeugd |
| Beslissing | verantwoordelijk ouder | Ouder Of Verzorger | Association | variant | Doorgeleiding OM |
| Besluit | leidt tot | Beschikking | Aggregation | variant | Besluit, Beschikking |
| Besluit | initieert | Dienst | Aggregation | variant | Besluit |
| Bouwwerk | heeft deel | Functionele zonering | Association | variant | Gemaal, Compartiment |
| Bouwwerk | heeft deel | Installatie | Association | variant | Gemaal, Pomp |
| Bouwwerk | heeft deel | Leiding | Association | variant | Zandkoffer, Drain |
| Bouwwerk | is verbonden met | Leiding | Association | variant | Gemaal, Transportleiding |
| Bouwwerk | is onderdeel van | Rioolstelsel | Association | variant | Gemaal, Transportstelsel |
| Client | doet aanvraag | Aanvraag | Association | variant | Aanvraag |
| Client | heeft relatie | NatuurlijkPersoon | Association | variant | Relatie |
| Client | bezit | Vermogenscomponent | Association | variant | Bankrekening |
| Declaratie | Ingediend door | Leverancier | Association | variant | Leverancier |
| Dienst | betreft | Product | Association | variant | Product |
| Drainagestelsel | heeft deel | Bouwwerk | Association | variant | Infiltratiereservoir |
| Drainagestelsel | heeft deel | Leiding | Association | variant | Drain |
| Formatieplaats | onderdeel van | OrganisatorischeEenheid | Association | variant | OrganisatorischeEenheidHR |
| Functionele zonering | bevat | Bouwwerk | Association | variant | Waterbeheergebied, Zandkoffer |
| Functionele zonering | heeft deel | Bouwwerk | Association | variant | Waterbeheergebied, RWZI |
| Functionele zonering | heeft deel | Functionele zonering | Association | variant | Waterbeheergebied |
| Functionele zonering | bevat | Groenobject | Association | variant | Waterbeheergebied, Gras- en kruidachtigen |
| Functionele zonering | heeft deel | Installatie | Association | variant | Compartiment, Pomp |
| Functionele zonering | bevat | Kunstwerk | Association | variant | Waterbeheergebied, Uitlaatconstructie |
| Functionele zonering | heeft deel | Kunstwerk | Association | variant | Waterbeheergebied |
| Functionele zonering | heeft deel | Leiding | Association | variant | Holle leiding |
| Functionele zonering | bevat | Leiding | Association | variant | Waterbeheergebied, Transportleiding |
| Functionele zonering | bevat | Oppervlaktewater | Association | variant | Waterbeheergebied, Watergang |
| Functionele zonering | bevat | Pand | Association | variant | Waterbeheergebied, Gebouw |
| Functionele zonering | heeft deel | Rioolstelsel | Association | variant | Waterbeheergebied, Transportstelsel |
| Functionele zonering | bevat | Sensor | Association | variant | Compartiment, Peilbuis |
| Functionele zonering | is verbonden met | Straatmeubilair | Association | variant | Speeltoestel |
| Gebruik | wordt afgenomen door | Rechtspersoon | Association | variant | Afnemer |
| Groenobject | heeft deel | Functionele zonering | Association | variant | Gras- en kruidachtigen, Compartiment |
| Gunning | betreft | Offerte | Association | variant | Offerte |
| Heffinggrondslag | heeft | Activiteit | Association | variant | Activiteit Omgevingswet |
| Huurder | heeft huurrecht | ZakelijkRecht | Association | variant | Zakelijk Recht |
| Inburgeraar | – | NatuurlijkPersoon | Generalization | variant | Vreemdeling |
| Inkooporder | – | AOM_AanvraagWmoJeugd | Association | variant | Verplichting Wmo Jeugd |
| Inkooporder | – | Beschikte Voorziening | Association | variant | Verplichting Wmo Jeugd |
| Inkooporder | heeft | Client | Association | variant | Verplichting Wmo Jeugd |
| Inkooporder | Verplichting aan | Leverancier | Association | variant | Verplichting Wmo Jeugd, Leverancier |
| Juridische Regel | beschrijft activiteit | Activiteit | Association | variant | Regel voor Iedereen |
| Juridische Regel | beschrijft gebiedsaanwijzing | Gebiedsaanwijzing | Association | variant | Instructieregel |
| Juridische Regel | beschrijft norm | Omgevingsnorm | Association | variant | Regel voor Iedereen |
| Juridische Regel | beschrijft | Omgevingsnorm | Association | variant | Omgevingswaarderegel |
| Juridische Regel | beschrijft | Omgevingswaarde | Association | variant | Omgevingswaarderegel |
| Klantcontact | heeft klantcontacten | Rechtspersoon | Association | variant | Betrokkene |
| Leefsituatie | heeft | NatuurlijkPersoon | Association | variant | Partner |
| Leiding | heeft deel | Bouwwerk | Association | variant | Vrijverval rioolleiding, Gemaal |
| Leiding | is verbonden met | Functionele zonering | Association | variant | Rioolleiding, Waterbeheergebied |
| Leiding | heeft deel | Leiding | Association | variant | Vrijverval rioolleiding |
| Leiding | is verbonden met | Leiding | Association | variant | Rioolleiding |
| Leiding | is onderdeel van | Rioolstelsel | Association | variant | Vrijverval rioolleiding, Vrijverval rioolstelsel |
| Leverancier | heeft gekwalificeerd | Aanbesteding | Association | variant | Aanbesteding Vastgoed |
| Leverancier | heeft | Contract | Association | variant | Leverancier |
| Leverancier | leverde prestatie | Levering | Association | variant | Leverancier |
| Leverancier | doet | MOOR-melding | Association | variant | Uitvoerder Graafwerkzaamheden |
| Leverancier | maakt | Opbreking | Association | variant | Uitvoerder Graafwerkzaamheden |
| Medewerker | stelt samen | Tentoonstelling | Association | variant | Samensteller |
| Museumobject | heeft verbinding | NatuurlijkPersoon | Association | variant | Historisch Persoon |
| NatuurlijkPersoon | doet | Aanvraag | Association | variant | Bezoeker |
| NatuurlijkPersoon | speelt rol in | Erfgoed Object | Association | variant | Historisch Persoon |
| NatuurlijkPersoon | maakt onderdeel van | Huishouden | Association | variant | Relatie |
| NatuurlijkPersoon | is projectleider van | Plan | Association | variant | Projectleider |
| NatuurlijkPersoon | solliciteert op functie | Sollicitatie | Association | variant | Sollicitant |
| NatuurlijkPersoon | is kind van | Werknemer | Association | variant | Relatie |
| NietNatuurlijkPersoon | heeft | Contactpersoon | Association | variant | Schuldhulporganisatie |
| NietNatuurlijkPersoon | heeft | Plan | Association | variant | Projectontwikkelaar |
| NietNatuurlijkPersoon | voert traject uit | Schuldhulptraject | Association | variant | Schuldhulporganisatie |
| Nummeraanduiding | ligt in | Buurt | Association | variant | Nummeraanduiding, Buurt |
| Nummeraanduiding | ligt aan | OpenbareRuimte | Association | variant | Nummeraanduiding, OpenbareRuimte |
| Nummeraanduiding | ligt in | Woonplaats | Association | variant | Nummeraanduiding, Woonplaats |
| Offerte | betreft | Aanbesteding | Association | variant | Offerte |
| Offerte | ingediend door | Leverancier | Association | variant | Offerte |
| OpenbareRuimte | ligt in | Buurt | Association | variant | Buurt |
| OpenbareRuimte | ligt in | Woonplaats | Association | variant | OpenbareRuimte, Woonplaats |
| Opleiding | wordt gegeven door | NietNatuurlijkPersoon | Association | variant | Onderwijsinstituut |
| Oppervlaktewater | heeft deel | Functionele zonering | Association | variant | Permanent water, Compartiment |
| Pand | ligt op | Sportlocatie | Association | variant | Zwembadgebouw |
| Parkeerrecht | leverancier | Leverancier | Association | variant | Belprovider |
| Product | leverancier | Leverancier | Association | variant | Product |
| Product | betreft | Zaaktype | Association | variant | Product |
| Project | heeft | Archeologiebesluit | Association | variant | Project |
| Project | vastlegging | Document | Usage | variant | Project |
| Rechtspersoon | is | Bruikleen | Association | variant | Lener |
| Rechtspersoon | is gemachtigd door | Initiatiefnemer | Usage | variant | Gemachtigde |
| Rechtspersoon | is | Medewerker | Association | variant | Betrokkene |
| Rechtspersoon | is | NatuurlijkPersoon | Association | variant | Betrokkene |
| Rechtspersoon | is | NietNatuurlijkPersoon | Association | variant | Betrokkene |
| Rechtspersoon | is | OrganisatorischeEenheid | Association | variant | Betrokkene |
| Rechtspersoon | voor | Programma | Association | variant | Museumrelatie |
| Rechtspersoon | dient in | Verzoek | Association | variant | Gemachtigde |
| Rechtspersoon | oefent uit | Zaak | Association | variant | Betrokkene |
| Rioolstelsel | heeft deel | Bouwwerk | Association | variant | Verbeterd hemelwaterstelsel, Bergingsbassin |
| Rioolstelsel | heeft deel | Installatie | Association | variant | Persleidingstelsel |
| Rioolstelsel | heeft deel | Leiding | Association | variant | Vacuümriolering, Rioolleiding |
| Rioolstelsel | heeft deel | Oppervlaktewater | Association | variant | Verbeterd hemelwaterstelsel, Vijver |
| School | school heeft | Vastgoedobject | Association | variant | Locatie |
| Sensor | is onderdeel van | Functionele zonering | Association | variant | Compartiment |
| Sensor | is verbonden met | Installatie | Association | variant | Zichtmeter |
| Sensor | is onderdeel van | Leiding | Association | variant | Debietmeter, Transportleiding |
| Sensor | is verbonden met | Straatmeubilair | Association | variant | Kaartlezer, Betaalautomaat |
| SociaalTeamDossier | heeft betrokkenen | NatuurlijkPersoon | Association | variant | Relatie |
| Sportpark | ligt op | AdresseerbaarObject | Association | variant | OverigBenoemdTerrein |
| Stremming | betreft | IMGeo-object | Association | variant | Wegdeel |
| Tentoonstelling | is gewijd aan | NatuurlijkPersoon | Association | variant | Historisch Persoon |
| Toewijzing | levert voorziening | Leverancier | Association | variant | Leverancier |
| Vastgoedobject | betreft | Pand | Association | variant | Pand |
| Vastgoedobject | betreft | ZakelijkRecht | Association | variant | Zakelijk Recht |
| Vegetatieobject | is verbonden met | Groenobject | Association | variant | Boom |
| Vegetatieobject | is verbonden met | IMGeo-object | Association | variant | Klimplant, Hek |
| Vegetatieobject | is verbonden met | Oppervlaktewater | Association | variant | Boom |
| Vegetatieobject | is verbonden met | Straatmeubilair | Association | variant | Klimplant |
| Vegetatieobject | is verbonden met | Weginrichtingsobject | Association | variant | Boom |
| Veld | ligt op | AdresseerbaarObject | Association | variant | OverigBenoemdTerrein |
| Verblijfsobject | maakt deel uit van | Pand | Association | variant | Verblijfsobject, Pand |
| Verhardingsobject | is onderdeel van | Functionele zonering | Association | variant | Wegvak |
| Verzoek | betreft | Project | Association | variant | Project |
| Verzoek om Toewijzing | leverancier | Leverancier | Association | variant | Leverancier |
| Verzuimmelding | – | AanvraagOfMelding | Generalization | variant | AanvraagOfMelding |
| Vestiging | heeft als locatie-adres | Nummeraanduiding | Association | variant | Nummeraanduiding |
| Vindplaats | hoort bij | Project | Association | variant | Project |
| Werknemer | is partner van | NatuurlijkPersoon | Association | variant | Relatie |
| Wijk | ligt in | Gemeente | Association | variant | Wijk, Gemeente |
| Wijk | ligt in | Woonplaats | Association | variant | Wijk |
| Woonplaats | ligt in | Gemeente | Association | variant | Woonplaats, Gemeente |
| Zaak | betreft | Project | Association | variant | Project |
| ZakelijkRecht | heeft eigenaar | Eigenaar | Association | variant | Zakelijk Recht |
| ZakelijkRecht | heeft | Kostenplaats | Association | variant | Zakelijk Recht |
| ZakelijkRecht | pacht | Pachter | Association | variant | Zakelijk Recht |
