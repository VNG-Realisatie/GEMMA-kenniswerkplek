# Handoff

Overdracht van 2026-12-10; wordt bij elke overdracht overschreven. Wat gedaan is, staat in het [logboek](werkwijze/logboek.md), de wijzigingen in de vrijgegeven specificaties in de [release note](docs/release-note.md) en in de sectie *Wijzigingen* van een pagina, de open vragen in [todo.md](todo.md). De eerste vrijgave op `main` is die van 2026-12-08, met de tag `softwarecatalogus-organisatie-en-toegangsbeveiliging`.

## Gedaan op 2026-12-10, branch `GIV-gemeenten`

- Blok 1 en 2 van het [plan GIV-Gemeenten](werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md): de regels ([specificaties.md](werkwijze/regels/specificaties.md#informatiemodel)) en `tools/informatiemodel.py`.
- Blok 3: het domein Organisatie is omgezet in `werkwijze/informatiemodel/organisatie.yaml`. Resultaat: [GIV-Gemeenten](specificaties/informatiemodel%20en%20begrippen/informatiemodel.md#organisatie), [Vastlegging](specificaties/informatiemodel%20en%20begrippen/vastlegging.md), de platen [Organisatie](specificaties/informatiemodel%20en%20begrippen/platen/organisatie.svg) en [overzicht](specificaties/informatiemodel%20en%20begrippen/platen/overzicht.svg).
  - Soort organisatie (disjunct, volledig): Gemeente met CBS-nummer (1), Leverancier, Samenwerking met Samenwerkingtype (1), Community, Koepelorganisatie. Deelname (overlappend): Aanbieder met Registratiebeheerder en Ondersteunende link, en Afnemer. De waardenlijst Organisatietype en de pseudo-specialisatie Organisatierol zijn vervallen; hun waarden staan als vastlegging bij de specialisaties.
  - Relaties met uiteinden en Archi-id: *is deelnemer van*, *is lid van*, *is eigenaar van* (Aanbieder → Software, Dienst, Koppeling; Afnemer → Koppeling), *registreert*, *behoort tot*, *biedt aan voor*, *is geregistreerd door*. Regels R1 en R2 bij Organisatie, R3 (één eigenaar per koppeling) bij Koppeling.
  - Elk element heeft `giv`; vastlegging bij Organisatie (intern ID), Korte en Lange beschrijving en de specialisaties.
  - Pagina heet GIV-Gemeenten; de inleiding volgt de nieuwe regels.
  - Tool: de platen geven alleen vorm en kleur, de indeling doet Graphviz (besluit van de redacteur, 2026-12-10); een uiteinde uit een ander domein staat erbij zonder attributen; het overzicht toont alleen de samenhang tussen domeinen (van Organisatie alleen Aanbieder en Afnemer), met alleen de naam van een relatie; elk domein heeft de kleur van zijn functiegebied uit de processen (`functiegebied` in `pagina.yaml`; Account: Toegangsbeveiliging), met een legenda; Vastlegging noemt een relatie naar haar zin.

## Ter beoordeling door de redacteur

Plaat en pagina Organisatie, het overzicht, en deze keuzes van de AI:

1. Een relatie staat in het domein van haar `van`. Daarom staan *is geregistreerd door* (Software, Dienst, Koppeling, Gebruik → Organisatie) en R3 nu in `aanbod.yaml` en `gebruik.yaml`; de platen Aanbod en Gebruik zijn tot blok 4 onvolledig.
2. Kardinaliteiten die volgen uit de omzetting: Registratiebeheerder 1 (was 0..1, alleen bij een aanbieder); *is eigenaar van* Koppeling 0..1 vanaf Aanbieder en vanaf Afnemer, met R3; Aanbieder *is geregistreerd door* 0..1 (alleen door een derde); *is deelnemer van* en *is lid van* 0..* aan beide kanten; *biedt aan voor* `?..*` (open vraag bij Aanbod 2).
3. Namen: Organisatienaam, Sectornaam, Linknaam, Link-URL; relaties als zin met terugnaam (Software *is van* Aanbieder).
4. Archi: de waardenlijst Organisatietype (`id-c5af…`) en haar relaties *heeft waardenlijst* krijgen geen opvolger in de YAML; Aanbieder en Afnemer houden naast hun element-id de id van hun specialisatierelatie.

## Volgende klus op `GIV-gemeenten`

Na het oordeel van de redacteur: eventuele correcties in blok 3, daarna blok 4: de overige domeinen omzetten (Aanbod, Gebruik, Account, Referentiearchitectuur), met de relaties die nog in de definities staan, zoals *sluit* (Aanbieder en Afnemer → Overeenkomst), Accountkoppeling en *registreert voor deelnemer*, en technische gegevens naar *Vastlegging*. Eisen en begrippen gebruiken nog *organisatietype* en *organisatierol*; dat is blok 5.

## Volgende klus op `development` (ongewijzigd)

1. De redacteur beoordeelt [UX](specificaties/eisen/ux.md) en [Niet-functionele eisen](specificaties/eisen/niet-functioneel.md).
2. De vragen aan de product owner voorleggen, met de nieuwe over UX (wanneer een wizard, beginwaarden samenwerkingtype), en de antwoorden verwerken.
3. Organisatie 63 bijstellen met de functionele testbevindingen ([todo](todo.md#testbevindingen-verwerken)).
4. De overgeslagen groepen uitwerken, als wensen: IBD (49–61), Management informatie (62), Common Ground (28–29) en GT inkoop (47–48).

## Advies en startprompt

Correcties van de redacteur in blok 3: in dezelfde Sessie. Blok 4 in een nieuwe Sessie, denkniveau hoog: Fable 5.2 of Opus 5.5.

> Wiki softwarecatalogus, branch GIV-gemeenten: lees wikis/softwarecatalogus/AGENTS.md, handoff.md en het plan werkwijze/plannen/2026-12-10-giv-gemeenten-conceptueel.md; voer blok 4 uit (overige domeinen omzetten zoals Organisatie, een relatie in het domein van haar `van`), en laat de platen beoordelen. Commit met prefix update:.
