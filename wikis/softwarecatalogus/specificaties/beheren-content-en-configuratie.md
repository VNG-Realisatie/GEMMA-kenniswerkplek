---
id: beheren-content-en-configuratie
type: specificaties
functiegebied: Beheren content en configuratie
pve:
- '22'
- '23'
- '24'
- '25'
- '26'
- '27'
bijgewerkt: 2026-12-02
---

# Beheren content en configuratie

Specificaties voor de functionaliteitgroepen *Beheren content en configuratie* (eisen 22–24) en *Beheren content en configuratie wensen* (25–27) van het PvE. Wat de bronnen toevoegen, is voortschrijdend inzicht op deze eisen en staat bij de eis die het uitwerkt; er zijn geen nieuwe eisen. De termen staan in [Begrippen](begrippen.md). De werkvoorraden die op het dashboard komen, staan bij de eisen die ze vullen: de signalen in [Aanbod 6](aanbod.md#6-door-afnemers-toegevoegde-pakketten-overnemen), de voorgestelde gebruiken in [Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren) en [Gebruik 38](gebruik.md#38-voorgestelde-gebruiken-bevestigen); de rollen en de actieve organisatie in [Toegangsbeveiliging](toegangsbeveiliging.md).

## Proces

High-level swimlane (BPMN) van het inrichten en gebruiken van content en configuratie: wie welke stap uitvoert, en in welke volgorde, met de PvE-eis bij elke taak. De details staan bij de eisen. Bron van de plaat: [beheren-content-en-configuratie-proces.bpmn](platen/beheren-content-en-configuratie-proces.bpmn) (BPMN 2.0, te openen in een BPMN-editor); de SVG wordt daaruit gemaakt met `tools/bpmn_svg.py`. De blokken van het dashboard worden gevuld door de werkvoorraden van [Aanbod](aanbod.md) en [Gebruik](gebruik.md).

![Swimlane: beheren content en configuratie](platen/beheren-content-en-configuratie-proces.svg)

## Bronnen

Het PvE is de baseline. Geen uitwerkingsdocument gaat over content en configuratie. De autorisatiematrix in het [document Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (concept, §12; voorlopig, [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)) geeft *Beheren configuratie* en *Beheren content* alleen aan de functioneel beheerder. Het [Archi-model Softwarecatalogus](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) is leidend voor begrippen, objecten, gegevens en waardenlijsten; voor dit functiegebied kent het geen objecten, alleen de applicatieservices *Beheren content*, *Beheren configuratie*, *Startpagina doelgroep* en *Zoeken configureren*, de wizards voor applicatie, koppeling en dienst, en het dashboard van de gebruik-beheerder waarop die wizards beginnen. Het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) kent geen begrippen voor content of configuratie. De issues herhalen het PvE, geven voorbeelden of gaan over de realisatie van toen; geen ervan is goedgekeurd. Content en configuratie zijn geen onderdeel van het informatiemodel: de rij *Informatiemodel* van een eis noemt wat het Archi-model erover zegt.

Lezen: de tabel van een eis begint met het PvE-nummer en de PvE-tekst (baseline), daarna de omschrijving en wat het informatiemodel erover zegt. Elk acceptatiecriterium eindigt met de verwijzing naar de bronduiding die het citaat bevat, of met *(afgeleid: …)* en de redenering. Criteria uit een document staan letterlijk tussen aanhalingstekens, met de paragraaf. Een criterium dat uit de PvE-tekst volgt, eindigt met *(PvE <nr>)* als link naar de [bronduiding van het PvE](../bronduidingen/documenten/pve-bijlage-1-2.md). Een criterium zonder verwijzing is een besluit van de redacteur. Conflicten noemen elke bron; een *voorstel* is het oordeel van de AI en blijft een open vraag tot de redacteur beslist.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [22](#22-de-menustructuur-aanpassen) | De menustructuur aanpassen | Beheren configuratie | Eis | aanvullend | voorgesteld |
| [23](#23-toelichtende-teksten-en-foutmeldingen) | Toelichtende teksten en foutmeldingen | Beheren configuratie | Eis | aanvullend | voorgesteld |
| [24](#24-content-publiceren) | Content publiceren | Beheren content | Eis | aanvullend | voorgesteld |
| [25](#25-filteropties-in-overzichten-beheren) | Filteropties in overzichten beheren | Beheren configuratie | Wens | aanvullend | voorgesteld |
| [26](#26-beginschermen-per-rol) | Beginschermen per rol | Startpagina doelgroep | Wens | gewijzigd | voorgesteld |
| [27](#27-zoeken-instellen) | Zoeken instellen | Zoeken configureren | Wens | aanvullend | voorgesteld |

Hoe de issues van deze functionaliteitgroepen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../achtergrond/issues.md); die pagina is geen onderdeel van de specificatie.

## Beheren content en configuratie

### 22 De menustructuur aanpassen

| Kenmerk | Waarde |
|---|---|
| PvE 22 | "Als functioneel beheerder wil ik de menustructuur kunnen aanpassen, zodat ik deze kan inrichten naar de behoeften van de bezoekers van de softwarecatalogus." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder past de menustructuur van de catalogus aan, zonder ontwikkelaar, zodat hij haar inricht naar de behoeften van de bezoekers: hij voegt menu-items toe, wijzigt, verwijdert en ordent ze, in twee niveaus. Een menu-item verwijst naar een contentpagina, een functie van de catalogus of een externe site. Het menu toont alleen wat de gebruiker mag gebruiken. |
| Informatiemodel | Geen object. Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud) laat de applicatieservice *Beheren configuratie* de eis *Beheren menustructuur* realiseren. |
| Type | Functioneel — beheer (configuratie) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 22](../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- De functioneel beheerder kan de menustructuur aanpassen, zodat hij haar kan inrichten naar de behoeften van de bezoekers van de catalogus ([PvE 22](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De autorisatiematrix geeft bij "Beheren configuratie" "Ja (alles)" aan de functioneel beheerder, en "Nee" aan de aanbod-beheerder, de gebruik-beheerder, de gebruik-raadpleger, de VNG-raadpleger en de bezoeker ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)). Dit geldt voor 22, 23, 25, 26 en 27.
- De functioneel beheerder voegt menu-items toe, wijzigt, verwijdert en ordent ze, ook in een tweede niveau, zonder tussenkomst van een ontwikkelaar.
- Een menu-item verwijst naar een contentpagina ([24](#24-content-publiceren)), naar een functie van de catalogus (zoals een overzicht) of naar een externe site (zoals GEMMA Online).
- Het menu toont alleen de items voor functies die de gebruiker met zijn rol en actieve organisatie mag gebruiken; een bezoeker zonder account ziet bijvoorbeeld geen item om gebruik te registreren. Er is geen instelling per rol.

**Conflicten**

Geen.

**Open vragen**

Geen.

### 23 Toelichtende teksten en foutmeldingen

| Kenmerk | Waarde |
|---|---|
| PvE 23 | "Als functioneel beheerder wil ik toelichtende teksten en foutmeldingen kunnen maken en wijzigen, zodat formulieren en andere functionaliteiten zonder tussenkomst van een ontwikkelaar verduidelijkt of verbeterd kunnen worden." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder maakt en wijzigt toelichtende teksten en foutmeldingen bij formulieren en andere functies, zonder ontwikkelaar. In de nieuwe catalogus zijn de formulieren de wizards voor applicatie, koppeling en dienst, het aanmeldformulier van organisaties en het gebruikersbeheer. Alle meldingen staan in de catalogus, zijn onderling consistent en door de functioneel beheerder te wijzigen; een melding zegt wat er misging en waarom, de controles volgen het informatiemodel. Hij beheert ook de waardenlijsten die niet uit de GEMMA komen. De uitleg bij GEMMA-concepten komt uit de GEMMA en is geen tekst van de functioneel beheerder. |
| Informatiemodel | Geen object. De wizards in het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud) bepalen de stappen en velden waarbij teksten staan; de eis *Beheren toelichtingen en meldingen* wordt gerealiseerd door *Beheren configuratie*. De waardenlijsten en hun beginwaarden staan in het model; welke uit de GEMMA komen, legt het model nog vast ([todo](../todo.md)). |
| Type | Functioneel — beheer (configuratie); niet-functioneel — bruikbaarheid |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 23](../bronduidingen/documenten/pve-bijlage-1-2.md); [PvE 102](../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [#29](../bronduidingen/issues/29.md) (twijfel) |

**Acceptatiecriteria**

- De functioneel beheerder kan toelichtende teksten en foutmeldingen maken en wijzigen, zodat formulieren en andere functies zonder tussenkomst van een ontwikkelaar verduidelijkt of verbeterd kunnen worden ([PvE 23](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Alleen de functioneel beheerder doet dit: zie de autorisatiematrix bij [22](#22-de-menustructuur-aanpassen).
- De formulieren zijn in elk geval de wizards voor applicatie, koppeling en dienst, met hun stappen, het aanmeldformulier van organisaties en het gebruikersbeheer *(afgeleid: het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud) beschrijft het registreren als wizards; [Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden) en [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven) hebben eigen formulieren)*. De toelichting per organisatietype in het aanmeldformulier ([Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)) is zo'n tekst.
- Een foutmelding informeert de gebruiker op een juiste manier dat er een fout optreedt en wat de oorzaak is, zodat hij de juiste actie kan inzetten ([PvE 102](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Alle meldingen van de catalogus zijn in het systeem beschikbaar voor de functioneel beheerder, en hij kan elke melding wijzigen.
- De meldingen zijn onderling consistent: dezelfde soort fout krijgt dezelfde formulering, waar die ook optreedt.
- Welke controles er zijn (verplichtheid, formaat, waardenlijsten), volgt het informatiemodel; de functioneel beheerder bepaalt de tekst van een melding, niet de controle.
- De functioneel beheerder beheert in de catalogus elke waardenlijst die niet uit de GEMMA komt, zoals de diensttypen ([Aanbod 16](aanbod.md#16-diensten-bij-een-pakket)); het Archi-model legt de beginwaarden vast ([todo](../todo.md)). Een waardenlijst uit de GEMMA, zoals het cloud dienstverleningsmodel, volgt de GEMMA.
- De uitleg bij een referentiecomponent of standaard is geen toelichtende tekst van de catalogus: zij komt uit de GEMMA en verandert mee met een nieuwe release ([Referentiearchitectuur 75](referentiearchitectuur.md#75-uitleg-bij-gemma-concepten)).

**Conflicten**

Geen.

**Open vragen**

- **Welke teksten.** PvE 23 noemt "formulieren en andere functionaliteiten"; een besluitnemer gaf voorbeelden ([#29](../bronduidingen/issues/29.md) r4, twijfel). Zijn ook labels te wijzigen, of alleen toelichtingen en foutmeldingen? Suggestie: elk label, elke toelichting (als tooltip of helptekst) en elke foutmelding van wizards, formulieren, filters en knoppen, zonder nieuwe release, en een toelichting toevoegen waar er nog geen is. *Vraag aan de product owner* ([todo](../todo.md)).

### 24 Content publiceren

| Kenmerk | Waarde |
|---|---|
| PvE 24 | "Als functioneel beheerder wil ik verschillende soorten content (tekst, video, nieuwsberichten, documenten, etc.) kunnen publiceren, zodat ik gebruikers kan informeren over de softwarecatalogus en hen uitleg kan geven over hoe deze te gebruiken." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder publiceert content (tekst, video, nieuwsberichten, documenten) om gebruikers te informeren over de catalogus en uit te leggen hoe zij die gebruiken. Hij maakt pagina's en nieuwsberichten, publiceert ze en trekt ze weer in. Content is openbaar, tenzij hij haar beperkt tot ingelogde gebruikers of bepaalde rollen. Content is bereikbaar via het menu ([22](#22-de-menustructuur-aanpassen)) en de tekst van het dashboard is content ([26](#26-beginschermen-per-rol)). Video zet geen cookies van derden vóór instemming. |
| Informatiemodel | Geen object. Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud) laat de applicatieservice *Beheren content* de eis *Beheren content* realiseren. |
| Type | Functioneel — beheer (content) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 24](../bronduidingen/documenten/pve-bijlage-1-2.md); [PvE 89](../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- De functioneel beheerder kan verschillende soorten content publiceren, in elk geval tekst, video, nieuwsberichten en documenten, om gebruikers te informeren over de catalogus en uit te leggen hoe zij die gebruiken ([PvE 24](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De autorisatiematrix geeft bij "Beheren content" "Ja (alles)" aan de functioneel beheerder, en "Nee" aan alle andere rollen ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- Gepubliceerde content voldoet aan de eisen van digitale toegankelijkheid: "De softwarecatalogus voldoet aan de eisen van digitoegankelijk" ([PvE 89](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De functioneel beheerder maakt, wijzigt en verwijdert zonder ontwikkelaar pagina's met opgemaakte tekst, afbeeldingen, ingesloten video en documenten om te downloaden, en nieuwsberichten met een publicatiedatum.
- Content is pas zichtbaar na publiceren en kan weer worden teruggetrokken.
- Content is openbaar, tenzij de functioneel beheerder een pagina of bericht beperkt tot ingelogde gebruikers of tot bepaalde gebruikersrollen, bijvoorbeeld uitleg voor gebruik-beheerders.
- Video wordt getoond zonder dat een bezoeker cookies van derden krijgt of wordt gevolgd voordat hij daarmee instemt; welk platform de video levert, is een keuze voor de bouw.

**Conflicten**

Geen.

**Open vragen**

Geen.

## Beheren content en configuratie wensen

### 25 Filteropties in overzichten beheren

| Kenmerk | Waarde |
|---|---|
| PvE 25 | "Als functioneel beheerder wil ik filteropties in overzichten kunnen toevoegen, aanpassen, of verwijderen, evenals de volgorde hiervan kunnen bepalen, zodat ik de gebruikerservaring kan verbeteren." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder voegt filteropties in overzichten toe, past ze aan, verwijdert ze en bepaalt hun volgorde. Een filteroptie filtert op een eigenschap of relatie van een object uit het informatiemodel, met de waarden uit de waardenlijst; welke filters een overzicht minstens heeft, bepalen de eisen van dat overzicht. Hij stelt de filters per overzicht in, met label en toelichting; een voorgeschreven filter kan hij niet verwijderen. |
| Informatiemodel | De eigenschappen, relaties en waardenlijsten van de objecten in het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); de eis *Beheren filters* wordt gerealiseerd door *Beheren configuratie*. |
| Type | Functioneel — beheer (configuratie) |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 25](../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#27](../bronduidingen/issues/27.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- De functioneel beheerder kan filteropties in overzichten toevoegen, aanpassen en verwijderen, en hun volgorde bepalen ([PvE 25](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Alleen de functioneel beheerder doet dit: zie de autorisatiematrix bij [22](#22-de-menustructuur-aanpassen).
- Een filteroptie filtert op een eigenschap of relatie van een object in het informatiemodel, met de waarden uit de waardenlijst van het model; een filteroptie toevoegen is een bestaande eigenschap als filter tonen, een nieuwe eigenschap hoort bij het model *(afgeleid: het Archi-model is leidend voor gegevens en waardenlijsten; [#27](../bronduidingen/issues/27.md), Inzichten)*.
- De filters die een eis voorschrijft, zijn er minstens: [Aanbod 1](aanbod.md#1-zoeken-en-filteren-op-standaarden) en [12](aanbod.md#12-zoeken-en-filteren-op-diensten), [Gebruik 31](gebruik.md#31-het-eigen-pakketoverzicht-filteren) en [32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik), [Organisatie 68](organisatie.md#68-overzicht-van-aanbieders) en [69](organisatie.md#69-overzicht-van-afnemers), [Referentiearchitectuur 74](referentiearchitectuur.md#74-gemma-concepten-ontsluiten) *(afgeleid: PvE 25 gaat over het beheer van filters, niet over welke filters er minstens zijn; [#27](../bronduidingen/issues/27.md), Inzichten)*.
- Een filter toont geen gegevens die de gebruiker niet mag inzien; zo is het filter *geregistreerd door* alleen voor gebruikers van afnemers en de functioneel beheerder ([Aanbod 9](aanbod.md#9-overzicht-van-door-afnemers-geregistreerde-pakketten-en-aanbieders)) *(afgeleid: de afscherming geldt voor alles wat de catalogus toont, [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik))*.

- De functioneel beheerder stelt per overzicht (aanbod, pakketoverzicht en gebruik, organisaties, GEMMA-concepten) in welke filters zichtbaar zijn, in welke volgorde, en met welk label en welke toelichting ([23](#23-toelichtende-teksten-en-foutmeldingen)).
- Een filter dat een eis voorschrijft, kan de functioneel beheerder verplaatsen en een ander label geven, maar niet verwijderen.

**Conflicten**

Geen.

**Open vragen**

Geen.

### 26 Beginschermen per rol

| Kenmerk | Waarde |
|---|---|
| PvE 26 | "Als functioneel beheerder wil ik default beginschermen van de verschillende rollen kunnen maken, zodat specifiek voor een bepaalde rol de belangrijkste informatie getoond wordt." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | Voorlopig is er één dashboard voor iedereen, met een tekst die de functioneel beheerder als content beheert. Het dashboard toont de blokken die horen bij de rollen van het account bij de actieve organisatie, zoals de werkvoorraad, en alleen wat rol en organisatietype toestaan; de gebruik-beheerder start er de wizards voor applicatie, dienst en koppeling. Of de functioneel beheerder beginschermen per rol maakt, zoals PvE 26 vraagt, en welke blokken er zijn, is een vraag aan de product owner. |
| Informatiemodel | Geen object. Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud) kent de applicatieservice *Startpagina doelgroep* en de gebeurtenissen *Dashboard Applicatie toevoegen*, *Dashboard Dienst toevoegen* en *Dashboard Koppeling toevoegen* van de gebruik-beheerder. |
| Type | Functioneel — beheer (configuratie); niet-functioneel — bruikbaarheid |
| Prioriteit | Wens |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 26](../bronduidingen/documenten/pve-bijlage-1-2.md); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#8](../bronduidingen/issues/8.md) (goedgekeurd) |

**Acceptatiecriteria**

*Eén dashboard*

- Voorlopig is er één dashboard voor iedereen; elke gebruiker begint daarop. Beginschermen per rol, zoals PvE 26 vraagt, zijn een vraag aan de product owner ([todo](../todo.md)).
- Het dashboard heeft één tekst voor iedereen, die de functioneel beheerder als content beheert ([24](#24-content-publiceren)); alleen hij wijzigt het dashboard: zie de autorisatiematrix bij [22](#22-de-menustructuur-aanpassen).
- Een bezoeker zonder account ziet het dashboard zonder blokken *(afgeleid: één dashboard voor iedereen; blokken horen bij de rollen van een account)*.

*Blokken*

- Het dashboard toont de blokken die horen bij de rollen van het account bij de actieve organisatie; heeft het account daar meer rollen, dan de blokken van al die rollen, zonder dubbele blokken.
- Een blok toont alleen wat de gebruikersrol en het organisatietype van de actieve organisatie toestaan *(afgeleid: inzage en rechten volgen de actieve organisatie, [Toegangsbeveiliging 83 en 84](toegangsbeveiliging.md#84-afscherming-voor-aanbieders))*.
- De werkvoorraad van de gebruik-beheerder met de voorgestelde gebruiken ([Gebruik 38](gebruik.md#38-voorgestelde-gebruiken-bevestigen)) is een blok op het dashboard; bij een nieuw voorgesteld gebruik gaat er geen e-mail uit.
- Na de migratie toont het blok *Aan te vullen* de beheerder de gemigreerde objecten van zijn organisatie waaraan een verplicht gegeven ontbreekt: zie [Data-migratie 30](data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren).
- De aanbod-beheerder krijgt het signaal van een pakket dat een afnemer onder zijn organisatie opvoerde "op dashboard of iets dergelijks" ([Aanbod 6](aanbod.md#6-door-afnemers-toegevoegde-pakketten-overnemen), [#8](../bronduidingen/issues/8.md) r14).
- De gebruik-beheerder start vanaf het dashboard de wizards om een applicatie, een dienst of een koppeling toe te voegen ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud): *Dashboard Applicatie toevoegen*, *Dashboard Dienst toevoegen*, *Dashboard Koppeling toevoegen*).
- De rollen zijn de zes gebruikersrollen van [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten); CISO en inkoper zijn geen rol *(afgeleid: besluit van de redacteur bij Toegangsbeveiliging 79)*.

**Conflicten**

Geen. Dat er voorlopig één dashboard voor iedereen is, wijkt af van PvE 26 (beginschermen per rol); de redacteur besliste het (2026-12-02) en legt de wens voor aan de product owner.

**Open vragen**

- **Beginschermen per rol en de blokken.** Komen er beginschermen per rol, en welke blokken zijn er? Suggestie: per gebruikersrol een tekst en blokken uit een vaste set, in te stellen door de functioneel beheerder. *Vraag aan de product owner* ([todo](../todo.md)).

### 27 Zoeken instellen

| Kenmerk | Waarde |
|---|---|
| PvE 27 | "Als functioneel-beheerder wil ik een zoekmachine die zoekt over de door mij aangegeven velden en waarin ik invloed kan uitoefenen op de zoekresultaten door deze te waarderen, zodat ik de zoekervaring kan afstemmen op de behoeften van de gebruikers." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder bepaalt over welke velden de zoekmachine zoekt en waardeert de zoekresultaten, zodat hij de zoekervaring afstemt op de behoeften van de gebruikers. Waarderen is een gewicht per veld; een object bovenaan zetten kan niet. Het zoeken toont alleen wat de zoekende gebruiker mag zien. Filteren na het zoeken is [25](#25-filteropties-in-overzichten-beheren). |
| Informatiemodel | De eigenschappen van de objecten in het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); het model kent de applicatieservice *Zoeken configureren*. |
| Type | Functioneel — beheer (configuratie) |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 27](../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#25](../bronduidingen/issues/25.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- De functioneel beheerder kan aangeven over welke velden de zoekmachine zoekt ([PvE 27](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De functioneel beheerder kan invloed uitoefenen op de zoekresultaten door ze te waarderen ([PvE 27](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Alleen de functioneel beheerder doet dit: zie de autorisatiematrix bij [22](#22-de-menustructuur-aanpassen).
- De zoekmachine vindt en toont geen gegevens die de zoekende gebruiker niet mag inzien *(afgeleid: de afscherming geldt voor alles wat de catalogus toont, [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik), [Toegangsbeveiliging 84](toegangsbeveiliging.md#84-afscherming-voor-aanbieders))*.

- Waarderen is een gewicht per doorzocht veld, zodat bijvoorbeeld een treffer in de naam boven een treffer in de beschrijving komt; een gewijzigd gewicht verandert zonder ontwikkelaar de volgorde van de resultaten.
- De functioneel beheerder kan geen object, zoals een pakket of een aanbieder, bovenaan de zoekresultaten zetten; zo blijft de catalogus neutraal tegenover aanbieders.

**Conflicten**

Geen.

**Open vragen**

Geen.
