---
id: niet-functioneel
type: specificaties
functiegebied: Niet-functionele eisen
pve:
- '87'
- '88'
- '89'
- '90'
- '91'
- '92'
- '94'
- '95'
- '96'
- '97'
- '98'
- '99'
- '100'
- '101'
- '102'
- '103'
bijgewerkt: 2026-12-10
---

# Niet-functionele eisen

Specificaties voor de niet-functionele eisen van het PvE (86–103), ingedeeld naar hun functionaliteitgroepen. Twee ervan zijn elders uitgewerkt en staan hier alleen in het overzicht: *API* (86) en *Informatiemodel* (93), in [API en informatiemodel](../informatiemodel%20en%20begrippen/api-en-informatiemodel.md). Wat de bronnen toevoegen, is voortschrijdend inzicht op deze eisen en staat bij de eis die het uitwerkt; er zijn geen nieuwe eisen. De termen staan in [Begrippen](../informatiemodel%20en%20begrippen/begrippen.md). Deze eisen gelden voor de hele catalogus; de eisen per functiegebied verwijzen ernaar. Er is geen swimlane: deze eisen beschrijven geen proces.

## Bronnen

Welke bronnen er zijn, welke status ze hebben, welke voorgaat en hoe een criterium naar een bron verwijst, staat in [Bronnen](../../docs/bronnen.md). Voor dit functiegebied:

