# Organisaties samenvoegen (PvE 65)

Na een overname van een leverancier of een gemeentelijke herindeling voegt de functioneel beheerder organisaties samen, zodat niemand aanbod en gebruik opnieuw hoeft in te voeren. De *oude organisatie* gaat op in de *resulterende organisatie*.

## Acceptatiecriteria

Een criterium is de eis, voor bouwer en product owner. De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](testdatabase.md) en de labels uit [UX-teksten](../../specificaties/eisen/ux-teksten.md).

### 1. Organisaties samenvoegen (functioneel beheerder)

Dekt: Organisaties samenvoegen (PvE 65).

#### C1 Organisaties kiezen

De functioneel beheerder kiest een of meer oude organisaties, en of zij opgaan in een bestaande of in een nieuwe organisatie.

<dl><dd><small><em>Test</em>

- Nadia: open Leverancier Noord → Je kunt niet samenvoegen.
- Fatima: start een samenvoeging en kies Leverancier Zuid als oude organisatie → Zuid is gekozen.
- Fatima: bekijk waarin Zuid kan opgaan → Een bestaande of een nieuwe organisatie.
- Fatima: kies Leverancier Noord → Noord is gekozen.

</small>
</dd></dl>

#### C2 Gegevens kiezen

De functioneel beheerder kiest welke gegevens blijven:

- per organisatiegegeven;
- per applicatie, dienst of koppeling die meer dan een van de organisaties gebruikt: de gegevens van het gebruik.

<dl><dd><small><em>Test</em>

- Fatima: bekijk de gegevens waaruit je kiest → *Website* en *Algemeen e-mailadres* staan er van Noord en van Zuid.
- Fatima: kies de *Website* van Zuid → `www.zuid.example` is gekozen.
- Fatima: kies het *Algemeen e-mailadres* van Noord → `info@noord.example` is gekozen.
- Dubbel gebruik volgt met het geval Herindeling (aangehouden).

</small>
</dd></dl>

#### C3 Ingangsdatum kiezen

De functioneel beheerder kan de samenvoeging vooraf vastleggen met een ingangsdatum. Tot die datum blijven de organisaties ongewijzigd; op die datum worden zij samengevoegd.

<dl><dd><small><em>Test:</em> volgt met het geval Herindeling (aangehouden).</small></dd></dl>

#### C4 Samenvoegen bevestigen

De functioneel beheerder ziet eerst een waarschuwing met het aantal applicaties, gebruiken, accounts en koppelingen dat meegaat. Pas als hij bevestigt, voegt de catalogus samen of legt zij de samenvoeging vast.

<dl><dd><small><em>Test</em>

- Fatima: ga naar de waarschuwing → Er gaan 1 applicatie, geen eigen gebruik, 1 gebruiker en 2 koppelingen mee.
- Fatima: annuleer en zoek Leverancier Zuid → Zuid bestaat nog.
- Fatima: doorloop C1 en C2 opnieuw en bevestig → Je ziet dat Zuid is samengevoegd met Noord.

</small>
</dd></dl>

#### C5 Resulterende organisatie bekijken

Na het samenvoegen heeft de resulterende organisatie:

- de gekozen gegevens, en de deelname als aanbieder en afnemer van alle samengevoegde organisaties;
- het aanbod: software, diensten en de ondersteuning van koppelingen;
- het gebruik, met elke applicatie, dienst en koppeling één keer;
- de samenwerkingen, communities, documenten en overeenkomsten, ook de documenten en overeenkomsten van elk gebruik dat dubbel was;
- alle andere relaties: geen enkele verwijst nog naar de oude organisatie *(automatisch)*.

<dl><dd><small><em>Test</em>

- Fatima: open Leverancier Noord → *Website* is `www.zuid.example`, *Algemeen e-mailadres* is `info@noord.example`.
- Fatima: bekijk *Applicaties en systeemsoftware* → Zaaksysteem, Archiefpakket en Belastingsysteem.
- Fatima: bekijk *Diensten* → Hosting Noord en Implementatie Zuid.
- Fatima: bekijk *Ondersteunde koppelingen* → Koppelingen 1 en 2, elk één keer.
- Fatima: bekijk *Communities* en *Documenten* → Community Plein en Certificaat Zuid.

