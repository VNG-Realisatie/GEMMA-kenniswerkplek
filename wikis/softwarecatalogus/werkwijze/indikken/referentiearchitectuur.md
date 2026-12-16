# Referentiearchitectuur (PvE 72–77): verantwoording

Overgenomen in de specificatie ([referentiearchitectuur](../../specificaties/eisen/referentiearchitectuur.md)); de criteria en testregels staan alleen daar. Deze pagina zegt waar elk oud criterium bleef, wat is aangevuld, en welke wensen de criteria raken. Van 123 naar 30 criteria in 7 clusters; de oude tekst staat in Git.

De catalogus gebruikt de concepten en views van de GEMMA: iedereen vindt er software mee en ziet een applicatieoverzicht of portfolio op een architectuurplaat. Een architect neemt het mee naar zijn eigen architectuurtool, en de functioneel beheerder leest elke nieuwe release in.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen waarop een criterium steunt. Het advies geldt voor de hele specificatie, zoals in [Organisatie](organisatie.md#pve-eisen-en-wensen).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 72 | Applicatieoverzicht exporteren als AMEFF-bestand | Eis | 4 | |
| 73 | Een nieuwe GEMMA-release importeren | Eis | 5 | |
| 74 | GEMMA-concepten ontsluiten | Eis | 1, 2, 5, 6 | |
| 75 | Uitleg bij GEMMA-concepten | Eis | 1, 3, 6 | |
| 76 | Doorverwijzen naar GEMMA Online | Eis | 1, 2, 3 | |
| 77 | Applicatieoverzichten plotten op een view | Eis | 3, 5 | |
| 77 (deel) | Plaat als menu | Wens | 7 | Los te trekken: niets steunt erop |

De overige wensen zijn los te trekken: geen criterium van dit pakket steunt erop.

## Aangevuld uit andere eisen en het GIV-Gemeenten

Een *aanname* staat in geen bron; de redacteur kan haar wijzigen.

| Aanvulling | Bron |
|---|---|
| De route van een filter naar de software, uitgeschreven: Filteren op concepten (C1) | 74-O10 verwijst naar de view *Softwarecatalogus afgeleide relaties*, die niet in de release van 2026-10-02 staat. De route volgt de relaties in die release en 74-O12 |
| Voor een standaardversie telt de architectuurstatus van haar standaard: C1 | Aanname: geen van de 320 standaardversies heeft een GEMMA status. Letterlijk volgens 74-O13 zou er geen enkele te vinden of te kiezen zijn, in tegenspraak met [Aanbod 4](../../specificaties/eisen/aanbod.md#4-ondersteunde-standaarden-en-testrapporten) (4-O17) |
| De statusregel geldt niet voor applicatieservices, bedrijfsfuncties, doelgroepen en domeinen: C1 | Aanname: in het [GIV-Gemeenten](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#referentiearchitectuur) heeft alleen een referentieconcept een architectuurstatus, en dat zijn zij niet |
| Een view toont ook elementen die in ontwikkeling zijn: View weergeven zoals op GEMMA Online (C11) | Aanname: 77-O14 vraagt dezelfde plaat als op GEMMA Online; 74-O13 noemt alleen filters, zoeken en keuzelijsten |
| Een concept zonder Object ID is niet te kiezen: Concept kiezen in een formulier (C5) | Volgt uit 73-O18: de relatie staat op het Object ID |
| Concepten zijn niet te wijzigen in de catalogus: Alle concepten bekijken (C6) | 74-O19: alleen de import werkt het model bij |
| Een voorgesteld gebruik telt niet mee bij plotten en exporteren: C9, C16 | Aanname, gelijk aan Voorgesteld gebruik bevestigen of afwijzen (Aanbod vastleggen C25): het telt pas mee na de bevestiging |
| Melding welke software niet op de view staat: Geplotte software bekijken (C10) | Aanname: 77-O6 zegt dat elke applicatie een plek heeft, maar dat geldt alleen als haar referentiecomponent op de gekozen view staat. Gemigreerd gebruik kan ook geen referentiecomponent hebben ([Data-migratie 30](../../specificaties/data-migratie/data-migratie.md#30-gegevens-uit-de-huidige-catalogus-migreren)) |
| De norm van 3 seconden geldt tot en met 388 nodes, ook in de toets: Grote view openen (C14) | 77-O19; 77-O18 toetst op de view met de meeste nodes en noemt 388, maar in de release van 2026-10-02 heeft de grootste er 568 |
| Wie welk applicatieoverzicht exporteert: Overzicht exporteren (C16) | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), 79-O11: ieder wat hij mag inzien (besluit van de redacteur, 2026-12-03); vervangt 72-O5 |
| Interne gegevens gaan nooit mee, ook niet voor de eigen organisatie: C16 | Aanname, strenger dan 72-O8: een exportbestand wordt buiten de catalogus gedeeld |
| Software die alleen bij een koppeling hoort, gaat mee: C16 | Aanname: een flow-relatie heeft twee kanten nodig |
| Welke eigenschappen een softwareproduct in de export heeft, en twee flow-relaties bij twee richtingen: C18 | Aanname: 72-O12 verwijst naar een voorbeeld dat geen eigenschappen noemt ([Softwarecatalogus_AMEFF_export](https://www.gemmaonline.nl/wiki/Softwarecatalogus_AMEFF_export)) |
| Welke koppelingen met een portfolio meegaan: C18 | Aanname: 72-O14 noemt alleen die van een afnemer |
| Ook het ArchiMate-ID blijft gelijk: Eigen architectuurmodel bijwerken (C19) | Aanname: Archi herkent objecten bij het importeren aan dat ID; met alleen een vast Object ID (72-O24) verdubbelt het model |
| Software en gebruik zonder zichtbaar concept blijven te wijzigen: Verdwenen concept bekijken (C24) | Aanname: anders zet een nieuwe release een registratie vast; R11 geldt weer zodra de gebruiker een concept kiest |

## Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: R3, R6, R10, R11, R16, R18 en de relaties van Referentieconcept, Gebruik en Koppeling | Verwerkt. Bij het overnemen: 75-O7 noemt een bedrijfsfunctie als te kiezen concept, maar software en gebruik verwijzen alleen naar referentiecomponenten en technologiecomponenten |
| Autorisatiematrix (79) | Klopt met de criteria. Bij het overnemen: 72-O5 en de omschrijving van 72 aanpassen aan 79-O11 |
| Voorstel [Aanbod vastleggen](aanbod-vastleggen.md) | Dubbel, hier vervallen: 74-O4 (Software classificeren, C2) en 73-O23 (Ondersteunde standaarden bekijken, C8). Wat daar nog niet te testen is, een gewijzigde beheerstatus in een nieuwe release, blijft daar een testrapport |
| Voorstel [Toegangsbeveiliging](toegangsbeveiliging.md) | Geen tegenspraak: wie welk gebruik en aanbod ziet, staat daar (C16, C18) |
| Aanbod 1, 12 en 20 | Voor pakket 4: de filters op concepten en het zoeken op een concept staan hier (C1, C2); daar blijven verplicht en aanbevolen, versies, en hoe filters samenwerken |
| Gebruik 31, 37 en 41 | Voor pakket 5: plotten en exporteren staan hier (C9, C16), kiezen van een concept ook (C5). De keuzelijst van standaarden aan de kant van een voorziening wordt bij 41 getest |
| API 86 en 104 | Voor pakket 7: 74-O21 is deels dubbel met 86; wat voor elke API geldt, hoort daar |
| UX 88, [Vormgeving](../../specificaties/eisen/ux-vormgeving.md) en Niet-functioneel 89, 102 | Browsers staan bij Vormgeving; hier alleen bij de laadtijd. 89 en 102 verwijzen voor het toetsenbord en de laadtijd naar 77, dus die blijven hier (C12, C14) |
| Niet-functioneel 90 | Dat een import, een export en een geladen view worden vastgelegd, staat daar |
| Het GEMMA-model, release 2026-10-02 | Geen enkele Softwarecatalogus-view bevat technologiecomponenten, dus systeemsoftware is nu alleen op een andere view te plotten, en pas als de technologiecomponenten in gebruik zijn; punt voor de beheerder van de GEMMA in de [todo](../../todo.md#voor-de-beheerder-van-de-gemma) |
| De testdatabase | Aangevuld: Notificatierouteringcomponent, en drie testbestanden voor de import |

## Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Exporteren (72-O1, O2), Wat mee gaat (72-O3, O4), Knop (72-O6) | Overzicht exporteren (C16) |
| Alleen de eigen organisatie (72-O5) | Overzicht exporteren (C16), gewijzigd volgens 79-O11; *is geschikt voor*: Geëxporteerde software, koppelingen en views bekijken (C18) |
| Wie exporteert (72-O7) | Overzicht exporteren (C16) |
| Interne gegevens (72-O8) | Overzicht exporteren (C16) |
| Inhoud volgens GEMMA Online (72-O9) | Vervalt: beschrijft de export van de huidige catalogus; wat de nieuwe bevat, staat in C17 en C18 |
| Sector (72-O10), GEMMA met software erin (72-O11) | Export openen in Archi (C17) |
| Applicaties (72-O12), Relaties (72-O13), Koppelingen (72-O14) | Geëxporteerde software, koppelingen en views bekijken (C18); mappen en Object ID: Export openen in Archi (C17) |
| Geplot op de views (72-O15), Kopieën van de views (72-O16) | Geëxporteerde software, koppelingen en views bekijken (C18); hoe er wordt geplot: Geplotte software bekijken (C10) |
| Bron (72-O17), Naam van het model (72-O18), Metadata (72-O20), Archi zonder fouten (72-O22) | Export openen in Archi (C17) |
| Eigenschappen op naam (72-O19) | Vervalt: dubbel met Gewijzigd concept bekijken (C23) |
| Bestandsnaam (72-O21), Archi-formaat (72-O23) | Overzicht exporteren (C16) |
| Roundtrippen (72-O24) | Eigen architectuurmodel bijwerken (C19) |
| Release inlezen (73-O1), Met documentatie (73-O2), Bestand kiezen (73-O3), Archi-formaat (73-O4), Gebruikerstest (73-O6), Alleen de functioneel beheerder (73-O7), Duur (73-O8) | Release importeren (C20); relaties blijven: Gewijzigd concept bekijken (C23) |
| Geldig bestand (73-O5) | Mislukte import herstellen (C22); de waarschuwingen: Resultaat van de import bekijken (C21) |
| Eigenschappen op naam (73-O9) | Gewijzigd concept bekijken (C23) |
| Resultaat (73-O10), Niet meer getoonde relaties (73-O22) | Resultaat van de import bekijken (C21) |
| Foutmelding (73-O11), Terug naar de vorige release (73-O12) | Mislukte import herstellen (C22) |
| Release zichtbaar (73-O13), Eén actuele release (73-O14), Alles bijgewerkt (73-O15) | Release importeren (C20); per referentiearchitectuur: Tweede model inlezen (C25) |
| Relaties blijven (73-O16), Op het Object ID (73-O18), Wijziging (73-O21) | Gewijzigd concept bekijken (C23) |
| Relaties te herstellen (73-O17), Verdwenen concept (73-O19) | Verdwenen concept bekijken (C24) |
| Standaarden van een voorziening (73-O20) | Standaarden van een voorziening afleiden (C26) |
| Beheerstatus wijzigt (73-O23) | Vervalt: staat bij Ondersteunde standaarden bekijken (Aanbod vastleggen C8) |
| Eigen model-ID (73-O24) | Tweede model inlezen (C25) |
| Meer soorten concepten (74-O1, O2) | Tweede model inlezen (C25), Applicatieoverzicht of portfolio plotten (C9); welke soorten er zijn, vervalt: staat in het GIV-Gemeenten |
| Concepten gebruiken (74-O3), Zoeken en filteren (74-O5), Filters (74-O6, O7, O8), Hiërarchie (74-O10), Subtype (74-O11), Resultaat (74-O12) | Filteren op concepten (C1) |
| Meta-dateren (74-O4) | Vervalt: staat bij Software classificeren (Aanbod vastleggen C2) |
| Vrij zoeken (74-O9) | Zoeken op een concept (C2) |
| Welke concepten te zien zijn (74-O13) | Filteren op concepten (C1) |
| Einde ondersteuning (74-O14, O15) | Concept kiezen in een formulier (C5), Gewijzigd concept bekijken (C23) |
| Functioneel beheerder ziet alles (74-O16) | Alle concepten bekijken (C6) |
| API (74-O17), Elke status (74-O18), Alleen lezen (74-O19), Openbaar (74-O20), Meer modellen (74-O22), Model-object (74-O23), Object ID (74-O24), Typen (74-O25), Eigenschappen (74-O26), Views (74-O27) | Concepten en views opvragen (C27); testbaar: API uitproberen (C28) |
| Gedocumenteerd (74-O21) | API uitproberen (C28) |
| Iedereen raadpleegt (74-O28) | Filteren op concepten (C1), Concepten en views opvragen (C27) |
| Uitleg (75-O1), Interactief (75-O3), Overal (75-O4), Definitie en toelichting (75-O6) | Uitleg bij een concept bekijken (C3); op de view: Element op de view bekijken (C13) |
| Via de API (75-O2), Linked data (75-O5) | Concepten en views opvragen (C27) |
| Concept kiezen (75-O7) | Concept kiezen in een formulier (C5); op de plaat: C30 |
| Uitleg bij velden (75-O8) | Vervalt: staat bij Beheren content en configuratie 23 |
| Doorverwijzen (76-O1), Nieuw tabblad (76-O5), Adres (76-O6), Waar de links staan (76-O7) | Doorklikken naar GEMMA Online (C4) |
| Basis-URL (76-O2, O3, O4) | Basis-URL instellen (C7) |
| Zonder Object ID (76-O8) | Doorklikken naar GEMMA Online (C4); dat andere sectoren zelf kiezen, vervalt: buiten scope |
| Icoon (76-O9) | Element op de view bekijken (C13) |
| Plotten (77-O1, O2), Wat hij mag inzien (77-O3), Portfolio (77-O4), Soorten concepten (77-O5), Waar een applicatie staat (77-O6) | Applicatieoverzicht of portfolio plotten (C9); dat elke applicatie een plek heeft, klopt niet per view: Geplotte software bekijken (C10) |
| Alle voorkomens (77-O7), Leesbaar (77-O8) | Geplotte software bekijken (C10) |
| View kiezen (77-O9), Welke views (77-O10), Titel en toelichting (77-O11) | View kiezen (C8) |
| View uit een ander model (77-O12) | Tweede model inlezen (C25) |
| Symbolen (77-O13), Stijl (77-O14, O15) | View weergeven zoals op GEMMA Online (C11) |
| Browsers (77-O16) | Vervalt: staat bij UX, Vormgeving en componenten; voor de laadtijd: Grote view openen (C14) |
| Laadtijd (77-O17), Toets (77-O18), Grens (77-O19) | Grote view openen (C14); de toets en de uitspraken van de besluitnemer zijn ingekort |
| Definities op de view (77-O20) | Element op de view bekijken (C13), View downloaden (C15) |
| Inzoomen (77-O21, O22), Uitleg over zoomen (77-O23), Toetsenbord (77-O24), Volledig scherm (77-O25) | Zoomen en verschuiven (C12) |
| Downloaden (77-O26) | View downloaden (C15) |
| Wie plot (77-O27), Bezoeker (77-O28) | Applicatieoverzicht of portfolio plotten (C9) |
| Klikbare referentiecomponenten (77-O29, wens) | Applicaties vinden op de plaat (C29, wens) |
| Kiezen op de plaat (77-O30, wens) | Referentiecomponent kiezen op de plaat (C30, wens) |
