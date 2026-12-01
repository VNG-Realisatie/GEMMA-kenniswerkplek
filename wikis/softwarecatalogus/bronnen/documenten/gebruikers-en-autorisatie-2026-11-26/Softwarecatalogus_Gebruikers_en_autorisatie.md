# Gebruikers en autorisatie

*Softwarecatalogus | Functionele uitwerking PVE-078 tot en met PVE-084*

Concept • 26 november 2026

Deze notitie beschrijft het gebruikersbeheer voor de Softwarecatalogus op basis van PVE-078 tot en met PVE-084 en de besproken aanvullingen. Organisaties beheren zelf hun gebruikers. VNGR controleert het eerste beheeraccount. Eén persoon kan met één account voor meerdere organisaties werken, met afzonderlijke rechten per organisatie.

**Status**

De bevestigde afspraken staan hieronder als uitgangspunt. Voorstellen en nog te nemen besluiten zijn apart benoemd. Deze notitie legt geen besluit vast over de invoering van een registratieformulier of de precieze afscherming van detailinformatie.

# 1 Bronnen en samenhang

- Autorisatiematrix Softwarecatalogus op GitHub
- Eisen: PVE-078, PVE-079, PVE-080, PVE-081, PVE-082, PVE-083 en PVE-084.
- Aanvullende afspraken uit de bespreking van gebruikersbeheer en toegangsrechten.

De autorisatiematrix vormt de basis voor de rechten per rol. Deze notitie verduidelijkt de organisatiekoppeling, toelating, intrekking en afscherming. Verschillen tussen deze afspraken en de matrix moeten bij de verdere uitwerking worden verwerkt.

# 2 Begrippen en rollen

| **Begrip** | **Betekenis** |
| --- | --- |
| Account | Het persoonlijke gebruikersaccount waarmee iemand inlogt. Eén account kan aan meerdere organisaties gekoppeld zijn. |
| Organisatiekoppeling | De verbinding tussen een account en een organisatie, met de rollen die voor die organisatie zijn toegekend. |
| Actieve organisatie | De organisatie namens welke de gebruiker op dat moment werkt. |
| Aanbod-beheerder | Beheert het aanbod en de bijbehorende gegevens binnen de rechten van de autorisatiematrix. Veelal de leverancier, community of stichting |
| Gebruik-beheerder | Beheert het pakketgebruik en de koppelingen van de organisatie binnen de rechten van de autorisatiematrix. De beheerder van een gemeente of samenwerking |
| Gebruik-raadpleger | Raadpleegt informatie binnen de rechten van de autorisatiematrix. Een gebruiker van een gemeente of samenwerking |
| Functioneel beheerder | Beheert de voorziening, maakt het eerste beheeraccount aan of fiatteert dit en heeft de rechten uit de autorisatiematrix. |
| VNG-raadpleger | Heeft de afzonderlijke raadpleegrechten uit de autorisatiematrix. |
| Bezoeker | Heeft toegang tot de openbare informatie zonder aanvullende organisatierechten. |

Met **beheerder van de organisatie** wordt in deze notitie een aanbod-beheerder of gebruik-beheerder bedoeld. Hiervoor is geen afzonderlijke nieuwe rol vastgesteld. Volgens de autorisatiematrix mogen beide rollen gebruikers en rollen voor de eigen organisatie beheren.

De term **leveranciersrol** wordt hier gebruikt voor de rol waarmee een gebruiker namens een aanbieder werkt, in de matrix aangeduid als aanbod-beheerder. De relatie tussen deze termen moet in de definitieve inrichting eenduidig zijn.

# 3 Bevestigde uitgangspunten

## 3.1 Gebruikersbeheer door de organisatie

