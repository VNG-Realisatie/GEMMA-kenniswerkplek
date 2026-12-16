# Toegangsbeveiliging (PvE 78–85)

De beheerder van een organisatie geeft collega's zelf toegang, met rollen die bij zijn organisatie passen, en trekt ze direct weer in; VNG fiatteert alleen het eerste beheeraccount. Een gebruiker werkt steeds namens één actieve organisatie, en een aanbieder ziet de applicatielandschappen van gemeenten en samenwerkingen niet.

## PvE-eisen en wensen

De eisen van het pakket, en de wensen buiten het pakket waarop een criterium steunt. Het advies geldt voor de hele specificatie, zoals in [Organisatie](organisatie.md#pve-eisen-en-wensen).

| PvE | Titel | Prioriteit | Clusters | Advies bij een wens |
|---|---|---|---|---|
| 78 | Collega's toegang geven | Eis | 1, 5, 6 | |
| 79 | Gebruikersrollen en rechten | Eis | 1, 4 | |
| 80 | Het eerste beheeraccount | Eis | 3, 5 | |
| 81 | Altijd gekoppeld aan een organisatie | Eis | 1, 4, 5 | |
| 82 | Toegang vragen bij een bestaande organisatie | Eis | 2 | |
| 83 | Meerdere organisaties met één account | Eis | 4 | |
| 84 | Afscherming voor aanbieders | Eis | 4 | |
| 85 | Voordoen als een ander account | Wens | 7 | Los te trekken met reparatie: de rij *Impersonatie* in de autorisatiematrix vervalt |
| Aanbod 16 | Diensten bij een applicatie | Wens (advies: Eis) | C4, C20 | Verweven: zie [Organisatie](organisatie.md#pve-eisen-en-wensen) |
| Niet-functioneel 90 | Logging van activiteiten | Wens (advies: Eis) | C14, C25, C26 | Verweven: de logging van rechten (78) is een deel van de audit-logging en heeft daar haar bewaartermijn en bescherming; het wisselen van actieve organisatie wordt alleen daar vastgelegd |
| Beheren content en configuratie 26 | Beginschermen per rol | Wens | C9 | Los te trekken met reparatie, zoals bij [Organisatie](organisatie.md#pve-eisen-en-wensen): de werkvoorraad van de beheerder blijft eis (82) |

De overige wensen zijn los te trekken: geen criterium van dit pakket steunt erop. De autorisatiematrix in 79 heeft rijen voor wensen (Aanbod 20, Gebruik 45); die vervallen met de wens.

## Acceptatiecriteria

Een criterium is de eis, voor bouwer en product owner. De kleine, ingesprongen tekst eronder is voor de tester: per regel wie test, wat je doet → wat je ziet, met de gegevens uit de [testdatabase](../../specificaties/testdatabase/testdatabase.md) en de labels uit [UX-teksten](../../specificaties/eisen/ux-teksten.md). De testregels volgen elkaar op: wat een eerdere regel wijzigde, geldt in de volgende.

De autorisatiematrix en de tabel *Wie ziet welk aanbod* blijven in 79, met de begrippen *eigen organisatie*, *eigen aanbod*, *alles* en *interne gegevens*. Elk pakket test de regels van de matrix bij zijn eigen eisen; hier staan alleen de regels die geen ander pakket test.

### 1. Collega's toegang geven (beheerder; PvE 78, 79, 81)

Dekt: Collega's toegang geven (PvE 78), Gebruikersrollen en rechten (PvE 79), Altijd gekoppeld aan een organisatie (PvE 81).

De beheerder van een organisatie is een aanbod-beheerder of gebruik-beheerder; er is geen aparte rol. De organisatie is zelf verantwoordelijk voor de continuïteit van het beheer, en bepaalt zelf of bestaande rechten worden aangepast of ingetrokken.

#### C1 Gebruiker toevoegen

De beheerder voegt een gebruiker toe aan de eigen organisatie, zonder VNG:

- hij vult het e-mailadres in, dat de gebruikersnaam is, en kiest een of meer rollen;
- als hij wil, vult hij de naam in; heeft het e-mailadres al een account, dan blijft de naam die de gebruiker zelf vastlegde, en ziet de beheerder die na het toevoegen;
- te kiezen zijn alleen de rollen die passen bij de deelname van de organisatie: aanbod-beheerder bij een aanbieder, gebruik-beheerder en gebruik-raadpleger bij een afnemer;
- functioneel beheerder en VNG-raadpleger kiest alleen een functioneel beheerder, en alleen bij VNG;
- heeft het e-mailadres nog geen account, dan maakt de catalogus er een aan, met de accountstatus Uitgenodigd, en krijgt de gebruiker een uitnodiging met een activatielink die 7 dagen geldig is, zonder wachtwoord;
- heeft het e-mailadres al een account, dan krijgt dat account een accountkoppeling met de organisatie, geen tweede account, en krijgt de gebruiker alleen een melding.

Een rol bestaat alleen in een accountkoppeling, en een beheerder beheert alleen de accountkoppelingen met de eigen organisatie. Een organisatie kan meer beheerders hebben.

<dl><dd><small><em>Test</em>

- Pieter: open *Gebruikers* van Gemeente Oost en voeg een gebruiker toe → Bij *Rollen* alleen Gebruik-beheerder en Gebruik-raadpleger.
- Daan: voeg een gebruiker toe aan Gemeente Dal → Bij *Rollen* Aanbod-beheerder, Gebruik-beheerder en Gebruik-raadpleger.
- Fatima: voeg een gebruiker toe aan VNG → Bij *Rollen* ook Functioneel beheerder en VNG-raadpleger.
- Pieter: voeg `lotte@test.example` toe met de rol Gebruik-raadpleger, zonder naam → Lotte staat bij *Gebruikers*, met *Status van het account* Uitgenodigd.
- Bezoeker: open de mailbox van Lotte → Een uitnodiging met een activatielink, zonder wachtwoord.
- Pieter: voeg `joost@test.example` toe met de rol Gebruik-beheerder → Joost Dijk staat bij *Gebruikers*, met *Status van het account* Actief.
- Bezoeker: open de mailbox van Joost → Een melding dat hij aan Gemeente Oost is gekoppeld, geen uitnodiging.
- Ria: zoek bij Gemeente Oost een manier om een gebruiker toe te voegen → Die is er niet.
- Testrapport: bij een bekend e-mailadres ontstaat geen tweede account.

</small>
</dd></dl>

#### C2 Account activeren

De nieuwe gebruiker activeert zijn account met de link uit de uitnodiging:

- hij stelt een wachtwoord en een tweede factor in;
- de accountstatus wordt Actief;
- is de link verlopen, dan kan hij niet activeren, en kan de beheerder hem opnieuw uitnodigen.

<dl><dd><small><em>Test</em>

- Bezoeker: open de activatielink in de mailbox van Lotte en stel een wachtwoord en een tweede factor in → Je bent ingelogd bij Gemeente Oost.
- Pieter: open Lotte bij *Gebruikers* → *Status van het account* Actief.
- Bezoeker: open de activatielink in de mailbox van Tom → De link is verlopen.
- Wim: nodig Tom Wit opnieuw uit → In de mailbox van Tom staat een nieuwe uitnodiging.

</small>
</dd></dl>

#### C3 Gebruikers van de eigen organisatie bekijken

De beheerder ziet de gebruikers van de eigen organisatie, met per gebruiker:

- de naam, het e-mailadres, de rollen en de accountstatus;
- de laatste inlog van het account;
- de laatste activiteit voor de eigen organisatie: wanneer de gebruiker het laatst met haar als actieve organisatie werkte.

Een account dat nergens contactpersoon voor is, ziet niemand buiten de eigen organisatie. Langdurige inactiviteit trekt geen rechten in *(automatisch)*.

<dl><dd><small><em>Test</em>

- Pieter: bekijk *Gebruikers* van Gemeente Oost → Ria, Lotte en Joost, elk met rollen, status, laatste inlog en laatste activiteit; bij Joost wel een laatste inlog, maar geen laatste activiteit.
- Wim: bekijk *Gebruikers* van Gemeente West → Wim en Tom, niet Lotte.
- Vera: open Gemeente Oost → Bij *Contactpersonen organisatie* Pieter Bakker; Lotte en Joost staan er niet.
- Testrapport: een account dat lang niet inlogde, houdt zijn rollen.

</small>
</dd></dl>

#### C4 Contactpersoon kiezen

De beheerder kiest de contactpersonen van de eigen organisatie, een aanbod-beheerder die van haar applicaties en diensten *(wens: Aanbod 16)*, een gebruik-beheerder die van haar gebruiken:

- te kiezen zijn alleen accounts die aan de eigen organisatie gekoppeld zijn en een voornaam en achternaam hebben;
- bij elke contactpersoon zegt het formulier voor wie hij zichtbaar is: bij een aanbieder dat zijn naam publiek is en zijn contactgegevens gedeeld worden met gemeenten, samenwerkingen en VNG; bij een organisatie die alleen afnemer is, en bij een gebruik, dat hij gedeeld wordt met andere gemeenten en samenwerkingen;
- de laatste contactpersoon van een organisatie haalt hij niet weg zonder een opvolger te kiezen.

<dl><dd><small><em>Test</em>

- Pieter: zoek Lotte bij *Contactpersonen organisatie* van Gemeente Oost → Zij is niet te kiezen.
- Pieter: kies Ria Prins bij *Contactpersonen organisatie* → Ria staat erbij, met de tekst dat zij gedeeld wordt met andere gemeenten en samenwerkingen.
- Pieter: kies Ria bij *Contactpersonen afnemer* van het gebruik van koppeling 3 → Ria staat erbij.
- Pieter: haal jezelf weg bij *Contactpersonen organisatie* → Alleen Ria blijft over.
- Pieter: haal Ria weg bij *Contactpersonen organisatie* → Dat kan pas als je een opvolger kiest; annuleer.

</small>
</dd></dl>

#### C5 Functie vastleggen

De gebruiker zelf of de beheerder van de organisatie legt de functie van een gebruiker bij die organisatie vast:

- niet verplicht;
- per organisatie een eigen functie.

<dl><dd><small><em>Test</em>

- Pieter: vul bij Ria *Functie* Adviseur in → De functie staat bij Ria, bij Gemeente Oost.
- Vera: open Gemeente Oost → Ria Prins, met Adviseur en haar e-mailadres.

</small>
</dd></dl>

#### C6 Eigen gegevens wijzigen

De gebruiker wijzigt zijn eigen naam, e-mailadres en telefoonnummer:

- een nieuw e-mailadres geldt pas na bevestiging via een e-mail naar dat adres;
- wie contactpersoon is, maakt zijn voornaam en achternaam niet leeg;
- een beheerder wijzigt deze gegevens niet; hij wijzigt bij de eigen organisatie alleen de accountkoppeling, de rollen en de functie.

<dl><dd><small><em>Test</em>

- Ria: maak je *Achternaam* leeg en sla op → Een foutmelding: een contactpersoon heeft een achternaam.
- Ria: wijzig je *E-mailadres* → Je ziet dat het nieuwe adres pas geldt na bevestiging; het oude staat er nog.
- Pieter: open Ria bij *Gebruikers* → Naam en e-mailadres zijn niet te wijzigen, *Rollen* en *Functie* wel.

</small>
</dd></dl>

#### C7 Rollen wijzigen

De beheerder kent een gebruiker van de eigen organisatie een rol toe of trekt er een in:

- het intrekken werkt direct, ook in een sessie die al loopt: vanaf dat moment kan de gebruiker niets meer waarvoor die rol nodig was;
- de andere rollen van de gebruiker, en zijn accountkoppelingen met andere organisaties, blijven;
- de laatste beheerdersrol van een organisatie trekt niemand in.

<dl><dd><small><em>Test</em>

- Pieter: geef Ria ook de rol Gebruik-beheerder → Ria heeft beide rollen.
- Ria: open het gebruik van Zaaksysteem om te wijzigen → Dat kan.
- Pieter: trek bij Ria Gebruik-beheerder in, terwijl Ria het gebruik nog open heeft → Ria heeft alleen Gebruik-raadpleger.
- Ria: sla de wijziging op → Dat kan niet meer; je kunt het gebruik nog bekijken.
- Wim: trek bij Samenwerking Ring je eigen rol Gebruik-beheerder in → Dat kan niet: Ring heeft geen andere beheerder.

</small>
</dd></dl>

### 2. Toegang vragen (aanvrager en beheerder; PvE 82)

Dekt: Toegang vragen bij een bestaande organisatie (PvE 82).

Een nieuwe gebruiker kan zijn beheerder ook buiten de catalogus om vragen hem toe te voegen; dat is Gebruiker toevoegen (C1).

#### C8 Toegang vragen

Een bezoeker vraagt met een publiek formulier toegang bij een organisatie in de catalogus:

- boven het formulier staan de stappen: invullen en versturen, het e-mailadres bevestigen, de controle door een beheerder, en na goedkeuring toegang;
- hij kiest een organisatie en vult zijn naam en e-mailadres in, alle drie verplicht;
- te kiezen zijn de organisaties die Actief zijn, met alleen hun naam, ook gemeenten en samenwerkingen; niet de aanbieders waarvan een derde of VNG de gegevens bijhoudt;
- als hij wil, geeft hij een toelichting voor de beheerder;
- het formulier toont geen contactgegevens van de organisatie of haar beheerders;
- hij krijgt een bevestigingsmail; pas na de bevestiging gaat de aanvraag naar de beheerders;
- het formulier maakt geen account aan, en een aanvraag geeft geen toegang.

<dl><dd><small><em>Test</em>

- Bezoeker: open het formulier om toegang te vragen → Boven het formulier de vier stappen; nergens contactgegevens van een organisatie.
- Bezoeker: typ Oost bij de organisatie → Gemeente Oost.
- Bezoeker: typ Ver bij de organisatie → Leverancier Ver verschijnt niet.
- Bezoeker: vraag als Eva Bos, `eva@test.example`, toegang bij Gemeente Oost, met een toelichting → Je ziet dat de aanvraag is ontvangen en dat je je e-mailadres moet bevestigen.
- Pieter: open de werkvoorraad → Geen aanvraag van Eva.

</small>
</dd></dl>

#### C9 Aanvraag ontvangen

Na de bevestiging ontvangen alle beheerders van de organisatie de aanvraag:

- zij staat in hun werkvoorraad, met de toelichting;
- zij krijgen een e-mail, tenzij een beheerder die e-mail voor zichzelf heeft uitgezet; de aanvraag blijft dan in zijn werkvoorraad;
- heeft de organisatie geen beheerder, dan ontvangt de functioneel beheerder haar.

<dl><dd><small><em>Test</em>

- Pieter: zet de e-mail bij aanvragen voor jezelf uit → De instelling staat uit.
- Bezoeker: bevestig het e-mailadres met de mail in de mailbox van Eva → Je ziet dat een beheerder de aanvraag beoordeelt.
- Bezoeker: open de mailbox van Joost en die van Pieter → Joost heeft een e-mail over de aanvraag, Pieter niet.
- Pieter: open de werkvoorraad → De aanvraag van Eva, met haar toelichting.
- Testrapport: een aanvraag bij een organisatie zonder beheerder komt bij de functioneel beheerder.

</small>
</dd></dl>

#### C10 Aanvraag goedkeuren

Een beheerder keurt de aanvraag goed:

- hij kiest de rollen, zoals bij Gebruiker toevoegen (C1), en de aanvrager krijgt een uitnodiging of, met een bestaand account, een melding;
- de aanvraag verdwijnt uit de werkvoorraad van alle beheerders;
- een bestaand account houdt zijn rechten bij andere organisaties, ook zolang de aanvraag wacht.

<dl><dd><small><em>Test</em>

- Pieter: keur de aanvraag van Eva goed met de rol Gebruik-raadpleger → Eva Bos staat bij *Gebruikers*, met *Status van het account* Uitgenodigd.
- Bezoeker: open de mailbox van Eva → Een uitnodiging.
- Joost: wissel naar Gemeente Oost en open de werkvoorraad → De aanvraag van Eva staat er niet meer.
- Bezoeker: vraag als Sanne Berg, `sanne@test.example`, toegang bij Gemeente West en bevestig → Je ziet dat een beheerder de aanvraag beoordeelt.
- Sanne: log in → Je werkt voor Leverancier Noord zoals eerst; Gemeente West staat niet in de organisatiekiezer.

</small>
</dd></dl>

#### C11 Aanvraag afwijzen

Een beheerder wijst de aanvraag af:

- met een toelichting, die verplicht is;
- de aanvrager krijgt de toelichting per e-mail;
- de catalogus verwijdert de aanvraag met de persoonsgegevens;
- een aanvraag die niet binnen 7 dagen is bevestigd, verwijdert de catalogus ook *(automatisch)*.

<dl><dd><small><em>Test</em>

- Wim: wijs de aanvraag van Sanne af met een toelichting → De aanvraag staat niet meer in je werkvoorraad.
- Bezoeker: open de mailbox van Sanne → Een e-mail met de toelichting.
- Testrapport: een aanvraag die 7 dagen niet is bevestigd, is verwijderd.

</small>
</dd></dl>

### 3. Het eerste beheeraccount (functioneel beheerder; PvE 80)

Dekt: Het eerste beheeraccount (PvE 80).

Het eerste beheeraccount van een aangemelde organisatie is dat van de aanmelder, van een opgevoerde organisatie dat van haar contactpersoon (Organisatie, voorstel van 2026-12-16).

#### C12 Domein controleren

Voordat een account het eerste beheeraccount van een organisatie wordt, controleert de functioneel beheerder het domein:

- de catalogus toont hem of het domein van het e-mailadres gelijk is aan dat van de website van de organisatie;
- wijkt het af, dan kan hij het account toch beheerdersrechten geven, maar pas als hij een reden heeft ingevuld, die verplicht is; de reden komt in de logging van rechten;
- een account krijgt beheerdersrechten nooit vanzelf, ook niet bij een gelijk domein; pas na zijn activering of fiattering.

Dat geldt bij het activeren van een aanmelding, bij het opvoeren van een organisatie en bij een beheerder die hij aanwijst voor een organisatie zonder beheerder.

<dl><dd><small><em>Test</em>

- Fatima: open de aanmelding van Leverancier Nieuw → Het domein van `nora@test.example` wijkt af van `www.nieuw.example`.
- Fatima: activeer Leverancier Nieuw zonder reden → Dat kan niet: de reden is verplicht.
- Fatima: vul een reden in en activeer → Leverancier Nieuw heeft *Registratiestatus* Actief.
- Testrapport: bij een gelijk domein geen signaal, en zonder activering geen beheerdersrechten.

</small>
</dd></dl>

#### C13 Organisatie aanmelden met een bestaand account

Wie al een account heeft, meldt nog een organisatie aan met hetzelfde e-mailadres:

- het aanmeldformulier accepteert het adres en zegt niet dat het bekend is;
- bij het activeren krijgt het bestaande account de accountkoppeling met de nieuwe organisatie, en de aanmelder een melding in plaats van een uitnodiging.

<dl><dd><small><em>Test</em>

- Bezoeker: meld Community Haven aan met `www.haven.example`, `info@haven.example` en het e-mailadres van Ria, en bevestig → Geen melding dat het adres bekend is.
- Fatima: activeer Community Haven, met een reden voor het domein → *Registratiestatus* Actief.
- Bezoeker: open de mailbox van Ria → Een melding van de nieuwe organisatie, geen uitnodiging.
- Ria: log in en open de organisatiekiezer → Gemeente Oost als Gebruik-raadpleger en Community Haven als Aanbod-beheerder.

</small>
</dd></dl>

### 4. Werken voor meer organisaties (gebruiker; PvE 79, 81, 83, 84)

Dekt: Meerdere organisaties met één account (PvE 83), Afscherming voor aanbieders (PvE 84), Gebruikersrollen en rechten (PvE 79), Altijd gekoppeld aan een organisatie (PvE 81).

#### C14 Actieve organisatie kiezen

Een gebruiker met meer accountkoppelingen kiest namens welke organisatie hij werkt:

- na het inloggen is de organisatie actief waarmee hij het laatst werkte;
- de naam van de actieve organisatie staat op elk scherm in de kopregel;
- de organisatiekiezer toont alleen de organisaties waaraan zijn account gekoppeld is en die Actief zijn, met zijn rol bij elk;
- wisselen kost hoogstens twee handelingen, zonder opnieuw in te loggen;
- heeft hij niet-opgeslagen wijzigingen, dan vraagt de catalogus eerst wat daarmee moet;
- het wisselen wordt vastgelegd *(automatisch; wens: Niet-functioneel 90)*.

<dl><dd><small><em>Test</em>

- Wim: log in → In de kopregel de organisatie waarmee je het laatst werkte.
- Wim: open de organisatiekiezer → Gemeente West en Samenwerking Ring, elk met Gebruik-beheerder.
- Wim: wijzig als Gemeente West de gebruiksstatus van Burgerloket zonder op te slaan, en kies Samenwerking Ring → De catalogus vraagt eerst wat er met de wijziging moet.
- Wim: verwerp de wijziging → In de kopregel Samenwerking Ring, met het applicatieoverzicht van Ring.

</small>
</dd></dl>

#### C15 Werken namens de actieve organisatie

De gebruiker werkt namens de actieve organisatie:

- een wijziging geldt alleen voor die organisatie;
- hij heeft de rechten van al zijn rollen bij die organisatie samen, per regel van de autorisatiematrix de ruimste;
- zijn rollen bij andere organisaties gelden niet, en wisselen geeft geen extra rechten.

<dl><dd><small><em>Test</em>

- Wim: registreer als Samenwerking Ring een gebruik van Zaaksysteem → Het staat in het applicatieoverzicht van Ring, niet in dat van West.
- Daan: wijzig de omschrijving van Servicebus en registreer een gebruik van Archiefpakket → Beide worden opgeslagen.
- Ria: wissel naar Gemeente Oost en open het gebruik van Zaaksysteem → Je kunt het bekijken, niet wijzigen.

</small>
</dd></dl>

#### C16 Gebruik van andere organisaties bekijken

Wat een gebruiker van het gebruik van andere organisaties ziet, volgt de soort van de actieve organisatie:

- namens een gemeente, samenwerking of VNG ziet hij de applicatielandschappen en koppelingen van gemeenten en samenwerkingen, ook als zijn organisatie ook aanbieder is;
- namens een leverancier of community ziet hij ze niet, ook niet als zijn account ook aan een gemeente gekoppeld is, of zijn organisatie lid is van een community met gemeenten;
- bij het applicatieoverzicht van een andere organisatie staat duidelijk van wie de gegevens zijn, en dat hij ze niet namens haar bewerkt.

<dl><dd><small><em>Test</em>

- Ria: kies Community Haven en open het applicatieoverzicht van Gemeente West → Het is niet te openen; zoeken in het gebruik geeft niets.
- Ria: wissel naar Gemeente Oost en open het applicatieoverzicht van Gemeente West → Je ziet het, met erboven dat het van Gemeente West is en dat je het niet namens West bewerkt.
- Daan: open het applicatieoverzicht van Gemeente West → Je ziet het.

</small>
</dd></dl>

#### C17 Afnemers van het eigen aanbod bekijken

Een aanbieder ziet bij zijn eigen applicaties en diensten wie ze gebruikt, en niet meer:

- per applicatie en dienst het aantal afnemers, en na een klik hun namen;
- verder niets van hun applicatielandschap;
- bij een koppeling met zijn applicatie het aantal afnemers, niet hun namen, behalve van de afnemers aan wie hij het gebruik zelf voorstelde;
- niet welke organisatie zijn aanbod registreerde, ook niet nadat hij het in beheer nam.

<dl><dd><small><em>Test</em>

- Joost: kies Leverancier Zuid en open Belastingsysteem → 2 afnemers.
- Joost: klik op het aantal → Gemeente Oost en Samenwerking Ring, zonder hun andere applicaties.
- Joost: open koppeling 1 → 1 afnemer, zonder naam.

</small>
</dd></dl>

#### C18 Aanbod bekijken

Wie aanbod ziet, hangt af van wie de gegevens bijhoudt (de tabel *Wie ziet welk aanbod* in 79):

- aanbod waarvan de aanbieder de gegevens bijhoudt, is publiek;
- wat afnemers en derden registreren, en wat VNG bijhoudt, ziet een bezoeker niet, een aanbieder alleen als het over zijn eigen aanbod gaat, en een afnemer en VNG wel;
- een koppeling die alleen in gebruik is, ziet een aanbieder alleen als zij een applicatie of intermediair van hem raakt;
- onvolledig aanbod dat een aanbieder via de API registreerde, ziet alleen hijzelf, tot het is aangevuld; gemigreerd aanbod van de aanbieder blijft publiek, ook als het onvolledig is.

Dat geldt ook voor zoekresultaten, filters, exports en API's.

<dl><dd><small><em>Test</em>

- Bezoeker: open Zaaksysteem → Koppelingen 1 en 2, niet koppeling 3.
- Sanne: open Zaaksysteem → Ook koppeling 3.
- Joost: kies Leverancier Zuid en zoek de koppelingen met Zaaksysteem → Koppelingen 1 en 2, niet koppeling 3.
- Testrapport: dezelfde regels in zoekresultaten, filters, exports en API's.

</small>
</dd></dl>

#### C19 Inloggen bij een inactieve organisatie

Een accountkoppeling met een organisatie die Inactief is, geeft geen rechten:

- de accountkoppeling en haar rollen blijven bewaard;
- wordt de organisatie weer Actief, dan gelden ze weer;
- wie alleen accountkoppelingen met inactieve organisaties heeft, ziet na het inloggen een melding met het contactadres van VNG, en verder wat een bezoeker ziet.

<dl><dd><small><em>Test</em>

- Otto: log in → Je ziet dat Leverancier Oud inactief is, met het contactadres van VNG; je kunt niets wijzigen.
- Fatima: zet Leverancier Oud op Actief → *Registratiestatus* Actief.
- Otto: log opnieuw in → Leverancier Oud in de kopregel, met de rol Aanbod-beheerder.

</small>
</dd></dl>

### 5. Rechten intrekken en accounts verwijderen (beheerder, functioneel beheerder, gebruiker; PvE 78, 80, 81)

Dekt: Collega's toegang geven (PvE 78), Altijd gekoppeld aan een organisatie (PvE 81), Het eerste beheeraccount (PvE 80).

Een accountkoppeling intrekken is een andere handeling dan een account blokkeren of verwijderen.

#### C20 Accountkoppeling intrekken

De beheerder trekt de accountkoppeling van een gebruiker met de eigen organisatie in:

- vooraf noemt een waarschuwing waarvoor het account bij deze organisatie contactpersoon is: de organisatie, applicaties, diensten *(wens: Aanbod 16)* en gebruiken;
- is het de laatste contactpersoon van de organisatie, dan kiest hij eerst een opvolger;
- is het de laatste accountkoppeling van het account, dan zegt de waarschuwing dat het account wordt verwijderd;
- na bevestiging vervallen de koppeling, de rollen en de rollen als contactpersoon, direct, ook in een sessie die al loopt;
- wat daardoor zonder contactpersoon is, blijft zonder contactpersoon; er is geen terugval;
- de accountkoppelingen met andere organisaties blijven, met hun rollen.

De accountkoppeling van de laatste beheerder van een organisatie trekt niemand in.

<dl><dd><small><em>Test</em>

- Pieter: trek de accountkoppeling van Joost in → Een waarschuwing zonder rollen als contactpersoon; na bevestiging staat Joost niet meer bij *Gebruikers*.
- Joost: log in → Je werkt voor Leverancier Zuid zoals eerst; Gemeente Oost staat niet in de organisatiekiezer.
- Pieter: trek de accountkoppeling van Ria in → De waarschuwing noemt Gemeente Oost en het gebruik van koppeling 3, en vraagt een opvolger voor Gemeente Oost.
- Pieter: kies jezelf als opvolger en bevestig → Bij *Contactpersonen organisatie* staat Pieter; het gebruik van koppeling 3 heeft geen contactpersoon.
- Ria: log in → Alleen Community Haven.
- Pieter: trek de accountkoppeling van Eva in → De waarschuwing zegt dat haar account wordt verwijderd; na bevestiging is zij weg.

</small>
</dd></dl>

#### C21 Account blokkeren

De functioneel beheerder blokkeert een account:

- de accountstatus wordt Geblokkeerd, en de gebruiker kan niet meer inloggen;
- een sessie die al loopt, eindigt direct;
- de accountkoppelingen, de rollen en de rollen als contactpersoon blijven;
- hij kan het account weer deblokkeren.

<dl><dd><small><em>Test</em>

- Fatima: blokkeer het account van Joost → *Status van het account* Geblokkeerd.
- Joost: log in → Dat kan niet.
- Fatima: deblokkeer het account van Joost → *Status van het account* Actief.

</small>
</dd></dl>

#### C22 Account verwijderen

De functioneel beheerder verwijdert een account:

- vooraf noemt een waarschuwing waarvoor het account contactpersoon is, bij alle organisaties;
- is het de laatste contactpersoon of de laatste beheerder van een organisatie, dan wijst hij eerst een opvolger aan;
- na bevestiging vervallen alle accountkoppelingen en rollen.

<dl><dd><small><em>Test</em>

- Fatima: verwijder het account van Wim → Je moet eerst een opvolger aanwijzen voor Gemeente West en Samenwerking Ring; annuleer.
- Fatima: verwijder het account van Tom → Tom staat niet meer bij *Gebruikers* van Gemeente West.

</small>
</dd></dl>

#### C23 Eigen account verwijderen

Een gebruiker verwijdert zijn eigen account:

- vooraf noemt een waarschuwing waarvoor hij contactpersoon is;
- is hij de laatste contactpersoon of de laatste beheerder van een organisatie, dan vraagt de catalogus eerst om een opvolger;
- kiest hij er geen, dan verwijdert de catalogus het account toch, en krijgt de functioneel beheerder een melding; tot hij een nieuwe aanwijst, heeft de organisatie geen contactpersoon of beheerder.

<dl><dd><small><em>Test</em>

- Daan: verwijder je account → De waarschuwing noemt Gemeente Dal en Servicebus, en vraagt een opvolger; er is niemand te kiezen.
- Daan: bevestig zonder opvolger → Je account is verwijderd.
- Fatima: open de werkvoorraad → Een melding dat Gemeente Dal geen contactpersoon en geen beheerder heeft.

</small>
</dd></dl>

#### C24 Beheerder aanwijzen

De functioneel beheerder beheert de gebruikers en rollen van elke organisatie:

- hij voegt een gebruiker toe of kiest een rol, zoals een beheerder in Gebruiker toevoegen (C1) en Rollen wijzigen (C7);
- zo wijst hij een beheerder aan voor een organisatie die er geen heeft, ook voor een gemigreerde organisatie, op verzoek;
- daarbij controleert hij het domein, zoals in Domein controleren (C12).

<dl><dd><small><em>Test</em>

- Fatima: voeg `iris@test.example` als Iris Mol toe aan Gemeente Dal, met de rollen Aanbod-beheerder en Gebruik-beheerder → Een signaal dat het domein afwijkt.
- Fatima: vul een reden in en bevestig → Iris staat bij *Gebruikers* van Gemeente Dal, met *Status van het account* Uitgenodigd.
- Fatima: kies Iris bij *Contactpersonen organisatie* van Gemeente Dal → Iris staat erbij.

</small>
</dd></dl>

### 6. Logging van rechten (beheerder en functioneel beheerder; PvE 78, Niet-functioneel 90 (wens))

Dekt: Collega's toegang geven (PvE 78), Logging van activiteiten (Niet-functioneel 90, wens).

#### C25 Logging van rechten raadplegen

De catalogus legt elke wijziging in rechten vast, en de beheerder raadpleegt die van de eigen organisatie, de functioneel beheerder alles:

- gebruiker toegevoegd aan een organisatie: tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie en toegekende rollen;
- rol toegekend of gewijzigd: tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie, oude en nieuwe rollen;
- rol of accountkoppeling ingetrokken: tijdstip, uitvoerende beheerder, betrokken gebruiker, organisatie en ingetrokken rechten;
- eerste beheeraccount aangemaakt of gefiatteerd: tijdstip, uitvoerende functioneel beheerder, betrokken gebruiker en organisatie, en bij een afwijkend domein de reden;
- een gebeurtenis blijft te zien nadat de accountkoppeling is verwijderd;
- de logging is een deel van de audit-logging, met haar bewaartermijn en bescherming *(automatisch; wens: Niet-functioneel 90)*.

<dl><dd><small><em>Test</em>

- Pieter: open de logging van rechten van Gemeente Oost → Lotte toegevoegd met Gebruik-raadpleger, de rollen van Ria gewijzigd met oude en nieuwe rollen, en de ingetrokken accountkoppelingen van Joost, Ria en Eva, elk met tijdstip en jou als uitvoerder.
- Wim: open de logging van rechten van Gemeente West → Geen gebeurtenissen van Gemeente Oost.
- Fatima: open de logging van rechten → Ook het eerste beheeraccount van Leverancier Nieuw, met Nora Post, jou, het tijdstip en de reden voor het domein.

</small>
</dd></dl>

### 7. Voordoen als een ander account (functioneel beheerder; PvE 85 (wens))

Dekt: Voordoen als een ander account (PvE 85, wens).

#### C26 Voordoen als een ander account (wens)

De functioneel beheerder doet zich voor als een ander account, om een organisatie te ondersteunen zonder uit- en in te loggen:

- hij heeft dan alleen de rechten van dat account;
- het wachtwoord, de tweede factor en het e-mailadres van dat account wijzigt hij niet, en het account verwijdert hij niet;
- op elk scherm staat als wie hij werkt, met een knop om te stoppen;
- de logging legt bij elke handeling beide accounts vast *(automatisch; wens: Niet-functioneel 90)*;
- de beheerders van de organisatie van dat account zien in de logging van de eigen organisatie wanneer hij begon en stopte.

<dl><dd><small><em>Test</em>

- Vera: zoek een manier om je voor te doen als een ander account → Die is er niet.
- Fatima: doe je voor als Pieter → In de kopregel Gemeente Oost, met dat je werkt als Pieter en een knop om te stoppen.
- Fatima: open de eigen gegevens van Pieter → Wachtwoord, tweede factor en e-mailadres zijn niet te wijzigen.
- Fatima: open het overzicht van organisaties → Dat kan niet.
- Fatima: stop met voordoen → Je werkt weer als Fatima.
- Pieter: open de logging van Gemeente Oost → Fatima keek mee, met begin en einde.
- Testrapport: elke logregel tijdens het voordoen bevat beide accounts.

</small>
</dd></dl>

## Bij dit voorstel

Voor de product owner; vervalt na akkoord. Voorstel van 2026-12-16 bij de [specificatie](../../specificaties/eisen/toegangsbeveiliging.md): 8 eisen, van 133 naar 26 criteria in 7 clusters. De autorisatiematrix en de tabel *Wie ziet welk aanbod* blijven in 79, met hun begrippen.

### Wacht op de product owner

- **Toegang voor een externe toepassing (79-O16).** Wie een toepassing toegang geeft tot de besloten API's, en hoe zij zich aanmeldt; staat al bij API in de [todo](../../todo.md#api). Blijft tot dan bij de matrix.

### Vragen die de bouw blokkeren

Geen.

### Vragen waarbij de bouw met het advies verder kan

Geen.

### Aangevuld uit andere eisen en het GIV-Gemeenten

| Aanvulling | Bron |
|---|---|
| Functioneel beheerder en VNG-raadpleger alleen bij VNG, door een functioneel beheerder: Gebruiker toevoegen (C1) | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), 79-O7 |
| De functie wijzigt ook de beheerder: Eigen gegevens wijzigen (C6) | 78-O52 |
| Ook de accountkoppeling van de laatste beheerder trekt niemand in: Accountkoppeling intrekken (C20) | 78-O29: een ingetrokken koppeling trekt ook de rol in |
| Een goedgekeurde aanvraag verdwijnt bij alle beheerders: Aanvraag goedkeuren (C10) | 82-O8, O9: één aanvraag, waarover één beheerder beslist |
| De domeincontrole ook bij opvoeren en bij een aangewezen beheerder: Domein controleren (C12), Beheerder aanwijzen (C24) | 80-O4: elk eerste beheeraccount; 82-O10 en Data-migratie 30: de functioneel beheerder wijst een beheerder aan |
| Het wisselen van actieve organisatie wordt vastgelegd: Actieve organisatie kiezen (C14) | [Niet-functioneel 90](../../specificaties/eisen/niet-functioneel.md#90-logging-van-activiteiten), audit-logging |
| Wie contactpersoon kan kiezen: ook de gebruik-beheerder, voor de organisatie en haar gebruiken: Contactpersoon kiezen (C4) | 78-O20; [Gebruik 37](../../specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties) (37-O8) |

### Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: R8, R9, R19, de accountkoppeling met gebruikersrollen en functie, Accountstatus | Verwerkt; de reden bij een afwijkend domein staat in de logging van rechten (C12, C25), en deblokkeren maakt het account weer Actief (C21) |
| Autorisatiematrix (79) | Klopt met de criteria. Een aanbod-beheerder van een gemeente die ook aanbieder is, kan ook de rol gebruik-beheerder toekennen: de rollen volgen de deelname, niet zijn eigen rollen (78-O11) |
| Voorstel [Organisatie](organisatie.md) | Dubbel, hier vervallen: 80-O10 (Aanmelding bekijken, C6), 81-O9 (Inloggen, C34), het overzicht van uitnodigingen in 78-O14 (C9), 80-O6 en O9 (Organisatie opvoeren, C14), het eerste deel van 80-O8 (Aanmelding activeren, C11). Bij het overnemen: de testregel *Fatima: activeer Community Bron* in C11 krijgt een reden voor het domein (C12 hier); Organisatie verwijderen (C28) krijgt dat ook bij VNG als registratiebeheerder de accountkoppelingen vervallen (81-O4); Contactpersonen aanwijzen (C24) en Contactpersoon kiezen (C4) noemen allebei wie aanwijst, wat bij het overnemen één keer moet |
| Niet-functioneel 90 en 92; Data-migratie 30 | Dubbel, hier vervallen: twee factoren (78-O24), spam (82-O7), de logging als deel van de audit-logging (78-O42, O43, O51), een gemigreerde contactpersoon zonder naam (78-O21, tweede zin) |
| [UX-teksten](../../specificaties/eisen/ux-teksten.md) | Geen labels voor laatste inlog, laatste activiteit, het formulier om toegang te vragen, de logging en het voordoen: dat zijn geen gegevens van het model; de testregels noemen ze zonder label |
| Gebruik 32 en 39; Aanbod 8 | De inzage in het gebruik en het registreren voor deelnemers blijven daar (84-O9, 83-O9 deels); het voorgestelde gebruik van Aanbod 8 test pakket 3 |
| De testdatabase | Aangevuld: account Tom Wit met een verlopen uitnodiging, en de invoer van de tests (Community Haven, Lotte, Eva Bos, Iris Mol). De testregels van Organisatie blijven kloppen |

### Van oud naar nieuw

| Oud | Nieuw |
|---|---|
| Toegang geven (78-O1), Beheerder (78-O2), Toevoegen (78-O3, O4), Bestaand account (78-O5, O6, O15), Alleen eigen organisatie (78-O7, O8), Meer beheerders (78-O9), Passende rollen (78-O10, O11), Uitnodiging (78-O14), Gebruikersnaam (78-O16), Gegevens (78-O17) | Gebruiker toevoegen (C1); O2 naar de inleiding van cluster 1; het overzicht van uitnodigingen in O14 vervalt: dubbel met Organisatie C9 |
| Twee handelingen (78-O12) | Vervalt: Gebruiker toevoegen (C1) en Contactpersoon kiezen (C4) zijn twee criteria |
| Matrix voor gebruikers en rollen (78-O13) | Vervalt: dubbel met de autorisatiematrix |
| Contactpersoon is één rol (78-O19) | Vervalt: staat in het GIV-Gemeenten |
| Wie aanwijst (78-O20), Naam verplicht (78-O21), Zichtbaarheid op het formulier (78-O23) | Contactpersoon kiezen (C4); de naam leeg maken: Eigen gegevens wijzigen (C6); gemigreerd zonder naam vervalt: staat bij Data-migratie 30 |
| Zichtbaarheid (78-O22) | Gebruikers van de eigen organisatie bekijken (C3); de rest is dubbel met Contactgegevens bekijken (Organisatie C21) |
| Functie (78-O52) | Functie vastleggen (C5) |
| Twee factoren (78-O24) | Account activeren (C2); de factoren staan bij Niet-functioneel 92 |
| Continuïteit (78-O25), Organisatie bepaalt (78-O30) | Naar de inleiding van cluster 1: geen handeling van de catalogus |
| Inactiviteit (78-O26), Laatste inlog (78-O27), Laatste activiteit (78-O28) | Gebruikers van de eigen organisatie bekijken (C3) |
| Laatste beheerdersrol (78-O29) | Rollen wijzigen (C7), Accountkoppeling intrekken (C20), Beheerder aanwijzen (C24) |
| Direct intrekken (78-O31, O32, O33), Overige rollen (78-O34) | Rollen wijzigen (C7), Accountkoppeling intrekken (C20) |
| Andere organisaties intact (78-O35), Waarschuwing (78-O36), Geen terugval (78-O37), Laatste contactpersoon (78-O38) | Accountkoppeling intrekken (C20); O38 ook Contactpersoon kiezen (C4) |
| Andere handeling (78-O39), Blokkeren en verwijderen (78-O40) | Account blokkeren (C21), Account verwijderen (C22), Eigen account verwijderen (C23); O39 naar de inleiding van cluster 5 |
| Eigen gegevens (78-O41) | Eigen gegevens wijzigen (C6) |
| Gelogd (78-O42), Herleidbaar (78-O43), Deel van de audit-logging (78-O51) | Logging van rechten raadplegen (C25); dubbel met Niet-functioneel 90 |
| Per gebeurtenis (78-O44 tot en met O48), Na verwijderen (78-O49), Raadplegen (78-O50) | Logging van rechten raadplegen (C25) |
| Rollen (79-O1, O2, O5, O6, O7, O9) | Gebruiker toevoegen (C1); de bezoeker als toegang zonder rol staat in Begrippen |
| Rol in de accountkoppeling (79-O3) | Vervalt: staat in het GIV-Gemeenten |
| CISO en IBD-beheerder (79-O4) | Vervalt: staat in de todo (IBD-wensen) |
| Soort, deelname en rol (79-O8) | Gebruik van andere organisaties bekijken (C16), Gebruiker toevoegen (C1) |
| Matrix (79-O10, O11, O12, O14), Externe toepassing (79-O16) | Blijven bij de matrix als toelichting; geen criterium. O16 wacht op de product owner |
| Rollen samen (79-O13) | Werken namens de actieve organisatie (C15) |
| Verwijzingen (79-O15) | Vervalt: alleen verwijzingen |
| Wie ziet welk aanbod (79-O17, O18, O19, O20, O22, O23) | Aanbod bekijken (C18); de namen van afnemers bij een koppeling: Afnemers van het eigen aanbod bekijken (C17) |
| Registrator niet zichtbaar voor aanbieders (79-O21) | Afnemers van het eigen aanbod bekijken (C17) |
| Eerste beheeraccount (80-O1, O2) | Domein controleren (C12); het activeren staat bij Organisatie C11 en C14 |
| Minimale controle (80-O3), Pas actief na controle (80-O4), Domein als signaal (80-O7) | Domein controleren (C12) |
| Na goedkeuring zelf beheren (80-O5) | Vervalt: dubbel met Gebruiker toevoegen (C1) |
| Accounts bij opvoeren (80-O6), Contactpersoon bij opvoeren (80-O9) | Vervallen: dubbel met Organisatie opvoeren (Organisatie C14) |
| Aanmelder wordt beheerder (80-O8) | Organisatie aanmelden met een bestaand account (C13); het eerste deel is dubbel met Aanmelding activeren (Organisatie C11) |
| Link zonder account (80-O10) | Vervalt: dubbel met Aanmelding bekijken (Organisatie C6) |
| Gekoppeld aan een organisatie (81-O1, O2, O3) | Gebruiker toevoegen (C1), Accountkoppeling intrekken (C20) |
| Organisatie verwijderd (81-O4) | Vervalt: Organisatie verwijderen (Organisatie C28), aan te vullen bij het overnemen |
| Laatste accountkoppeling (81-O5) | Accountkoppeling intrekken (C20) |
| Account verwijderd (81-O6), Laatste contactpersoon vertrekt (81-O7) | Account verwijderen (C22), Eigen account verwijderen (C23) |
| VNG (81-O8) | Vervalt: dubbel met 79-O7 in Gebruiker toevoegen (C1) |
| Samenvoegen (81-O9) | Vervalt: dubbel met Inloggen (Organisatie C34) |
| Inactieve organisatie (81-O10) | Inloggen bij een inactieve organisatie (C19) |
| Per e-mail (82-O1) | Vervalt: geen handeling in de catalogus; het toevoegen is Gebruiker toevoegen (C1) |
| Formulier (82-O2), Bevestigen (82-O3), Stappen (82-O4), Toelichting (82-O5), Geen account (82-O6) | Toegang vragen (C8) |
| Spam (82-O7) | Vervalt: geldt overal (Niet-functioneel 92) |
| Werkvoorraad en e-mail (82-O8), Geen beheerder (82-O10) | Aanvraag ontvangen (C9) |
| Goedkeuren of afwijzen (82-O9) | Aanvraag goedkeuren (C10), Aanvraag afwijzen (C11) |
| Geen aanvullende toegang (82-O11) | Toegang vragen (C8), Aanvraag goedkeuren (C10) |
| Meer organisaties (83-O1, O2, O3) | Gebruiker toevoegen (C1), Actieve organisatie kiezen (C14) |
| Actieve organisatie (83-O4, O5, O6, O7, O8) | Actieve organisatie kiezen (C14), Werken namens de actieve organisatie (C15) |
| Alleen gekoppelde organisaties (83-O9) | Actieve organisatie kiezen (C14); de samenwerking vervalt: staat bij Gebruik 39 |
| Inzage volgt de actieve organisatie (83-O10) | Vervalt: dubbel met 84-O8 in Gebruik van andere organisaties bekijken (C16) |
| Naam in de kopregel (83-O11), Organisatiekiezer (83-O12), Rol (83-O13), Niet-opgeslagen wijzigingen (83-O14) | Actieve organisatie kiezen (C14) |
| Andere gemeente raadplegen (83-O15) | Gebruik van andere organisaties bekijken (C16) |
| Afscherming (84-O1, O2, O3, O4, O5, O8) | Gebruik van andere organisaties bekijken (C16) |
| Registrator (84-O6), Afnemers van eigen aanbod (84-O7) | Afnemers van het eigen aanbod bekijken (C17) |
| Gebruik van elkaar (84-O9) | Vervalt: staat bij Gebruik 32 |
| Voordoen (85-O1, O2, O3, O4) | Voordoen als een ander account (C26) |
