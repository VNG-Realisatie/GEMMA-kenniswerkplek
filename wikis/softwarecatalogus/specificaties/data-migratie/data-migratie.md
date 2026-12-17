---
id: data-migratie
type: specificaties
functiegebied: Data-migratie
pve:
- '30'
bijgewerkt: 2026-12-17
---

# Data-migratie

Specificaties voor de functionaliteitgroep *Data-migratie* (eis 30) van het PvE. Uitleg: [Leeswijzer](../leeswijzer.md).

De migratie levert de gegevens waarmee de andere functiegebieden beginnen: organisaties ([Organisatie](../eisen/organisatie.md)), applicaties en versies ([Aanbod](../eisen/aanbod.md)), gebruik en koppelingen ([Gebruik](../eisen/gebruik.md)), relaties met de GEMMA ([Referentiearchitectuur](../eisen/referentiearchitectuur.md)) en accounts ([Toegangsbeveiliging](../eisen/toegangsbeveiliging.md)). Wat daar geldt, geldt ook voor gemigreerde gegevens, tenzij deze pagina het anders zegt.

## Proces

Swimlane van de migratie, met per taak de PvE-eis. Bron van de plaat: [data-migratie-proces.bpmn](../processen/data-migratie-proces.bpmn). *Softwarecatalogus* staat hier voor de migratie die de opdrachtnemer van de nieuwe catalogus uitvoert.

![Swimlane: data-migratie](../processen/data-migratie-proces.svg)

## Bronnen