</small>
</dd></dl>

#### C6 Oude organisatie opzoeken

De oude organisatie is verdwenen uit de catalogus en is niet Inactief. Haar link opent de resulterende organisatie, en haar organisatie-ID verwijst ernaar *(ID: automatisch)*.

<dl><dd><small><em>Test</em>

- Fatima: zoek Leverancier Zuid → Zij is er niet, ook niet met *Registratiestatus* Inactief.
- Fatima: open de link naar Leverancier Zuid die je vóór het samenvoegen (C4) bewaarde → Leverancier Noord opent.

</small>
</dd></dl>

### 2. Verder werken na het samenvoegen (gebruikers van de oude organisatie)

Dekt: Organisaties samenvoegen (PvE 65), Altijd gekoppeld aan een organisatie (PvE 81).

#### C7 Inloggen

Een gebruiker van de oude organisatie logt in met hetzelfde e-mailadres, hetzelfde wachtwoord en dezelfde tweede factor. Zijn account hoort bij de resulterende organisatie, met dezelfde gebruikersrollen en als contactpersoon. Hoorde het al bij meer van de samengevoegde organisaties, dan ziet hij de resulterende organisatie één keer, met al zijn gebruikersrollen.

<dl><dd><small><em>Test</em>

- Zeno: log in zoals vóór het samenvoegen → Inloggen lukt.
- Zeno: bekijk *Organisaties* en *Rollen* → Alleen Leverancier Noord, met de rol Aanbod-beheerder.
- Zeno: bekijk *Contactpersoon voor* → Leverancier Noord en Belastingsysteem.
- Testrapport: een gebruiker die bij beide organisaties hoorde, ziet Noord één keer, met al zijn rollen.

</small>
</dd></dl>

#### C8 Ondersteuning van een koppeling bekijken

Gaven de samengevoegde aanbieders elk een ondersteuningsniveau voor dezelfde koppeling, dan toont de koppeling er één:

- waren de niveaus gelijk, dan blijft dat niveau, zonder keuze;
- waren zij verschillend, dan geldt voorlopig het laagste en krijgt de aanbod-beheerder een signaal in zijn werkvoorraad.

<dl><dd><small><em>Test</em>

- Zeno: open koppeling 1 → Onder *Ondersteuning door aanbieders* heeft Leverancier Noord het *Ondersteuningsniveau* Onderdeel van het product.
- Zeno: open koppeling 2 → Daar heeft Leverancier Noord het *Ondersteuningsniveau* Werkt nu.
- Zeno: open je werkvoorraad → Er is een signaal voor koppeling 2, niet voor koppeling 1.

</small>
</dd></dl>

#### C9 Ondersteuningsniveau van een koppeling kiezen

De aanbod-beheerder van de resulterende organisatie kiest welk van de verschillende niveaus blijft. De functioneel beheerder kan dat niet.

<dl><dd><small><em>Test</em>

- Fatima: open koppeling 2 → Je kunt het *Ondersteuningsniveau* van Leverancier Noord niet kiezen.
- Zeno: kies bij koppeling 2 het *Ondersteuningsniveau* Onderdeel van het product → De koppeling toont dat ondersteuningsniveau.
- Zeno: open je werkvoorraad → Het signaal is weg.

</small>
</dd></dl>

#### C10 Interne gegevens van een gebruik bekijken

De gebruik-beheerder van de resulterende organisatie ziet bij een gebruik de interne notities en de interne documenten van de oude organisaties, ook als het gebruik dubbel was.

<dl><dd><small><em>Test:</em> volgt met het geval Herindeling (aangehouden).</small></dd></dl>

## Bij dit voorstel

