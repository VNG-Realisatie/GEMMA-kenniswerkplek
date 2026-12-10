# Plan: conceptueel informatiemodel gemeenten

Opgevolgd door [GIV-Gemeenten als zuiver conceptueel model](2026-12-10-giv-gemeenten-conceptueel.md) (2026-12-10).

## Context

VNG levert bij de gunning het conceptueel informatiemodel gemeenten, een conceptueel informatiemodel zoals het GIV (CIM SWC): hoe gemeenten het GIV gebruiken, in entiteiten, relaties, attributen en waardenlijsten. De leverancier zet het om naar het GIV, breidt het GIV uit voor de sector gemeenten en maakt het logische en technische model ([API en informatiemodel 93](../../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel)). Nu staan de entiteiten en relaties in het Archi-model, en de definities, een deel van de attributen en de waardenlijsten op [Informatiemodel](../../specificaties/informatiemodel%20en%20begrippen/informatiemodel.md), dat zegt niet volledig te zijn. Doel: een volledig, consistent model dat de leverancier zonder de bronnen begrijpt.

## Besluiten van de redacteur

- VNG levert het conceptueel informatiemodel gemeenten; de leverancier maakt de omzetting naar het GIV en het logische en technische model (2026-12-03).
- Geen metamodel zoals MIM: te gedetailleerd. Inhoud beperkt tot entiteiten, relaties, attributen en waardenlijsten (2026-12-03).
- Het Archi-model blijft leidend voor entiteiten en relaties; de attributen en waardenlijsten staan in YAML erbovenop (2026-12-03).
- Grens tussen informatiemodel en eisen: zie [Specificaties, Informatiemodel](../regels/specificaties.md#informatiemodel) (2026-12-03).
- Bronnen voor de attributen: de documentatie van het Archi-model, `informatiemodel.md`, het GIV, de specificaties en Bijlage 1.1; het GIV, de specificaties en Bijlage 1.1 voor zover beschikbaar (2026-12-03).
- Wat de leverancier krijgt: per entiteit de definitie en een attributentabel, een diagram, de waardenlijsten met beginwaarden en beheerder, de afwijkingen van het GIV met reden, de omzetting vanuit de huidige catalogus en de YAML, voor zover beschikbaar (2026-12-03).

## Opzet

```text
wikis/softwarecatalogus/
├── informatiemodel/<informatiedomein>.yaml   bron: per entiteit de attributen, per waardenlijst de waarden
├── tools/informatiemodel.py                  skelet uit het Archi-model, renderen, dekking
└── specificaties/informatiemodel.md          gegenereerd uit de YAML; niet met de hand bewerken
```

Voorstel voor de velden (in blok 1 voor te leggen):

- Entiteit: naam, Archi-id, definitie, bron, andere termen (met de GIV-term als hint voor de leverancier), specialisatie van.
- Attribuut: naam, definitie, functioneel type (tekst, getal, bedrag, datum, ja/nee, URL, e-mailadres, telefoonnummer, document, waardenlijst, open), kardinaliteit (code), waardenlijst, groep, regel (met zo nodig een link naar een eis), afgeleid (waaruit), bron.
- Relatie: naam en Archi-id; van, naar en hoeveel komen uit het Archi-model, de YAML voegt alleen hoeveel en een definitie toe waar het model ze mist.
- Waardenlijst: naam, beheer (functioneel beheerder of GEMMA), af of niet af, waarden met definitie.

## Werkwijze: blokken

| Blok | Wat | Denkniveau | Redacteur |
|---|---|---|---|
| 1 | YAML-formaat; `tools/informatiemodel.py` met tests: skelet uit de omzetting (json) van het Archi-model, renderen naar `informatiemodel.md`, dekking in twee richtingen (elk data-object van de informatiemodelviews een entiteit of waardenlijst, en omgekeerd); de huidige inhoud van `informatiemodel.md` zonder verlies overzetten | middel | keurt het formaat en de gerenderde pagina |
| 2 | Attributen aanvullen uit de vijf bronnen, met de bron per attribuut; wat geen bron uitwerkt, is *open* | middel | — |
| 3 | Beslisronde: de vier gegevens die nu "gegeven of gedrag" heten (Laatste inlog, Logging van rechten, Bronsysteem, Onvolledig); zichtbaarheidsregels in de huidige definities (IBP-risicoanalyse, Interne notitie, Overeenkomst) naar [Toegangsbeveiliging](../../specificaties/eisen/toegangsbeveiliging.md) volgens de grensregel; verplichtheid en hoeveel waar geen bron iets zegt; de waardenlijsten die niet af zijn; de attributen met *Open: overnemen?* (alleen GIV); de kardinaliteiten met `?` en *open*; wie de statuslijsten beheert (Registratiestatus, Overnamestatus, Bevestigingsstatus hebben een vaste werking, terwijl de functioneel beheerder elke lijst buiten de GEMMA beheert) | hoog | beslist; vragen voor de product owner in `todo.md` |
| 4 | Toets: elk gegeven in een acceptatiecriterium, in de API's 104–107 en in de AMEFF-export heeft een tegenhanger met dezelfde naam; het model is klaar om vast te stellen | hoog | eindreview |

Daarna: de stand vaststellen bij de gunning ([API en informatiemodel 93](../../specificaties/informatiemodel%20en%20begrippen/api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel)) en de bijlage met omzettingstabellen voor Data-migratie ([todo](../../todo.md)). Na elk blok wordt `handoff.md` bijgewerkt.

## Blok 3: beslisronde (2026-12-03)

Besluiten van de redacteur (2026-12-03), verwerkt in `informatiemodel/*.yaml`, de specificaties en `todo.md`:

- Gegeven of gedrag: Laatste inlog, Laatste activiteit, Bronsysteem en Onvolledig zijn afgeleide gegevens; Logging van rechten is gedrag en staat alleen in [Toegangsbeveiliging 78](../../specificaties/eisen/toegangsbeveiliging.md#78-collegas-toegang-geven).
- Zichtbaarheid per rol of organisatietype staat in de eisen; het model verwijst ernaar (IBP-risicoanalyse, Interne notitie, Overeenkomst, Account, Gebruikersrol, Organisatietype, Koepelorganisatie, Geregistreerd door).
- Attributen die alleen het GIV kent, neemt het model over als een eis of de werking ze nodig heeft, anders niet, als bewuste afwijking (bij *Andere termen*). Overgenomen: Naam van Dienst en van Overeenkomst, Omschrijving en Externe URL van Standaard. Privacygevoelig, Bedrijfskritisch en BBN-score komen bij de IBD-wensen.
- De kardinaliteiten zijn beslist, behalve het telefoonnummer van een organisatie (vraag aan de product owner).
- Waardenlijsten: het model geeft de beginlijst, zonder *overig* toe te voegen; Prijsmodel en BIV-niveau zijn vragen aan de product owner.
- Elke waardenlijst heeft een beheer: vast, functioneel beheerder of GEMMA (veld `beheer`).
- Contactpersoon heeft geen eigen gegevens; Einddatum ondersteuning is een eigen attribuut; Programma is geen entiteit: de catalogus registreert geen programma's; programma's gebruiken de catalogus, en hun wensen worden specificaties (besluit van de redacteur, 2026-12-03).

**Softwareversie.** Bewuste afwijking van het GIV: in het GIV staat de voorzieningversie centraal en is een gebruik van precies één versie; in het model staat software centraal, heeft software in het aanbod minstens één versie (de actuele versie als zij geen eigen versies heeft), en heeft een gebruik nul of meer versies. Attributen: Versienaam (GIV; versienummer vervalt), één Omschrijving (GIV versieomschrijving en releasenotes), een datum per aanbodstatus (GIV productiedatum en einddatum ondersteuning daarin); de datum van de huidige status vervalt bij Softwareversie. Gebaseerd op wat de huidige catalogus levert (export in `VNG-Realisatie/Softwarecatalogus-datamigratie`, `sql/aanbod/moduleversie.sql`, telling 2026-12-03):

- 11.282 versies bij 6.083 pakketten; 4.874 pakketten hebben één versie. Versieaanduidingen zijn vaak geen nummer: *onbekend* 3.535 (uit externe pakketten), *cloud* 443.
- Een beschrijving per versie bij 1.955 versies (het GIV kent versieomschrijving en releasenotes; de mapping van de vorige realisatie zette haar in releasenotes).
- Een datum per status: in ontwikkeling 3.143, in test 3.079, in gebruik (start distributie; GIV: productiedatum) 3.600, einde ondersteuning 0; 3.061 versies hebben alle drie. Het model kent één datum, die van de huidige aanbodstatus.
- Versienaam (GIV) heeft geen tegenhanger.
- Gebruik: 33.750 gebruiken met een versie, 27.762 zonder; bij 7.273 van 25.030 combinaties van afnemer en pakket gebruikt de afnemer meer versies.

## Blok 4: toets (2026-12-03)

Getoetst: de acceptatiecriteria en de rijen *Informatiemodel* van alle specificaties, de API's 104–107 en de AMEFF-export (Referentiearchitectuur 72 en de map *5. AMEFF export* van het Archi-model) tegen `informatiemodel/*.yaml`. `tools/informatiemodel.py dekking` meldt 0 fouten. De toets vond de verschillen hieronder, elk met een voorstel; de redacteur nam ze alle aan (besluit van de redacteur, 2026-12-03), en ze zijn verwerkt in `informatiemodel/*.yaml`, de specificaties en de [todo](../../todo.md). Open blijft alleen de herkomst van de bedrijfsobjecten (todo, *Vragen aan de product owner (Informatiemodel)*); daarna is het model klaar voor de eindreview van de redacteur. Eindreview: akkoord, met de nieuwe opmaak van de pagina (per entiteit een kop met een alfabetische attribuuttabel, per informatiedomein aparte tabellen voor relaties en waardenlijsten) (besluit van de redacteur, 2026-12-03).

**A. Verouderde uitzonderingen.** Rijen *Informatiemodel* noemen als ontbrekend wat sinds blok 2 en 3 in het model staat: Aanbod 2 (logo), 6, 9, 10 (overnamestatus), 8 (bevestigingsstatus), 16 (omschrijving, prijsmodel, diensttypen); Gebruik 36 (looptijd, prijs, verlengingsopties), 37 (interne notitie, gedeeld), 38 (bevestigingsstatus), 41 (toelichting); Organisatie 64 (registratiestatus), 71 (beschrijving, links); Toegangsbeveiliging 78 (gegevens van een account, laatste inlog); Referentiearchitectuur 73 (release, Object ID), 76 (Object ID); API en informatiemodel 107 (bronsysteem, onvolledig); Data-migratie 30 (Verklaring, Rol, CBS-nummer, addendum). Ook in criteria: Organisatie 63 (verplichtheid van de overige gegevens niet vastgesteld), Toegangsbeveiliging 78 (gegevens bij Account en Contactpersoon), Data-migratie 30 (CBS-nummer in het Archi-model; documenttype voor het addendum). *Besluit:* de uitzondering schrappen; alleen Aanbod 14 (waarden van hostinglocatie en jurisdictie in het Archi-model) blijft.

**B. Het Archi-model als bron van gegevens en waardenlijsten.** Sinds 2026-12-03 is het Archi-model leidend voor entiteiten en relaties en staan attributen en waardenlijsten in het informatiemodel; API en informatiemodel 93 (met een verwijzing naar een niet-bestaande sectie *Bronnen wegen*), Beheren content en configuratie 23 (de functioneel beheerder beheert "elke waardenlijst die niet uit de GEMMA komt", in strijd met het beheer *vast*), 25 en 27 zeggen nog anders. *Besluit:* tekst volgens het besluit; bij 23 beheert de functioneel beheerder de lijsten met beheer *functioneel beheerder*.

**C. Gegevens zonder tegenhanger in het model.**

1. Bedrijfsobject (Aanbod 21, Gebruik 40 en 45, Referentiearchitectuur 74, AMEFF-export): de specialisatie staat alleen in de definitie van Referentieconcept; de relaties *gegevensuitwisseling van* (koppeling) en *beheerd of geraadpleegd* (software) ontbreken. *Besluit:* specialisatie Bedrijfsobject en beide relaties opnemen, zoals het Archi-model; de herkomst van de lijst (GEMMA-release of GGM) is een vraag in de todo.
2. Verplicht of aanbevolen (Aanbod 1, 4): in de GEMMA de eigenschap `Verbindingsrol` van de relatie tussen referentiecomponent en standaard. *Besluit:* relatie *Standaard van referentiecomponent* met attribuut Verbindingsrol (waardenlijst verplicht, aanbevolen; beheer GEMMA).
3. Mutatiedatum (Aanbod 20: datum van de laatste bewerking van een applicatie of dienst; 106): staat alleen bij Gebruik en Koppeling. *Besluit:* naar *Alle objecten*.
4. Object ID van een relatie (Referentiearchitectuur 72: elke relatie *wordt gebruikt voor* een eigen Object ID, voor roundtrippen). *Besluit:* de definitie van Object ID noemt ook de relaties die de export schrijft.
5. Registreren voor deelnemers (Gebruik 39, 34): welke deelnemers, of de samenwerking het pakket zelf gebruikt, en een beëindigde deelname. *Besluit:* *registreert voor deelnemer* is een relatie van het gebruik met elke gekozen deelnemer (0..\*), en een gebruik met deelnemers heeft het attribuut *Eigen gebruik* (ja/nee); beëindigen is de relatie verwijderen (eis 39).
6. Status van een account (Toegangsbeveiliging 78: uitnodiging met activatielink, blokkeren). *Besluit:* waardenlijst Accountstatus (vast): uitgenodigd, actief, geblokkeerd.
7. Weigeren van een niet overgenomen pakket (Aanbod 6, 9). *Besluit:* waarde *geweigerd* in Overnamestatus; de reden reist mee in het signaal (eis).
8. Eén gebruik per afnemer en pakket (Gebruik 35) is een regel over de gegevens. *Besluit:* als regel bij Gebruik.

**D. Tegenspraak.** Data-migratie 30 maakt "één gebruik per gebruikte versie"; het model (een gebruik heeft nul of meer versies) en Gebruik 35 (één gebruik per pakket) niet. Bij 7.273 combinaties van afnemer en pakket met meer versies heeft elke versie nu een eigen gebruiksstatus en datum. *Besluit:* één gebruik per afnemer en pakket met alle gebruikte versies en de vereniging van *gebruikt voor*; de gebruiksstatus is de meest actieve (in productie, uit te faseren, gepland, uitgefaseerd), met de datum daarvan; de afwijkingen staan in het migratieverslag.

**E. Namen.** *Besluit:* in de criteria de naam van het model: hostingopties van een pakket → cloud dienstverleningsmodellen (Aanbod 7, 21; *Hostingoptie* is de relatie van een gebruik); licentietypes → licenties (Aanbod 21); id, organisatie-ID → Object ID (Aanbod 12a, 13; Data-migratie 30; citaten blijven); concept → registratie (Toegangsbeveiliging 80); de laatste keer werken met de eigen organisatie → Laatste activiteit (Toegangsbeveiliging 78); buitengemeentelijke component → buitengemeentelijke voorziening (Referentiearchitectuur 72); `ondersteuningIndicatie`, `isAanspreekpunt`, Contactgegevens organisatie → Ondersteuningsindicatie, Aanspreekpunt, Contactgegevens (rijen *Informatiemodel*); *Account behoort tot Organisatie* → Accountkoppeling (Toegangsbeveiliging 81).

**F. AMEFF-export.** De views van de gekozen variant gebruiken *is geschikt voor*, *wordt gebruikt voor*, *wordt afgenomen als*, *aangeboden als*, *is afnemer van*, applicatieversie, buitengemeentelijke component, samenwerkingsverband en leden. *Besluit:* de werkwoordsvormen zijn de namen in de export en staan onder *Andere termen* (AMEFF-export) bij Geschikt voor, Gebruikt voor, Hostingoptie en Gebruik (*is afnemer van*, afgeleid); in de todo *Archi-model aanpassen*: *aangeboden als* → *wordt geleverd als* (zoals de informatiemodelview), buitengemeentelijke component → buitengemeentelijke voorziening, samenwerkingsverband → samenwerking, leden → *is onderdeel van*; later besloten: bij een community blijven *is lid van* en leden, en het model heet de relatie *Is deelnemer van, is lid van* (besluit van de redacteur, 2026-12-03).

**G. Buiten het model.** Geen tegenhanger nodig: het ingelezen ArchiMate-model zelf (views met `Publiceren`, `Titel view SWC` en toelichting, model-ID, `Type model`), content en configuratie (Beheren content en configuratie 22–27), logging en gebeurtenissen (Toegangsbeveiliging 78, 80, 85; de statistieken van Aanbod 20), authenticatie, identificatie en historie (de verwijzing van een samengevoegd pakket, Aanbod 9) en de vaste eigenschappen van het exportbestand (`Bron=Softwarecatalogus`, bestandsnaam). *Besluit:* het criterium van 93 ("elk object, elk gegeven en elke waardenlijst van de API's, de datalaag en de formulieren") noemt deze grens.

Al open en niet nieuw: Review (Aanbod 18, Gebruik 46), Kwetsbaarheid, het telefoonnummer van een organisatie, Prijsmodel, BIV-niveau en de autorisatie van een toepassing.

## Verificatie

- `tools/informatiemodel.py` meldt geen verschil tussen het Archi-model en de YAML; de tests zijn groen.
- `llmwiki lint` en `validate --schema page` op `specificaties/informatiemodel.md` zijn foutloos.
- Na blok 1 is de gerenderde pagina inhoudelijk gelijk aan de huidige: elk begrip, elke bron en elke andere term staat er nog.