- Een beheerder mag gebruikers voor de eigen organisatie aanmaken en hun organisatierechten beheren.
- Beheerders beheren uitsluitend de organisatiekoppelingen waarvoor zij bevoegd zijn.
- Een organisatie is zelf verantwoordelijk voor continuïteit van het beheer, bijvoorbeeld bij vertrek of afwezigheid van een beheerder.
- Een beheerder kan rechten van een gebruiker direct intrekken.
- Er kunnen meerdere beheerders van een organisatie zijn.

## 3.2 Eerste beheeraccount

- De functioneel beheerder maakt het eerste beheeraccount voor een organisatie aan of fiatteert dit.
- De aanvrager beschikt minimaal over een e-mailadres met het domein van de website van de organisatie.
- Deze eis is een minimale controle; zij geeft de aanvrager niet automatisch beheerdersrechten.
- Na goedkeuring kan de organisatie zelf collega's toevoegen en beheren.

## 3.3 Organisatie gebonden rechten

- Aanbod-beheerders, gebruik-beheerders en gebruik-raadplegers zijn gekoppeld aan een organisatie.
- Een account zonder organisatiekoppeling heeft dezelfde toegang als een bezoeker zonder account.
- Rollen worden per organisatie toegekend. Rechten bij organisatie A geven geen bewerkrechten bij organisatie B.
- Eén account kan meerdere rollen bij meerdere organisaties hebben.
- Een gebruik-beheerder kan bijvoorbeeld voor meerdere gemeenten en meerdere samenwerkingen werken.

## 3.4 Werken namens één organisatie

- De gebruiker werkt steeds namens één actieve organisatie.
- Schakelen tussen organisaties kan zonder uitloggen en opnieuw inloggen.
- De interface maakt duidelijk welke organisatie actief is en maakt het wisselen eenvoudig.

## 3.5 Inactiviteit

- Rechten vervallen niet automatisch wanneer een account langdurig niet wordt gebruikt.
- De beheerder kan zien wanneer een gebruiker voor het laatst heeft ingelogd, zodat deze contact kan opnemen.
- De organisatie bepaalt zelf of bestaande rechten moeten worden aangepast of ingetrokken.

# 4 Aanmelden en toegang verkrijgen

## 4.1 Route via de beheerder

Een nieuwe gebruiker kan per e-mail contact opnemen met de beheerder van de organisatie. De beheerder beoordeelt de aanvraag en maakt de gebruiker handmatig aan, of koppelt een bestaand account aan de organisatie met de juiste rol.

Voor een bestaand account is een nieuwe organisatiekoppeling nodig, geen tweede persoonlijk account.

## 4.2 Registratieformulier nog te besluiten

Een formulier kan aanvragen op één plek verzamelen en de status inzichtelijk maken. Het vervangt de goedkeuring door een bevoegde beheerder niet.

**Voorgestelde stappen wanneer een formulier wordt ingevoerd:**

1. De aanvrager kiest een bestaande organisatie en vult naam en e-mailadres in.
2. De aanvrager bevestigt het e-mailadres.
3. De aanvraag verschijnt bij de beheerders van de gekozen organisatie.
4. Alle beheerders krijgen een melding, tenzij zij deze melding hebben uitgezet.
5. Een beheerder beoordeelt de aanvraag en bepaalt de toe te kennen rol.
6. Na goedkeuring wordt het account aan de organisatie gekoppeld met de toegekende rechten.
7. Bij afwijzing worden geen organisatierechten toegekend.

Tot goedkeuring geeft een aanvraag geen aanvullende toegang. Eventuele bestaande rechten voor andere organisaties blijven van toepassing.

**Bevestigd voor deze eventuele route:** alle beheerders van de organisatie krijgen een melding; zij kunnen deze melding aan- of uitzetten.

## 4.3 Valkuilen en voorgestelde maatregelen

