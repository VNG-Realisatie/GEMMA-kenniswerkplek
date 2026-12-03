# Handoff

Overdracht (2026-12-03, open vragen in de specificaties doorgelopen). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van bronduidingen en specificaties staan in [AGENTS.md](AGENTS.md) en [docs/](docs/); de plannen zijn [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md) en [plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md). De besluiten per functiegebied staan als criteria in [specificaties/](specificaties/), de open punten in [todo.md](todo.md).
- Blok 4 (toets) is verwerkt: de verschillen tussen criteria, API's, AMEFF-export en model, met de besluiten, staan in het plan, sectie *Blok 4: toets*. Nieuw in het model: Bedrijfsobject met *beheerd of geraadpleegd* en *gegevensuitwisseling van*, *Standaard van referentiecomponent* met Verbindingsrol, Mutatiedatum en Object ID voor alle objecten (ook geëxporteerde relaties), Eigen gebruik en *registreert voor deelnemer* per deelnemer, Accountstatus, de overnamestatus geweigerd en één gebruik per afnemer en pakket. Data-migratie 30 voegt de gebruiken van één afnemer en pakket samen. Criterium 93 noemt wat buiten het model valt.
- Nog open in het model: de herkomst van de bedrijfsobjecten, het telefoonnummer van een organisatie, de beginwaarden van Prijsmodel en de bevestiging van BIV-niveau (vragen aan de product owner in [todo.md](todo.md)). Programma is geen entiteit: de catalogus registreert geen programma's; programma's gebruiken de catalogus, en hun wensen worden specificaties (besluit van de redacteur, 2026-12-03). Het Archi-model is bij in de [tweede stand van 2026-12-03](bronduidingen/modellen/softwarecatalogus-archi-2026-12-03b.md): de todo *Archi-model aanpassen* heeft geen open punten, en Accountkoppeling is daar de relatie *behoort tot* van Account naar Organisatie, in het informatiemodel een relatie met Gebruikersrol en Laatste activiteit (besluit van de redacteur, 2026-12-03).
- Ongewijzigd open: de overige vragen aan de product owner in [todo.md](todo.md). De steekproef uit het eerste plan is afgesloten, en een grote view is de *Poster basisbeveiligingsniveau van referentiecomponenten* (2026-12-03).

- De [omzettingstabellen](specificaties/data-migratie-omzetting.md) voor Data-migratie zijn beslist: volgt een keuze van de SQL-scripts het model en de eisen, dan geldt zij; anders besliste de redacteur. Open: V4 (notificaties, vraag aan de product owner). De bijlage geldt, de scripts zijn alleen een vindplaats; een account dat 3 jaar vóór de definitieve migratie niet inlogde, gaat niet mee, net als *gemma product reference component* (besluiten van de redacteur, 2026-12-03).
- Het model is aangepast aan de omzetting: Samenwerkingtype en Protocol nemen de huidige waarden op, en *geschikt voor* van een nog niet overgenomen extern pakket is de opgave van de afnemer (V2, V13, V20).

- De open vragen in de specificaties zijn doorgelopen (2026-12-03): besloten zijn het vergelijken van diensten (Aanbod 21; een dienst is er voor een of meer pakketten en koppelingen), het filter op technologiecomponent (74), de doorverwijzing alleen voor de GEMMA (76), leesbare pakketnamen bij veel pakketten met suggesties voor de leverancier (77) en de rollen bij de migratie (30, via de omzettingstabellen). De autorisatie van externe toepassingen (105–107) is een vraag aan de product owner geworden. Wat nog open staat in de specificaties, zijn vragen aan de product owner, alle in de [todo](todo.md).

## Volgende klus

1. De overgeslagen niet-functionele eisen (PvE 87–103, zonder 93) uitwerken tot specificaties: eerst de bronduidingen van hun 15 issues, dan de specificaties, met de todo *Gebeurtenissen vastleggen*. De product owner is nu niet beschikbaar; nieuwe vragen aan hem komen in de [todo](todo.md).
2. Daarna de overige overgeslagen groepen, als wensen: IBD-wensen (49–61, met de doorgeschoven todo's), Management informatie (62), Common Ground-wensen (28–29; programma's zijn geen entiteit) en GT inkoop-wensen (47–48).
3. Zodra de product owner beschikbaar is: de vragen in de [todo](todo.md) voorleggen, de antwoorden verwerken (beslisronde, docs/specificaties.md) en daarna de stand vaststellen bij de gunning, met een wijzigingslijst ([API en informatiemodel 93](specificaties/api-en-informatiemodel.md#93-gebaseerd-op-het-informatiemodel)).
4. Klein, in Archi: bekijken of de view *Informatiemodel Softwarecatalogus gemeenten (copy)* weg kan.

## Modeladvies

Uitwerken van de eisen is hoog (bronnen en issues per eis afwegen): Opus 5.5, of Sonnet 5.5 met hoge redeneerinspanning. Nieuwe Sessie. De redacteur wil besluiten één voor één voorgelegd krijgen, kort, met context en advies. Startprompt: "Wiki softwarecatalogus: lees wikis/softwarecatalogus/AGENTS.md en handoff.md; werk de overgeslagen niet-functionele eisen (PvE 87–103, zonder 93) uit tot specificaties: eerst de bronduidingen van hun 15 issues, dan de specificaties, en neem de todo *Gebeurtenissen vastleggen* mee. Leg mij besluiten één voor één voor, kort, met context en advies."
