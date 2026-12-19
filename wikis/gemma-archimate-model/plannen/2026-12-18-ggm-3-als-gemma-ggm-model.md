# Plan: GGM 3.0.0 inlezen als GEMMA-GGM-model vanuit de wiki

Wiki: `wikis/gemma-archimate-model` (second-brain). Opgesteld op 2026-12-18 na een interview met de redacteur. Het eerste werk in blok 1 is dit plan overnemen als `plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md`.

## Context

De wiki leidt bedrijfsobjecten af uit wetten en beleid en matcht ze daarna op het GGM (de formele afleiding). Dat blijft de ambitie: GEMMA leidt eigen bedrijfsobjecten (BO's) af, los van het GGM. Maar er zijn nog te veel onderwerpen te gaan, en zo duurt het te lang. Daarom komt de oude methodiek er weer naast: het GGM inlezen, data-objecten markeren als BO en daaruit het BO-model afleiden. De meerwaarde is dat GEMMA weer bij is met de laatste GGM-release.

De oude methodiek staat op de GEMMA Online-pagina's *Modelleren bedrijfsobjecten en GGM* en *Koppeling met GGM*, en technisch in de *Specificatie GGM-GEMMA data-uitwisseling*. Wat nieuw is: de wiki maakt en exporteert het GEMMA-GGM-model, in plaats van de jArchi-scripts 1 tot en met 4. De redacteur importeert het in het GEMMA-GGM-model. Na een nieuwe release ruimt een script op wat verdwenen is. Waar de wiki een goedgekeurd element heeft, draagt het BO de tekst uit de wiki.

## Bevindingen (stand 2026-12-18)

### Huidig GEMMA-GGM-model en GEMMA

- **GEMMA-GGM-model** (`VNG-Realisatie/GEMMA-GGM-Archi-repository`, develop, export van dec. 2024):
  - 1130 data-objecten: 503 met markering `Business object`, 595 `Data object`, 16 `te bepalen` en 16 `beleidsdomein niet af`.
  - 503 BO's en 15 BO-BO-relaties die met de hand zijn afgeleid.
  - 49 beleidsdomeinen, 12 groepen Iv3 en 95 views.
- **In GEMMA** staan dezelfde 503 BO's met hetzelfde Archi-id. Ze hebben verder alleen de aggregaties vanuit de beleidsdomeinen, dus verwijderen raakt niets anders.
- **Vergeleken met 3.0.0**: van de 503 oude BO's staan er 461 nog in GGM 3.0.0 (dezelfde GGM-guid). 42 oude BO's en 146 oude data-objecten zijn weg.

### GGM 3.0.0

- 1522 classes, 838 enumeraties en 2452 relaties: association, generalization, usage, aggregation en abstraction.
- **De packages zijn strikt hiërarchisch.** Elke class staat in precies één package: Iv3-hoofdfunctie › beleidsdomein (soms genest, zoals Erfgoed › Archeologie) › model. Dat is de hiërarchie die het oude model ook gebruikte.
- **Diagrammen zijn niet hiërarchisch.** Een diagram is een plaat met objecten uit allerlei packages:
  - 140 van de 249 diagrammen tonen objecten uit meer dan één beleidsdomein;
  - 127 classes staan op diagrammen van meer beleidsdomeinen, en 25 alleen op een diagram van een ander beleidsdomein;
  - 99 Kern heeft 123 diagrammen, waaronder de RSGB-catalogus en 65 detaildiagrammen van één object (namen in hoofdletters).

  De keten Iv3 › beleidsdomein › diagram › object breekt dus bij de diagrammen.
- **596 classes staan op geen enkel diagram**:
  - 531 zijn IMBOR 2025. IMBOR is een taxonomie met één overzichtsdiagram; 333 van deze objecten hebben alleen generalisaties.
  - 36 komen uit RSGB en RGBZ (groepattribuutsoorten, referentielijsten, archief).
  - Ongeveer 29 liggen verspreid; waarschijnlijk zijn ze nieuw en nog niet getekend.
- **IMBOR** (563 objecttypen) hangt onder Object › FysiekObject › Geo-object, met daaronder ongeveer 70 subtypen. Constructie heeft 381 nakomelingen, verdeeld over subtypen als Kunstwerk, Straatmeubilair, Installatie, Bord en Leiding. Het oude model had geen IMBOR: Beheer Openbare Ruimte had 13 BO's, zoals MOOR-melding en Schouwronde.

### Andere bronnen

- **Bedrijfsarchitectuur-wiki** (`~/Documents/GitHub/llm-wikis/Bedrijfsarchitectuur/Wiki/`): de BO-pagina's hebben 241 GGM-guids, waarvan 220 in 3.0.0. `Analyses/entiteitendekking/` deelt entiteiten in als *met BO*, *ondersteunend* of *n.v.t.*.
- **Script 5** (`archi-scripts/Scripts/GGM/5_ggm_gemma_export.ajs`) maakt de CSV voor het GGM. Het leest de directe kinderen van `/Business/_Sync GEMMA en project/GGM/Bedrijfsobjecten`, met `Object ID`, `GGM-guid`, `GGM-naam`, `GGM-uml-type`, `GGM-definitie`, `Toelichting`, `GGM-toelichting`, `Synoniemen`, `GGM-synoniemen`, `Bron`, `GGM-bron`, `GEMMA URL` en `Alternate name`.
- **Object ID**: `Scripts/GEMMA/setObjectID.ajs` zet het `Object ID` van nieuwe objecten.
- **Gedeelde export-skill** `~/ai/skills/archimate/archimate-export` (conventie versie 1): de herkomst `new` krijgt een id dat uit een sleutel wordt afgeleid, en `linked` wordt nooit verwijderd.

## Besluiten van de redacteur (2026-12-18, herzien 2026-12-19)

1. **BO-relaties afleiden** (herzien 2026-12-19; neemt het eerdere besluit Doorgeven op). Elk data-object dat geen BO is, krijgt één type. De typen gelden in deze volgorde:

   | Type | Wanneer | Uitkomst |
   |---|---|---|
   | Rechtstreeks | GGM-relatie tussen twee BO's, ook een self loop of generalisatie | gaat mee |
   | Variant | specialisatie, duplicaat of archiefkopie van één BO (volgens de markering); ook een IMBOR-subtype onder precies één hoofdgroep die BO is | de relaties gaan naar dat BO; een self loop wordt een self loop op dat BO; een relatie met het eigen BO vervalt |
   | Overerving | supertype dat geen BO is, met BO's als subtype | de relaties gaan naar de dichtstbijzijnde BO-subtypen |
   | Opgaan | regel, onderdeel, fase of eigenschap van één BO, of een verzoek dat tot dat BO leidt; ook via een keten van data-objecten die opgaan | dat BO neemt de relaties over; een self loop vervalt |
   | Schakel | per paar BO-buren A en B (ook A–A) dat de toets doorstaat: volgt uit A–X–B iets over dít A en dít B? | één relatie per paar: één van de twee relaties wordt A–B; bij A–A een self loop op A |
   | Gedeeld | twee of meer BO-buren, geen enkel paar doorstaat de toets (gedeeld onderdeel, kenmerk of indeling) | vervalt met zijn relaties |
   | Uiteinde | één BO-buur, ook als een pad via andere data-objecten verder loopt | vervalt met zijn relaties |
   | Twijfel | geen type is zeker | naar de redacteur |

   - Wie beslist: Variant, Overerving en Uiteinde het script, uit de markering en de generalisaties; Opgaan, Schakel en Gedeeld de AI per geval in het register; Twijfel de redacteur.
   - Alleen directe buren tellen, nadat Variant, Overerving en Opgaan zijn toegepast.
   - Naam: een afgeleide relatie houdt de GGM-naam, of krijgt een label (een term die gemeenten herkennen) als de naam het weggevallen object noemt of niet leest. Geen toelichting over het pad: het BO-model komt losser van het GGM.
   - Type: bij Variant en Overerving blijft het type van de relatie; bij Opgaan en Schakel wordt het een associatie.
   - Geen beperking per paar: alle rechtstreekse en afgeleide relaties blijven, ook meer tussen hetzelfde paar en meer self loops op één BO. Alleen een echt dubbele relatie (hetzelfde paar, dezelfde richting en dezelfde naam of hetzelfde label) vervalt.
2. **Markeren** (herzien 2026-12-19). Een GEMMA-markering is geen besluit, maar een reden om te valideren. De stappen gelden in volgorde; de eerste die een uitkomst geeft, beslist:

   | Stap | Wie | Type | Uitkomst |
   |---|---|---|---|
   | 1 | redacteur | Besluit van de redacteur (`besluit:` in het register) | dat besluit |
   | 2 | script | Filter: Waardelijst (enumeratie), Techniek (geen Objecttype, technisch package, extern), Archiefkopie (package archief), IMBOR-bovenlaag, IMBOR-subtype | geen BO; een archiefkopie die een bron BO noemt, gaat naar stap 4 om de levende kopie te vinden |
   | 3 | script | Wiki-match (goedgekeurd element in deze wiki) | BO |
   | 4 | AI | Validatie van alles wat overblijft met de vier criteria (herkenbaar, zelfstandig, wordt bewerkt, levenscyclus); de oude markering en de Bedrijfsarchitectuur-wiki wegen mee als argument | BO, of geen BO met een type |
   | 5 | redacteur | Twijfel | voorleggen |

   - Weging: een oud BO valt alleen af als een criterium duidelijk faalt of als de Bedrijfsarchitectuur-wiki het ook geen BO noemt; anders is het twijfel. Wat met de bronnen overeenstemt, handelt de AI licht af (één regel reden).
   - De 146 oude BO's die in blok 2 afvielen en die de Bedrijfsarchitectuur-wiki ook geen BO noemt, blijven zo (besluit 2026-12-19).
   - Typen voor geen BO, met het relatietype dat ze in besluit 1 als startpunt krijgen: Variant (specialisatie, duplicaat, archiefkopie, kopie; `variant_van` verplicht) → Variant; Deel (onderdeel, fase, regel) → Opgaan; Eigenschap (eigenschap, status, gegevensgroep) → Opgaan; Koppeling (relatieklasse, rol) → Schakel; Gebeurtenis → Opgaan of Schakel; Indeling (classificatie, typering; de naam op -type of -soort is een signaal) → Gedeeld; Referentie (referentiegegeven, statistiek, geen gebruik) → Gedeeld of Uiteinde; Verzamelbegrip (modelleursbegrip, IMBOR-detail) → Overerving of Gedeeld; Hulpmiddel (drager, hulpmiddel, bedrijfsmiddel, technisch, modelleursnaam) → Gedeeld of Uiteinde.
   - Specialisatie: een subtype is alleen een eigen BO als gemeenten het als eigen begrip met een eigen werkwijze kennen (zoals Uitkering of Omgevingsvergunning).
3. **Label- en definitievoorrang** (herzien 2026-12-19; neemt het eerdere besluit Duplicaten op).
   - Naam en definitie van een BO: (1) een goedgekeurd element in deze wiki, (2) de GEMMA-tekst uit het GEMMA-GGM-model, (3) een verbetering door de AI van de GGM-tekst, (4) de GGM-tekst.
   - De AI verbetert alleen als de naam niet klopt (een modelleursnaam of een homoniem) of de definitie ontbreekt, onvolledig is of tekstuele fouten heeft, en blijft bij de geest van het GGM. Bij twijfel, en als het GGM inhoudelijk fout is, legt zij het voor.
   - Een GEMMA-tekst die gelijk is aan de GGM-tekst, of alleen een spelfout heeft, verbetert de AI zoals een GGM-tekst. Een GEMMA-tekst die inhoudelijk afwijkt, blijft; is hij fout of onvolledig, dan wordt dat een GEMMA-terugmelding.
   - Een GEMMA-tekst die gelijk is aan de GGM-tekst van een eerdere release, telt als GGM-tekst: de tekst van de nieuwe release (of de verbetering door de AI) gaat voor, zonder GEMMA-terugmelding (besluit 2026-12-19). Alle GEMMA-teksten in het GEMMA-GGM-model van december 2024 zijn zo'n eerdere GGM-tekst.
   - Is een GGM-definitie inhoudelijk fout, dan wordt het voorstel van de AI de tekst van het BO, met een GGM-releaseterugmelding van type tekst (besluit 2026-12-19).
   - De verbetering staat in de GEMMA-velden (naam, definitie) en in het register (`bo_naam`, `bo_definitie`, met een reden). `GGM-naam` en `GGM-definitie` houden de GGM-tekst als die afwijkt.
   - Duplicaten: een GGM-entiteit met de naam van een BO in een ander beleidsdomein wordt getoetst op definitie en toelichting. Een echt duplicaat is een Variant (besluit 1). Een ander begrip wordt een BO met een specifiekere naam (`bo_naam`); de GGM-guid blijft.
   - Welke entiteit van een groep echte duplicaten het BO draagt (besluit 2026-12-19), in deze volgorde: het package van de basisregistratie die eigenaar is van het begrip (zoals BAG), een kern-package (RGBZPlus, RSGBPlus), een domein Generiek dat het hele begrip dekt, anders het package van de wiki-match. Het beleidsdomein van het BO volgt uit die entiteit. Heeft een algemeen begrip geen entiteit in een kern-package, dan komt er een GGM-releaseterugmelding van type structuur. Een oud BO dat zo een Variant wordt, geeft zijn id met `neemt_over_van` door, tenzij het nieuwe BO zelf een oud BO is.
4. **Volledige GGM-kopie**: de export bevat een volledige kopie van het GGM als data-objecten, met hun relaties en een realisatie van data-object naar BO.
5. **Export zonder views**: groepen dragen de indeling. Naar GEMMA gaat de BO-kant als tweede export uit de wiki; `createProjectModel` vervalt.
6. **CSV via script 5**: de CSV aan het GGM blijft Archi-script 5. De export houdt de mappen en eigenschapsnamen die het script leest.
7. **Object ID door de redacteur**: de export maakt geen `Object ID`. Dat doet de redacteur met `setObjectID.ajs`. Het Archi-id is dat van het object in Archi; zie Id's hieronder.

## Aanpak

### Filter: welke GGM-entiteiten nooit BO worden

Een gefilterde entiteit blijft een data-object, maar wordt nooit BO. De regel staat bij de markering, en de redacteur kan per geval anders besluiten.

| Filter | Aantal | Waarom |
|---|---|---|
| Enumeratie | 838 | waardelijst, geen object |
| Class zonder stereotype *Objecttype*: *Interface* (GML3-geometrie zoals `GM_Point`) en zonder stereotype (proxyconnectoren, diagramhulpjes zoals `DetailleringSubjecten`) | 43 | techniek of tekenhulp |
| Class in een package *Groepattribuutsoort*, *Referentielijsten*, *archief* of met stereotype *Extern* | 80 | attribuutgroep, codetabel of verouderd |
| Abstracte IMBOR-bovenlaag: Object, FysiekObject, Geo-object, ReëelObject, Virtuele ruimte | 5 | indeling, geen beheerobject |
| IMBOR onder het hoofdgroepniveau: BO wordt alleen een hoofdgroep (een subtype van Constructie, zoals Kunstwerk, Straatmeubilair, Installatie, Bord of Leiding, of een subtype van Geo-object, zoals Groenobject, Oppervlaktewater, Terreindeel, Verhardingsobject of Verlichtingsobject). Een dieper subtype staat in `GGM-specialisaties` van zijn hoofdgroep. | ongeveer 500 | het BO-model blijft overzichtelijk, en GEMMA hoeft de beheertaxonomie niet over te nemen |
| Naam eindigt op *-type* of *-soort*, of begint met *Soort*, *Type* of *Categorie*, tenzij die al als BO was gemarkeerd | ongeveer 8 | typering |

### Markeren: drie bronnen naast elkaar

Na het filter komen per object drie bronnen samen. Elk zegt BO, geen BO of niets.

| Bron | Wat telt als BO | Wat telt als geen BO |
|---|---|---|
| **Oude markering**: `ArchiMate-type` in het huidige GEMMA-GGM-model, via de GGM-guid (`{…}` wordt `EAID_…`) | `Business object` | `Data object` |
| **Deze wiki**: een goedgekeurd element van type bedrijfsobject of afspraak met een match op deze GGM-entiteit (de match andersom gelezen) | er is zo'n element | — (zegt alleen iets bij een match) |
| **Bedrijfsarchitectuur-wiki**: een BO-pagina met deze `ggm_guid`, of de rij in `Analyses/entiteitendekking/` (op naam en beleidsdomein) | een BO-pagina, of de rij zegt *met BO* | de rij zegt *ondersteunend aan BO* (classificatie, detail, onderdeel) of *n.v.t.* |

Uitkomst per object:

| Geval | Uitkomst | Schatting* |
|---|---|---|
| Deze wiki heeft een match | BO | ongeveer 14 |
| Oude markering en Bedrijfsarchitectuur-wiki zeggen hetzelfde | overnemen | ongeveer 170 BO en 70 DO |
| Oude markering zonder bevestiging (de Bedrijfsarchitectuur-wiki zegt niets of het tegendeel) | de AI controleert, twijfel voorleggen | ongeveer 290 oude BO's en 125 oude DO's, waarvan ongeveer 27 DO's met een BO-pagina in de Bedrijfsarchitectuur-wiki |
| Geen oude markering, wel een uitspraak van de Bedrijfsarchitectuur-wiki | overnemen | ongeveer 24 |
| Geen enkele bron (nieuw in 3.0.0, *te bepalen*, *beleidsdomein niet af*) | oordeel van de AI, twijfel voorleggen | ongeveer 175, plus ongeveer 40 IMBOR-hoofdgroepen |
| Je hebt al over het object besloten | jouw besluit | — |

\* Geschat op het huidige model. De Bedrijfsarchitectuur-wiki is bij de schatting alleen grof ingelezen.

- **Jouw besluit**: je antwoord op een voorgelegde vraag staat per object in het register (`besluit:`, met datum). Het gaat voor alle regels, ook bij de volgende GGM-release. Zo hoef je niets twee keer te beslissen.
- **Het oordeel van de AI** is kort, met een reden van één regel per object, per beleidsdomein. Twijfel gaat met context en meerkeuzeopties in één bundel naar jou. De criteria staan hieronder.

### Hoe de AI oordeelt: BO of geen BO

**De maatstaf** komt uit het kennismodel van deze wiki ([bedrijfsobject-modelleerafspraken](../kennismodel/bedrijfsarchitectuur/bedrijfsobject-modelleerafspraken.md), en de toetskenmerken in [kenmerken-en-beslistabel](../kennismodel/kenmerken-en-beslistabel.md)). Een bedrijfsobject is een ding waar de gemeente mee werkt: het wordt geregistreerd, bijgewerkt of geraadpleegd door gemeentelijk gedrag. De AI past die toets licht toe op wat het GGM per entiteit geeft: naam, definitie, toelichting, attributen, relaties, generalisaties en beleidsdomein. Daarnaast weegt zij de oude markering en de uitspraak van de Bedrijfsarchitectuur-wiki mee. Er wordt geen bron gezocht en geen beoordeling per begrip gemaakt.

**BO als alle vier ja zijn:**

| Criterium (kennismodel) | Vraag | Signaal in het GGM voor nee |
|---|---|---|
| *herkenbaar* | Kennen gemeentelijke domeinexperts het als een eigen begrip? | een technische of modelleursnaam (`GM_…`, `…Proxy`, `Detaillering…`, een samengestelde CamelCase-hulpklasse); geen definitie |
| *zelfstandig* | Heeft het een eigen betekenis, en is het geen eigenschap, status, classificatie of onderdeel van één ander object? | alleen attributen als code, naam of omschrijving (typering); een relatieklasse zonder eigen gegevens; een object dat alleen voor één ander object bestaat en daarmee een compositie heeft (zoals een regel van een factuur) |
| *wordt bewerkt* | Registreert, wijzigt, raadpleegt of verstrekt een gemeente het in haar werk, en niet alleen beleidsmatig? | alleen een referentie- of brongegeven van buiten dat de gemeente nooit raakt |
| *exemplaren met levenscyclus* | Ontstaan, veranderen en eindigen de exemplaren? | een vaste waardelijst of code; een gegevensgroep zonder eigen identiteit |

**Specialisaties.**

- Een subtype is alleen een eigen BO als gemeenten het als een eigen begrip met een eigen werkwijze kennen (zoals Omgevingsvergunning onder Vergunning).
- Anders is het geen BO, en komt het in `GGM-specialisaties` van het BO erboven. Zo deed het oude model het al: 67 BO's hebben die eigenschap.
- Een abstract supertype dat gemeenten als begrip kennen (zoals Adresseerbaar object) kan wel BO zijn.

**Twijfel**, naar jou met opties:

- de criteria spreken elkaar tegen;
- de oude markering en de Bedrijfsarchitectuur-wiki zijn het oneens zonder duidelijke reden;
- de keuze tussen een eigen BO en een specialisatie is niet duidelijk;
- de definitie ontbreekt of zegt te weinig.

De opties zijn meestal: *BO*, *geen BO*, *specialisatie van X*, of *BO, samen met Y* (een duplicaat in een ander beleidsdomein).

**Vorm in het register**: per object `bo: ja|nee`, `grond: oordeel`, en bij nee het criterium dat faalt (bijvoorbeeld `zelfstandig: typering`). Zo is elk oordeel in één regel te controleren.
- `tools/gemma_ggm.py markeer` legt de bronnen naast elkaar, past het filter en de uitkomsten toe die vastliggen, en zet de rest open in `modellen/ggm/gemma-ggm/markering.yaml`. Een script maakt de pagina.

### Indeling: hiërarchie via de package, diagrammen ernaast

- **Hiërarchie** (strikt, zoals nu): Iv3-groep › beleidsdomein (genest waar het GGM nest) › object, afgeleid uit de package van elk object. Elk BO en data-object heeft precies één aggregatie vanuit zijn beleidsdomein. Bestaande aggregaties en groepen houden hun id.
- **Diagramgroepen** staan naast de hiërarchie. Een diagram wordt een groep met `GGM-type=Diagram`, onder het beleidsdomein dat het diagram bezit. De groep aggregeert de objecten die erop staan, ook die van een ander beleidsdomein. Zo blijft de hiërarchie heel: wie de beleidsdomeinindeling volgt, negeert de aggregaties vanuit een diagramgroep.
- **Welke diagrammen** (voorstel): alle diagrammen behalve de technische. Dat zijn de RSGB-catalogus en *Tekenwijze*, *Diagrammen intern gebruik*, GML3, en de 65 detaildiagrammen van één object. In de export naar GEMMA gaat een diagramgroep alleen mee als zij een BO toont.
- **De beleidsdomeinen zijn de packages van GGM 3.0.0** met stereotype *Domein*, en de Iv3-groepen zijn het bovenste niveau daarvan.
- **Groepen uit het huidige GEMMA-GGM-model.** Dat model heeft 49 groepen `Beleidsdomein` uit eerdere GGM-releases (`GEMMA-GGM_Beleidsdomeinen.csv`), met een beschrijving van VNG en een Archi-id dat GEMMA gebruikt. Bestaat een domein nog, dan zet de export dat groepsobject voort in plaats van een nieuw te maken. Zo houden GEMMA en GEMMA Online dezelfde groep met haar beschrijving.
  - 25 namen zijn gelijk. Die koppelt het script zelf.
  - Van de andere 24 zijn er ongeveer 10 technisch (Dimensies, Relatieklasse, Metagegevens, Datatypes, Referentielijsten, Groepattribuutsoort, Union, Complex datatype, Enumeratiesoort, Tekenwijze). Die vervallen en gaan naar de eenmalige opruiming.
  - Ongeveer 14 zijn hernoemd of verplaatst in het GGM, zoals Museum → Musea, Jeugdbescherming → Jeugdbescherming en reclassering, RSGB Model → RSGBPlus en Economie → 3 Economie. Voor elk daarvan stelt de AI in `groepen.yaml` voor: voortzetten (id en beschrijving blijven) of vervallen. Twijfel gaat naar de redacteur.
  - Een nieuw domein in 3.0.0 (zoals Erfgoed, Schulden of Wmo) wordt een nieuwe groep.

### Relaties (script)

`tools/gemma_ggm.py afleiden` volgt besluit 1 (herzien). Het register `relatienamen.yaml` heeft per data-object dat geen BO is en een BO-buur heeft één item met het type. Het script zet Overerving en Uiteinde; de AI zet Opgaan (met `in`), Schakel (met `relaties`: per paar de relatie die blijft en het BO dat het data-object vervangt), Gedeeld of Twijfel, met een reden. `labels` geeft een afgeleide relatie een andere naam. De klasse `Afleiding` maakt daaruit alle BO-relaties, met de GGM-guid van de relatie en de herkomst (rechtstreeks, variant, overerving, opgaan, schakel). De export in blok 4 gebruikt die lijst. De met de hand afgeleide relaties uit het oude model staan als `oud_afgeleid` bij het data-object; de export herkent een bestaande relatie aan bron, doel en type.

### Export (adapter op de gedeelde skill)

`tools/gemma_ggm_export.py` maakt JSON voor `~/ai/skills/archimate/archimate-export`, met het voorvoegsel `wiki-gemma-ggm` en `--target`:

| Bestand | Doelmodel | Inhoud |
|---|---|---|
| `export/gemma-ggm.archimate` | GEMMA-GGM-model | data-objecten, BO's, alle relaties, realisaties, groepen en aggregaties |
| `export/gemma-ggm-bedrijfsobjecten.archimate` | GEMMA-model | BO's, BO-relaties, groepen en aggregaties naar BO's |

- **Mappen** zoals nu (script 5):
  - BO's direct in `Business/_Sync GEMMA en project/GGM/Bedrijfsobjecten`;
  - data-objecten in `Application/Data-objecten (GGM)`;
  - groepen in `Other/_Sync GEMMA en project/GGM/{Taakvelden Iv3,Beleidsdomeinen,Diagrammen}`.
- **Id's**:
  - Bestaat een object al in het doelmodel, dan neemt de export zijn Archi-id over. Een object wordt herkend aan zijn GGM-guid, een afgeleide relatie aan bron, doel en type, en een groep via `groepen.yaml`.
  - Een object dat nergens bestaat, moet in het bestand toch een id hebben (dat eist het formaat van Archi). De export geeft het een willekeurig id in het formaat van Archi (`id-` + 32 hex), dus niet afgeleid. Na de import is het een gewoon Archi-object, en elke volgende export vindt het terug via de GGM-guid.
  - Nooit een `Object ID`, en dus ook geen `GEMMA URL` bij een nieuw object.
- **Conventie versie 2** (de gedeelde skill, eerst `SPEC.md`): een object dat de export voortaan bezit, mag een id uit het doelmodel overnemen. Het geldt dan als `new`, wordt verwijderd als het verouderd is, en krijgt geen `previous name` of `previous documentation`. De roundtrip-test dekt het.
- **Eigenschappen**: zoals de specificatie, aangevuld:

| Object | Eigenschappen |
|---|---|
| BO | `Object ID` (overgenomen), `GGM-guid`, `GGM-uml-type`, `GGM-naam` en `GGM-definitie` (als ze afwijken), `Toelichting`/`GGM-toelichting`, `Synoniemen`/`GGM-synoniemen`, `Bron`/`GGM-bron`, `GEMMA URL` (als er een Object ID is), `Alternate name`, `GEMMA type=Bedrijfsobject`, `GGM-specialisaties`, `Let op`; **nieuw**: `GGM-release`, `GGM-stereotype`, `GGM-herkomst`, `wiki-gemma-ggm tekst uit` (wiki, gemma-ggm, ggm), `wiki-gemma-ggm pagina` |
| Data-object | `GGM-guid` (vervangt `GGM-guid-imported`), `GGM-uml-type`, `GGM-stereotype`, `GGM-release`, `ArchiMate-type` (de markering), `wiki-gemma-ggm markering grond` |
| Vervangende relatie | naam van de gekozen relatie of het label van de AI, `wiki-gemma-ggm vervangt` (de GGM-guid van de gekozen relatie) |
| Groep | `GGM-type` (Iv3, Beleidsdomein, Diagram), `GGM-guid`, de GEMMA-eigenschappen uit `groepen.yaml` |

  `Latest Sync Date`, `Datum-tijd-export` en `GGM-datum-tijd-export` vervallen, want de exportdatum van de sync neemt hun rol over.

- **Overlap met de export wiki-gemma-model**: een wiki-element waarvan de GEMMA-match een BO uit deze export is, gaat daar alleen mee als referentie. Naam en definitie komen via deze export.
- **Rapport** `export/rapport-gemma-ggm.md`:
  - de aantallen;
  - de BO's waarvan de tekst verandert;
  - nieuwe en vervallen BO's;
  - wat de eerste export in GEMMA-GGM niet overneemt (42 oude BO's, 146 oude data-objecten, 95 views, *Beleidsdomeinen leeg*). Dat ruimt de redacteur één keer met de hand op.

### GEMMA Online

- *Modelleren bedrijfsobjecten en GGM* en *Koppeling met GGM* worden herschreven via `wiki-sync-edit` in `wikis/gemma-online`, en pas na akkoord gepubliceerd.
- Voor deze wiki worden de twee pagina's, de specificatie, het GEMMA-GGM-model en de entiteitendekking met `wiki-ingest` ingelezen als bron, met een bronduiding in `modellen/ggm/bronduidingen/`.

## Werklast: de zwaarste stappen

| Stap | Omvang | Wie |
|---|---|---|
| Conventie versie 2, de adapter, tests en de roundtrip in Archi | het meeste codewerk; de roundtrip vraagt Archi op de command line | AI |
| Markeren | ongeveer 415 oude markeringen controleren, ongeveer 175 objecten zonder bron en 40 IMBOR-hoofdgroepen beoordelen, licht per object; verwacht 30 tot 60 twijfelgevallen | AI, de redacteur alleen bij twijfel |
| Eerste import en opruiming | 42 BO's, 146 data-objecten en 95 views eenmalig weg, daarna `setObjectID`, script 5 en de tweede export naar GEMMA | redacteur in Archi |
| GEMMA Online-pagina's | twee pagina's herschrijven, akkoord | AI, redacteur |
| `groepen.yaml` | 25 bestaande groepen koppelt het script; ongeveer 14 hernoemde groepen voortzetten of laten vervallen | AI, licht |
| Relaties | ongeveer 41 keer een vervanger kiezen en ongeveer 61 meldingen | AI, de redacteur bij de meldingen |

De aantallen zijn geschat met de oude markeringen; ze veranderen met de nieuwe.

## Blokken en werkwijze

| Blok | Wat | Denkniveau | Waar de redacteur iets doet | Overdracht |
|---|---|---|---|---|
| 1 | Plan in `plannen/`; bronnen inlezen; parser (de map van een diagram, het isAbstract-kenmerk); `tools/gemma_ggm.py` (inlezen, `filter`, `markeer`, `afleiden`); schema's van de registers; tests | middel | — | commit `tools`/`add`; handoff |
| 2 | `groepen.yaml`; `markering.yaml` invullen; twijfel in één bundel voorleggen | hoog | twijfelgevallen; AKKOORD op de registers | commit `add`; nieuwe Sessie |
| 3a | Markering herzien volgens besluit 2 (herzien): het script (filter zonder typering, typen, `variant_van`), de validatie door de AI, twijfel in één bundel | hoog | twijfel; AKKOORD | commit `add`; nieuwe Sessie |
| 3b | Relaties volgens besluit 1 (herzien): het script (Overerving, Opgaan via een keten, type, geen beperking per paar, self loops, relatietype per data-object), het oordeel van de AI per data-object, twijfel in één bundel | hoog | twijfel; AKKOORD | commit `add`; nieuwe Sessie |
| 3c | Teksten volgens besluit 3 (herzien): `bo_definitie`, verbeteringen van de AI, GEMMA-terugmeldingen bij een afwijkende foute GEMMA-tekst | hoog | twijfel; AKKOORD | commit `add` |
| 4 | Conventie versie 2; `tools/gemma_ggm_export.py`; referentieregel in `archimate_export.py`; skill `gemma-archimate-model-ggm-release` uitbreiden; ARCHITECTURE.md §6.5 | middel | akkoord op de export | commit `rules`/`tools`/`export`; nieuwe Sessie |
| 5 | GEMMA Online-pagina's herschrijven, valideren, publicatievoorstel | middel | AKKOORD op publiceren | commit; publish |
| 6 | Import, met stappen voor de redacteur; de AI controleert | laag | één stap per keer, zie hieronder | handoff |

Stappen in blok 6, eerst op kopieën:

1. In GEMMA-GGM: importeer `export/gemma-ggm.archimate` met bijwerken van bestaande objecten aan. Draai daarna `archimate_sync.ajs` (voorvoegsel `wiki-gemma-ggm`), doe de eenmalige opruiming volgens het rapport, draai `setObjectID.ajs`, en tot slot script 5.
2. De AI maakt `export/gemma-ggm-bedrijfsobjecten.archimate` opnieuw, met `--target` op het bijgewerkte GEMMA-GGM, zodat de nieuwe Object ID's meegaan. Importeer het in GEMMA en draai `archimate_sync.ajs`.
3. De AI controleert de aantallen tegen het rapport, dat elk BO een Object ID heeft, de CSV-kolommen en het verschil met de vorige CSV.

Bij een volgende GGM-release: `tools/ggm.py release`, dan `markeer` (alleen nieuwe objecten open), `afleiden` en de export. De sync verwijdert wat het GGM niet meer heeft.

## Verificatie

- `uv run python -m pytest wikis/gemma-archimate-model/tools/tests`: het filter, de markeervolgorde, de omzetting van guids, het overnemen en vervangen van relaties (precies twee buren, meer buren, lang pad), de hiërarchie (één beleidsdomein per object), en `--check` op de JSON van de adapter.
- Gedeelde skill: de unittests en de roundtrip, ook voor het overnemen van een id en een nieuw object dat bij de tweede export via de GGM-guid wordt teruggevonden.
- Proefexport tegen het GEMMA-GGM AMEFF:
  - de 461 oude BO's die blijven, houden hun id;
  - de 15 afgeleide relaties komen terug of worden gemeld;
  - script 5 vindt de map en de eigenschappen.
- `llmwiki lint`, `llmwiki commit-check`, en het woordbudget van de skills die wijzigen.

## Stand na blok 1 (2026-12-19)

`tools/gemma_ggm.py` draait op GGM 3.0.0. De registers staan in `modellen/ggm/gemma-ggm/`, met schema's in `schemas/gemma-ggm-*.schema.json`.

- **Markering**: 1437 gefilterd, 9 BO door een match vanuit deze wiki, 177 BO en 103 geen BO bevestigd (oude markering en Bedrijfsarchitectuur-wiki eens), 26 BO en 82 geen BO alleen volgens de Bedrijfsarchitectuur-wiki, 526 open.
- **Open voor het oordeel van de AI** (blok 2): 257 oude BO's zonder bevestiging, 114 IMBOR-hoofdgroepen, 79 objecten zonder bron, 53 oude DO's zonder bevestiging, 20 gefilterde objecten die een bron BO noemt, en 3 die de Bedrijfsarchitectuur-wiki alleen als duplicaat kent.
- **Groepen**: 41 packages gekoppeld aan een oude groep met dezelfde naam, 20 nieuw, 24 oude groepen open.
- **Relaties** (met de markering van nu): 292 overgenomen, 34 vervangers te kiezen (1 al uit de oude afgeleide relaties), 107 meldingen. Die aantallen veranderen als de markering af is.

Bijstellingen tegenover de aanpak hierboven:

- **Constructie** hoort bij de IMBOR-bovenlaag van het filter. Zo zijn de subtypen ervan (Kunstwerk, Straatmeubilair en dergelijke) de hoofdgroepen. Dat geeft 114 hoofdgroepen, niet ongeveer 40. De AI kan een hoofdgroep die gemeenten niet als eigen begrip kennen, in blok 2 alsnog op geen BO zetten.
- **Typering** vangt 48 objecten, niet ongeveer 8. Elk ervan was in het oude model een data-object of is nieuw. De regel slaat een object over als een bron het BO noemt, zoals Zaaktype.
- **Archiefkopieën**: 18 oude BO's (onder andere Pand, Verblijfsobject, Nummeraanduiding, Gemeente en Partij) wijzen naar de kopie in RSGB `archief` of `Referentielijsten`. De levende kopie staat in 3.0.0 elders (bijvoorbeeld BAG). Een gefilterd object dat een bron BO noemt, gaat daarom naar de AI. Die zet de levende kopie op BO met `neemt_over_van` (de guid van de archiefkopie), zodat het oude BO zijn id en Object ID meeneemt naar de levende kopie. Dat overnemen hoort bij de export in blok 4.

## Stand na blok 2 (2026-12-19)

- **Groepen**: 8 oude groepen worden voortgezet onder hun nieuwe naam (Participatie als Inkomen, op besluit) en 16 vervallen: 10 technische groepen, en 6 die in 3.0.0 geen Domein-package meer zijn (Dienstverlening, Economie, Veiligheid en Vergunningen, Generiek, Inkomsten, Vermogen). Er staat niets meer open.
- **Markering**: de 526 open objecten zijn beoordeeld: 99 BO en 426 geen BO, waarvan 129 als specialisatie van een BO (`specialisatie_van`), en één BO op besluit (Stadspas). Samen 312 BO's, waarvan 17 IMBOR-hoofdgroepen. Van de oude BO's worden er 214 geen BO, vooral onderdelen, fasen, statussen, referentietabellen, archiefkopieën en duplicaten.
- **Nieuw veld** `bo_naam`: de naam van het BO als de GGM-naam elders een ander begrip is (Huishouden in Sociaal Domein Generiek → Feitelijk huishouden, Debiteur in Terug- en invordering → Invorderingsdebiteur). De export in blok 4 gebruikt die naam, en zet de GGM-naam in `GGM-naam`.
- **Relaties** (met de nieuwe markering): 451 overgenomen, 40 vervangers te kiezen (2 al gekozen), 126 meldingen. Dat is het werk van blok 3.

## Aannames (benoemd)

- Een naam in CamelCase of met hoofdletters midden in de naam (OpenbareRuimte, Beschikte Voorziening) is een modelleursnaam in de zin van besluit 3: het BO krijgt de naam in gewone spelling (Openbare ruimte, Beschikte voorziening). Afkortingen die gemeenten kennen (BOA, PIP, MJOP) blijven.
- IMBOR alleen op het niveau van de hoofdgroep. Een dieper subtype is geen BO: zo krijgt GEMMA ongeveer 40 IMBOR-BO's in plaats van 560.
- De technische diagrammen gaan niet mee als groep (zie Indeling).
- De oude views in GEMMA blijven staan tot het GEMMA-team besluit (GEMMA Online toont ze). Het rapport noemt ze.

## Stand in blok 3 (2026-12-19)

- **Besluiten herzien**: 1 (BO-relaties afleiden, met de typen), 2 (Markeren, met de stappen en typen), 3 (Label- en definitievoorrang). Duplicaten en Doorgeven zijn daarin opgegaan; blok 3 is gesplitst in 3a, 3b en 3c.
- **Script** (`tools/gemma_ggm.py`): de Variant werkt (`vertegenwoordigd`, `doorgegeven`: 90 relaties), ook voor een IMBOR-subtype; een besluit kan meer relaties hebben (`besluit.relaties` met `keuze`, `naar`, `label`), en `check --export` accepteert een besluit bij een vervanging. Nog niet volgens het herziene besluit 1: Overerving, Opgaan via een keten, het type van de relatie, geen beperking per paar (het script slaat een paar dat al verbonden is nog over) en self loops bij een Variant.
- **Register** `relatienamen.yaml`: de keuzes en voorleggen zijn nog volgens de oude regels; blok 3b doet ze opnieuw. De relatie in een vervanging kan aan de andere kant een Variant hebben; de export in blok 4 zet beide uiteinden om.
- **Teksten**: 247 BO's hebben een GEMMA-tekst; 4 namen (waaronder de tikfouten Nertwerkcomponent en Perkeerzone) en 33 definities wijken af van het GGM.

## Stand na blok 3a (2026-12-19)

- **Markering volgens besluit 2 (herzien)**: 1389 gefilterd (typering valt er niet meer onder; Archiefkopie is een eigen filtertype), 9 BO door een wiki-match, 11 besluiten van de redacteur, 951 oordelen van de AI (302 BO, 649 geen BO). Niets open. Samen 317 BO's.
- **Register**: het veld `regel` is vervallen; `type` (filtertypen en de typen van besluit 2) en `variant_van` (verplicht bij een Variant, schema en `check` controleren dat het bij een BO uitkomt) zijn nieuw. De grondwaarden `bevestigd` en `bedrijfsarchitectuur` bestaan niet meer.
- **Validatie**: de 388 vroeger overgenomen objecten zijn licht getoetst (alle 203 BO's houden stand; de 185 geen-BO's hebben een type). De 48 typeringen zijn Indeling, op vier metamodelbegrippen in ICT na (Hulpmiddel). Van de 54 oude BO's die in blok 2 afvielen, falen er 44 duidelijk op een criterium; 10 zijn voorgelegd.
- **Besluiten van de redacteur (2026-12-19)**: geen BO: Artikel (Referentie), Mailing (Gebeurtenis), Zaal (Hulpmiddel), Onbestemd Adres (Eigenschap), Uitkering in Sociaal Domein Generiek (Variant van Inkomstencomponent), Doelstelling in Sociale Teams (Deel). BO: Kaart, HALT-verwijzing, Leefsituatie, WSNP-verklaring. Stadspas bleef BO.
- **Relaties** (met de nieuwe markering, blok 3b): 455 overgenomen, 101 doorgegeven via een Variant, 34 vervangers te kiezen, 104 meldingen.
- **Voor blok 3c**: Indiener (VTH en Griffie) en Declaratie (Jeugd/Wmo en HR) zijn verschillende begrippen met dezelfde GGM-definitie; beide BO, namen via `bo_naam`.

## Stand na blok 3b (2026-12-19)

- **Script**: `afleiden` volgt besluit 1 (herzien). Variant geeft ook generalisaties en self loops door; Overerving zet de relaties van een supertype op de dichtstbijzijnde BO-subtypen; Opgaan volgt een keten; er is geen beperking per paar meer, alleen echt dubbele relaties vallen weg. Het register heeft per data-object een item (`dataobjecten`) in plaats van per vervanging; schema, `check` en tests zijn aangepast.
- **Overerving door een oordeel overschreven**: een supertype is Overerving, tenzij de AI of de redacteur een ander type geeft (besluit 2: een Verzamelbegrip is Overerving of Gedeeld). Gedeeld zijn de abstracte IMBOR-bovenlaag (Virtuele ruimte, FysiekObject, ReëelObject, Geo-object) en RuimtelijkGebied: hun algemene ruimtelijke relaties zouden alle hoofdgroepen met elkaar verbinden. RGBZ Object (het zaakobject) is op besluit van de redacteur (2026-12-19) een Schakel: Zaak en VTH-Melding betreffen elk objecttype uit de relaties *is*.
- **Oordelen van de AI** in drie rondes, tot er niets meer open stond: 63 Opgaan (onder andere regels, fasen van het schuldhulptraject en de archeologische keten Put › Vlak › Spoor › Vulling naar Project), 16 Schakel, 73 Gedeeld en 17 labels. Het script gaf 10 Overerving en 209 Uiteinde.
- **Relaties**: 454 rechtstreeks, 141 via een Variant, 60 via Overerving (vooral Melding betreft en IMGeo-object verwijst naar de IMBOR-hoofdgroepen, via Beheerobject), 57 via Opgaan en 50 via Schakel (32 via het zaakobject). `check --export` meldt niets meer open.

## Stand na blok 3c (2026-12-19)

- **Register**: per BO `tekst_uit` (wiki, gemma, ai, ggm), met `bo_naam` en `bo_definitie` als ze afwijken van het GGM, `tekst_reden`, `tekst_voorleggen` en `tekst_besluit`. Het script zet de tekst van een goedgekeurd wiki-element; schema, `check --export` (elk BO beoordeeld, niets voorgelegd zonder besluit), de sectie *Naam en definitie* op de pagina en de tests zijn aangepast.
- **Teksten** van de 313 BO's: 11 uit een wiki-element, 144 verbeterd door de AI, 158 de GGM-tekst, 0 de GEMMA-tekst. De verbeteringen: modelleursnamen en hoofdletters in namen, homoniemen (onder andere Vastgoedinspectie, Museumprogramma, Museumincident, Zorgdeclaratie en Onkostendeclaratie, Indiener raadsstuk, Aanbestedingsinschrijving en Onderwijsinschrijving, Dienst Participatiewet en ICT-dienst, Inkomensregeling), Markdown-opmaak uit GGM 3.0.0, tikfouten, en definities die een technische verwijzing, modelleursnotitie of woordenboekbetekenis waren.
- **Besluiten van de redacteur (2026-12-19)**: een GEMMA-tekst gelijk aan een eerdere GGM-tekst telt als GGM-tekst (besluit 3), dus geen GEMMA-terugmeldingen. Aanvraag, Beschikking en Besluit in Diensten zijn een Variant van het wiki-element met dezelfde naam; het BO blijft in één beleidsdomein en het data-object in Diensten. Bij 11 inhoudelijk foute GGM-definities is het voorstel van de AI overgenomen, met GGM-releaseterugmeldingen 2 tot en met 12.
- **Duplicaten (besluit 2026-12-19)**: Aanvraag in ICT is een Variant van Aanvraag (Archief). Offerte draagt het BO in RGBZPlus; Offerte in Inkoop en Vastgoed zijn er een Variant van. De volgorde voor duplicaten laat de BAG-objecten in BAG en Leverancier in Inkoop. GGM-releaseterugmeldingen 13 en 14: Aanvraag en Beschikking zouden één entiteit in RGBZPlus moeten hebben.
- **Relaties** na de Varianten en de verplaatsing van Offerte: 447 rechtstreeks, 148 via een Variant, 60 via Overerving, 57 via Opgaan en 50 via Schakel. `check --export` is schoon.

## Stand na blok 4 (2026-12-19)

- **Gedeelde skill** (`~/ai/skills/archimate/archimate-export`, conventie versie 2): `adoptId` op een nieuwe map, een nieuw element of een nieuwe relatie (het object krijgt dat id en is voortaan van de export: oorsprong `new`, weg als het verouderd is, geen `previous name`), `plainProperties` (alleen bij een `adoptId`: eigenschappen zonder voorvoegsel, zoals `Object ID`; de import vervangt alle eigenschappen van een object, dus wat niet wordt geschreven verdwijnt), en `folder` op een nieuwe relatie (een map onder *Relations*). De generator weigert een element of relatie in een map onder de verkeerde bovenste map. SPEC.md (K15, E12), SKILL.md, de voorbeeldinvoer, 35 unittests en de roundtrip in Archi zijn bijgewerkt; de sync is onveranderd (alleen de versie in de kop).
- **Adapter** `tools/gemma_ggm_export.py` met 17 tests: id's, `Object ID` en de eigen tekst van GEMMA uit het doelmodel; naam en definitie uit `markering.yaml`; mappen met het id van het doelmodel; groepen volgens `groepen.yaml`; diagramgroepen; de BO-relaties van `Afleiding`; één run geeft beide bestanden dezelfde willekeurige id's; een tweede export tegen het bijgewerkte model vindt alles terug. Gebruik: `uv run python tools/gemma_ggm_export.py --target <GEMMA-GGM.archimate> [--target-gemma <GEMMA.archimate>] [--concept]`.
- **Referentieregel** in `tools/archimate_export.py` (met test): een wiki-element waarvan de GEMMA-match een BO met `wiki-gemma-ggm origin` is, gaat alleen mee als verwijzing; het rapport noemt ze.
- **Skill** `gemma-archimate-model-ggm-release` (stap 7, woordbudget gehaald zonder verhoging), de skill `gemma-archimate-model-archimate-export` (één zin) en ARCHITECTURE.md §6.5 (subsectie *Het GEMMA-GGM-model*).
- **Proefexport** tegen een `.archimate` die Archi van de AMEFF maakte (`--xmlexchange.import … --saveModel`) en tegen GEMMA (`2026-vng-gemma-2026-10-02.archimate`): 313 BO's, 2360 data-objecten, 230 groepen (waarvan 168 diagramgroepen) en 9061 relaties in het GEMMA-GGM-bestand; 313 BO's, 208 groepen en 2145 relaties in het GEMMA-bestand. Beide importeren in Archi zonder dubbele mappen; de sync meldt niets te doen; een tweede export tegen het bijgewerkte model geeft dezelfde id's. Het rapport noemt wat de eerste import niet overneemt: 251 BO's, 146 data-objecten, 17 groepen en 95 views, en 61 nieuwe BO's.
- **Wat nog moet voor de definitieve export**: een actuele `.archimate` van het GEMMA-GGM-model (en van GEMMA) van de redacteur, want de AMEFF heeft geen map-id's: met de proefkopie zouden de mappen dubbel ontstaan. `export/` bevat daarom nog geen bestanden van dit blok.

Aannames in de adapter (benoemd, te corrigeren):

- Het UML-type gaat naar het ArchiMate-type (besluit redacteur 2026-12-19): Generalization wordt een specialisatie, Aggregation composite een compositie en shared een aggregatie, met het geheel (`geheel`) als bron. Een aggregatie zonder geheel (15), Usage (17) en Abstraction (1) worden een associatie: het GGM geeft geen richting, of ArchiMate kent tussen twee passieve elementen geen tegenhanger. `GGM-uml-type` houdt het GGM-type. De regel van `tools/relaties.py` (alleen bij een deel-geheelnaam) blijft voor de elementpagina's.
- `Object ID` en de eigen tekst van GEMMA (`Toelichting`, `Synoniemen`, `Bron`) gaan van elk object in het doelmodel mee, ook van data-objecten, groepen en relaties; `GGM-toelichting`, `GGM-synoniemen` en `GGM-bron` komen uit de tags van het GGM (`Herkomst` of `Herkomst definitie`).
- `GGM-herkomst` is de naam van het package van de entiteit (zoals *Model IMBOR*); `wiki-gemma-ggm pagina` is het pad van de elementpagina bij een BO met een wiki-match; `Alternate name` is *naam (beleidsdomein)* bij een gedeelde naam binnen hetzelfde type, `GGM-specialisaties` de namen van de klassen die onder een BO hangen en geen BO zijn.
- Diagramgroepen: alle diagrammen behalve die in een package *Diagrammen intern gebruik*, *Tekenwijze* of *GML3*, de catalogi, diagrammen met een naam in hoofdletters (de 65 detaildiagrammen), diagrammen zonder object uit het model en zonder beleidsdomein. Naar GEMMA gaan alleen de diagramgroepen die een BO tonen.
- Een groep zonder BO (ook zonder BO in een diagram of een onderliggend domein) staat in de map *Beleidsdomeinen leeg*; de groep *Beleidsdomeinen* boven de Iv3-groepen blijft bestaan, met haar id en beschrijving.
- Een BO dat zelf een oud BO is, houdt zijn eigen id; `neemt_over_van` geldt pas daarna.