| **Valkuil** | **Voorgestelde maatregel** |
| --- | --- |
| Iemand meldt zich zonder bevoegdheid bij een organisatie aan. | Laat een bevoegde beheerder iedere aanvraag beoordelen; geef nooit automatisch rechten op basis van alleen een e-maildomein. |
| Een externe medewerker gebruikt een ander domein. | Laat de beheerder deze medewerker beoordelen. Externe medewerkers die ingehuurd zijn krijgen veelal een mail adres van de organisatie en kunnen deze gebruiken. Mocht dit toch niet zo zijn, is het de keuze aan de organisatie zelf om dit te doen. Het advies is om dit niet te doen omdat het beheer op een later tijdstip minder inzichtelijk is. |
| Een gebruiker maakt voor elke organisatie een nieuw account. | Ondersteun aanvullende organisatiekoppelingen op het bestaande account. |
| Meerdere beheerders behandelen dezelfde aanvraag. | Toon de actuele status en wie de aanvraag heeft afgehandeld; voorkom dubbele verwerking. |
| Alle beheerders zetten meldingen uit. | Houd openstaande aanvragen zichtbaar in de applicatie via een melding of een overzicht. |
| Een aanvraag blijft liggen door een ontbrekende of inactieve beheerder. | Toon dat de aanvraag nog wacht; de organisatie blijft verantwoordelijk voor opvolging en continuïteit. |
| Het formulier wordt gebruikt voor ongewenste massale aanvragen. | Bevestig het e-mailadres en begrens herhaalde aanvragen. |

**Advies:** gebruik een formulier als aanvulling wanneer het inzicht in aanvragen en hun afhandeling voldoende waarde toevoegt. Behoud de mogelijkheid voor een beheerder om zelf een gebruiker toe te voegen. De keuze voor het formulier staat nog open.

# 5 Meerdere organisaties en organisatiekeuze

## Bevestigde werking

- Het account bevat afzonderlijke rollen en rechten per organisatie.
- De actieve organisatie bepaalt namens welke organisatie de gebruiker wijzigingen uitvoert.
- Het wisselen van organisatie verleent geen aanvullende rechten.

## Voorgestelde UX-uitwerking

- Toon de naam van de actieve organisatie voortdurend op een herkenbare plek.
- Bied een organisatiekiezer met uitsluitend organisaties waaraan het account is gekoppeld.
- Toon waar nodig de rol bij de geselecteerde organisatie.
- Handel niet-opgeslagen wijzigingen af voordat de gebruiker van organisatie wisselt.
- Toon bij het raadplegen van een andere gemeente duidelijk van welke organisatie de gegevens zijn en dat deze niet namens die gemeente worden bewerkt.

# 6 Aanbieders en afscherming van applicatielandschappen

## 6.1 Bevestigde afspraken

- Gebruikers met een leveranciersrol krijgen geen rechten om applicatielandschappen van gemeenten en/of samenwerkingen in te zien.
- Een gemeente of samenwerking kan zelf ook aanbieder zijn.
- Een gemeente kan deelnemen aan een community of stichting die als aanbieder optreedt. Veelal in de rol van afnemer
- De combinatie van gemeentelijke betrokkenheid en aanbodbeheer is uitsluitend bedoeld voor deze situaties. Dit is geen algemene mogelijkheid voor commerciële leveranciers om gemeentelijke gebruiksrechten te krijgen.
- Het optreden als aanbieder of het deelnemen aan een community of stichting verleent op zichzelf geen toegang tot gemeentelijke applicatielandschappen.
- Een aanbieder kan zien welke gemeenten en/of samenwerking zijn/haar applicaties heeft opgevoerd in haar applicatieoverzicht

## 6.2 Zichtbaarheid voor gemeenten en samenwerkingen

Gebruikers met de juiste gebruiksrechten kunnen het applicatielandschap van de eigen organisatie en dat van andere gemeenten en samenwerkingen raadplegen. Mogelijk worden bij andere organisaties bepaalde detailgegevens, zoals interne notities, afgeschermd. Over die beperking is nog geen besluit genomen.

