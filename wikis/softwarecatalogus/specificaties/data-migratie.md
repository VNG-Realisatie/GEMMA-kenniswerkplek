---
id: data-migratie
type: specificaties
functiegebied: Data-migratie
pve:
- '30'
bijgewerkt: 2026-12-02
---

# Data-migratie

Specificaties voor de functionaliteitgroep *Data-migratie* (eis 30) van het PvE. Wat de bronnen toevoegen, is voortschrijdend inzicht op deze eis en staat bij de eis; er zijn geen nieuwe eisen. De termen staan in [Begrippen](begrippen.md). De migratie levert de gegevens waarmee de andere functiegebieden beginnen: organisaties ([Organisatie](organisatie.md)), pakketten en versies ([Aanbod](aanbod.md)), gebruik en koppelingen ([Gebruik](gebruik.md)), relaties met de GEMMA ([Referentiearchitectuur](referentiearchitectuur.md)) en accounts ([Toegangsbeveiliging](toegangsbeveiliging.md)); wat daar verplicht is of een status heeft, geldt ook voor gemigreerde gegevens, tenzij deze pagina het anders zegt.

## Proces

High-level swimlane (BPMN) van de migratie: wie welke stap uitvoert, en in welke volgorde, met de PvE-eis bij elke taak. De details staan bij de eis. Bron van de plaat: [data-migratie-proces.bpmn](platen/data-migratie-proces.bpmn) (BPMN 2.0, te openen in een BPMN-editor); de SVG wordt daaruit gemaakt met `tools/bpmn_svg.py`.

![Swimlane: data-migratie](platen/data-migratie-proces.svg)

## Bronnen