Voor de product owner; vervalt na akkoord. Voorstel van 2026-12-16 bij de [specificatie](../../specificaties/eisen/organisatie.md#65-organisaties-samenvoegen), met de besluiten over de [testbevindingen](../../testbevindingen/organisatie-testronde-1-feedback.md) van die dag: 1 eis, van 11 naar 10 criteria in 2 clusters, met testregels voor het geval Overname (proef); het geval Herindeling is aangehouden. De codes A1–A10 heten nu C1–C10, omdat de testers *65-A1* al voor andere criteria gebruiken.

**Al bij de product owner**

[Hoe het gebruik bij een herindeling overgaat](../../testbevindingen/organisatie-testronde-1-feedback.md#hoe-gaat-het-gebruik-bij-een-herindeling-over-naar-de-nieuwe-gemeente): vooraf overnemen (werkwijze A) of samenvoegen op de ingangsdatum (werkwijze B). Dit voorstel volgt de huidige eis, die op B lijkt. Na de keuze wijzigen Ingangsdatum kiezen (C3) en het testgeval Herindeling. Bij A komen er criteria bij voor het aanvinken en overnemen; bij B vervalt voor een herindeling de keuze bij dubbel gebruik in Gegevens kiezen (C2).

**Vragen die de bouw blokkeren**

1. **Interne gegevens bij dubbel gebruik (C10).** Een gebruik heeft één interne notitie en één IBP-risicoanalyse. Wat blijft er als twee gebruiken één worden? De functioneel beheerder mag deze gegevens niet zien (PvE 79) en kan dus niet kiezen.
   - Advies: alles gaat mee, bij elk samenvoegen van gemeenten of samenwerkingen. De notities komen onder elkaar, met de naam van de oude organisatie; de gebruik-beheerder ruimt op.
2. **Welke organisaties samen mogen (C1).** Mag een gemeente opgaan in een leverancier, of een organisatie in een die Inactief is? Dan kan het gebruik niet mee (GIV-Gemeenten, R1), of verliezen gebruikers hun rechten.
   - Advies: nee. Alleen organisaties van dezelfde soort, en de resulterende organisatie is Actief.
3. **Samenvoegen tot een nieuwe organisatie (C1, C2).** Moet je tijdens het samenvoegen een nieuwe organisatie kunnen maken? VNG kan haar ook eerst opvoeren (PvE 66).
   - Advies: nee, eerst opvoeren en dan samenvoegen. Dat scheelt een tweede formulier.
4. **Wie iets registreerde (C5).** Wie staat als registrerende organisatie bij software, diensten en koppelingen van de oude organisatie? Volgens het GIV-Gemeenten verandert dat nooit, maar de oude organisatie verdwijnt.
   - Advies: de resulterende organisatie, als uitzondering in het GIV-Gemeenten.

**Vragen waarbij de bouw met het advies verder kan**

5. **Een vastgelegde samenvoeging (C3).** Kan de functioneel beheerder haar tot de ingangsdatum wijzigen of annuleren, en gaat zij daarna vanzelf in? En wat blijft er bij dubbel gebruik dat intussen ontstaat?
   - Advies: ja, op beide. Bij nieuw dubbel gebruik blijven de laatst gewijzigde gegevens.
6. **Bericht aan gebruikers (C7).** Krijgen de gebruikers van de oude organisatie bericht? De eis noemt het niet; bij het samenvoegen van applicaties (PvE 9) krijgen afnemers wel een melding.
   - Advies: ja, per e-mail, zodat zij weten waarom zij bij een andere organisatie horen.
7. **Dubbele gegevens zonder keuze (C7, C8).** Wat blijft er als bij een gelijk ondersteuningsniveau de bevestigingsdatum en toelichting verschillen, of als een gebruiker bij beide organisaties een andere functie had?
   - Advies: de meest recente datum met haar toelichting, en de functie bij de resulterende organisatie.
8. **Wat telt als gebruik in de waarschuwing (C4).** Telt bij een leverancier het gebruik van haar applicaties door afnemers, of alleen haar eigen gebruik? Dat laatste heeft zij niet.
   - Advies: toon beide apart. Het eerste zegt hoeveel afnemers het samenvoegen merken.

**Aangevuld uit andere eisen en het GIV-Gemeenten**

| Aanvulling | Bron |
|---|---|
| Eerst de waarschuwing, dan de bevestiging: Samenvoegen bevestigen (C4) | [Vormgeving en componenten](../../specificaties/eisen/ux-vormgeving.md), *Ingrijpende handelingen*, noemt samenvoegen als voorbeeld |
| De deelname van alle samengevoegde organisaties: Resulterende organisatie bekijken (C5) | [GIV-Gemeenten, Organisatie](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#organisatie): alleen een aanbieder heeft aanbod, alleen een afnemer gebruik |
| Ook een dubbel gebruikte dienst of koppeling wordt één gebruik: Gegevens kiezen (C2), Resulterende organisatie bekijken (C5) | [GIV-Gemeenten, Gebruik](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#gebruik): één gebruik per applicatie, dienst of koppeling |
| Documenten en overeenkomsten gaan ook bij een overname mee: Resulterende organisatie bekijken (C5) | [GIV-Gemeenten, Documentatie](../../specificaties/informatiemodel%20en%20begrippen/giv-gemeenten.md#documentatie): beide zijn relaties van een organisatie |
| Een account dat bij meer van de organisaties hoorde, krijgt één accountkoppeling met alle gebruikersrollen: Inloggen (C7) | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten): een accountkoppeling heeft een of meer gebruikersrollen |

**Getoetst aan**

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: regels en relaties van Organisatie, Aanbod, Gebruik, Documentatie en Toegangsbeveiliging | Vragen 1, 2, 3, 4 en 7; vier aanvullingen |
| Eisen die naar samenvoegen verwijzen: Aanmeldingen beoordelen en activeren (PvE 64), Organisaties opvoeren (PvE 66), Altijd gekoppeld aan een organisatie (PvE 81), PvE 9 | Vragen 2, 3 en 6; het samenvoegen van een aanmelding (PvE 64) staat al in de [todo](../../todo.md) |
| Autorisatiematrix (PvE 79) | Vraag 1 |
| Gebruikersvriendelijkheid (PvE 88), logging (PvE 90), API (PvE 104–107), data-migratie (PvE 30) | Eén aanvulling; logging en data-migratie sluiten aan; een oud organisatie-ID in de API staat al in de [todo](../../todo.md) |
| Testbevindingen van 2026-12-14 (PvE 65) | Verwerkt: de aantallen in Samenvoegen bevestigen (C4), het wachtwoord in Inloggen (C7). Werken vóór de ingangsdatum wacht op de werkwijze bij een herindeling |

**Van oud naar nieuw**

| Oud | Nieuw |
|---|---|
| Samenvoegen met bestaande (65-O1), Samenvoegen tot nieuwe (65-O2) | Organisaties kiezen (C1) |
| Aanbod en gebruik mee (65-O3) | Resulterende organisatie bekijken (C5) |
| Ondersteuningsniveau van een koppeling (65-O4) | Ondersteuning van een koppeling bekijken (C8), Ondersteuningsniveau van een koppeling kiezen (C9) |
| Accounts mee en blijven inloggen (65-O5) | Inloggen (C7) |
| Overige relaties mee (65-O6) | Resulterende organisatie bekijken (C5); contactpersonen: Inloggen (C7); notities en interne documenten: Interne gegevens van een gebruik bekijken (C10) |
| Keuze van organisatiegegevens (65-O7) | Gegevens kiezen (C2) |
| Eén gebruik per applicatie (65-O8) | Gegevens kiezen (C2), Resulterende organisatie bekijken (C5) |
| Oude organisatie verdwijnt (65-O9) | Oude organisatie opzoeken (C6) |
| Ingangsdatum (65-O10) | Ingangsdatum kiezen (C3); het signaal van een herindeling vervalt hier, want dat staat bij Organisaties opvoeren (PvE 66) |
| Waarschuwing met aantallen (65-O11) | Samenvoegen bevestigen (C4) |