Wat elke bron hier levert (zie de [Leeswijzer](../leeswijzer.md#bronnen)):

- [Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md): het "Word-document Programma van Eisen Softwarecatalogus" waarnaar PvE 30 verwijst. Het eist een volledige, correcte en consistente migratie binnen 2 dagen en geeft een globale mapping naar het [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md), die in de termen van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md) wordt gelezen.
- [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md): beschrijft ook de ArchiMate-export van de huidige catalogus; de applicatieservice *Data-migratie* *bedient* Aanbod, Gebruik, Organisatie en Toegangsbeveiliging.
- Issue [#23](../../bronduidingen/issues/23.md): goedgekeurd voor de regels die besluitnemers vastlegden. De dataset die zij voor de vorige realisatie maakten, telt alleen met haar invoerkant, de huidige waarden uit de catalogus (besluit van de redacteur).
- [SQL-scripts van de datamigratie](../../bronduidingen/documenten/datamigratie-sql-2026-12-03.md): de basis van de [omzettingstabellen](data-migratie-omzetting.md).

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [30](#30-gegevens-uit-de-huidige-catalogus-migreren) | Gegevens uit de huidige catalogus migreren | Migreren data huidige SWC naar nieuwe database | Eis | aanvullend | voorgesteld |

Hoe het issue van deze functionaliteitgroep is gebruikt, staat in [Issues als achtergrond](../../docs/issues.md); die pagina is geen onderdeel van de specificatie.

## Data-migratie

### 30 Gegevens uit de huidige catalogus migreren

| Kenmerk | Waarde |
|---|---|
| PvE 30 | "Als aanbod- en gebruik-beheerder van de huidige Softwarecatalogus wil ik mijn reeds geregistreerde gegevens weer zien in de nieuwe Softwarecatalogus, zodat ik deze niet opnieuw hoef in te voeren. De data-migratie is beschreven in het Word-document Programma van Eisen Softwarecatalogus" Rol: Aanbod- en gebruik-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | De gegevens van de huidige catalogus gaan zonder verlies over naar de nieuwe, zodat aanbod- en gebruik-beheerders ze terugzien en niet opnieuw invoeren: organisaties met de deelnemers van samenwerkingen, applicaties en versies met hun referentiecomponenten en standaarden, door gemeenten toegevoegde applicaties, gebruik, koppelingen, verklaringen en gebruikers met hun rollen. Ze worden omgezet naar het informatiemodel volgens een bijlage met omzettingstabellen. De migratie wordt eerst op proef gedraaid; de definitieve migratie duurt ten hoogste 2 dagen, waarin de huidige catalogus bevroren is. Een migratieverslag maakt de migratie toetsbaar, en de functioneel beheerder keurt het goed voordat de nieuwe catalogus opengaat. Wat verplicht is en ontbreekt, gaat mee als onvolledig en vult de organisatie aan. |
| Informatiemodel | Gemeente, Leverancier en Samenwerking, met *is deelnemer van*; Softwareproduct met Softwareversie, *is geschikt voor*, Compliancy en Cloud dienstverleningsmodel; Gebruik met *wordt gebruikt voor*; Koppeling met Registratiebeheerder; Document; *is geregistreerd door*; Gebruikersaccount, Accountkoppeling met Gebruikersrol, *heeft contactpersoon* ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md)). De huidige catalogus: [datamodel en mapping in Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend) en de [huidige export in het Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md#ameff-export-van-de-huidige-catalogus-pve-72). |
| Type | Functioneel — gegevensmigratie (eenmalig, bij de overgang); niet-functioneel — beschikbaarheid (downtime), betrouwbaarheid (validatie) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 30](../../bronduidingen/documenten/pve-bijlage-1-2.md); [Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md) (baseline); [#23](../../bronduidingen/issues/23.md) (goedgekeurd); [Archi-model](../../bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md) |

**Acceptatiecriteria**

*Doel en eisen aan de migratie*

- Een aanbod- of gebruik-beheerder van de huidige catalogus ziet zijn reeds geregistreerde gegevens terug in de nieuwe catalogus, zodat hij ze niet opnieuw hoeft in te voeren ([PvE 30](../../bronduidingen/documenten/pve-bijlage-1-2.md)).
- "De inschrijver zorgt ervoor dat alle relevante data zonder verlies van gegevens of functionaliteit gemigreerd wordt, inclusief historische en actuele gegevens." ([Bijlage 1.1, Functionele eisen, *Volledigheid van de migratie*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#eisen-aan-de-migratie-aanvullend-pve-30)) Wat historische gegevens zijn, legt de [bijlage met omzettingstabellen](data-migratie-omzetting.md) vast.
- "De gemigreerde data moet exact overeenkomen met de originele data. De inschrijver valideert de migratie en rapporteert discrepanties." ([Bijlage 1.1, Functionele eisen, *Correctheid en nauwkeurigheid*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#eisen-aan-de-migratie-aanvullend-pve-30)) Exact overeenkomen betekent: elke gemigreerde waarde is via de bijlage herleidbaar tot de oorspronkelijke *(afgeleid: omgezette waarden kunnen niet letterlijk gelijk zijn, [Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#inzichten), Inzichten)*.
- "De inschrijver waarborgt dat alle dataverhoudingen intact blijven en de referentiële integriteit behouden blijft." ([Bijlage 1.1, Functionele eisen, *Dataconsistentie*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#eisen-aan-de-migratie-aanvullend-pve-30))
- "De inschrijver houdt het migratieproces bij met logging en monitoring, en levert rapportages over de voortgang en eventuele fouten." ([Bijlage 1.1, Functionele eisen, *Logging en monitoring*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#eisen-aan-de-migratie-aanvullend-pve-30))
- "De inschrijver voert de migratie uit binnen 2 dagen. Gedurende deze 2 dagen kunnen gemeenten en leveranciers geen wijzigingen aanbrengen in de huidige softwarecatalogus" ([Bijlage 1.1, Niet-functionele eisen, *Minimale downtime*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#eisen-aan-de-migratie-aanvullend-pve-30)).
- "De inschrijver voert na de migratie een controle uit om te verifiëren dat de data correct is gemigreerd en dat het systeem goed functioneert." ([Bijlage 1.1, Niet-functionele eisen, *Post-migratie validatie*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#eisen-aan-de-migratie-aanvullend-pve-30))

*Bron en omzetting*

- "De data van de huidige Softwarecatalogus is beschikbaar in zowel een export database als in CSV-formaat, waarbij bestaande relaties zijn vastgelegd met behulp van een technische sleutel in de vorm van een GUID." ([Bijlage 1.1, *Data-migratie*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#bron-van-de-migratie-aanvullend))
- De gegevens worden omgezet naar de objecten en termen van het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md): software product naar softwareproduct (een applicatie); product version naar softwareversie, waarvan de leverancier via *provides product* eigenaar is; municipality, supplier en collaboration naar Gemeente, Leverancier en Samenwerking; *Gemma uses product* naar gebruik; *covers reference component* naar *is geschikt voor*; *Gemma uses reference component* naar *wordt gebruikt voor*; *supports* naar compliancy *(afgeleid: de mapping van [Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend) gebruikt de termen van het GIV, en het GIV-Gemeenten is het model van de catalogus, [Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#inzichten), Inzichten)*.
- "In samenwerking met VNG wordt de data-migratie tot op attribuutniveau verder uitgewerkt." ([Bijlage 1.1, *Data-migratie*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#bron-van-de-migratie-aanvullend)) Die uitwerking is de [bijlage met omzettingstabellen](data-migratie-omzetting.md) naast deze specificatie: per gegeven waar het naartoe gaat, en per waardenlijst welke huidige waarde welke waarde van het model wordt, zoals de status van een versie, het transportprotocol en de richting van een koppeling.
- De bijlage gaat uit van de huidige waarden uit de catalogus; het uitvoerformaat van de dataset van de vorige realisatie ([#23](../../bronduidingen/issues/23.md) r19, r20) wordt niet gebruikt.
- Een waarde zonder regel in de bijlage wordt niet geraden: het object komt met de waarde in het migratieverslag.

*Organisaties*

- Alle organisaties gaan mee: "Dit zijn alle gemeenten, samenwerkingen en leveranciers uit de huidige softwarecatalogus" ([#23](../../bronduidingen/issues/23.md) r10).
- De deelnemende gemeenten van een samenwerking gaan mee, met *is deelnemer van* ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-organisatie); [#23](../../bronduidingen/issues/23.md) r10).
- Een leverancier krijgt de aanbieder, een gemeente en een samenwerking de afnemer *(afgeleid: in de huidige catalogus bieden leveranciers applicaties aan en gebruiken gemeenten en samenwerkingen ze; alleen een gemeente of samenwerking kan afnemer zijn, [Organisatie 63](../eisen/organisatie.md#63-zelf-een-organisatie-aanmelden))*.
- Bij een gemeente gaat het CBS-nummer mee: "CBS nummer wordt toegevoegd" ([Bijlage 1.1, *Mapping naar informatiemodel*, Municipality](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend)). Het informatiemodel neemt het op als gegeven van Organisatie ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie)).
- Er komt geen link met de KvK; de wens daarvoor in Bijlage 1.1 vervalt door het besluit bij [Organisatie 63](../eisen/organisatie.md#63-zelf-een-organisatie-aanmelden).
- Een gemigreerde organisatie krijgt een eigen Object ID en de registratiestatus Actief *(afgeleid: elke organisatie krijgt een intern ID, [Organisatie 63](../eisen/organisatie.md#63-zelf-een-organisatie-aanmelden); zij nam al deel aan de catalogus)*.
- Bij een organisatie blijven korte en lange beschrijving, logo en links leeg ([#23](../../bronduidingen/issues/23.md) r7); de organisatie vult ze zelf aan ([Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie)).
- De contactpersoon van een organisatie in de huidige catalogus, "altijd maar één contactpersoon namens een organisatie" ([#23](../../bronduidingen/issues/23.md) r10), wordt de contactpersoon van de organisatie *(afgeleid: elke organisatie heeft minimaal één contactpersoon, [Organisatie 63](../eisen/organisatie.md#63-zelf-een-organisatie-aanmelden); [#23](../../bronduidingen/issues/23.md), Inzichten)*.
- Het addendum dat een leverancier tekende, gaat mee als document of overeenkomst van de organisatie: "Delen verklaringen en overeenkomsten van organisaties" ([Bijlage 1.1, *Mapping overig*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend)); met het documenttype addendum ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod)).
- Sector en referentiearchitectuur van de gemigreerde organisaties zijn de sector gemeenten en de GEMMA ([Bijlage 1.1, *Mapping naar informatiemodel*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend)).

*Applicaties en versies*

- De pakketten en pakketversies van leveranciers gaan mee als softwareproducten en softwareversies ([Bijlage 1.1, *Mapping naar informatiemodel*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend); [#23](../../bronduidingen/issues/23.md) r19).
- De referentiecomponenten waarvoor een leverancier een pakketversie *geschikt* opgaf, gaan mee als *is geschikt voor* bij de applicatie *(afgeleid: in het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-aanbod) is een applicatie geschikt voor een referentiecomponent; [Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend), *covers reference component*)*.
- *supports* gaat mee als compliancy van de applicatie met de standaardversie: "Deze relatie bevat de compliancy gegevens, waaronder een verwijzing naar een testrapport, die ook moeten worden overgezet" ([Bijlage 1.1, *Mapping naar informatiemodel*, Norm version](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend)). Een testrapport wordt een document van het type testrapport bij de compliancy ([Aanbod 4](../eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten)).
- Referentiecomponenten, standaarden, standaardversies, buitengemeentelijke voorzieningen en bedrijfsfuncties worden niet gemigreerd: ze komen uit de import van het GEMMA-model ([Bijlage 1.1, *Mapping naar informatiemodel* en *Mapping overig*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend); [Referentiearchitectuur 73](../eisen/referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren)). De relaties van aanbod en gebruik ermee gaan wel mee.
- Diensten gaan niet mee: de huidige catalogus kent ze niet, en "Diensten worden niet aangeleverd" ([#23](../../bronduidingen/issues/23.md) r19).
- Hostingdiensten, hostinglocaties en jurisdicties gaan ook niet mee: de huidige catalogus kent ze niet *(afgeleid: geen veld in de bron, [omzettingstabellen](data-migratie-omzetting.md))*. Een gemigreerde applicatie met SaaS en een gemigreerd gebruik met hostingoptie SaaS *draaien* dus op geen hostingdienst. Ze zijn niet onvolledig zolang de wens niet is opgeleverd; daarna wel, en vult de beheerder de hostingdienst aan ([Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie), [15](../eisen/aanbod.md#15-waar-een-gebruikte-applicatie-draait); [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod), R12, R13).

*Door gemeenten toegevoegde applicaties*

- Een extern product, dat een gemeente of samenwerking zelf aan haar applicatieoverzicht toevoegde, wordt gesplitst in softwareproduct, softwareversie en organisatie, met vastgelegd wie ze aanmaakte: "Vastgelegd wordt door welke gemeente of samenwerking de [voorziening(versie)] en [Organisatie] oorspronkelijk is aangemaakt." ([Bijlage 1.1, *Mapping naar informatiemodel*, External product](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend))
- Zo'n applicatie krijgt registratiebeheerder derde en *is geregistreerd door* de gemeente of samenwerking; bestaat de aanbieder als organisatie, dan krijgt zij een signaal en kan zij de registratie in beheer nemen ([Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen) en [10](../eisen/aanbod.md#10-ontbrekende-applicaties-opvoeren-namens-een-aanbieder)). Een organisatie die alleen uit een extern product komt, is een aanbieder die een derde registreerde ([Organisatie 67](../eisen/organisatie.md#67-een-ontbrekende-aanbieder-registreren)).
- Dubbelingen worden zoveel mogelijk samengevoegd: "Wens is dat zoveel mogelijk de dubbelingen worden opgelost." ([Bijlage 1.1, *Mapping naar informatiemodel*, External product](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend)) Vóór de definitieve migratie worden de externe applicaties en hun leveranciers ontdubbeld met data-cleansing en AI: de migratie maakt er tabellen van en biedt die aan voor ontdubbeling, en leest de ontdubbelde tabellen weer in. De opdrachtnemer ontdubbelt; de functioneel beheerder keurt de ontdubbelde tabellen goed voordat ze worden ingelezen.
- Een softwareversie die een gemeente of samenwerking opvoerde, vervalt als de leverancier dezelfde versie registreerde: "Versies vanuit gebruik blijven alleen behouden als er geen leverancier-moduleversie bestaat." ([#23](../../bronduidingen/issues/23.md) r23) Het gebruik van de vervallen versie gaat naar die van de leverancier *(afgeleid: anders verliest de afnemer zijn gebruik)*.

*Gebruik*

- Het gebruik dat gemeenten en samenwerkingen registreerden, gaat mee: *Gemma uses product* wordt een gebruik ([Bijlage 1.1, *Mapping naar informatiemodel*, Product version en Municipality](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend)), met haar status en datum.
- Per afnemer en applicatie komt er één gebruik ([Gebruik 35](../eisen/gebruik.md#35-applicaties-toevoegen-aan-het-applicatieoverzicht)): zonder versie als de afnemer geen versie opgaf, anders met alle versies die zij gebruikt, elk met de status en de datum uit haar eigen registratie als versiestatus, en met alle referentieconcepten waarvoor zij ze gebruikt (*wordt gebruikt voor*) ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik): een gebruik heeft nul of meer versies).
- De gebruiksstatus volgt uit de samengevoegde registraties: In gebruik als er minstens één in productie of uit te faseren is, anders Gepland als er minstens één gepland is, anders Niet meer in gebruik. Bij Gepland gaat de vroegste datum mee, bij Niet meer in gebruik de laatste (besluit van de redacteur, 2026-12-17; de keuze van de datum is een aanname).
- Een registratie zonder versie, of van een koppeling, die uit te faseren is, wordt In gebruik zonder datum; het migratieverslag noemt haar, zodat de afnemer zelf een einddatum kan invullen.
- De relaties van het gebruik met referentiecomponenten gaan mee als *wordt gebruikt voor*: "De relaties vanuit gebruik en aanbod met een referentiecomponent moeten worden overgenomen" ([Bijlage 1.1, *Mapping naar informatiemodel*, Reference component](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend)).
- Een gemigreerd gebruik is bevestigd, ook een gebruik dat een leverancier als klant registreerde (*heeft klant*); het komt niet als voorgesteld gebruik in de werkvoorraad ([Gebruik 38](../eisen/gebruik.md#38-voorgestelde-gebruiken-bevestigen)).
- De gebruikte technologie (on premise of SaaS) bij een gebruik gaat naar het cloud dienstverleningsmodel van het gebruik ([Aanbod 15](../eisen/aanbod.md#15-waar-een-gebruikte-applicatie-draait)); heeft de applicatie dat model nog niet, dan krijgt de applicatie het erbij. Bijlage 1.1 noemt de gebruikte technologie een "Eigenschap van voorziening" (*Mapping overig*).

*Koppelingen*

- De koppelingen gaan mee: "Koppelingen tussen software products, external products en buitengemeentelijke voorzieningen" ([Bijlage 1.1, *Mapping overig*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend)).
- Een koppeling tussen twee pakketversies wordt een koppeling tussen hun applicaties *(afgeleid: een koppeling verbindt applicaties, niet versies, [Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren))*; een binnengemeentelijke koppeling wordt een interne, een buitengemeentelijke een externe koppeling ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#koppeling)).
- In de huidige catalogus registreerden afnemers alle koppelingen. Een koppeling heeft geen eigenaar ([Gebruik 40](../eisen/gebruik.md#40-koppelingen-registreren)): registraties met dezelfde kanten, richting en intermediair worden één koppeling, ook als een afnemer de applicaties andersom registreerde met de richting omgekeerd; een andere richting of intermediair geeft een andere koppeling ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#koppeling), R10).
- Een gemigreerde koppeling heeft geen ondersteuningsniveaus. Registrator is VNG, en VNG is registratiebeheerder tot een betrokken aanbieder een ondersteuningsniveau anders dan Niet ondersteund geeft ([GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#koppeling), R3). De aanbod-beheerders van de betrokken aanbieders, van de applicaties links en rechts en van de intermediair, krijgen een signaal in hun werkvoorraad, zodat zij een ondersteuningsniveau kunnen geven (besluit van de redacteur, 2026-12-12).
- Elke afnemer die een van die koppelingen registreerde, krijgt een gebruik ervan, met de gebruiksstatus, de interne notitie, de standaardversie en het protocol uit haar registratie, en Maatwerk ja als die registratie geen standaardversie heeft, zoals de huidige catalogus een koppeling zonder standaard als maatwerk telt (*implementeert*, Protocol en Maatwerk, [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik), R18). Een gemigreerde koppeling heeft geen aansluitingen: die legt een aanbieder vast als hij de koppeling ondersteunt ([Gebruik 41](../eisen/gebruik.md#41-standaard-en-toelichting-bij-een-koppeling); besluit van de redacteur, 2026-12-13).
- Standaardversie en protocol worden niet samengevoegd: elke afnemer houdt die van haar eigen registratie (besluit van de redacteur, 2026-12-13). Verschillen in de bedrijfsobjecten worden zo goed mogelijk samengevoegd, omdat afnemers vaak onbedoeld verschillen registreerden; de exacte samenvoegregels worden bij de migratie bepaald, en het migratieverslag noemt de samengevoegde verschillen.
- De migratie is pas af als ook de koppelingen goed zijn overgekomen: "Om deze te accepteren voor Aanbod moet ik nog zien dat de koppelingen goed geïmporteerd worden" ([#23](../../bronduidingen/issues/23.md) r25).

*Gebruikers en rollen*

- De gebruikers en hun rollen gaan mee: "Gebruikers en rollen" wordt "Gebruikers en rollen van organisatie" ([Bijlage 1.1, *Mapping overig*](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#mapping-naar-het-informatiemodel-aanvullend)). Een account dat in de 3 jaar vóór de definitieve migratie niet heeft ingelogd, gaat niet mee ([omzettingstabellen](data-migratie-omzetting.md#gebruikersaccount-accountkoppeling-en-contactpersoon)). Welke rol elke gebruiker krijgt, staat in de [omzettingstabellen](data-migratie-omzetting.md#waarden-rol).
- De huidige beheerders van een organisatie blijven beheerder. Heeft een gemigreerde organisatie geen beheerder, dan wijst de functioneel beheerder er op verzoek een aan, langs de route van [Toegangsbeveiliging 80](../eisen/toegangsbeveiliging.md#80-het-eerste-beheeraccount); niemand krijgt door de migratie vanzelf een beheerdersrol.
- Een gemigreerd account is pas te gebruiken na activering: de gebruiker krijgt per e-mail een uitnodiging met een activatielink en stelt zijn wachtwoord en tweede factor in ([Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven), [Niet-functioneel 92](../eisen/niet-functioneel.md#92-inloggen-met-twee-factoren)).
- Is de link verlopen, dan vraagt de gebruiker op de inlogpagina zelf een nieuwe aan; die gaat alleen naar het e-mailadres van het account.
- De uitnodigingen gaan alleen uit bij de livegang, na een expliciete opdracht van de functioneel beheerder of de technisch beheerder; de migratie zelf verstuurt er geen.
- De migratie en het uitnodigen zijn te testen zonder dat gemigreerde gebruikers e-mail ontvangen, ook bij een proefmigratie.

*Verouderde GEMMA-verwijzingen*

- Verwijzingen naar GEMMA-concepten die niet meer bestaan, worden gewijzigd of verwijderd: "de verwijzingen naar niet meer bestaande GEMMA referentiecomponenten en standaarden wijzigen of verwijderen" ([#23](../../bronduidingen/issues/23.md) r24).
- Een verwijzing naar een concept dat niet meer bestaat, vervalt, ook als de GEMMA een opvolger heeft; de concepten staan in [een tabel in de bijlage](data-migratie-omzetting.md#verouderde-gemma-concepten).
- Het migratieverslag noemt per applicatie en per gebruik de gewijzigde en de vervallen verwijzingen.

*Ontbrekende verplichte gegevens*

- Een object waaraan een gegeven ontbreekt dat de nieuwe catalogus verplicht maakt, gaat toch mee en wordt gemarkeerd als onvolledig; zo een organisatie zonder website of algemeen e-mailadres ([Organisatie 63](../eisen/organisatie.md#63-zelf-een-organisatie-aanmelden)), een applicatie zonder referentiecomponent ([Aanbod 2](../eisen/aanbod.md#2-software-registreren-en-classificeren)), een gebruik van een softwareproduct zonder referentieconcept (*wordt gebruikt voor*) ([Gebruik 37](../eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties)), een contactpersoon zonder voornaam of achternaam ([Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven)), en, zodra de wens is opgeleverd, een applicatie of gebruik met SaaS zonder hostingdienst ([Aanbod 14](../eisen/aanbod.md#14-cloudprovider-hostinglocatie-en-jurisdictie), [15](../eisen/aanbod.md#15-waar-een-gebruikte-applicatie-draait)).
- Een onvolledig object blijft zichtbaar zoals een volledig: gemigreerd aanbod waarvan de aanbieder de gegevens bijhoudt, blijft publiek, en wat afnemers en derden registreerden, blijft niet publiek ([Toegangsbeveiliging 79](../eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten); besluit van de redacteur, 2026-12-13).
- De beheerder van de organisatie ziet zijn onvolledige objecten in een blok *Aan te vullen* op het dashboard ([Beheren content en configuratie 26](../eisen/beheren-content-en-configuratie.md#26-beginschermen-per-rol)).
- Bij de eerstvolgende wijziging van een onvolledig object moet hij het ontbrekende gegeven invullen; daarna is het object niet meer onvolledig.
- Het migratieverslag telt de onvolledige objecten per objecttype en per ontbrekend gegeven.

*Proefmigratie, verslag en goedkeuring*

- Vóór de definitieve migratie draait minstens één volledige proefmigratie met dezelfde bron en dezelfde bijlage.
- Elke migratie levert een migratieverslag: per objecttype het aantal in de bron en het aantal in de nieuwe catalogus, en een lijst van wat niet of anders is overgekomen, met de reden. Zo zijn de validatie en de rapportage van discrepanties uit Bijlage 1.1 toetsbaar.
- De functioneel beheerder keurt het verslag van de definitieve migratie goed voordat de nieuwe catalogus opengaat.

**Conflicten**

- **Deelnemers van een samenwerking.** [Bijlage 1.1](../../bronduidingen/documenten/pve-bijlage-1-1-2024-10-18.md#conflicten) legt de deelnemende gemeenten vast met *is onderdeel van*; het [GIV-Gemeenten](../informatiemodel%20en%20begrippen/giv-gemeenten.md#relaties-in-organisatie) met *is deelnemer van*. Het model gaat voor (rangorde), en de criteria volgen het.

**Open vragen**

- **Versies in ontwikkeling.** De status in ontwikkeling bestaat niet meer. Besloten is: een versie in ontwikkeling die een gemeente of samenwerking gebruikt, gaat mee als ondersteund, en haar applicatie als leverbaar; een die niemand gebruikt, gaat niet mee (besluit van de product owner, 2026-12-15; [omzetting](data-migratie-omzetting.md#waarden-status-van-een-pakketversie)). Nog uit te werken is de impact ([todo](../../todo.md)):
  - Om hoeveel versies en applicaties gaat het? De proefmigratie kan ze tellen.
  - Vervalt een applicatie waarvan alle versies vervallen, ook als er een koppeling naar verwijst?
  - Telt gepland of uitgefaseerd gebruik als gebruik?
  - Vervallen ook de referentiecomponenten, standaarden en testrapporten die alleen bij een vervallen versie staan?
  - Krijgt de leverancier bericht over wat niet meegaat, zodat hij het opnieuw kan registreren zodra het leverbaar is?
