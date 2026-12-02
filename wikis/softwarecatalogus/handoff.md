# Handoff

Overdracht naar de volgende Sessie (2026-12-02, blok 4: Gebruik af, met beslisronde; volgende functiegebied Referentiearchitectuur). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van een bronduiding en een specificatie staan in [AGENTS.md](AGENTS.md); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md).
- Blok 3 is af: elk issue met een PvE-nummer in de gekozen functionaliteitgroepen heeft een bronduiding in [bronduidingen/issues/](bronduidingen/issues/); de documenten en modellen hebben er een in [bronduidingen/](bronduidingen/). Overgeslagen (besluiten van de redacteur, 2026-12-01): IBD wensen (PvE 49–61), Management informatie (62) en de overige niet-functionele eisen (87–103 zonder 93).
- Blok 4, Organisatie (PvE 63–71): [specificaties/organisatie.md](specificaties/organisatie.md), met beslisronde (commit 66d1112c).
- Blok 4, Aanbod (PvE 1–21): [specificaties/aanbod.md](specificaties/aanbod.md), met swimlane, begrippen (sectie Aanbod) en een sectie in [achtergrond/issues.md](achtergrond/issues.md) (commit 15a625d8). De beslisronde is af (2026-12-02): besluiten staan als criteria op de pagina; nieuwe todo's in [todo.md](todo.md): *Archi-model tegen PvE en besluiten (Aanbod)*, de autorisatiematrix (bij het document Gebruikers en autorisatie), *Vragen aan de product owner (Aanbod)* en *Doorgeschoven uit Aanbod*. Status: baseline 18 (beoordelingen, vraag aan de product owner); de rest voorgesteld.
- Besluiten met gevolgen buiten Aanbod: meerdere sectoren zijn in scope, de GEMMA eerst; de cloudprovider is in scope (PvE 14, ook bij een gebruik, PvE 15); het accepteren van een voorgesteld gebruik (PvE 8) is uitgewerkt bij PvE 38 (Gebruik); export en import in Excel, CSV als extra exportformaat.
- Blok 4, Gebruik (PvE 31–46): [specificaties/gebruik.md](specificaties/gebruik.md), met swimlane, begrippen (sectie Gebruik) en een sectie in [achtergrond/issues.md](achtergrond/issues.md) (commit b9533af8). De beslisronde is af (2026-12-02): besluiten staan als criteria op de pagina; nieuwe todo's in [todo.md](todo.md): *Archi-model tegen PvE en besluiten (Gebruik)*, de matrix en de detailinformatie (bij het document Gebruikers en autorisatie), *Vragen aan de product owner (Gebruik)* en *Doorgeschoven uit Gebruik*. Status: baseline 43, 44 en 46; de rest voorgesteld. GT inkoop wensen (PvE 47–48) zijn overgeslagen (plan).
- Besluiten met gevolgen buiten Gebruik: de VNG-raadpleger raadpleegt al het gebruik, met de contractinformatie, en de gebruik-raadpleger filtert het eigen pakketoverzicht (het PvE gaat voor de matrix); gemeenten en samenwerkingen zien alles van elkaars gebruik, behalve de interne notitie, de IBP-risicoanalyse en interne bijlagen; koppelingen gaan zoals pakketten (een afnemer registreert namens een aanbieder, of is zelf eigenaar); een koppeling zonder standaardversie is maatwerk; vergelijkbaar is een gemeente met veel dezelfde modules.
- `tools/signalen.py` schrijft naar `.work/softwarecatalogus/2026-11-26/` (niet in Git; opnieuw draaien in een nieuwe werkplek).

## Ter beoordeling door de redacteur

