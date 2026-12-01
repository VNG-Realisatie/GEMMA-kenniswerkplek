# Handoff

Overdracht naar de volgende Sessie (2026-12-01, na blok 3 partij Referentiearchitectuur en het document Gebruikers en autorisatie). Wordt bij elke overdracht overschreven.

## Stand van zaken

- Doel, bronstatussen, rangorde en de vorm van een bronduiding en een specificatie staan in [AGENTS.md](AGENTS.md); het plan is [plannen/2026-11-25-requirements-softwarecatalogus.md](plannen/2026-11-25-requirements-softwarecatalogus.md).
- Blok 3: partijen Organisatie (commit 80302f2b), Aanbod (PvE 1–10, commit bccf55ab), Gebruik (PvE 31–42, commit 31bce859) en Referentiearchitectuur (PvE 72–77: #68–#72, #106 en 21 sub-issues) zijn af.
- Referentiearchitectuur: goedgekeurd #68, #69, #70, #71, #72, #106, #122, #123, #146, #148; vervallen #114, #154; niet-goedgekeurd #113, #115, #124; geen-specificatie #107–#112, #116–#121. Het vastgestelde [document](bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md) gaat boven de issues; de issues vullen het aan (views, inhoud van de export, filters, API). De bronduiding van het document linkt nu naar de bronduidingen van de issues. Nieuwe begrippen: [specificaties/begrippen.md](specificaties/begrippen.md), sectie Referentiearchitectuur.
- Bron toegevoegd voor Toegangsbeveiliging: het document [Gebruikers en autorisatie](bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (concept, 2026-11-26), de uitwerking van PvE 78–84 met de autorisatiematrix van GitHub (§12). Het gaat boven de issues #60–#65 en #105. Conflicten en aanvullingen staan in de bronduiding (punten 18–23 hieronder); vijf todo's. Leidraad van de redacteur voor typen en rollen (organisatietype bepaalt inzage, organisatierol de functie, gebruikersrol de rechten): verwerkt in [begrippen](specificaties/begrippen.md), het plan, de bronduiding en [Organisatie](specificaties/organisatie.md) (*organisatierol* in plaats van *deelname*).
- Blok 4, proef functiegebied Organisatie: [specificaties/organisatie.md](specificaties/organisatie.md), [begrippen](specificaties/begrippen.md) en [achtergrond/issues.md](achtergrond/issues.md). Status: voorgesteld 63, 64, 66, 68, 71; baseline 65, 67, 69, 70.
- Het Archi-model is leidend voor begrippen, objecten, gegevens en waardenlijsten; afwijkingen van een document staan in [todo.md](todo.md). De todo *Domeinen als filter* kreeg een voorstel (punt 13).
- `tools/signalen.py` schrijft naar `.work/softwarecatalogus/2026-11-26/` (niet in Git; opnieuw draaien in een nieuwe werkplek).

## Ter beoordeling door de redacteur

Nog open uit de proef (Organisatie):

1. **De proef zelf**: de BPMN-swimlane, de begrippenlijst, de achtergrondpagina over issues, de vorm van een eis en de todo's.
2. **Citaat in de bronduiding** van een document: de criteria letterlijk in de bronduiding, of de regel aanpassen.
3. **PvE zonder bronduiding**: criteria uit de PvE-tekst linken naar de bronduiding van het issue, of een eigen bronduiding voor het PvE.
4. **Een besluitnemer beschrijft de gewenste werking = goedgekeurd.** [#447](bronduidingen/issues/447.md) kreeg zo *goedgekeurd*; [#8](bronduidingen/issues/8.md) (PvE 6), [#12](bronduidingen/issues/12.md) (PvE 10), en uit Referentiearchitectuur [#71](bronduidingen/issues/71.md) r7, [#72](bronduidingen/issues/72.md) (criteria in de beschrijving) en [#148](bronduidingen/issues/148.md) (*verbetervoorstellen* van een besluitnemer) volgen dezelfde lijn. Wordt het *twijfel*, dan ook voor deze.
5. **Open conflicten**: zelfregistratie van samenwerkingen (63), een gemeente registreert een ontbrekende aanbieder (67 en nu ook 10, zie [#12](bronduidingen/issues/12.md) Conflicten), stap 7 van §6 tegen §8 (64), aanspreekpunt tegen contactpersoon (70).

Uit Aanbod:

6. **Meerdere sectoren (PvE 2).** [#4](bronduidingen/issues/4.md) r12 zette classificeren op meerdere sectorale referentiearchitecturen "voor nu buiten scope". Voorstel: dat is planning van de oplevering van toen; PvE 2 en het GIV houden meerdere sectoren. [#148](bronduidingen/issues/148.md) (een API voor meerdere modellen) sluit daarop aan. Bevestigen of de herstart dat in scope heeft.
7. **Wat het Archi-model mist.** Een concept-status van een pakket (PvE 10, [#12](bronduidingen/issues/12.md)), een bevestigingsstatus van een gebruik dat een aanbieder voorstelt (PvE 8, [#10](bronduidingen/issues/10.md)), en uit Gebruik: looptijd, prijs en verlengingsopties van een overeenkomst (PvE 36, [#17](bronduidingen/issues/17.md)), een interne notitie bij een gebruik (PvE 37, [#59](bronduidingen/issues/59.md)), een toelichting en een type standaard/maatwerk bij een koppeling (PvE 41, [#55](bronduidingen/issues/55.md)), en de documentatie "Leverancier registreert" bij Standaardversie *implementeert* Koppeling, die de gebruik-beheerder van PvE 41 uitsluit. Voorstel: het model aanvullen, zoals de registratiestatus van een organisatie in [todo.md](todo.md). Beslissen of dit todo's worden.
8. **Hosting en licentie volgen het model.** De hostingwaarden van de leverancier ([#9](bronduidingen/issues/9.md) r4) en de indeling van gesloten licenties ([#7](bronduidingen/issues/7.md) r3) wijken af van het Archi-model; de bronduidingen stellen voor het model te volgen.

Uit Gebruik:

9. **Wat leveranciers van het gebruik zien.** Het [document Gebruikers en autorisatie](bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) (§6.1, §6.3) volgt dit voorstel; zie punt 22. [#20](bronduidingen/issues/20.md) r3 (goedgekeurd) laat leveranciers zien "welke&hoeveel" gemeenten hun applicatie afnamen; PvE 84 houdt landschappen en koppelingen voor aanbieders verborgen, PvE 20 geeft aanbod-raadplegers geen gemeente-specifieke statistieken. Voorstel: per eigen module, dienst en koppeling de afnemers, verder niets; in statistieken alleen aantallen.
10. **Categorie van #20.** r3 zegt "Het is nu als volgt". Gelezen als normatief: *goedgekeurd*; als beschrijving van de huidige catalogus (zoals [#74](bronduidingen/issues/74.md)): *twijfel*. De autorisatiematrix van r3 staat nu in §12 van het [document Gebruikers en autorisatie](bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md); ophalen is niet meer nodig.
11. **PvE 36 blijft een eis.** [#17](bronduidingen/issues/17.md) kreeg het label `Buiten scope oplevering`; voorstel: planning van toen, zoals punt 6. Bevestigen.
12. **PvE 38 en PvE 8.** [#58](bronduidingen/issues/58.md): een besluitnemer leest PvE 38 als snel toevoegen vanuit zoekresultaten, de leverancier als voorgestelde gebruiken accepteren (PvE 8). Voorstel: de lezing van de besluitnemer.

Uit Referentiearchitectuur:

13. **Domeinen als filter (todo).** Het document (vastgesteld) noemt domeinen als filter, het Archi-model kent geen domein, en een besluitnemer schreef in 2026 dat het filter "voorlopig kan worden weggelaten" ([#146](bronduidingen/issues/146.md) r11). Voorstel: domein uit het document halen; domeinen blijven de top van de hiërarchie van bedrijfsfuncties.
14. **Geen link in de plaat?** De leverancier meldt in 2026 een "afspraak" om vanuit een plaat niet naar GEMMA Online te linken maar een lijst eronder te tonen ([#124](bronduidingen/issues/124.md) r14); geen besluitnemer bevestigt dat, en het document en [#69](bronduidingen/issues/69.md) r12 (link op een icoon) zeggen anders. Voorstel: het document en #69 gelden.
15. **Export met een lijst van pakketten.** Het criterium van het document is in [#72](bronduidingen/issues/72.md) doorgehaald zonder bevestiging van een besluitnemer. Voorstel: het blijft, met [#114](bronduidingen/issues/114.md) r6 als uitleg (de export bevat het gefilterde pakketoverzicht).
16. **Normen en toegankelijkheid van de plaat.** Er is geen norm voor de laadtijd van een geplotte view ([#68](bronduidingen/issues/68.md) r11, [#154](bronduidingen/issues/154.md)) en geen besluit over bediening met het toetsenbord ([#123](bronduidingen/issues/123.md) r7). #154 ging op in #160 (performance van views), dat niet in de momentopname staat: ophalen als context, ja of nee?
17. **Inhoud van de export voor aanbod en gebruik.** [#72](bronduidingen/issues/72.md) werkte alleen fase 1 (pakketten) uit; de aangekondigde uitwerking voor aanbod en gebruik ontbreekt. Voorstel: de views over de huidige export in het Archi-model bepalen de inhoud (ook in de bronduiding van het document, Ontbrekend).

Uit het document Gebruikers en autorisatie ([bronduiding](bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md)):

18. **Aanmelden bij een organisatie (PvE 82).** Een besluitnemer besloot dat aanmelden "niet nodig is" ([#61](bronnen/github/2026-11-26/issues/61.md) r6); het document bevestigt alleen de route via de beheerder en laat het formulier open. Voorstel: PvE 82 *gewijzigd*, vervuld door de route via de beheerder; het formulier wordt een wens.
19. **Rollen.** Rol per organisatiekoppeling (document, GIV) in plaats van per account (Archi-model), en de waardenlijst: CISO en IBD-beheerder ontbreken in het document, VNG-raadpleger in het PvE en het model. Voorstel: het model volgt het document, met CISO en IBD-beheerder erbij (todo's).
20. **Autorisatiematrix tegen het PvE.** De matrix (versie 2025) geeft "Nee" waar het PvE toegang geeft: raadplegen aanbod en organisaties door bezoekers, filteren door de gebruik-raadpleger, raadplegen gebruik door VNG. Voorstel: de matrix bijwerken naar het PvE.
21. **Samenloop van aanbod- en gebruiksrollen.** Opgelost met de leidraad van de redacteur (2026-12-01, [begrippen](specificaties/begrippen.md)): het organisatietype bepaalt de inzage. Nog open: mag één account koppelingen hebben bij een Leverancier én bij een gemeente (risico van PvE 84 in de persoon)?
22. **Aanbieders zien hun afnemers.** Het document is intern niet eenduidig: §6.1 noemt het bevestigd, §11 houdt het open. Volgens de leidraad zien Leverancier en Community geen gemeentegegevens: zijn de namen van de afnemers van een eigen module gemeentegegevens? Zo ja: alleen aantallen; zo nee: de afbakening van punt 9. PvE 84 wordt in beide gevallen *gewijzigd*.
23. **Wat het document openlaat**, met een voorstel per punt in de bronduiding: tweefactorauthenticatie (PvE 92), uitnodigen en activeren, wie het e-mailadres van een account beheert, de laatste beheerder, de koppeling met Registratie van organisaties (wordt de aanmelder het eerste beheeraccount?), de domeincontrole bij communities en samenwerkingen, detailgegevens van andere gemeenten (al beantwoord in #105 r6, #59 r3 en PvE 36), contactpersonen bij intrekken, inactieve of samengevoegde organisaties, account verwijderen, logging (PvE 90), impersonatie (PvE 85) en de API van het aanbod.

## Volgende klus

Blok 3 verder, per functionaliteitgroep een partij met een commit `add:`: **Toegangsbeveiliging** (PvE 78–84; het [document Gebruikers en autorisatie](bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) ligt er al en gaat boven de issues), daarna de overige functionaliteitgroepen, met de wensen-groepen bij hun groep (ook Aanbod en gebruik wensen 11–21 en Gebruik wensen 43–46). Blok 4 voor Aanbod, Gebruik en Referentiearchitectuur volgt na de beoordeling van de proef, in de vorm van de proef; Referentiearchitectuur krijgt dan status *vastgesteld* waar het document de inhoud bepaalt. Nieuwe documenten van de redacteur krijgen direct een momentopname en een bronduiding.

## Modeladvies

Denkniveau hoog: elk oordeel werkt door in de specificaties. Gebruik een sterk model. Een nieuwe Sessie is verstandig: deze context is vol.

## Startprompt blok 3 (partij Toegangsbeveiliging)

```text
Lees wikis/softwarecatalogus/handoff.md, AGENTS.md van die wiki (Bronnen wegen, Issues beoordelen, Bronduiding, Specificaties), todo.md en het plan. Volg de vorm van de bronduidingen in bronduidingen/issues/ (partijen Organisatie, Aanbod, Gebruik en Referentiearchitectuur). Verwerk eerst wat de redacteur besliste over de punten onder "Ter beoordeling" in de handoff. Voer daarna blok 3 uit voor functionaliteitgroep Toegangsbeveiliging (PvE 78–84, met sub-issues, en de wens 85; zoek de issues op via het veld PvE in bronnen/github/2026-11-26/issues.json); het concept-document bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md gaat boven de issues, en de bronduidingen van de issues verwijzen naar de conflicten en voorstellen daarin. Het Archi-model is leidend voor begrippen, objecten, gegevens en waardenlijsten; nieuwe afwijkingen van een document komen in todo.md, nieuwe termen in specificaties/begrippen.md. Besluiten in het plan en in AGENTS.md gelden en worden niet opnieuw gevraagd. Commit de partij met prefix add: en commit-check.
```