| **Situatie** | **Uitgangspunt** |
| --- | --- |
| Eigen organisatie | Raadplegen en bewerken volgens de toegekende rol. |
| Andere gemeente of samenwerking | Raadplegen met bevoegde gebruiksrol; precieze zichtbaarheid van detailinformatie nog bepalen. |
| Leveranciersrol | Geen inzage in gemeentelijke applicatielandschappen. |
| Gemeente of samenwerking is ook aanbieder | Aanbodbeheer is mogelijk; de precieze samenloop met gebruiksrechten moet expliciet worden vastgelegd. |
| Gemeente is onderdeel van een community of stichting als aanbieder | Deze betrokkenheid geeft op zichzelf geen gemeentelijke gebruiksrechten. |
| Account zonder organisatiekoppeling | Dezelfde toegang als een bezoeker. |

**Samenloop van rollen expliciet maken**

De toegestane uitzonderingssituaties zijn benoemd. Nog te preciseren is hoe de uitsluiting voor de leveranciersrol werkt wanneer een gemeentelijke gebruiker óók aanbod beheert voor een gemeente, samenwerking, community of stichting. Blijven afzonderlijk toegekende gemeentelijke gebruiksrechten dan beschikbaar, of sluit de leveranciersrol deze op accountniveau uit? Alleen de actieve organisatie wisselen mag geen onbedoelde toegang opleveren.

## 6.3 Aandachtspunten bij de autorisatiematrix

De geraadpleegde matrix staat aanbod-beheerders toe om gebruiksstatistieken van hun eigen pakketten en dienstverlening te zien, maar geeft hun geen recht op het raadplegen van gebruik. Aanbieders zien het totaal aantal gemeenten en/of samenwerkingen die de applicatie hebben opgevoerd en kunnen door erop te klikken de gemeenten/samenwerkingen zien. Verdere informatie over het applicatielandschap is niet beschikbaar over het applicatieschap van de afnemers.

De eventuele afscherming van interne detailgegevens moet ook gelden voor exports, API's en andere manieren waarop dezelfde informatie wordt ontsloten.

# 7 Rechten intrekken en toegang beëindigen

## 7.1 Vertrek bij één organisatie

Een beheerder kan de rechten of de organisatiekoppeling van een gebruiker voor de eigen organisatie direct verwijderen. Vanaf dat moment mag de gebruiker geen handelingen meer uitvoeren waarvoor die rechten nodig waren.

Werkt de gebruiker ook voor andere organisaties, dan blijven die organisatiekoppelingen en rechten bestaan. Het verwijderen bij één gemeente verwijdert dus niet het gehele persoonlijke account.

**Voorbeeld:** een gebruiker beheert gemeente A, gemeente B en samenwerking C. De beheerder van gemeente A trekt de toegang tot A in. De gebruiker kan daarna nog werken voor B en C, volgens de daar toegekende rechten

Een belangrijk detail is wel dat het mailadres van de gebruiker niet meer van de organisatie kan zijn waar deze "vertrekt". Er zal dan een wijziging in het mail adres moeten komen.

## 7.2 Gevolg van intrekking

- Intrekken werkt ook als de gebruiker al is ingelogd: bestaande sessies mogen ingetrokken rechten niet blijven gebruiken.
- Het intrekken van één rol laat alleen de overige, nog geldige rechten bestaan.
- Na verwijdering van de laatste organisatiekoppeling heeft het account dezelfde toegang als een bezoeker.
- Het verwijderen van organisatierechten is een andere handeling dan het verwijderen of blokkeren van het gehele account.

# 8 Logging en inzicht voor beheerders

## Bevestigd

- Wijzigingen in gebruikersrechten worden gelogd.
- Een beheerder krijgt inzicht in de laatste inlog van gebruikers van de eigen organisatie.
- Inactiviteit leidt niet automatisch tot het vervallen van rechten.

## Voorgestelde inhoud van de logging

