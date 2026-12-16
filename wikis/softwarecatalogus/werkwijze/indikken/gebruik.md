# Gebruik (PvE 31–46): verantwoording

Overgenomen in de specificatie ([gebruik](../../specificaties/eisen/gebruik.md)); de criteria en testregels staan alleen daar. Deze pagina zegt waar elk oud criterium bleef, wat is aangevuld, en welke wensen de criteria raken. Van 158 naar 33 criteria in 8 clusters; de oude tekst staat in Git.

Een gemeente of samenwerking legt vast welke applicaties en koppelingen zij gebruikt, en deelt die kennis met andere gemeenten. Aanbieders geven aan hoe zij een koppeling ondersteunen.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen buiten het pakket waarop een criterium steunt. Het advies geldt voor de hele specificatie, zoals in [Organisatie](organisatie.md#pve-eisen-en-wensen).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 31 | Het eigen applicatieoverzicht filteren | Eis | 6 | |
| 32 | Zoeken en filteren in al het gebruik | Eis | 6 | |
| 33 | Gluren bij de buren | Eis | 6 | |
| 34 | Afnemers en vergelijkbare applicaties bij een applicatie | Eis | 6 | |
| 35 | Applicaties toevoegen aan het applicatieoverzicht | Eis | 1 | |
| 36 | Contractinformatie | Eis | 1 | |
| 37 | Alle informatie over de eigen applicaties | Eis | 1 | |
| 38 | Voorgestelde gebruiken bevestigen | Eis | Geen: staat bij Gebruik voorstellen en Voorgesteld gebruik bevestigen of afwijzen ([Aanbod vastleggen](aanbod-vastleggen.md) C24, C25) | |
| 39 | Een samenwerking registreert voor haar gemeenten | Eis | 2 | |
| 40 | Koppelingen registreren | Eis | 3, 4, 5 | |
| 41 | Standaard en toelichting bij een koppeling | Eis | 1, 3, 4, 5 | |
| 42 | Statistieken over het eigen applicatieoverzicht | Eis | 7 | |
| 43 | Advies met AI over het eigen landschap | Wens | 7 | Los te trekken: niets steunt erop |
| 44 | Gegevens uitwisselen met externe bronnen | Wens | 8 | Los te trekken: niets steunt erop. Downloaden kan dan nog (Aanbod 12a, Eis), en uitwisselen via de API ook (API 105 en 107, Eis) |
| 45 | Koppelingendiagram | Wens | 5 | Los te trekken: niets steunt erop |
| 46 | Applicaties beoordelen | Wens | Nog niet ingedikt | Los te trekken: niets steunt erop |
| Aanbod 13 | Importeren uit een spreadsheet | Wens | C33 | Los te trekken met reparatie: vooraf zien wat er verandert en de melding van fouten komen dan in C33 |
| Aanbod 15 | Waar een gebruikte applicatie draait | Wens (advies: Eis) | C24, C30 | Verweven: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen); zonder vervallen de filters en de statistiek over hosting |
| Aanbod 16 | Diensten bij een applicatie | Wens (advies: Eis) | C15 | Verweven: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen) |
| Aanbod 17 | Afgenomen diensten registreren | Wens | C1, C2, C7, C9, C24, C27, C30, C32 | Los te trekken met reparatie: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen); hier vervallen de zinnen over een afgenomen dienst |
| Aanbod 21 | Applicaties vergelijken | Wens | C29 | Los te trekken met reparatie: naast elkaar zetten vervalt |
| Beheren content en configuratie 26 | Beginschermen per rol | Wens | C8, C10, C11, C15, C16, C18 | Los te trekken met reparatie, zoals bij [Organisatie](organisatie.md#pve-eisen-en-wensen): de werkvoorraad blijft eis |

De overige wensen zijn los te trekken: geen criterium van dit pakket steunt erop.

## Aangevuld uit andere eisen en het GIV-Gemeenten

Een *aanname* staat in geen bron; de redacteur kan haar wijzigen.

| Aanvulling | Bron |
|---|---|
| De functioneel beheerder registreert ook gebruik, zonder interne gegevens: inleiding | [Autorisatiematrix](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), *Registreren gebruikte pakketten* en *Registreren koppelingen* |
| Een afnemer geeft bij elk gebruik een toelichting om te delen, los van de interne notitie: Toelichting bij het gebruik geven (C32) | Besluit van de redacteur, 2026-12-16. De koppeling zelf heeft ook een toelichting, en wie die bijhoudt, blijft zoals in R3. Dat VNG haar ook ziet en aanbieders niet, volgt uit 79-O20 en uit wat een aanbieder van een gebruik ziet |
| Een tweede gebruik van dezelfde applicatie is er niet; naast dat van een samenwerking mag een eigen gebruik wel: Applicatie toevoegen (C1) | 35-O10 waarschuwt alleen, maar een afnemer heeft één gebruik per applicatie ([GIV-Gemeenten, Gebruik](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik)); het gebruik van een samenwerking is van de samenwerking. Het tweede is een aanname |
| Zonder keuze is een document intern: Interne gegevens en documenten vastleggen (C4) | Aanname: *Gedeeld* is niet verplicht in het GIV-Gemeenten; zo deelt niemand iets per vergissing |
| De deelnemende gemeenten zien van een gebruik van de samenwerking ook de risico's en maatregelen: Gebruik van een samenwerking bekijken (C10) | Aanname, gelijk aan de notitie en de interne documenten (37-O12, O13); 79-O12 noemt ze samen *interne gegevens* |
| Een niet gedeelde overeenkomst van een samenwerking zien de deelnemers niet: Contractinformatie bekijken (C6) | 36-O2, letterlijk: alleen de afnemer zelf |
| Een gebruik verwijderen, en wat mee vervalt: Gebruik verwijderen (C7) | Aanname: [API 107](../../specificaties/eisen/api.md#107-gebruik-registreren-via-een-besloten-api) (O3) noemt beëindigen en 40-O14 verwijderen, maar geen eis zegt hoe. Een overeenkomst betreft minstens één gebruik, en een afgenomen dienst hoort bij minstens één (R14) |
| Ook een signaal als een gemeente als deelnemer wordt weggehaald: Deelnemers van een samenwerking beheren (C8) | Aanname: 39-O6 noemt alleen het vastleggen, maar bij weghalen verdwijnt er gebruik uit haar applicatieoverzicht |
| *Alle deelnemers* geldt voor de deelnemers van dat moment: Gebruik voor deelnemers registreren (C9) | GIV-Gemeenten, *is voor deelnemer*: een relatie met elke gekozen deelnemer |
| Een signaal aan de samenwerking als een gemeente haar deelname beëindigt: C10, C11 | Aanname: 39-O10 zegt dat de samenwerking het *ziet*; een signaal in de werkvoorraad is daarvoor de gewone weg |
| Eindigt de deelname, dan vervalt het gebruik voor de gemeente: Deelname aan een samenwerking beëindigen (C11) | GIV-Gemeenten, *is voor deelnemer* en R7 |
| Welke software intermediair kan zijn: Koppeling kiezen (C12) | De view *Definitie intermediaircomponenten* in het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#koppelingen) wijst ze aan (redacteur, 2026-12-16): de Gemeentelijke servicebuscomponent, Gegevensdistributiecomponent, Gegevensmagazijncomponent en Notificatierouteringcomponent, en technologiecomponenten zoals API-gateway en Message broker. De view staat nog niet in de GEMMA-release van 2026-10-02 ([todo](../../todo.md#voor-de-beheerder-van-de-gemma)). Een concept in ontwikkeling telt pas mee als het in gebruik is |
| Minstens één van standaard, maatwerk en weet ik niet: Standaard bij het gebruik kiezen (C13) | 40-O12 en 41-O6 |
| Wie de koppeling bijhoudt als een aanbieder haar opvoerde en niemand haar meer ondersteunt: Ondersteuning intrekken (C20) | 40-O25 en R3: VNG, als geen aanbieder met zo'n niveau meer deelneemt; dat het ook bij intrekken geldt, is een aanname |
| De aansluitingen blijven staan als niemand de koppeling meer ondersteunt: C20 | Aanname: de kennis blijft nuttig voor wie haar gebruikt, en alleen een aanbieder die ondersteunt mag ze wijzigen (R17) |
| VNG geeft een koppeling na een conflict terug: Conflict over een koppeling afhandelen (C21) | Aanname: 40-O25 zegt niet hoe het conflict eindigt |
| Wie een applicatieoverzicht ziet, filtert het: Applicatieoverzicht filteren (C24) | 33-O4: dat van een ander heeft dezelfde filters; de autorisatiematrix noemt bij *Filteren pakketoverzicht* alleen het eigen |
| VNG ziet ook de afnemers en de vergelijkbare applicaties: C25, C28, C29 | 32-O10 en O11; 79-O20: VNG ziet wat een afnemer ziet |
| Een gemeente telt één keer als afnemer: inleiding van cluster 6 | Aanname: volgt uit het tellen van gemeenten, niet van gebruiken (34-O6, O7) |
| Hoe de overlap wordt berekend: Vergelijkbare gemeenten vinden (C27) | Kiezen tussen al het gebruik, software, diensten en koppelingen: besluit van de redacteur, 2026-12-16. De berekening is een aanname, want 33-O9 noemt alleen een percentage: gedeeld door wat beide samen gebruiken, lijkt een grote gemeente niet vanzelf op iedereen. Ook een aanname: al het gebruik is de standaard, en de maat voor C30 |
| Welk gebruik meetelt, en over wie de gemiddelden gaan: Statistieken over het eigen applicatieoverzicht bekijken (C30) | Aanname, gelijk aan het aantal afnemers (34-O6) en aan [Aanbod vinden](aanbod-vinden.md) (cluster 6); met een gepland of uitgefaseerd gebruik klopt het beeld niet. Tien is een aanname |
| Uitwisselen met een CMDB kan ook op het scherm, met een bestand: Gegevens uitwisselen via een bestand (C33) | Besluit van de redacteur, 2026-12-16. Aannames: ook CSV, omdat een CMDB dat vaak levert; herkennen zonder Object ID, omdat een bronsysteem dat niet kent; en onvolledig opslaan, zoals bij API 107 (O10) |
| Ook de hostinglocatie *Ander land buiten de EU* telt: C30 | De waardenlijst in het GIV-Gemeenten; 42-O2 noemt alleen de VS en Europa |

## Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: R1, R3, R6, R7, R9, R10, R11, R13 tot en met R18 en de relaties van Gebruik, Koppeling, Aansluiting, Overeenkomst en Document | Verwerkt. Bij het overnemen gewijzigd: Gebruik heeft een Toelichting (niet verplicht, C32); bij *loopt via* is een intermediair software die geschikt is voor een referentiecomponent of technologiecomponent op de view *Definitie intermediaircomponenten* (C12) |
| [UX-teksten](../../specificaties/eisen/ux-teksten.md), uit het GIV-Gemeenten gegenereerd | Bij het overnemen hersteld: verplicht zijn *Gebruikt voor* (C2), *Beschrijving van het maatwerk* als er maatwerk is (C18), en *Standaarden* van een gebruik, dat ook een keuze *weet ik niet* heeft (C13); de uitleg bij *Interne notitie* klopt ook bij een samenwerking (C10). De toelichting bij een gebruik heeft een eigen label, *Toelichting op het gebruik*, want op het formulier van een nieuwe koppeling staat ook de toelichting van de koppeling (C14, C32) |
| [Autorisatiematrix](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) (79) | Bij het overnemen gewijzigd: *Filteren pakketoverzicht* volgt *Raadplegen gebruik*, dus ook de VNG-raadpleger en het applicatieoverzicht van een ander (33-O4) |
| Begrippen, *Signaal* | Bij het overnemen aangevuld: aan een gemeente die als deelnemer wordt weggehaald (C8), aan een samenwerking waarvan een gemeente haar deelname beëindigt (C10, C11), en over een weggehaalde standaardversie (C18) |
| Voorstel [Organisatie](organisatie.md) | Hersteld in de testregels van Afnemers zoeken (C20): Gemeente West heeft 3 applicaties, want Belastingsysteem staat via Samenwerking Ring in haar applicatieoverzicht; en het filter op Belastingsysteem geeft ook Gemeente West. Het kiezen van deelnemers bij het opvoeren blijft daar (C4, C14) |
| Voorstel [Toegangsbeveiliging](toegangsbeveiliging.md) | Dubbel, hier vervallen: wie het gebruik van anderen ziet (32-O8 tot en met O13 en 33-O5: Gebruik van andere organisaties bekijken, C16, en Afnemers van het eigen aanbod bekijken, C17), wie een koppeling ziet (40-O15, O21 deels: Aanbod bekijken, C18) en contactpersonen kiezen (37-O8: Contactpersoon kiezen, C4) |
| Voorstel [Aanbod vastleggen](aanbod-vastleggen.md) | Dubbel, hier vervallen: 38 helemaal (C24, C25), 35-O7 (C15), 35-O8 en 37-O9 (C27, C32), 40-O28 (C31) en 41-O12 (C9) |
| Voorstel [Aanbod vinden](aanbod-vinden.md) | Dubbel, hier vervallen: de export naar een spreadsheet (31-O2: C11), de waarschuwing bij een import (35-O11: C13), naast elkaar zetten (34-O11: C6, C7), andere statistieken (42-O7: C16, C17) en dat advies nooit meer toont dan de vrager mag zien (43-O2: C19). Het uploaden (C33) bouwt voort op de import daar (C13 tot en met C15) |
| Voorstel [Referentiearchitectuur](referentiearchitectuur.md) | Dubbel, hier vervallen: plotten en exporteren (31-O2: C9, C16) en een concept kiezen (37-O3: C5) |
| API 105 en 107 | Uitwisselen via de API is daar gedekt, voor pakket 7; met een bestand staat het hier (C33), en in de omschrijving van 44. 37-O5 weigert een gebruik zonder referentiecomponent ook via de API, maar 107-O9 en O10 slaan het op als onvolledig; 107 gaat voor, en 37-O5 is vervallen |
| Open vraag bij 32, *Afnemers uit andere sectoren* | Vervallen: de sector is impliciet per instantie van de catalogus (besluit van de redacteur); bij het overnemen verwijderd |
| Data-migratie 30 | Dubbel, hier vervallen: 37-O6 (een gemigreerd gebruik zonder referentiecomponent) |
| De testdatabase | Aangevuld met BAG Extract 2.1. De testregels van de andere voorstellen blijven kloppen |

## Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Filteren (31-O1), Per samenwerking (31-O3), Filters (31-O4), Wie filtert (31-O7) | Applicatieoverzicht filteren (C24) |
| Plotten en exporteren (31-O2) | Applicatieoverzicht filteren (C24); het plotten en exporteren zelf vervalt: staat bij Referentiearchitectuur (C9, C16) en Aanbod vinden (C11) |
| Wat het applicatieoverzicht is (31-O5, O6) | Naar de inleiding van de criteria; O6 ook Gebruik van een samenwerking bekijken (C10) |
| Zoeken in al het gebruik (32-O1), Afnemers en contactpersoon (32-O2), Filters (32-O3) | Zoeken in al het gebruik (C25) |
| Twee ingangen (32-O4) | Zoeken in al het gebruik (C25), Applicatieoverzicht van een andere organisatie bekijken (C26) |
| Alles van elkaar zien (32-O5, O6), Uitzonderingen (32-O7) | Interne gegevens en documenten vastleggen (C4), Contractinformatie bekijken (C6); de inzage zelf staat bij Gebruik van andere organisaties bekijken (Toegangsbeveiliging C16) |
| Soort organisatie en rol (32-O8, O9), Functioneel beheerder en VNG-raadpleger (32-O10, O11) | Vervallen: staan bij Gebruik van andere organisaties bekijken (Toegangsbeveiliging C16); wie wat mag, staat in de autorisatiematrix |
| Aanbieder (32-O12) | Vervalt: staat bij Afnemers van het eigen aanbod bekijken (Toegangsbeveiliging C17) |
| Bezoeker (32-O13) | Afnemers van een applicatie bekijken (C28) |
| Andere overheden (32-O14) | Vervalt: geen handeling in de catalogus |
| Exports en API's (32-O15) | Interne gegevens en documenten vastleggen (C4) |
| Gluren bij de buren (33-O1, O2), Kiezen (33-O3), Filters (33-O4), Contact (33-O6, O7) | Applicatieoverzicht van een andere organisatie bekijken (C26) |
| Van welke organisatie (33-O5) | Vervalt: staat bij Gebruik van andere organisaties bekijken (Toegangsbeveiliging C16) |
| Vergelijkbare gemeenten (33-O8, O9) | Vergelijkbare gemeenten vinden (C27) |
| Dezelfde maat (33-O10) | Statistieken over het eigen applicatieoverzicht bekijken (C30), Advies over het eigen applicatielandschap vragen (C31) |
| Afnemers en vergelijkbare applicaties (34-O1) | Afnemers van een applicatie bekijken (C28), Vergelijkbare applicaties bekijken (C29) |
| Contact zoeken (34-O2), Aantal en namen (34-O3, O4), Alleen bevestigd (34-O5), Welke status telt (34-O6), Via een samenwerking (34-O7), Voorgesteld (34-O8), Wie (34-O9) | Afnemers van een applicatie bekijken (C28) en de inleiding van cluster 6 |
| Vergelijkbare applicaties (34-O10), Naast elkaar (34-O11) | Vergelijkbare applicaties bekijken (C29) |
| Toevoegen (35-O1), Eén handeling (35-O9), Eén gebruik (35-O10) | Applicatie toevoegen (C1) |
| Anderen zien het (35-O2) | Interne gegevens en documenten vastleggen (C4) |
| Wat toevoegen is (35-O3), Versie optioneel (35-O4) | Applicatie toevoegen (C1), Gebruik beschrijven (C2) |
| Alleen gemeente of samenwerking (35-O5), Wie (35-O6) | Naar de inleiding van de criteria |
| Niet gevonden (35-O7) | Vervalt: staat bij Ontbrekende applicatie registreren (Aanbod vastleggen C15) |
| Afgenomen dienst (35-O8) | Vervalt: staat bij Afgenomen dienst registreren (Aanbod vastleggen C32) |
| Niet meer leverbaar (35-O11) | Applicatie toevoegen (C1), Gebruik beschrijven (C2); de letterlijke tekst en de argumenten vervallen, en de import staat bij Spreadsheet importeren (Aanbod vinden C13) |
| Contractinformatie (36-O1), Optioneel (36-O2), Gegevens (36-O5) | Overeenkomst vastleggen (C5); wie haar ziet: Contractinformatie bekijken (C6) |
| Wie haar ziet (36-O3, O4, O6) | Contractinformatie bekijken (C6) |
| Alle informatie (37-O1, O2), Waarvoor (37-O3, O5), Naam van een gebruik (37-O4) | Gebruik beschrijven (C2), BIV-classificatie vastleggen (C3); hoe hij een concept kiest, vervalt: staat bij Referentiearchitectuur C5 |
| Gemigreerd gebruik (37-O6) | Vervalt: staat bij Data-migratie 30 |
| Overeenkomst en documenten (37-O7) | Overeenkomst vastleggen (C5), Interne gegevens en documenten vastleggen (C4) |
| Contactpersoon (37-O8) | Gebruik beschrijven (C2); wie te kiezen is, staat bij Contactpersoon kiezen (Toegangsbeveiliging C4) |
| Waar het draait en diensten (37-O9) | Vervalt: staat bij Aanbod vastleggen (C27, C32) |
| Interne notitie (37-O10, O11), Documenten (37-O13), Wat anderen zien (37-O14, O15) | Interne gegevens en documenten vastleggen (C4); O14 ook BIV-classificatie vastleggen (C3) |
| Notitie van een samenwerking (37-O12) | Gebruik van een samenwerking bekijken (C10) |
| Voorgestelde gebruiken (38-O1 tot en met O7) | Vervallen: dubbel met Gebruik voorstellen en Voorgesteld gebruik bevestigen of afwijzen (Aanbod vastleggen C24, C25) |
| Direct toevoegen (38-O8) | Applicatie toevoegen (C1) |
| Voor gemeenten registreren (39-O1, O2), Deelnemers kiezen (39-O4), Eén gebruik (39-O8), Uitbestede dienst (39-O11) | Gebruik voor deelnemers registreren (C9) |
| Meer samenwerkingen (39-O3), Deelnemers beheren (39-O5, O7) | Deelnemers van een samenwerking beheren (C8) |
| Signaal en beëindigen (39-O6) | Deelnemers van een samenwerking beheren (C8), Deelname aan een samenwerking beëindigen (C11) |
| In het applicatieoverzicht van de gemeente (39-O9), Deelname aan een gebruik (39-O10) | Gebruik van een samenwerking bekijken (C10) |
| Voorgesteld gebruik voor deelnemers (39-O12) | Vervalt: staat bij Voorgesteld gebruik bevestigen of afwijzen (Aanbod vastleggen C25) |
| Koppelingen registreren (40-O1), Voorzieningen uit de GEMMA (40-O4), Intermediair (40-O6), Volgorde (40-O10), Bestaande koppelingen (40-O11), Niet meer leverbaar (40-O27) | Koppeling kiezen (C12) |
| Geen versies (40-O2), Geen eigenaar (40-O9) | Naar de inleiding van cluster 3 |
| Intern en extern (40-O3) | Vervalt: staat in het GIV-Gemeenten |
| Wat hij vastlegt (40-O5), Verplicht en optioneel (40-O12), Registrator (40-O13) | Nieuwe koppeling beschrijven (C14) |
| Gebruik van dezelfde koppeling (40-O7) | Koppeling kiezen (C12), Nieuwe koppeling beschrijven (C14) |
| Wie registreert (40-O8) | Naar de inleiding van de criteria; de aanbod-beheerder: Ondersteuningsniveau geven (C17), Koppeling opvoeren als aanbieder (C19) |
| Niet te wijzigen (40-O14) | Verkeerde koppeling vervangen (C15) |
| Betrokken aanbieders (40-O15) | Naar de inleiding van cluster 3, Ondersteuningsniveau geven (C17); welke koppelingen hij ziet, staat bij Toegangsbeveiliging (C17, C18), en het voorstellen bij Aanbod vastleggen (C24) |
| Signaal (40-O16) | Signaal over een nieuwe koppeling bekijken (C16) |
| Eén niveau (40-O17), Waarden (40-O18), Datum van bevestiging (40-O19) | Ondersteuningsniveau geven (C17); intrekken: Ondersteuning intrekken (C20) |
| Aanbieder voert op (40-O20) | Koppeling opvoeren als aanbieder (C19) |
| Niveaus zichtbaar (40-O21) | Koppeling bekijken (C22) |
| Wie de gegevens bijhoudt (40-O22), Niet ondersteund (40-O23) | Ondersteuningsniveau geven (C17), Ondersteuning intrekken (C20) |
| Geen garantie (40-O24) | Naar de inleiding van cluster 4 |
| Conflict (40-O25) | Conflict over een koppeling afhandelen (C21), Ondersteuning intrekken (C20) |
| Einde van een koppeling (40-O26) | Verkeerde koppeling vervangen (C15), Ondersteuning intrekken (C20) |
| Dienstverlener uitnodigen (40-O28) | Vervalt: staat bij Dienstverlener uitnodigen voor een koppeling (Aanbod vastleggen C31) |
| Standaard en toelichting (41-O1) | Standaard bij het gebruik kiezen (C13), Nieuwe koppeling beschrijven (C14), Toelichting bij het gebruik geven (C32) |
| Anderen zien de kennis (41-O2) | Nieuwe koppeling beschrijven (C14), Koppeling bekijken (C22) |
| Keuze van de afnemer (41-O3, O4, O5, O6), Zelf bijhouden (41-O7) | Standaard bij het gebruik kiezen (C13) |
| Aansluitingen (41-O8, O9, O10, O11) | Aansluiting vastleggen (C18) |
| Signaal over een standaardversie (41-O12) | Vervalt: staat bij Signaal over een standaardversie afhandelen (Aanbod vastleggen C9) |
| Niveau per koppeling (41-O13) | Ondersteuningsniveau geven (C17) |
| Aansluiting tonen (41-O14), Alleen in gebruik (41-O15) | Koppeling bekijken (C22) |
| Statistieken (42-O1, O2), Wat telt (42-O3), Hosting (42-O4, O5), Vergelijken (42-O8), Zonder versie (42-O9), Niet meer leverbaar (42-O10) | Statistieken over het eigen applicatieoverzicht bekijken (C30) |
| Wie (42-O6), Andere statistieken (42-O7) | Vervallen: staan in de autorisatiematrix en bij Aanbod vinden (C16, C17) |
| Advies met AI (43-O1), Zonder applicatie (43-O3) | Advies over het eigen applicatielandschap vragen (C31) |
| Binnen de eigen inzage (43-O2) | Vervalt: staat bij Advies vragen (Aanbod vinden C19) |
| Uitwisselen met een bronsysteem (44-O1, O2, O3) | Gegevens uitwisselen via een bestand (C33); de uitwisseling via de API vervalt: staat bij API 105 en 107 |
| Diagram (45-O1, O2, O3), Intermediair (45-O4) | Koppelingendiagram bekijken (C23) |
| Beoordelen (46-O1, O2) | Blijft staan: na de eerste oplevering |