Afgehandeld, met de plek van het besluit: 1–5 (proef, AGENTS.md en [Organisatie](specificaties/organisatie.md)), 34 (AGENTS.md, Issues beoordelen), 6–8, 12, 29–33 en 35 ([Aanbod](specificaties/aanbod.md) en [todo.md](todo.md)), 9, 21 en 22 ([begrippen](specificaties/begrippen.md), bronduiding van het document Gebruikers en autorisatie), 10 (#20 blijft *goedgekeurd*), 11 (vraag aan de product owner, [todo.md](todo.md)), 27 en de regels *Filteren pakketoverzicht* en *Raadplegen gebruik* van 20 ([Gebruik](specificaties/gebruik.md) en [todo.md](todo.md)). De nummers blijven, omdat bronduidingen ernaar verwijzen. Nog open, voor te leggen bij het functiegebied dat ze raakt:

Uit Referentiearchitectuur:

13. **Domeinen als filter (todo).** Het document (vastgesteld) noemt domeinen als filter, het Archi-model kent geen domein, en een besluitnemer schreef in 2026 dat het filter "voorlopig kan worden weggelaten" ([#146](bronduidingen/issues/146.md) r11). Voorstel: domein uit het document halen; domeinen blijven de top van de hiërarchie van bedrijfsfuncties.
14. **Geen link in de plaat?** De leverancier meldt in 2026 een "afspraak" om vanuit een plaat niet naar GEMMA Online te linken maar een lijst eronder te tonen ([#124](bronduidingen/issues/124.md) r14); geen besluitnemer bevestigt dat, en het document en [#69](bronduidingen/issues/69.md) r12 (link op een icoon) zeggen anders. Voorstel: het document en #69 gelden.
15. **Export met een lijst van pakketten.** Het criterium van het document is in [#72](bronduidingen/issues/72.md) doorgehaald zonder bevestiging van een besluitnemer. Voorstel: het blijft, met [#114](bronduidingen/issues/114.md) r6 als uitleg (de export bevat het gefilterde pakketoverzicht).
16. **Normen en toegankelijkheid van de plaat.** Er is geen norm voor de laadtijd van een geplotte view ([#68](bronduidingen/issues/68.md) r11, [#154](bronduidingen/issues/154.md)) en geen besluit over bediening met het toetsenbord ([#123](bronduidingen/issues/123.md) r7). #154 ging op in #160 (performance van views), dat niet in de momentopname staat: ophalen als context, ja of nee?
17. **Inhoud van de export voor aanbod en gebruik.** [#72](bronduidingen/issues/72.md) werkte alleen fase 1 (pakketten) uit. Voorstel: de views over de huidige export in het Archi-model bepalen de inhoud.

Uit het document Gebruikers en autorisatie ([bronduiding](bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)) en Toegangsbeveiliging:

18. **Aanmelden bij een organisatie (PvE 82).** Een besluitnemer besloot dat aanmelden "niet nodig is" ([#61](bronduidingen/issues/61.md) r5); het document bevestigt alleen de route via de beheerder. Voorstel: PvE 82 *gewijzigd*, vervuld door de route via de beheerder; het formulier wordt een wens.
19. **Rollen.** Rol per organisatiekoppeling (document, GIV) in plaats van per account (Archi-model), en de waardenlijst: CISO en IBD-beheerder ontbreken in het document, VNG-raadpleger in het PvE en het model. Voorstel: het model volgt het document, met CISO en IBD-beheerder erbij (todo's).
20. **Autorisatiematrix tegen het PvE.** *Raadplegen aanbod* en *Tonen statistieken gebruik* zijn beslist bij Aanbod (PvE gaat voor, todo). Nog open: *Ontsluiten organisaties* (bezoeker, gebruik-raadpleger); *Filteren pakketoverzicht* en *Raadplegen gebruik* zijn beslist bij Gebruik. Voorstel: ook hier gaat het PvE voor.
23. **Wat het document openlaat**, met een voorstel per punt in de bronduiding: tweefactorauthenticatie (PvE 92), uitnodigen en activeren, het e-mailadres van een account, de laatste beheerder, de koppeling met Registratie van organisaties, de domeincontrole, contactpersonen bij intrekken, inactieve of samengevoegde organisaties, account verwijderen, logging (PvE 90), impersonatie (PvE 85) en de API van het aanbod.
24. **Opmerkingen bij een test als gewenste werking ([#65](bronduidingen/issues/65.md)).** Per opmerking beoordelen bij Toegangsbeveiliging, volgens de grens van punt 4; de gebruikersnaam (e-mailadres), de gegevens van een gebruiker, rollen naar organisatietype en contactpersoon na toevoegen worden dan *goedgekeurd*.
25. **Gegevens van een account in het Archi-model.** Het model noemt bij Account en Contactpersoon geen gegevens; #65 r6 wel. Voorstel: in het model vastleggen (todo).
26. **De matrix als vaststelling ([#64](bronduidingen/issues/64.md)).** r6 wijst de matrix aan als de plek van rollen en rechten, r3 noemde haar "een eerste versie". Nu *goedgekeurd*, met de conflicten van punt 20. Bevestigen.
28. **Impersonatie (wens 85, [#104](bronduidingen/issues/104.md)).** Voorstel: de wens blijft *bestaand*, met het voorstel uit de bronduiding van het document.

Uit Beheren content en configuratie, Commen Ground en Data-migratie:

36. **Het Word-document over de migratie.** PvE 30 verwijst naar "het Word-document Programma van Eisen Softwarecatalogus"; het staat niet in de bronnen ([#23](bronduidingen/issues/23.md)). Aanleveren? En is de dataset in `VNG-Realisatie/Softwarecatalogus-datamigratie` ([#23](bronduidingen/issues/23.md) r20) een bron?
37. **Migratieregels ([#23](bronduidingen/issues/23.md)).** Voorstellen in de bronduiding (gebruik zonder afnemer, accounts, omzettingstabellen, verouderde GEMMA-verwijzingen, migratieverslag). Beslissen welke gelden.
38. **Common Ground in scope (PvE 28, 29)?** Voorstel: de pauze is planning van toen; beide wensen blijven *bestaand* tot de redacteur over de scope beslist.
39. **Label of beoordeling (PvE 28).** Voorstel: het label in het model; blijft de wens, dan een verklaringtype *Common Ground-beoordeling*.
40. **Eén dashboard of een beginscherm per rol (PvE 26).** Voorstel: één dashboard, met per gebruikersrol een eigen tekst en eigen blokken (werkvoorraad, nieuwe pakketten, aflopende overeenkomsten). De werkvoorraden van Aanbod (signalen, voorgestelde gebruiken) zijn zulke blokken.

Uit API en Informatiemodel:

41. **Een publieke API voor het aanbod (PvE 104).** Voorstel: de matrix bijwerken naar het PvE, zoals bij Aanbod beslist voor het raadplegen; iedereen leest het openbare aanbod, ook zonder account.
42. **Could have is Wens (PvE 106, 107).** Voorstel: prioriteit Wens, met *Could have* uit het PvE zichtbaar.
43. **Autorisatie van een toepassing (PvE 105–107).** Voorstel in [#84](bronduidingen/issues/84.md), Ontbrekend.
44. **OpenAPI en REST-API Design Rules ontbreken in het GEMMA-model** ([#103](bronduidingen/issues/103.md)). Voorstel: de versie op de lijst van het Forum Standaardisatie bij de start van de bouw.
45. **Eisen 104–107 ontbreken in het Archi-model** ([#85](bronduidingen/issues/85.md)). Voorstel: opnemen (todo).
46. **Een logisch informatiemodel (PvE 93)** ([#96](bronduidingen/issues/96.md)). Voorstel: uit het Archi-model een logisch model met attributen afleiden (todo).

## Volgende klus

Blok 4, functiegebied Referentiearchitectuur: de functionaliteitgroep *Referentiearchitectuur* (PvE 72–77), in de vorm van Organisatie, Aanbod en Gebruik: pagina `specificaties/referentiearchitectuur.md`, swimlane `specificaties/platen/referentiearchitectuur-proces.bpmn` met SVG, begrippen, een sectie in `achtergrond/issues.md`, commit, en daarna de beslisronde. Het document [Acceptatiecriteria referentiearchitectuur](bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) is *vastgesteld*: waar het de inhoud bepaalt, is de status *vastgesteld*. Neem mee: de punten 13–17 hierboven, *Referentiearchitectuur: Nieuwe GEMMA-release* onder *Doorgeschoven uit Aanbod* in [todo.md](todo.md), en de raakvlakken met Gebruik (plotten en exporteren van het gefilterde pakketoverzicht, [Gebruik 31](specificaties/gebruik.md#31-het-eigen-pakketoverzicht-filteren); *gebruikt voor* bij een gebruik, [Gebruik 37](specificaties/gebruik.md#37-alle-informatie-over-de-eigen-applicaties)). Daarna Toegangsbeveiliging en de overige groepen met bronduidingen.

## Modeladvies

Denkniveau hoog: elk oordeel werkt door in de specificaties. Gebruik een sterk model op hoge redeneerinspanning. Een nieuwe Sessie is verstandig: de context van Gebruik is vol, en Referentiearchitectuur is een nieuw functiegebied met een vastgesteld document.

## Startprompt blok 4, Referentiearchitectuur

```text
Lees wikis/softwarecatalogus/handoff.md, AGENTS.md van die wiki (Bronnen wegen, Issues beoordelen, Specificaties), todo.md en het plan. Organisatie, Aanbod en Gebruik zijn af, met beslisronde (zie specificaties/aanbod.md en specificaties/gebruik.md als voorbeeld van de vorm). Voer blok 4 uit voor het functiegebied Referentiearchitectuur (PvE 72–77): PvE als baseline, daarop het vastgestelde document Acceptatiecriteria referentiearchitectuur, het Archi-model (leidend voor begrippen, objecten, gegevens en waardenlijsten) en het GEMMA-model (referentie), aangevuld met de bronduidingen van de issues; neem de open punten 13–17 van de handoff en de doorgeschoven punten voor Referentiearchitectuur uit todo.md mee. Schrijf de pagina met swimlane, begrippen en achtergrond, valideer, commit met commit-check, en houd daarna de beslisronde: deel in (besluit, vraag aan de opsteller, doorschuiven), leg de besluiten voor met context en advies, verwerk ze als criteria en commit opnieuw. Besluiten in het plan, AGENTS.md en de specificaties gelden en worden niet opnieuw gevraagd.
```