| **Gebeurtenis** | **Vast te leggen gegevens** |
| --- | --- |
| Gebruiker toegevoegd aan organisatie | Tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie en toegekende rollen. |
| Rol toegekend of gewijzigd | Tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie, oude en nieuwe rollen. |
| Rol of organisatiekoppeling ingetrokken | Tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie en ingetrokken rechten. |
| Eerste beheeraccount aangemaakt of gefiatteerd | Tijdstip, uitvoerende functioneel beheerder, betrokken gebruiker en organisatie. |
| Aanvraag goedgekeurd of afgewezen, indien formulier aanwezig | Tijdstip, uitvoerende beheerder, betrokken aanvraag, organisatie en besluit. |

Bewaar de herleidbaarheid van een wijziging ook nadat de bijbehorende organisatiekoppeling is verwijderd. Wie de logging mag raadplegen en hoelang deze wordt bewaard, moet nog worden bepaald.

De laatste inlog toont accountactiviteit. Bij gebruikers die voor meerdere organisaties werken, zegt dit niet automatisch wanneer zij voor een specifieke organisatie actief waren. Bepaal bij de uitwerking of naast de laatste inlog ook activiteit per organisatie gewenst is.

# 9 Uitwerking per PVE

| **PVE** | **Functionele uitwerking** |
| --- | --- |
| PVE-078 | Aanbod- en gebruik-beheerders kunnen zelfstandig gebruikers aan de eigen organisatie toevoegen en de rollen en organisatiekoppelingen beheren en intrekken. |
| PVE-079 | Rollen en rechten volgen de autorisatiematrix. Organisatiegebonden rollen worden per organisatie toegekend. De samenloop van aanbod- en gebruiksrollen wordt expliciet uitgewerkt. |
| PVE-080 | De functioneel beheerder maakt het eerste beheeraccount aan of fiatteert dit. De aanvrager heeft minimaal een e-mailadres met het domein van de organisatiewebsite. |
| PVE-081 | Aanbod-beheerders, gebruik-beheerders en gebruik-raadplegers zijn aan een organisatie gekoppeld. Zonder organisatiekoppeling heeft een account bezoekersrechten. |
| PVE-082 | Gebruikers kunnen de beheerder per e-mail om toegang vragen. Een formulier met fiattering is een open keuze. Indien dit wordt ingevoerd, ontvangen alle beheerders een uitschakelbare melding. |
| PVE-083 | Eén account kan voor meerdere organisaties werken, met afzonderlijke rollen en één actieve organisatie. Wisselen kan zonder opnieuw inloggen en moet duidelijk en eenvoudig zijn. |
| PVE-084 | Leveranciersrollen geven geen toegang tot gemeentelijke applicatielandschappen. Toegestane situaties waarin gemeenten of samenwerkingen zelf aanbieder zijn, worden expliciet afgebakend. Detailafscherming tussen gemeenten en samenwerkingen is nog te bepalen. |

# 10 Voorgestelde acceptatiecriteria

Onderstaande criteria vertalen de bevestigde afspraken naar controleerbaar gedrag. Criteria voor nog open keuzes worden na besluitvorming toegevoegd.