Geen document werkt deze eisen uit; het [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) legt alleen de logging van rechten vast (§8), die deel is van de audit-logging ([90](#90-logging-van-activiteiten)). Het [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) heeft van de niet-functionele eisen alleen 86 en 93. Het [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) (referentie voor standaarden) kent Digitoegankelijk met EN 301 549 (WCAG 2.1), DKIM, SPF, STARTTLS en DANE, en IPv6 en IPv4, niet DMARC. Vijf issues zijn goedgekeurd en vullen aan: [#87](../../bronduidingen/issues/87.md) (102), [#92](../../bronduidingen/issues/92.md) (97), [#97](../../bronduidingen/issues/97.md) (92), [#99](../../bronduidingen/issues/99.md) (90) en [#100](../../bronduidingen/issues/100.md) (89). Waar het PvE niet objectief toetsbaar is, besliste de redacteur per eis of er criteria bij komen (2026-12-03); de open source eis vervalt, omdat de catalogus wordt gebouwd op een platform van de leverancier dat geen open source is (besluit van de redacteur, 2026-12-03).

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [86](../informatiemodel%20en%20begrippen/api-en-informatiemodel.md#86-api-first-volgens-de-nl-api-strategie) | API-first volgens de NL API-strategie (in API en informatiemodel) | Standaarden | Eis | aanvullend | voorgesteld |
| [87](#87-expertise-binnen-twee-kalenderdagen) | Expertise binnen twee kalenderdagen | Beheerorganisatie | Wens | bestaand | baseline |
| [88](#88-intuïtief-en-eenvoudig-te-gebruiken) | Intuïtief en eenvoudig te gebruiken | Gebruikersvriendelijk | Eis | aanvullend | voorgesteld |
| [89](#89-digitale-toegankelijkheid) | Digitale toegankelijkheid | Toegankelijkheid | Eis | gewijzigd | voorgesteld |
| [90](#90-logging-van-activiteiten) | Logging van activiteiten | Logging activiteiten | Wens | aanvullend | voorgesteld |
| [91](#91-internetstandaarden) | Internetstandaarden | Standaarden | Eis | aanvullend | voorgesteld |
| [92](#92-inloggen-met-twee-factoren) | Inloggen met twee factoren | — | Eis | gewijzigd | voorgesteld |
| [93](../informatiemodel%20en%20begrippen/api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel) | Gebaseerd op het informatiemodel (in API en informatiemodel) | — | Eis | aanvullend | voorgesteld |
| [94](#94-dkim-en-dmarc-voor-e-mail) | DKIM en DMARC voor e-mail | Standaarden | Eis | aanvullend | voorgesteld |
| [95](#95-documentatie-van-architectuur-en-componenten) | Documentatie van architectuur en componenten | Herbruikbaarheid | Eis | gewijzigd | voorgesteld |
| [96](#96-modulariteit) | Modulariteit | Modulariteit | Eis | bestaand | baseline |
| [97](#97-webstatistieken) | Webstatistieken | Techniek | Eis | gewijzigd | voorgesteld |
| [98](#98-toekomstvaste-techniek) | Toekomstvaste techniek | Techniek | Eis | bestaand | baseline |
| [99](#99-open-source-softwareplatform) | Open source softwareplatform | Aanpasbaarheid | Wens | vervallen | voorgesteld |
| [100](#100-installeerbaar-op-een-gestandaardiseerd-platform) | Installeerbaar op een gestandaardiseerd platform | Installeerbaarheid | Eis | bestaand | baseline |
| [101](#101-otap-omgevingen) | OTAP-omgevingen | OTAP omgeving | Eis | aanvullend | voorgesteld |
| [102](#102-informeren-bij-een-fout) | Informeren bij een fout | — | Eis | aanvullend | voorgesteld |
| [103](#103-eerst-volledig-testen) | Eerst volledig testen | Testen | Eis | aanvullend | voorgesteld |

Hoe de issues van deze eisen zijn gebruikt, en welke voorstellen uit issues geen specificatie zijn, staat in [Issues als achtergrond](../../docs/issues.md); die pagina is geen onderdeel van de specificatie.

## Betrouwbaarheid

### 87 Expertise binnen twee kalenderdagen

| Kenmerk | Waarde |
|---|---|
| PvE 87 | "De Leverancier borgt dat altijd binnen 2 kalenderdagen en tegen marktconforme tarieven expertise beschikbaar is voor ondersteuning bij onder meer het voorbereiden van een mogelijk wijzigingsverzoek" Rol en organisatie: geen. |
| Omschrijving | De leverancier zorgt dat binnen twee kalenderdagen een deskundige beschikbaar is, tegen marktconforme tarieven, onder meer om een wijzigingsverzoek voor te bereiden. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — beheerorganisatie |
| Prioriteit | Wens |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 87](../../bronduidingen/documenten/pve-bijlage-1-2.md) |

**Acceptatiecriteria**

- De leverancier borgt dat altijd binnen 2 kalenderdagen en tegen marktconforme tarieven expertise beschikbaar is voor ondersteuning bij onder meer het voorbereiden van een mogelijk wijzigingsverzoek ([PvE 87](../../bronduidingen/documenten/pve-bijlage-1-2.md)).

## Bruikbaarheid

### 88 Intuïtief en eenvoudig te gebruiken

| Kenmerk | Waarde |
|---|---|
| PvE 88 | "De gebruikersinterface moet intuïtief en eenvoudig te gebruiken zijn, zodat gebruikers zonder uitgebreide training of technische kennis zelfstandig kunnen navigeren en taken uitvoeren. Het ontwerp moet consistent zijn met gangbare UX-principes, met duidelijke visuele feedback en logische workflows, en mag geen onnodige complexiteit bevatten. Voorkomen gebruikersfouten - De Softwarecatalogus valideert de invoer van metadata - Bij fouten worden aanwijzingen gegeven hoe de fout hersteld kan worden" Rol en organisatie: geen. |
| Omschrijving | Gebruikers voeren hun taken zelfstandig uit, zonder training; dat wordt aangetoond met een gebruikerstest per groep op de acceptatieomgeving. De catalogus controleert invoer tegen het informatiemodel en meldt een fout bij het veld, met een aanwijzing voor herstel. Wat dat betekent voor teksten, invoervelden, formulieren, patronen en vormgeving, staat in [UX](ux.md) (88a–88h). |
| Informatiemodel | De verplichte gegevens, formaten en waardenlijsten van [Informatiemodel](../informatiemodel%20en%20begrippen/informatiemodel.md) bepalen de controle van invoer. |
| Type | Niet-functioneel — bruikbaarheid |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md) |

**Acceptatiecriteria**

- Gebruikers kunnen zonder uitgebreide training of technische kennis zelfstandig navigeren en taken uitvoeren; het ontwerp volgt gangbare UX-principes, met duidelijke visuele feedback en logische workflows, zonder onnodige complexiteit ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Dat wordt aangetoond met een gebruikerstest op de acceptatieomgeving, met minstens vijf gebruikers per groep (aanbieder, gemeente, bezoeker), die zonder uitleg vooraf de taken van hun rol uitvoeren, zoals zoeken en vergelijken, een applicatie registreren, gebruik registreren en een collega toegang geven. VNG stelt de taken en de drempel vast.
- De catalogus valideert de invoer van metadata, en geeft bij fouten aanwijzingen hoe de fout hersteld kan worden ([PvE 88](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Elke invoer wordt bij het invoeren gecontroleerd tegen het informatiemodel (verplicht, formaat, waardenlijst); de melding staat bij het veld. Hoe een fout wordt gemeld, staat in [102](#102-informeren-bij-een-fout).
- De uitwerking van de gangbare UX-principes, als toetsbare eisen voor elk scherm, staat in [UX 88a–88h](ux.md) (besluit van de redacteur, 2026-12-10).

### 89 Digitale toegankelijkheid

| Kenmerk | Waarde |
|---|---|
| PvE 89 | "De softwarecatalogus voldoet aan de eisen van digitoegankelijk (https://www.digitoegankelijk.nl/)" Rol en organisatie: geen; reden: wettelijke eis. |
| Omschrijving | De catalogus is digitaal toegankelijk volgens de wet, minstens met status B van Digitoegankelijk, en voldoet aan WCAG 2.2 niveau AA. De leverancier toont aan dat pagina's technisch foutloos zijn in de checkers Axe en WAVE; de inhoudelijke toets doet VNG. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — bruikbaarheid (toegankelijkheid), wettelijke eis |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 89](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#100](../../bronduidingen/issues/100.md) (goedgekeurd, r3, r5); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) |

**Acceptatiecriteria**

- De catalogus voldoet aan de eisen van Digitoegankelijk ([PvE 89](../../bronduidingen/documenten/pve-bijlage-1-2.md)): "Het doel is om uiteindelijk digitaal toegankelijk te zijn en te voldoen aan de wet, waarbij het minimale niveau B is." ([#100](../../bronduidingen/issues/100.md) r5). Niveau B is de status *voldoet gedeeltelijk* van de toegankelijkheidsverklaring; de wettelijke norm is EN 301 549 met WCAG 2.1, de versie van Digitoegankelijk in het [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md).
- De catalogus voldoet aan WCAG 2.2 niveau AA; dat omvat WCAG 2.1 en voegt onder meer 2.5.8 (doelgrootte), 3.3.7 (geen dubbele invoer) en 3.3.8 (toegankelijk inloggen) toe (besluit van de redacteur, 2026-12-10). De WCAG-criteria in [UX](ux.md) gelden via deze eis.
- Een aantal pagina's wordt technisch getoetst met de Axe accessibility checker en WAVE ([#100](../../bronduidingen/issues/100.md) r5), met een score van 100%: "Inhoudelijk zullen we het zelf moeten doen, maar dan is het technisch gedeelte in ieder geval afgerond." ([#100](../../bronduidingen/issues/100.md) r3).
- De huisstijl wordt toegepast met kleuren die voldoen aan het contrastcriterium van WCAG: "er zijn meer opties qua kleuren mogelijk waardoor de contrastratio verbeterd" ([#100](../../bronduidingen/issues/100.md) r3).
- Gepubliceerde content: zie [Beheren content en configuratie 24](beheren-content-en-configuratie.md#24-content-publiceren); bediening van views met het toetsenbord: zie [Referentiearchitectuur 77](referentiearchitectuur.md#77-applicatieoverzichten-plotten-op-een-view).

## Informatiebeveiliging

### 90 Logging van activiteiten

| Kenmerk | Waarde |
|---|---|
| PvE 90 | "Inschrijver borgt dat alle activiteiten, ook die van Eindgebruikers en Beheerders worden vastgelegd in audit-/ logbestanden. Dit zodanig beveiligd dat deze bestanden niet zomaar kunnen worden ingezien, gewijzigd of verwijderd door hiertoe niet bevoegd personeel Inschrijver borgt dat een logregel minimaal het volgende bevat: 1. Waar mogelijk een tot een natuurlijke persoon herleidbare identificatie. 2. Waar mogelijk de identiteit van het werkstation of de locatie. 3. Het object waar de handeling op werd uitgevoerd. 4. Het resultaat van de handeling. 5. De gebeurtenis. 6. De datum en het tijdstip van de gebeurtenis." Rol en organisatie: geen. |
| Omschrijving | De catalogus legt activiteiten vast in drie registraties: de audit-logging (wie deed wat wanneer, met de persoon), de technische logging (fouten, prestaties en monitoring, voor beheer en leverancier) en de gebruiksgebeurtenissen (raadplegen per organisatie, zonder persoon). De audit-logging beantwoordt vragen als wie de laatste wijziging deed, wat er gebeurde bij een samenvoeging en welke inlogpogingen er waren; de statistieken van [Aanbod 20](aanbod.md#20-statistieken) en trends per maand komen uit de audit-logging en de gebruiksgebeurtenissen. Niemand kan de logging wijzigen of verwijderen. |
| Informatiemodel | Geen objecten: logging is gedrag, geen gegeven van het informatiemodel (besluit van de redacteur, 2026-12-03, bij [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven)). |
| Type | Niet-functioneel — beveiliging (logging) |
| Prioriteit | Wens |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 90](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#99](../../bronduidingen/issues/99.md) (goedgekeurd, r10); [Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §8 |

**Acceptatiecriteria**

*Drie registraties*

- Alle activiteiten, ook die van eindgebruikers en beheerders, worden vastgelegd ([PvE 90](../../bronduidingen/documenten/pve-bijlage-1-2.md)), in drie registraties met elk een eigen doel: de audit-logging, de technische logging en de gebruiksgebeurtenissen.
- Een webstatistiekenpakket ([97](#97-webstatistieken)) is geen van de drie en is geen bron voor de statistieken van de catalogus.

*Audit-logging*

- De audit-logging legt vast wie wat wanneer deed: wijzigingen van gegevens, samenvoegen, inloggen en mislukte inlogpogingen, uitloggen, export en import, wisselen van actieve organisatie, en toekennen, wijzigen en intrekken van rechten.
- Een logregel bevat minimaal: waar mogelijk een tot een natuurlijke persoon herleidbare identificatie; waar mogelijk de identiteit van het werkstation of de locatie; het object waarop de handeling werd uitgevoerd; het resultaat van de handeling; de gebeurtenis; de datum en het tijdstip ([PvE 90](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De identificatie is het account, met de actieve organisatie; het werkstation of de locatie is het IP-adres met de user agent.
- De logging van rechten, met de gegevens per gebeurtenis, staat in [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven) en is een deel van de audit-logging.
- De audit-logging beantwoordt ten minste deze vragen ([#99](../../bronduidingen/issues/99.md) r10):
  - "welke gebruiker de laatste wijziging heeft uitgevoerd bij een organisatie, applicatie, dienst of koppeling";
  - "Welke acties er zijn uitgevoerd bij een merge van twee organisatie of applicaties.";
  - "Inlogpogingen, zodat helder wordt of er hack-pogingen uitgevoerd worden/zijn.";
  - "welke applicaties zijn opgevoerd en door welke organisatie";
  - "hoeveel applicaties worden er per maand door gemeenten, samenwerkingen of leveranciers opgevoerd. Het aantal wijzigingen per maand."
- De audit-logging kan niet zomaar worden ingezien, gewijzigd of verwijderd door hiertoe niet bevoegd personeel ([PvE 90](../../bronduidingen/documenten/pve-bijlage-1-2.md)). Niemand kan haar wijzigen of verwijderen, ook een functioneel beheerder niet; alleen na de bewaartermijn verwijdert de catalogus haar automatisch. De functioneel beheerder raadpleegt alle audit-logging, een beheerder van een organisatie die van de eigen organisatie.

*Technische logging*

- De technische logging legt fouten, prestaties en de werking van de catalogus vast, voor monitoring, het verbeteren van de prestaties en het oplossen van storingen. Het beheer van de catalogus en de leverancier raadplegen haar.
- De technische logging bevat zo min mogelijk persoonsgegevens, en is geen bron voor statistieken.

*Gebruiksgebeurtenissen*

- De catalogus legt raadplegen vast als gebeurtenis met de organisatie en zonder de persoon: zoekopdrachten, bekeken applicaties, vergelijkingen, geladen views en exports.
- De statistieken van [Aanbod 20](aanbod.md#20-statistieken) en de trends per maand komen uit de audit-logging en de gebruiksgebeurtenissen.

*Bewaartermijnen*

- De audit-logging, met de logging van rechten, wordt 2 jaar bewaard, de technische logging 3 maanden en de gebruiksgebeurtenissen 5 jaar. Daarna verwijdert de catalogus ze automatisch.
- De tellingen per maand voor de statistieken blijven daarna bestaan; ze bevatten geen persoonsgegevens.

### 91 Internetstandaarden

| Kenmerk | Waarde |
|---|---|
| PvE 91 | "De site softwarecatalogus.nl gebruikt alle door https://nl.internet.nl/ geteste internetstandaarden op de juiste manier. In de nl.internet.nl websitetest scoort de domeinnaam Softwarecatalogus.nl 100%." Rol en organisatie: geen. |
| Omschrijving | Elk domein waarop de catalogus of haar API's in productie draaien, scoort 100% in de websitetest van internet.nl, bij oplevering en na elke wijziging van de hosting. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — beveiliging (standaarden) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 91](../../bronduidingen/documenten/pve-bijlage-1-2.md); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) |

**Acceptatiecriteria**

- De site softwarecatalogus.nl gebruikt alle door internet.nl geteste internetstandaarden op de juiste manier, en scoort 100% in de websitetest van internet.nl ([PvE 91](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Dat geldt voor elk domein en subdomein waarop de catalogus of haar API's in productie draaien.
- De score geldt bij oplevering en na elke wijziging van de hosting.
- Het domein van de e-mail: zie [94](#94-dkim-en-dmarc-voor-e-mail).

### 92 Inloggen met twee factoren

| Kenmerk | Waarde |
|---|---|
| PvE 92 | "Voor het beheren van gegevens hebben alleen geautoriseerde gebruikers toegang tot de Softwarecatalogus Inloggen met 2 factor authenticatie • Een username, password (iets weten) • Een (TOTP) token, gegenereerd met een app op eigen telefoon of laptop (iets hebben) Ondersteuning voor role based access control. • Beheerders krijgen toegang tot de beheerschermen op basis van een rol én een organisatie Mogelijke rollen zijn bijvoorbeeld: Aanbod- en gebruik-beheerder, Ciso, …" Rol en organisatie: geen. |
| Omschrijving | Alleen geautoriseerde gebruikers beheren gegevens. Elk account logt in met meerfactorauthenticatie: een wachtwoord en, als standaard, een TOTP-code uit een app; een andere tweede factor is er als terugval. Elk publiek formulier is beschermd tegen spam en misbruik. De toegang volgt een rol én een organisatie, uitgewerkt in [Toegangsbeveiliging](toegangsbeveiliging.md). |
| Informatiemodel | Account, Accountkoppeling met Gebruikersrol ([informatiemodel](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#organisatie-view-informatiedomein-organisatie); [Informatiemodel](../informatiemodel%20en%20begrippen/informatiemodel.md#account-accountkoppeling-en-contactpersoon)). |
| Type | Niet-functioneel — beveiliging (authenticatie, autorisatie) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 92](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#97](../../bronduidingen/issues/97.md) (goedgekeurd, r5) |

**Acceptatiecriteria**

- Voor het beheren van gegevens hebben alleen geautoriseerde gebruikers toegang tot de catalogus ([PvE 92](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Elk account logt in met twee factoren, ook een raadpleger.
- "Vanuit de IBD is alleen aangegeven dat er MFA nodig is. Bij voorkeur met een authenticator (TOTP) code." ([#97](../../bronduidingen/issues/97.md) r5)
- De standaard is "Een username, password (iets weten)" met "Een (TOTP) token, gegenereerd met een app op eigen telefoon of laptop (iets hebben)" ([PvE 92](../../bronduidingen/documenten/pve-bijlage-1-2.md)). Een andere tweede factor, zoals een code per e-mail, is er als terugval, bijvoorbeeld als de gebruiker zijn app kwijt is.
- Beheerders krijgen toegang tot de beheerschermen op basis van een rol én een organisatie ([PvE 92](../../bronduidingen/documenten/pve-bijlage-1-2.md)): de gebruikersrollen per accountkoppeling, de rechten en de actieve organisatie staan in [Toegangsbeveiliging 79](toegangsbeveiliging.md#79-gebruikersrollen-en-rechten) en [83](toegangsbeveiliging.md#83-meerdere-organisaties-met-één-account); de rol CISO komt bij de IBD-wensen ([todo](../../todo.md)).
- Een externe toepassing die de besloten API's gebruikt: zie [API en informatiemodel 105](../informatiemodel%20en%20begrippen/api-en-informatiemodel.md#105-het-gebruik-lezen-via-een-besloten-api).
- Elk publiek formulier, waarmee een bezoeker zonder in te loggen gegevens instuurt, is beschermd met een spamfilter, de bevestiging van het e-mailadres via een bevestigingsmail, en aanvullende controles. Pas na de bevestiging wordt wat is ingestuurd, in behandeling genomen. Nu zijn dat het aanmelden van een organisatie ([Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)) en het vragen van toegang ([Toegangsbeveiliging 82](toegangsbeveiliging.md#82-toegang-vragen-bij-een-bestaande-organisatie)); de regel geldt ook voor elk publiek formulier dat erbij komt.

**Open vragen**

- **Controles bij publieke formulieren.** Welke spamfilter en aanvullende controles de catalogus overneemt van GEMMA Online. Het formulier daar toont alleen de bevestiging van het e-mailadres en de beoordeling door een beheerder, geen captcha; wat op de server gebeurt, is een *vraag aan ArchiXL* ([todo](../../todo.md)).

## Mail

### 94 DKIM en DMARC voor e-mail

| Kenmerk | Waarde |
|---|---|
| PvE 94 | "De standaarden DKIM en DMARC zijn vereist voor het versturen van e-mails. Bijvoorbeeld voor het ondersteunen van het proces voor als je je wachtwoord bent vergeten - DKIM faciliteert van het vaststellen van organisatorische herkomst voor e-mail afkomstig van overheidsdomeinen, als deze over een onbeveiligde, publieke internetverbinding wordt verstuurd wanneer verdere authenticatie ontbreekt. - DMARC is een standaard die het voor organisaties mogelijk maakt om te bepalen hoe e-mailproviders, omgaan met e-mail waarvan niet kan worden vastgesteld dat deze afkomstig is van het eigen domein. Hierdoor kunnen organisaties voorkomen dat anderen e-mails versturen namens het e-maildomein van de organisatie." Rol en organisatie: geen. |
| Omschrijving | Elke e-mail van de catalogus, zoals een uitnodiging, een melding of het herstel van een wachtwoord, wordt verstuurd met DKIM en DMARC; het domein waarvandaan de catalogus mailt, scoort 100% in de e-mailtest van internet.nl. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — beveiliging (standaarden, e-mail) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 94](../../bronduidingen/documenten/pve-bijlage-1-2.md); [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md) |

**Acceptatiecriteria**

- De standaarden DKIM en DMARC zijn vereist voor het versturen van e-mails, bijvoorbeeld voor het herstel van een vergeten wachtwoord ([PvE 94](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het domein waarvandaan de catalogus mailt, scoort 100% in de e-mailtest van internet.nl, met een DMARC-beleid `reject` of `quarantine`.

## Onderhoudbaarheid

### 95 Documentatie van architectuur en componenten

| Kenmerk | Waarde |
|---|---|
| PvE 95 | "Herbruikbaarheid - De broncode van (maatwerk)componenten is beschikbaar als open source software met een EUPL-licentie. - De broncode is goed gedocumenteerd - De broncode wordt beheerd in een git-repository van VNG Realisatie" Rol en organisatie: geen. |
| Omschrijving | De leverancier documenteert de architectuur en de componenten van de catalogus. De broncode is geen open source en wordt niet beheerd in een repository van VNG Realisatie: de catalogus draait op een platform van de leverancier dat geen open source is, en de broncode van het maatwerk werkt niet zonder dat platform. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — onderhoudbaarheid (documentatie) |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 95](../../bronduidingen/documenten/pve-bijlage-1-2.md) |

**Acceptatiecriteria**

- De leverancier levert een beschrijving van de architectuur en van de componenten van de catalogus.
- Open source met een EUPL-licentie en beheer in een git-repository van VNG Realisatie ([PvE 95](../../bronduidingen/documenten/pve-bijlage-1-2.md)) vervallen: de catalogus wordt gebouwd op een platform van de leverancier dat geen open source is, en de broncode van het maatwerk heeft zonder dat platform weinig meerwaarde.

### 96 Modulariteit

| Kenmerk | Waarde |
|---|---|
| PvE 96 | "Proceslogica en bedrijfsregels zijn los van elkaar en los van de interactie naar gebruikers instelbaar." Rol en organisatie: geen. |
| Omschrijving | Proceslogica en bedrijfsregels zijn los van elkaar en los van de interactie met gebruikers in te stellen. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — onderhoudbaarheid (modulariteit) |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 96](../../bronduidingen/documenten/pve-bijlage-1-2.md) |

**Acceptatiecriteria**

- Proceslogica en bedrijfsregels zijn los van elkaar en los van de interactie naar gebruikers instelbaar ([PvE 96](../../bronduidingen/documenten/pve-bijlage-1-2.md)).

### 97 Webstatistieken

| Kenmerk | Waarde |
|---|---|
| PvE 97 | "Als functioneel beheerder wil ik inzicht in het gebruik van de softwarecatalogus door middel van een open source en confrom privacy omgeving ingericht webstatistiekenpakket, zoals Matomo." Rol: Functioneel beheerder. |
| Omschrijving | De functioneel beheerder krijgt inzicht in het bezoek en het gebruik van de catalogus, om verbeteringen te kiezen, met het webstatistiekenpakket dat VNG aanwijst (nu Piwik PRO, dat VNG.nl gebruikt), privacyvriendelijk ingericht. De statistieken voor raadplegers komen niet uit deze applicatie ([90](#90-logging-van-activiteiten)). |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — onderhoudbaarheid (inzicht in gebruik), privacy |
| Prioriteit | Eis |
| Herkomst | gewijzigd |
| Status | voorgesteld |
| Bronnen | [PvE 97](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#92](../../bronduidingen/issues/92.md) (goedgekeurd, r3, r4) |

**Acceptatiecriteria**

- De functioneel beheerder heeft inzicht in het gebruik van de catalogus met een webstatistiekenpakket dat conform privacy is ingericht ([PvE 97](../../bronduidingen/documenten/pve-bijlage-1-2.md)), "zodat ik inzicht krijg in het bezoek en gebruik van de softwarecatalogus en op basis daarvan keuzes kan maken voor verbeteringen" ([#92](../../bronduidingen/issues/92.md) r3).
- "Binnen VNG.nl wordt gebruik gemaakt van Piwik Pro. Er is bevestigd dat de softwarecatalogus er ook gebruik van kan maken." ([#92](../../bronduidingen/issues/92.md) r4) De catalogus gebruikt het webstatistiekenpakket dat VNG aanwijst; het hoeft geen open source te zijn.
- Conform privacy betekent: geen toestemming van de bezoeker nodig, IP-adressen ingekort, geen koppeling met accounts, en de gegevens blijven in de EU.

### 98 Toekomstvaste techniek

| Kenmerk | Waarde |
|---|---|
| PvE 98 | "De techniek (programmeertaal, packages, tooling) die gebruikt wordt voor de ontwikkeling van de nieuwe softwarecatalogus, is toekomstvast. Er zijn in Nederland minimaal 100 ontwikkelaars die deze tooling gebruikt en hier kennis van heeft" Rol en organisatie: geen. |
| Omschrijving | De techniek waarmee de catalogus wordt ontwikkeld, is toekomstvast: in Nederland kennen minstens 100 ontwikkelaars haar. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — onderhoudbaarheid (techniek) |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 98](../../bronduidingen/documenten/pve-bijlage-1-2.md) |

**Acceptatiecriteria**

- De techniek (programmeertaal, packages, tooling) voor de ontwikkeling van de catalogus is toekomstvast; er zijn in Nederland minimaal 100 ontwikkelaars die deze tooling gebruiken en er kennis van hebben ([PvE 98](../../bronduidingen/documenten/pve-bijlage-1-2.md)).

## Overdraagbaarheid

### 99 Open source softwareplatform

| Kenmerk | Waarde |
|---|---|
| PvE 99 | "Softwareplatform - De Softwarecatalogus wordt gerealiseerd met open source software componenten - De gebruikte ‘technologie stack’ bestaat uit gangbare componenten met een levendige community - Er wordt altijd gebruik gemaakt van door de community supported versies." Rol en organisatie: geen. |
| Omschrijving | Vervallen: de catalogus wordt gebouwd op een platform van de leverancier dat geen open source is. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — overdraagbaarheid |
| Prioriteit | Wens |
| Herkomst | vervallen |
| Status | voorgesteld |
| Bronnen | [PvE 99](../../bronduidingen/documenten/pve-bijlage-1-2.md) |

**Acceptatiecriteria**

- De wens vervalt: de catalogus wordt gebouwd op een platform van de leverancier dat geen open source is.

### 100 Installeerbaar op een gestandaardiseerd platform

| Kenmerk | Waarde |
|---|---|
| PvE 100 | "Componenten zijn out-of-the-box geschikt voor installatie binnen een gestandaardiseerde (cloud-)infrastructuur platform (bijvoorbeeld Haven[1]). - De componenten zijn geautomatiseerd te testen en deployen middels een CI/CD pipeline - Het doorlopen van de pipeline duurt max 1 uur - De voorziening dient als container op (bijvoorbeeld een kubernetes) infrastructuur te kunnen worden gedeployed" Rol en organisatie: geen. |
| Omschrijving | De componenten zijn zonder aanpassing te installeren op een gestandaardiseerd (cloud-)platform, als container, met een pipeline die test en installeert in ten hoogste een uur. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — overdraagbaarheid (installeerbaarheid) |
| Prioriteit | Eis |
| Herkomst | bestaand |
| Status | baseline |
| Bronnen | [PvE 100](../../bronduidingen/documenten/pve-bijlage-1-2.md) |

**Acceptatiecriteria**

- Componenten zijn out-of-the-box geschikt voor installatie binnen een gestandaardiseerd (cloud-)infrastructuurplatform, bijvoorbeeld Haven ([PvE 100](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De componenten zijn geautomatiseerd te testen en te deployen met een CI/CD-pipeline; het doorlopen van de pipeline duurt ten hoogste 1 uur ([PvE 100](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- De voorziening is als container te deployen op een infrastructuur zoals Kubernetes ([PvE 100](../../bronduidingen/documenten/pve-bijlage-1-2.md)).

### 101 OTAP-omgevingen

| Kenmerk | Waarde |
|---|---|
| PvE 101 | "Voor de softwarecatalogus is een ontwikkel, test, acceptatie en productie-omgeving (OTAP) ingericht waarbij VNG en gemeenten toegang hebben tot de acceptatie en productieomgeving." Rol en organisatie: geen. |
| Omschrijving | Er zijn een ontwikkel-, test-, acceptatie- en productieomgeving, centraal ingericht met elk een vast adres; VNG en gemeenten hebben toegang tot acceptatie en productie. Acceptatie draait de versie die naar productie gaat, zonder persoonsgegevens uit productie. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — overdraagbaarheid (omgevingen) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 101](../../bronduidingen/documenten/pve-bijlage-1-2.md) |

**Acceptatiecriteria**

- Voor de catalogus is een ontwikkel-, test-, acceptatie- en productieomgeving (OTAP) ingericht; VNG en gemeenten hebben toegang tot de acceptatie- en de productieomgeving ([PvE 101](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Elke omgeving is centraal ingericht, met een vast adres dat VNG kent.
- De acceptatieomgeving draait de versie die naar productie gaat.
- De acceptatieomgeving werkt met een geanonimiseerde kopie van productie of met testgegevens, niet met persoonsgegevens uit productie.

## Toegankelijkheid

### 102 Informeren bij een fout

| Kenmerk | Waarde |
|---|---|
| PvE 102 | "Als gebruiker wil ik op een juiste manier geïnformeerd worden door het systeem wanneer er een fout optreedt en wat de oorzaak hier van is, zodat ik op basis van deze informatie de juiste actie kan inzetten." Rol en organisatie: geen. |
| Omschrijving | Bij een fout ziet de gebruiker in het scherm wat er misging en wat hij kan doen (tekst: [UX 88b](ux.md#88b-teksten); plaats en werking: [UX 88d](ux.md#88d-formulieren)), bij het veld als de fout in een veld zit; zijn invoer blijft bewaard. Duurt een handeling lang, zoals het opbouwen van een view, dan ziet hij dat het systeem bezig is. De tekst van een foutmelding beheert de functioneel beheerder ([Beheren content en configuratie 23](beheren-content-en-configuratie.md#23-toelichtende-teksten-en-foutmeldingen)). |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — bruikbaarheid (meldingen) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 102](../../bronduidingen/documenten/pve-bijlage-1-2.md); [#87](../../bronduidingen/issues/87.md) (goedgekeurd, r3) |

**Acceptatiecriteria**

- De gebruiker wordt op een juiste manier geïnformeerd wanneer er een fout optreedt en wat de oorzaak is, zodat hij de juiste actie kan inzetten ([PvE 102](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Het gaat om meldingen in het scherm, niet om de logging van het systeem: "dit gaat meer over de voorkant van de softwarecatalogus" ([#87](../../bronduidingen/issues/87.md) r3). Wat het systeem vastlegt, staat in [90](#90-logging-van-activiteiten).
- Een handeling die lang duurt, laat zien dat het systeem bezig is: "een timer voor het opbouwen van een view als deze erg lang duurt of iets dat laat zien dat het systeem bezig is" ([#87](../../bronduidingen/issues/87.md) r3).
- Een melding zegt in gewone taal wat er misging en wat de gebruiker kan doen; een technische foutcode is nooit de enige uitleg.
- Een fout in een veld staat bij dat veld; de tekst, de plaats en de samenvatting boven het formulier staan in [UX 88b](ux.md#88b-teksten) en [88d](ux.md#88d-formulieren).
- Na een fout blijft de invoer van de gebruiker bewaard.

## Werkwijze

### 103 Eerst volledig testen

| Kenmerk | Waarde |
|---|---|
| PvE 103 | "De opgeleverde software wordt door de ontwikkelpartij eerst getest volledig getest, zodat bij oplevering alle (eerder) ontwikkelde functionaliteit werkt." Rol en organisatie: geen. |
| Omschrijving | Vóór elke oplevering test de leverancier de nieuwe en de eerder opgeleverde functionaliteit, en levert een testrapport per acceptatiecriterium; daarna volgt de acceptatietest van VNG. |
| Informatiemodel | Geen objecten. |
| Type | Niet-functioneel — werkwijze (testen) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 103](../../bronduidingen/documenten/pve-bijlage-1-2.md) |

**Acceptatiecriteria**

- De opgeleverde software wordt door de ontwikkelpartij eerst volledig getest, zodat bij oplevering alle (eerder) ontwikkelde functionaliteit werkt ([PvE 103](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- Bij elke oplevering levert de leverancier een testrapport met het resultaat per acceptatiecriterium, van de nieuwe en van de eerder opgeleverde eisen (regressietest).
- De tests zijn geautomatiseerd waar dat kan, en draaien in de pipeline van [100](#100-installeerbaar-op-een-gestandaardiseerd-platform).
- De acceptatietest van VNG volgt op het testrapport.
