# Organisatie (PvE 63–71): verantwoording

Overgenomen in de [specificatie](../../specificaties/eisen/organisatie.md#acceptatiecriteria) op 2026-12-16; de criteria en testregels staan alleen daar. Deze pagina zegt waar elk oud criterium bleef, wat is aangevuld, en welke wensen de criteria raken. Van 130 naar 37 criteria in 9 clusters; de oude tekst staat in Git (commit `f5fd38e8`).

Een organisatie meldt zich aan of VNG voert haar op; de functioneel beheerder beoordeelt, houdt de deelname bij en voegt samen na een overname of herindeling. Iedereen vindt de aanbieders met hun contactpersonen, gemeenten en samenwerkingen ook de afnemers.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen buiten het pakket waarop een criterium steunt. Het advies geldt voor de hele specificatie, niet alleen voor dit pakket (analyse van 2026-12-16).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 63 | Zelf een organisatie aanmelden | Eis | 1, 2, 3 | |
| 64 | Aanmeldingen beoordelen en activeren | Eis | 2, 7 | |
| 65 | Organisaties samenvoegen | Eis | 8, 9 | |
| 66 | Organisaties opvoeren | Eis | 3 | |
| 67 | Een ontbrekende aanbieder registreren | Eis | 2, 4 | |
| 68 | Overzicht van aanbieders | Eis | 5, 6 | |
| 69 | Overzicht van afnemers | Eis | 5 | |
| 70 | Contactpersonen per applicatie | Eis | 5, 6 | |
| 71 | Aanvullende informatie over de organisatie | Eis | 5, 6 | |
| Aanbod 14, 15 | Cloudprovider, hostinglocatie en jurisdictie; Waar een gebruikte applicatie draait | Wens (advies: Eis) | C19, C26, C32 | Verweven: de hostingdienst en de regels R12 en R13 staan in het GIV-Gemeenten, en Gebruik 31 (filter op hostinglocatie) en Data-migratie 30 (SaaS bij een gebruik) steunen op 15 |
| Aanbod 16 | Diensten bij een applicatie | Wens (advies: Eis) | C19, C21, C24, C26, C28, C32 | Verweven: de enige manier om een dienst te registreren, terwijl de PvE-tekst van 68 en 71 (Eis) en API 105 en 106 diensten vragen |
| Aanbod 17 | Afgenomen diensten registreren | Wens | C30, C32 | Los te trekken met reparatie: het gebruik van een dienst (R14) en de uitbestede dienst van een samenwerking (Gebruik 39) vervallen; het model kan blijven |
| Aanbod 20 | Statistieken | Wens | Besluit 8c (herindeling) | Los te trekken met reparatie: Gebruik 42 en de rij in de autorisatiematrix verwijzen ernaar; het aantal afnemers blijft in Toegangsbeveiliging 79 |
| Beheren content en configuratie 26 | Beginschermen per rol | Wens | C8, C17, C35 | Los te trekken met reparatie: de werkvoorraad blijft eis (64-O6, 65-O4, 66-O10), maar alleen 26 zegt dat zij op het dashboard staat; één zin over haar plaats bij een eis |
| Niet-functioneel 90 | Logging van activiteiten | Wens (advies: Eis) | C13 | Verweven: 64-O15 en de logging van rechten (Toegangsbeveiliging 78-O42 tot en met O51) steunen erop, en 20 haalt er zijn gegevens uit |

De overige wensen (Aanbod 11–13, 18, 19, 21; Beheren content en configuratie 25, 27; Gebruik 43–46; Toegangsbeveiliging 85; Niet-functioneel 87, 99) zijn los te trekken: geen criterium van dit pakket steunt erop.

## Aangevuld uit andere eisen en het GIV-Gemeenten

| Aanvulling | Bron |
|---|---|
| Afnemer is alleen een gemeente of samenwerking: Organisatie opvoeren (C14) | [GIV-Gemeenten, Organisatie](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie), R1 |
| Een ontbrekende aanbieder is een leverancier of community: Ontbrekende aanbieder registreren (C18) | Alleen de functioneel beheerder voert gemeenten en samenwerkingen op (63-O22) |
| Organisatiegegevens wijzigen (C16): de beheerder de eigen organisatie, de functioneel beheerder elke; een onvolledige gemigreerde organisatie vult hij aan | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), *Beheren organisaties*; Data-migratie 30 (63-O11) |
| VNG ziet de contactgegevens zoals een afnemer: Contactgegevens bekijken (C21) | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), 79-O20 |
| Ook een dienst heeft contactpersonen *(wens: Aanbod 16)*: Contactpersonen aanwijzen (C24) | [GIV-Gemeenten, Aanbod](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#aanbod): Dienst *heeft contactpersoon*; [Toegangsbeveiliging 78](../../specificaties/eisen/toegangsbeveiliging.md#78-collegas-toegang-geven), 78-O20 |
| Ook de communities waarvan de organisatie lid is: Organisatiepagina bekijken (C26) | [GIV-Gemeenten, Organisatie](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie): *is lid van* |
| Eerst de waarschuwing, dan de bevestiging: Samenvoegen bevestigen (C31) | [Vormgeving en componenten](../../specificaties/eisen/ux-vormgeving.md#meldingen-en-bevestigen), *Ingrijpende handelingen*, noemt samenvoegen als voorbeeld |
| De deelname van alle samengevoegde organisaties: Resulterende organisatie bekijken (C32) | [GIV-Gemeenten, Organisatie](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie): alleen een aanbieder heeft aanbod, alleen een afnemer gebruik |
| Ook een dubbel gebruikte dienst of koppeling wordt één gebruik: Gegevens kiezen (C30), Resulterende organisatie bekijken (C32) | [GIV-Gemeenten, Gebruik](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik): één gebruik per applicatie, dienst of koppeling |
| Documenten en overeenkomsten gaan ook bij een overname mee: Resulterende organisatie bekijken (C32) | [GIV-Gemeenten, Documentatie](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie): beide zijn relaties van een organisatie |
| Een account dat bij meer van de organisaties hoorde, krijgt één accountkoppeling met alle gebruikersrollen: Inloggen (C34) | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten): een accountkoppeling heeft een of meer gebruikersrollen |

## Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: regels R1, R2, R8, R9, R15, R19 en de relaties van Organisatie, Aanbod, Gebruik, Documentatie en Toegangsbeveiliging | Besluiten over samenvoegen en contactgegevens; zes aanvullingen. Verwerkt in het model: na een samenvoeging is de resulterende organisatie de registrator (C32), de enige keer dat de registrator verandert |
| [UX-teksten](../../specificaties/eisen/ux-teksten.md), uit het GIV-Gemeenten gegenereerd | Hersteld in het model: de deelname is verplicht, behalve bij een koepelorganisatie (63-O10, R2); het veld *Behoort tot* bij een afnemer is vervallen (66-O5); de uitleg bij *Soort organisatie* noemt de rechtsvormen (63-O34) en de gemeente |
| Toegangsbeveiliging 78, 80 en 81 | Dubbel met dit voorstel, te laten vervallen in pakket 2: 78-O20 (Contactpersonen aanwijzen, C24), 80-O10 (Aanmelding bekijken, C6). Hier vervallen: 70-O3, O4 en O11, die 78-O21, O23, O36 en O37 herhalen. 80-O8 en 81-O4, O9 en O10 blijven in pakket 2 |
| Aanbod 1, 6 en 10; Gebruik 33 | Besluit over het naamveld, met een wijziging van Aanbod 6-O10; ontbrekende applicaties en het in beheer nemen van aanbod (Aanbod 6-O11) blijven in pakket 3 |
| Autorisatiematrix (PvE 79) | Besluiten over interne gegevens, wijzigen en contactgegevens; twee aanvullingen |
| Wat overal geldt: UX 88 met zijn richtlijnen, 90, 92; data-migratie (PvE 30) | Vervallen als dubbel: verplichte velden en *(niet verplicht)* (63-O31 deels, 64-O2), uitleg over wat niet te kiezen is (63-O4 deels), spam (63-O29 deels); de migratie (63-O11) staat bij 30. Een oud organisatie-ID in de API staat bij Aanbod opvragen ([Content en API](content-en-api.md) C17) |
| [Testbevindingen](organisatie-testbevindingen.md) van 2026-12-09 en 2026-12-14 | In stap 3 verwerkt in de specificatie; werken vóór de ingangsdatum wacht op de werkwijze bij een herindeling |
| Voorstellen [Toegangsbeveiliging](toegangsbeveiliging.md), [Aanbod vastleggen](aanbod-vastleggen.md) en [Gebruik](gebruik.md) | Verwerkt bij het overnemen: een reden voor het domein in de testregels (C11, C12, C14), de accountkoppelingen die vervallen (C28), de ontbrekende dienst (C18) en de applicaties van Gemeente West (C20) |
| De testdatabase | Aangevuld: account Bas Kramer, applicatie Afsprakenmodule, het gebruik van Burgerloket door Gemeente West, en de invoer van de tests |

## Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Eén formulier (63-O1) | Organisatiegegevens invullen (C4), Organisatie opvoeren (C14) |
| Eén soort (63-O2), Soorten per formulier (63-O3), Zelf aanmelden (63-O20), Programma en project (63-O8), Open source (63-O9) | Soort organisatie kiezen (C3), Organisatie opvoeren (C14); O8, O9 en O20 vervallen: dubbel, alleen de genoemde soorten zijn te kiezen |
| Uitleg per soort (63-O4) | Soort organisatie kiezen (C3); geen uitleg over wat niet te kiezen is, vervalt: dat geldt overal ([Teksten](../../specificaties/eisen/ux-formulier-richtlijnen.md#teksten)) |
| Community van alleen gemeenten (63-O5) | Organisatiegegevens invullen (C4) |
| Deelname los van de soort (63-O6), Gemeente aanbieder en afnemer (63-O7) | Organisatie opvoeren (C14), Deelname wijzigen (C15) |
| Verplichte gegevens (63-O10) | Organisatiegegevens invullen (C4), Organisatie opvoeren (C14) |
| Gemigreerde organisatie (63-O11) | Organisatiegegevens wijzigen (C16); de rest staat bij Data-migratie 30 |
| Organisatie-ID (63-O13), Geen KvK-nummer (63-O14), Organisatie- en persoonsgegevens apart (63-O15), Aanvullende vragen (63-O18, O19) | Organisatiegegevens invullen (C4) |
| Meer gebruikers later (63-O16), Wijziging van aanspreekpunt (63-O17) | Vervallen: dubbel met de accountkoppeling in het GIV-Gemeenten en met Toegangsbeveiliging 78 (O3, O20) |
| Aanbieder bij aanmelding (63-O21) | Soort organisatie kiezen (C3) |
| Alleen de functioneel beheerder voert gemeenten en samenwerkingen op (63-O22) | Soort organisatie kiezen (C3), Organisatie opvoeren (C14) |
| Weigeren bij een bestaande naam (63-O25), Zoeken in het naamveld (63-O26) | Organisatie zoeken (C2) |
| Bewaren na insturen (63-O27), E-mailadres bevestigen (63-O29), Ontvangen (63-O35), Ter beoordeling (63-O32), Na 7 dagen verwijderd (63-O39) | Aanmelding insturen (C5); de e-mail na goedkeuring: Aanmelding activeren (C11); niet bevestigd: Verstuurde uitnodigingen bekijken (C9); spam vervalt: dat geldt overal (Niet-functioneel 92) |
| Aanmelding inzien (63-O28) | Aanmelding bekijken (C6) |
| Stappen (63-O30), Intro (63-O33), Samenwerking via VNG (63-O36) | Aanmeldformulier openen (C1); O36 is dubbel met O33 |
| Niet verplichte velden en toelichting (63-O31) | Organisatiegegevens invullen (C4); *(niet verplicht)* vervalt: dat geldt overal ([Formulieropbouw](../../specificaties/eisen/ux-formulier-richtlijnen.md#formulieropbouw)) |
| Rechtsvormen (63-O34) | Soort organisatie kiezen (C3) |
| Aanmelder is contactpersoon (63-O37) | Organisatiegegevens invullen (C4), Aanmelding activeren (C11) |
| Statussen (64-O1) | Vervalt: de waarden staan in het GIV-Gemeenten; de overgangen in Aanmelding insturen (C5), Aanmelding activeren (C11) en Organisatie Inactief zetten (C27) |
| Alleen insturen met verplichte gegevens (64-O2) | Vervalt: dat geldt overal ([Validatie en foutmeldingen](../../specificaties/eisen/ux-formulier-richtlijnen.md#validatie-en-foutmeldingen)) |
| Insturen en bevestigen (64-O3) | Aanmelding insturen (C5); dubbel met 63-O32 |
| Actief en Inactief zetten (64-O4) | Organisatie Inactief zetten (C27) |
| Overzicht (64-O5), Opent met Ter beoordeling (64-O8) | Organisaties overzien (C7) |
| Werkvoorraad (64-O6), Wekelijkse e-mail (64-O7) | Werkvoorraad met aanmeldingen bekijken (C8) |
| Controle vóór activering (64-O9), Mogelijke dubbelen (64-O10), Wijzigen (64-O13) | Aanmelding beoordelen (C10); O9 is dubbel met O10 |
| Aanbieders beoordeeld (64-O11) | Vervalt: dubbel met Aanmelding beoordelen (C10) en Aanmelding activeren (C11) |
| Activeren (64-O12), Pas daarna zichtbaar (64-O20), Ter beoordeling niet zichtbaar (64-O21) | Aanmelding activeren (C11) |
| Samenvoegen met een bestaande organisatie (64-O13) | Aanmelding samenvoegen met een bestaande organisatie (C12) |
| Afwijzen (64-O14), Logging van een afwijzing (64-O15) | Aanmelding afwijzen (C13) |
| Verstuurde uitnodigingen (64-O24) | Verstuurde uitnodigingen bekijken (C9) |
| Verwijderen (64-O16, O17, O18, O19) | Organisatie verwijderen (C28) |
| Inactief zichtbaar voor (64-O22), Inactieve aanbieder in het landschap (64-O23) | Organisatie Inactief zetten (C27) |
| Samenvoegen met bestaande (65-O1), Samenvoegen tot nieuwe (65-O2) | Organisaties kiezen (C29); een nieuwe organisatie wordt eerst opgevoerd met Organisatie opvoeren (C14) (besluit van de redacteur) |
| Aanbod en gebruik mee (65-O3) | Resulterende organisatie bekijken (C32) |
| Ondersteuningsniveau van een koppeling (65-O4) | Ondersteuning van een koppeling bekijken (C35), Ondersteuningsniveau van een koppeling kiezen (C36) |
| Accounts mee en blijven inloggen (65-O5) | Inloggen (C34) |
| Overige relaties mee (65-O6) | Resulterende organisatie bekijken (C32); contactpersonen: Inloggen (C34); notities en interne documenten: Interne gegevens van een gebruik bekijken (C37) |
| Keuze van organisatiegegevens (65-O7) | Gegevens kiezen (C30) |
| Eén gebruik per applicatie (65-O8) | Gegevens kiezen (C30), Resulterende organisatie bekijken (C32) |
| Oude organisatie verdwijnt (65-O9) | Oude organisatie opzoeken (C33) |
| Ingangsdatum (65-O10) | Blijft staan tot de keuze over de herindeling |
| Waarschuwing met aantallen (65-O11) | Samenvoegen bevestigen (C31) |
| Alle soorten (66-O1), Deelname bij gemeente of samenwerking (66-O2), Werkwijze (66-O3), Contactpersoon is een account (66-O4), Sector impliciet (66-O5), Accounts aanmaken (66-O8) | Organisatie opvoeren (C14); O2 ook Deelname wijzigen (C15) |
| Gemeente wordt aanbieder (66-O6), Soort en ID blijven (66-O7) | Deelname wijzigen (C15) |
| Met de hand (66-O9), Vergelijken met het register (66-O10), Samenwerkingen (66-O11) | Signaal uit het register bekijken (C17) |
| Ingangsdatum van een wijziging (66-O12) | Blijft staan tot de keuze over de herindeling |
| Wie registreert (67-O1), Registratiebeheerder derde (67-O2), Open source community (67-O4) | Ontbrekende aanbieder registreren (C18) |
| Applicaties voor die aanbieder (67-O3) | Vervalt: staat bij Aanbod 10 (O1, O3) |
| Wie haar ziet (67-O5), Wie haar uitnodigt (67-O6) | Vervallen: alleen een verwijzing, naar Toegangsbeveiliging 79 en Aanbod 10 |
| Later zelf aanmelden (67-O7) | Aanmelding samenvoegen met een bestaande organisatie (C12) |
| Geen contactpersoon (67-O8) | Ontbrekende aanbieder registreren (C18), Aanmelding samenvoegen met een bestaande organisatie (C12) |
| Overzicht voor iedereen (68-O1), Selecteren (68-O2), Kolommen (68-O3), Elke soort (68-O4), Filter op soort (68-O9), Documenten en overeenkomsten (68-O10, O11, O12) | Aanbieders zoeken (C19); O2 ook Organisatiepagina bekijken (C26) |
| Contactgegevens per soort gebruiker (68-O5, O6, O7), Contactpersonen van de organisatie (68-O8) | Contactgegevens bekijken (C21) |
| Welke organisaties zichtbaar (68-O13) | Vervalt: alleen een verwijzing, naar 64 en Toegangsbeveiliging 79 |
| Overzicht (69-O1), Selecteren (69-O2), Rol (69-O3), Afnemers (69-O4), Filters (69-O5) | Afnemers zoeken (C20); O3 staat ook in de autorisatiematrix |
| Welke organisaties zichtbaar (69-O6) | Vervalt: alleen een verwijzing, naar 64 |
| Meer contactpersonen (70-O1), Aan applicaties koppelen (70-O2) | Contactpersonen aanwijzen (C24) |
| Account zonder naam (70-O3), Accountkoppeling ingetrokken (70-O4), Zichtbaarheid op het formulier (70-O11) | Vervallen: dubbel met Toegangsbeveiliging 78 (O21, O36, O37, O23) |
| Contactpersoon bij de applicatie (70-O5), Wie wat ziet (70-O6, O7) | Contactgegevens bekijken (C21) |
| Contactformulier (70-O8) | Contactformulier versturen (C22) |
| Aantal contactverzoeken (70-O9), Ongeldig e-mailadres (70-O10) | Contactverzoeken volgen (C23) |
| Korte en lange beschrijving (71-O1, O2, O3), Elke aanbieder (71-O9) | Organisatie beschrijven (C25) |
| Ondersteunende pagina's (71-O8) | Organisatie beschrijven (C25), Organisatiepagina bekijken (C26) |
| Tabbladen (71-O4), Koppelingen (71-O5), Samenwerkingen en communities (71-O7) | Organisatiepagina bekijken (C26) |
| Contactpersonen niet op de organisatiepagina (71-O6) | Contactgegevens bekijken (C21); dubbel met 71-O4 en 68-O8 |
| Geen KvK-nummer (71-O10) | Vervalt: dubbel met Organisatiegegevens invullen (C4) |
