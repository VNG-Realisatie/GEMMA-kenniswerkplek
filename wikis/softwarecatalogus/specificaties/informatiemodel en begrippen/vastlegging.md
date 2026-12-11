---
id: vastlegging
type: specificaties
bijgewerkt: 2026-12-10
---

<!-- Gegenereerd uit werkwijze/informatiemodel/*.yaml met tools/informatiemodel.py render; niet met de hand bewerken. -->

# Vastlegging

Wat het [GIV-Gemeenten](informatiemodel.md) bewust niet bevat, omdat het conceptueel is, maar wat eisen, de data-migratie of de API wel nodig hebben, en de afbeelding van het GIV-Gemeenten op het GIV. Geen volledig logisch model; het logisch model maakt de leverancier (besluit van de redacteur, 2026-12-10).

De afbeelding op het GIV noemt per element het GIV-element, *ontbreekt in het GIV* of een *bewuste afwijking* met de reden. Een verschil in vorm, zoals een specialisatie in het GIV-Gemeenten en een codelijst in het GIV, is een afbeelding en geen afwijking. De vastlegging noemt alleen wat het GIV niet al vastlegt: formaat, lengte, opmaak, de code van een waarde, identificatie en historie, met een link naar de eis die het vraagt.

## Afbeelding op het GIV

| Element | GIV |
|---|---|
| Aanbieder | `Leveranciersorganisatie` — *bewuste afwijking:* geen leveranciersrol (producent, leverancier, beheerder): de rol volgt uit *is eigenaar van* en uit het diensttype (besluit van de redacteur, 2026-12-03) |
| Aanbieder biedt aan voor Sector | `Organisatie behoort tot Sector` |
| Aanbieder is eigenaar van Dienst | `Leveranciersorganisatie heeft Voorzieningaanbod` |
| Aanbieder is eigenaar van Koppeling | *ontbreekt in het GIV* |
| Aanbieder is eigenaar van Softwareproduct | `Leveranciersorganisatie heeft Voorzieningaanbod` |
| Aanbieder is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Aanbieder sluit Overeenkomst | `Contract wordt afgesloten door Leveranciersorganisatie` — *bewuste afwijking:* één aanbieder per overeenkomst in plaats van een of meer: de overeenkomst is "tussen aanbieder en afnemer" |
| Aanbieder: Ondersteunende link: Link-URL | *ontbreekt in het GIV* |
| Aanbieder: Ondersteunende link: Linknaam | *ontbreekt in het GIV* |
| Aanbieder: Registratiebeheerder | *ontbreekt in het GIV* |
| Aanbodstatus | *ontbreekt in het GIV* |
| Account | `Gebruikersaccount` — *bewuste afwijking:* zonder `wachtwoord`: authenticatie valt buiten het model |
| Account is gekoppeld aan Organisatie | `Gebruikersrol` |
| Account: Accountstatus | *ontbreekt in het GIV* |
| Account: E-mailadres | `email, gebruikersnaam` |
| Account: Functie | *ontbreekt in het GIV* |
| Account: Naam: Achternaam | `achternaam` |
| Account: Naam: Tussenvoegsel | `tussenvoegsel` |
| Account: Naam: Voornaam | `voornaam` |
| Account: Telefoonnummer | *ontbreekt in het GIV* |
| Accountstatus | *ontbreekt in het GIV* |
| Afnemer | `Gebruikersorganisatie` |
| Afnemer behoort tot Sector | `Organisatie behoort tot Sector` |
| Afnemer is eigenaar van Koppeling | *ontbreekt in het GIV* |
| Afnemer registreert Gebruik | `Gebruikersorganisatie registreert Voorzieninggebruik` |
| Afnemer sluit Overeenkomst | `Contract wordt afgesloten door Gebruikersorganisatie` — *bewuste afwijking:* één afnemer per overeenkomst in plaats van een of meer: bij een raamovereenkomst registreert elke afnemer haar eigen overeenkomst ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie)) |
| Alle objecten: GEMMA type | `referentieconcepttype` |
| Alle objecten: Mutatiedatum | `mutatiedatum` — *bewuste afwijking:* bij elk object in plaats van alleen bij Voorzieninggebruik (besluit van de redacteur, 2026-12-03) |
| Applicatie | `Voorzieningstypelijst: software` |
| Applicatie beheert of raadpleegt Bedrijfsobject | *ontbreekt in het GIV* |
| Applicatie is geschikt voor Referentiecomponent | `Referentieconcept beschrijft Voorzieningversie` |
| Applicatieservice | `Referentieconcepttypelijst: applicatieservice` |
| Bedrijfsfunctie | `Referentieconcepttypelijst: bedrijfsfunctie` |
| Bedrijfsobject | `Referentieconcepttypelijst: bedrijfsobject` |
| Bevestigingsstatus | *ontbreekt in het GIV* |
| BIV-niveau | `BIV-classificatiegegevens` |
| Buitengemeentelijke voorziening | *ontbreekt in het GIV* |
| Cloud dienstverleningsmodel | *ontbreekt in het GIV* |
| Community | `Organisatietype` |
| Compliancy | `Voorzieningversie ondersteunt Standaardversie` — *bewuste afwijking:* een objecttype tussen softwareproduct en standaardversie, waarover een testrapport gaat, in plaats van een relatie vanaf de voorzieningversie (besluiten van de redacteur, 2026-12-02 en 2026-12-03) |
| Compliancy betreft Standaardversie | `Voorzieningversie ondersteunt Standaardversie` |
| Contactpersoon | *ontbreekt in het GIV* |
| Contactpersoon hoort bij Account | *ontbreekt in het GIV* |
| Contactpersoon: Aanspreekpunt | `isAanspreekpunt` — *bewuste afwijking:* in het GIV bij de gebruikersrol, "contactpersoon die een Organisatie vertegenwoordigd"; hier bij de contactpersoon |
| Dienst | `Voorzieningaanbod` |
| Dienst heeft contactpersoon Contactpersoon | *ontbreekt in het GIV* |
| Dienst is aangeboden voor Koppeling | `Voorzieningaanbod heeft betrekking op Voorzieningversie` |
| Dienst is aangeboden voor Softwareproduct | `Voorzieningaanbod heeft betrekking op Voorzieningversie` |
| Dienst is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Dienst: Dienstnaam | `naam` |
| Dienst: Diensttype | `leveranciersorganisatierol` |
| Dienst: Omschrijving | `omschrijving` |
| Dienst: Prijsmodel | *ontbreekt in het GIV* |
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
| Externe koppeling | *ontbreekt in het GIV* |
| Externe koppeling verbindt met Buitengemeentelijke voorziening | *ontbreekt in het GIV* |
| Gebruik | `Voorzieninggebruik` — *bewuste afwijking:* over een softwareproduct, een dienst of een koppeling met nul of meer versies in plaats van over één versie; zonder `beheerder` (de afnemer en de contactpersoon dekken het); `isPrivacygevoeligeVoorziening`, `isBedrijfskritisch` en de BBN-score komen bij de IBD-wensen ([todo](../../todo.md)) (besluit van de redacteur, 2026-12-03) |
| Gebruik betreft Dienst | *ontbreekt in het GIV* |
| Gebruik betreft Koppeling | `Voorzieninggebruik heeft betrekking op Voorzieningversie` |
| Gebruik betreft Softwareproduct | `Voorzieninggebruik heeft betrekking op Voorzieningversie` |
| Gebruik betreft versie Softwareversie | `Voorzieninggebruik heeft betrekking op Voorzieningversie` — *bewuste afwijking:* nul of meer versies in plaats van precies één (besluit van de redacteur, 2026-12-03) |
| Gebruik heeft contactpersoon Contactpersoon | *ontbreekt in het GIV* |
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
| Gebruik: Hostingoptie | *ontbreekt in het GIV* |
| Gebruik: IBP-risicoanalyse: Maatregel | `maatregelBeschrijving` |
| Gebruik: IBP-risicoanalyse: Risico | `risicobeschrijving` |
| Gebruik: Interne notitie | *ontbreekt in het GIV* |
| Gebruikersrol | `Roltypelijst` — *bewuste afwijking:* vijf gebruikersrollen in plaats van administrator, beheerder en raadpleger (besluiten van de redacteur, 2026-12-02) |
| Gebruiksstatus | `Gebruikstatuslijst` — *bewuste afwijking:* vier statussen in plaats van inGebruik en uitgefaseerd, zoals het Archi-model |
| Gemeente | `Organisatietype` |
| Gemeente is deelnemer van Samenwerking | `is onderdeel van` |
| Gemeente is lid van Community | `is onderdeel van` |
| Gemeente: CBS-nummer | *ontbreekt in het GIV* |
| GEMMA-domein | *ontbreekt in het GIV* |
| GEMMA-domein is afkomstig uit Referentiearchitectuur | *ontbreekt in het GIV* |
| GEMMA-domein: Domeinnaam | *ontbreekt in het GIV* |
| Hostinglocatie, jurisdictie | *ontbreekt in het GIV* |
| Interne koppeling | *ontbreekt in het GIV* |
| Interne koppeling verbindt met Applicatie | `Voorzieningversie heeft koppeling met Voorzieningversie` |
| Is gekoppeld aan: Gebruikersrol | `roltype` |
| Koepelorganisatie | `Organisatietype` |
| Koppeling | `Koppeling` |
| Koppeling implementeert Standaardversie | *ontbreekt in het GIV* |
| Koppeling is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Koppeling loopt via Softwareproduct | *ontbreekt in het GIV* |
| Koppeling verbindt Applicatie | `Voorzieningversie heeft koppeling met Voorzieningversie` |
| Koppeling wisselt uit Bedrijfsobject | *ontbreekt in het GIV* |
| Koppeling: Aanbodstatus | *ontbreekt in het GIV* |
| Koppeling: Afgewezen | *ontbreekt in het GIV* |
| Koppeling: Datum aanbodstatus | *ontbreekt in het GIV* |
| Koppeling: Protocol | `typeKoppeling` |
| Koppeling: Registratiebeheerder | *ontbreekt in het GIV* |
| Koppeling: Richting | *ontbreekt in het GIV* |
| Koppeling: Toelichting | *ontbreekt in het GIV* |
| Leverancier | `Organisatietype` |
| Leverancier is lid van Community | `is onderdeel van` |
| Licentie | *ontbreekt in het GIV* |
| Licentievorm | *ontbreekt in het GIV* |
| Organisatie | `Organisatie` — *bewuste afwijking:* geen `kvk-nummer` als unieke aanduiding: een community is geen rechtspersoon, en de keuze tussen holding en werkmaatschappij verdwijnt (besluit van de redacteur, 2026-12-01) |
| Organisatie: Contactgegevens: Algemeen e-mailadres | *ontbreekt in het GIV* |
| Organisatie: Contactgegevens: Telefoonnummer | *ontbreekt in het GIV* |
| Organisatie: Contactgegevens: Website | *ontbreekt in het GIV* |
| Organisatie: Korte beschrijving | *ontbreekt in het GIV* |
| Organisatie: Lange beschrijving | *ontbreekt in het GIV* |
| Organisatie: Logo | *ontbreekt in het GIV* |
| Organisatie: Organisatienaam | `organisatienaam` |
| Organisatie: Registratiestatus | *ontbreekt in het GIV* |
| Overeenkomst | `Contract` — *bewuste afwijking:* zonder `contractnummer`: geen eis gebruikt het (besluit van de redacteur, 2026-12-03) |
| Overeenkomst betreft Dienst | `Contract betreft Voorzieningaanbod` |
| Overeenkomst betreft Gebruik | `Contract betreft Voorzieninggebruik` — *bewuste afwijking:* een of meer gebruiken in plaats van één ([Gebruik 36](../eisen/gebruik.md#36-contractinformatie)) |
| Overeenkomst betreft Softwareproduct | *ontbreekt in het GIV* |
| Overeenkomst: Looptijd: Afloopdatum | `afloopdatum` |
| Overeenkomst: Looptijd: Ingangsdatum | `ingangsdatum` |
| Overeenkomst: Overeenkomstnaam | `titel` |
| Overeenkomst: Overeenkomsttype | *ontbreekt in het GIV* |
| Overeenkomst: Prijs: Eenmalige kosten | *ontbreekt in het GIV* |
| Overeenkomst: Prijs: Jaarlijkse kosten | *ontbreekt in het GIV* |
| Overeenkomst: Verlengingsopties | *ontbreekt in het GIV* |
| Overeenkomsttype | *ontbreekt in het GIV* |
| Prijsmodel | *ontbreekt in het GIV* |
| Protocol | *ontbreekt in het GIV* |
| Referentiearchitectuur | `Referentiearchitectuur` |
| Referentiearchitectuur behoort tot Sector | `Referentiearchitectuur behoort tot Sector` |
| Referentiearchitectuur: Referentiearchitectuurnaam | `referentiearchitectuurNaam` — *bewuste afwijking:* vrije tekst in plaats van een naam uit een vaste lijst (NORA, GEMMA, FORA, …): de catalogus leest de naam in met het model |
| Referentiearchitectuur: Release: Datum | *ontbreekt in het GIV* |
| Referentiearchitectuur: Release: Versie | *ontbreekt in het GIV* |
| Referentiecomponent | `Referentieconcepttypelijst: referentiecomponent` |
| Referentiecomponent vraagt Standaard | *ontbreekt in het GIV* |
| Referentieconcept | `Referentieconcept` — *bewuste afwijking:* zonder `status`: de catalogus leest alleen de actuele release (besluit van de redacteur, 2026-12-03); ook standaarden en buitengemeentelijke voorzieningen (besluit van de redacteur, 2026-12-10) |
| Referentieconcept is afkomstig uit Referentiearchitectuur | `Referentieconcept afkomstig uit Referentiearchitectuur` |
| Referentieconcept is ingedeeld in GEMMA-domein | *ontbreekt in het GIV* |
| Referentieconcept: Applicatieservice | *ontbreekt in het GIV* |
| Referentieconcept: Bedrijfsfunctie | *ontbreekt in het GIV* |
| Referentieconcept: Conceptnaam | `naam` |
| Referentieconcept: Doelgroep | *ontbreekt in het GIV* |
| Referentieconcept: Externe URL | `externeURL` |
| Referentieconcept: Omschrijving | `omschrijving` |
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
| Softwareproduct heeft Compliancy | `Voorzieningversie ondersteunt Standaardversie` |
| Softwareproduct heeft contactpersoon Contactpersoon | *ontbreekt in het GIV* |
| Softwareproduct heeft versie Softwareversie | `Voorziening wordt uitgegeven als Voorzieningversie` |
| Softwareproduct is geregistreerd door Organisatie | *ontbreekt in het GIV* |
| Softwareproduct omvat Softwareproduct | `Voorzieningversie omvat Voorzieningversie` |
| Softwareproduct: Cloud dienstverleningsmodel | *ontbreekt in het GIV* |
| Softwareproduct: Hostinglocatie | *ontbreekt in het GIV* |
| Softwareproduct: Jurisdictie | *ontbreekt in het GIV* |
| Softwareproduct: Licentie: Naam | *ontbreekt in het GIV* |
| Softwareproduct: Licentie: Verwijzing | *ontbreekt in het GIV* |
| Softwareproduct: Licentie: Vorm | *ontbreekt in het GIV* |
| Softwareproduct: Logo | *ontbreekt in het GIV* |
| Softwareproduct: Omschrijving | `objectomschrijving` |
| Softwareproduct: Productnaam | `voorzieningnaam` |
| Softwareproduct: Registratiebeheerder | *ontbreekt in het GIV* |
| Softwareproduct: URL productpagina | `externeURLProductpagina` |
| Softwareversie | `Voorzieningversie` — *bewuste afwijking:* daar staat de voorzieningversie centraal en is een gebruik van precies één versie; hier staat het softwareproduct centraal, heeft een softwareproduct in het aanbod minstens één versie, en heeft een gebruik nul of meer versies (besluit van de redacteur, 2026-12-03) |
| Softwareversie: Aanbodstatus | *ontbreekt in het GIV* |
| Softwareversie: Datum per aanbodstatus: Einde ondersteuning | `einddatumOndersteuning` |
| Softwareversie: Datum per aanbodstatus: In gebruik | `productieDatum` |
| Softwareversie: Datum per aanbodstatus: In ontwikkeling | *ontbreekt in het GIV* |
| Softwareversie: Datum per aanbodstatus: Teruggetrokken | *ontbreekt in het GIV* |
| Softwareversie: Omschrijving | `versieomschrijving` — *bewuste afwijking:* samengevoegd met `releaseNotes` (besluit van de redacteur, 2026-12-03) |
| Softwareversie: Versienaam | `versienaam` — *bewuste afwijking:* `versienummer` niet overgenomen: één aanduiding per versie volstaat (besluit van de redacteur, 2026-12-03) |
| Standaard | `Standaard` — *bewuste afwijking:* zonder beheerorganisatie, standaardtype, grondslag, modelverwijzing en de statusgegevens van Forum Standaardisatie: geen eis gebruikt ze (besluit van de redacteur, 2026-12-03) |
| Standaard heeft versie Standaardversie | `Standaard wordt uitgegeven als Standaardversie` |
| Standaardversie | `Standaardversie` — *bewuste afwijking:* zonder compliancy-instrument en `testrapportMoetGecontroleerdWorden`: geen eis gebruikt ze (besluit van de redacteur, 2026-12-03) |
| Standaardversie: Status | `Statusgegevens` — *bewuste afwijking:* de status in de GEMMA in plaats van de statussen van Forum Standaardisatie (besluit van de redacteur, 2026-12-03) |
| Standaardversie: Versieaanduiding | `standaardversie` |
| Status standaardversie | `Statuslijst` — *bewuste afwijking:* de statussen van de GEMMA in plaats van archief, geldend, in behandeling en in ontwikkeling (besluit van de redacteur, 2026-12-03) |
| Systeemsoftware | `Voorzieningstypelijst: infrastructuur` |
| Systeemsoftware is geschikt voor Technologiecomponent | `Referentieconcept beschrijft Voorzieningversie` |
| Technologiecomponent | *ontbreekt in het GIV* |
| Verbindingsrol | `Grondslaglijst` — *bewuste afwijking:* zonder de waarde *geen* |
| Vraagt: Verbindingsrol | `grondslag` — *bewuste afwijking:* bij de relatie met een referentiecomponent in plaats van bij de standaard: dezelfde standaard kan bij de ene verplicht en bij de andere aanbevolen zijn (besluit van de redacteur, 2026-12-03) |

## Vastlegging per element

| Element | Vastlegging |
|---|---|
| Aanbieder | Organisatierol aanbieder; een organisatie heeft een of twee organisatierollen, een koepelorganisatie ook geen. |
| Afnemer | Organisatierol afnemer. |
| Applicatie | Softwaretype Applicatie. |
| Community | Organisatietype Community. |
| Externe koppeling | Koppelingtype Extern; volgt uit wat de koppeling verbindt. |
| Gemeente | Organisatietype Gemeente; het GIV heeft de codelijst zonder waarden. |
| Interne koppeling | Koppelingtype Intern; volgt uit wat de koppeling verbindt. |
| Koepelorganisatie | Organisatietype Koepelorganisatie. |
| Leverancier | Organisatietype Leverancier. |
| Organisatie | Een intern, uniek ID dat de catalogus toekent (Object ID); geen KvK-nummer ([document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4, §9). |
| Organisatie: Korte beschrijving | Platte tekst van ten hoogste 300 tekens ([Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie)). |
| Organisatie: Lange beschrijving | Opgemaakte tekst met koppen, vet, cursief, lijsten en links ([Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie)). |
| Samenwerking | Organisatietype Samenwerking. |
| Systeemsoftware | Softwaretype Systeemsoftware. |

## Soorten uit de referentiearchitectuur

| Objecttype | ArchiMate-type | GEMMA type |
|---|---|---|
| Bedrijfsobject | BusinessObject | Bedrijfsobject |
| Buitengemeentelijke voorziening | ApplicationComponent | Buitengemeentelijke voorziening |
| Referentiecomponent | ApplicationComponent | Referentiecomponent |
| Standaard | Constraint | Standaard |
| Standaardversie | Constraint | Standaardversie |
| Technologiecomponent | SystemSoftware | Technologiecomponent |

## Technische gegevens

Gegevens zonder tegenhanger in het GIV-Gemeenten: identificatie, technische kenmerken en wat de catalogus bijhoudt over het gebruik ervan. Eisen, de migratie of de API vragen ze; een gegeven dat bij één objecttype hoort, noemt dat in de definitie (besluit van de redacteur, 2026-12-10).

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| ArchiMate-type | Het type van een element of relatie uit de GEMMA in het ingelezen ArchiMate-model, zoals ApplicationComponent (referentiecomponent), Constraint (standaard) of Association (relatie). Elk element en elke relatie uit de GEMMA heeft er een, ook een standaard; elementen zijn er met het GEMMA type op te filteren, relaties op het ArchiMate-type zelf. | tekst, 1 | [#146](../../bronduidingen/issues/146.md) r3; [#148](../../bronduidingen/issues/148.md) ([Referentiearchitectuur 74](../eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten)); besluit van de redacteur, 2026-12-03 (alle elementen en relaties uit de GEMMA) |
| Bronsysteem | Van een gebruik: naam van de externe toepassing die het gebruik via de API bijhoudt; zij leidt voor de gegevens die zij levert. Afgeleid: uit de toepassing die het gebruik via de API levert; wordt een relatie als een toepassing een eigen object wordt ([todo](../../todo.md), *Autorisatie van een toepassing*). *Andere termen:* PvE 44: externe bron, CMDB | tekst, 0..1 | besluiten van de redacteur, 2026-12-02 ([API en informatiemodel 107](api-en-informatiemodel.md#107-gebruik-registreren-via-een-besloten-api); naam); besluiten van de redacteur, 2026-12-03 (gegeven) en 2026-12-10 (vastlegging) |
| GEMMA type | Van een element uit de GEMMA: welk soort GEMMA-concept het is (Referentiecomponent, Standaard, Bedrijfsfunctie, …); met het ArchiMate-type de basis voor de filters, en voor een soort referentieconcept de herkenning bij inlezen en exporteren ([Soorten uit de referentiearchitectuur](#soorten-uit-de-referentiearchitectuur)). *Andere termen:* *GEMMA subtype* (Doelgroep, Domein): wordt uitgefaseerd ([#146](../../bronduidingen/issues/146.md) r4) | tekst, 1 | [#146](../../bronduidingen/issues/146.md) r3, r4; [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); besluiten van de redacteur, 2026-12-03 (kardinaliteit) en 2026-12-10 (vastlegging; de soorten zijn specialisaties) |
| Laatste activiteit | Van een accountkoppeling: laatste activiteit van het account voor de organisatie; wie het ziet: [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven). Afgeleid: uit het gebruik van de catalogus. | datum, 0..1 | [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §3.5; besluit van de redacteur, 2026-12-02 ([Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven)); besluiten van de redacteur, 2026-12-03 (gegeven) en 2026-12-10 (vastlegging) |
| Laatste inlog | Van een account: moment van de laatste inlog; wie het ziet: [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven). Afgeleid: uit het inloggen. | datum, 0..1 | [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §3.5; besluit van de redacteur, 2026-12-02 ([Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven)); besluiten van de redacteur, 2026-12-03 (gegeven) en 2026-12-10 (vastlegging) |
| Mutatiedatum | Datum van de laatste wijziging van het object in de catalogus; met haar haalt een bronsysteem de wijzigingen op ([API en informatiemodel 105](api-en-informatiemodel.md#105-het-gebruik-lezen-via-een-besloten-api)). Afgeleid: uit de laatste wijziging. | datum, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [API en informatiemodel 105](api-en-informatiemodel.md#105-het-gebruik-lezen-via-een-besloten-api); [Aanbod 20](../eisen/aanbod.md#20-statistieken); besluit van de redacteur, 2026-12-03 (alle objecten) |
| Object ID | Stabiele sleutel van een object. Bij een GEMMA-object (referentieconcept, standaard, standaardversie, cloud dienstverleningsmodel, buitengemeentelijke voorziening) een GUID die de GEMMA beheert: de sleutel voor de relatie van een applicatie met een referentieconcept over releases heen, voor de link naar GEMMA Online en voor deeplinks. Bij een object van de catalogus een sleutel die de catalogus toekent en die bij roundtrippen gelijk blijft. Ook een relatie heeft een Object ID als de catalogus haar als eigen object uitwisselt: in de AMEFF-export, zoals *gebruikt voor* en *geschikt voor*, en in de spreadsheet ([Aanbod 12a](../eisen/aanbod.md#12a-exporteren-naar-een-spreadsheet)). *Andere termen:* Niet te verwarren met het ArchiMate-ID (*identifier* in AMEFF), dat Archi genereert ([#148](../../bronduidingen/issues/148.md)) | tekst, 1 | [#148](../../bronduidingen/issues/148.md); [#69](../../bronduidingen/issues/69.md) r8; [document](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md), PvE 73; besluit van de redacteur, 2026-12-02 (roundtrippen, [Referentiearchitectuur 72](../eisen/referentiearchitectuur.md#72-applicatieoverzicht-exporteren-als-ameff-bestand)); besluit van de redacteur, 2026-12-03 (relaties) |
| Onvolledig | Markering van een object waaraan een gegeven ontbreekt dat de catalogus verplicht maakt, zoals een gemigreerd object of een gebruik dat via de API binnenkwam. Wanneer de beheerder het moet aanvullen: [Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) en [API en informatiemodel 107](api-en-informatiemodel.md#107-gebruik-registreren-via-een-besloten-api). Afgeleid: uit de ontbrekende verplichte gegevens. | ja/nee, 1 | besluit van de redacteur, 2026-12-02 ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren), [API en informatiemodel 107](api-en-informatiemodel.md#107-gebruik-registreren-via-een-besloten-api)); besluit van de redacteur, 2026-12-03 (gegeven) |
