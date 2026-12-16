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

- [C1 Gebruiker toevoegen](#c1-gebruiker-toevoegen)
- [C2 Account activeren](#c2-account-activeren)
- [C3 Gebruikers van de eigen organisatie bekijken](#c3-gebruikers-van-de-eigen-organisatie-bekijken)
- [C4 Contactpersoon kiezen](#c4-contactpersoon-kiezen)
- [C5 Functie vastleggen](#c5-functie-vastleggen)
- [C6 Eigen gegevens wijzigen](#c6-eigen-gegevens-wijzigen)
- [C7 Rollen wijzigen](#c7-rollen-wijzigen)
- [C20 Accountkoppeling intrekken](#c20-accountkoppeling-intrekken)
- [C21 Account blokkeren](#c21-account-blokkeren)
- [C22 Account verwijderen](#c22-account-verwijderen)
- [C23 Eigen account verwijderen](#c23-eigen-account-verwijderen)
- [C24 Beheerder aanwijzen](#c24-beheerder-aanwijzen)
- [C25 Logging van rechten raadplegen](#c25-logging-van-rechten-raadplegen)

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

- [C1 Gebruiker toevoegen](#c1-gebruiker-toevoegen)
- [C15 Werken namens de actieve organisatie](#c15-werken-namens-de-actieve-organisatie)
- [C16 Gebruik van andere organisaties bekijken](#c16-gebruik-van-andere-organisaties-bekijken)
- [C17 Afnemers van het eigen aanbod bekijken](#c17-afnemers-van-het-eigen-aanbod-bekijken)
- [C18 Aanbod bekijken](#c18-aanbod-bekijken)

*Autorisatiematrix*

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
| Filteren pakketoverzicht | [Gebruik](gebruik.md) 31, 33 | Nee | Ja (alles, zonder interne gegevens van andere organisaties) | Ja (alles, zonder interne gegevens van andere organisaties) | Ja (alles, zonder interne gegevens) | Ja (alles, met de contractinformatie, zonder interne gegevens) | Nee |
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

- [C12 Domein controleren](#c12-domein-controleren)
- [C13 Organisatie aanmelden met een bestaand account](#c13-organisatie-aanmelden-met-een-bestaand-account)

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

- [C1 Gebruiker toevoegen](#c1-gebruiker-toevoegen)
- [C19 Inloggen bij een inactieve organisatie](#c19-inloggen-bij-een-inactieve-organisatie)
- [C20 Accountkoppeling intrekken](#c20-accountkoppeling-intrekken)
- [C22 Account verwijderen](#c22-account-verwijderen)
- [C23 Eigen account verwijderen](#c23-eigen-account-verwijderen)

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

- [C8 Toegang vragen](#c8-toegang-vragen)
- [C9 Aanvraag ontvangen](#c9-aanvraag-ontvangen)
- [C10 Aanvraag goedkeuren](#c10-aanvraag-goedkeuren)
- [C11 Aanvraag afwijzen](#c11-aanvraag-afwijzen)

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

- [C1 Gebruiker toevoegen](#c1-gebruiker-toevoegen)
- [C14 Actieve organisatie kiezen](#c14-actieve-organisatie-kiezen)
- [C15 Werken namens de actieve organisatie](#c15-werken-namens-de-actieve-organisatie)
- [C16 Gebruik van andere organisaties bekijken](#c16-gebruik-van-andere-organisaties-bekijken)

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

- [C16 Gebruik van andere organisaties bekijken](#c16-gebruik-van-andere-organisaties-bekijken)
- [C17 Afnemers van het eigen aanbod bekijken](#c17-afnemers-van-het-eigen-aanbod-bekijken)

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

- [C26 Voordoen als een ander account (wens)](#c26-voordoen-als-een-ander-account-wens)

**Conflicten**

Geen.

**Open vragen**

Geen.

## Acceptatiecriteria

De eisen hierboven noemen elk hun criteria; hoe je een criterium leest, staat in de [Leeswijzer](../leeswijzer.md#criteria-in-clusters). De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../testdatabase/testdatabase.md) en de labels uit [UX-teksten](ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

De autorisatiematrix en de tabel *Wie ziet welk aanbod* blijven in 79, met de begrippen *eigen organisatie*, *eigen aanbod*, *alles* en *interne gegevens*. Elk pakket test de regels van de matrix bij zijn eigen eisen; hier staan alleen de regels die geen ander pakket test.

### 1. Collega's toegang geven (beheerder; PvE 78, 79, 81)

Dekt: [Collega's toegang geven (78)](#78-collegas-toegang-geven), [Gebruikersrollen en rechten (79)](#79-gebruikersrollen-en-rechten), [Altijd gekoppeld aan een organisatie (81)](#81-altijd-gekoppeld-aan-een-organisatie).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §2, §3.1, §3.3, §4.1, §7.1, §7.2, §9, §10, §12; [#65](../../bronduidingen/issues/65.md) r5, r6.

De beheerder van een organisatie is een aanbod-beheerder of gebruik-beheerder; er is geen aparte rol. De organisatie is zelf verantwoordelijk voor de continuïteit van het beheer, en bepaalt zelf of bestaande rechten worden aangepast of ingetrokken.

#### C1 Gebruiker toevoegen

De beheerder voegt een gebruiker toe aan de eigen organisatie, zonder VNG:

- hij vult het e-mailadres in, dat de gebruikersnaam is, en kiest een of meer rollen;
- als hij wil, vult hij de naam in; heeft het e-mailadres al een account, dan blijft de naam die de gebruiker zelf vastlegde, en ziet de beheerder die na het toevoegen;
- te kiezen zijn alleen de rollen die passen bij de deelname van de organisatie: aanbod-beheerder bij een aanbieder, gebruik-beheerder en gebruik-raadpleger bij een afnemer;
- functioneel beheerder en VNG-raadpleger kiest alleen een functioneel beheerder, en alleen bij VNG;
- heeft het e-mailadres nog geen account, dan maakt de catalogus er een aan, met de accountstatus Uitgenodigd, en krijgt de gebruiker een uitnodiging met een activatielink die 7 dagen geldig is, zonder wachtwoord;
- heeft het e-mailadres al een account, dan krijgt dat account een accountkoppeling met de organisatie, geen tweede account, en krijgt de gebruiker alleen een melding.

Een rol bestaat alleen in een accountkoppeling, en een beheerder beheert alleen de accountkoppelingen met de eigen organisatie. Een organisatie kan meer beheerders hebben.

<dl><dd><small><em>Test</em>

- Pieter: open *Gebruikers* van Gemeente Oost en voeg een gebruiker toe → Bij *Rollen* alleen Gebruik-beheerder en Gebruik-raadpleger.
- Daan: voeg een gebruiker toe aan Gemeente Dal → Bij *Rollen* Aanbod-beheerder, Gebruik-beheerder en Gebruik-raadpleger.
- Fatima: voeg een gebruiker toe aan VNG → Bij *Rollen* ook Functioneel beheerder en VNG-raadpleger.
- Pieter: voeg `lotte@test.example` toe met de rol Gebruik-raadpleger, zonder naam → Lotte staat bij *Gebruikers*, met *Status van het account* Uitgenodigd.
- Bezoeker: open de mailbox van Lotte → Een uitnodiging met een activatielink, zonder wachtwoord.
- Pieter: voeg `joost@test.example` toe met de rol Gebruik-beheerder → Joost Dijk staat bij *Gebruikers*, met *Status van het account* Actief.
- Bezoeker: open de mailbox van Joost → Een melding dat hij aan Gemeente Oost is gekoppeld, geen uitnodiging.
- Ria: zoek bij Gemeente Oost een manier om een gebruiker toe te voegen → Die is er niet.
- Testrapport: bij een bekend e-mailadres ontstaat geen tweede account.

</small>
</dd></dl>

#### C2 Account activeren

De nieuwe gebruiker activeert zijn account met de link uit de uitnodiging:

- hij stelt een wachtwoord en een tweede factor in;
- de accountstatus wordt Actief;
- is de link verlopen, dan kan hij niet activeren, en kan de beheerder hem opnieuw uitnodigen.

<dl><dd><small><em>Test</em>

- Bezoeker: open de activatielink in de mailbox van Lotte en stel een wachtwoord en een tweede factor in → Je bent ingelogd bij Gemeente Oost.
- Pieter: open Lotte bij *Gebruikers* → *Status van het account* Actief.
- Bezoeker: open de activatielink in de mailbox van Tom → De link is verlopen.
- Wim: nodig Tom Wit opnieuw uit → In de mailbox van Tom staat een nieuwe uitnodiging.

</small>
</dd></dl>

#### C3 Gebruikers van de eigen organisatie bekijken

De beheerder ziet de gebruikers van de eigen organisatie, met per gebruiker:

- de naam, het e-mailadres, de rollen en de accountstatus;
- de laatste inlog van het account;
- de laatste activiteit voor de eigen organisatie: wanneer de gebruiker het laatst met haar als actieve organisatie werkte.

Een account dat nergens contactpersoon voor is, ziet niemand buiten de eigen organisatie. Langdurige inactiviteit trekt geen rechten in *(automatisch)*.

<dl><dd><small><em>Test</em>

- Pieter: bekijk *Gebruikers* van Gemeente Oost → Ria, Lotte en Joost, elk met rollen, status, laatste inlog en laatste activiteit; bij Joost wel een laatste inlog, maar geen laatste activiteit.
- Wim: bekijk *Gebruikers* van Gemeente West → Wim en Tom, niet Lotte.
- Vera: open Gemeente Oost → Bij *Contactpersonen organisatie* Pieter Bakker; Lotte en Joost staan er niet.
- Testrapport: een account dat lang niet inlogde, houdt zijn rollen.

</small>
</dd></dl>

#### C4 Contactpersoon kiezen

De gebruik-beheerder kiest de contactpersonen van de eigen organisatie en van haar gebruiken; de aanbod-beheerder die van de eigen organisatie en haar aanbod, zoals bij Contactpersonen aanwijzen (Organisatie C24). Voor beiden geldt:

- te kiezen zijn alleen accounts die aan de eigen organisatie gekoppeld zijn en een voornaam en achternaam hebben;
- bij elke contactpersoon zegt het formulier voor wie hij zichtbaar is: bij een aanbieder dat zijn naam publiek is en zijn contactgegevens gedeeld worden met gemeenten, samenwerkingen en VNG; bij een organisatie die alleen afnemer is, en bij een gebruik, dat hij gedeeld wordt met andere gemeenten en samenwerkingen;
- de laatste contactpersoon van een organisatie haalt hij niet weg zonder een opvolger te kiezen.

<dl><dd><small><em>Test</em>

- Pieter: zoek Lotte bij *Contactpersonen organisatie* van Gemeente Oost → Zij is niet te kiezen.
- Pieter: kies Ria Prins bij *Contactpersonen organisatie* → Ria staat erbij, met de tekst dat zij gedeeld wordt met andere gemeenten en samenwerkingen.
- Pieter: kies Ria bij *Contactpersonen afnemer* van het gebruik van koppeling 3 → Ria staat erbij.
- Pieter: haal jezelf weg bij *Contactpersonen organisatie* → Alleen Ria blijft over.
- Pieter: haal Ria weg bij *Contactpersonen organisatie* → Dat kan pas als je een opvolger kiest; annuleer.

</small>
</dd></dl>

#### C5 Functie vastleggen

De gebruiker zelf of de beheerder van de organisatie legt de functie van een gebruiker bij die organisatie vast:

- niet verplicht;
- per organisatie een eigen functie.

<dl><dd><small><em>Test</em>

- Pieter: vul bij Ria *Functie* Adviseur in → De functie staat bij Ria, bij Gemeente Oost.
- Vera: open Gemeente Oost → Ria Prins, met Adviseur en haar e-mailadres.

</small>
</dd></dl>

#### C6 Eigen gegevens wijzigen

De gebruiker wijzigt zijn eigen naam, e-mailadres en telefoonnummer:

- een nieuw e-mailadres geldt pas na bevestiging via een e-mail naar dat adres;
- wie contactpersoon is, maakt zijn voornaam en achternaam niet leeg;
- een beheerder wijzigt deze gegevens niet; hij wijzigt bij de eigen organisatie alleen de accountkoppeling, de rollen en de functie.

<dl><dd><small><em>Test</em>

- Ria: maak je *Achternaam* leeg en sla op → Een foutmelding: een contactpersoon heeft een achternaam.
- Ria: wijzig je *E-mailadres* → Je ziet dat het nieuwe adres pas geldt na bevestiging; het oude staat er nog.
- Pieter: open Ria bij *Gebruikers* → Naam en e-mailadres zijn niet te wijzigen, *Rollen* en *Functie* wel.

</small>
</dd></dl>

#### C7 Rollen wijzigen

De beheerder kent een gebruiker van de eigen organisatie een rol toe of trekt er een in:

- het intrekken werkt direct, ook in een sessie die al loopt: vanaf dat moment kan de gebruiker niets meer waarvoor die rol nodig was;
- de andere rollen van de gebruiker, en zijn accountkoppelingen met andere organisaties, blijven;
- de laatste beheerdersrol van een organisatie trekt niemand in.

<dl><dd><small><em>Test</em>

- Pieter: geef Ria ook de rol Gebruik-beheerder → Ria heeft beide rollen.
- Ria: open het gebruik van Zaaksysteem om te wijzigen → Dat kan.
- Pieter: trek bij Ria Gebruik-beheerder in, terwijl Ria het gebruik nog open heeft → Ria heeft alleen Gebruik-raadpleger.
- Ria: sla de wijziging op → Dat kan niet meer; je kunt het gebruik nog bekijken.
- Wim: trek bij Samenwerking Ring je eigen rol Gebruik-beheerder in → Dat kan niet: Ring heeft geen andere beheerder.

</small>
</dd></dl>

### 2. Toegang vragen (aanvrager en beheerder; PvE 82)

Dekt: [Toegang vragen bij een bestaande organisatie (82)](#82-toegang-vragen-bij-een-bestaande-organisatie).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §4.2.

Een nieuwe gebruiker kan zijn beheerder ook buiten de catalogus om vragen hem toe te voegen; dat is Gebruiker toevoegen ([C1](#c1-gebruiker-toevoegen)).

#### C8 Toegang vragen

Een bezoeker vraagt met een publiek formulier toegang bij een organisatie in de catalogus:

- boven het formulier staan de stappen: invullen en versturen, het e-mailadres bevestigen, de controle door een beheerder, en na goedkeuring toegang;
- hij kiest een organisatie en vult zijn naam en e-mailadres in, alle drie verplicht;
- te kiezen zijn de organisaties die Actief zijn, met alleen hun naam, ook gemeenten en samenwerkingen; niet de aanbieders waarvan een derde of VNG de gegevens bijhoudt;
- als hij wil, geeft hij een toelichting voor de beheerder;
- het formulier toont geen contactgegevens van de organisatie of haar beheerders;
- hij krijgt een bevestigingsmail; pas na de bevestiging gaat de aanvraag naar de beheerders;
- het formulier maakt geen account aan, en een aanvraag geeft geen toegang.

<dl><dd><small><em>Test</em>

- Bezoeker: open het formulier om toegang te vragen → Boven het formulier de vier stappen; nergens contactgegevens van een organisatie.
- Bezoeker: typ Oost bij de organisatie → Gemeente Oost.
- Bezoeker: typ Ver bij de organisatie → Leverancier Ver verschijnt niet.
- Bezoeker: vraag als Eva Bos, `eva@test.example`, toegang bij Gemeente Oost, met een toelichting → Je ziet dat de aanvraag is ontvangen en dat je je e-mailadres moet bevestigen.
- Pieter: open de werkvoorraad → Geen aanvraag van Eva.

</small>
</dd></dl>

#### C9 Aanvraag ontvangen

Na de bevestiging ontvangen alle beheerders van de organisatie de aanvraag:

- zij staat in hun werkvoorraad, met de toelichting;
- zij krijgen een e-mail, tenzij een beheerder die e-mail voor zichzelf heeft uitgezet; de aanvraag blijft dan in zijn werkvoorraad;
- heeft de organisatie geen beheerder, dan ontvangt de functioneel beheerder haar.

<dl><dd><small><em>Test</em>

- Pieter: zet de e-mail bij aanvragen voor jezelf uit → De instelling staat uit.
- Bezoeker: bevestig het e-mailadres met de mail in de mailbox van Eva → Je ziet dat een beheerder de aanvraag beoordeelt.
- Bezoeker: open de mailbox van Joost en die van Pieter → Joost heeft een e-mail over de aanvraag, Pieter niet.
- Pieter: open de werkvoorraad → De aanvraag van Eva, met haar toelichting.
- Testrapport: een aanvraag bij een organisatie zonder beheerder komt bij de functioneel beheerder.

</small>
</dd></dl>

#### C10 Aanvraag goedkeuren

Een beheerder keurt de aanvraag goed:

- hij kiest de rollen, zoals bij Gebruiker toevoegen ([C1](#c1-gebruiker-toevoegen)), en de aanvrager krijgt een uitnodiging of, met een bestaand account, een melding;
- de aanvraag verdwijnt uit de werkvoorraad van alle beheerders;
- een bestaand account houdt zijn rechten bij andere organisaties, ook zolang de aanvraag wacht.

<dl><dd><small><em>Test</em>

- Pieter: keur de aanvraag van Eva goed met de rol Gebruik-raadpleger → Eva Bos staat bij *Gebruikers*, met *Status van het account* Uitgenodigd.
- Bezoeker: open de mailbox van Eva → Een uitnodiging.
- Joost: wissel naar Gemeente Oost en open de werkvoorraad → De aanvraag van Eva staat er niet meer.
- Bezoeker: vraag als Sanne Berg, `sanne@test.example`, toegang bij Gemeente West en bevestig → Je ziet dat een beheerder de aanvraag beoordeelt.
- Sanne: log in → Je werkt voor Leverancier Noord zoals eerst; Gemeente West staat niet in de organisatiekiezer.

</small>
</dd></dl>

#### C11 Aanvraag afwijzen

Een beheerder wijst de aanvraag af:

- met een toelichting, die verplicht is;
- de aanvrager krijgt de toelichting per e-mail;
- de catalogus verwijdert de aanvraag met de persoonsgegevens;
- een aanvraag die niet binnen 7 dagen is bevestigd, verwijdert de catalogus ook *(automatisch)*.

<dl><dd><small><em>Test</em>

- Wim: wijs de aanvraag van Sanne af met een toelichting → De aanvraag staat niet meer in je werkvoorraad.
- Bezoeker: open de mailbox van Sanne → Een e-mail met de toelichting.
- Testrapport: een aanvraag die 7 dagen niet is bevestigd, is verwijderd.

</small>
</dd></dl>

### 3. Het eerste beheeraccount (functioneel beheerder; PvE 80)

Dekt: [Het eerste beheeraccount (80)](#80-het-eerste-beheeraccount).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §3.2, §4.3, §10.

Het eerste beheeraccount van een aangemelde organisatie is dat van de aanmelder, van een opgevoerde organisatie dat van haar contactpersoon (Organisatie, voorstel van 2026-12-16).

#### C12 Domein controleren

Voordat een account het eerste beheeraccount van een organisatie wordt, controleert de functioneel beheerder het domein:

- de catalogus toont hem of het domein van het e-mailadres gelijk is aan dat van de website van de organisatie;
- wijkt het af, dan kan hij het account toch beheerdersrechten geven, maar pas als hij een reden heeft ingevuld, die verplicht is; de reden komt in de logging van rechten;
- een account krijgt beheerdersrechten nooit vanzelf, ook niet bij een gelijk domein; pas na zijn activering of fiattering.

Dat geldt bij het activeren van een aanmelding, bij het opvoeren van een organisatie en bij een beheerder die hij aanwijst voor een organisatie zonder beheerder.

<dl><dd><small><em>Test</em>

- Fatima: open de aanmelding van Leverancier Nieuw → Het domein van `nora@test.example` wijkt af van `www.nieuw.example`.
- Fatima: activeer Leverancier Nieuw zonder reden → Dat kan niet: de reden is verplicht.
- Fatima: vul een reden in en activeer → Leverancier Nieuw heeft *Registratiestatus* Actief.
- Testrapport: bij een gelijk domein geen signaal, en zonder activering geen beheerdersrechten.

</small>
</dd></dl>

#### C13 Organisatie aanmelden met een bestaand account

Wie al een account heeft, meldt nog een organisatie aan met hetzelfde e-mailadres:

- het aanmeldformulier accepteert het adres en zegt niet dat het bekend is;
- bij het activeren krijgt het bestaande account de accountkoppeling met de nieuwe organisatie, en de aanmelder een melding in plaats van een uitnodiging.

<dl><dd><small><em>Test</em>

- Bezoeker: meld Community Haven aan met `www.haven.example`, `info@haven.example` en het e-mailadres van Ria, en bevestig → Geen melding dat het adres bekend is.
- Fatima: activeer Community Haven, met een reden voor het domein → *Registratiestatus* Actief.
- Bezoeker: open de mailbox van Ria → Een melding van de nieuwe organisatie, geen uitnodiging.
- Ria: log in en open de organisatiekiezer → Gemeente Oost als Gebruik-raadpleger en Community Haven als Aanbod-beheerder.

</small>
</dd></dl>

### 4. Werken voor meer organisaties (gebruiker; PvE 79, 81, 83, 84)

Dekt: [Meerdere organisaties met één account (83)](#83-meerdere-organisaties-met-één-account), [Afscherming voor aanbieders (84)](#84-afscherming-voor-aanbieders), [Gebruikersrollen en rechten (79)](#79-gebruikersrollen-en-rechten), [Altijd gekoppeld aan een organisatie (81)](#81-altijd-gekoppeld-aan-een-organisatie).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §3.3, §3.4, §5, §6.1, §6.2, §6.3, §10.

#### C14 Actieve organisatie kiezen

Een gebruiker met meer accountkoppelingen kiest namens welke organisatie hij werkt:

- na het inloggen is de organisatie actief waarmee hij het laatst werkte;
- de naam van de actieve organisatie staat op elk scherm in de kopregel;
- de organisatiekiezer toont alleen de organisaties waaraan zijn account gekoppeld is en die Actief zijn, met zijn rol bij elk;
- wisselen kost hoogstens twee handelingen, zonder opnieuw in te loggen;
- heeft hij niet-opgeslagen wijzigingen, dan vraagt de catalogus eerst wat daarmee moet;
- het wisselen wordt vastgelegd *(automatisch; wens: [Niet-functioneel 90](niet-functioneel.md#90-logging-van-activiteiten))*.

<dl><dd><small><em>Test</em>

- Wim: log in → In de kopregel de organisatie waarmee je het laatst werkte.
- Wim: open de organisatiekiezer → Gemeente West en Samenwerking Ring, elk met Gebruik-beheerder.
- Wim: wijzig als Gemeente West de gebruiksstatus van Burgerloket zonder op te slaan, en kies Samenwerking Ring → De catalogus vraagt eerst wat er met de wijziging moet.
- Wim: verwerp de wijziging → In de kopregel Samenwerking Ring, met het applicatieoverzicht van Ring.

</small>
</dd></dl>

#### C15 Werken namens de actieve organisatie

De gebruiker werkt namens de actieve organisatie:

- een wijziging geldt alleen voor die organisatie;
- hij heeft de rechten van al zijn rollen bij die organisatie samen, per regel van de autorisatiematrix de ruimste;
- zijn rollen bij andere organisaties gelden niet, en wisselen geeft geen extra rechten.

<dl><dd><small><em>Test</em>

- Wim: registreer als Samenwerking Ring een gebruik van Zaaksysteem → Het staat in het applicatieoverzicht van Ring, niet in dat van West.
- Daan: wijzig de omschrijving van Servicebus en registreer een gebruik van Archiefpakket → Beide worden opgeslagen.
- Ria: wissel naar Gemeente Oost en open het gebruik van Zaaksysteem → Je kunt het bekijken, niet wijzigen.

</small>
</dd></dl>

#### C16 Gebruik van andere organisaties bekijken

Wat een gebruiker van het gebruik van andere organisaties ziet, volgt de soort van de actieve organisatie:

- namens een gemeente, samenwerking of VNG ziet hij de applicatielandschappen en koppelingen van gemeenten en samenwerkingen, ook als zijn organisatie ook aanbieder is;
- namens een leverancier of community ziet hij ze niet, ook niet als zijn account ook aan een gemeente gekoppeld is, of zijn organisatie lid is van een community met gemeenten;
- bij het applicatieoverzicht van een andere organisatie staat duidelijk van wie de gegevens zijn, en dat hij ze niet namens haar bewerkt.

<dl><dd><small><em>Test</em>

- Ria: kies Community Haven en open het applicatieoverzicht van Gemeente West → Het is niet te openen; zoeken in het gebruik geeft niets.
- Ria: wissel naar Gemeente Oost en open het applicatieoverzicht van Gemeente West → Je ziet het, met erboven dat het van Gemeente West is en dat je het niet namens West bewerkt.
- Daan: open het applicatieoverzicht van Gemeente West → Je ziet het.

</small>
</dd></dl>

#### C17 Afnemers van het eigen aanbod bekijken

Een aanbieder ziet bij zijn eigen applicaties en diensten wie ze gebruikt, en niet meer:

- per applicatie en dienst het aantal afnemers, en na een klik hun namen; apart, en niet meegeteld, wie haar gepland of uitgefaseerd heeft;
- verder niets van hun applicatielandschap;
- bij een koppeling met zijn applicatie het aantal afnemers, niet hun namen, behalve van de afnemers aan wie hij het gebruik zelf voorstelde;
- niet welke organisatie zijn aanbod registreerde, ook niet nadat hij het in beheer nam.

<dl><dd><small><em>Test</em>

- Joost: kies Leverancier Zuid en open Belastingsysteem → 1 afnemer.
- Joost: klik op het aantal → Gemeente West, via Samenwerking Ring; apart Gemeente Oost, met Gepland; van geen van beide hun andere applicaties.
- Sanne: open koppeling 3 → 1 afnemer, zonder naam.

</small>
</dd></dl>

#### C18 Aanbod bekijken

Wie aanbod ziet, hangt af van wie de gegevens bijhoudt (de tabel *Wie ziet welk aanbod* in 79):

- aanbod waarvan de aanbieder de gegevens bijhoudt, is publiek;
- wat afnemers en derden registreren, en wat VNG bijhoudt, ziet een bezoeker niet, een aanbieder alleen als het over zijn eigen aanbod gaat, en een afnemer en VNG wel;
- een koppeling die alleen in gebruik is, ziet een aanbieder alleen als zij een applicatie of intermediair van hem raakt;
- onvolledig aanbod dat een aanbieder via de API registreerde, ziet alleen hijzelf, tot het is aangevuld; gemigreerd aanbod van de aanbieder blijft publiek, ook als het onvolledig is.

Dat geldt ook voor zoekresultaten, filters, exports en API's.

<dl><dd><small><em>Test</em>

- Bezoeker: open Zaaksysteem → Koppelingen 1 en 2, niet koppeling 3.
- Sanne: open Zaaksysteem → Ook koppeling 3.
- Joost: kies Leverancier Zuid en zoek de koppelingen met Zaaksysteem → Koppelingen 1 en 2, niet koppeling 3.
- Testrapport: dezelfde regels in zoekresultaten, filters, exports en API's.

</small>
</dd></dl>

#### C19 Inloggen bij een inactieve organisatie

Een accountkoppeling met een organisatie die Inactief is, geeft geen rechten:

- de accountkoppeling en haar rollen blijven bewaard;
- wordt de organisatie weer Actief, dan gelden ze weer;
- wie alleen accountkoppelingen met inactieve organisaties heeft, ziet na het inloggen een melding met het contactadres van VNG, en verder wat een bezoeker ziet.

<dl><dd><small><em>Test</em>

- Otto: log in → Je ziet dat Leverancier Oud inactief is, met het contactadres van VNG; je kunt niets wijzigen.
- Fatima: zet Leverancier Oud op Actief → *Registratiestatus* Actief.
- Otto: log opnieuw in → Leverancier Oud in de kopregel, met de rol Aanbod-beheerder.

</small>
</dd></dl>

### 5. Rechten intrekken en accounts verwijderen (beheerder, functioneel beheerder, gebruiker; PvE 78, 80, 81)

Dekt: [Collega's toegang geven (78)](#78-collegas-toegang-geven), [Altijd gekoppeld aan een organisatie (81)](#81-altijd-gekoppeld-aan-een-organisatie), [Het eerste beheeraccount (80)](#80-het-eerste-beheeraccount).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §3.1, §3.3, §7.1, §7.2, §10.

Een accountkoppeling intrekken is een andere handeling dan een account blokkeren of verwijderen.

#### C20 Accountkoppeling intrekken

De beheerder trekt de accountkoppeling van een gebruiker met de eigen organisatie in:

- vooraf noemt een waarschuwing waarvoor het account bij deze organisatie contactpersoon is: de organisatie, applicaties, diensten *(wens: [Aanbod 16](aanbod.md#16-diensten-bij-een-applicatie))* en gebruiken;
- is het de laatste contactpersoon van de organisatie, dan kiest hij eerst een opvolger;
- is het de laatste accountkoppeling van het account, dan zegt de waarschuwing dat het account wordt verwijderd;
- na bevestiging vervallen de koppeling, de rollen en de rollen als contactpersoon, direct, ook in een sessie die al loopt;
- wat daardoor zonder contactpersoon is, blijft zonder contactpersoon; er is geen terugval;
- de accountkoppelingen met andere organisaties blijven, met hun rollen.

De accountkoppeling van de laatste beheerder van een organisatie trekt niemand in.

<dl><dd><small><em>Test</em>

- Pieter: trek de accountkoppeling van Joost in → Een waarschuwing zonder rollen als contactpersoon; na bevestiging staat Joost niet meer bij *Gebruikers*.
- Joost: log in → Je werkt voor Leverancier Zuid zoals eerst; Gemeente Oost staat niet in de organisatiekiezer.
- Pieter: trek de accountkoppeling van Ria in → De waarschuwing noemt Gemeente Oost en het gebruik van koppeling 3, en vraagt een opvolger voor Gemeente Oost.
- Pieter: kies jezelf als opvolger en bevestig → Bij *Contactpersonen organisatie* staat Pieter; het gebruik van koppeling 3 heeft geen contactpersoon.
- Ria: log in → Alleen Community Haven.
- Pieter: trek de accountkoppeling van Eva in → De waarschuwing zegt dat haar account wordt verwijderd; na bevestiging is zij weg.

</small>
</dd></dl>

#### C21 Account blokkeren

De functioneel beheerder blokkeert een account:

- de accountstatus wordt Geblokkeerd, en de gebruiker kan niet meer inloggen;
- een sessie die al loopt, eindigt direct;
- de accountkoppelingen, de rollen en de rollen als contactpersoon blijven;
- hij kan het account weer deblokkeren.

<dl><dd><small><em>Test</em>

- Fatima: blokkeer het account van Joost → *Status van het account* Geblokkeerd.
- Joost: log in → Dat kan niet.
- Fatima: deblokkeer het account van Joost → *Status van het account* Actief.

</small>
</dd></dl>

#### C22 Account verwijderen

De functioneel beheerder verwijdert een account:

- vooraf noemt een waarschuwing waarvoor het account contactpersoon is, bij alle organisaties;
- is het de laatste contactpersoon of de laatste beheerder van een organisatie, dan wijst hij eerst een opvolger aan;
- na bevestiging vervallen alle accountkoppelingen en rollen.

<dl><dd><small><em>Test</em>

- Fatima: verwijder het account van Wim → Je moet eerst een opvolger aanwijzen voor Gemeente West en Samenwerking Ring; annuleer.
- Fatima: verwijder het account van Tom → Tom staat niet meer bij *Gebruikers* van Gemeente West.

</small>
</dd></dl>

#### C23 Eigen account verwijderen

Een gebruiker verwijdert zijn eigen account:

- vooraf noemt een waarschuwing waarvoor hij contactpersoon is;
- is hij de laatste contactpersoon of de laatste beheerder van een organisatie, dan vraagt de catalogus eerst om een opvolger;
- kiest hij er geen, dan verwijdert de catalogus het account toch, en krijgt de functioneel beheerder een melding; tot hij een nieuwe aanwijst, heeft de organisatie geen contactpersoon of beheerder.

<dl><dd><small><em>Test</em>

- Daan: verwijder je account → De waarschuwing noemt Gemeente Dal en Servicebus, en vraagt een opvolger; er is niemand te kiezen.
- Daan: bevestig zonder opvolger → Je account is verwijderd.
- Fatima: open de werkvoorraad → Een melding dat Gemeente Dal geen contactpersoon en geen beheerder heeft.

</small>
</dd></dl>

#### C24 Beheerder aanwijzen

De functioneel beheerder beheert de gebruikers en rollen van elke organisatie:

- hij voegt een gebruiker toe of kiest een rol, zoals een beheerder in Gebruiker toevoegen ([C1](#c1-gebruiker-toevoegen)) en Rollen wijzigen ([C7](#c7-rollen-wijzigen));
- zo wijst hij een beheerder aan voor een organisatie die er geen heeft, ook voor een gemigreerde organisatie, op verzoek;
- daarbij controleert hij het domein, zoals in Domein controleren ([C12](#c12-domein-controleren)).

<dl><dd><small><em>Test</em>

- Fatima: voeg `iris@test.example` als Iris Mol toe aan Gemeente Dal, met de rollen Aanbod-beheerder en Gebruik-beheerder → Een signaal dat het domein afwijkt.
- Fatima: vul een reden in en bevestig → Iris staat bij *Gebruikers* van Gemeente Dal, met *Status van het account* Uitgenodigd.
- Fatima: kies Iris bij *Contactpersonen organisatie* van Gemeente Dal → Iris staat erbij.

</small>
</dd></dl>

### 6. Logging van rechten (beheerder en functioneel beheerder; PvE 78, Niet-functioneel 90 (wens))

Dekt: [Collega's toegang geven (78)](#78-collegas-toegang-geven), [Logging van activiteiten (90, wens)](niet-functioneel.md#90-logging-van-activiteiten).

Bronnen: [Gebruikers en autorisatie (2026-11-26)](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §8, §10.

#### C25 Logging van rechten raadplegen

De catalogus legt elke wijziging in rechten vast, en de beheerder raadpleegt die van de eigen organisatie, de functioneel beheerder alles:

- gebruiker toegevoegd aan een organisatie: tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie en toegekende rollen;
- rol toegekend of gewijzigd: tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie, oude en nieuwe rollen;
- rol of accountkoppeling ingetrokken: tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie en ingetrokken rechten;
- eerste beheeraccount aangemaakt of gefiatteerd: tijdstip, uitvoerende functioneel beheerder, betrokken gebruiker en organisatie, en bij een afwijkend domein de reden;
- een gebeurtenis blijft te zien nadat de accountkoppeling is verwijderd;
- de logging is een deel van de audit-logging, met haar bewaartermijn en bescherming *(automatisch; wens: [Niet-functioneel 90](niet-functioneel.md#90-logging-van-activiteiten))*.

<dl><dd><small><em>Test</em>

- Pieter: open de logging van rechten van Gemeente Oost → Lotte toegevoegd met Gebruik-raadpleger, de rollen van Ria gewijzigd met oude en nieuwe rollen, en de ingetrokken accountkoppelingen van Joost, Ria en Eva, elk met tijdstip en jou als uitvoerder.
- Wim: open de logging van rechten van Gemeente West → Geen gebeurtenissen van Gemeente Oost.
- Fatima: open de logging van rechten → Ook het eerste beheeraccount van Leverancier Nieuw, met Nora Post, jou, het tijdstip en de reden voor het domein.

</small>
</dd></dl>

### 7. Voordoen als een ander account (functioneel beheerder; PvE 85 (wens))

Dekt: [Voordoen als een ander account (85, wens)](#85-voordoen-als-een-ander-account).

Bronnen: het PvE en besluiten van de redacteur en de product owner.

#### C26 Voordoen als een ander account (wens)

De functioneel beheerder doet zich voor als een ander account, om een organisatie te ondersteunen zonder uit- en in te loggen:

- hij heeft dan alleen de rechten van dat account;
- het wachtwoord, de tweede factor en het e-mailadres van dat account wijzigt hij niet, en het account verwijdert hij niet;
- op elk scherm staat als wie hij werkt, met een knop om te stoppen;
- de logging legt bij elke handeling beide accounts vast *(automatisch; wens: [Niet-functioneel 90](niet-functioneel.md#90-logging-van-activiteiten))*;
- de beheerders van de organisatie van dat account zien in de logging van de eigen organisatie wanneer hij begon en stopte.

<dl><dd><small><em>Test</em>

- Vera: zoek een manier om je voor te doen als een ander account → Die is er niet.
- Fatima: doe je voor als Pieter → In de kopregel Gemeente Oost, met dat je werkt als Pieter en een knop om te stoppen.
- Fatima: open de eigen gegevens van Pieter → Wachtwoord, tweede factor en e-mailadres zijn niet te wijzigen.
- Fatima: open het overzicht van organisaties → Dat kan niet.
- Fatima: stop met voordoen → Je werkt weer als Fatima.
- Pieter: open de logging van Gemeente Oost → Fatima keek mee, met begin en einde.
- Testrapport: elke logregel tijdens het voordoen bevat beide accounts.

</small>
</dd></dl>

## Wijzigingen

| Datum | Eis | Wijziging | Reden |
|---|---|---|---|
| 2026-12-16 | 78–85 | De 133 acceptatiecriteria zijn ingedikt tot 26, geordend naar wat een gebruiker doet, met testregels. De autorisatiematrix en de tabel *Wie ziet welk aanbod* blijven bij 79. | De criteria moeten kort en zonder de bronnen te toetsen zijn ([plan](../../werkwijze/plannen/2026-12-16-acceptatiecriteria-indikken.md)). |
| 2026-12-16 | [79](#79-gebruikersrollen-en-rechten), [84](#84-afscherming-voor-aanbieders) | Wie het gebruik van een organisatie mag zien, filtert ook haar applicatieoverzicht, ook de VNG-raadpleger. Een aanbieder ziet apart, en niet meegeteld, wie zijn applicatie gepland of uitgefaseerd heeft. | Zoals in [Gebruik 33 en 34](gebruik.md#33-gluren-bij-de-buren), bij het overnemen van de ingedikte criteria. |
| 2026-12-16 | [78](#78-collegas-toegang-geven) | De functie hoort niet meer bij een gebruiker, maar bij een contactpersoon, per organisatie en niet verplicht (O18 is vervallen); de gebruiker zelf en de beheerder van de organisatie wijzigen haar. De functioneel beheerder ziet de verstuurde uitnodigingen. | [Testbevindingen Organisatie, testronde 1](../../testbevindingen/organisatie-testronde-1-feedback.md); besluiten van de redacteur, 2026-12-16. |
| 2026-12-16 | [79](#79-gebruikersrollen-en-rechten), [80](#80-het-eerste-beheeraccount) | Een VNG-raadpleger ziet geen organisatie Ter beoordeling. Met een bestaand account kan iemand nog een organisatie aanmelden, en het formulier zegt niet dat het adres bekend is. De link naar een aanmelding werkt voor wie haar heeft, tot VNG beslist. | [Testbevindingen Organisatie, testronde 1](../../testbevindingen/organisatie-testronde-1-feedback.md); besluiten van de redacteur, 2026-12-16. |
| 2026-12-15 | [81](#81-altijd-gekoppeld-aan-een-organisatie) | De laatste contactpersoon van een organisatie kan zijn eigen account verwijderen zonder opvolger; de functioneel beheerder krijgt dan een melding. De open vraag vervalt. | Wie vertrekt, moet zijn gegevens kunnen laten verwijderen. Besluit van de product owner, 2026-12-15. |
| 2026-12-15 | [78](#78-collegas-toegang-geven) | Het formulier zegt bij een contactpersoon van een aanbieder dat zijn naam publiek zichtbaar is en zijn contactgegevens gedeeld worden met gemeenten, samenwerkingen en VNG. | Besluit van de product owner, 2026-12-15 ([Organisatie 70](organisatie.md#70-contactpersonen-per-applicatie)). |
| 2026-12-14 | 78–84 | Termen van het GIV-Gemeenten: soort organisatie en Gebruikersaccount. Geen wijziging van de inhoud. | Besluiten van de redacteur, 2026-12-10 tot en met 2026-12-13. |
| 2026-12-14 | [78](#78-collegas-toegang-geven), [79](#79-gebruikersrollen-en-rechten), [80](#80-het-eerste-beheeraccount), [81](#81-altijd-gekoppeld-aan-een-organisatie) | Aanspreekpunt en contactpersoon zijn één rol, Contactpersoon: een account van de eigen organisatie, met een naam die niet leeg kan, zichtbaar zoals datgene waarvoor hij contactpersoon is (R8, R9, R19). Bij het intrekken van een accountkoppeling of het verwijderen van een account vervallen zijn rollen na een waarschuwing; de laatste contactpersoon gaat niet weg zonder opvolger (bij 81 een vraag aan de product owner). De aanmelder wordt bij het activeren ook de eerste contactpersoon. | Een contactpersoon is een rol van een gebruikersaccount namens een organisatie. Besluiten van de redacteur, 2026-12-12 en 2026-12-13 ([plan impact GIV-Gemeenten](../../werkwijze/plannen/2026-12-12-impact-giv-gemeenten-op-de-eisen.md)). |
| 2026-12-14 | [79](#79-gebruikersrollen-en-rechten), [84](#84-afscherming-voor-aanbieders) | Een koppeling heeft geen eigenaar. De aanbod-beheerder geeft een ondersteuningsniveau over een koppeling met een eigen applicatie of intermediair en legt de aansluitingen vast; de gebruik-beheerder legt standaard, protocol en maatwerk vast bij het eigen gebruik en registreert geen concept namens een aanbieder. Een aanbieder ziet de koppelingen met zijn applicaties, maar niet welke afnemers ze gebruiken, behalve die aan wie hij het gebruik zelf voorstelde; aanbod dat een derde of VNG bijhoudt en koppelingen die een afnemer bijhoudt, ziet hij alleen als het over zijn eigen aanbod gaat, en onvolledig aanbod via de API pas na aanvullen. | Een koppeling is gedeelde kennis; onderscheid tussen formeel aanbod en kennis die afnemers delen, voor handmatig opvoeren, migratie en API's gelijk. Besluiten van de redacteur, 2026-12-12 en 2026-12-13 ([Gebruik 40](gebruik.md#40-koppelingen-registreren); [GIV-Gemeenten, Wijzigingen](../informatiemodel%20en%20begrippen/giv-gemeenten.md#wijzigingen)). |
