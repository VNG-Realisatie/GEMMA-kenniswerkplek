---
id: eisen-aan-het-logisch-model
type: specificaties
bijgewerkt: 2026-12-17
---

<!-- Gegenereerd uit werkwijze/informatiemodel/*.yaml met tools/informatiemodel.py render; niet met de hand bewerken. -->

# Eisen aan het logisch model

Wat het [GIV-Gemeenten](giv-gemeenten.md) bewust niet bevat, omdat het conceptueel is, maar wat eisen, de data-migratie of de API wel nodig hebben: formaat, lengte, opmaak, de code van een waarde, identificatie, historie en technische gegevens, met een link naar de eis die het vraagt. Wat het GIV al logisch vastlegt, staat hier niet; zie de [afbeelding op het GIV](afbeelding-op-het-giv.md). Geen volledig logisch model; het logisch model maakt de leverancier (besluit van de redacteur, 2026-12-10).

Bij een soort referentieconcept staat het paar ArchiMate-type en GEMMA type waaraan de catalogus haar herkent bij inlezen en exporteren; het GIV-Gemeenten zelf noemt alleen de soort.

## Aanvullingen per element

| Element | Aanvulling |
|---|---|
| Aanbieder | Organisatierol aanbieder; een organisatie heeft een of twee organisatierollen (aanbieder, afnemer); een koepelorganisatie heeft er geen of alleen aanbieder. |
| Afnemer | Organisatierol afnemer. |
| Applicatie | Softwaretype Applicatie. |
| Applicatie heeft externe koppeling met Buitengemeentelijke voorziening | Koppelingtype Extern; volgt uit wat de koppeling verbindt. |
| Applicatie heeft interne koppeling met Applicatie | Koppelingtype Intern; volgt uit wat de koppeling verbindt. |
| Bedrijfsobject | ArchiMate-type `BusinessObject`, GEMMA type *Bedrijfsobject*. |
| Buitengemeentelijke voorziening | ArchiMate-type `ApplicationComponent`, GEMMA type *Buitengemeentelijke voorziening*. |
| Community | Organisatietype Community. |
| Gebruikersaccount | Het onderliggende platform bepaalt wat in een account verplicht is; de verplichte naam van een contactpersoon (R8) mag daarom apart van het account worden vastgelegd (besluit van de redacteur, 2026-12-03). |
| Gemeente | Organisatietype Gemeente; het GIV heeft de codelijst zonder waarden. |
| Hostingdienst | Diensttype Hosting. |
| Koepelorganisatie | Organisatietype Koepelorganisatie. |
| Leverancier | Organisatietype Leverancier. |
| Organisatie | Een intern, uniek ID dat de catalogus toekent (Object ID); geen KvK-nummer ([document Registratie van organisaties](../../bronduidingen/documenten/registratie-van-organisaties-0.1.md) §4, §9). |
| Organisatie: Korte beschrijving | Platte tekst van ten hoogste 300 tekens ([Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie)). |
| Organisatie: Lange beschrijving | Opgemaakte tekst met koppen, vet, cursief, lijsten en links ([Organisatie 71](../eisen/organisatie.md#71-aanvullende-informatie-over-de-organisatie)). |
| Referentiecomponent | ArchiMate-type `ApplicationComponent`, GEMMA type *Referentiecomponent*. |
| Samenwerking | Organisatietype Samenwerking. |
| Standaard | ArchiMate-type `Constraint`, GEMMA type *Standaard*. |
| Standaardversie | ArchiMate-type `Constraint`, GEMMA type *Standaardversie*. |
| Systeemsoftware | Softwaretype Systeemsoftware. |
| Technologiecomponent | ArchiMate-type `SystemSoftware`, GEMMA type *Technologiecomponent*. |

## Technische gegevens

Gegevens zonder tegenhanger in het GIV-Gemeenten: identificatie, technische kenmerken en wat de catalogus bijhoudt over het gebruik ervan. Eisen, de migratie of de API vragen ze; een gegeven dat bij één objecttype hoort, noemt dat in de definitie (besluit van de redacteur, 2026-12-10).

| Attribuut | Definitie en regels | Type en kardinaliteit | Bron |
|---|---|---|---|
| ArchiMate-type | Het type van een element of relatie uit de GEMMA in het ingelezen ArchiMate-model, zoals ApplicationComponent (referentiecomponent), Constraint (standaard) of Association (relatie). Elk element en elke relatie uit de GEMMA heeft er een, ook een standaard; elementen zijn er met het GEMMA type op te filteren, relaties op het ArchiMate-type zelf. | tekst, 1 | [#146](../../bronduidingen/issues/146.md) r3; [#148](../../bronduidingen/issues/148.md) ([Referentiearchitectuur 74](../eisen/referentiearchitectuur.md#74-gemma-concepten-ontsluiten)); besluit van de redacteur, 2026-12-03 (alle elementen en relaties uit de GEMMA) |
| Bronsysteem | Van een gebruik of van aanbod: naam van de externe toepassing die het via de API bijhoudt; zij leidt voor de gegevens die zij levert. Afgeleid: uit de toepassing die het object via de API levert; wordt een relatie als een toepassing een eigen object wordt ([todo](../../todo.md), *Autorisatie van een toepassing*). *Andere termen:* PvE 44: externe bron, CMDB | tekst, 0..1 | besluiten van de redacteur, 2026-12-02 ([API 107](../eisen/api.md#107-gebruik-registreren-via-een-besloten-api); naam); besluiten van de redacteur, 2026-12-03 (gegeven) en 2026-12-10 (vastlegging) |
| GEMMA type | Van een element uit de GEMMA: welk soort GEMMA-concept het is (Referentiecomponent, Standaard, Bedrijfsfunctie, …); met het ArchiMate-type de basis voor de filters, en voor een soort referentieconcept de herkenning bij inlezen en exporteren ([Referentiearchitectuur](giv-gemeenten.md#referentiearchitectuur)). *Andere termen:* *GEMMA subtype* (Doelgroep, Domein): wordt uitgefaseerd ([#146](../../bronduidingen/issues/146.md) r4) | tekst, 1 | [#146](../../bronduidingen/issues/146.md) r3, r4; [GEMMA-model](../../bronduidingen/modellen/2026-vng-gemma-2026-10-02.md); besluiten van de redacteur, 2026-12-03 (kardinaliteit) en 2026-12-10 (vastlegging; de soorten zijn specialisaties) |
| Laatste activiteit | Van een accountkoppeling: laatste activiteit van het account voor de organisatie; wie het ziet: [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven). Afgeleid: uit het gebruik van de catalogus. | datum, 0..1 | [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §3.5; besluit van de redacteur, 2026-12-02 ([Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven)); besluiten van de redacteur, 2026-12-03 (gegeven) en 2026-12-10 (vastlegging) |
| Laatste inlog | Van een account: moment van de laatste inlog; wie het ziet: [Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven). Afgeleid: uit het inloggen. | datum, 0..1 | [document Gebruikers en autorisatie](../../bronduidingen/documenten/gebruikers-en-autorisatie-2026-11-26.md) §3.5; besluit van de redacteur, 2026-12-02 ([Toegangsbeveiliging 78](../eisen/toegangsbeveiliging.md#78-collegas-toegang-geven)); besluiten van de redacteur, 2026-12-03 (gegeven) en 2026-12-10 (vastlegging) |
| Mutatiedatum | Datum en tijdstip van de laatste wijziging van het object in de catalogus; met haar haalt een bronsysteem de wijzigingen op ([API 105](../eisen/api.md#105-het-gebruik-lezen-via-een-besloten-api)). Afgeleid: uit de laatste wijziging. | datum, 1 | [GIV](../../bronduidingen/modellen/2022-alliantie-giv-cim-swc-0-99.md); [API 105](../eisen/api.md#105-het-gebruik-lezen-via-een-besloten-api); [Aanbod 20](../eisen/aanbod.md#20-statistieken); besluit van de redacteur, 2026-12-03 (alle objecten) |
| Object ID | Stabiele sleutel van een object. Bij een GEMMA-object (referentieconcept, standaard, standaardversie, cloud dienstverleningsmodel, buitengemeentelijke voorziening) een GUID die de GEMMA beheert: de sleutel voor de relatie van een applicatie met een referentieconcept over releases heen, voor de link naar GEMMA Online en voor deeplinks. Bij een object van de catalogus een sleutel die de catalogus toekent en die bij roundtrippen gelijk blijft. Ook een relatie heeft een Object ID als de catalogus haar als eigen object uitwisselt: in de AMEFF-export, zoals *gebruikt voor* en *geschikt voor*, en in de spreadsheet ([Aanbod 12a](../eisen/aanbod.md#12a-exporteren-naar-een-spreadsheet)). *Andere termen:* Niet te verwarren met het ArchiMate-ID (*identifier* in AMEFF), dat Archi genereert ([#148](../../bronduidingen/issues/148.md)) | tekst, 1 | [#148](../../bronduidingen/issues/148.md); [#69](../../bronduidingen/issues/69.md) r8; [document](../../bronduidingen/documenten/acceptatiecriteria-referentiearchitectuur-2024-12-17.md), PvE 73; besluit van de redacteur, 2026-12-02 (roundtrippen, [Referentiearchitectuur 72](../eisen/referentiearchitectuur.md#72-applicatieoverzicht-exporteren-als-ameff-bestand)); besluit van de redacteur, 2026-12-03 (relaties) |
| Onvolledig | Markering van een object waaraan een gegeven ontbreekt dat de catalogus verplicht maakt, zoals een gemigreerd object, aanbod of gebruik dat via de API binnenkwam, een applicatie die een derde registreerde, of gebruik uit een geüpload bestand. Wanneer de beheerder het moet aanvullen: [Aanbod 6](../eisen/aanbod.md#6-registraties-van-derden-in-beheer-nemen), [Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren) en [API 107](../eisen/api.md#107-gebruik-registreren-via-een-besloten-api). Afgeleid: uit de ontbrekende verplichte gegevens. | ja/nee, 1 | besluit van de redacteur, 2026-12-02 ([Data-migratie 30](../data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren), [API 107](../eisen/api.md#107-gebruik-registreren-via-een-besloten-api)); besluit van de redacteur, 2026-12-03 (gegeven) |
