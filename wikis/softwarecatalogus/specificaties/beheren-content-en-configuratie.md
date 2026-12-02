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

Specificaties voor de functionaliteitgroepen *Beheren content en configuratie* (eisen 22–24) en *Beheren content en configuratie wensen* (25–27) van het PvE. Wat de bronnen toevoegen, is voortschrijdend inzicht op deze eisen en staat bij de eis die het uitwerkt; er zijn geen nieuwe eisen. De termen staan in [Begrippen](begrippen.md). De werkvoorraden die op een beginscherm komen, staan bij de eisen die ze vullen: de signalen in [Aanbod 6](aanbod.md#6-door-afnemers-toegevoegde-pakketten-overnemen), de voorgestelde gebruiken in [Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren) en [Gebruik 38](gebruik.md#38-voorgestelde-gebruiken-bevestigen); de rollen en de actieve organisatie in [Toegangsbeveiliging](toegangsbeveiliging.md).

## Proces

High-level swimlane (BPMN) van het inrichten en gebruiken van content en configuratie: wie welke stap uitvoert, en in welke volgorde, met de PvE-eis bij elke taak. De details staan bij de eisen. Bron van de plaat: [beheren-content-en-configuratie-proces.bpmn](platen/beheren-content-en-configuratie-proces.bpmn) (BPMN 2.0, te openen in een BPMN-editor); de SVG wordt daaruit gemaakt met `tools/bpmn_svg.py`. De blokken van een beginscherm worden gevuld door de werkvoorraden van [Aanbod](aanbod.md) en [Gebruik](gebruik.md).

![Swimlane: beheren content en configuratie](platen/beheren-content-en-configuratie-proces.svg)

## Bronnen

Het PvE is de baseline. Geen uitwerkingsdocument gaat over content en configuratie. De autorisatiematrix in het [document Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (concept, §12; voorlopig, [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)) geeft *Beheren configuratie* en *Beheren content* alleen aan de functioneel beheerder. Het [Archi-model Softwarecatalogus](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) is leidend voor begrippen, objecten, gegevens en waardenlijsten; voor dit functiegebied kent het geen objecten, alleen de applicatieservices *Beheren content*, *Beheren configuratie*, *Startpagina doelgroep* en *Zoeken configureren*, de wizards voor applicatie, koppeling en dienst, en het dashboard van de gebruik-beheerder waarop die wizards beginnen. Het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) kent geen begrippen voor content of configuratie. De issues herhalen het PvE, geven voorbeelden of gaan over de realisatie van toen; geen ervan is goedgekeurd. Content en configuratie zijn geen onderdeel van het informatiemodel: de rij *Informatiemodel* van een eis noemt wat het Archi-model erover zegt.

Lezen: de tabel van een eis begint met het PvE-nummer en de PvE-tekst (baseline), daarna de omschrijving en wat het informatiemodel erover zegt. Elk acceptatiecriterium eindigt met de verwijzing naar de bronduiding die het citaat bevat, of met *(afgeleid: …)* en de redenering. Criteria uit een document staan letterlijk tussen aanhalingstekens, met de paragraaf. Een criterium dat uit de PvE-tekst volgt, eindigt met *(PvE <nr>)* als link naar de [bronduiding van het PvE](../bronduidingen/documenten/pve-bijlage-1-2.md). Een criterium zonder verwijzing is een besluit van de redacteur. Conflicten noemen elke bron; een *voorstel* is het oordeel van de AI en blijft een open vraag tot de redacteur beslist.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [22](#22-de-menustructuur-aanpassen) | De menustructuur aanpassen | Beheren configuratie | Eis | bestaand | baseline |
| [23](#23-toelichtende-teksten-en-foutmeldingen) | Toelichtende teksten en foutmeldingen | Beheren configuratie | Eis | bestaand | baseline |
| [24](#24-content-publiceren) | Content publiceren | Beheren content | Eis | bestaand | baseline |
| [25](#25-filteropties-in-overzichten-beheren) | Filteropties in overzichten beheren | Beheren configuratie | Wens | bestaand | baseline |
| [26](#26-beginschermen-per-rol) | Beginschermen per rol | Startpagina doelgroep | Wens | aanvullend | voorgesteld |
| [27](#27-zoeken-instellen) | Zoeken instellen | Zoeken configureren | Wens | bestaand | baseline |

Hoe de issues van deze functionaliteitgroepen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../achtergrond/issues.md); die pagina is geen onderdeel van de specificatie.

## Beheren content en configuratie

### 22 De menustructuur aanpassen

| Kenmerk | Waarde |
|---|---|
| PvE 22 | "Als functioneel beheerder wil ik de menustructuur kunnen aanpassen, zodat ik deze kan inrichten naar de behoeften van de bezoekers van de softwarecatalogus." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder past de menustructuur van de catalogus aan, zodat hij haar inricht naar de behoeften van de bezoekers. Wat een menu-item kan zijn en wat hij ermee kan, zegt geen bron. |
| Informatiemodel | Geen object. Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud) laat de applicatieservice *Beheren configuratie* de eis *Beheren menustructuur* realiseren. |
| Type | Functioneel — beheer (configuratie) |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 22](../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- De functioneel beheerder kan de menustructuur aanpassen, zodat hij haar kan inrichten naar de behoeften van de bezoekers van de catalogus ([PvE 22](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De autorisatiematrix geeft bij "Beheren configuratie" "Ja (alles)" aan de functioneel beheerder, en "Nee" aan de aanbod-beheerder, de gebruik-beheerder, de gebruik-raadpleger, de VNG-raadpleger en de bezoeker ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)). Dit geldt voor 22, 23, 25, 26 en 27.
- De functioneel beheerder past de menustructuur aan zonder tussenkomst van een ontwikkelaar *(afgeleid: configuratie is wat de functioneel beheerder zelf wijzigt, [Begrippen](begrippen.md); PvE 23 zegt het uitdrukkelijk voor teksten)*.

**Conflicten**

Geen.

**Open vragen**

- **Wat de menustructuur is.** PvE 22 zegt niet welke menu's er zijn, wat een menu-item kan zijn en wat de functioneel beheerder ermee kan. *Voorstel ([#30](../bronduidingen/issues/30.md), Ontbrekend):* de functioneel beheerder voegt menu-items toe, wijzigt, verwijdert en ordent ze, ook in een tweede niveau; een menu-item verwijst naar een pagina met content ([24](#24-content-publiceren)), naar een functie van de catalogus (zoals een overzicht) of naar een externe site.
- **Menu en rechten.** Een menu-item naar een functie die de gebruiker met zijn rol en actieve organisatie niet mag gebruiken (bijvoorbeeld het registreren van gebruik voor een bezoeker), zegt hem niets. *Voorstel:* het menu toont alleen de items die de gebruiker mag gebruiken; de functioneel beheerder kan een item ook voor bepaalde gebruikersrollen tonen, zoals bij de beginschermen ([26](#26-beginschermen-per-rol)).

### 23 Toelichtende teksten en foutmeldingen

| Kenmerk | Waarde |
|---|---|
| PvE 23 | "Als functioneel beheerder wil ik toelichtende teksten en foutmeldingen kunnen maken en wijzigen, zodat formulieren en andere functionaliteiten zonder tussenkomst van een ontwikkelaar verduidelijkt of verbeterd kunnen worden." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder maakt en wijzigt toelichtende teksten en foutmeldingen bij formulieren en andere functies, zonder ontwikkelaar. In de nieuwe catalogus zijn de formulieren de wizards voor applicatie, koppeling en dienst, het aanmeldformulier van organisaties en het gebruikersbeheer. Een foutmelding zegt wat er misging en waarom. De uitleg bij GEMMA-concepten komt uit de GEMMA en is geen tekst van de functioneel beheerder. |
| Informatiemodel | Geen object. De wizards in het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud) bepalen de stappen en velden waarbij teksten staan; de eis *Beheren toelichtingen en meldingen* wordt gerealiseerd door *Beheren configuratie*. |
| Type | Functioneel — beheer (configuratie); niet-functioneel — bruikbaarheid |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 23](../bronduidingen/documenten/pve-bijlage-1-2.md); [PvE 102](../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [#29](../bronduidingen/issues/29.md) (twijfel) |

**Acceptatiecriteria**

- De functioneel beheerder kan toelichtende teksten en foutmeldingen maken en wijzigen, zodat formulieren en andere functies zonder tussenkomst van een ontwikkelaar verduidelijkt of verbeterd kunnen worden ([PvE 23](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Alleen de functioneel beheerder doet dit: zie de autorisatiematrix bij [22](#22-de-menustructuur-aanpassen).
- De formulieren zijn in elk geval de wizards voor applicatie, koppeling en dienst, met hun stappen, het aanmeldformulier van organisaties en het gebruikersbeheer *(afgeleid: het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud) beschrijft het registreren als wizards; [Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden) en [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven) hebben eigen formulieren)*. De toelichting per organisatietype in het aanmeldformulier ([Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)) is zo'n tekst.
- Een foutmelding informeert de gebruiker op een juiste manier dat er een fout optreedt en wat de oorzaak is, zodat hij de juiste actie kan inzetten ([PvE 102](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De uitleg bij een referentiecomponent of standaard is geen toelichtende tekst van de catalogus: zij komt uit de GEMMA en verandert mee met een nieuwe release ([Referentiearchitectuur 75](referentiearchitectuur.md#75-uitleg-bij-gemma-concepten)).

**Conflicten**

Geen.

**Open vragen**

- **Welke teksten.** PvE 23 noemt "formulieren en andere functionaliteiten". Een besluitnemer gaf als voorbeelden tooltips bij filters en bij de knop om een pakket toe te voegen, toelichting in het formulier van de aanbieder en foutmeldingen bij verplichte velden ([#29](../bronduidingen/issues/29.md) r4, twijfel). *Voorstel ([#29](../bronduidingen/issues/29.md), Ontbrekend):* elk label, elke toelichting (als tooltip of helptekst) en elke foutmelding van wizards, formulieren, filters en knoppen is door de functioneel beheerder te wijzigen, zonder nieuwe release; hij kan ook een toelichting toevoegen waar er nog geen is.
- **Foutmeldingen maken.** Het PvE zegt "maken en wijzigen"; een foutmelding hoort bij een controle (verplicht veld, formaat). *Voorstel ([#29](../bronduidingen/issues/29.md), Ontbrekend):* de functioneel beheerder bepaalt de tekst van een melding; welke controles er zijn, volgt het informatiemodel (verplichtheid, waardenlijsten) en is geen instelling.
- **Waardenlijsten.** Het Archi-model laat diverse waardenlijsten open ("..."); de redacteur besliste dat de functioneel beheerder de diensttypen in de catalogus beheert ([Aanbod 16](aanbod.md#16-diensten-bij-een-pakket)), en een besluitnemer vond voor hostingopties aanpassen via de back-end genoeg ([#37](../bronduidingen/issues/37.md) r10). Welke lijsten beheert de functioneel beheerder in de catalogus? *Voorstel ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#ontbrekend-en-verbeteringen), Ontbrekend):* per lijst in het Archi-model vastleggen of zij vast is of door de functioneel beheerder wordt beheerd; een lijst uit de GEMMA (zoals het cloud dienstverleningsmodel) volgt de GEMMA.

### 24 Content publiceren

| Kenmerk | Waarde |
|---|---|
| PvE 24 | "Als functioneel beheerder wil ik verschillende soorten content (tekst, video, nieuwsberichten, documenten, etc.) kunnen publiceren, zodat ik gebruikers kan informeren over de softwarecatalogus en hen uitleg kan geven over hoe deze te gebruiken." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder publiceert content (tekst, video, nieuwsberichten, documenten) om gebruikers te informeren over de catalogus en uit te leggen hoe zij die gebruiken. Content is bereikbaar via het menu ([22](#22-de-menustructuur-aanpassen)) en kan op een beginscherm staan ([26](#26-beginschermen-per-rol)). |
| Informatiemodel | Geen object. Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud) laat de applicatieservice *Beheren content* de eis *Beheren content* realiseren. |
| Type | Functioneel — beheer (content) |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 24](../bronduidingen/documenten/pve-bijlage-1-2.md); [PvE 89](../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- De functioneel beheerder kan verschillende soorten content publiceren, in elk geval tekst, video, nieuwsberichten en documenten, om gebruikers te informeren over de catalogus en uit te leggen hoe zij die gebruiken ([PvE 24](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De autorisatiematrix geeft bij "Beheren content" "Ja (alles)" aan de functioneel beheerder, en "Nee" aan alle andere rollen ([document §12](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- Gepubliceerde content voldoet aan de eisen van digitale toegankelijkheid: "De softwarecatalogus voldoet aan de eisen van digitoegankelijk" ([PvE 89](../bronduidingen/documenten/pve-bijlage-1-2.md)).

**Conflicten**

Geen.

**Open vragen**

- **Soorten content en wat publiceren is.** Het PvE noemt tekst, video, nieuwsberichten en documenten, met "etc." *Voorstel ([#28](../bronduidingen/issues/28.md), Ontbrekend):* de functioneel beheerder maakt, wijzigt en verwijdert zonder ontwikkelaar pagina's met opgemaakte tekst, afbeeldingen, ingesloten video en documenten om te downloaden, en nieuwsberichten met een publicatiedatum; content is pas zichtbaar na publiceren en kan weer worden teruggetrokken.
- **Voor wie content is.** Het PvE spreekt van "gebruikers"; of content openbaar is of ook voor bepaalde rollen kan gelden, zegt geen bron. *Voorstel:* content is openbaar, tenzij de functioneel beheerder haar beperkt tot ingelogde gebruikers of bepaalde gebruikersrollen (bijvoorbeeld uitleg voor gebruik-beheerders).
- **Video van een extern platform.** De leverancier koos in het vorige traject voor video die van een extern platform wordt ingesloten ([#28](../bronduidingen/issues/28.md) r2); dat raakt privacy en cookies. *Voorstel ([#28](../bronduidingen/issues/28.md), Ontbrekend):* de specificatie eist alleen dat video kan worden getoond; de keuze van het platform is een keuze voor de bouw.

## Beheren content en configuratie wensen

### 25 Filteropties in overzichten beheren

| Kenmerk | Waarde |
|---|---|
| PvE 25 | "Als functioneel beheerder wil ik filteropties in overzichten kunnen toevoegen, aanpassen, of verwijderen, evenals de volgorde hiervan kunnen bepalen, zodat ik de gebruikerservaring kan verbeteren." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder voegt filteropties in overzichten toe, past ze aan, verwijdert ze en bepaalt hun volgorde. Een filteroptie filtert op een eigenschap of relatie van een object uit het informatiemodel, met de waarden uit de waardenlijst; welke filters een overzicht minstens heeft, bepalen de eisen van dat overzicht. |
| Informatiemodel | De eigenschappen, relaties en waardenlijsten van de objecten in het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); de eis *Beheren filters* wordt gerealiseerd door *Beheren configuratie*. |
| Type | Functioneel — beheer (configuratie) |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 25](../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#27](../bronduidingen/issues/27.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- De functioneel beheerder kan filteropties in overzichten toevoegen, aanpassen en verwijderen, en hun volgorde bepalen ([PvE 25](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Alleen de functioneel beheerder doet dit: zie de autorisatiematrix bij [22](#22-de-menustructuur-aanpassen).
- Een filteroptie filtert op een eigenschap of relatie van een object in het informatiemodel, met de waarden uit de waardenlijst van het model; een filteroptie toevoegen is een bestaande eigenschap als filter tonen, een nieuwe eigenschap hoort bij het model *(afgeleid: het Archi-model is leidend voor gegevens en waardenlijsten; [#27](../bronduidingen/issues/27.md), Inzichten)*.
- De filters die een eis voorschrijft, zijn er minstens: [Aanbod 1](aanbod.md#1-zoeken-en-filteren-op-standaarden) en [12](aanbod.md#12-zoeken-en-filteren-op-diensten), [Gebruik 31](gebruik.md#31-het-eigen-pakketoverzicht-filteren) en [32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik), [Organisatie 68](organisatie.md#68-overzicht-van-aanbieders) en [69](organisatie.md#69-overzicht-van-afnemers), [Referentiearchitectuur 74](referentiearchitectuur.md#74-gemma-concepten-ontsluiten) *(afgeleid: PvE 25 gaat over het beheer van filters, niet over welke filters er minstens zijn; [#27](../bronduidingen/issues/27.md), Inzichten)*.
- Een filter toont geen gegevens die de gebruiker niet mag inzien; zo is het filter *geregistreerd door* alleen voor gebruikers van afnemers en de functioneel beheerder ([Aanbod 9](aanbod.md#9-overzicht-van-door-afnemers-geregistreerde-pakketten-en-aanbieders)) *(afgeleid: de afscherming geldt voor alles wat de catalogus toont, [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik))*.

**Conflicten**

Geen.

**Open vragen**

- **Per overzicht, met label en toelichting.** *Voorstel ([#27](../bronduidingen/issues/27.md), Ontbrekend):* de functioneel beheerder stelt per overzicht (aanbod, pakketoverzicht en gebruik, organisaties, GEMMA-concepten) in welke filters zichtbaar zijn, in welke volgorde en met welk label en welke toelichting ([23](#23-toelichtende-teksten-en-foutmeldingen)).
- **Voorgeschreven filters.** *Voorstel ([#27](../bronduidingen/issues/27.md), Ontbrekend):* een filter dat een eis voorschrijft, kan de functioneel beheerder verplaatsen en een ander label geven, maar niet verwijderen.

### 26 Beginschermen per rol

| Kenmerk | Waarde |
|---|---|
| PvE 26 | "Als functioneel beheerder wil ik default beginschermen van de verschillende rollen kunnen maken, zodat specifiek voor een bepaalde rol de belangrijkste informatie getoond wordt." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder maakt standaard beginschermen voor de gebruikersrollen, zodat elke rol de belangrijkste informatie ziet. Het Archi-model laat de gebruik-beheerder op zijn dashboard de wizards voor applicatie, dienst en koppeling starten; de signalen en voorgestelde gebruiken uit Aanbod en Gebruik komen daar ook. Een beginscherm toont alleen wat de rol en het organisatietype van de actieve organisatie toestaan. |
| Informatiemodel | Geen object. Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud) kent de applicatieservice *Startpagina doelgroep* en de gebeurtenissen *Dashboard Applicatie toevoegen*, *Dashboard Dienst toevoegen* en *Dashboard Koppeling toevoegen* van de gebruik-beheerder. |
| Type | Functioneel — beheer (configuratie); niet-functioneel — bruikbaarheid |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 26](../bronduidingen/documenten/pve-bijlage-1-2.md); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#26](../bronduidingen/issues/26.md) (twijfel) |

**Acceptatiecriteria**

- De functioneel beheerder kan standaard beginschermen voor de verschillende rollen maken, zodat voor een rol de belangrijkste informatie wordt getoond ([PvE 26](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Alleen de functioneel beheerder doet dit: zie de autorisatiematrix bij [22](#22-de-menustructuur-aanpassen).
- De rollen zijn de zes gebruikersrollen van [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten); CISO en inkoper, die een besluitnemer als doelgroep noemde ([#26](../bronduidingen/issues/26.md) r3, twijfel), zijn geen rol *(afgeleid: besluit van de redacteur bij Toegangsbeveiliging 79)*.
- De gebruik-beheerder start vanaf zijn dashboard de wizards om een applicatie, een dienst of een koppeling toe te voegen ([Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#overige-inhoud): *Dashboard Applicatie toevoegen*, *Dashboard Dienst toevoegen*, *Dashboard Koppeling toevoegen*).
- De aanbod-beheerder krijgt het signaal van een pakket dat een afnemer onder zijn organisatie opvoerde "op dashboard of iets dergelijks" ([Aanbod 6](aanbod.md#6-door-afnemers-toegevoegde-pakketten-overnemen), [#8](../bronduidingen/issues/8.md) r14).
- Een beginscherm toont alleen wat de gebruikersrol en het organisatietype van de actieve organisatie toestaan *(afgeleid: inzage en rechten volgen de actieve organisatie, [Toegangsbeveiliging 83 en 84](toegangsbeveiliging.md#84-afscherming-voor-aanbieders))*.

**Conflicten**

Geen.

**Open vragen**

- **Eén dashboard of een beginscherm per rol.** PvE 26 (baseline) vraagt beginschermen per rol. De leverancier meldde een besluit "om altijd te openen op dashboard met een tekstuele instructie over de software catalogus" ([#26](../bronduidingen/issues/26.md) r7); een besluitnemer bevestigde dat niet, maar schreef dat de tekst nog moet komen "voor de verschillende gebruikersgroepen" (r8). Met één dashboard voor iedereen vervalt de wens. *Voorstel ([#26](../bronduidingen/issues/26.md), Conflicten):* één dashboard als vorm, met per gebruikersrol een eigen tekst ([24](#24-content-publiceren)) en eigen blokken die de functioneel beheerder instelt; zo vullen r7, r8 en PvE 26 elkaar aan.
- **Wat een beginscherm toont.** Een besluitnemer gaf een "eerste aanzet": voor de CISO kritieke punten en aflopende contracten, voor inkoop een lijst contracten met een alarm, voor de beheerders van gemeenten en samenwerkingen nieuw opgevoerde pakketten ([#26](../bronduidingen/issues/26.md) r3, twijfel); de leverancier wilde gemeenten en samenwerkingen laten openen op hun gebruik, leveranciers en communities op hun applicaties (r6). *Voorstel ([#26](../bronduidingen/issues/26.md), Ontbrekend):* de functioneel beheerder stelt per gebruikersrol een beginscherm samen uit een tekst en blokken uit een vaste set: de werkvoorraad (signalen, [Aanbod 6](aanbod.md#6-door-afnemers-toegevoegde-pakketten-overnemen); voorgestelde gebruiken, [Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren) en [Gebruik 38](gebruik.md#38-voorgestelde-gebruiken-bevestigen)), nieuw opgevoerde pakketten en aflopende overeenkomsten ([Gebruik 36](gebruik.md#36-contractinformatie)); voor de functioneel beheerder de aanmeldingen ([Organisatie 64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)) en de door afnemers geregistreerde pakketten en aanbieders ([Aanbod 9](aanbod.md#9-overzicht-van-door-afnemers-geregistreerde-pakketten-en-aanbieders)). Een bezoeker zonder account krijgt een algemene startpagina. Heeft een account bij de actieve organisatie meer rollen, dan toont het beginscherm de blokken van al die rollen.
- **Melding van een voorgesteld gebruik** (doorgeschoven uit [Gebruik 38](gebruik.md#38-voorgestelde-gebruiken-bevestigen)). Hoe merkt de gebruik-beheerder een nieuw voorgesteld gebruik op? *Voorstel ([todo](../todo.md), Doorgeschoven uit Gebruik):* de werkvoorraad is een blok op zijn beginscherm, zonder e-mail.

### 27 Zoeken instellen

| Kenmerk | Waarde |
|---|---|
| PvE 27 | "Als functioneel-beheerder wil ik een zoekmachine die zoekt over de door mij aangegeven velden en waarin ik invloed kan uitoefenen op de zoekresultaten door deze te waarderen, zodat ik de zoekervaring kan afstemmen op de behoeften van de gebruikers." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder bepaalt over welke velden de zoekmachine zoekt en waardeert de zoekresultaten, zodat hij de zoekervaring afstemt op de behoeften van de gebruikers. Het zoeken toont alleen wat de zoekende gebruiker mag zien. Filteren na het zoeken is [25](#25-filteropties-in-overzichten-beheren). |
| Informatiemodel | De eigenschappen van de objecten in het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md); het model kent de applicatieservice *Zoeken configureren*. |
| Type | Functioneel — beheer (configuratie) |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 27](../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#25](../bronduidingen/issues/25.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- De functioneel beheerder kan aangeven over welke velden de zoekmachine zoekt ([PvE 27](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De functioneel beheerder kan invloed uitoefenen op de zoekresultaten door ze te waarderen ([PvE 27](../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Alleen de functioneel beheerder doet dit: zie de autorisatiematrix bij [22](#22-de-menustructuur-aanpassen).
- De zoekmachine vindt en toont geen gegevens die de zoekende gebruiker niet mag inzien *(afgeleid: de afscherming geldt voor alles wat de catalogus toont, [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik), [Toegangsbeveiliging 84](toegangsbeveiliging.md#84-afscherming-voor-aanbieders))*.

**Conflicten**

Geen.

**Open vragen**

- **Wat waarderen is.** Het PvE zegt niet of waarderen gaat over velden (een gewicht per veld) of over objecten (een pakket bovenaan zetten). *Voorstel ([#25](../bronduidingen/issues/25.md), Ontbrekend):* een gewicht per doorzocht veld, zodat een treffer in de naam boven een treffer in de beschrijving komt; toetsbaar doordat een gewijzigd gewicht zonder ontwikkelaar de volgorde van de resultaten verandert. Objecten bovenaan zetten niet, omdat het de neutraliteit tegenover aanbieders raakt.