Het PvE is de baseline; voor de beschrijving van de migratie verwijst het naar "het Word-document Programma van Eisen Softwarecatalogus", dat niet in de bronnen staat. Het [Archi-model Softwarecatalogus](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) is leidend voor begrippen, objecten, gegevens en waardenlijsten; het beschrijft ook de ArchiMate-export (AMEFF) van de huidige catalogus, en daarmee welke gegevens er nu zijn, en laat de applicatieservice *Data-migratie* de functies Aanbod, Gebruik, Organisatie en Toegangsbeveiliging *bedienen*. Het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) (baseline) kent geen begrippen voor de migratie; zijn objecten komen via het Archi-model in de omzetting. Het issue [#23](../bronduidingen/issues/23.md) is goedgekeurd: besluitnemers stelden de dataset voor de migratie zelf samen en legden daarbij regels vast. Geen uitwerkingsdocument gaat over de migratie.

Lezen: de tabel van de eis begint met het PvE-nummer en de PvE-tekst (baseline), daarna de omschrijving en de entiteiten uit het informatiemodel. Elk acceptatiecriterium eindigt met de verwijzing naar de bronduiding die het citaat bevat, of met *(afgeleid: …)* en de redenering. Een criterium dat uit de PvE-tekst volgt, eindigt met *(PvE <nr>)* als link naar de [bronduiding van het PvE](../bronduidingen/documenten/pve-bijlage-1-2.md). Een criterium zonder verwijzing is een besluit van de redacteur. Conflicten noemen elke bron; een *voorstel* is het oordeel van de AI en blijft een open vraag tot de redacteur beslist.

## Overzicht

| ID | Titel | Functionaliteit | Prioriteit | Herkomst | Status |
|---|---|---|---|---|---|
| [30](#30-gegevens-uit-de-huidige-catalogus-migreren) | Gegevens uit de huidige catalogus migreren | Migreren data huidige SWC naar nieuwe database | Eis | aanvullend | voorgesteld |

Hoe het issue van deze functionaliteitgroep is gebruikt, staat in [Issues als achtergrond](../achtergrond/issues.md); die pagina is geen onderdeel van de specificatie.

## Data-migratie

### 30 Gegevens uit de huidige catalogus migreren

| Kenmerk | Waarde |
|---|---|
| PvE 30 | "Als aanbod- en gebruik-beheerder van de huidige Softwarecatalogus wil ik mijn reeds geregistreerde gegevens weer zien in de nieuwe Softwarecatalogus, zodat ik deze niet opnieuw hoef in te voeren. De data-migratie is beschreven in het Word-document Programma van Eisen Softwarecatalogus" Rol: Aanbod- en gebruik-beheerder; organisatie: Leverancier, Gemeente, Samenwerkingsverband. |
| Omschrijving | De gegevens van de huidige catalogus gaan over naar de nieuwe, zodat aanbod- en gebruik-beheerders ze terugzien en niet opnieuw invoeren: alle gemeenten, samenwerkingen en leveranciers met de deelnemers van samenwerkingen, de pakketten en hun versies, de koppelingen en het gebruik, en de accounts. Diensten kent de huidige catalogus niet. De gegevens worden omgezet naar de objecten en termen van het informatiemodel; een versie die een gemeente opvoerde, vervalt als de leverancier dezelfde versie al registreerde, en verwijzingen naar GEMMA-concepten die niet meer bestaan, worden gewijzigd of verwijderd. Gegevens die de huidige catalogus niet heeft, vullen de organisaties daarna zelf aan. |
| Informatiemodel | Organisatie met Organisatietype en *is deelnemer van*; Module met Moduletype en Moduleversie; Koppeling met Koppelingtype; Gebruik; *geregistreerd door*; Account en Contactpersoon ([informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#inhoud)). De bron is de beschrijving van de huidige export in het model ([AMEFF-export van de huidige catalogus](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#ameff-export-van-de-huidige-catalogus-pve-72)). Uitzondering: de omzetting van de waarden van de huidige catalogus naar die van het model staat niet in het model (zie Conflicten). |
| Type | Functioneel — gegevensmigratie (eenmalig, bij de overgang) |
| Prioriteit | Eis |
| Herkomst | aanvullend |
| Status | voorgesteld |
| Bronnen | [PvE 30](../bronduidingen/documenten/pve-bijlage-1-2.md); [#23](../bronduidingen/issues/23.md) (goedgekeurd); [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md) |

**Acceptatiecriteria**

*Doel*

- Een aanbod- of gebruik-beheerder van de huidige catalogus ziet zijn reeds geregistreerde gegevens terug in de nieuwe catalogus, zodat hij ze niet opnieuw hoeft in te voeren ([PvE 30](../bronduidingen/documenten/pve-bijlage-1-2.md)).

*Wat meegaat*

- Alle organisaties gaan mee: "Dit zijn alle gemeenten, samenwerkingen en leveranciers uit de huidige softwarecatalogus" ([#23](../bronduidingen/issues/23.md) r10).
- De relaties tussen samenwerkingen en hun gemeenten gaan mee ([#23](../bronduidingen/issues/23.md) r10).
- De pakketten en pakketversies gaan mee als modules en moduleversies, en de koppelingen als koppelingen ([#23](../bronduidingen/issues/23.md) r19).
- Het gebruik dat gemeenten en samenwerkingen registreerden, gaat mee, met de referentiecomponenten waarvoor zij een pakket gebruiken *(afgeleid: PvE 30 noemt de gebruik-beheerder en zijn "reeds geregistreerde gegevens"; de huidige export kent *gebruikt door*, *heeft klant* en *wordt gebruikt voor*, [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#ameff-export-van-de-huidige-catalogus-pve-72))*.
- Diensten gaan niet mee: de huidige catalogus kent ze niet, en "Diensten worden niet aangeleverd" ([#23](../bronduidingen/issues/23.md) r19).
- De accounts van de huidige catalogus gaan mee, met hun koppeling aan de organisatie *(afgeleid: de applicatieservice Data-migratie *bedient* ook Toegangsbeveiliging, en zonder account ziet een beheerder zijn gegevens niet terug zonder opnieuw toegang aan te vragen, [#23](../bronduidingen/issues/23.md), Inzichten)*. Hoe, is een open vraag.
- De migratie is pas af als ook de koppelingen goed zijn overgekomen: "Om deze te accepteren voor Aanbod moet ik nog zien dat de koppelingen goed geïmporteerd worden" ([#23](../bronduidingen/issues/23.md) r25).

*Omzetting naar het informatiemodel*

- De gegevens worden omgezet naar de objecten en termen van het Archi-model: pakket naar module, pakketversie naar moduleversie; gemeente, samenwerkingsverband en leverancier naar organisatie met het organisatietype Gemeente, Samenwerking of Leverancier; *heeft deelnemers* naar *is deelnemer van*; een binnengemeentelijke koppeling naar een interne en een buitengemeentelijke naar een externe koppeling; *gebruikt door* en *heeft klant* naar een gebruik; *wordt gebruikt voor* naar *gebruikt voor* *(afgeleid: het Archi-model is leidend en beschrijft beide kanten, [#23](../bronduidingen/issues/23.md), Inzichten; [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#inzichten), *De huidige export als vertrekpunt*)*.
- Wat een leverancier bij een pakketversie opgaf, gaat mee bij de module: *is geschikt voor* een referentiecomponent als *geschikt voor*, *ondersteunt* een standaardversie als compliancy *(afgeleid: dezelfde relaties in de huidige export en in het [informatiemodel](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#aanbod-view-informatiedomein-aanbod-en-gebruik))*.
- Een organisatie krijgt haar organisatietype; een module en een koppeling krijgen hun type als moduletype en koppelingtype, met *geregistreerd door* ([#23](../bronduidingen/issues/23.md) r19).
- Het koppelingtype heeft de waarden intern en extern ([#23](../bronduidingen/issues/23.md) r19).
- Een leverancier krijgt de deelname als aanbieder, een gemeente en een samenwerking de deelname als afnemer *(afgeleid: in de huidige catalogus bieden leveranciers pakketten aan en gebruiken gemeenten en samenwerkingen ze; alleen een gemeente of samenwerking kan afnemer zijn, [Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden))*.
- Een koppeling tussen twee pakketversies wordt een koppeling tussen hun modules *(afgeleid: een koppeling verbindt modules, niet versies, [Gebruik 40](gebruik.md#40-koppelingen-registreren))*.
- Een gemigreerde organisatie krijgt een eigen organisatie-ID; KvK-nummer en OIN gaan niet mee *(afgeleid: de catalogus vraagt geen extern nummer, [Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden))*.

*Opschonen*

- Een moduleversie die een gemeente of samenwerking opvoerde, vervalt als de leverancier dezelfde versie registreerde: "Versies vanuit gebruik blijven alleen behouden als er geen leverancier-moduleversie bestaat." ([#23](../bronduidingen/issues/23.md) r23) Het gebruik van de vervallen versie gaat naar die van de leverancier *(afgeleid: anders verliest de afnemer zijn gebruik)*.
- Verwijzingen naar GEMMA-concepten die niet meer bestaan, worden gewijzigd of verwijderd: "de verwijzingen naar niet meer bestaande GEMMA referentiecomponenten en standaarden wijzigen of verwijderen" ([#23](../bronduidingen/issues/23.md) r24). Wanneer welk, is een open vraag.

*Gegevens die de huidige catalogus niet heeft*

- Bij een organisatie blijven korte en lange beschrijving, logo en links leeg ([#23](../bronduidingen/issues/23.md) r7); de organisatie vult ze zelf aan ([Organisatie 71](organisatie.md#71-aanvullende-informatie-over-de-organisatie)).
- De contactpersoon van een organisatie in de huidige catalogus, "altijd maar één contactpersoon namens een organisatie" ([#23](../bronduidingen/issues/23.md) r10), wordt het aanspreekpunt van de organisatie *(afgeleid: elke organisatie heeft minimaal één aanspreekpunt, [Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden); [#23](../bronduidingen/issues/23.md), Inzichten)*.

**Conflicten**

- **Statussen van versies.** Het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#conflicten) (Conflicten 5) geeft een moduleversie de statussen in ontwikkeling, in gebruik, einde ondersteuning en teruggetrokken; de huidige export, beschreven in hetzelfde model, kent in ontwikkeling, in test, distributie en einde ondersteuning; het [GIV](../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md) alleen productiedatum en einddatum van ondersteuning. Gevolg: zonder omzetting komen versies binnen met een status die het model niet kent. Het model gaat voor. *Voorstel:* een omzettingstabel: in ontwikkeling en in test naar in ontwikkeling, distributie naar in gebruik, einde ondersteuning naar einde ondersteuning, met de datum.
- **Transportprotocol en protocol.** De huidige export kent bij een koppeling acht transportprotocollen (Message Queue, Webservices, Upload naar portaal, Digikoppeling-WUS, Digikoppeling-grote-berichten, Digikoppeling-ebMS, Database koppeling, Bestandsoverdracht); het [Archi-model](../bronduidingen/modellen/softwarecatalogus-archi-2026-11-26.md#koppelingen) een *Protocol* met file-transfer, API en webservice, en noemt het verschil zelf een fout (Ontbrekend, *Fouten*). Gevolg: zonder omzetting komen koppelingen binnen met een waarde die het model niet kent. Het model gaat voor. *Voorstel:* het model kiest de waardenlijst en de migratie legt per huidige waarde vast waarop die wordt afgebeeld (zie Open vragen, *Omzettingstabellen*).

**Open vragen**

- **Het Word-document en de dataset.** PvE 30 verwijst voor de beschrijving van de migratie naar een Word-document dat niet in de bronnen staat; de dataset waarin besluitnemers de omzetting uitvoerden, staat in de repository `VNG-Realisatie/Softwarecatalogus-datamigratie` ([#23](../bronduidingen/issues/23.md) r20), die niet is opgehaald. Zijn ze een bron?
- **Omzettingstabellen.** Naast de statussen van versies en het protocol (Conflicten) hebben ook de richting van een koppeling (left_to_right, right_to_left, bidirection), het type van een koppeling (norm, custom, unknown) en *extern pakket* (ja, nee) bij een gebruik geen vastgelegde tegenhanger in het model. *Voorstel ([#23](../bronduidingen/issues/23.md), Ontbrekend):* per waardenlijst een omzettingstabel.
- **Gebruik zonder afnemer.** In de dataset hebben 545 gebruiksobjecten (2,2%) geen afnemer, alle bij een koppeling ([#23](../bronduidingen/issues/23.md) r27, leverancier); in het model registreert een afnemer elk gebruik. *Voorstel ([#23](../bronduidingen/issues/23.md), Ontbrekend):* niet migreren, maar in een lijst voor de functioneel beheerder zetten, met de koppeling erbij.
- **Accounts.** Geen bron zegt hoe accounts overgaan: met welke rollen, hoe de gebruiker zijn account activeert (een uitnodiging, [Toegangsbeveiliging 78](toegangsbeveiliging.md#78-collegas-toegang-geven)), en wie het eerste beheeraccount van een gemigreerde organisatie is ([Toegangsbeveiliging 80](toegangsbeveiliging.md#80-het-eerste-beheeraccount)).
- **Verouderde GEMMA-verwijzingen.** r24 zegt "wijzigen of verwijderen", niet wanneer welk. [Referentiearchitectuur 73](referentiearchitectuur.md#73-een-nieuwe-gemma-release-importeren) bewaart bij een nieuwe release een relatie met een verdwenen concept en toont haar niet meer.
- **Verplichte gegevens die ontbreken.** De nieuwe catalogus maakt gegevens verplicht die de huidige niet altijd heeft: website en algemeen e-mailadres van een organisatie ([Organisatie 63](organisatie.md#63-zelf-een-organisatie-aanmelden)) en minstens één *gebruikt voor* bij een gebruik ([Gebruik 37](gebruik.md#37-alle-informatie-over-de-eigen-applicaties)). Wat gebeurt er met een gemigreerd object waaraan zo'n gegeven ontbreekt?
- **Registraties van afnemers.** In de huidige catalogus voerden gemeenten en samenwerkingen pakketten en versies op ([#23](../bronduidingen/issues/23.md) r23) en koppelingen, en registreerden leveranciers klanten (*heeft klant*). Krijgt zo'n pakket de concept-status ([Aanbod 10](aanbod.md#10-ontbrekende-pakketten-opvoeren-namens-een-aanbieder)), is zo'n gebruik bevestigd of voorgesteld ([Aanbod 8](aanbod.md#8-afnemers-van-een-pakket-registreren)), wie is eigenaar van een gemigreerde koppeling ([Gebruik 40](gebruik.md#40-koppelingen-registreren)), en worden koppelingen die na de omzetting gelijk zijn één koppeling? En wordt het gebruik van meer versies van één pakket één gebruik of een gebruik per versie?
- **Uitvoering en controle.** Hoe wordt de migratie gecontroleerd, en kan zij vooraf op proef worden gedraaid? *Voorstel ([#23](../bronduidingen/issues/23.md), Ontbrekend):* een migratieverslag met per objecttype het aantal in de bron en in de nieuwe catalogus, en een lijst van records die niet zijn overgenomen, met de reden.
