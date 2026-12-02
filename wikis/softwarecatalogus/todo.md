# Todo

Wat nu niet in de wiki kan worden opgelost, omdat een bron moet worden bijgewerkt of de redacteur moet beslissen. Het Archi-model Softwarecatalogus is leidend voor begrippen, objecten, gegevens en waardenlijsten (AGENTS.md, Bronnen wegen); de specificaties volgen het model. Elk punt noemt de bron, de afwijking en waar de specificatie ernaar verwijst.

## Document Registratie van organisaties 0.1 tegen het Archi-model (2026-11-26)

Bronduidingen: [document](bronduidingen/documenten/registratie-van-organisaties-0.1.md), [Archi-model](bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md). Specificaties: [Organisatie](specificaties/organisatie.md).

- [ ] **Vereniging of stichting is geen organisatietype.** Het document kent vijf organisatietypen, met *Vereniging of stichting* (VNG, Dimpact) (§2, §5, §9); het Archi-model vier: Gemeente, Leverancier, Samenwerking, Community. Vereniging en stichting zijn rechtsvormen van een community of samenwerking, net als de gemeenschappelijke regeling (redacteur, 2026-12-01). Te doen: het document aanpassen (§2, §5, de criteria van §9, de voorbeelden in §3); de voorbeelden VNG en Dimpact vervangen: Dimpact (Coöperatie Dimpact U.A., een coöperatieve vereniging van gemeenten die onder meer iBurgerzaken, Open Online en Open Formulieren aanbiedt) is een Samenwerking (ICT-samenwerking) met deelname als aanbieder, VNG een koepelorganisatie die niet als organisatie in de catalogus staat, maar opdrachtgever is (redacteur, 2026-12-01); en de rechtsvorm opnemen als toelichting, niet als eigenschap (redacteur, 2026-12-01): in de toelichting (info) bij de organisatietypen in het formulier, in het document (§2) en in de documentatie van Organisatietype in het Archi-model. Specificatie: 63.
- [ ] **Contactgegevens.** Het Archi-model noemt bij een organisatie website, e-mail en telefoonnummer (*Contactgegevens*); het document website en algemeen e-mailadres, beide verplicht, en geen telefoonnummer (§4). Te doen: telefoonnummer opnemen in het document, met verplichtheid; of het uit het model halen. Specificatie: 63.
- [ ] **Samenwerkingtype en sector.** Het Archi-model geeft een organisatie een *Sector* en een samenwerking een *Samenwerkingtype* (belastingsamenwerking, ICT-samenwerking, omgevingsdienst, …); het document noemt geen van beide. Te doen: opnemen in het document (§4, of als aanvullende vraag per type), en de waardenlijst van Samenwerkingtype afmaken. Specificatie: 63.
- [ ] **Deelnemers en onderdelen.** Het Archi-model kent de relaties *is deelnemer van* en *is onderdeel van* tussen organisaties; het document noemt de deelnemende gemeenten van een samenwerking en de leden van een community alleen als mogelijke aanvullende vraag (§4). Te doen: in het document vastleggen dat dit relaties tussen geregistreerde organisaties zijn. Specificatie: 63.
- [ ] **Aanspreekpunt.** Het document maakt het aanspreekpunt een gegeven van de organisatieregistratie: minimaal één persoon met naam en e-mailadres (§4), en noemt het in §6 stap 7 *contactpersoon*. Besluit (besluit van de redacteur, 2026-12-01): het Archi-model geldt; het aanspreekpunt is een *Contactpersoon* met `isAanspreekpunt`, die bij een *Account* hoort dat *behoort tot* de organisatie. Te doen: het document daarop aanpassen (§4, §6). Specificaties: 63, 70.
- [ ] **Wie afnemer kan zijn.** De redacteur legde vast dat elk organisatietype aanbieder kan zijn en alleen Gemeente en Samenwerking afnemer (2026-12-01, [begrippen](specificaties/begrippen.md), Deelname); het document laat een gemeente of samenwerking aanbieder en afnemer zijn (§3, §9), maar zegt niet uitdrukkelijk dat Leverancier en Community geen afnemer kunnen zijn. Te doen: die regel opnemen in het document (§3, §9). Specificatie: 63.
- [ ] **Label voor een programma ontbreekt in het model.** Het document legt de relatie van een product met een programma of project, zoals Common Ground, vast "met een label" (§1); het Archi-model kent geen label. [#147](bronduidingen/issues/147.md) (twijfel) wil daarnaast een beoordeling door het programma, met de waarden voldoet en voldoet niet. Te doen: het label in het Archi-model opnemen bij de module, met een waardenlijst van programma's; of het uit het document halen als wens 28 niet in scope is. Specificatie: 28 (Wens).
- [ ] **Registratiestatus ontbreekt in het model.** Het document kent de statussen Concept, Ter beoordeling, Actief en Inactief (§8); het Archi-model heeft geen status bij Organisatie. Te doen: het Archi-model aanvullen met een waardenlijst *Registratiestatus*. Specificatie: 64.
- [ ] **Stap 7 van §6 vervalt.** Stap 7 regelt herinneringen en automatisch Inactief bij ontbrekende gegevens na goedkeuring; volgens §8 kan zonder verplichte gegevens niet worden ingediend. Besluit (besluit van de redacteur, 2026-12-01): stap 7 schrappen. Te doen: het document aanpassen. Specificatie: 64.
- [ ] **Een afnemer registreert een aanbieder (PvE 67).** Het document laat alleen een aanmelder of de functioneel beheerder registreren (§2). Besluit (besluit van de redacteur, 2026-12-01): een gebruik-beheerder registreert een ontbrekende aanbieder, met de vermelding dat een afnemer haar registreerde; zij is alleen zichtbaar voor afnemers; registreert de aanbieder zich later, dan neemt zij de registratie over, die Concept wordt en ter beoordeling gaat. Het Archi-model kent *geregistreerd door* alleen bij Module, Dienst en Koppeling. Te doen: opnemen in het document en *geregistreerd door* bij Organisatie in het model. Specificatie: 67.

## Document Acceptatiecriteria referentiearchitectuur 2024-12-17 tegen het Archi-model (2026-12-01)

Bronduidingen: [document](bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md), [Archi-model](bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md). Specificaties: nog niet (blok 4, Referentiearchitectuur).

- [ ] **Domeinen als filter.** Het document laat zoeken en filteren op "referentiecomponenten, standaarden, applicatieservices en/of domeinen" (PvE 74); het Archi-model deelt een referentieconcept in naar applicatieservices en bedrijfsfuncties en kent geen domein. De GEMMA kent domeinen als groepering. Een besluitnemer schreef in 2026 dat het filter domeinen weinig wordt gebruikt en "voorlopig" kan worden weggelaten ([#146](bronduidingen/issues/146.md) r11). Te doen: domein uit het document halen (voorstel, met #146 r11 als reden), of het opnemen in het Archi-model (informatiedomein referentiearchitectuur). Specificatie: 74.

## Document Gebruikers en autorisatie 2026-11-26 tegen het Archi-model (2026-12-01)

Bronduidingen: [document](bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md), [Archi-model](bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md). Specificaties: nog niet (blok 4, Toegangsbeveiliging), behalve de matrix voor Aanbod.

- [ ] **Rol per organisatiekoppeling.** Het document geeft een account per organisatie een *organisatiekoppeling* met eigen rollen (§2, §3.3), net als het GIV; in het Archi-model *behoort* een account *tot* een organisatie en *heeft* het een rol, waardoor PvE 83 niet past (Archi-model, Conflicten 3). Te doen: het Archi-model aanpassen met een organisatiekoppeling (account–organisatie) die de rollen draagt, en het begrip *actieve organisatie* opnemen of als gedrag beschrijven. Specificaties: 79, 81, 83.
- [ ] **Roltype.** Het document noemt aanbod-beheerder, gebruik-beheerder, gebruik-raadpleger, functioneel beheerder, VNG-raadpleger en bezoeker (§2); het Archi-model Aanbodbeheerder, Gebruikbeheerder, CISO, "..". Het document mist CISO en IBD-beheerder (PvE 50, 52, 59, 92), het model de raadplegers, de functioneel beheerder en de VNG-raadpleger. Te doen: de waardenlijst Roltype in het model afmaken, met per rol of hij organisatiegebonden of voorzieningsbreed is; CISO en IBD-beheerder in het document opnemen of uitdrukkelijk buiten scope zetten. Specificatie: 79.
- [ ] **Inzage naar organisatietype.** De redacteur legde vast (2026-12-01, [begrippen](specificaties/begrippen.md)): het organisatietype bepaalt de inzage (Gemeente en Samenwerking zien gemeentegegevens, Leverancier en Community niet, behalve de namen van de afnemers van hun eigen aanbod), de deelname de functie, de gebruikersrol de rechten binnen de organisatie; inzage loopt per koppeling, en één account mag aan een leverancier én een gemeente gekoppeld zijn. Het document regelt inzage via een *leveranciersrol* (§2, §6, criterium 9 van §10) en houdt *Statistieken voor aanbieders* en *Samenloop van rollen* open (§11), terwijl de redacteur ze besliste; het Archi-model legt bij Organisatietype geen betekenis voor de inzage vast. Te doen: §2, §6, §10 en §11 van het document herschrijven naar de leidraad en de besluiten; in het Archi-model de documentatie van Organisatietype, Aanbieder en Afnemer aanvullen. Specificaties: 79, 84.
- [ ] **Stichting als aanbieder.** Het document spreekt van "community of stichting" als aanbieder (§2, §6.1, §6.2); het Archi-model kent geen organisatietype stichting (zie hierboven, *Vereniging of stichting is geen organisatietype*). Te doen: in het document "community of samenwerking" schrijven. Specificatie: 84.
- [ ] **Laatste inlog en logging van rechten.** Het document laat een beheerder de laatste inlog zien en logt wijzigingen in rechten (§3.5, §8); het Archi-model heeft bij een account geen laatste inlog en geen logging. Te doen: vastleggen of dit gegevens van het model zijn of gedrag van de software (PvE 90). Specificaties: 78, 90.
- [ ] **Autorisatiematrix tegen het PvE (Aanbod).** De matrix (§12, versie 2025) geeft bij *Raadplegen aanbod* "Nee" aan de bezoeker en de gebruik-raadpleger, en bij *Tonen statistieken gebruik* "Nee" aan de VNG-raadpleger en de bezoeker. Besluit (besluit van de redacteur, 2026-12-02): het PvE gaat voor; iedereen raadpleegt het aanbod, ook zonder account; de VNG-raadpleger ziet statistieken, een bezoeker landelijke aantallen zonder gemeente-specifieke informatie. Te doen: de matrix in het document bijwerken. Specificaties: [Aanbod](specificaties/aanbod.md) 1, 12, 20, 21.

## Vragen aan de product owner (Organisatie, 2026-12-01)

Uit de beslisronde van [Organisatie](specificaties/organisatie.md); de redacteur legt ze voor aan de product owner, opsteller van het document [Registratie van organisaties 0.1](bronduidingen/documenten/registratie-van-organisaties-0.1.md).

- [ ] **Signaal bij een nieuwe aanmelding.** Krijgt de functioneel beheerder een melding (e-mail naar een functionele mailbox) naast het overzicht van aanmeldingen? Specificatie: 63.
- [ ] **Afwijzen.** Wat gebeurt er met een aanmelding die niet wordt goedgekeurd: terug naar Concept met toelichting, verwijderen, of een status Afgewezen? Specificatie: 64.
- [ ] **Verplichte gegevens.** §4, §6 stap 3 en §9 noemen verschillende verplichte gegevens; tot het document dit rechtzet, geldt §4. Specificatie: 63.
- [ ] **Aanvullende vragen per organisatietype.** "Wordt afzonderlijk vastgesteld" (§4). Specificatie: 63.
- [ ] **Concept verwijderen.** Wie mag een concept verwijderen (§9)? Specificatie: 63.
- [ ] **Werking van samenvoegen.** Welke relaties gaan over bij samenvoegen (aanbod, gebruik, koppelingen, diensten, contactpersonen, deelname aan samenwerkingen), en verdwijnt de oude organisatie (met een verwijzing naar de nieuwe) of wordt zij Inactief? Specificatie: 65.
- [ ] **Register voor gemeenten en samenwerkingen.** Komen gemeenten en samenwerkingen uit een register (CBS, organisaties.overheid.nl, TOOI), met een signaal bij een herindeling, of voert de functioneel beheerder ze met de hand op? Specificaties: 65, 66.

## Doorgeschoven uit Organisatie (2026-12-01)

Open vragen uit [Organisatie](specificaties/organisatie.md) die bij een ander functiegebied horen; ze worden daar opgepakt.

- [ ] **Toegangsbeveiliging:** De e-mail met inloggegevens na goedkeuring veronderstelt een account; gebruikersaccounts vallen buiten het document (§1) en horen bij [66](specificaties/organisatie.md#66-organisaties-opvoeren) en de toegangsbeveiliging.
- [ ] **Toegangsbeveiliging: Gebruikers en aanspreekpunt bij samenvoegen.** Wat gebeurt er met hun accounts?
- [ ] **Toegangsbeveiliging: Gebruikersaccounts.** Hoe het eerste account ontstaat, regelt geen bron. *Voorstel:* het aanspreekpunt dat de functioneel beheerder vastlegt, krijgt het eerste account (PvE 80), en dat account geeft collega's toegang (PvE 78). Uit te werken bij de toegangsbeveiliging.
- [ ] **IBD-wensen: Verklaringen.** Het filter veronderstelt dat aanbieders verklaringen delen (PvE 53, functionaliteitgroep IBD-wensen); het [Archi-model](bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) heeft daarvoor de Verklaring met een type.
- [ ] **Gebruik: Organisatie of gebruik als ingang.** Is dit één overzicht van gebruik met een filter op organisatie, of een overzicht van organisaties met per organisatie haar gebruik? Hangt samen met PvE 33 ("gluren bij de buren").
- [ ] **Toegangsbeveiliging: Overzicht van afnemers voor VNG.** Gebruik is niet zichtbaar voor aanbieders (PvE 84). Zien medewerkers van VNG het overzicht?
- [ ] **Gebruik: Contactpersoon bij een gebruik?** Het Archi-model koppelt een contactpersoon ook aan een gebruik; PvE 70 noemt alleen pakketten. Bij een dienst is het geregeld ([Aanbod 16](specificaties/aanbod.md#16-diensten-bij-een-pakket)).
- [ ] **Toegangsbeveiliging:** Hoe komt de aanmelder bij zijn concept terug (account of link)? (63)

## Archi-model tegen PvE en besluiten (Aanbod, 2026-12-02)

Bronduiding: [Archi-model](bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md). Specificaties: [Aanbod](specificaties/aanbod.md). Wat het PvE, een goedgekeurd issue of een besluit van de redacteur vraagt en het model mist (besluit van de redacteur, 2026-12-02).

- [ ] **Concept-status van een pakket.** PvE 10 vraagt een concept-status die altijd zichtbaar is; het model heeft bij een module alleen de levensfase van een moduleversie. Te doen: een registratiestatus bij module (concept, actief), zoals de registratiestatus van een organisatie. Specificaties: 6, 9, 10.
- [ ] **Bevestigingsstatus en *geregistreerd door* bij een gebruik.** PvE 8 laat een aanbieder een gebruik voorstellen dat de afnemer bevestigt of afwijst; in het model registreert alleen een afnemer een gebruik, met alleen een levensfase. Te doen: een bevestigingsstatus (concept, bevestigd, afgewezen) en *geregistreerd door* bij een gebruik. Specificatie: 8.
- [ ] **Hostingoptie en cloudprovider bij een gebruik.** PvE 15 en het besluit van de redacteur: een gebruik heeft één cloud dienstverleningsmodel uit dat van de module, en bij IaaS, PaaS of SaaS een cloudprovider. Te doen: opnemen bij Gebruik. Specificatie: 15.
- [ ] **Cloudprovider bij een module.** PvE 14 is in scope (besluit van de redacteur, 2026-12-02); het model kent geen cloudprovider. Te doen: opnemen, als waardenlijst of als aanbieder met een hostingdienst ([#38](bronduidingen/issues/38.md), Inzichten). Specificatie: 14.
- [ ] **Waarden van hostinglocatie en jurisdictie.** Het model kent EU en US; besluit van de redacteur: Nederland, overige EU, VS en overig buiten EU ([#38](bronduidingen/issues/38.md) r11, [#54](bronduidingen/issues/54.md) r6). Te doen: de waardenlijsten aanpassen. Specificatie: 14.
- [ ] **Logo van een module.** [#4](bronduidingen/issues/4.md) r10 (goedgekeurd) vraagt een logo; het model kent het niet. Te doen: opnemen als optioneel gegeven van Module. Specificatie: 2.
- [ ] **Testrapport eenduidig.** Het model kent het testrapport als link bij compliancy en als verklaringtype. Besluit van de redacteur: een testrapport is een verklaring van het type testrapport, als link of als bestand, gekoppeld aan de compliancy met een standaardversie. Te doen: het model daarop aanpassen. Specificatie: 4.
- [ ] **Diensttypen.** [#36](bronduidingen/issues/36.md) r6 beperkte de keuze tot "de eerste zes"; het model noemt er negen, met een witregel na de eerste zes. Besluit van de redacteur: de functioneel beheerder beheert de lijst in de catalogus. Te doen: in het model vastleggen welke diensttypen de beginlijst vormen. Specificatie: 16.
- [ ] **Gegevens van een dienst.** Besluit van de redacteur: een dienst heeft ook een omschrijving en een prijsmodel. Te doen: opnemen bij Dienst, met een waardenlijst voor het prijsmodel. Specificatie: 16.

## Archi-model tegen PvE en besluiten (Gebruik, 2026-12-02)

Bronduiding: [Archi-model](bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md). Specificaties: [Gebruik](specificaties/gebruik.md). Wat het PvE of een goedgekeurd issue vraagt en het model mist.

- [ ] **Contractinformatie bij een overeenkomst.** PvE 36 vraagt looptijd, prijs en verlengingsopties; het model geeft een overeenkomst alleen een overeenkomsttype, het [GIV](bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) een contractnummer, titel, ingangsdatum en afloopdatum. Te doen: opnemen bij Overeenkomst. Specificatie: 36.
- [ ] **Interne notitie bij een gebruik.** [#59](bronduidingen/issues/59.md) r3 (goedgekeurd) vraagt een notitie die alleen de eigen organisatie ziet; het model kent haar niet. Te doen: opnemen bij Gebruik, met de zichtbaarheid. Specificatie: 37.
- [ ] **Toelichting bij een koppeling.** PvE 41 vraagt een toelichting; de huidige export heeft er een, het model niet. Te doen: opnemen bij Koppeling. Specificatie: 41.

## Vragen aan de product owner (Aanbod, 2026-12-02)

Uit de beslisronde van [Aanbod](specificaties/aanbod.md).

- [ ] **Andere referentiearchitecturen.** Meerdere sectoren zijn in scope, de GEMMA eerst (besluit van de redacteur, 2026-12-02). Welke referentiearchitecturen volgen, en hoe kiest een aanbieder welke sectoren voor hem relevant zijn? Specificatie: 2.
- [ ] **Contact met een ontbrekende aanbieder.** Wie benadert een aanbieder die niet in de catalogus staat om toe te treden ([#12](bronduidingen/issues/12.md) r8: "gemeenten en/of VNG"), en wat gebeurt er als zij niet reageert? Specificatie: 10.
- [ ] **Beoordelingen in scope?** PvE 18 en 46 (Wens) vragen ratings en testimonials, het GIV heeft een Review; het Archi-model niet ("kan extern gemodelleerd worden"). Zo ja: wat is een beoordeling (cijfer, sterren of tekst), wie ziet hem, kan de aanbieder reageren, is hij anoniem, en mag alleen een afnemer die de dienst gebruikt beoordelen? Specificaties: 18 (en 46, Gebruik).
- [ ] **Sterren.** Wat is "voortgang gemeenten (sterren)" (PvE 20, ook PvE 42), en hoe verdient een gemeente een ster? Specificatie: 20.

## Doorgeschoven uit Aanbod (2026-12-02)

Open vragen uit [Aanbod](specificaties/aanbod.md) die bij een ander functiegebied horen.

- [ ] **Referentiearchitectuur: Nieuwe GEMMA-release.** Wat gebeurt er met de opgaven van aanbieders (classificatie, ondersteunde standaardversies) als een referentiecomponent, standaard of standaardversie uit de GEMMA verdwijnt of wordt teruggetrokken? Hoort bij het inlezen van de GEMMA (PvE 73).
- [ ] **Gebruik: Voorgesteld gebruik accepteren (PvE 38).** Besluit van de redacteur (2026-12-02): het bevestigen of afwijzen van een gebruik dat een aanbieder voorstelde (PvE 8), is uitgewerkt bij PvE 38; het voorgestelde gebruik staat in een werkvoorraad van de gebruik-beheerder. Hoe dat zich verhoudt tot snel toevoegen vanuit zoekresultaten ([#58](bronduidingen/issues/58.md)), wordt bij Gebruik uitgewerkt.
- [ ] **Gebruik: Vergelijkbare gemeenten vinden.** Om pakketten te vinden die goed samenwerken met de eigen pakketten, kan een gebruiker vergelijkbare gemeenten vinden en daar ervaringen opvragen (Aanbod 1). Hangt samen met PvE 33 en 43.
- [ ] **Niet-functioneel (overgeslagen): Gebeurtenissen vastleggen.** De statistieken van PvE 20 vragen dat de catalogus exports, geladen views, zoekopdrachten, vergelijkingen, bekeken pakketten, bewerkingen en inloggen vastlegt; dat raakt logging (PvE 90) en webstatistieken (PvE 97).
