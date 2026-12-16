# Aanbod vinden en in bulk bijwerken (PvE 1, 11–13, 19–21): verantwoording

Overgenomen in de specificatie ([aanbod](../../specificaties/eisen/aanbod.md)); de criteria en testregels staan alleen daar. Deze pagina zegt waar elk oud criterium bleef, wat is aangevuld, en welke wensen de criteria raken. Van 68 naar 19 criteria in 7 clusters; de oude tekst staat in Git.

Iedereen vindt software en diensten die passen bij wat een gemeente al heeft, en vergelijkt ze. Een beheerder werkt veel gegevens tegelijk bij, in een tabel of via een spreadsheet, en statistieken en advies laten zien wat er in de catalogus gebeurt.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen buiten het pakket waarop een criterium steunt. Het advies geldt voor de hele specificatie, zoals in [Organisatie](organisatie.md#pve-eisen-en-wensen).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 1 | Zoeken en filteren op standaarden | Eis | 1 | |
| 11 | Advies met AI | Wens | 7 | Los te trekken: niets steunt erop |
| 12 | Zoeken en filteren op diensten | Wens | 2; C6, C8 | Los te trekken met reparatie: diensten vergelijken (C8) vervalt, want de gebruiker kiest ze in de zoekresultaten; ook de verwijzing bij Beheren content en configuratie 25 (O4) vervalt |
| 12a | Exporteren naar een spreadsheet | Eis | 5 | |
| 13 | Importeren uit een spreadsheet | Wens | 5 | Los te trekken met reparatie: de zin over een import bij Gebruik 35 (O11) vervalt; de export blijft |
| 19 | Beheren in een tabel | Wens | 4 | Los te trekken: niets steunt erop; het overzicht zelf en zijn filters blijven |
| 20 | Statistieken | Wens | 6 | Los te trekken met reparatie: de verwijzing bij Gebruik 42 vervalt, en de rij in de autorisatiematrix geldt dan alleen voor 42; het aantal afnemers blijft in Toegangsbeveiliging 79 |
| 21 | Applicaties vergelijken | Wens | 3 | Los te trekken met reparatie: Gebruik 34-O11 (applicaties naast elkaar zetten) vervalt |
| 14 | Cloudprovider, hostinglocatie en jurisdictie | Wens (advies: Eis) | C5, C7 | Verweven: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen) |
| 16 | Diensten bij een applicatie | Wens (advies: Eis) | 2; C7, C8, C9, C11, C12, C16, C17, C18 | Verweven: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen) |
| Niet-functioneel 90 | Logging van activiteiten | Wens (advies: Eis) | C16, C17 | Verweven: zie [Toegangsbeveiliging](toegangsbeveiliging.md#pve-eisen-en-wensen); zonder de gebruiksgebeurtenissen zijn er geen cijfers over activiteit en belangstelling |

De overige wensen zijn los te trekken: geen criterium van dit pakket steunt erop.

## Aangevuld uit andere eisen en het GIV-Gemeenten

Een *aanname* staat in geen bron; de redacteur kan haar wijzigen.

| Aanvulling | Bron |
|---|---|
| Aanbod is altijd te vinden op naam en op aanbieder, een dienst ook op haar soort: C1, C5 | Besluit van de redacteur, 2026-12-16 |
| Filteren op aanbod waarvan de aanbieder de gegevens zelf bijhoudt: C1, C5 | Besluit van de redacteur, 2026-12-16 (*zelf geregistreerd*). Het filter gebruikt de Registratiebeheerder, zodat ook telt wat een aanbieder in beheer nam (6-O3) (aanname); wie het aanbod registreerde, ziet een aanbieder niet (79), en dat filter is er alleen voor afnemers en VNG (9-O7) |
| Van een gegeven met één waarde kies je één waarde tegelijk: Zoeken en filteren in het aanbod (C1) | Aanname: 1-O4 laat waarden samenwerken als EN; twee aanbieders tegelijk geeft dan nooit een resultaat |
| Bij meer referentiecomponenten staat verplicht of aanbevolen er per referentiecomponent bij: Filteren op standaarden (C2) | 1-O8; gelijk aan Ondersteunde standaardversies kiezen (Aanbod vastleggen C6) |
| Ook de diensten van een aanbieder die niet Actief is, zijn niet te vinden: C1 | 1-O5 noemt alleen applicaties; bij Organisatie Inactief zetten (Organisatie C27) is de aanbieder zelf niet te vinden |
| Alleen koppelingen die de gebruiker mag zien, tellen mee: C3, C4 | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), 79-O22 en O23: een bezoeker ziet alleen aangeboden koppelingen |
| Het filter op koppelingen kiest wat er aan de andere kant staat: Filteren op koppelingen (C4) | Aanname: 1-O15 noemt alleen het filter; het doel is software die samenwerkt met de eigen applicaties en voorzieningen |
| Het filter op soort dienst kent ook Hostingdienst, en het filter op software telt wat op een hostingdienst draait: Zoeken en filteren op diensten (C5) | Eén lijst: Dienst registreren (Aanbod vastleggen C28). Het tweede is een aanname: een hostingdienst is niet *aangeboden voor* software (R4), en was anders met dit filter niet te vinden |
| Twee tot vier geldt ook voor diensten: Kiezen wat je vergelijkt (C6) | Aanname: 21-O8 noemt alleen applicaties; de omschrijving van 21 zegt *op dezelfde manier* |
| Een hostingdienst telt niet mee bij het aantal aanbieders: Applicaties vergelijken (C7) | 21-O3 en O5 gaan over diensten die voor de applicatie worden *aangeboden*; hosting staat apart (21-O6) |
| Waarschuwingen gelden ook in de tabel en bij de import: C9, C13 | 19-O4 en 13-O4 (dezelfde controles); [Gebruik 35](../../specificaties/eisen/gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht) (35-O11) noemt de waarschuwing bij een import |
| Bij een fout in één regel wijzigt er niets: Meer regels tegelijk wijzigen (C10) | Aanname, gelijk aan de import (13-O8) |
| Wie wat exporteert: Overzicht naar een spreadsheet exporteren (C11) | [Autorisatiematrix](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), *Gebruik exporteren* en *Aanbod exporteren*; zij gaat voor 12a-O3, dat de gebruik-raadpleger mist. Dat het aanbod van een gebruik-beheerder de gegevens van de software in zijn applicatieoverzicht is, volgt uit 12a-O4 (*het eigen ICT landschap*) |
| Wat het overzicht toont, telt, ook het standaardfilter op leverbaarheid: C11 | 12a-O6 en 2-O20 |
| De eigen export bevat de interne gegevens: Geëxporteerde gegevens bekijken (C12) | 12a-O8 en 79-O12: de eigen organisatie ziet ze. Anders dan bij de export naar een architectuurtool (Referentiearchitectuur C16), want dit bestand is om te bewerken en weer te importeren |
| Bij een koppeling geen namen van afnemers: C12 | 79-O22 (besluit van de redacteur, 2026-12-12) gaat voor 12a-O5; gelijk aan Afnemers van het eigen aanbod bekijken (Toegangsbeveiliging C17) |
| Een onbekend Object ID is een fout: Spreadsheet importeren (C13) | Aanname: 13-O5 en O6 noemen alleen een bekend en een ontbrekend Object ID |
| Ook een ongewijzigde regel wordt gemeld: Kiezen bij een tussentijdse wijziging (C15) | Volgt uit 13-O9: anders draait de import de wijziging van een ander ongemerkt terug |
| De laatste inlog per organisatie, zonder naam: Statistieken over de catalogus bekijken (C16) | Aanname: 20-O5 toont de *laatste datum van inloggen van gebruikers* aan elke gemeente, maar 78-O22 en O27 tonen accounts en hun laatste inlog alleen aan de beheerder van de eigen organisatie |
| Een aanbieder ziet niet door wie een applicatie is bekeken: Statistieken over het eigen aanbod bekijken (C17) | Aanname: gebruiksgebeurtenissen leggen de organisatie vast ([Niet-functioneel 90](../../specificaties/eisen/niet-functioneel.md#90-logging-van-activiteiten)); welke gemeente zich oriënteert, is voor een aanbieder afgeschermd zoals haar landschap (84) |
| Welke landelijke aantallen: Landelijke aantallen bekijken (C18) | Aanname, uit de voorbeelden van PvE 20: aantal leveranciers, gemeenten en samenwerkingen, en adoptie van standaarden; 20-O4 noemt ze niet |
| De marktverdeling telt afnemers, en noemt een niet-publieke aanbieder *overig*: C18 | Aanname: 20-O10 telt gebruiken, maar dan telt een samenwerking met tien deelnemers als één; de afscherming volgt uit 79-O19 en O23 |

## Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: R3, R4, R10, R12, R15, R16, R17 en de relaties van Compliancy, Aansluiting, Dienst en Gebruik | Verwerkt; niets te wijzigen in het model |
| Autorisatiematrix (79), *Raadplegen aanbod*, *Gebruik exporteren*, *Aanbod exporteren* en *Tonen statistieken gebruik* | Bij het overnemen te wijzigen in de specificatie, naast 20-O5 (laatste inlog alleen per organisatie, zonder naam) en de aanvulling van 1 en 12 (vinden op naam en aanbieder, en het filter op wat de aanbieder zelf bijhoudt): 12a-O3 en de omschrijving van 12a (ook de gebruik-raadpleger en de functioneel beheerder exporteren), 12a-O4 (de functioneel beheerder exporteert alles) en 12a-O5 (geen namen van afnemers bij een koppeling) |
| Voorstel [Organisatie](organisatie.md) | Dat een inactieve aanbieder in het applicatieoverzicht blijft staan (1-O5, tweede deel), staat bij Organisatie Inactief zetten (C27). Hier alleen dat haar aanbod niet te vinden is (C1) |
| Voorstel [Toegangsbeveiliging](toegangsbeveiliging.md) | Dubbel, hier vervallen: 1-O6 (Aanbod bekijken, C18), en wie de afnemers zijn in 20-O7 (Afnemers van het eigen aanbod bekijken, C17) |
| Voorstel [Aanbod vastleggen](aanbod-vastleggen.md) | Dubbel, hier vervallen: 19-O5 (Filteren op leverbaarheid, licentie en hosting, C14), en open en geaccepteerde signalen in 20-O8 (Signalen en voorstellen overzien, C18) |
| Voorstel [Referentiearchitectuur](referentiearchitectuur.md) | Dubbel, hier vervallen: 1-O14 (Uitleg bij een concept bekijken, C3). Filteren en zoeken op concepten staan daar (C1, C2) |
| Gebruik 31, 33, 34, 35, 42 en 43 | Voor pakket 5: de export naar een spreadsheet (31-O2) staat hier (C11), applicaties naast elkaar zetten (34-O11) ook (C6, C7), en de waarschuwing bij een import (35-O11) ook (C13). Vergelijkbare gemeenten vinden (1-O15, derde deel) staat daar, bij 33. Dat advies nooit meer toont dan de vrager mag zien (43-O2), is dubbel met C19 |
| Beheren content en configuratie 25 en 27 | Voor pakket 7: de voorgeschreven filters zijn die van C1 tot en met C5; hoe de zoekmachine weegt, staat daar. Bij 27-O1 kiest de functioneel beheerder de doorzochte velden: naam en aanbieder horen altijd aan te staan, anders klopt *altijd te vinden* (C1, C5) niet |
| API 104 en 105 | Geen tegenspraak; wat een bezoeker vindt, levert ook de API |
| UX 88, [Vormgeving](../../specificaties/eisen/ux-vormgeving.md) | Kolommen kiezen, een te brede tabel en een leeg resultaat staan daar, en vervallen hier |
| [UX-teksten](../../specificaties/eisen/ux-teksten.md) | Geen labels voor filters op standaarden en koppelingen, het vergelijken, de export, de import en de statistieken: dat zijn geen gegevens van het model; de testregels noemen ze zonder label |
| De testdatabase | Aangevuld: een standaardversie bij Belastingsysteem en bij Servicebus, aansluitingen bij koppeling 2, de dienst Koppelbeheer Dal, en Implementatie Noord als invoer van de import. De testregels van de andere voorstellen blijven kloppen |

## Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Zoeken en filteren op standaarden (1-O1), Standaardversies (1-O10), Standaard of versie (1-O11) | Filteren op standaarden (C2) |
| Iedereen (1-O2, O3), Filters samen (1-O4) | Zoeken en filteren in het aanbod (C1); de verwijzing naar de autorisatiematrix vervalt |
| Inactieve aanbieder (1-O5) | Zoeken en filteren in het aanbod (C1); het applicatieoverzicht vervalt: staat bij Organisatie Inactief zetten (Organisatie C27) |
| Wat een bezoeker ziet (1-O6) | Vervalt: staat bij Aanbod bekijken (Toegangsbeveiliging C18) |
| Verplicht en aanbevolen uit de GEMMA (1-O7, O8), Bij een referentiecomponent (1-O9) | Filteren op standaarden (C2) |
| Via een intermediair (1-O12) | Ondersteuning via een intermediair bekijken (C3) |
| Verouderde versie (1-O13) | Filteren op standaarden (C2) |
| Beheerder en link (1-O14) | Vervalt: staat bij Uitleg bij een concept bekijken (Referentiearchitectuur C3) |
| Goed samenwerken (1-O15) | Filteren op koppelingen (C4), Filteren op standaarden (C2); vergelijkbare gemeenten vervalt: staat bij Gebruik 33 |
| Advies met AI (11-O1), Geen inzicht in specifiek gebruik (11-O2, O3) | Advies vragen (C19) |
| Zoeken en filteren op diensten (12-O1), Filters (12-O2), Diensttypen (12-O3), Wie (12-O4) | Zoeken en filteren op diensten (C5) |
| Exporteren (12a-O1), Aanbod en gebruik (12a-O2), Wie (12a-O3), Eigen organisatie (12a-O4), Gefilterd (12a-O6), Excel en CSV (12a-O10) | Overzicht naar een spreadsheet exporteren (C11); O3 en O4 gewijzigd volgens de autorisatiematrix |
| Namen van afnemers (12a-O5) | Geëxporteerde gegevens bekijken (C12), gewijzigd volgens 79-O22 |
| Gegevens en Object ID (12a-O7), Alleen wat hij mag zien (12a-O8, O9) | Geëxporteerde gegevens bekijken (C12) |
| Importeren (13-O1), Bestand van de export (13-O2), Rechten en controles (13-O4), Vooraf en fouten (13-O8) | Spreadsheet importeren (C13) |
| Object ID bepaalt (13-O3), Bijwerken (13-O5), Nieuw object (13-O6), Ontbrekende regel (13-O7) | Geïmporteerde gegevens bekijken (C14) |
| Na de export gewijzigd (13-O9) | Kiezen bij een tussentijdse wijziging (C15) |
| Beheren in een tabel (19-O1), Rechten en controles (19-O4) | Gegeven wijzigen in de tabel (C9) |
| Wat het portfolio is (19-O2) | Naar de inleiding van de criteria; staat ook in Begrippen |
| Wijzigen in de cel (19-O3) | Gegeven wijzigen in de tabel (C9), Meer regels tegelijk wijzigen (C10) |
| Niet meer leverbaar (19-O5) | Vervalt: staat bij Filteren op leverbaarheid, licentie en hosting (Aanbod vastleggen C14) |
| Statistieken (20-O1), Gemeente-specifiek (20-O2) | Statistieken over de catalogus bekijken (C16), Statistieken over het eigen aanbod bekijken (C17), Landelijke aantallen bekijken (C18) |
| Aanbod-beheerder (20-O3) | Statistieken over het eigen aanbod bekijken (C17) |
| VNG-raadpleger en bezoeker (20-O4) | Statistieken over de catalogus bekijken (C16), Landelijke aantallen bekijken (C18) |
| Voor gemeenten en samenwerkingen (20-O5) | Statistieken over de catalogus bekijken (C16) |
| Voor aanbieders (20-O6, O7) | Statistieken over het eigen aanbod bekijken (C17); wie de afnemers zijn, vervalt: staat bij Afnemers van het eigen aanbod bekijken (Toegangsbeveiliging C17) |
| Verwijzingen (20-O8) | Vervalt: alleen verwijzingen |
| Activiteit (20-O9) | Statistieken over de catalogus bekijken (C16), Statistieken over het eigen aanbod bekijken (C17); sterren vervallen: besluit van de product owner, 2026-12-15 |
| Marktverdeling (20-O10) | Landelijke aantallen bekijken (C18) |
| Gebeurtenissen vastleggen (20-O11) | Statistieken over de catalogus bekijken (C16); wat wordt vastgelegd, vervalt: staat bij Niet-functioneel 90 |
| Vergelijken (21-O1), Eigenschappen (21-O2), Statistieken (21-O3), Bedrijfsobjecten (21-O4), Diensten (21-O5), Hosting (21-O6), Aantal afnemers (21-O7) | Applicaties vergelijken (C7) |
| Kiezen (21-O8) | Kiezen wat je vergelijkt (C6) |
| Diensten vergelijken (21-O9, O10) | Kiezen wat je vergelijkt (C6), Diensten vergelijken (C8) |
| Wie (21-O11) | Kiezen wat je vergelijkt (C6) |
