# Content en configuratie, API (PvE 22–27, 86, 104–107): verantwoording

Overgenomen in de specificatie ([beheren-content-en-configuratie](../../specificaties/eisen/beheren-content-en-configuratie.md), [api](../../specificaties/eisen/api.md)); de criteria en testregels staan alleen daar. Deze pagina zegt waar elk oud criterium bleef, wat is aangevuld, en welke wensen de criteria raken. Van 89 naar 25 criteria in 7 clusters; de oude tekst staat in Git.

De functioneel beheerder richt de catalogus zelf in: content, menu, teksten, waardenlijsten, filters en zoeken, zonder ontwikkelaar. Een ontwikkelaar gebruikt de gegevens via API's, en een organisatie laat haar eigen systemen, zoals een CMDB, de catalogus lezen en bijwerken.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen buiten het pakket waarop een criterium steunt. Het advies geldt voor de hele specificatie, zoals in [Organisatie](organisatie.md#pve-eisen-en-wensen).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 22 | De menustructuur aanpassen | Eis | 1 | |
| 23 | Toelichtende teksten en foutmeldingen | Eis | 2 | |
| 24 | Content publiceren | Eis | 1 | |
| 25 | Filteropties in overzichten beheren | Wens | 3 | Los te trekken: niets steunt erop; de filters die een eis voorschrijft en hun teksten (23) blijven |
| 26 | Beginschermen per rol | Wens | 4; C24 | Los te trekken met reparatie: de werkvoorraad (Organisatie, Toegangsbeveiliging, Aanbod, Gebruik) en wat aan te vullen is (API 106, 107, Data-migratie 30) blijven eis, maar alleen 26 zegt dat zij op het dashboard staan; zij krijgen dan een eigen pagina in het menu |
| 27 | Zoeken instellen | Wens | 3 | Los te trekken: niets steunt erop; zoeken op naam, aanbieder en concept blijft (Aanbod 1, Referentiearchitectuur 74) |
| 86 | API-first volgens de NL API-strategie | Eis | 5 | |
| 104 | Het aanbod lezen via een publieke API | Eis | 6 | |
| 105 | Het gebruik lezen via een besloten API | Eis | 6 | |
| 106 | Aanbod registreren via een besloten API | Eis | 6, 7 | |
| 107 | Gebruik registreren via een besloten API | Eis | 6, 7 | |
| Aanbod 14, 15 | Cloudprovider, hostinglocatie en jurisdictie; Waar een gebruikte applicatie draait | Wens (advies: Eis) | C17, C19 | Verweven: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen); zonder vervalt hier alleen de hosting |
| Aanbod 16 | Diensten bij een applicatie | Wens (advies: Eis) | C17, C21 | Verweven: 104 en 106 (Eis) vragen diensten, zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen) |
| Aanbod 17 | Afgenomen diensten registreren | Wens | C19, C22 | Los te trekken met reparatie: zie [Aanbod vastleggen](aanbod-vastleggen.md#pve-eisen-en-wensen); hier vervalt het gebruik van een dienst |
| Niet-functioneel 90 | Logging van activiteiten | Wens (advies: Eis) | C18 | Verweven: zie [Toegangsbeveiliging](toegangsbeveiliging.md#pve-eisen-en-wensen) |

De overige wensen zijn los te trekken: geen criterium van dit pakket steunt erop. Gebruik 44 (wens) steunt juist op 105 en 107: de uitwisseling met een CMDB via de API staat hier en blijft zonder 44 bestaan.

## Aangevuld uit andere eisen en het GIV-Gemeenten

Een *aanname* staat in geen bron; de redacteur kan haar wijzigen.

| Aanvulling | Bron |
|---|---|
| Een tekstalternatief bij een afbeelding: Pagina maken (C1) | [Niet-functioneel 89](../../specificaties/eisen/niet-functioneel.md#89-digitale-toegankelijkheid), WCAG 1.1.1: zonder dit veld kan VNG geen toegankelijke content maken |
| Een publicatiedatum in de toekomst, en één overzicht van nieuwsberichten: Nieuwsbericht maken (C2) | Aanname: 24-O4 noemt alleen de datum; zonder overzicht vindt niemand een bericht |
| Ook een wijziging is pas na het publiceren te zien: Content publiceren en intrekken (C3) | Aanname, in lijn met 24-O5 |
| Documenten en afbeeldingen op een beperkte pagina zijn ook via hun adres niet te openen: Content beperken (C4) | Aanname: anders is de beperking (24-O6) te omzeilen |
| Items onder een verwijderd menu-item verdwijnen mee: Menu inrichten (C6) | Aanname; de waarschuwing volgt [Meldingen en bevestigen](../../specificaties/eisen/ux-vormgeving.md#meldingen-en-bevestigen) |
| Een item naar een pagina die je niet mag zien, staat niet in het menu: Menu gebruiken (C7) | Volgt uit 22-O5 en 24-O6 |
| Ook de tekst boven een formulier, van een filter en van een knop, en een toelichting waar er nog geen is: Tekst wijzigen (C8) | [Organisatie 63](../../specificaties/eisen/organisatie.md#63-zelf-een-organisatie-aanmelden) (63-O30) voor de stappen; 25-O6 voor filters; PvE 23 zegt *formulieren en andere functionaliteiten*, en *maken en wijzigen*. De knoppen zijn een aanname, naar een voorbeeld in [#29](../../bronduidingen/issues/29.md) |
| Eén tekst per soort fout, met de naam van het veld ingevuld: Foutmelding wijzigen (C9) | Aanname, uitwerking van 23-O6; [Teksten](../../specificaties/eisen/ux-formulier-richtlijnen.md#teksten) vraagt dat een melding het veld noemt |
| Een gekozen waarde is niet te verwijderen, wel te wijzigen: Waardenlijst beheren (C10) | Besluit van de redacteur, 2026-12-16; dat de wijziging ook geldt waar de waarde al gekozen is, is een aanname. Dat Testrapport blijft, staat in het [GIV-Gemeenten](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#waardenlijsten) |
| Naam, aanbieder, soort dienst en concepten doen altijd mee bij het zoeken: Zoeken instellen (C12) | Besluit van de redacteur, 2026-12-16 (Aanbod vinden C1, C5: altijd te vinden op naam en aanbieder, een dienst ook op soort), en 74-O9 voor concepten |
| Het dashboard is de startpagina, en een raadpleger heeft geen blokken: Dashboard openen (C13) | 26-O1 laat elke gebruiker op het dashboard beginnen. Het tweede is een aanname: alle blokken die 26 noemt, zijn werk voor een beheerder |
| Het aantal afnemers staat in de publieke API: Aanbod opvragen (C17) | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) (*Wie ziet welk aanbod*, 79-O23): een bezoeker ziet het, en de tabel geldt ook voor API's. 104-O4 spreekt zichzelf tegen: de API levert wat een bezoeker ziet, maar *geen gegevens van het gebruik*; de tabel gaat voor |
| Ook wat niet meer leverbaar is: C17 | Aanname: op het scherm toont een bezoeker het met één handeling (Aanbod vastleggen C14); wie de API gebruikt, filtert zelf, zoals bij de GEMMA-API |
| Een aanbieder die Inactief is, staat niet in de API: C17 | Zoeken en filteren in het aanbod (Aanbod vinden C1); 104-O4 noemt alleen wat nog niet is beoordeeld |
| Een oud ID verwijst door: C17 | Aanname volgens het voorstel in de todo, waar het punt daarmee vervalt; 65-O9 en Samengevoegde applicatie bekijken (Aanbod vastleggen C23) laten het ID al verwijzen |
| Een toepassing met toegang ziet ook aanbod dat niet publiek is: Toepassing toegang geven (C18) | 79: *Raadplegen aanbod API* is *Ja (alles)* voor elke rol, en 79-O16 |
| Namens een inactieve organisatie geen toegang, en de functioneel beheerder kan het voor elke organisatie: C18 | Aanname, gelijk aan Inloggen bij een inactieve organisatie en Beheerder aanwijzen (Toegangsbeveiliging C19, C24) |
| Mutatiedatum met tijdstip, bij elk object, en ook wat is verwijderd: Wijzigingen ophalen (C20) | Dat elk object haar heeft, staat in de [eisen aan het logisch model](../../specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md); het tijdstip en het verwijderde zijn een aanname: zonder die mist een bronsysteem wijzigingen van dezelfde dag, en blijft verwijderd gebruik er staan |
| Wat de rol gebruik-beheerder bij aanbod mag, en aanbod-beheerder bij gebruik: C21, C22 | Autorisatiematrix, *Registreren aanbod API* en *Registreren gebruik API* |
| Wat de catalogus toch weigert: Antwoord op een levering krijgen (C23) | Aanname. Een object dat niet te herkennen is, kan ook niet worden aangevuld; onbekende software is ook een fout bij Gegevens uitwisselen via een bestand (Gebruik C33). Leegmaken zou publiek aanbod onzichtbaar maken (106-O6) |
| Een waarschuwing staat in het antwoord, en het antwoord geeft het Object ID: C23 | Aanname: een toepassing kan niet bevestigen. Herkennen gaat zoals bij Geïmporteerde gegevens bekijken (Aanbod vinden C14); één gebruik per software staat in het GIV-Gemeenten |
| Wat niet in het blok staat: Onvolledige gegevens aanvullen (C24) | Aanname: een applicatie van een ontbrekende aanbieder mag onvolledig blijven tot hij haar in beheer neemt (Aanbod vastleggen C15) |
| Het bronsysteem leidt ook bij aanbod: Geleverde gegevens op het scherm wijzigen (C25) | Aanname, gelijk aan 107-O5 tot en met O7; 106 zegt er niets over, en zonder waarschuwing verdwijnt een wijziging ongemerkt |
| Alleen de eigen organisatie ziet de naam van de toepassing, en wat er gebeurt als de toegang eindigt: C25 | Aanname |

## Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: R3, R4, R7, R10, R11, R15 tot en met R18, de verplichte gegevens en het beheer van de waardenlijsten | Verwerkt. Content, menu, filters en toepassingen vallen buiten het model (93) |
| [Eisen aan het logisch model](../../specificaties/informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md) | Bij het overnemen gewijzigd in `alle-objecten.yaml`: *Mutatiedatum* heeft een tijdstip (C20), *Bronsysteem* geldt ook voor aanbod (C25), en *Onvolledig* noemt ook aanbod dat via de API binnenkwam (C21) |
| [Autorisatiematrix](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) (79) | Klopt met de criteria. 79-O16 en de open vraag daar volgen het antwoord van de product owner (C18) |
| API 104 | Bij het overnemen gewijzigd: 104-O4 (het aantal afnemers wel, een inactieve aanbieder niet) |
| API 106, 107 en [Gebruik 37](../../specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties), [Aanbod 2](../../specificaties/eisen/aanbod.md#2-software-registreren-en-classificeren), 14, 15 | 37-O5, 2-O6, 14-O4 en 15-O5 dwingen verplichte gegevens ook via de API af; 106 en 107 gaan voor (besluit van de redacteur, 2026-12-13). De vier criteria zijn bij het overnemen vervallen |
| Gebruik 44 (wens) | Dubbel met C20, C22 en C25; het uitwisselen met een bestand staat bij Gebruik C33 |
| Voorstel [Aanbod vinden](aanbod-vinden.md) | De voorgeschreven filters (C11) en altijd vinden op naam en aanbieder (C12) zijn verwerkt |
| Voorstel [Gebruik](gebruik.md) | Geen tegenspraak. De Hostinglocatie is een lijst van de functioneel beheerder (C10), maar Statistieken over het eigen applicatieoverzicht bekijken (Gebruik C30) telt vaste groepen; bij het overnemen daar toegevoegd dat een nieuwe waarde apart telt |
| Voorstel [Referentiearchitectuur](referentiearchitectuur.md) | Dubbel, hier vervallen: 23-O10 (Uitleg bij een concept bekijken, C3, en Alle concepten bekijken, C6) en 104-O8 deels. 74-O21 blijft daar (C28), naast C14 hier. De plaat op de startpagina (C29, wens) komt op het dashboard, voor iedereen; zij is geen blok bij een rol |
| Voorstellen [Organisatie](organisatie.md), [Toegangsbeveiliging](toegangsbeveiliging.md), [Aanbod vastleggen](aanbod-vastleggen.md) | Dubbel, hier vervallen: wat er in de werkvoorraad staat (26-O6, O7, O9), en wie welk aanbod en gebruik ziet |
| Data-migratie 30 | Het blok *Aan te vullen* staat hier (C24); dat een onvolledig object bij de eerste wijziging op het scherm moet worden aangevuld, staat daar |
| UX 88, Niet-functioneel 89, 91, 92, 97 en 102 | Dubbel, hier vervallen: wat een foutmelding zegt (23-O4). 89 verwijst voor content naar 24, dus dat blijft hier (C1) |
| De testdatabase | Aangevuld met de toepassingen CMDB Oost, CMDB West en Productcatalogus Noord. De test *Vervang één tekst bij een veld* staat nu bij Tekst wijzigen (C8) en is daar weg |

## Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Menu aanpassen (22-O1), Items en niveaus (22-O3), Waarnaar (22-O4) | Menu inrichten (C6) |
| Alleen de functioneel beheerder (22-O2, 23-O2, 24-O2, 25-O2, 27-O3) | Naar de inleiding van de criteria; de rechten zelf staan in de autorisatiematrix (79) |
| Alleen wat je mag gebruiken (22-O5) | Menu gebruiken (C7) |
| Teksten maken en wijzigen (23-O1) | Tekst wijzigen (C8), Foutmelding wijzigen (C9) |
| Welke formulieren (23-O3), Eén tekst per gegeven (23-O9) | Tekst wijzigen (C8); de lijst van formulieren vervalt: het geldt voor elk gegeven op elk formulier |
| Wat een foutmelding zegt (23-O4) | Vervalt: staat bij Niet-functioneel 102 en Formulieren en invoer |
| Alle meldingen (23-O5), Consistent (23-O6), Tekst, niet de controle (23-O7) | Foutmelding wijzigen (C9) |
| Waardenlijsten (23-O8) | Waardenlijst beheren (C10) |
| Uitleg uit de GEMMA (23-O10) | Vervalt: staat bij Referentiearchitectuur (C3, C6) |
| Soorten content (24-O1), Pagina's en nieuwsberichten (24-O4) | Pagina maken (C1), Nieuwsbericht maken (C2) |
| Toegankelijk (24-O3) | Pagina maken (C1) |
| Publiceren (24-O5) | Content publiceren en intrekken (C3) |
| Openbaar of beperkt (24-O6) | Content beperken (C4) |
| Video (24-O7) | Video bekijken (C5); de keuze van het platform vervalt: is aan de bouwer |
| Filters beheren (25-O1), Uit het model (25-O3), Voorgeschreven (25-O4, O7), Afscherming (25-O5), Per overzicht (25-O6) | Filters van een overzicht instellen (C11, wens) |
| Eén dashboard (26-O1), Eén tekst (26-O2), Bezoeker (26-O3), Blokken (26-O4, O5) | Dashboard openen (C13, wens) |
| Werkvoorraad (26-O6, O7), Signaal (26-O9) | Dashboard openen (C13, wens); wat erin staat, vervalt: staat bij Aanbod vastleggen (C18, C24) en Organisatie (C8, C17) |
| Aan te vullen (26-O8) | Onvolledige gegevens aanvullen (C24) |
| Vijf rollen (26-O10) | Vervalt: staat bij Toegangsbeveiliging 79 |
| Velden (27-O1), Waarderen (27-O2, O5), Niets bovenaan (27-O6) | Zoeken instellen (C12, wens) |
| Niets vinden wat je niet mag zien (27-O4) | Vervalt: staat bij Aanbod bekijken en Gebruik van andere organisaties bekijken (Toegangsbeveiliging C18, C16) |
| API-first (86-O1), Standaarden (86-O2), Actuele versie (86-O3), Toetsing (86-O9) | API aan de standaarden houden (C15); API-first zelf: Hetzelfde kunnen als op het scherm (C16) |
| Datalaag en serviceslaag (86-O4), Het scherm via de API's (86-O5), Rechten en afscherming (86-O10) | Hetzelfde kunnen als op het scherm (C16) |
| Elke API (86-O6) | Naar de inleiding van cluster 5 |
| Gedocumenteerd (86-O7), Openbare beschrijving (86-O8) | API-beschrijving raadplegen (C14) |
| Aanbod lezen (104-O1, O2), Zonder account (104-O3), Niet meer dan een bezoeker (104-O4), Grens (104-O5), Personen (104-O6), Alleen lezen (104-O7), Concepten (104-O8) | Aanbod opvragen (C17) |
| Gebruik lezen (105-O1, O3), Wat de organisatie ziet (105-O5) | Gebruik opvragen (C19) |
| Prioriteit (105-O2, 106-O2, 107-O2) | Naar de tabel *PvE-eisen en wensen* |
| Geldige autorisatie (105-O4), Eigen autorisatie (105-O6), Wat zij mag registreren (106-O7, 107-O4) | Toepassing toegang geven (C18); dat een externe toepassing de API echt gebruikt, blijkt uit de testregels |
| Mutatiedatum (105-O7), Over en weer (107-O8) | Wijzigingen ophalen (C20) |
| Aanbod registreren (106-O1, O3) | Aanbod leveren (C21) |
| Controles (106-O4, 107-O9) | Antwoord op een levering krijgen (C23) |
| Onvolledig aanbod (106-O5) | Antwoord op een levering krijgen (C23), Onvolledige gegevens aanvullen (C24) |
| Pas gedeeld na aanvullen (106-O6) | Aanbod leveren (C21); gemigreerd aanbod vervalt: staat bij Aanbod bekijken (Toegangsbeveiliging C18) |
| Gebruik registreren (107-O1, O3) | Gebruik leveren (C22) |
| Naam van het bronsysteem (107-O5), Alleen wat is geleverd (107-O6), Waarschuwing (107-O7) | Geleverde gegevens op het scherm wijzigen (C25) |
| Onvolledig gebruik (107-O10) | Antwoord op een levering krijgen (C23) |
| Gedeeld met markering (107-O11) | Gebruik leveren (C22) |
| Aan te vullen (107-O12) | Onvolledige gegevens aanvullen (C24) |