- ☐ Een aanbod-beheerder kan een gebruiker toevoegen aan de eigen organisatie.
- ☐ Een gebruik-beheerder kan een gebruiker toevoegen aan de eigen organisatie.
- ☐ Een organisatiebeheerder kan geen rechten wijzigen voor organisaties waarvoor deze geen beheerrechten heeft.
- ☐ Het eerste beheeraccount wordt pas actief met beheerdersrechten na aanmaak of fiattering door functioneel beheer en de afgesproken domeincontrole.
- ☐ Eén account kan verschillende rollen bij meerdere organisaties hebben.
- ☐ De actieve organisatie is duidelijk zichtbaar en kan zonder opnieuw inloggen worden gewisseld.
- ☐ Een wijziging wordt uitsluitend uitgevoerd voor de bedoelde organisatie en binnen de daar toegekende rechten.
- ☐ Een account zonder organisatiekoppeling heeft dezelfde toegang als een bezoeker.
- ☐ Een leveranciersrol verleent geen toegang tot gemeentelijke applicatielandschappen.
- ☐ Het intrekken van rechten werkt direct, ook binnen een bestaande sessie.
- ☐ Verwijdering van een organisatiekoppeling laat de rechten bij andere organisaties intact.
- ☐ Toekenning, wijziging en intrekking van rollen en organisatiekoppelingen zijn herleidbaar in de logging.
- ☐ De beheerder kan voor gebruikers van de eigen organisatie de laatste inlog zien.
- ☐ Langdurige inactiviteit leidt niet automatisch tot het intrekken van rechten.

# 11 Open besluiten en vervolgacties

- ☐ **Registratieformulier:** besluiten of dit naast de route via e-mail en handmatige toevoeging wordt ingevoerd.
- ☐ **Samenloop van rollen:** de precieze uitsluitingsregel bepalen voor gebruikers die in de toegestane uitzonderingssituaties zowel aanbod als gebruik beheren.
- ☐ **Detailinformatie:** bepalen welke gegevens alleen binnen de eigen organisatie zichtbaar zijn, bijvoorbeeld notities.
- ☐ **Statistieken voor aanbieders:** afbakenen welke gebruiksstatistieken zichtbaar blijven zonder toegang tot applicatielandschappen te geven.
- ☐ **Rollen toekennen:** vastleggen welke organisatiegebonden rollen een aanbod- of gebruik-beheerder mag toekennen; voorzieningsbrede rollen blijven apart afgebakend.
- ☐ **Laatste inlog:** bepalen of accountactiviteit voldoende is of ook activiteit per organisatie nodig is.
- ☐ **Logging:** raadpleegrechten en bewaartermijn bepalen.
- ☐ **Autorisatiematrix:** de gemaakte besluiten en de grenzen tussen eigen en andere organisaties verwerken.

De organisatie blijft verantwoordelijk voor continuïteit van het beheer. Er is geen automatische vervanging van de laatste beheerder, escalatietermijn of automatische intrekking bij inactiviteit afgesproken.

# 12 Autorisatiematrix

