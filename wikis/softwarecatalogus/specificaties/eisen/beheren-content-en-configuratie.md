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
bijgewerkt: 2026-12-17
---

# Beheren content en configuratie

Specificaties voor de functionaliteitgroepen *Beheren content en configuratie* (eisen 22–24) en *Beheren content en configuratie wensen* (25–27) van het PvE. Uitleg: [Leeswijzer](../leeswijzer.md).

De werkvoorraden op het dashboard staan bij de eisen die ze vullen: de signalen in [Aanbod 6](aanbod.md#6-registraties-van-derden-in-beheer-nemen), de voorgestelde gebruiken in [Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren) en [Gebruik 38](gebruik.md#38-voorgestelde-gebruiken-bevestigen). De rollen en de actieve organisatie staan in [Toegangsbeveiliging](toegangsbeveiliging.md).

## Proces

Swimlane van het inrichten en gebruiken van content en configuratie, met per taak de PvE-eis. Bron van de plaat: [beheren-content-en-configuratie-proces.bpmn](../processen/beheren-content-en-configuratie-proces.bpmn). De blokken van het dashboard worden gevuld door de werkvoorraden van [Aanbod](aanbod.md) en [Gebruik](gebruik.md).

![Swimlane: beheren content en configuratie](../processen/beheren-content-en-configuratie-proces.svg)

## Bronnen

Wat elke bron hier levert (zie de [Leeswijzer](../leeswijzer.md#bronnen)):

- [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md): de autorisatiematrix (§12, voorlopig; [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten)) geeft *Beheren configuratie* en *Beheren content* alleen aan de functioneel beheerder.
- [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md): alleen de applicatieservices *Beheren content*, *Beheren configuratie*, *Startpagina doelgroep* en *Zoeken configureren* en het dashboard van de gebruik-beheerder.
- [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md): kent geen begrippen voor content of configuratie. Dit functiegebied valt buiten het GIV-Gemeenten; de rij *Informatiemodel* van een eis noemt wat het Archi-model erover zegt.
- Geen uitwerkingsdocument gaat over dit functiegebied. De issues herhalen het PvE, geven voorbeelden of gaan over de realisatie van toen; geen ervan is goedgekeurd.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [22](#22-de-menustructuur-aanpassen) | De menustructuur aanpassen | Beheren configuratie | Eis | aanvullend | voorgesteld |
| [23](#23-toelichtende-teksten-en-foutmeldingen) | Toelichtende teksten en foutmeldingen | Beheren configuratie | Eis | aanvullend | voorgesteld |
| [24](#24-content-publiceren) | Content publiceren | Beheren content | Eis | aanvullend | voorgesteld |
| [25](#25-filteropties-in-overzichten-beheren) | Filteropties in overzichten beheren | Beheren configuratie | Wens | aanvullend | voorgesteld |
| [26](#26-beginschermen-per-rol) | Beginschermen per rol | Startpagina doelgroep | Wens | gewijzigd | voorgesteld |
| [27](#27-zoeken-instellen) | Zoeken instellen | Zoeken configureren | Wens | aanvullend | voorgesteld |

Hoe de issues van deze functionaliteitgroepen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../../docs/issues.md); die pagina is geen onderdeel van de specificatie.

## Beheren content en configuratie

### 22 De menustructuur aanpassen

| Kenmerk | Waarde |
|---|---|
| PvE 22 | "Als functioneel beheerder wil ik de menustructuur kunnen aanpassen, zodat ik deze kan inrichten naar de behoeften van de bezoekers van de softwarecatalogus." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder past de menustructuur van de catalogus aan, zonder ontwikkelaar, zodat hij haar inricht naar de behoeften van de bezoekers: hij voegt menu-items toe, wijzigt, verwijdert en ordent ze, in twee niveaus. Een menu-item verwijst naar een contentpagina, een functie van de catalogus of een externe site. Het menu toont alleen wat de gebruiker mag gebruiken. |
| Informatiemodel | Geen object: buiten het GIV-Gemeenten. Het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#overige-inhoud) laat de applicatieservice *Beheren configuratie* de eis *Beheren menustructuur* realiseren. |
| Type | Functioneel — beheer (configuratie) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 22](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- [C6 Menu inrichten](#c6-menu-inrichten)
- [C7 Menu gebruiken](#c7-menu-gebruiken)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 23 Toelichtende teksten en foutmeldingen

| Kenmerk | Waarde |
|---|---|
| PvE 23 | "Als functioneel beheerder wil ik toelichtende teksten en foutmeldingen kunnen maken en wijzigen, zodat formulieren en andere functionaliteiten zonder tussenkomst van een ontwikkelaar verduidelijkt of verbeterd kunnen worden." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder maakt en wijzigt toelichtende teksten en foutmeldingen bij formulieren en andere functies, zonder ontwikkelaar. De formulieren zijn die voor het registreren van aanbod en gebruik (applicaties, koppelingen en diensten), het aanmeldformulier van organisaties en het gebruikersbeheer. Alle meldingen staan in de catalogus, zijn onderling consistent en door de functioneel beheerder te wijzigen; een melding zegt wat er misging en waarom, de controles volgen het informatiemodel. Hij beheert ook de waardenlijsten die niet uit de GEMMA komen. De uitleg bij GEMMA-concepten komt uit de GEMMA en is geen tekst van de functioneel beheerder. |
| Informatiemodel | Geen object: buiten het GIV-Gemeenten. De eis *Beheren toelichtingen en meldingen* wordt gerealiseerd door *Beheren configuratie*. De waardenlijsten, hun beginwaarden en hun beheer staan in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#waardenlijsten). |
| Type | Functioneel — beheer (configuratie); niet-functioneel — bruikbaarheid |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 23](../../bronduidingen/documenten/pve-bijlage-1-2.md); [PvE 102](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [#29](../../bronduidingen/issues/29.md) (twijfel) |

**Acceptatiecriteria**

- [C8 Tekst wijzigen](#c8-tekst-wijzigen)
- [C9 Foutmelding wijzigen](#c9-foutmelding-wijzigen)
- [C10 Waardenlijst beheren](#c10-waardenlijst-beheren)
- [C14 Delen per soort instellen](#c14-delen-per-soort-instellen)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 24 Content publiceren

| Kenmerk | Waarde |
|---|---|
| PvE 24 | "Als functioneel beheerder wil ik verschillende soorten content (tekst, video, nieuwsberichten, documenten, etc.) kunnen publiceren, zodat ik gebruikers kan informeren over de softwarecatalogus en hen uitleg kan geven over hoe deze te gebruiken." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder publiceert content (tekst, video, nieuwsberichten, documenten) om gebruikers te informeren over de catalogus en uit te leggen hoe zij die gebruiken. Hij maakt pagina's en nieuwsberichten, publiceert ze en trekt ze weer in. Content is openbaar, tenzij hij haar beperkt tot ingelogde gebruikers of bepaalde rollen. Content is bereikbaar via het menu ([22](#22-de-menustructuur-aanpassen)) en de tekst van het dashboard is content ([26](#26-beginschermen-per-rol)). Video zet geen cookies van derden vóór instemming. |
| Informatiemodel | Geen object: buiten het GIV-Gemeenten. Het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#overige-inhoud) laat de applicatieservice *Beheren content* de eis *Beheren content* realiseren. |
| Type | Functioneel — beheer (content) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 24](../../bronduidingen/documenten/pve-bijlage-1-2.md); [PvE 89](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12 |

**Acceptatiecriteria**

- [C1 Pagina maken](#c1-pagina-maken)
- [C2 Nieuwsbericht maken](#c2-nieuwsbericht-maken)
- [C3 Content publiceren en intrekken](#c3-content-publiceren-en-intrekken)
- [C4 Content beperken](#c4-content-beperken)
- [C5 Video bekijken](#c5-video-bekijken)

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
| Informatiemodel | De attributen, relaties en waardenlijsten van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md); de eis *Beheren filters* wordt gerealiseerd door *Beheren configuratie*. |
| Type | Functioneel — beheer (configuratie) |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 25](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#27](../../bronduidingen/issues/27.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- [C11 Filters van een overzicht instellen (wens)](#c11-filters-van-een-overzicht-instellen-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

### 26 Beginschermen per rol

| Kenmerk | Waarde |
|---|---|
| PvE 26 | "Als functioneel beheerder wil ik default beginschermen van de verschillende rollen kunnen maken, zodat specifiek voor een bepaalde rol de belangrijkste informatie getoond wordt." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | Voorlopig is er één dashboard voor iedereen, met een tekst die de functioneel beheerder als content beheert. Het dashboard toont de blokken die horen bij de rollen van het account bij de actieve organisatie, zoals de werkvoorraad, en alleen wat rol en soort organisatie toestaan. Aanbieders en afnemers krijgen elk eigen widgets; welke, is een vraag aan de product owner. Of de functioneel beheerder beginschermen zelf samenstelt, zoals PvE 26 vraagt, is niet besloten. |
| Informatiemodel | Geen object: buiten het GIV-Gemeenten. Het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#overige-inhoud) kent de applicatieservice *Startpagina doelgroep* en de gebeurtenissen *Dashboard Applicatie toevoegen*, *Dashboard Dienst toevoegen* en *Dashboard Koppeling toevoegen* van de gebruik-beheerder. |
| Type | Functioneel — beheer (configuratie); niet-functioneel — bruikbaarheid |
| Prioriteit | Wens |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 26](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#8](../../bronduidingen/issues/8.md) (goedgekeurd) |

**Acceptatiecriteria**

- [C13 Dashboard openen (wens)](#c13-dashboard-openen-wens)
- [C24 Onvolledige gegevens aanvullen](api.md#c24-onvolledige-gegevens-aanvullen)

**Conflicten**

Geen. Dat er voorlopig één dashboard voor iedereen is, wijkt af van PvE 26 (beginschermen per rol); de redacteur besliste het (2026-12-02) en legt de wens voor aan de product owner.

**Open vragen**

- **Beginschermen per rol en de blokken.** Aanbieders en afnemers krijgen een dashboard met widgets die passen bij hun taken (besluit van de product owner, 2026-12-17). Welke widgets dat zijn, en of raadplegers ze ook krijgen, is een *vraag aan de product owner* ([todo](../../todo.md)).

### 27 Zoeken instellen

| Kenmerk | Waarde |
|---|---|
| PvE 27 | "Als functioneel-beheerder wil ik een zoekmachine die zoekt over de door mij aangegeven velden en waarin ik invloed kan uitoefenen op de zoekresultaten door deze te waarderen, zodat ik de zoekervaring kan afstemmen op de behoeften van de gebruikers." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder bepaalt over welke velden de zoekmachine zoekt en waardeert de zoekresultaten, zodat hij de zoekervaring afstemt op de behoeften van de gebruikers. Waarderen is een gewicht per veld; een object bovenaan zetten kan niet. Het zoeken toont alleen wat de zoekende gebruiker mag zien. Filteren na het zoeken is [25](#25-filteropties-in-overzichten-beheren). |
| Informatiemodel | De attributen van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md); het Archi-model kent de applicatieservice *Zoeken configureren*. |
| Type | Functioneel — beheer (configuratie) |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 27](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §12; [#25](../../bronduidingen/issues/25.md) (niet-goedgekeurd) |

**Acceptatiecriteria**

- [C12 Zoeken instellen (wens)](#c12-zoeken-instellen-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

## Acceptatiecriteria

De eisen hierboven noemen elk hun criteria; hoe je een criterium leest, staat in de [Leeswijzer](../leeswijzer.md#criteria-in-clusters). De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../testdatabase/testdatabase.md) en de labels uit [UX-teksten](ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

Wat in cluster 1, 2 en 3 staat, doet alleen een functioneel beheerder, zonder ontwikkelaar en zonder nieuwe oplevering. *Content* is een pagina of nieuwsbericht van VNG. Een *toepassing* is een systeem buiten de catalogus dat een API gebruikt, zoals een CMDB of de productcatalogus van een aanbieder; een *levering* is wat zij via een API registreert. Een testregel met een API voert de tester uit met een API-programma, volgens de beschrijving van de API.

### 1. Content en menu (functioneel beheerder en iedereen; PvE 22, 24)

Dekt: [Content publiceren (24)](#24-content-publiceren), [De menustructuur aanpassen (22)](#22-de-menustructuur-aanpassen).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C1 Pagina maken

De functioneel beheerder maakt en wijzigt een pagina om gebruikers over de catalogus te informeren en uit te leggen hoe zij haar gebruiken:

- met opgemaakte tekst, afbeeldingen, ingesloten video en documenten om te downloaden;
- bij een afbeelding vult hij een tekstalternatief in, of kiest hij dat zij alleen versiering is;
- wat de catalogus van de pagina maakt, voldoet aan de eisen van Digitoegankelijk *(automatisch)*.

<dl><dd><small><em>Test</em>

- Fatima: maak de pagina Uitleg voor gemeenten, met een kop, een lijst, een document om te downloaden en een afbeelding zonder tekstalternatief, en sla op → Een foutmelding bij de afbeelding.
- Fatima: vul het tekstalternatief in en sla op → De pagina is opgeslagen, nog niet gepubliceerd.
- Pieter: zoek een manier om een pagina te maken → Die is er niet.
- Testrapport: een gepubliceerde pagina met elke soort content in de toegankelijkheidscheckers.

</small>
</dd></dl>

#### C2 Nieuwsbericht maken

De functioneel beheerder maakt een nieuwsbericht zoals een pagina, met een publicatiedatum:

- ligt die datum in de toekomst, dan is het bericht vanaf die dag te zien;
- de nieuwsberichten staan samen in één overzicht, met het nieuwste bovenaan.

<dl><dd><small><em>Test</em>

- Fatima: maak het nieuwsbericht Nieuwe uitleg, met morgen als publicatiedatum, en publiceer het → Je ziet dat het vanaf morgen te zien is.
- Bezoeker: open het overzicht van nieuwsberichten → Nieuwe uitleg staat er niet.
- Fatima: wijzig de publicatiedatum in vandaag en publiceer → Opgeslagen.
- Bezoeker: open het overzicht opnieuw → Nieuwe uitleg staat bovenaan.

</small>
</dd></dl>

#### C3 Content publiceren en intrekken

De functioneel beheerder bepaalt wanneer content te zien is:

- pas na het publiceren ziet een ander haar;
- wijzigt hij gepubliceerde content, dan zien anderen de wijziging ook pas na het publiceren;
- hij trekt haar weer in, of verwijdert haar.

<dl><dd><small><em>Test</em>

- Bezoeker: open het adres van Uitleg voor gemeenten → De pagina is niet te vinden.
- Fatima: publiceer Uitleg voor gemeenten → Gepubliceerd.
- Bezoeker: open het adres opnieuw → De pagina, met de lijst, de afbeelding en het document.
- Fatima: wijzig de kop en sla op zonder te publiceren → Opgeslagen.
- Bezoeker: ververs de pagina → De oude kop.
- Fatima: trek Nieuwe uitleg in → Ingetrokken.
- Bezoeker: open het overzicht van nieuwsberichten → Nieuwe uitleg staat er niet meer.

</small>
</dd></dl>

#### C4 Content beperken

Content is openbaar, tenzij de functioneel beheerder haar beperkt tot ingelogde gebruikers of tot een of meer gebruikersrollen, bijvoorbeeld uitleg voor gebruik-beheerders. Een ander vindt haar dan nergens, en opent ook de documenten en afbeeldingen erop niet via hun adres.

<dl><dd><small><em>Test</em>

- Fatima: beperk Uitleg voor gemeenten tot de rol Gebruik-beheerder en publiceer → Gepubliceerd.
- Pieter: open de pagina en kopieer het adres van het document → Je ziet de pagina met de nieuwe kop.
- Ria: open het adres van de pagina → Zij is niet te openen.
- Bezoeker: open het adres van het document → Het is niet te openen.

</small>
</dd></dl>

#### C5 Video bekijken

Een gebruiker bekijkt een video in de catalogus. Zolang hij niet instemt, plaatst geen andere partij cookies en volgt geen andere partij hem; de rest van de pagina ziet hij ook zonder in te stemmen.

<dl><dd><small><em>Test</em>

- Fatima: voeg aan Nieuwe uitleg een video toe en publiceer het bericht → Gepubliceerd.
- Bezoeker: open het bericht in een nieuw venster, zonder ergens mee in te stemmen, en bekijk de cookies in je browser → Geen cookies van een andere site; de tekst is te lezen.
- Testrapport: zonder instemming gaat er geen verzoek naar een partij die de bezoeker volgt.

</small>
</dd></dl>

#### C6 Menu inrichten

De functioneel beheerder richt het menu in naar de behoeften van de bezoekers:

- hij voegt menu-items toe, wijzigt, verwijdert en ordent ze, in hoogstens twee niveaus;
- een menu-item verwijst naar een pagina, een functie van de catalogus, zoals een overzicht, of een externe site;
- verwijdert hij een menu-item met items eronder, dan zegt een waarschuwing dat die mee verdwijnen; waar een item naar verwijst, blijft bestaan.

<dl><dd><small><em>Test</em>

- Fatima: voeg het menu-item GEMMA Online toe, met `https://www.gemmaonline.nl`, en daaronder Uitleg, met de pagina Uitleg voor gemeenten → Beide staan in het menu, Uitleg op het tweede niveau.
- Fatima: voeg onder Uitleg nog een item toe → Dat kan niet.
- Fatima: voeg het menu-item Applicatie toevoegen toe, met de functie om een applicatie aan het applicatieoverzicht toe te voegen, en zet het vooraan → Het staat vooraan.
- Fatima: verwijder GEMMA Online → Een waarschuwing dat Uitleg ook verdwijnt; annuleer.
- Vera: zoek een manier om het menu te wijzigen → Die is er niet.

</small>
</dd></dl>

#### C7 Menu gebruiken

Een gebruiker ziet in het menu alleen wat hij met zijn rollen bij de actieve organisatie mag gebruiken, en een bezoeker alleen wat openbaar is:

- dat volgt vanzelf uit de rechten; de functioneel beheerder stelt het niet per rol in;
- een menu-item naar een pagina die niet gepubliceerd is of die hij niet mag zien, staat er ook niet.

<dl><dd><small><em>Test</em>

- Pieter: open het menu → Applicatie toevoegen, en onder GEMMA Online Uitleg.
- Ria: open het menu → GEMMA Online, zonder Uitleg; geen Applicatie toevoegen.
- Bezoeker: open het menu → Hetzelfde als Ria.
- Fatima: trek Uitleg voor gemeenten in → Ingetrokken.
- Pieter: open het menu → Uitleg staat er niet meer.

</small>
</dd></dl>

### 2. Teksten en waardenlijsten (functioneel beheerder; PvE 23)

Dekt: [Toelichtende teksten en foutmeldingen (23)](#23-toelichtende-teksten-en-foutmeldingen).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C8 Tekst wijzigen

De functioneel beheerder maakt en wijzigt de teksten die formulieren en andere functies verduidelijken:

- bij elk gegeven het label, de toelichting en de aanvullende uitleg; die gelden overal waar het gegeven staat, op elk formulier en elke pagina;
- de tekst boven een formulier, zoals de stappen bij het aanmelden van een organisatie, en de toelichting per soort organisatie daar;
- de tekst van een filter en van een knop;
- waar nog geen toelichting staat, voegt hij er een toe.

De catalogus begint met de teksten uit [UX-teksten](ux-teksten.md).

<dl><dd><small><em>Test</em>

- Fatima: wijzig het label *Productnaam* in Naam van de software, en vul er een andere toelichting bij in → Opgeslagen.
- Sanne: open Zaaksysteem om te wijzigen → Naam van de software, met de nieuwe toelichting.
- Pieter: open het formulier om een ontbrekende applicatie te registreren → Hetzelfde label en dezelfde toelichting.
- Fatima: zet de oude teksten terug, en wijzig de stappen boven het aanmeldformulier → Opgeslagen.
- Bezoeker: open het aanmeldformulier → De nieuwe stappen.

</small>
</dd></dl>

#### C9 Foutmelding wijzigen

De functioneel beheerder vindt alle meldingen van de catalogus bij elkaar, en wijzigt elke tekst:

- dezelfde soort fout heeft één tekst, waarin de catalogus de naam van het veld invult; een wijziging geldt overal waar die fout optreedt;
- welke controles er zijn, volgt uit het GIV-Gemeenten; die wijzigt hij niet.

<dl><dd><small><em>Test</em>

- Fatima: zoek de melding bij een leeg verplicht tekstveld en wijzig haar → Opgeslagen; de naam van het veld wordt in de tekst ingevuld.
- Sanne: maak bij Zaaksysteem *Omschrijving* leeg en sla op → De nieuwe melding, met Omschrijving erin.
- Joost: maak bij Implementatie Zuid *Dienstnaam* leeg en sla op → Dezelfde melding, met Dienstnaam erin.
- Fatima: zoek een manier om *Omschrijving* niet verplicht te maken → Die is er niet.

</small>
</dd></dl>

#### C10 Waardenlijst beheren

De functioneel beheerder beheert de waardenlijsten die het GIV-Gemeenten aan hem geeft, zoals de diensttypen en de documenttypen, uitgaande van de beginwaarden daar:

- hij voegt een waarde toe met haar uitleg, en wijzigt haar naam of uitleg, ook als zij al gekozen is; de wijziging geldt dan ook waar zij gekozen is;
- hij verwijdert alleen een waarde die nergens gekozen is;
- de waarde Testrapport verwijdert hij niet;
- een vaste waardenlijst, zoals de gebruiksstatus, en een waardenlijst uit de GEMMA, zoals de hostingopties, wijzigt hij niet.

<dl><dd><small><em>Test</em>

- Fatima: voeg bij de documenttypen Exitplan toe, met een uitleg → Opgeslagen.
- Wim: kies Gemeente West en voeg bij het gebruik van Burgerloket een document toe, met *Soort document* Exitplan → Opgeslagen.
- Fatima: verwijder Exitplan → Dat kan niet: het is gekozen.
- Fatima: wijzig de naam Exitplan in Exitstrategie → Opgeslagen.
- Wim: open het gebruik van Burgerloket → Het document heeft nu Exitstrategie.
- Fatima: verwijder Testrapport, en wijzig de waarden van *Status van het gebruik* → Beide kunnen niet.

</small>
</dd></dl>

#### C14 Delen per soort instellen

De functioneel beheerder stelt per soort document en per soort overeenkomst in wat geldt als een gemeente of samenwerking er een bij haar gebruik vastlegt:

- of delen mag, en met wie: gemeenten, samenwerkingen, VNG; aanbieders zijn niet te kiezen;
- de standaardkeuze, gedeeld of niet; in de beginstand mag elke soort met alle drie gedeeld worden, en is de standaardkeuze Nee;
- een advies over het delen, dat bij de keuze op het formulier staat;
- de gebruik-beheerder mag van de standaardkeuze afwijken, niet van wat delen mag;
- mag delen niet meer, of niet meer met een van de drie, dan geldt dat meteen ook voor wat al gedeeld is; een andere standaardkeuze of een ander advies verandert niets aan wat al vastligt.

<dl><dd><small><em>Test</em>

- Fatima: stel bij de soort document Overig de standaardkeuze Ja in, met het advies Deel geen persoonsgegevens → Opgeslagen.
- Pieter: voeg bij het gebruik van Zaaksysteem een document toe met *Soort document* Overig → Bij *Delen met andere afnemers?* staat Ja, met het advies; je kunt Nee kiezen.
- Fatima: stel bij DPIA in dat delen niet mag → Opgeslagen.
- Pieter: voeg een document toe met *Soort document* DPIA → Je kunt het niet delen, met de uitleg waarom.
- Testrapport: een gedeeld document is na het verbod niet meer zichtbaar voor een andere gemeente.

</small>
</dd></dl>

### 3. Filters en zoeken instellen (functioneel beheerder; PvE 25 (wens), 27 (wens))

Dekt: [Filteropties in overzichten beheren (25, wens)](#25-filteropties-in-overzichten-beheren), [Zoeken instellen (27, wens)](#27-zoeken-instellen).

Bronnen: [#27](../../bronduidingen/issues/27.md).

#### C11 Filters van een overzicht instellen (wens)

De functioneel beheerder stelt per overzicht (aanbod, applicatieoverzicht en gebruik, organisaties, GEMMA-concepten) in welke filters er staan, in welke volgorde, en met welk label en welke toelichting:

- een filter gaat over een gegeven of relatie uit het GIV-Gemeenten, met de waarden daarvan; een nieuw gegeven maakt hij niet;
- een filter dat een eis voorschrijft, verplaatst hij en geeft hij een ander label, maar verwijdert hij niet;
- een gebruiker die een gegeven niet mag zien, heeft het filter daarop ook niet, en een filter toont geen waarden die hij niet mag zien.

Voorgeschreven zijn de filters in Aanbod vinden (C1 tot en met C5), Aanbod vastleggen (C14), Gebruik (C24, C25), Organisatie (C19, C20) en Referentiearchitectuur (C1).

<dl><dd><small><em>Test</em>

- Fatima: voeg aan het overzicht van software een filter toe op de ondersteuning van de versies, en zet het bovenaan → Opgeslagen.
- Bezoeker: kies in dat filter Einde ondersteuning → Zaaksysteem, dat versie 1.0 heeft; niet Belastingsysteem.
- Fatima: verwijder het filter op standaarden → Dat kan niet; een ander label geven kan wel.
- Bezoeker: zoek in het overzicht van software een filter op *Geregistreerd door* → Dat is er niet.
- Ria: open hetzelfde overzicht → Het filter op *Geregistreerd door* is er.
- Fatima: verwijder het filter op de ondersteuning van de versies → Het is weg.

</small>
</dd></dl>

#### C12 Zoeken instellen (wens)

De functioneel beheerder bepaalt hoe de catalogus zoekt:

- over welke velden, behalve dat de naam, de aanbieder, de soort dienst en de concepten uit de GEMMA altijd meedoen;
- met welk gewicht per veld, zodat bijvoorbeeld een treffer in de naam boven een treffer in de omschrijving komt;
- niet welk object bovenaan staat: de catalogus is neutraal tegenover aanbieders.

Een wijziging geldt direct.

<dl><dd><small><em>Test</em>

- Joost: wijzig de *Omschrijving* van Belastingsysteem in Wisselt gegevens uit met Zaaksysteem → Opgeslagen.
- Fatima: geef de productnaam een hoger gewicht dan de omschrijving → Opgeslagen.
- Bezoeker: zoek Zaaksysteem → Zaaksysteem boven Belastingsysteem.
- Fatima: geef de omschrijving een hoger gewicht dan de productnaam → Opgeslagen.
- Bezoeker: zoek Zaaksysteem → Belastingsysteem boven Zaaksysteem.
- Fatima: haal de omschrijving weg uit de velden, en probeer dat ook met de productnaam → De omschrijving is weg; de productnaam blijft.
- Bezoeker: zoek Zaaksysteem → Zaaksysteem, niet Belastingsysteem.
- Fatima: zoek een manier om Zaaksysteem altijd bovenaan te zetten → Die is er niet.

</small>
</dd></dl>

### 4. Het dashboard (iedereen; PvE 26 (wens))

Dekt: [Beginschermen per rol (26, wens)](#26-beginschermen-per-rol).

Bronnen: [#8](../../bronduidingen/issues/8.md) r14.

#### C13 Dashboard openen (wens)

Iedereen begint op het dashboard, de startpagina van de catalogus:

- het heeft één tekst voor iedereen, die de functioneel beheerder beheert zoals een pagina;
- een beheerder ziet er ook blokken: zijn werkvoorraad, en bij een aanbod-beheerder of gebruik-beheerder wat er aan te vullen is;
- de blokken horen bij al zijn rollen bij de actieve organisatie, elk blok één keer, en tonen alleen wat hij daar mag zien;
- een raadpleger en een bezoeker zien geen blokken.

<dl><dd><small><em>Test</em>

- Fatima: wijzig de tekst van het dashboard en publiceer → Gepubliceerd; op je dashboard staat in de werkvoorraad de aanmelding van Leverancier Nieuw.
- Bezoeker: open de startpagina → De nieuwe tekst, zonder blokken.
- Ria: log in → Dezelfde tekst, zonder blokken.
- Daan: log in → Dezelfde tekst, en één werkvoorraad, ook al ben je Aanbod-beheerder en Gebruik-beheerder.

</small>
</dd></dl>

## Wijzigingen

| Datum | Eis | Wijziging | Reden |
|---|---|---|---|
| 2026-12-17 | [23](#23-toelichtende-teksten-en-foutmeldingen), [26](#26-beginschermen-per-rol) | De functioneel beheerder stelt per soort document en overeenkomst in of delen mag, met wie, de standaardkeuze en een advies. Aanbieders en afnemers krijgen eigen widgets op het dashboard; welke is nog open. | Besluiten van de product owner en de redacteur, 2026-12-17. |
