# Aanbod vastleggen (PvE 2–10, 14–18): verantwoording

Overgenomen in de specificatie ([aanbod](../../specificaties/eisen/aanbod.md)); de criteria en testregels staan alleen daar. Deze pagina zegt waar elk oud criterium bleef, wat is aangevuld, en welke wensen de criteria raken. Van 136 naar 33 criteria in 10 clusters; de oude tekst staat in Git.

Een aanbieder registreert zijn software en diensten één keer, en houdt bij of hij ze levert en ondersteunt. Ontbreekt er iets, dan voert een afnemer het op namens de aanbieder, die de registratie daarna in beheer neemt.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen buiten het pakket waarop een criterium steunt. Het advies geldt voor de hele specificatie, zoals in [Organisatie](organisatie.md#pve-eisen-en-wensen).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 2 | Software registreren en classificeren | Eis | 1, 3, 4 | |
| 3 | Contactpersoon per applicatie | Eis | 1 | |
| 4 | Ondersteunde standaarden en testrapporten | Eis | 2 | |
| 5 | Licentievorm | Eis | 1, 4 | |
| 6 | Registraties van derden in beheer nemen | Eis | 6 | |
| 7 | On-premise of cloud | Eis | 1, 4 | |
| 8 | Afnemers van een applicatie registreren | Eis | 6, 8 | |
| 9 | Overzicht van door derden geregistreerde applicaties en aanbieders | Eis | 7 | |
| 10 | Ontbrekende applicaties opvoeren namens een aanbieder | Eis | 5 | |
| 14 | Cloudprovider, hostinglocatie en jurisdictie | Wens (advies: Eis) | 9; C28, C30, C33 | Verweven: R12 staat in het GIV-Gemeenten, en 15 kiest uit wat hier is vastgelegd |
| 15 | Waar een gebruikte applicatie draait | Wens (advies: Eis) | 9; C30, C33 | Verweven: R13 staat in het GIV-Gemeenten, en Gebruik 31 (filter op hostinglocatie), Gebruik 42 (cloudtransitie) en Data-migratie 30 steunen erop |
| 16 | Diensten bij een applicatie | Wens (advies: Eis) | 10; C10, C12, C13, C18, C19, C20, C21, C22, C23 | Verweven: de enige manier om een dienst te registreren, terwijl de PvE-tekst van 68 en 71 (Eis) en API 105 en 106 diensten vragen |
| 17 | Afgenomen diensten registreren | Wens | 10 | Los te trekken met reparatie: het gebruik van een dienst (R14), het filter op afgenomen diensten (Gebruik 31) en de uitbestede dienst van een samenwerking (Gebruik 39) vervallen; het model kan blijven |
| 18 | Dienstverleners beoordelen | Wens | Nog niet ingedikt | Los te trekken: niets steunt erop |
| 19 | Beheren in een tabel | Wens | C14 | Los te trekken: het filter op leverbaarheid blijft bij het zoeken in het aanbod |
| Beheren content en configuratie 26 | Beginschermen per rol | Wens | C9, C12, C17, C18, C24, C25, C31, C33 | Los te trekken met reparatie, zoals bij [Organisatie](organisatie.md#pve-eisen-en-wensen): de werkvoorraad blijft eis (2, 4, 6, 8, 10) |

De overige wensen zijn los te trekken: geen criterium van dit pakket steunt erop.

## Aangevuld uit andere eisen en het GIV-Gemeenten

Een *aanname* staat in geen bron; de redacteur kan haar wijzigen.

| Aanvulling | Bron |
|---|---|
| Een applicatie heeft minstens één referentiecomponent: Software classificeren (C2) | Aanname: een gebruik heeft er minstens één nodig (R11), en de afnemer kiest uit die van de aanbieder ([Gebruik 37](../../specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties), 37-O3). Zonder kan geen gemeente de applicatie registreren. Nu staat in het GIV-Gemeenten nul of meer |
| Suite en bedrijfsobjecten: Softwaregegevens invullen (C1) | [GIV-Gemeenten, Aanbod](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod): *omvat*, *beheert of raadpleegt* |
| De datum bij niet meer leverbaar en einde ondersteuning is verplicht: C10, C11 | 2-O9: er *hoort* een datum *bij*; de signalen noemen haar |
| Ook de enige versie van SaaS-software kan einde ondersteuning krijgen: C5, C11 | Aanname: 2-O7 geeft haar Ondersteund, maar anders kan een aanbieder nooit zeggen dat de ondersteuning stopt |
| De datum wijzigen of weer leverbaar maken, met een nieuw signaal: Software niet meer leverbaar maken (C10) | Aanname: geen eis zegt het; zonder nieuw signaal klopt het eerste niet meer |
| Andere aanbieders krijgen hun signaal bij niet meer leverbaar en bij de laatste ondersteunde versie: C12 | 2-O15; [Begrippen](../../specificaties/informatiemodel%20en%20begrippen/begrippen.md), *Signaal* |
| Bij een koppeling ziet de aanbieder niet wie haar gebruikt: C10, C13 | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), 79-O22 |
| Verplicht bij één referentiecomponent is *verplicht* in de groepen: Ondersteunde standaarden bekijken (C8) | Aanname: de GEMMA kent beide per referentiecomponent, zoals Zaak- en documentservices |
| Een applicatie van een derde mag onvolledig zijn; de aanbieder vult haar aan als zij haar in beheer neemt: C15, C19 | [Gebruik 41](../../specificaties/eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling) (41-O4) noemt zo'n applicatie onvolledig; 10-O7 vraagt minder dan het GIV-Gemeenten verplicht stelt; 79-O18: onvolledig aanbod van de aanbieder is niet publiek |
| Na een weigering wijzigt de derde de registratie niet meer: Registratie weigeren (C20) | 6-O8: VNG is dan registratiebeheerder |
| Dubbel gebruik bij het samenvoegen van applicaties: C22, C23 | [GIV-Gemeenten, Gebruik](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik): één gebruik per applicatie; gelijk aan Gegevens kiezen (Organisatie C30) en Interne gegevens van een gebruik bekijken (Organisatie C37) |
| Een gebruik van een versie die niet blijft, heeft geen versie: Samengevoegde applicatie bekijken (C23) | Aanname: de versie is bij een gebruik optioneel (Gebruik 35-O4) |
| Ook software die de afnemer al gebruikt, is niet voor te stellen: Gebruik voorstellen (C24) | Eén gebruik per applicatie (Gebruik 35-O10); 8-O12 zegt het alleen voor een koppeling |
| Bij een koppeling zegt de melding niet waarom een voorstel niet kan: Gebruik voorstellen (C24) | 79-O22 en 84-O7: anders leidt de aanbieder eruit af dat de afnemer de koppeling gebruikt |
| Een hostingdienst mag er zijn zonder software: Dienst registreren (C28) | Aanname, in tegenspraak met R4: de aanbieder van de software legt vast waar zij draait, niet de cloudprovider (R12). Met R4 kan een cloudprovider zijn dienst niet registreren, en een aanbieder de dienst niet kiezen |
| Ook een ontbrekende hostingdienst: Ontbrekende dienst registreren (C30) | 16-O11; het GIV-Gemeenten: een hostingdienst is een dienst. Zonder kan software die op een ontbrekende cloud draait, niet worden opgeslagen (R12) |
| Een dienst verwijderen: Dienst registreren (C28) | Aanname, gelijk aan software (2-O13, O14); API 106 noemt het beëindigen van diensten |
| Een dienst heeft een leverbaarheid, met een datum en signalen: Dienst niet meer leverbaar maken (C33) | Besluit van de redacteur, 2026-12-16: zoals bij software. De waarschuwing bij het registreren is die van Gebruik 35-O11 |
| De uitnodiging staat in de werkvoorraad van de dienstverlener: Dienstverlener uitnodigen (C31) | Aanname: 16-O13 zegt niet waar; de [werkvoorraad](../../specificaties/informatiemodel%20en%20begrippen/begrippen.md) is wat een gebruiker moet afhandelen |

## Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: R3, R4, R6, R8, R9, R11 tot en met R16, R19 en de relaties van Softwareproduct, Dienst, Compliancy en Gebruik | Verwerkt. Bij het overnemen gewijzigd: *is geschikt voor* is bij een applicatie een of meer (C2), R4 geldt niet voor een hostingdienst (C28), en Dienst heeft een Leverbaarheid en een Datum niet meer leverbaar, waarbij de waardenlijst Leverbaarheid ook voor diensten geldt (C33). De diensten in de testdatabase hebben de waarde Leverbaar |
| [UX-teksten](../../specificaties/eisen/ux-teksten.md), uit het GIV-Gemeenten gegenereerd | Bij het overnemen hersteld: *Referentiecomponenten* is verplicht (C2), net als *Licentie* als de licentievorm open source is (C3), en de datums als de software niet meer leverbaar is of de versie einde ondersteuning heeft (C10, C11); *Soort dienst* en *Diensttype* zijn één veld (16-O7); de uitleg bij PaaS zegt wie wat beheert (C4); Leverbaarheid en Datum niet meer leverbaar staan ook bij een dienst, met uitleg die niet alleen over software gaat (C33) |
| Voorstel [Organisatie](organisatie.md) | Dubbel, hier vervallen: 3-O1, O2 en O4 (Contactpersonen aanwijzen, C24, en Contactgegevens bekijken, C21), 6-O10 (Organisatie zoeken, C2, en Aanmelding beoordelen, C10), 10-O6 (Ontbrekende aanbieder registreren, C18). Verwerkt bij het overnemen: een aanbod-beheerder registreert een ontbrekende aanbieder ook voor een dienst (C30) |
| Voorstel [Toegangsbeveiliging](toegangsbeveiliging.md) | Dubbel, hier vervallen: 8-O9, O10 en O11 (Afnemers van het eigen aanbod bekijken, C17), 10-O14 (Aanbod bekijken, C18). Hersteld bij het overnemen: in de testregels van C17 heeft Belastingsysteem 1 afnemer (Gemeente West, via Samenwerking Ring), met Gemeente Oost apart, als gepland |
| Autorisatiematrix (79), *Registreren aangeboden pakketten* en *Registreren gebruikte pakketten* | Klopt met de criteria |
| Gebruik 35, 37, 38, 40, 41 | Voor pakket 5: 38-O2, O3, O5, O6 en O7 zijn dubbel met C24 en C25, 40-O28 met C31, en 41-O12 met C9. De waarschuwing bij een gebruik van software die niet meer leverbaar is, blijft bij 35; het ondersteuningsniveau en een koppeling die vervalt, bij 40 |
| API 106 | 2-O6 en 14-O4 dwingen verplichte gegevens ook via de API af; 106-O4 en O5 (besluit van de redacteur, 2026-12-13) zeggen dat onvolledig aanbod wordt opgeslagen en gemarkeerd. 106 gaat voor |
| Referentiearchitectuur 74 en 75 | Een standaard met de architectuurstatus Einde ondersteuning, zoals TMLO, is niet nieuw te kiezen (74-O14), al mag een versie met die beheerstatus wel (4-O17). Dubbel, hier vervallen: hoe je een concept kiest (75-O7) |
| Beheren content en configuratie 23; Data-migratie 30 | Dubbel, hier vervallen: 5-O6 (tweede zin) en 16-O12 (beheer van waardenlijsten), en onvolledige gemigreerde software zonder hostingdienst (14-O4, 15-O5) |
| De testdatabase | Aangevuld: Zaaksysteem ook On-premises, omdat het twee versies heeft (2-O7); datums bij niet meer leverbaar, einde ondersteuning en het testrapport; Servicebus met de EUPL; de hostingoptie bij het gebruik van Zaaksysteem; en de invoer van de tests. De testregels van Organisatie en Toegangsbeveiliging blijven kloppen |

## Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Registreren en classificeren (2-O1), Eén keer (2-O2), Classificeren (2-O3), Soorten concepten (2-O4), Meerdere sectoren (2-O5) | Softwaregegevens invullen (C1), Software classificeren (C2); het kiezen van een concept vervalt: staat bij Referentiearchitectuur 75 |
| Wat software is en heeft (2-O6) | Softwaregegevens invullen (C1), Versies bijhouden (C5); de API vervalt: staat bij API 106 |
| Meerdere versies (2-O7), Zelf hosten (2-O8) | Versies bijhouden (C5) |
| Twee statussen (2-O9) | Software niet meer leverbaar maken (C10), Ondersteuning van een versie beëindigen (C11) |
| Niet meer leverbaar (2-O10, O11) | Software niet meer leverbaar maken (C10), Signaal over levering of ondersteuning bekijken (C12) |
| Vraag bij einde ondersteuning (2-O12) | Ondersteuning van een versie beëindigen (C11) |
| Verwijderen (2-O13, O14) | Software verwijderen (C13); de waarschuwing ook Software niet meer leverbaar maken (C10); de argumenten vervallen |
| Koppelingen blijven staan (2-O15) | Software niet meer leverbaar maken (C10), Ondersteuning van een versie beëindigen (C11); het signaal aan andere aanbieders: C12 |
| Signaal niet meer leverbaar (2-O16), Signaal einde ondersteuning (2-O17), Gebruik zonder versie (2-O18) | Signaal over levering of ondersteuning bekijken (C12); de letterlijke teksten vervallen: de woorden past VNG zelf aan |
| Gebruik verandert niet (2-O19) | Software niet meer leverbaar maken (C10), Ondersteuning van een versie beëindigen (C11) |
| Filter op leverbaarheid (2-O20) | Filteren op leverbaarheid, licentie en hosting (C14) |
| Zichtbaar in het applicatieoverzicht (2-O21) | Signaal over levering of ondersteuning bekijken (C12); de verwijzingen vervallen |
| Contactpersoon aanwijzen (3-O1), Account van de eigen organisatie (3-O2), Niet verplicht (3-O3) | Softwaregegevens invullen (C1); verder dubbel met Contactpersonen aanwijzen (Organisatie C24) |
| Verwijzingen (3-O4) | Vervalt: alleen verwijzingen |
| Standaarden registreren (4-O1), Standaarden bij referentiecomponenten (4-O2, O3, O4), Andere standaard (4-O5), Per versie (4-O6), Beheerstatus (4-O17) | Ondersteunde standaardversies kiezen (C6) |
| Testrapport (4-O7), Niet gecontroleerd (4-O11) | Testrapport toevoegen (C7), Ondersteunde standaarden bekijken (C8) |
| Wat een testrapport is (4-O8) | Vervalt: staat in het GIV-Gemeenten; link of bestand: Testrapport toevoegen (C7) |
| Uitleg over de standaard (4-O9) | Ondersteunde standaardversies kiezen (C6), Ondersteunde standaarden bekijken (C8) |
| Signaal bij een koppeling (4-O10) | Signaal over een standaardversie afhandelen (C9) |
| Bezoekers zien de standaarden (4-O12), Groepen (4-O13, O14, O15, O16), Nieuwe release (4-O18) | Ondersteunde standaarden bekijken (C8) |
| Licentievorm (5-O1), Wat een licentie is (5-O2), Waardenlijst (5-O3, O4), Meest voorkomende bovenaan (5-O5) | Licentie kiezen (C3); dat de lijst niet uit de GEMMA komt, vervalt: staat in het GIV-Gemeenten |
| Alleen uit de lijst (5-O6) | Licentie kiezen (C3); het beheer vervalt: staat bij Beheren content en configuratie 23 |
| Filter op licentie (5-O7) | Filteren op leverbaarheid, licentie en hosting (C14) |
| Applicaties van derden (6-O1), Signaal (6-O2) | Signalen en voorstellen overzien (C18), Registratie in beheer nemen (C19) |
| In beheer nemen (6-O3, O4), Registrator (6-O6), Alleen de aanbieder wijzigt (6-O7) | Registratie in beheer nemen (C19); dat de aanbieder de registrator niet ziet: ook Signalen en voorstellen overzien (C18) |
| Koppeling (6-O5) | Vervalt: staat bij Gebruik 40 (O13, O22) |
| Weigeren (6-O8) | Registratie weigeren (C20), Registraties van derden overzien (C21) |
| Overzicht van signalen en suggesties (6-O9) | Signalen en voorstellen overzien (C18) |
| Controle bij het aanmelden (6-O10) | Vervalt: staat bij Organisatie zoeken en Aanmelding beoordelen (Organisatie C2, C10) |
| Signaal na activering (6-O11) | Signalen en voorstellen overzien (C18) |
| Hostingopties (7-O1, O2, O3, O4), Wie wat beheert (7-O5) | Hostingopties kiezen (C4) |
| Filter op hosting (7-O6, O7) | Filteren op leverbaarheid, licentie en hosting (C14) |
| Gebruik voorstellen (8-O1, O2), Werkvoorraad (8-O4), Niet meer leverbaar (8-O7) | Gebruik voorstellen (C24) |
| Bevestigen of afwijzen (8-O3, O5), Na een afwijzing (8-O6), Alleen bevestigd telt (8-O8) | Voorgesteld gebruik bevestigen of afwijzen (C25); O6 ook Gebruik voorstellen (C24) |
| Afnemers zien (8-O9, O10, O11) | Vervallen: dubbel met Afnemers van het eigen aanbod bekijken (Toegangsbeveiliging C17) |
| Koppeling voorstellen (8-O12) | Gebruik voorstellen (C24), Voorgesteld gebruik bevestigen of afwijzen (C25) |
| Waarschuwing bij een koppeling (8-O13) | Voorgesteld gebruik bevestigen of afwijzen (C25) |
| Overzicht (8-O14) | Signalen en voorstellen overzien (C18) |
| Overzicht voor de functioneel beheerder (9-O1, O4), Wijzigen (9-O2), Filter op registrator (9-O7) | Registraties van derden overzien (C21) |
| Samenvoegen (9-O3), Op verzoek van de aanbieder (9-O6) | Applicaties samenvoegen (C22); aanbieders samenvoegen staat bij Organisatie (C29 tot en met C33) |
| Wat er meegaat (9-O5) | Applicaties samenvoegen (C22), Samengevoegde applicatie bekijken (C23) |
| Ontbrekende applicatie (10-O1), Door een aanbieder (10-O2), Opnemen door anderen (10-O3), Vermelding (10-O4), Eerst zoeken (10-O5), Invullen (10-O7), Geen contactpersoon (10-O8) | Ontbrekende applicatie registreren (C15) |
| Aanbieder staat er niet in (10-O6) | Ontbrekende applicatie registreren (C15); het registreren zelf staat bij Organisatie (C18) |
| Signaal aan de aanbieder (10-O9) | Signalen en voorstellen overzien (C18), Registratie in beheer nemen (C19) |
| Aanbieder bestaat niet (10-O10), Geen reactie (10-O13) | Ontbrekende applicatie registreren (C15), Registraties van derden overzien (C21) |
| Uitnodigen (10-O11) | Ontbrekende aanbieder uitnodigen (C16) |
| Na vier weken (10-O12) | Aanbieder opvolgen die zich niet aanmeldt (C17) |
| Wie haar ziet (10-O14) | Vervalt: staat bij Aanbod bekijken (Toegangsbeveiliging C18) |
| Wie haar wijzigt (10-O15) | Ontbrekende applicatie registreren (C15) |
| Cloudprovider (14-O1, O2), Locatie en jurisdictie (14-O3), Minstens één bij SaaS (14-O4), Andere hostingopties (14-O5) | Hostingdiensten van software kiezen (C26); onvolledig na de migratie vervalt: staat bij Data-migratie 30 |
| Aantonen waar de data is (14-O6) | Hostingdiensten van software kiezen (C26): iedereen ziet het |
| Waar het gebruik draait (15-O1), Hostingoptie (15-O2), Bij SaaS (15-O3), Bij IaaS, PaaS en On-premises (15-O4), Afdwingen (15-O5) | Vastleggen waar een gebruik draait (C27); onvolledig na de migratie vervalt: staat bij Data-migratie 30 |
| Geen afgenomen dienst (15-O6) | Afgenomen dienst registreren (C32) |
| Inzicht in de cloudtransitie (15-O7) | Vervalt: geen handeling; de statistiek staat bij Gebruik 42 |
| Dienst vastleggen (16-O1), Voor een koppeling (16-O2), Wat een dienst heeft (16-O4), Geen prijs (16-O5), Soort dienst (16-O6, O7), Altijd ergens voor (16-O8), Contactpersonen (16-O9), Maakt gebruik van (16-O10) | Dienst registreren (C28); O10 ook Diensten bij software of een koppeling bekijken (C29) |
| Overzicht van diensten (16-O3) | Diensten bij software of een koppeling bekijken (C29) |
| Ontbrekende dienst (16-O11) | Ontbrekende dienst registreren (C30) |
| Beheer van diensttypen (16-O12) | Vervalt: staat bij Beheren content en configuratie 23 |
| Dienstverlener uitnodigen (16-O13) | Dienstverlener uitnodigen voor een koppeling (C31); wie een koppeling ziet: Toegangsbeveiliging C18 |
| Afgenomen diensten (17-O1), Anderen zien ze (17-O2), Eigen gebruik (17-O3), Vanuit beide kanten (17-O4), Minstens één (17-O5), Geen hostingdienst (17-O6) | Afgenomen dienst registreren (C32) |
| Beoordelen (18-O1, O2) | Blijft staan: na de eerste oplevering |
