# Toegangsbeveiliging (PvE 78–85): verantwoording

Overgenomen in de specificatie ([toegangsbeveiliging](../../specificaties/eisen/toegangsbeveiliging.md)); de criteria en testregels staan alleen daar. Deze pagina zegt waar elk oud criterium bleef, wat is aangevuld, en welke wensen de criteria raken. Van 133 naar 26 criteria in 7 clusters; de oude tekst staat in Git.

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

## Aangevuld uit andere eisen en het GIV-Gemeenten

| Aanvulling | Bron |
|---|---|
| Functioneel beheerder en VNG-raadpleger alleen bij VNG, door een functioneel beheerder: Gebruiker toevoegen (C1) | [Toegangsbeveiliging 79](../../specificaties/eisen/toegangsbeveiliging.md#79-gebruikersrollen-en-rechten), 79-O7 |
| De functie wijzigt ook de beheerder: Eigen gegevens wijzigen (C6) | 78-O52 |
| Ook de accountkoppeling van de laatste beheerder trekt niemand in: Accountkoppeling intrekken (C20) | 78-O29: een ingetrokken koppeling trekt ook de rol in |
| Een goedgekeurde aanvraag verdwijnt bij alle beheerders: Aanvraag goedkeuren (C10) | 82-O8, O9: één aanvraag, waarover één beheerder beslist |
| De domeincontrole ook bij opvoeren en bij een aangewezen beheerder: Domein controleren (C12), Beheerder aanwijzen (C24) | 80-O4: elk eerste beheeraccount; 82-O10 en Data-migratie 30: de functioneel beheerder wijst een beheerder aan |
| Het wisselen van actieve organisatie wordt vastgelegd: Actieve organisatie kiezen (C14) | [Niet-functioneel 90](../../specificaties/eisen/niet-functioneel.md#90-logging-van-activiteiten), audit-logging |
| Wie contactpersoon kan kiezen: ook de gebruik-beheerder, voor de organisatie en haar gebruiken: Contactpersoon kiezen (C4) | 78-O20; [Gebruik 37](../../specificaties/eisen/gebruik.md#37-alle-informatie-over-de-eigen-applicaties) (37-O8) |

## Getoetst aan

| Waaraan | Uitkomst |
|---|---|
| GIV-Gemeenten: R8, R9, R19, de accountkoppeling met gebruikersrollen en functie, Accountstatus | Verwerkt; de reden bij een afwijkend domein staat in de logging van rechten (C12, C25), en deblokkeren maakt het account weer Actief (C21) |
| Autorisatiematrix (79) | Klopt met de criteria. Een aanbod-beheerder van een gemeente die ook aanbieder is, kan ook de rol gebruik-beheerder toekennen: de rollen volgen de deelname, niet zijn eigen rollen (78-O11) |
| Voorstel [Organisatie](organisatie.md) | Dubbel, hier vervallen: 80-O10 (Aanmelding bekijken, C6), 81-O9 (Inloggen, C34), het overzicht van uitnodigingen in 78-O14 (C9), 80-O6 en O9 (Organisatie opvoeren, C14), het eerste deel van 80-O8 (Aanmelding activeren, C11). Verwerkt bij het overnemen van Organisatie: een reden voor het domein in haar testregels, de accountkoppelingen die vervallen als VNG registratiebeheerder wordt (C28), en wie contactpersonen van het aanbod aanwijst staat alleen daar (C24) |
| Niet-functioneel 90 en 92; Data-migratie 30 | Dubbel, hier vervallen: twee factoren (78-O24), spam (82-O7), de logging als deel van de audit-logging (78-O42, O43, O51), een gemigreerde contactpersoon zonder naam (78-O21, tweede zin) |
| [UX-teksten](../../specificaties/eisen/ux-teksten.md) | Geen labels voor laatste inlog, laatste activiteit, het formulier om toegang te vragen, de logging en het voordoen: dat zijn geen gegevens van het model; de testregels noemen ze zonder label |
| Gebruik 32 en 39; Aanbod 8 | De inzage in het gebruik en het registreren voor deelnemers blijven daar (84-O9, 83-O9 deels); het voorgestelde gebruik van Aanbod 8 test pakket 3 |
| De testdatabase | Aangevuld: account Tom Wit met een verlopen uitnodiging, en de invoer van de tests (Community Haven, Lotte, Eva Bos, Iris Mol). De testregels van Organisatie blijven kloppen |

## Van oud naar nieuw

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
