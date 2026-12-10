---
id: gebruikers-en-autorisatie-2026-11-26
type: bronduiding
document: Gebruikers en autorisatie Softwarecatalogus
versie: '2026-11-26'
status: vervangen
pve:
- '78'
- '79'
- '80'
- '81'
- '82'
- '83'
- '84'
raakt_ook:
- '1'
- '20'
- '31'
- '32'
- '33'
- '36'
- '37'
- '63'
- '64'
- '68'
- '85'
- '90'
- '92'
- '104'
- '105'
- '106'
- '107'
functionaliteitgroep: Toegangsbeveiliging
bijgewerkt: 2026-12-03
---

# Gebruikers en autorisatie (2026-11-26)

Bron: [document in de momentopname](../../bronnen/documenten/gebruikers-en-autorisatie-2026-11-26/Softwarecatalogus_Gebruikers_en_autorisatie.md) · [origineel (docx)](../../bronnen/documenten/gebruikers-en-autorisatie-2026-11-26/Softwarecatalogus_Gebruikers_en_autorisatie.docx) · [manifest](../../bronnen/documenten/gebruikers-en-autorisatie-2026-11-26/manifest.json)

## Kern

Het document werkt de functionaliteitgroep Toegangsbeveiliging (PvE 78–84) uit tot één model voor gebruikersbeheer. Een persoon heeft één *account*. Dat account krijgt per organisatie een *organisatiekoppeling* met eigen rollen. De gebruiker werkt steeds namens één *actieve organisatie*. Organisaties beheren hun gebruikers zelf; VNG Realisatie (functioneel beheer) controleert alleen het eerste beheeraccount. Het document scheidt bevestigde afspraken van voorstellen en open besluiten, en neemt de autorisatiematrix van GitHub over als basis voor de rechten per rol (§12).

Twee keuzes wegen het zwaarst:

- **Rollen per organisatie.** Daarmee kiest het document de structuur van het GIV en niet die van het Archi-model, waarin een rol bij het account hoort.
- **Aanbieders zien de afnemers van hun eigen applicaties.** Dat volgt [#20](../issues/20.md) r3 en verruimt PvE 84 en PvE 20.

De redacteur gaf daarna een leidraad (2026-12-01): het organisatietype bepaalt de inzage, de deelname de functie en de gebruikersrol de rechten binnen de organisatie (Inzichten). Die leidraad lost de samenloop van rollen op die het document openlaat (Conflicten 6). Ook besliste de redacteur dat aanbieders de namen van hun afnemers zien (Conflicten 5) en dat één account aan een Leverancier én een gemeente gekoppeld mag zijn (Conflicten 6).

De matrix van §12 is een kopie van een versie uit 2025. Op meerdere regels spreekt zij het PvE en het document zelf tegen (Conflicten 4).

## Inhoud

Vindplaats: de secties van het document (§). De bevestigde afspraken staan in §3, §5, §6.1, §7 en §8; voorstellen en open besluiten zijn als zodanig benoemd (§4.2, §4.3, §5, §8, §11). §9 vat per PvE samen; §10 geeft 14 acceptatiecriteria.

### PvE 78 Collega's toegang geven (aanvullend)

- Een aanbod-beheerder of gebruik-beheerder (samen: *beheerder van de organisatie*, geen aparte rol) maakt gebruikers aan voor de eigen organisatie, beheert hun rollen en organisatiekoppelingen en trekt ze in (§2, §3.1, §9).
- Een organisatie kan meerdere beheerders hebben en is zelf verantwoordelijk voor de continuïteit van het beheer. Er komt geen automatische vervanging van de laatste beheerder en geen escalatietermijn (§3.1, §11).
- Een nieuwe gebruiker vraagt per e-mail om toegang. De beheerder maakt de gebruiker aan, of koppelt een bestaand account aan de organisatie; hij maakt geen tweede account (§4.1).

### PvE 79 Rollen en rechten (aanvullend)

- De rechten per rol volgen de autorisatiematrix (§1, §9, §12).
- De rollen zijn aanbod-beheerder, gebruik-beheerder, gebruik-raadpleger, functioneel beheerder, VNG-raadpleger en bezoeker (§2). De matrix noemt de bezoeker "was aanbod-raadpleger" (§12).
- Organisatiegebonden rollen worden per organisatie toegekend. Rechten bij organisatie A geven geen bewerkrechten bij organisatie B (§3.3).

### PvE 80 Eerste beheeraccount (aanvullend)

- De functioneel beheerder maakt het eerste beheeraccount van een organisatie aan, of fiatteert het (§3.2).
- De aanvrager heeft minimaal een e-mailadres met het domein van de website van de organisatie. Dat is een minimale controle en geeft niet vanzelf beheerdersrechten (§3.2, §4.3).
- Na goedkeuring voegt de organisatie zelf collega's toe (§3.2).

### PvE 81 Gekoppeld aan een organisatie (bestaand, verduidelijkt)

Aanbod-beheerders, gebruik-beheerders en gebruik-raadplegers zijn aan een organisatie gekoppeld. Een account zonder organisatiekoppeling heeft dezelfde toegang als een bezoeker, ook na verwijdering van de laatste koppeling (§3.3, §7.2).

### PvE 82 Aanmelden bij een organisatie (gewijzigd)

- Bevestigd is alleen de route via de beheerder (e-mail, daarna handmatig toevoegen) (§4.1, §9).
- Een registratieformulier met fiattering is een open keuze (§4.2, §11). Het document geeft voorgestelde stappen (kiezen van een organisatie, bevestigen van het e-mailadres, beoordeling door een beheerder) en valkuilen met maatregelen (§4.2, §4.3).
- Bevestigd voor het geval er een formulier komt: alle beheerders van de organisatie krijgen een melding, die zij kunnen uitzetten (§4.2).

### PvE 83 Meerdere organisaties met één account (aanvullend)

- Eén account kan meerdere rollen hebben bij meerdere organisaties. Dat geldt voor elke organisatiegebonden rol, niet alleen voor de gebruik-beheerder van het PvE (§3.3).
- De gebruiker werkt namens één actieve organisatie en wisselt zonder opnieuw in te loggen. De interface laat zien welke organisatie actief is. Wisselen geeft geen extra rechten (§3.4, §5).
- Voorgesteld voor de bediening: de naam van de actieve organisatie staat altijd in beeld; de kiezer toont alleen gekoppelde organisaties; niet-opgeslagen wijzigingen worden afgehandeld vóór een wissel; bij het raadplegen van een andere gemeente is duidelijk van wie de gegevens zijn (§5).

### PvE 84 Afscherming voor aanbieders (gewijzigd)

- Gebruikers met een *leveranciersrol* (in de matrix: aanbod-beheerder) zien geen applicatielandschappen van gemeenten of samenwerkingen (§2, §6.1).
- Een gemeente of samenwerking kan zelf aanbieder zijn, of deelnemen aan een community "of stichting" die aanbiedt. Dat is een afgebakende uitzondering en geeft op zichzelf geen toegang tot landschappen (§6.1).
- Een aanbieder ziet welke gemeenten en samenwerkingen zijn applicaties hebben opgevoerd: het aantal, en na een klik de namen. Verdere informatie over het landschap van de afnemers ziet hij niet (§6.1, §6.3).
- Gebruikers met de juiste gebruiksrechten raadplegen het landschap van de eigen en van andere gemeenten en samenwerkingen. Of detailgegevens zoals interne notities worden afgeschermd, is nog niet besloten. Een afscherming geldt dan ook voor exports en API's (§6.2, §6.3).

### Intrekken (aanvullend, PvE 78)

- Een beheerder trekt rechten of een organisatiekoppeling direct in. Dat werkt ook in een bestaande sessie (§7.1, §7.2).
- Koppelingen met andere organisaties blijven bestaan. Rechten intrekken is iets anders dan het account verwijderen of blokkeren (§7.1, §7.2).
- Wie vertrekt bij de organisatie van zijn e-mailadres, moet een ander e-mailadres krijgen (§7.1).

### Inactiviteit en logging (aanvullend)

- Rechten vervallen niet door inactiviteit. Een beheerder ziet de laatste inlog van de gebruikers van de eigen organisatie (§3.5, §8).
- Wijzigingen in gebruikersrechten worden gelogd (§8, bevestigd). Voorgesteld is per gebeurtenis het tijdstip, de uitvoerder, de betrokken gebruiker, de organisatie en de rollen. De herleidbaarheid blijft bestaan als de koppeling weg is (§8).

### Acceptatiecriteria (§10, voorgesteld)

> - Een aanbod-beheerder kan een gebruiker toevoegen aan de eigen organisatie.
> - Een gebruik-beheerder kan een gebruiker toevoegen aan de eigen organisatie.
> - Een organisatiebeheerder kan geen rechten wijzigen voor organisaties waarvoor deze geen beheerrechten heeft.
> - Het eerste beheeraccount wordt pas actief met beheerdersrechten na aanmaak of fiattering door functioneel beheer en de afgesproken domeincontrole.
> - Eén account kan verschillende rollen bij meerdere organisaties hebben.
> - De actieve organisatie is duidelijk zichtbaar en kan zonder opnieuw inloggen worden gewisseld.
> - Een wijziging wordt uitsluitend uitgevoerd voor de bedoelde organisatie en binnen de daar toegekende rechten.
> - Een account zonder organisatiekoppeling heeft dezelfde toegang als een bezoeker.
> - Een leveranciersrol verleent geen toegang tot gemeentelijke applicatielandschappen.
> - Het intrekken van rechten werkt direct, ook binnen een bestaande sessie.
> - Verwijdering van een organisatiekoppeling laat de rechten bij andere organisaties intact.
> - Toekenning, wijziging en intrekking van rollen en organisatiekoppelingen zijn herleidbaar in de logging.
> - De beheerder kan voor gebruikers van de eigen organisatie de laatste inlog zien.
> - Langdurige inactiviteit leidt niet automatisch tot het intrekken van rechten.

## Inzichten

- **De organisatiekoppeling is de drager van de rechten.** Het document legt rollen niet bij het account maar bij de verbinding tussen account en organisatie (§2). Het [GIV](../modellen/2022-alliantie-giv-cim-swc-0-99.md) doet hetzelfde, en zo wordt PvE 83 haalbaar. *Afgeleid:* elke autorisatiecontrole gaat over het account, de actieve organisatie met haar organisatietype (inzage) en de gebruikersrol daar (rechten), en de organisatie waar het object bij hoort. Wisselen van organisatie verandert alleen de actieve organisatie, nooit de rechten.
- **Organisatiegebonden en voorzieningsbrede rollen.** Aanbod-beheerder, gebruik-beheerder en gebruik-raadpleger zijn organisatiegebonden (§3.3). Functioneel beheerder en VNG-raadpleger horen bij de voorziening (§11, "voorzieningsbrede rollen blijven apart afgebakend"). VNG staat zelf niet als organisatie in de catalogus ([todo](../../todo.md)). *Afgeleid:* er zijn twee soorten rollen. Een voorzieningsbrede rol heeft geen organisatiekoppeling en kent alleen de functioneel beheerder toe. PvE 81 ("ongekoppeld = bezoeker") geldt alleen voor organisatiegebonden rollen.
- **Decentraal beheer, met VNG als poortwachter.** VNG controleert alleen het eerste beheeraccount; de rest regelt de organisatie zelf, ook continuïteit en inactiviteit (§3). Dat is het doel van PvE 78 ("onafhankelijk van VNGR"). *Afgeleid:* het systeem moet de organisatie helpen dat beheer te houden: laatste inlog, overzicht van beheerders, en zichtbare aanvragen als er een formulier komt.
- **Zichtbaarheid volgt het organisatietype.** Of een gebruiker het landschap van andere gemeenten ziet, hangt af van de organisatie waarvoor hij werkt (§6.2), zoals ook [#20](../issues/20.md) zegt (Inzichten). De redacteur legde dit vast als leidraad (2026-12-01, [begrippen](../../specificaties/informatiemodel%20en%20begrippen/begrippen.md)): het *organisatietype* bepaalt de inzage (Gemeente en Samenwerking zien gemeentegegevens, Leverancier en Community niet, behalve de namen van de afnemers van hun eigen aanbod), de *deelname* de functie (elk type kan aanbieder zijn, alleen Gemeente en Samenwerking afnemer), de *gebruikersrol* de rechten binnen de organisatie. Toegangsrechten volgen primair het organisatietype van de organisatie waaraan het account is gekoppeld. Een account kan aan meerdere organisaties gekoppeld zijn, ook aan een Leverancier en een gemeente tegelijk; elke koppeling geeft de inzage van haar organisatietype en neemt die van een andere koppeling niet weg. Wijzigen gebeurt namens de actieve organisatie (§3.4).
- **De autorisatiematrix staat nu in de bronnen.** [#20](../issues/20.md) r3 verwees ernaar, maar de matrix ontbrak. §12 neemt haar over van GitHub, commit `40d3d6ab`. Het document zegt zelf dat een "Ja" zonder toelichting de reikwijdte niet bepaalt.

## Conflicten

Een voorstel is het oordeel van de AI, geen besluit; het blijft een open vraag tot de redacteur beslist.

**1. Aanmelden bij een organisatie (PvE 82).** Wat de bronnen zeggen:

- PvE 82 (baseline, Eis) wil dat nieuwe gebruikers zich bij een bestaande organisatie aanmelden en dat de beheerder dat fiatteert.
- Een besluitnemer besloot in 2025: "Na overleg hebben we besloten dat deze niet nodig is." ([#61](../issues/61.md) [r5](https://github.com/VNG-Realisatie/Softwarecatalogus/issues/61#issuecomment-2789021089))
- Het document bevestigt alleen de route per e-mail en laat het formulier open (§4.2, §11).

Het document gaat boven het issue, maar beslist niet. Gevolg: zolang het open blijft, is PvE 82 niet te specificeren. *Voorstel:* PvE 82 krijgt herkomst *gewijzigd*: de route via de beheerder (§4.1) vervult de eis, met het besluit van [#61](../issues/61.md) r5 als onderbouwing. Het formulier wordt een wens met de stappen en valkuilen van §4.2 en §4.3, op te nemen als de redacteur dat wil.

**2. Rol per account of per organisatie.** Wat de bronnen zeggen:

- In het [Archi-model](../modellen/softwarecatalogus-archi-2026-12-03b.md) *behoort* een account *tot* een organisatie en *heeft* het een rol.
- Het document geeft per organisatiekoppeling eigen rollen, en één account heeft meerdere koppelingen (§2, §3.3). Het GIV en PvE 83 (baseline) zeggen hetzelfde.

Het Archi-model is leidend voor objecten, maar met een rol per account kan één persoon niet bij twee organisaties een verschillende rol hebben. *Voorstel:* het Archi-model aanpassen naar het document: een organisatiekoppeling (account–organisatie) met rollen. Dat was al het voorstel bij Conflicten 3 van het Archi-model. Zie [todo](../../todo.md).

**3. Welke rollen er zijn.** Wat de bronnen zeggen:

- Het document noemt zes rollen: aanbod-beheerder, gebruik-beheerder, gebruik-raadpleger, functioneel beheerder, VNG-raadpleger en bezoeker (§2).
- Het PvE noemt ook de aanbod-raadpleger (PvE 1, 12, 20, 21), de CISO (PvE 50, 59; PvE 92 "Mogelijke rollen zijn bijvoorbeeld: Aanbod- en gebruik-beheerder, Ciso") en de IBD-beheerder (PvE 52, 56, 57, 60, 61). De VNG-raadpleger staat niet in het PvE.
- Het Archi-model noemt Aanbodbeheerder, Gebruikbeheerder en CISO, "..".

Gevolg: de rollen van de IBD-wensen en van PvE 92 hebben in het document geen rechten. *Voorstel:* de waardenlijst Roltype in het model wordt de rollen van het document plus CISO (organisatiegebonden, bij een afnemer) en IBD-beheerder (voorzieningsbreed). Besluit (besluit van de redacteur, 2026-12-02): de waardenlijst, in het model sinds 2026-12-03 Gebruikersrol, heeft de vijf gebruikersrollen van de specificaties; CISO en IBD-beheerder komen bij de IBD-wensen. De aanbod-raadpleger van het PvE is de bezoeker, zoals in de matrix. Zie [todo](../../todo.md).

**4. De autorisatiematrix (§12) tegen het PvE.** Op deze regels geeft de matrix "Nee" waar het PvE (baseline) of het document zelf toegang geeft:

| Regel in de matrix | Matrix | PvE of document |
|---|---|---|
| Raadplegen aanbod | Nee voor gebruik-raadpleger en bezoeker | PvE 1, 12, 21: aanbod-raadpleger, "Gemeenten, publiek"; §2: de bezoeker heeft toegang tot de openbare informatie |
| Ontsluiten organisaties | Nee voor gebruik-raadpleger en bezoeker | PvE 68: rol *Alle*; PvE 69: gebruik-raadpleger |
| Filteren pakketoverzicht | Nee voor gebruik-raadpleger | PvE 31: rol gebruik-raadpleger |
| Raadplegen gebruik | Nee voor VNG-raadpleger | PvE 32: organisatie "Gemeente, Samenwerkingsverband, VNGR"; PvE 36: contractinformatie zichtbaar voor "gemeenten, samenwerkingsverbanden en VNG" |
| Tonen statistieken gebruik | Nee voor VNG-raadpleger | PvE 20 (Wens): ook VNGR |

Het PvE gaat voor; de matrix is de versie van 2025 (zie [#64](../issues/64.md) [r3](https://github.com/VNG-Realisatie/Softwarecatalogus/issues/64#issuecomment-2750407614): "een eerste versie"). *Voorstel:* de matrix in het document bijwerken op deze regels. Dat hoort bij de vervolgactie *Autorisatiematrix* van §11.

**5. Aanbieders zien hun afnemers (PvE 84, PvE 20).** Wat de bronnen zeggen:

- Het document laat een aanbieder zien welke gemeenten en samenwerkingen zijn applicaties opvoerden (§6.1, §6.3).
- PvE 84 (baseline) wil dat aanbieders "onze applicatielandschappen en koppelingen niet zien".
- PvE 20 (Wens) zegt bij statistieken: "Gebruik-raadplegers mogen gemeente-specifieke informatie zien, aanbod-raadplegers niet."
- Het document volgt [#20](../issues/20.md) r3 (besluitnemer) en het voorstel in die bronduiding.

Het document gaat boven het issue en is voortschrijdend inzicht op het PvE; de PvE-tekst blijft zichtbaar. Besluit van de redacteur (2026-12-01): een leverancier of community mag de namen van de afnemers zien. PvE 84 krijgt herkomst *gewijzigd*: een aanbieder ziet per eigen applicatie, dienst en koppeling welke afnemers die gebruiken, en niets van het verdere landschap of de koppelingen van die afnemers. Daarmee zijn punt 9 van de handoff en het open punt *Statistieken voor aanbieders* van §11 beantwoord; het document noemt het in §6.1 al bevestigd. *Voorstel:* §11 aanpassen ([todo](../../todo.md)).

**6. "Leveranciersrol" en "stichting".** Wat de bronnen zeggen:

- Het document gebruikt *leveranciersrol* voor de aanbod-beheerder (§2), en *community of stichting* voor een aanbieder (§2, §6.1, §6.2).
- In de [begrippen](../../specificaties/informatiemodel%20en%20begrippen/begrippen.md) is de aanbod-beheerder een rol van een persoon en Leverancier een organisatietype.
- Het Archi-model kent als organisatietypen Gemeente, Leverancier, Samenwerking en Community. Stichting is een rechtsvorm ([Begrippen](../../specificaties/informatiemodel%20en%20begrippen/begrippen.md), Rechtsvorm).

Gevolg: een regel als "een leveranciersrol verleent geen toegang" (§10) treft letterlijk ook de aanbod-beheerder van een gemeente. Precies die samenloop laat het document open (§6.2, §11). De leidraad van de redacteur (2026-12-01, Inzichten) lost haar op: niet de gebruikersrol maar het organisatietype bepaalt de inzage. *Voorstel:*

- "Leveranciersrol" vervangen door de leidraad, per koppeling: een koppeling met een Leverancier of Community geeft geen toegang tot gemeentegegevens, een koppeling met een Gemeente of Samenwerking wel, ook als die organisatie ook aanbieder is. Een koppeling met een Leverancier neemt de toegang via een koppeling met een gemeente niet weg. Gebruiksrollen bestaan alleen bij een organisatie met deelname als afnemer (gemeente of samenwerking). Criterium 9 van §10 wordt: "Een koppeling met een organisatie van type Leverancier of Community geeft geen toegang tot gemeentelijke applicatielandschappen."
- Eén account mag koppelingen hebben bij een Leverancier én bij een gemeente, bijvoorbeeld een consultant die een gemeente inhuurt: de gemeente kan hem rechten geven (besluit van de redacteur, 2026-12-01). Vanuit de medewerker is één account voor meerdere organisaties gewenst; elke organisatie besluit zelf of zij dat zo inricht, of voor de consultant een nieuw account aanmaakt, wat waarschijnlijker is. Het risico van PvE 84 ligt daarmee bij de gemeente die de koppeling toekent.
- "Stichting" vervangen door "community of samenwerking".

## Ontbrekend en verbeteringen

- **Inloggen met twee factoren (PvE 92).** Het document noemt geen authenticatie. PvE 92 (Eis) vraagt tweefactorauthenticatie met TOTP, en rolgebaseerde toegang "op basis van een rol én een organisatie". Dat laatste werkt het document uit. *Voorstel:* in §3 of §9 verwijzen naar PvE 92, en vastleggen dat elke rol tweefactorauthenticatie gebruikt.
- **Uitnodigen en activeren.** Hoe krijgt een nieuwe gebruiker toegang nadat de beheerder hem heeft toegevoegd? Een besluitnemer vroeg dat al: "Een gebruiker wordt aangemaakt en deze krijgt automatische een e-mail met daarin gegevens om mee in te loggen? En is het e-mailadres straks ook de inlognaam?" ([#65](../issues/65.md) [r16](https://github.com/VNG-Realisatie/Softwarecatalogus/issues/65#issuecomment-3984639617)). Eerder schreef een besluitnemer: "De gebruikersnaam gelijkmaken aan E-mailadres" ([r6](https://github.com/VNG-Realisatie/Softwarecatalogus/issues/65#issuecomment-3241531192)). *Voorstel:* de nieuwe gebruiker krijgt een uitnodiging met een activatielink die beperkt geldig is (geen wachtwoord in de e-mail); de gebruikersnaam is het e-mailadres; een bestaand account krijgt een melding van de nieuwe koppeling. Voor e-mail gelden DKIM en DMARC (PvE 94).
- **Eén e-mailadres voor meerdere organisaties.** Het account is persoonlijk en werkt voor meerdere organisaties (§3.3), maar het e-mailadres is meestal van één organisatie. Wie daar vertrekt, moet een ander adres krijgen (§7.1). Het document zegt niet wie dat adres wijzigt, en ook niet wat een beheerder van organisatie A mag aan een account dat ook bij B hoort. *Voorstel:* een beheerder beheert alleen de koppeling en de rollen bij de eigen organisatie. Naam en e-mailadres beheert de gebruiker zelf, met bevestiging van het nieuwe adres. Trekt een beheerder de laatste koppeling in van een account met een adres van zijn organisatie, dan krijgt de gebruiker een melding.
- **De laatste beheerder.** Het document legt de continuïteit bij de organisatie en sluit automatische vervanging uit (§11). Het zegt niet of het systeem verhindert dat de laatste beheerder wordt verwijderd. *Voorstel:* het systeem staat het intrekken van de laatste beheerdersrol van een organisatie niet toe. Is er geen beheerder meer, dan wijst de functioneel beheerder een nieuwe aan via de route van PvE 80.
- **Eerste beheeraccount en registratie van de organisatie.** Het document en [Registratie van organisaties 0.1](registratie-van-organisaties-0.1.md) verwijzen niet naar elkaar. Een besluitnemer verwachtte bij een test dat het aanmelden van een organisatie ook een gebruikersaccount "om te fiatteren" oplevert ([#63](../issues/63.md) r6, twijfel). Wordt de aanmelder van een nieuwe aanbieder (PvE 63) bij activering van de organisatie het eerste beheeraccount? En wie vraagt het eerste account aan voor een gemeente of samenwerking die functioneel beheer al heeft opgevoerd? *Voorstel:* de aanmelder wordt na de beoordeling van PvE 64 en de domeincontrole het eerste beheeraccount. Voor een gemeente of samenwerking vraagt een medewerker het eerste account aan bij functioneel beheer. De domeincontrole gebruikt de website uit de registratie (verplicht volgens §4 van dat document).
- **De domeincontrole past niet overal.** Een community heeft vaak geen eigen e-maildomein: haar mensen werken met adressen van gemeenten of leveranciers. Medewerkers van een samenwerking hebben soms een adres van een deelnemende gemeente. *Voorstel:* de domeincontrole is een signaal voor de functioneel beheerder, geen harde voorwaarde. Een afwijking legt hij vast, met een reden. Het criterium "de afgesproken domeincontrole" (§10) wordt dan toetsbaar: "het e-maildomein is gelijk aan het domein van de website, of de functioneel beheerder heeft een afwijking met reden vastgelegd".
- **Hoe vindt een nieuwe gebruiker de beheerder?** De route van §4.1 werkt alleen als iemand weet wie de beheerder is. *Voorstel:* de catalogus toont per organisatie het algemene e-mailadres of het aanspreekpunt (Registratie van organisaties, §4) als contact voor toegang.
- **Wat een beheerder mag toekennen** (§11). Besluitnemers merkten bij tests op dat "de rollen [...] gekoppeld [moeten] worden [aan] het type organisatie" ([#65](../issues/65.md) r5) en dat bij een leverancier "de enige optie" aanbod-beheerder zou zijn ([#73](../issues/73.md) r9); beide zijn niet vastgesteld. *Voorstel:* een beheerder kent alleen gebruikersrollen toe die passen bij de deelname van de eigen organisatie: aanbod-beheerder bij een aanbieder; gebruik-beheerder, gebruik-raadpleger en eventueel CISO bij een afnemer. Voorzieningsbrede rollen kent alleen de functioneel beheerder toe.
- **Detailgegevens van andere gemeenten** (§6.2, §11). Het document laat open wat de issues al vastleggen. Een besluitnemer schreef: "Samenwerkingen en gemeenten mogen alles van elkaar zien." ([#105](../issues/105.md) [r5](https://github.com/VNG-Realisatie/Softwarecatalogus/issues/105#issuecomment-2737440991)). De interne notitie is alleen zichtbaar voor de eigen organisatie ([#59](../issues/59.md) r3), en contractinformatie voor gemeenten, samenwerkingen en VNG (PvE 36, [#17](../issues/17.md)). *Voorstel:* die drie niveaus vastleggen in §6.2 en de matrix.
- **Contactpersoon en aanspreekpunt bij intrekken.** In het Archi-model hoort een contactpersoon bij een account, en is het aanspreekpunt een contactpersoon. Het document zegt niet wat er gebeurt als een ingetrokken gebruiker contactpersoon is van een applicatie, dienst of gebruik, of het aanspreekpunt van de organisatie. *Voorstel:* bij het intrekken toont het systeem waar de gebruiker contactpersoon of aanspreekpunt is; het laatste aanspreekpunt kan niet worden ingetrokken zonder een opvolger.
- **Organisatie inactief of samengevoegd.** Wat gebeurt er met de koppelingen als een organisatie *Inactief* wordt of wordt samengevoegd (PvE 65; Registratie van organisaties §8)? De leverancier noemde dat al ([#62](../issues/62.md) r2). *Voorstel:* bij samenvoegen gaan de koppelingen mee naar de organisatie die blijft. Bij *Inactief* vervallen de bewerkrechten en blijven de koppelingen bestaan.
- **Account verwijderen of blokkeren.** Het document onderscheidt intrekken van verwijderen of blokkeren (§7.2), maar zegt niet wie het account verwijdert of blokkeert, en hoe lang een account zonder koppeling blijft bestaan. *Voorstel:* de functioneel beheerder blokkeert en verwijdert; de gebruiker kan zijn eigen account verwijderen (AVG); een bewaartermijn voor accounts zonder koppeling vastleggen.
- **Logging (PvE 90).** Het document logt alleen wijzigingen in rechten (§8). PvE 90 (Wens) vraagt logging van alle activiteiten, met onder meer het resultaat van de handeling en waar mogelijk het werkstation of de locatie, en beveiligd tegen inzien en wijzigen door onbevoegden. Wie de logging mag inzien en hoe lang die wordt bewaard, is open (§8, §11). *Voorstel:* de logging van rechten maakt deel uit van PvE 90. Raadplegen mogen de functioneel beheerder, en voor de eigen organisatie de beheerder. De bewaartermijn volgt de BIO.
- **Impersonatie (PvE 85, Wens).** Het document noemt de wens niet. De leverancier verving haar door een beheeraccount dat naar elke organisatie kan wisselen ([#104](../issues/104.md) r5, niet-goedgekeurd); dat strijdt met §3.4 en §5 (wisselen alleen tussen gekoppelde organisaties, zonder extra rechten). Als zij er komt, raakt zij de logging (wie handelde namens wie) en de afscherming (een functioneel beheerder die meekijkt als aanbieder). *Voorstel:* in het document opnemen dat een functioneel beheerder bij impersonatie alleen de rechten van het nagebootste account heeft en dat de logging beide accounts vastlegt.
- **API van het aanbod.** De matrix geeft "Raadplegen aanbod API" alleen aan de functioneel beheerder (§12). Het aanbod is openbaar (PvE 1), PvE 104 vraagt een "publieke API" ([#85](../issues/85.md), Conflicten), en de catalogus wordt API-first ontwikkeld (PvE 86, [#103](../issues/103.md)). *Voorstel:* lezen van het openbare aanbod via de API is open voor iedereen; schrijven volgt de rollen (PvE 106, 107: [#83](../issues/83.md), [#151](../issues/151.md)). Een API van het gebruik (PvE 105, [#84](../issues/84.md)) staat niet in de matrix. Open vraag aan de redacteur.
- **Ongelijke reikwijdte in de matrix.** "Beheren organisaties" geeft de aanbod-beheerder "Ja (eigen aanbod)", "Registreren extra organisatie informatie" geeft "Ja (eigen organisatie)". Bij gebruik-beheerder staat soms "Ja" zonder reikwijdte (Registreren gebruikte pakketten). *Voorstel:* overal de reikwijdte noemen (eigen organisatie, alles).
- **Niet-toetsbare woorden.** "duidelijk zichtbaar" en "eenvoudig" (§3.4, §10) zijn niet objectief te toetsen. *Voorstel:* de naam van de actieve organisatie staat op elk scherm in de kopregel, en wisselen kost hoogstens twee handelingen.

## Verantwoording

Status **vervangen** (besluit van de redacteur, 2026-12-03): de specificatie [Toegangsbeveiliging](../../specificaties/eisen/toegangsbeveiliging.md) vervangt het document, dat niet meer wordt bijgewerkt; de matrix van §12 staat, bijgewerkt met het PvE en de besluiten, bij [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten). Daarvoor status **concept**. Het document heeft geen versienummer en noemt geen opstellers. De versie is de datum op het titelblad ("Concept • 26 november 2026"). Het werkt PvE 78–84 uit en gaat boven de issues van de functionaliteitgroep: [#60](../issues/60.md) (PvE 83, niet-goedgekeurd), [#61](../issues/61.md) (82, vervallen), [#62](../issues/62.md) (81, niet-goedgekeurd), [#63](../issues/63.md) (80, twijfel), [#64](../issues/64.md) (79, twijfel), [#65](../issues/65.md) (78, goedgekeurd), [#105](../issues/105.md) (84, goedgekeurd) en [#104](../issues/104.md) (wens 85, niet-goedgekeurd). De PvE-tekst blijft als baseline zichtbaar.

Wat overgenomen is:

- de bevestigde afspraken, als inhoud met status *voorgesteld*;
- de voorstellen en open besluiten, als voorstel;
- de acceptatiecriteria van §10, letterlijk;
- de matrix van §12 als bron voor de rechten per rol, met de conflicten van punt 4.

Niets uit het document is weggelaten. Het document vermeldt dat het voortkomt uit "de bespreking van gebruikersbeheer en toegangsrechten" (§1); een verslag daarvan staat niet in de bronnen.