Onderstaande matrix is overgenomen uit de [autorisatiematrix op GitHub](https://github.com/VNG-Realisatie/Softwarecatalogus/blob/main/website/docs/AutorisatieMatrix.md) op 26 november 2026 (bronversie: 40d3d6ab8b8756f640dd6fc675d86e177f63bb5e). Alle rechten en verwijzingen zijn behouden.

**Legenda:** Ja = toegestaan binnen de aangegeven reikwijdte; Nee = niet toegestaan volgens de bronmatrix.

| **Functionaliteit** | **Link naar detailering** | **Aanbod-beheerder** | **Gebruik-beheerder** | **Gebruik-raadpleger** | **Functioneel beheerder** | **VNG-raadpleger** | **Bezoeker (was aanbod-raadpleger)** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Beheren gebruikers en rollen | [Toegangsbeveiliging](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-555385bb67ab4f2681ba9d174051fd30.html) | Ja (eigen organisatie) | Ja (eigen organisatie) | Nee | Ja (alles) | Nee | Nee |
| Beheren configuratie | [Beheren content en configuratie](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-efbe3b80784843b5814e636ab35ada49.html) | Nee | Nee | Nee | Ja (alles) | Nee | Nee |
| Beheren content | [Beheren content en configuratie](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-efbe3b80784843b5814e636ab35ada49.html) | Nee | Nee | Nee | Ja (alles) | Nee | Nee |
| Beheren organisaties | [Organisatie](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-2b4dbac4101a40d2ba58276e47a276ea.html) | Ja (eigen aanbod) | Ja (eigen organisatie) | Nee | Ja (alles) | Nee | Nee |
| Registreren extra organisatie informatie | [Organisatie](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-2b4dbac4101a40d2ba58276e47a276ea.html) | Ja (eigen organisatie) | Ja (eigen organisatie) | Nee | Ja (alles) | Nee | Nee |
| Ontsluiten organisaties | [Organisatie](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-2b4dbac4101a40d2ba58276e47a276ea.html) | Ja (eigen organisatie) | Ja (eigen organisatie) | Nee | Ja (alles) | Nee | Nee |
| Registreren gebruikte pakketten | [Gebruik](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-8f3fd01f6b974c0f85e43f514225e973.html) | Nee | Ja | Nee | Ja | Nee | Nee |
| Registreren koppelingen | [Gebruik](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-8f3fd01f6b974c0f85e43f514225e973.html) | Nee | Ja | Nee | Ja | Nee | Nee |
| Tonen statistieken gebruik | [Gebruik](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-8f3fd01f6b974c0f85e43f514225e973.html) | Ja (van eigen pakketten en dienstverlening) | Ja | Ja | Ja (alles) | Nee | Nee |
| Filteren pakketoverzicht | [Gebruik](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-8f3fd01f6b974c0f85e43f514225e973.html) | Nee | Ja (eigen pakketoverzicht) | Nee | Ja | Nee | Nee |
| Raadplegen gebruik | [Gebruik](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-8f3fd01f6b974c0f85e43f514225e973.html) | Nee | Ja | Ja | Ja | Nee | Nee |
| Gebruik exporteren | [Gebruik](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-8f3fd01f6b974c0f85e43f514225e973.html) | Nee | Ja | Nee | Ja | Nee | Nee |
| Registreren aangeboden pakketten | [Aanbod](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-0a04a95fc8b743089aa04706580e0dc3.html) | Ja | Ja | Nee | Ja | Nee | Nee |
| Aanbod exporteren | [Aanbod](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-0a04a95fc8b743089aa04706580e0dc3.html) | Ja | Ja | Nee | Ja | Nee | Nee |
| Raadplegen aanbod | [Aanbod](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-0a04a95fc8b743089aa04706580e0dc3.html) | Ja | Ja | Nee | Ja | Nee | Nee |
| Plotten op views | [Referentiearchitectuur](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-00da0c7e38764f8f82a57792dcddab00.html) | Ja | Ja | Ja | Ja | Ja | Nee |
| Importeren ArchiMate | [Referentiearchitectuur](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-00da0c7e38764f8f82a57792dcddab00.html) | Nee | Nee | Nee | Ja | Nee | Nee |
| Ontsluiten architectuur concepten | [Referentiearchitectuur](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-00da0c7e38764f8f82a57792dcddab00.html) | Nee | Nee | Nee | Ja | Nee | Nee |
| Exporteren ArchiMate | [Referentiearchitectuur](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-00da0c7e38764f8f82a57792dcddab00.html) | Ja | Ja | Ja | Ja | Ja | Nee |
| Raadplegen aanbod API |  | Nee | Nee | Nee | Ja | Nee | Nee |
| Database toegang informatietool | [Managementinformatie](https://vng-realisatie.github.io/Softwarecatalogus-Archi-repository/id-5af2e6f1-0ffa-403a-b8e5-1bf6153acfe1/views/id-6071c57cc54647b8b82a29df8c170bcf.html) | Nee | Nee | Nee | Ja | Nee | Nee |

**Relatie met deze uitwerking**

Deze tabel geeft de bronmatrix weer. De aanvullende afspraken en open besluiten in deze notitie blijven afzonderlijk herkenbaar, waaronder de organisatiegebonden rechten, de samenloop van rollen en de afscherming van detailinformatie. Een Ja zonder verdere toelichting in de bron bepaalt niet zelfstandig de reikwijdte voor andere organisaties.
