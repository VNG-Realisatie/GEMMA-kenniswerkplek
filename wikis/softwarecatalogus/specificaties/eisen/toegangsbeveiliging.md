---
id: toegangsbeveiliging
type: specificaties
functiegebied: Toegangsbeveiliging
pve:
- '78'
- '79'
- '80'
- '81'
- '82'
- '83'
- '84'
- '85'
bijgewerkt: 2026-12-16
---

# Toegangsbeveiliging

Specificaties voor de functionaliteitgroepen *Toegangsbeveiliging* (eisen 78–84) en *Toegangsbeveiliging wensen* (85) van het PvE. Uitleg: [Leeswijzer](../leeswijzer.md). Het aanmelden en activeren van een organisatie staat in [Organisatie 63–66](organisatie.md#63-zelf-een-organisatie-aanmelden), het aanwijzen van contactpersonen in [Organisatie 70](organisatie.md#70-contactpersonen-per-applicatie), de regels voor inzage in het gebruik van anderen in [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik).

## Proces

Swimlane van het proces rond accounts en rechten, met per taak de PvE-eis. Bron van de plaat: [toegangsbeveiliging-proces.bpmn](../processen/toegangsbeveiliging-proces.bpmn). De gebeurtenis *Organisatie actief* is het resultaat van [Organisatie 64 en 66](organisatie.md#64-aanmeldingen-beoordelen-en-activeren); de beheerder van de organisatie is een aanbod-beheerder of gebruik-beheerder, en ook een gebruiker.

![Swimlane: toegangsbeveiliging](../processen/toegangsbeveiliging-proces.svg)

## Bronnen

Wat elke bron hier levert (zie de [Leeswijzer](../leeswijzer.md#bronnen)):

- [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md): werkte eisen 78–84 uit, die daarom de status *voorgesteld* hebben. Deze specificatie vervangt het (besluit van de redacteur, 2026-12-03); waar het afwijkt, geldt deze pagina, en een voorstel of open besluit van het document staat bij *Open vragen*. Het beschrijft:
  - één persoonlijk account met per organisatie een *accountkoppeling* met eigen gebruikersrollen, en één *actieve organisatie*;
  - decentraal gebruikersbeheer, met VNG als poortwachter voor het eerste beheeraccount;
  - intrekken en logging;
  - de autorisatiematrix (§12) als basis voor de rechten per rol; de bijgewerkte matrix staat bij [79](#79-gebruikersrollen-en-rechten).
- [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging): een Gebruikersaccount dat *is gekoppeld aan* een of meer organisaties (de accountkoppeling, met gebruikersrollen). Zo legt ook het [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) de rol bij de koppeling tussen account en organisatie.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [78](#78-collegas-toegang-geven) | Collega's toegang geven | Beheren gebruikers en rollen | Eis | aanvullend | voorgesteld |
| [79](#79-gebruikersrollen-en-rechten) | Gebruikersrollen en rechten | Beheren gebruikers en rollen | Eis | aanvullend | voorgesteld |
| [80](#80-het-eerste-beheeraccount) | Het eerste beheeraccount | Beheren gebruikers en rollen | Eis | aanvullend | voorgesteld |
| [81](#81-altijd-gekoppeld-aan-een-organisatie) | Altijd gekoppeld aan een organisatie | Beheren gebruikers en rollen | Eis | gewijzigd | voorgesteld |
| [82](#82-toegang-vragen-bij-een-bestaande-organisatie) | Toegang vragen bij een bestaande organisatie | Beheren gebruikers en rollen | Eis | gewijzigd | voorgesteld |
| [83](#83-meerdere-organisaties-met-één-account) | Meerdere organisaties met één account | Beheren gebruikers en rollen | Eis | aanvullend | voorgesteld |
| [84](#84-afscherming-voor-aanbieders) | Afscherming voor aanbieders | Beheren gebruikers en rollen | Eis | gewijzigd | voorgesteld |
| [85](#85-voordoen-als-een-ander-account) | Voordoen als een ander account | Impersonatie | Wens | aanvullend | voorgesteld |

Hoe de issues van deze functionaliteitgroepen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../../docs/issues.md); die pagina is geen onderdeel van de specificatie.

## Toegangsbeveiliging

### 78 Collega's toegang geven

| Kenmerk | Waarde |
|---|---|
| PvE 78 | "Als aanbod- en gebruik-beheerder van een organisatie wil ik mijn collega's toegang kunnen geven tot de softwarecatalogus, opdat ik dit onafhankelijk van VNGR kan beheren" Rol: Aanbod- en gebruik-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | De beheerder van een organisatie (een aanbod-beheerder of gebruik-beheerder) geeft collega's zelf toegang: hij maakt een gebruiker aan, of koppelt een bestaand account aan de eigen organisatie, met een rol. Een nieuwe gebruiker krijgt een uitnodiging, een bestaand account een melding; elk account logt in met twee factoren. De beheerder ziet wanneer gebruikers van de eigen organisatie het laatst inlogden en namens zijn organisatie werkten, en trekt rollen en koppelingen direct in, ook in een lopende sessie, zonder de koppelingen met andere organisaties te raken. Elke wijziging in rechten wordt vastgelegd. De organisatie is zelf verantwoordelijk voor de continuïteit van het beheer. Hier staan ook het intrekken en de logging, die alle eisen van deze functionaliteitgroep raken. |
| Informatiemodel | Gebruikersaccount met Accountstatus, Accountkoppeling, Organisatie ([GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)); Laatste inlog en Laatste activiteit staan in de [eisen aan het logisch model](../informatiemodel%20en%20begrippen/eisen-aan-het-logisch-model.md#technische-gegevens). De logging van rechten is gedrag, geen gegeven van het informatiemodel (besluit van de redacteur, 2026-12-03). |
| Type | Functioneel — beheer (gebruikers); niet-functioneel — beveiliging (intrekken, logging) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §2, §3.1, §3.5, §4.1, §7, §8, §10, §12; [#65](../../bronduidingen/issues/65.md) (goedgekeurd, r5, r6, r13); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

*Toegang geven*

- **O1** Een aanbod-beheerder of gebruik-beheerder van een organisatie kan zijn collega's toegang geven tot de catalogus, zonder tussenkomst van VNG Realisatie ([PvE 78](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** "Met beheerder van de organisatie wordt in deze notitie een aanbod-beheerder of gebruik-beheerder bedoeld. Hiervoor is geen afzonderlijke nieuwe rol vastgesteld." ([document §2](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-78-collegas-toegang-geven-aanvullend))
- **O3** "Een aanbod-beheerder kan een gebruiker toevoegen aan de eigen organisatie." en "Een gebruik-beheerder kan een gebruiker toevoegen aan de eigen organisatie." ([document §10](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-78-collegas-toegang-geven-aanvullend))
- **O4** "Een beheerder mag gebruikers voor de eigen organisatie aanmaken en hun organisatierechten beheren." ([document §3.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-78-collegas-toegang-geven-aanvullend))
- **O5** "De beheerder beoordeelt de aanvraag en maakt de gebruiker handmatig aan, of koppelt een bestaand account aan de organisatie met de juiste rol." ([document §4.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-82-aanmelden-bij-een-organisatie-gewijzigd))
- **O6** "Voor een bestaand account is een nieuwe organisatiekoppeling nodig, geen tweede persoonlijk account." ([document §4.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-82-aanmelden-bij-een-organisatie-gewijzigd))
- **O7** "Beheerders beheren uitsluitend de organisatiekoppelingen waarvoor zij bevoegd zijn." ([document §3.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-78-collegas-toegang-geven-aanvullend))
- **O8** "Een organisatiebeheerder kan geen rechten wijzigen voor organisaties waarvoor deze geen beheerrechten heeft." ([document §10](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-78-collegas-toegang-geven-aanvullend))
- **O9** "Er kunnen meerdere beheerders van een organisatie zijn." ([document §3.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-78-collegas-toegang-geven-aanvullend))
- **O10** Een beheerder kan alleen rollen kiezen die bij zijn organisatie passen: "De rollen dienen nog gekoppeld te worden het type organisatie" ([#65](../../bronduidingen/issues/65.md) r5).
- **O11** Dat zijn de gebruikersrollen die passen bij de deelname van de eigen organisatie: aanbod-beheerder bij een aanbieder; gebruik-beheerder en gebruik-raadpleger bij een afnemer. Voorzieningsbrede rollen kent alleen de functioneel beheerder toe.
- **O12** Toegang geven en een contactpersoon aanwijzen ([Organisatie 70](organisatie.md#70-contactpersonen-per-applicatie)) zijn twee handelingen: de beheerder voegt eerst een gebruiker toe en bepaalt daarna of die contactpersoon is: "Is het eigenlijk 'Gebruiker toevoegen', waarna je daarna pas bepaald of het een contactpersoon is" ([#65](../../bronduidingen/issues/65.md) r13).
- **O13** De autorisatiematrix geeft bij "Beheren gebruikers en rollen" "Ja (eigen organisatie)" aan de aanbod-beheerder en de gebruik-beheerder, "Ja (alles)" aan de functioneel beheerder, en "Nee" aan de gebruik-raadpleger, de VNG-raadpleger en de bezoeker ([document §12](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).

*Uitnodigen en inloggen*

- **O14** Een nieuwe gebruiker krijgt een uitnodiging met een activatielink die 7 dagen geldig is; de e-mail bevat geen wachtwoord. Is de link verlopen, dan kan de beheerder opnieuw uitnodigen. Tot de activering heeft het account de accountstatus uitgenodigd. De functioneel beheerder ziet de verstuurde uitnodigingen in zijn overzicht ([Organisatie 64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)) (besluit van de redacteur, 2026-12-16).
- **O15** Een bestaand account dat aan de organisatie wordt gekoppeld, krijgt alleen een melding van de nieuwe koppeling.
- **O16** "De gebruikersnaam gelijkmaken aan E-mailadres" ([#65](../../bronduidingen/issues/65.md) r6): de gebruikersnaam is het e-mailadres.
- **O17** De gegevens van een gebruiker zijn voornaam, tussenvoegsel, achternaam, e-mailadres en telefoonnummer ([#65](../../bronduidingen/issues/65.md) r6); het informatiemodel neemt ze op bij Gebruikersaccount; een contactpersoon heeft geen eigen gegevens ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruikersaccount)).

*Contactpersoon*

- **O19** Contactpersoon is één rol; de relatie bepaalt waarvoor iemand contactpersoon is: de organisatie, een applicatie, een dienst of een gebruik (besluit van de redacteur, 2026-12-13).
- **O20** Een beheerder wijst de contactpersonen van de eigen organisatie aan, een aanbod-beheerder of gebruik-beheerder de contactpersonen van haar applicaties, diensten of gebruiken, steeds uit de accounts die aan de eigen organisatie gekoppeld zijn ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruikersaccount), R9).
- **O21** Een account zonder voornaam en achternaam is niet te kiezen als contactpersoon, en wie die rol heeft, maakt zijn naam niet leeg ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruikersaccount), R8). Een gemigreerde contactpersoon zonder naam is onvolledig ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)).
- **O22** Een contactpersoon is zichtbaar zoals datgene waarvoor hij contactpersoon is ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruikersaccount), R19): die van een aanbieder, en van een applicatie of dienst waarvan de aanbieder de gegevens bijhoudt, is publiek; die van een organisatie die alleen afnemer is, en van een gebruik, wordt gedeeld met andere gemeenten en samenwerkingen. Een account dat nergens contactpersoon voor is, ziet alleen de eigen organisatie (besluit van de redacteur, 2026-12-13).
- **O23** Het formulier toont bij elke contactpersoon voor wie hij zichtbaar is: bij een aanbieder "Naam publiek zichtbaar, contactgegevens gedeeld met gemeenten, samenwerkingen en VNG" (wie welke gegevens ziet: [Organisatie 70](organisatie.md#70-contactpersonen-per-applicatie)), bij een afnemer "Gedeeld met andere gemeenten en samenwerkingen" (besluit van de redacteur, 2026-12-13).
- **O52** Een contactpersoon heeft per organisatie een functie, niet verplicht: zij staat bij de accountkoppeling ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-toegangsbeveiliging)), want iemand kan bij meer organisaties horen, met bij elke een andere functie. De gebruiker zelf en de beheerder van die organisatie kunnen haar wijzigen. Wie het e-mailadres van de contactpersoon ziet, ziet ook zijn functie ([Organisatie 70](organisatie.md#70-contactpersonen-per-applicatie)) (besluit van de redacteur, 2026-12-16).
- **O24** Elk account logt in met twee factoren, ook een raadpleger; welke factoren, staat in [Niet-functioneel 92](niet-functioneel.md#92-inloggen-met-twee-factoren).

*Continuïteit en inactiviteit*

- **O25** "Een organisatie is zelf verantwoordelijk voor continuïteit van het beheer, bijvoorbeeld bij vertrek of afwezigheid van een beheerder." ([document §3.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-78-collegas-toegang-geven-aanvullend))
- **O26** "Langdurige inactiviteit leidt niet automatisch tot het intrekken van rechten." ([document §10](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#inactiviteit-en-logging-aanvullend))
- **O27** "De beheerder kan voor gebruikers van de eigen organisatie de laatste inlog zien." ([document §10](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#inactiviteit-en-logging-aanvullend))
- **O28** Naast de laatste inlog van het account ziet de beheerder de laatste activiteit van de accountkoppeling: wanneer de gebruiker het laatst met de eigen organisatie als actieve organisatie werkte.
- **O29** De laatste beheerdersrol van een organisatie kan niet worden ingetrokken. Is er toch geen beheerder meer, dan wijst de functioneel beheerder een nieuwe aan langs de route van [80](#80-het-eerste-beheeraccount).
- **O30** "De organisatie bepaalt zelf of bestaande rechten moeten worden aangepast of ingetrokken." ([document §3.5](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#inactiviteit-en-logging-aanvullend))

*Intrekken*

- **O31** "Een beheerder kan rechten van een gebruiker direct intrekken." ([document §3.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#intrekken-aanvullend-pve-78))
- **O32** "Een beheerder kan de rechten of de organisatiekoppeling van een gebruiker voor de eigen organisatie direct verwijderen. Vanaf dat moment mag de gebruiker geen handelingen meer uitvoeren waarvoor die rechten nodig waren." ([document §7.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#intrekken-aanvullend-pve-78))
- **O33** "Het intrekken van rechten werkt direct, ook binnen een bestaande sessie." ([document §10](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#intrekken-aanvullend-pve-78))
- **O34** "Het intrekken van één rol laat alleen de overige, nog geldige rechten bestaan." ([document §7.2](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#intrekken-aanvullend-pve-78))
- **O35** "Verwijdering van een organisatiekoppeling laat de rechten bij andere organisaties intact." ([document §10](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#intrekken-aanvullend-pve-78)) Voorbeeld: "een gebruiker beheert gemeente A, gemeente B en samenwerking C. De beheerder van gemeente A trekt de toegang tot A in. De gebruiker kan daarna nog werken voor B en C, volgens de daar toegekende rechten" ([document §7.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#intrekken-aanvullend-pve-78)).
- **O36** Trekt een beheerder een accountkoppeling met de eigen organisatie in, dan waarschuwt de catalogus vooraf en noemt hij waar het account voor die organisatie contactpersoon is; na bevestiging vervallen die rollen (R9).
- **O37** Een applicatie, dienst of gebruik waarvan de contactpersoon vervalt, is een object zonder contactpersoon, zoals een dat er nooit een had ([Aanbod 3](aanbod.md#3-contactpersoon-per-applicatie)); er is geen terugval. Wat vervalt, ziet alleen de organisatie zelf, bij de waarschuwing (besluit van de redacteur, 2026-12-12).
- **O38** De laatste contactpersoon van een organisatie kan niet worden ingetrokken zonder opvolger.
- **O39** "Het verwijderen van organisatierechten is een andere handeling dan het verwijderen of blokkeren van het gehele account." ([document §7.2](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#intrekken-aanvullend-pve-78))
- **O40** De functioneel beheerder blokkeert (accountstatus geblokkeerd) en verwijdert accounts; een gebruiker kan zijn eigen account verwijderen.

*Eigen gegevens*

- **O41** Naam en e-mailadres beheert de gebruiker zelf; een nieuw e-mailadres geldt pas na bevestiging. Een contactpersoon maakt zijn voornaam en achternaam niet leeg (R8). Een beheerder beheert alleen de accountkoppeling en de gebruikersrollen bij de eigen organisatie.

*Logging*

- **O42** "Wijzigingen in gebruikersrechten worden gelogd." ([document §8](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#inactiviteit-en-logging-aanvullend))
- **O43** "Toekenning, wijziging en intrekking van rollen en organisatiekoppelingen zijn herleidbaar in de logging." ([document §10](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#inactiviteit-en-logging-aanvullend))
- **O44** De logging legt per gebeurtenis vast ([document §8](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#inactiviteit-en-logging-aanvullend)):
  - **O45** "Gebruiker toegevoegd aan organisatie": "Tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie en toegekende rollen."
  - **O46** "Rol toegekend of gewijzigd": "Tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie, oude en nieuwe rollen."
  - **O47** "Rol of organisatiekoppeling ingetrokken": "Tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie en ingetrokken rechten."
  - **O48** "Eerste beheeraccount aangemaakt of gefiatteerd": "Tijdstip, uitvoerende functioneel beheerder, betrokken gebruiker en organisatie."
- **O49** "Bewaar de herleidbaarheid van een wijziging ook nadat de bijbehorende organisatiekoppeling is verwijderd." ([document §8](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#inactiviteit-en-logging-aanvullend))
- **O50** De functioneel beheerder raadpleegt alle logging van rechten, een beheerder die van de eigen organisatie.
- **O51** De logging van rechten is een deel van de audit-logging van [Niet-functioneel 90](niet-functioneel.md#90-logging-van-activiteiten).

**Conflicten**

Geen.

**Open vragen**

Geen.

### 79 Gebruikersrollen en rechten

| Kenmerk | Waarde |
|---|---|
| PvE 79 | "Als functioneel beheerder wil ik dat er meerdere type gebruikersrollen komen met bijbehorende rechten, zodat ieder in zijn rol de juiste werkzaamheden kan uitvoeren (zie ook informatiemodel voorzieningencatalogus)." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De catalogus kent vijf gebruikersrollen met elk hun rechten, en de toegang van de bezoeker zonder rol, volgens de autorisatiematrix van deze eis, met per recht een reikwijdte. Organisatiegebonden rollen (aanbod-beheerder, gebruik-beheerder, gebruik-raadpleger) worden per organisatie toegekend; voorzieningsbrede rollen (functioneel beheerder, VNG-raadpleger) worden toegekend in een accountkoppeling met VNG, een koepelorganisatie, en gelden in de hele catalogus. Drie onderscheidingen bepalen samen wat iemand mag: de soort organisatie de inzage, de deelname de functie, de gebruikersrol de rechten binnen de organisatie. |
| Informatiemodel | Gebruikersaccount, Accountkoppeling met Gebruikersrol (de vijf rollen: [GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)), Organisatie met soort organisatie, Aanbieder, Afnemer ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — beheer (autorisatie); niet-functioneel — beveiliging |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §1, §2, §3.3, §9, §11, §12; [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md); [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) |

**Acceptatiecriteria**

*Rollen*

- **O1** Er zijn meerdere typen gebruikersrollen met bijbehorende rechten, zodat ieder in zijn rol de juiste werkzaamheden kan uitvoeren ([PvE 79](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** De rollen zijn aanbod-beheerder, gebruik-beheerder, gebruik-raadpleger, functioneel beheerder en VNG-raadpleger, met de betekenis uit [Begrippen](../informatiemodel%20en%20begrippen/begrippen.md); de bezoeker is geen rol, maar de toegang zonder rol, zonder account (besluit van de redacteur, 2026-12-02, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)). Het document noemt de bezoeker als rol ([document §2](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-79-rollen-en-rechten-aanvullend)); de aanbod-raadpleger van het PvE is de bezoeker: "Bezoeker (was aanbod-raadpleger)" ([document §12](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)).
- **O3** Een gebruikersrol wordt toegekend in de accountkoppeling, niet aan het account; zo ook in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-toegangsbeveiliging). Dat maakt verschillende rollen bij verschillende organisaties mogelijk ([83](#83-meerdere-organisaties-met-één-account)).
- **O4** CISO en IBD-beheerder, die het PvE noemt (PvE 50, 52, 59, 92) en het Archi-model deels (CISO), zijn nu geen rol; ze komen bij het uitwerken van de IBD-wensen ([todo](../../todo.md), Doorgeschoven).
- **O5** "Organisatiegebonden rollen worden per organisatie toegekend." ([document §9](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-79-rollen-en-rechten-aanvullend))
- **O6** "Rollen worden per organisatie toegekend. Rechten bij organisatie A geven geen bewerkrechten bij organisatie B." ([document §3.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-79-rollen-en-rechten-aanvullend))
- **O7** Aanbod-beheerder, gebruik-beheerder en gebruik-raadpleger zijn organisatiegebonden ([document §3.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-81-gekoppeld-aan-een-organisatie-bestaand-verduidelijkt)); functioneel beheerder en VNG-raadpleger zijn voorzieningsbreed: hun rechten gelden in de hele catalogus, ze bestaan alleen in een accountkoppeling met een organisatie van type Koepelorganisatie (VNG), en alleen een functioneel beheerder kent ze toe (besluit van de redacteur, 2026-12-02, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)); het document liet ze zonder organisatie.

*Wat iemand mag*

- **O8** De soort organisatie bepaalt welke gegevens een gebruiker mag inzien, de deelname welke functie zijn organisatie vervult, de gebruikersrol welke rechten hij binnen de organisatie heeft ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie), besluit van de redacteur 2026-12-01). De regels voor de inzage in het gebruik staan bij [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik), de afscherming voor aanbieders bij [84](#84-afscherming-voor-aanbieders).
- **O9** Gebruik-beheerder en gebruik-raadpleger bestaan alleen bij een organisatie als afnemer, een gemeente of samenwerking *(afgeleid: alleen een afnemer registreert gebruik, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie), R1)*; de aanbod-beheerder alleen bij een organisatie als aanbieder.

*Autorisatiematrix*

- **O10** "De autorisatiematrix vormt de basis voor de rechten per rol." ([document §1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-79-rollen-en-rechten-aanvullend)) De rechten per gebruikersrol en de toegang van de bezoeker staan in de matrix hieronder: per functionaliteit *Ja* met een reikwijdte, of *Nee*. De kolom *Eisen* noemt de eisen waarvoor een regel geldt; de criteria bij die eisen werken de reikwijdte uit.
- **O11** Deze matrix vervangt die van het document (§12, de matrix van GitHub uit 2025), net als deze specificatie het document vervangt (besluit van de redacteur, 2026-12-03). Ze wijkt op deze punten af van §12. Waar §12 het PvE tegenspreekt, gaat het PvE voor (besluit van de redacteur, 2026-12-02): raadplegen van het aanbod, ook via de API, en van de GEMMA-concepten door iedereen; statistieken voor de VNG-raadpleger en de bezoeker; filteren van het eigen applicatieoverzicht door de gebruik-raadpleger; raadplegen van het gebruik door de VNG-raadpleger; plotten door de bezoeker; het overzicht van aanbieders voor iedereen en dat van afnemers voor de gebruik-raadpleger. Dezelfde regel geeft de gebruik-raadpleger het exporteren van zijn applicatieoverzicht (PvE 31) en de aanbod-beheerder het voorstellen van een gebruik (PvE 8). Waar §12 een besluit van de redacteur tegenspreekt, geldt het besluit: de aanbod-beheerder registreert de koppelingen die hij aanbiedt ([Gebruik 40](gebruik.md#40-koppelingen-registreren)), en de gebruik-beheerder registreert een ontbrekende aanbieder ([Organisatie 67](organisatie.md#67-een-ontbrekende-aanbieder-registreren)) en een ontbrekende applicatie ([Aanbod 10](aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder)). Reikwijdten waarover §12 zweeg of afweek (besluiten van de redacteur, 2026-12-03): de aanbod-beheerder beheert de eigen organisatie, niet het eigen aanbod; de functioneel beheerder heeft overal *alles*, zonder interne gegevens; bij *Exporteren ArchiMate* exporteert ieder wat hij mag inzien, zoals bij plotten.
- **O12** *Eigen organisatie* is de actieve organisatie ([83](#83-meerdere-organisaties-met-één-account)); *eigen aanbod* is wat de eigen organisatie aanbiedt; *alles* is de hele catalogus. *Interne gegevens* zijn de interne notitie, de IBP-risicoanalyse en de interne documenten van een gebruik: die ziet alleen de eigen organisatie ([Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties)).
- **O13** Een accountkoppeling heeft één of meer gebruikersrollen ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging), Gebruikersrol); de gebruiker heeft bij die organisatie de rechten van al die rollen samen, per regel van de matrix de ruimste reikwijdte. Zo is een medewerker van een gemeente die ook aanbieder is, aanbod-beheerder en gebruik-beheerder tegelijk. Met meer accountkoppelingen gelden de rollen van de actieve organisatie, niet die van de andere ([83](#83-meerdere-organisaties-met-één-account)) (besluit van de redacteur, 2026-12-03).
- **O14** Niet in de matrix (besluit van de redacteur, 2026-12-03): [Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) en de wensen [Aanbod 13](aanbod.md#13-importeren-uit-een-spreadsheet), [18](aanbod.md#18-dienstverleners-beoordelen), [Gebruik 43](gebruik.md#43-advies-met-ai-over-het-eigen-landschap) en [46](gebruik.md#46-applicaties-beoordelen).

| Functionaliteit | Eisen | Aanbod-beheerder | Gebruik-beheerder | Gebruik-raadpleger | Functioneel beheerder | VNG-raadpleger | Bezoeker |
|---|---|---|---|---|---|---|---|
| Beheren gebruikers en rollen | 78–83 | Ja (eigen organisatie) | Ja (eigen organisatie) | Nee | Ja (alles) | Nee | Nee |
| Impersonatie | [85](#85-voordoen-als-een-ander-account) | Nee | Nee | Nee | Ja (elk ander account, met alleen de rechten van dat account) | Nee | Nee |
| Beheren configuratie | [Beheren content en configuratie](beheren-content-en-configuratie.md) 22, 23, 25–27 | Nee | Nee | Nee | Ja (alles) | Nee | Nee |
| Beheren content | [Beheren content en configuratie](beheren-content-en-configuratie.md) 24 | Nee | Nee | Nee | Ja (alles) | Nee | Nee |
| Beheren organisaties | [Organisatie](organisatie.md) 63–67 | Ja (eigen organisatie; een ontbrekende aanbieder registreren) | Ja (eigen organisatie; een ontbrekende aanbieder registreren) | Nee | Ja (alles) | Nee | Nee |
| Registreren extra organisatie-informatie | [Organisatie](organisatie.md) 70, 71 | Ja (eigen organisatie) | Ja (eigen organisatie) | Nee | Ja (alles) | Nee | Nee |
| Ontsluiten organisaties: aanbieders | [Organisatie 68](organisatie.md#68-overzicht-van-aanbieders) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (wat publiek is) |
| Ontsluiten organisaties: afnemers | [Organisatie 69](organisatie.md#69-overzicht-van-afnemers) | Nee (wel de afnemers van het eigen aanbod) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (alles) | Nee |
| Registreren gebruikte pakketten | [Gebruik](gebruik.md) 35–39, 15, 17, 44; [Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren) | Ja (een gebruik voorstellen aan een afnemer van het eigen aanbod, of van een koppeling met een eigen applicatie of intermediair) | Ja (eigen organisatie; een samenwerking ook voor haar deelnemers) | Nee | Ja (alles, zonder interne gegevens) | Nee | Nee |
| Registreren koppelingen | [Gebruik](gebruik.md) 40, 41 | Ja (een ondersteuningsniveau geven over een koppeling met een eigen applicatie of intermediair, met de aansluitingen, en zo'n koppeling opvoeren; de gegevens bijhouden waar zijn organisatie registratiebeheerder is) | Ja (eigen organisatie: koppelingen die zij gebruikt, met standaard, protocol en maatwerk van het eigen gebruik; de gegevens bijhouden waar zij registratiebeheerder is) | Nee | Ja (alles, zonder interne gegevens) | Nee | Nee |
| Tonen statistieken gebruik | [Aanbod 20](aanbod.md#20-statistieken); [Gebruik](gebruik.md) 42 | Ja (eigen aanbod, met de afnemers) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (landelijke aantallen, zonder gemeente-specifieke informatie) |
| Filteren pakketoverzicht | [Gebruik 31](gebruik.md#31-het-eigen-applicatieoverzicht-filteren) | Nee | Ja (eigen applicatieoverzicht) | Ja (eigen applicatieoverzicht) | Ja (alles, zonder interne gegevens) | Nee | Nee |
| Raadplegen gebruik | [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik), 33, 34, 37, 45 | Nee (wel welke afnemers het eigen aanbod gebruiken) | Ja (alles, zonder interne gegevens van andere organisaties) | Ja (alles, zonder interne gegevens van andere organisaties) | Ja (alles, zonder interne gegevens) | Ja (alles, met de contractinformatie, zonder interne gegevens) | Nee (wel het aantal afnemers van een applicatie) |
| Gebruik exporteren | [Aanbod](aanbod.md) 12a; [Gebruik 31](gebruik.md#31-het-eigen-applicatieoverzicht-filteren) | Nee | Ja (eigen organisatie) | Ja (eigen applicatieoverzicht) | Ja (alles, zonder interne gegevens) | Nee | Nee |
| Registreren aangeboden pakketten | [Aanbod](aanbod.md) 2–7, 9, 10, 14, 16, 19 | Ja (eigen aanbod, ook niet meer leverbaar maken, en verwijderen als niets ernaar verwijst; diensten ook voor applicaties en koppelingen van anderen; een ontbrekende applicatie namens een andere aanbieder) | Ja (een ontbrekende applicatie namens een aanbieder) | Nee | Ja (alles) | Nee | Nee |
| Aanbod exporteren | [Aanbod](aanbod.md) 12a | Ja (eigen organisatie) | Ja (eigen organisatie) | Nee | Ja (alles) | Nee | Nee |
| Raadplegen aanbod | [Aanbod](aanbod.md) 1, 11, 12, 21 | Ja (wat publiek is, en wat afnemers en derden over het eigen aanbod registreerden) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (wat publiek is) |
| Plotten op views | [Referentiearchitectuur 77](referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view) | Ja (portfolio's) | Ja (applicatieoverzichten die hij mag inzien, portfolio's) | Ja (applicatieoverzichten die hij mag inzien, portfolio's) | Ja (alles) | Ja (applicatieoverzichten die hij mag inzien, portfolio's) | Ja (portfolio's) |
| Importeren ArchiMate | [Referentiearchitectuur](referentiearchitectuur.md) 73 | Nee | Nee | Nee | Ja (alles) | Nee | Nee |
| Ontsluiten architectuur concepten | [Referentiearchitectuur 74](referentiearchitectuur.md#74-gemma-concepten-ontsluiten), 75, 76 | Ja (alles) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (alles) |
| Exporteren ArchiMate | [Referentiearchitectuur 72](referentiearchitectuur.md#72-applicatieoverzicht-exporteren-als-ameff-bestand) | Ja (portfolio van de eigen organisatie) | Ja (applicatieoverzichten die hij mag inzien) | Ja (applicatieoverzichten die hij mag inzien) | Ja (alles) | Ja (applicatieoverzichten die hij mag inzien) | Nee |
| Raadplegen aanbod API | [API 104](api.md#104-het-aanbod-lezen-via-een-publieke-api) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (alles) | Ja (wat publiek is) |
| Raadplegen gebruik API | [API 105](api.md#105-het-gebruik-lezen-via-een-besloten-api) | Nee (wel welke afnemers het eigen aanbod gebruiken) | Ja (alles, zonder interne gegevens van andere organisaties) | Ja (alles, zonder interne gegevens van andere organisaties) | Ja (alles, zonder interne gegevens) | Ja (alles, met de contractinformatie, zonder interne gegevens) | Nee |
| Registreren aanbod API | [API 106](api.md#106-aanbod-registreren-via-een-besloten-api) | Ja (zoals *Registreren aangeboden pakketten* en, voor zijn ondersteuningsniveaus en de koppelingen die hij opvoert, *Registreren koppelingen*) | Ja (zoals *Registreren aangeboden pakketten*: een ontbrekende applicatie namens een aanbieder) | Nee | Ja (alles) | Nee | Nee |
| Registreren gebruik API | [API 107](api.md#107-gebruik-registreren-via-een-besloten-api) | Ja (zoals *Registreren gebruikte pakketten* en *Registreren koppelingen*) | Ja (zoals *Registreren gebruikte pakketten* en *Registreren koppelingen*) | Nee | Ja (alles, zonder interne gegevens) | Nee | Nee |
| Database toegang informatietool | 62 (Management informatie, overgeslagen) | Nee | Nee | Nee | Ja (alles) | Nee | Nee |

- **O15** Welk aanbod iemand ziet: zie de tabel hieronder; welke contactgegevens zichtbaar zijn: zie [Organisatie 68](organisatie.md#68-overzicht-van-aanbieders). Een nieuwe organisatie aanmelden: zie [Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden). Wie een organisatie ziet die Ter beoordeling of Inactief is: zie [Organisatie 64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren); ook een VNG-raadpleger ziet een organisatie Ter beoordeling niet (besluit van de redacteur, 2026-12-16).
- **O16** Een externe toepassing heeft geen eigen kolom. Via de publieke API heeft zij de toegang van de bezoeker ([API 104](api.md#104-het-aanbod-lezen-via-een-publieke-api)). Via een besloten API werkt zij namens een organisatie, met de rechten van de gebruikersrol waarmee zij toegang kreeg: dezelfde regels als in het scherm *(afgeleid: de API ziet wat de organisatie in het scherm ziet, [105](api.md#105-het-gebruik-lezen-via-een-besloten-api), en registreert zoals in het scherm, [106](api.md#106-aanbod-registreren-via-een-besloten-api), [107](api.md#107-gebruik-registreren-via-een-besloten-api))*. Wie haar die toegang geeft en hoe zij zich aanmeldt, is nog niet besloten (Open vragen).

*Wie ziet welk aanbod*

Aanbod is software, een koppeling of een dienst; wie de gegevens bijhoudt, is de registratiebeheerder ([Begrippen](../informatiemodel%20en%20begrippen/begrippen.md#aanbod)).

| Gegeven in de catalogus | Bezoeker | Aanbieder (ingelogd) | Afnemer (ingelogd) |
|---|---|---|---|
| Aanbod waarvan de aanbieder de gegevens bijhoudt | Ja | Ja | Ja |
| Aanbod waarvan een derde de gegevens bijhoudt | Nee | Alleen eigen aanbod | Ja |
| Aanbod waarvan VNG de gegevens bijhoudt | Nee | Alleen eigen aanbod | Ja |
| Koppeling waarvan een afnemer de gegevens bijhoudt | Nee | Alleen met een eigen applicatie of intermediair | Ja |
| Aanbod van de aanbieder dat zonder verplicht gegeven binnenkwam via de API ([API 106](api.md#106-aanbod-registreren-via-een-besloten-api)) | Nee | Alleen eigen aanbod | Nee |
| Naam van de organisatie die het aanbod registreerde | Nee | Nee | Ja |
| Aantal afnemers van het aanbod | Ja | Ja | Ja |
| Namen van de afnemers van het aanbod | Nee | Alleen bij eigen aanbod | Ja |

- **O17** Aanbod waarvan de aanbieder de gegevens bijhoudt, is formeel aanbod en publiek. Wat afnemers en derden registreren, is kennis die afnemers delen: niet publiek, en een aanbieder ziet daarvan alleen wat over zijn eigen aanbod gaat. Dat geldt voor handmatig opvoeren, de migratie en de API's gelijk (besluit van de redacteur, 2026-12-13).
- **O18** Onvolledig aanbod van de aanbieder dat via de API binnenkwam, wordt pas gedeeld als het is aangevuld; gemigreerd aanbod van de aanbieder blijft publiek, ook als het onvolledig is ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren); besluit van de redacteur, 2026-12-13).
- **O19** De onderste drie rijen gelden voor aanbod dat iemand mag zien. Een aanbieder waarvan een derde of VNG de gegevens bijhoudt, is zelf ook niet publiek.
- **O20** VNG (functioneel beheerder en VNG-raadpleger) ziet wat een afnemer ziet.
- **O21** Aanbieders zien niet welke applicaties afnemers gebruiken ([84](#84-afscherming-voor-aanbieders)). Wie een applicatie registreert, gebruikt haar meestal ook; daarom zien zij de naam van de registrator niet, ook niet bij eigen aanbod en niet na het in beheer nemen.
- **O22** Een koppeling heeft geen eigenaar en valt buiten de tabel ([Gebruik 40](gebruik.md#40-koppelingen-registreren)). Een aangeboden koppeling, waarover een betrokken aanbieder Werkt nu of Onderdeel van het product geeft, ziet iedereen, met de ondersteuningsniveaus. Een koppeling die alleen in gebruik is, ziet een afnemer, en een aanbieder alleen als zij een applicatie of intermediair van hem raakt. Het aantal afnemers van een koppeling ziet wie haar ziet; de namen van de afnemers ziet een aanbieder niet, ook niet bij een koppeling met zijn applicatie, behalve van de afnemers aan wie hij het gebruik zelf voorstelde ([Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren)) (besluiten van de redacteur, 2026-12-12) *(afgeleid voor het aantal: de tabel toont het aantal afnemers van aanbod aan iedereen)*.
- **O23** De tabel geldt ook voor zoekresultaten, filters, exports en API's *(afgeleid: de afscherming geldt voor alles wat de catalogus toont, [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik))*.

**Conflicten**

Geen.

**Open vragen**

- **Toegang voor een externe toepassing.** Wie een externe toepassing toegang geeft tot de besloten API's, namens welke organisatie en met welke gebruikersrol, en hoe zij zich aanmeldt. *Vraag aan de product owner* ([todo](../../todo.md)); zie [API 105](api.md#105-het-gebruik-lezen-via-een-besloten-api).

### 80 Het eerste beheeraccount

| Kenmerk | Waarde |
|---|---|
| PvE 80 | "Als functioneel beheerder wil ik het eerste (beheer)account aanmaken of fiateren voor een organisatie, opdat de relevante gebruikers de juiste toegangsrechten hebben tot de softwarecatalogus" Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder maakt voor een organisatie het eerste account met een beheerdersrol aan, of fiatteert het: bij een aangemelde organisatie het account van de aanmelder, die ook de eerste contactpersoon van de organisatie wordt, bij een organisatie die hij zelf opvoert dat van de contactpersoon van de organisatie. Hij controleert of het e-mailadres van de aanvrager het domein van de website van de organisatie heeft; een afwijking legt hij vast met een reden, en de controle geeft niet vanzelf beheerdersrechten. Daarna voegt de organisatie zelf collega's toe ([78](#78-collegas-toegang-geven)). |
| Informatiemodel | Gebruikersaccount, Accountkoppeling met Gebruikersrol, Organisatie met Contactgegevens (website) ([GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging); [GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — beheer (gebruikers); niet-functioneel — beveiliging |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §3.2, §4.3, §9, §10 |

**Acceptatiecriteria**

- **O1** De functioneel beheerder kan het eerste beheeraccount voor een organisatie aanmaken of fiatteren, zodat de relevante gebruikers de juiste toegangsrechten krijgen ([PvE 80](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** "De functioneel beheerder maakt het eerste beheeraccount voor een organisatie aan of fiatteert dit." ([document §3.2](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-80-eerste-beheeraccount-aanvullend))
- **O3** "Deze eis is een minimale controle; zij geeft de aanvrager niet automatisch beheerdersrechten." ([document §3.2](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-80-eerste-beheeraccount-aanvullend)); en bij een valkuil: "geef nooit automatisch rechten op basis van alleen een e-maildomein" ([document §4.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-80-eerste-beheeraccount-aanvullend)).
- **O4** "Het eerste beheeraccount wordt pas actief met beheerdersrechten na aanmaak of fiattering door functioneel beheer en de afgesproken domeincontrole." ([document §10](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-80-eerste-beheeraccount-aanvullend))
- **O5** "Na goedkeuring kan de organisatie zelf collega's toevoegen en beheren." ([document §3.2](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-80-eerste-beheeraccount-aanvullend)); zie [78](#78-collegas-toegang-geven).
- **O6** De functioneel beheerder kan bij een organisatie die hij opvoert de bijbehorende accounts aanmaken: zie [Organisatie 66](organisatie.md#66-organisaties-opvoeren).
- **O7** De domeincontrole is een signaal voor de functioneel beheerder, geen harde voorwaarde: het e-maildomein van de aanvrager is gelijk aan het domein van de website van de organisatie, of de functioneel beheerder heeft een afwijking met een reden vastgelegd. Aanleiding: een community heeft vaak geen eigen e-maildomein, en medewerkers van een samenwerking hebben soms een adres van een deelnemende gemeente. Het document eist het domein als minimum ("De aanvrager beschikt minimaal over een e-mailadres met het domein van de website van de organisatie.", §3.2); deze specificatie wijkt daarvan af.

*Eerste beheeraccount en registratie van de organisatie*

- **O8** De aanmelder van een organisatie ([Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)) wordt bij het activeren ([Organisatie 64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)), na de domeincontrole, het eerste beheeraccount en de eerste contactpersoon van de organisatie; de e-mail met inloggegevens na goedkeuring (Organisatie 63) is zijn uitnodiging ([78](#78-collegas-toegang-geven)). Heeft zijn e-mailadres al een account, dan krijgt dat account de accountkoppeling, en hij een melding in plaats van een uitnodiging: met een bestaand account kan iemand nog een organisatie aanmelden. Het formulier accepteert zo'n e-mailadres en zegt niet dat het bekend is (besluit van de redacteur, 2026-12-16).
- **O9** Bij een organisatie die de functioneel beheerder opvoert ([Organisatie 66](organisatie.md#66-organisaties-opvoeren)), is het account van de contactpersoon van de organisatie dat hij vastlegt, het eerste beheeraccount.
- **O10** De aanmelder bevestigt zijn e-mailadres na het insturen van de aanmelding ([Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)); tot het activeren komt hij bij zijn registratie via een link, zonder account. Wie de link heeft, ziet de aanmelding; de link vervalt zodra VNG beslist (besluit van de redacteur, 2026-12-16).

**Conflicten**

Geen.

**Open vragen**

Geen.

### 81 Altijd gekoppeld aan een organisatie

| Kenmerk | Waarde |
|---|---|
| PvE 81 | "Als functioneel beheerder wil ik dat aanbod, gebruik-beheerder en gebruik-raadpleger altijd gekoppeld zijn aan een organisatie, zodat duidelijk is waar deze gebruiker van is. Een ongekoppelde gebruiker heeft dezelfde toegang als een bezoeker zonder gebruikersaccount." Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | Een organisatiegebonden rol bestaat alleen in een accountkoppeling met een organisatie, zodat altijd duidelijk is van welke organisatie een gebruiker is. Een account hoort altijd bij een of meer organisaties; is er geen organisatie meer over, dan wordt het account verwijderd. |
| Informatiemodel | Accountkoppeling: Gebruikersaccount *is gekoppeld aan* Organisatie ([GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)); zie [79](#79-gebruikersrollen-en-rechten). |
| Type | Functioneel — autorisatie; niet-functioneel — beveiliging |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §3.3, §7.2, §9, §10 |

**Acceptatiecriteria**

- **O1** Een aanbod-beheerder, gebruik-beheerder en gebruik-raadpleger is altijd gekoppeld aan een organisatie, zodat duidelijk is van welke organisatie hij is ([PvE 81](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** "Aanbod-beheerders, gebruik-beheerders en gebruik-raadplegers zijn gekoppeld aan een organisatie." ([document §3.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-81-gekoppeld-aan-een-organisatie-bestaand-verduidelijkt))
- **O3** Een account is altijd aan minstens één organisatie gekoppeld, en kan aan meer organisaties gekoppeld zijn.
- **O4** Verwijdert de functioneel beheerder een organisatie ([Organisatie 64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)), of wordt VNG registratiebeheerder omdat haar aanbod nog wordt gebruikt, dan vervallen haar accountkoppelingen en worden de accounts verwijderd die daarna geen organisatie meer hebben. De catalogus toont hem vooraf welke accounts dat zijn en vraagt om bevestiging. Een account dat ook aan een andere organisatie is gekoppeld, blijft bestaan.
- **O5** Trekt een beheerder de laatste accountkoppeling van een account in, dan vraagt de catalogus om bevestiging en wordt het account verwijderd *(afgeleid: een account heeft altijd een organisatie)*.
- **O6** Wordt een account verwijderd, door de functioneel beheerder, door de gebruiker zelf of omdat het geen organisatie meer heeft, dan vervallen na een waarschuwing zijn rollen als contactpersoon, zoals bij het intrekken van een accountkoppeling ([78](#78-collegas-toegang-geven)). Verwijdert de functioneel beheerder het account van de laatste contactpersoon van een organisatie die blijft, dan wijst hij eerst een opvolger aan.
- **O7** Verwijdert de laatste contactpersoon van een organisatie zelf zijn account, dan vraagt de catalogus eerst om een opvolger. Is die er niet, dan wordt het account toch verwijderd en krijgt de functioneel beheerder een melding, zodat hij een nieuwe contactpersoon regelt; tot dan heeft de organisatie er geen (besluit van de product owner, 2026-12-15).
- **O8** Ook een functioneel beheerder en een VNG-raadpleger zijn gekoppeld aan een organisatie: VNG, met soort organisatie Koepelorganisatie ([79](#79-gebruikersrollen-en-rechten)).
- **O9** Bij samenvoegen ([Organisatie 65](organisatie.md#65-organisaties-samenvoegen)) gaan de accountkoppelingen, met hun gebruikersrollen, mee naar de organisatie die blijft.
- **O10** Wordt een organisatie Inactief ([Organisatie 64](organisatie.md#64-aanmeldingen-beoordelen-en-activeren)), dan geeft een accountkoppeling met haar geen rechten meer; de accountkoppeling blijft bewaard en geldt weer als de organisatie opnieuw Actief wordt.

**Conflicten**

- **Account zonder organisatie.** PvE 81 en het [document](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-81-gekoppeld-aan-een-organisatie-bestaand-verduidelijkt) (§7.2, §10) geven een account zonder organisatie de toegang van een bezoeker. Besluit: zo'n account bestaat niet (besluit van de product owner, 2026-12-08).

**Open vragen**

Geen.

### 82 Toegang vragen bij een bestaande organisatie

| Kenmerk | Waarde |
|---|---|
| PvE 82 | "Als beheerder wil ik dat nieuwe gebruikers van bestaande organisaties zich kunnen aanmelden bij die organisatie, zodat de beheerder van de organisatie hun aanmelding kan fiatteren. Hierdoor wordt de beheerlast geminimaliseerd, wordt misbruik voorkomen, kunnen aanmeldingen snel worden verwerkt, en wordt de kwaliteit van informatie verbeterd." Rol: Functioneel, aanbod en gebruiks beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband, VNGR. |
| Omschrijving | Een nieuwe gebruiker van een organisatie die al in de catalogus staat, vraagt toegang met een formulier en bevestigt zijn e-mailadres. Een beheerder van die organisatie keurt de aanvraag goed, met een rol, of wijst haar af; de aanvrager hoeft niet te weten wie de beheerder is. Een beheerder kan ook zelf een gebruiker toevoegen ([78](#78-collegas-toegang-geven)). |
| Informatiemodel | Gebruikersaccount ([GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)); Organisatie ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)). |
| Type | Functioneel — beheer (gebruikers) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §4, §9, §11; [#61](../../bronduidingen/issues/61.md) (vervallen) |

**Acceptatiecriteria**

- **O1** "Een nieuwe gebruiker kan per e-mail contact opnemen met de beheerder van de organisatie." ([document §4.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-82-aanmelden-bij-een-organisatie-gewijzigd)); de beheerder voegt hem toe zoals in [78](#78-collegas-toegang-geven).
- **O2** Een nieuwe gebruiker kan ook toegang vragen met een formulier: hij kiest een organisatie en vult zijn naam en e-mailadres in, alle drie verplicht en als verplicht gemarkeerd. Het formulier toont geen contactgegevens van de organisatie of haar beheerders.
- **O3** De aanvrager bevestigt zijn e-mailadres via een bevestigingsmail; pas daarna gaat de aanvraag naar de beheerders.
- **O4** Boven het formulier staan de stappen: invullen en versturen, het e-mailadres bevestigen, de controle door een beheerder, en na goedkeuring toegang *(afgeleid: [aanvraagformulier van GEMMA Online](https://www.gemmaonline.nl/wiki/Speciaal:GebruikerAanvragen), geraadpleegd 2026-12-08)*.
- **O5** De aanvrager kan een toelichting meegeven, niet verplicht, die de beheerder bij de beoordeling ziet *(afgeleid: het veld voor vragen of opmerkingen in het [aanvraagformulier van GEMMA Online](https://www.gemmaonline.nl/wiki/Speciaal:GebruikerAanvragen), geraadpleegd 2026-12-08)*.
- **O6** Het formulier maakt geen account aan: dat ontstaat pas na goedkeuring *(afgeleid: het [aanvraagformulier van GEMMA Online](https://www.gemmaonline.nl/wiki/Speciaal:GebruikerAanvragen), geraadpleegd 2026-12-08, "Als alles in orde is, ontvang je daarna je inloggegevens")*. Anders dan daar kiest de aanvrager geen gebruikersnaam: dat is het e-mailadres ([78](#78-collegas-toegang-geven)).
- **O7** De bescherming tegen spam geldt zoals bij elk publiek formulier: zie [Niet-functioneel 92](niet-functioneel.md#92-inloggen-met-twee-factoren).
- **O8** De aanvraag verschijnt in de werkvoorraad van alle beheerders van de organisatie, en zij krijgen een e-mail: "alle beheerders van de organisatie krijgen een melding; zij kunnen deze melding aan- of uitzetten" ([document §4.2](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-82-aanmelden-bij-een-organisatie-gewijzigd)); de aanvraag blijft dan in de werkvoorraad staan.
- **O9** Een beheerder keurt de aanvraag goed en bepaalt de rol, of wijst haar af. Na goedkeuring volgt de uitnodiging of koppeling van [78](#78-collegas-toegang-geven).
- **O10** Heeft de organisatie geen beheerder, dan gaat de aanvraag naar de functioneel beheerder.
- **O11** "Tot goedkeuring geeft een aanvraag geen aanvullende toegang. Eventuele bestaande rechten voor andere organisaties blijven van toepassing." ([document §4.2](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-82-aanmelden-bij-een-organisatie-gewijzigd))

**Conflicten**

- **Zelf aanmelden.** PvE 82 (baseline, Eis) wil dat nieuwe gebruikers zich bij een bestaande organisatie aanmelden en dat de beheerder dat fiatteert. Een besluitnemer besloot: "Na overleg hebben we besloten dat deze niet nodig is." ([#61](../../bronduidingen/issues/61.md) r5). Het [document](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-82-aanmelden-bij-een-organisatie-gewijzigd) bevestigt alleen de route per e-mail en laat een registratieformulier open (§4.2, §11). Besluit: er komt een formulier, naast de route per e-mail (besluit van de product owner, 2026-12-08).

**Open vragen**

Geen.

### 83 Meerdere organisaties met één account

| Kenmerk | Waarde |
|---|---|
| PvE 83 | "Als gebruik-beheerder wil ik voor meerdere organisaties met één account de pakketoverzichten kunnen bewerken, opdat ik zonder uit -en inloggen kan schakelen tussen organisaties." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Eén account kan aan meerdere organisaties gekoppeld zijn, met per organisatie eigen gebruikersrollen; dat geldt voor elke organisatiegebonden rol, en ook voor een accountkoppeling met een leverancier naast een gemeente. De gebruiker werkt steeds namens één actieve organisatie, ziet welke dat is en wisselt zonder opnieuw in te loggen; wisselen geeft geen extra rechten. |
| Informatiemodel | Accountkoppeling: Gebruikersaccount *is gekoppeld aan* Organisatie, met Gebruikersrol per organisatie ([GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging); [79](#79-gebruikersrollen-en-rechten)). De actieve organisatie is gedrag, geen gegeven. |
| Type | Functioneel — autorisatie; niet-functioneel — bruikbaarheid |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §2, §3.3, §3.4, §5, §9, §10 |

**Acceptatiecriteria**

*Meerdere organisaties*

- **O1** Een gebruik-beheerder kan met één account de applicatieoverzichten van meerdere organisaties bewerken, en schakelt tussen die organisaties zonder uit- en in te loggen ([PvE 83](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** "Eén account kan verschillende rollen bij meerdere organisaties hebben." ([document §10](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend)); dat geldt voor elke organisatiegebonden rol. "Een gebruik-beheerder kan bijvoorbeeld voor meerdere gemeenten en meerdere samenwerkingen werken." ([document §3.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend))
- **O3** Eén account mag gekoppeld zijn aan een leverancier én een gemeente, bijvoorbeeld een ingehuurde consultant; elke organisatie besluit zelf of zij een bestaand account koppelt of een nieuw account aanmaakt ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging), besluit van de redacteur 2026-12-01).

*Actieve organisatie*

- **O4** "De gebruiker werkt steeds namens één actieve organisatie." ([document §3.4](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend))
- **O5** "De actieve organisatie is duidelijk zichtbaar en kan zonder opnieuw inloggen worden gewisseld." ([document §10](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend))
- **O6** "De actieve organisatie bepaalt namens welke organisatie de gebruiker wijzigingen uitvoert." ([document §5](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend))
- **O7** "Het wisselen van organisatie verleent geen aanvullende rechten." ([document §5](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend))
- **O8** "Een wijziging wordt uitsluitend uitgevoerd voor de bedoelde organisatie en binnen de daar toegekende rechten." ([document §10](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend))
- **O9** Wisselen kan alleen naar een organisatie waaraan het account gekoppeld is *(afgeleid: het account bevat "afzonderlijke rollen en rechten per organisatie", §5, en wisselen geeft geen extra rechten)*. Een samenwerking die gebruik registreert voor haar deelnemers, doet dat als organisatie, niet door te wisselen: zie [Gebruik 39](gebruik.md#39-een-samenwerking-registreert-voor-haar-gemeenten).
- **O10** Ook de inzage volgt de actieve organisatie: zie [84](#84-afscherming-voor-aanbieders).

*Bediening*

- **O11** "Toon de naam van de actieve organisatie voortdurend op een herkenbare plek." ([document §5](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend)); getoetst: de naam staat op elk scherm in de kopregel.
- **O12** "Bied een organisatiekiezer met uitsluitend organisaties waaraan het account is gekoppeld." ([document §5](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend)); wisselen kost hoogstens twee handelingen.
- **O13** "Toon waar nodig de rol bij de geselecteerde organisatie." ([document §5](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend))
- **O14** "Handel niet-opgeslagen wijzigingen af voordat de gebruiker van organisatie wisselt." ([document §5](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend))
- **O15** "Toon bij het raadplegen van een andere gemeente duidelijk van welke organisatie de gegevens zijn en dat deze niet namens die gemeente worden bewerkt." ([document §5](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-83-meerdere-organisaties-met-één-account-aanvullend))

**Conflicten**

Geen.

**Open vragen**

Geen.

### 84 Afscherming voor aanbieders

| Kenmerk | Waarde |
|---|---|
| PvE 84 | "Als gebruik-beheerder willen we dat aanbieders van pakketten en/of diensten onze applicatielandschappen en koppelingen niet zien, om aquisitie tegen te gaan en op advies van de informatiebeveilgingsdienst." Rol: Gebruik-beheerder; organisatie: Gemeente, Samenwerkingsverband. |
| Omschrijving | Een gebruiker die werkt voor een leverancier of community ziet de applicatielandschappen en koppelingen van gemeenten en samenwerkingen niet; wel ziet een aanbieder welke afnemers zijn eigen aanbod gebruiken. Een gemeente of samenwerking die ook aanbieder is, of deelneemt aan een community die aanbiedt, houdt de inzage van een gemeente; daaraan ontleent een leverancier of community geen inzage. De regels voor de inzage in het gebruik staan in [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik). |
| Informatiemodel | Organisatie met soort organisatie, Aanbieder, Afnemer ([GIV-Gemeenten, Organisatie](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)); Gebruik en Koppeling ([GIV-Gemeenten, Gebruik](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik); [GIV-Gemeenten, Aanbod](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)). |
| Type | Niet-functioneel — beveiliging (inzage) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §6, §9, §10; [#105](../../bronduidingen/issues/105.md) (goedgekeurd) |

**Acceptatiecriteria**

- **O1** Aanbieders van applicaties en diensten zien de applicatielandschappen en koppelingen van gemeenten en samenwerkingen niet, om acquisitie tegen te gaan ([PvE 84](../../bronduidingen/documenten/pve-bijlage-1-2.md)); wat een aanbieder wel ziet, staat hieronder.
- **O2** Een accountkoppeling met een leverancier of community geeft geen toegang tot gemeentelijke applicatielandschappen ([Begrippen](../informatiemodel%20en%20begrippen/begrippen.md), besluit van de redacteur 2026-12-01). Het document spreekt van een *leveranciersrol*: "Een leveranciersrol verleent geen toegang tot gemeentelijke applicatielandschappen." (§10); deze specificatie volgt de soort organisatie.
- **O3** "Een gemeente of samenwerking kan zelf ook aanbieder zijn." ([document §6.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd)); een accountkoppeling met zo'n organisatie houdt de inzage van een gemeente of samenwerking ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)).
- **O4** Het optreden als aanbieder, of het deelnemen aan een community of samenwerking die als aanbieder optreedt, geeft op zichzelf geen toegang tot gemeentelijke applicatielandschappen ([document §6.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd), met "community of samenwerking" waar het document "community of stichting" schrijft; stichting is een rechtsvorm, [Begrippen](../informatiemodel%20en%20begrippen/begrippen.md)).
- **O5** "De combinatie van gemeentelijke betrokkenheid en aanbodbeheer is uitsluitend bedoeld voor deze situaties. Dit is geen algemene mogelijkheid voor commerciële leveranciers om gemeentelijke gebruiksrechten te krijgen." ([document §6.1](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd)) Een gemeente die een account van een leverancier aan zich koppelt (een ingehuurde consultant, [83](#83-meerdere-organisaties-met-één-account)), geeft dat account haar inzage via haar eigen koppeling, alleen zolang het namens haar werkt, en op haar eigen verantwoordelijkheid.
- **O6** Een aanbieder ziet niet welke organisatie het aanbod registreerde: zie de tabel in [79](#79-gebruikersrollen-en-rechten).
- **O7** Een aanbieder ziet per eigen applicatie en dienst welke afnemers die gebruiken, en van een koppeling met zijn applicatie niet wie haar gebruikt, behalve de afnemers aan wie hij het gebruik zelf voorstelde ([Gebruik 40](gebruik.md#40-koppelingen-registreren); [Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren)): "Aanbieders zien het totaal aantal gemeenten en/of samenwerkingen die de applicatie hebben opgevoerd en kunnen door erop te klikken de gemeenten/samenwerkingen zien. Verdere informatie over het applicatielandschap is niet beschikbaar over het applicatieschap van de afnemers." ([document §6.3](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd)); zie [Aanbod 8](aanbod.md#8-afnemers-van-een-applicatie-registreren).
- **O8** De inzage volgt de actieve organisatie ([83](#83-meerdere-organisaties-met-één-account)): wie namens een leverancier of community werkt, ziet geen gemeentegegevens, ook als zijn account ook aan een gemeente of samenwerking gekoppeld is; na wisselen naar die gemeente of samenwerking ziet hij ze wel. Zo werkt niemand namens een leverancier met gemeentegegevens in beeld, zoals het document vraagt: "Alleen de actieve organisatie wisselen mag geen onbedoelde toegang opleveren." ([document §6.2](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md#pve-84-afscherming-voor-aanbieders-gewijzigd))
- **O9** Gemeenten en samenwerkingen zien alles van elkaars gebruik, met de uitzonderingen van [Gebruik 36 en 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties); de afscherming geldt ook voor exports en API's: zie [Gebruik 32](gebruik.md#32-zoeken-en-filteren-in-al-het-gebruik).

**Conflicten**

Geen. Dat een aanbieder de namen van zijn afnemers ziet (document §6.1, §6.3), verruimt PvE 84 en PvE 20; de redacteur besliste het (2026-12-01, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)).

**Open vragen**

Geen.

## Toegangsbeveiliging wensen

### 85 Voordoen als een ander account

| Kenmerk | Waarde |
|---|---|
| PvE 85 | "Als functioneel beheerder wil ik me kunnen voordoen als een ander account, opdat ik ondersteuning kan bieden aan een organisatie, zonder te hoeven uit -en in te loggen. (Impersonation)" Rol: Functioneel beheerder; organisatie: VNGR. |
| Omschrijving | De functioneel beheerder doet zich voor als een ander account, om een organisatie te ondersteunen zonder uit- en in te loggen, met alleen de rechten van dat account; de logging legt beide accounts vast, en de organisatie ziet achteraf dat er is meegekeken. Dat is iets anders dan wisselen van organisatie ([83](#83-meerdere-organisaties-met-één-account)). |
| Informatiemodel | Gebruikersaccount ([GIV-Gemeenten, Toegangsbeveiliging](../informatiemodel%20en%20begrippen/giv-gemeenten.md#toegangsbeveiliging)). |
| Type | Functioneel — beheer (ondersteuning) |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | PvE 85 ([bronduiding van het PvE](../../bronduidingen/documenten/pve-bijlage-1-2.md)) |

**Acceptatiecriteria**

- **O1** Een functioneel beheerder kan zich voordoen als een ander account, om een organisatie te ondersteunen zonder uit- en in te loggen ([PvE 85](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- **O2** Bij impersonatie heeft de functioneel beheerder alleen de rechten van het nagebootste account.
- **O3** De logging legt bij elke handeling beide accounts vast: de functioneel beheerder en het nagebootste account.
- **O4** De organisatie van het nagebootste account ziet achteraf dat er is meegekeken.

**Conflicten**

Geen.

**Open vragen**

Geen.

## Wijzigingen

| Datum | Eis | Wijziging | Reden |
|---|---|---|---|
| 2026-12-16 | [78](#78-collegas-toegang-geven) | De functie hoort niet meer bij een gebruiker, maar bij een contactpersoon, per organisatie en niet verplicht (O18 is vervallen); de gebruiker zelf en de beheerder van de organisatie wijzigen haar. De functioneel beheerder ziet de verstuurde uitnodigingen. | [Testbevindingen Organisatie, testronde 1](../../testbevindingen/organisatie-testronde-1-feedback.md); besluiten van de redacteur, 2026-12-16. |
| 2026-12-16 | [79](#79-gebruikersrollen-en-rechten), [80](#80-het-eerste-beheeraccount) | Een VNG-raadpleger ziet geen organisatie Ter beoordeling. Met een bestaand account kan iemand nog een organisatie aanmelden, en het formulier zegt niet dat het adres bekend is. De link naar een aanmelding werkt voor wie haar heeft, tot VNG beslist. | [Testbevindingen Organisatie, testronde 1](../../testbevindingen/organisatie-testronde-1-feedback.md); besluiten van de redacteur, 2026-12-16. |
| 2026-12-15 | [81](#81-altijd-gekoppeld-aan-een-organisatie) | De laatste contactpersoon van een organisatie kan zijn eigen account verwijderen zonder opvolger; de functioneel beheerder krijgt dan een melding. De open vraag vervalt. | Wie vertrekt, moet zijn gegevens kunnen laten verwijderen. Besluit van de product owner, 2026-12-15. |
| 2026-12-15 | [78](#78-collegas-toegang-geven) | Het formulier zegt bij een contactpersoon van een aanbieder dat zijn naam publiek zichtbaar is en zijn contactgegevens gedeeld worden met gemeenten, samenwerkingen en VNG. | Besluit van de product owner, 2026-12-15 ([Organisatie 70](organisatie.md#70-contactpersonen-per-applicatie)). |
| 2026-12-14 | 78–84 | Termen van het GIV-Gemeenten: soort organisatie en Gebruikersaccount. Geen wijziging van de inhoud. | Besluiten van de redacteur, 2026-12-10 tot en met 2026-12-13. |
| 2026-12-14 | [78](#78-collegas-toegang-geven), [79](#79-gebruikersrollen-en-rechten), [80](#80-het-eerste-beheeraccount), [81](#81-altijd-gekoppeld-aan-een-organisatie) | Aanspreekpunt en contactpersoon zijn één rol, Contactpersoon: een account van de eigen organisatie, met een naam die niet leeg kan, zichtbaar zoals datgene waarvoor hij contactpersoon is (R8, R9, R19). Bij het intrekken van een accountkoppeling of het verwijderen van een account vervallen zijn rollen na een waarschuwing; de laatste contactpersoon gaat niet weg zonder opvolger (bij 81 een vraag aan de product owner). De aanmelder wordt bij het activeren ook de eerste contactpersoon. | Een contactpersoon is een rol van een gebruikersaccount namens een organisatie. Besluiten van de redacteur, 2026-12-12 en 2026-12-13 ([plan impact GIV-Gemeenten](../../werkwijze/plannen/2026-12-12-impact-giv-gemeenten-op-de-eisen.md)). |
| 2026-12-14 | [79](#79-gebruikersrollen-en-rechten), [84](#84-afscherming-voor-aanbieders) | Een koppeling heeft geen eigenaar. De aanbod-beheerder geeft een ondersteuningsniveau over een koppeling met een eigen applicatie of intermediair en legt de aansluitingen vast; de gebruik-beheerder legt standaard, protocol en maatwerk vast bij het eigen gebruik en registreert geen concept namens een aanbieder. Een aanbieder ziet de koppelingen met zijn applicaties, maar niet welke afnemers ze gebruiken, behalve die aan wie hij het gebruik zelf voorstelde; aanbod dat een derde of VNG bijhoudt en koppelingen die een afnemer bijhoudt, ziet hij alleen als het over zijn eigen aanbod gaat, en onvolledig aanbod via de API pas na aanvullen. | Een koppeling is gedeelde kennis; onderscheid tussen formeel aanbod en kennis die afnemers delen, voor handmatig opvoeren, migratie en API's gelijk. Besluiten van de redacteur, 2026-12-12 en 2026-12-13 ([Gebruik 40](gebruik.md#40-koppelingen-registreren); [GIV-Gemeenten, Wijzigingen](../informatiemodel%20en%20begrippen/giv-gemeenten.md#wijzigingen)). |
