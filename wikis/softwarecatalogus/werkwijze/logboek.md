# Logboek

Wat gedaan is, nieuwste eerst. De besluiten zelf staan in de [specificaties](../README.md#specificaties).

## 2026-12-16

- Pakket 3 en 5 overgenomen in Aanbod en Gebruik; daarmee staan alle zeven pakketten in de specificatie. In het GIV-Gemeenten heeft een applicatie minstens één referentiecomponent, een dienst een Leverbaarheid, een gebruik een Toelichting, en mag een hostingdienst er zijn zonder software (R4). De UX-teksten zeggen wanneer een veld verplicht is (*verplicht bij …*) en tonen soort dienst en diensttype als één veld. Toegangsbeveiliging 79 (*Filteren pakketoverzicht*, en de testregels van C17), Begrippen en Data-migratie 30 volgen.
- Pakket 2, 4, 6 en 7 overgenomen in Toegangsbeveiliging, Aanbod, Referentiearchitectuur, API en Beheren content en configuratie; de omschrijvingen van Aanbod 1, 12 en 12a, Referentiearchitectuur 72 en API 104 volgen de criteria, en Mutatiedatum, Bronsysteem en Onvolledig gelden ook voor aanbod via de API.
- Pakket 1 (Organisatie) overgenomen in de specificatie: 37 criteria met testregels in 9 clusters onder de eisen, met bronnen per cluster; het voorstel is nu de verantwoording. In het GIV-Gemeenten verandert de registrator bij het samenvoegen van organisaties, en in de UX-teksten is de deelname verplicht, vervalt *Behoort tot* bij een afnemer en noemt de uitleg de rechtsvormen. Aanbod 6-O6 en O10 volgen. `dekking.py`, `nummeren.py` en `testdatabase.py` kennen criteria in clusters; `overnemen.py` neemt een voorstel over.
- Besluiten over de testbevindingen van Organisatie verwerkt in Organisatie 63, 64, 65 en 70, Toegangsbeveiliging 78, 79 en 80 en Aanbod 10; het GIV-Gemeenten heeft een Functie bij de accountkoppeling. De herindeling wacht op de product owner.

## 2026-12-15

- Vragen over Organisatie beantwoord door de product owner: afnemers en VNG zien alle contactgegevens van contactpersonen, anderen alleen de naam met een contactformulier (Organisatie 70); het samenwerkingtype begint met zeven waarden, met een bijgewerkte omzetting.
- Vraag over Toegangsbeveiliging 81 beantwoord door de product owner: de laatste contactpersoon kan zijn account verwijderen, met een melding aan de functioneel beheerder.
- Vragen over Aanbod beantwoord door de product owner: een applicatie heeft een leverbaarheid en een versie een ondersteuningsstatus; *in ontwikkeling*, *teruggetrokken*, de prijsvorm en de sterren vervallen; advies hoort altijd bij een applicatie of koppeling; de gemeente nodigt een ontbrekende aanbieder uit en na vier weken VNG; een afnemer kan een dienstverlener bij een koppeling uitnodigen; beoordelingen komen later. De impact op de migratie is een open vraag bij Data-migratie 30.

## 2026-12-13

- UX en Niet-functioneel beoordeeld door de redacteur: NL DS is uitgangspunt, geen voorschrift; geen UX-deskundige in de specificatie; referentiecomponenten eerst alleen met een zoekbare keuzelijst; Axe en WAVE op elk soort scherm; ontwikkel en test zijn van de opdrachtnemer; elke pagina en handeling binnen 2 seconden, bezig-teken na 1 en voortgang na 10 seconden; documentatie bijgewerkt bij elke oplevering; beschikbaarheid, back-up en herstel in de SLA.
- Aansluiting van een koppeling, blok 1 en 2 ([plan](plannen/2026-12-13-aansluiting-van-een-koppeling.md)): Aansluiting per kant met Kant, Protocol, Maatwerk, Beschrijving maatwerk en *ondersteunt* Standaardversie (R17); Gebruik *implementeert* Standaardversie, met Protocol en Maatwerk (R18); Buitengemeentelijke voorziening *realiseert* Standaard uit de GEMMA. Gebruik 40, 41, 42 en 45, Referentiearchitectuur 72 en 73, API 104, 106 en 107, Toegangsbeveiliging 79, Data-migratie 30 met de omzetting en Begrippen bijgewerkt.
- Impact GIV-Gemeenten, blok 3: Aanbod 2, 3, 5 en 21, Gebruik 31 en 36, Organisatie 66 en 71 (ook 68 en 70), Toegangsbeveiliging 79 en 81, Referentiearchitectuur 74 en API 86, 104, 106 en 107 beoordeeld en verwerkt. Formeel aanbod is publiek, wat afnemers registreren niet. Aanspreekpunt en contactpersoon zijn één rol, Contactpersoon, zichtbaar zoals datgene waarvoor hij contactpersoon is (R19).

## 2026-12-12

- Koppeling zonder eigenaar, blok 3: de redacteur las Gebruik 40 en Data-migratie 30 en keurde de afgeleide punten goed, met twee wijzigingen: een betrokken aanbieder kan een afnemer het gebruik van een koppeling voorstellen (Aanbod 8, Gebruik 38 en 40, Toegangsbeveiliging 79 en 84), en na het samenvoegen van aanbieders bepaalt de resulterende aanbieder welk zekerheidsniveau blijft (Organisatie 65).
- Koppeling zonder eigenaar, blok 1 en 2 ([plan](plannen/2026-12-12-koppeling-zonder-eigenaar.md)): eigenaarrelaties, Afgewezen en de aanbodstatus van een koppeling vervallen; Aanbieder *geeft zekerheid over* Koppeling met de relatieklasse Zekerheidsniveau; één koppeling per combinatie van kanten, richting en intermediair (R10), hoogstens één intermediair; registratiebeheerder afnemer, aanbieder of VNG (R3); betrokken aanbieder (R15); bestaan en koppelingstatus (R16), Niet ondersteund zichtbaar zonder werking. Gebruik 40 en 41, Aanbod 2, 6, 8, 9, 16 en 19, Organisatie 65 en 71, Toegangsbeveiliging 79 en 84, API 104 en 106, Referentiearchitectuur 72, Data-migratie 30 met de omzetting, Begrippen en todo bijgewerkt.
- GIV-Gemeenten, oordeel van de redacteur over blok 5 verwerkt: Koppeling is de relatieklasse van *heeft interne koppeling met* en *heeft externe koppeling met*; Overeenkomst optioneel en te delen, alleen via gebruik; Contactpersoon met naam en telefoonnummer, 1..1 met Account; Dienst *maakt gebruik van* Dienst; GIV-waardenlijsten als voorbeelden. `informatiemodel.py` en `archi_export.py` kennen een entiteit als relatieklasse.
- GIV-Gemeenten: domein Documentatie (Document en Overeenkomst, met relaties en waardenlijsten). Account heet Gebruikersaccount; Contactpersoon is geen entiteit meer: *heeft contactpersoon* Gebruikersaccount vanaf Softwareproduct, Dienst en Gebruik, Organisatie *heeft aanspreekpunt* Gebruikersaccount (1..\*), naam verplicht voor wie die rol heeft (R8), en de rol namens de eigen organisatie (R9). Functie vervalt bij Gebruikersaccount (hoort bij één organisatie); `account.yaml` en de plaat heten nu `toegangsbeveiliging`. Eisen, migratie en Begrippen mee aangepast. Platen met marge in de vakken en rond de plaat, kardinaliteiten buiten de vakken.
- GIV-Gemeenten: Referentiecomponent heeft een BIV-referentie uit de GEMMA, het startpunt voor de eigen BIV-classificatie van een gebruik; testrapport bij Compliancy is een link of een bestand. Referentieconcept met Definitie, Toelichting en Architectuurstatus; Standaard met Beheerder, URL en Toetsing; Status van een standaardversie heet Beheerstatus (Aanbod 1 en 4 mee).
- Referentiearchitectuur 74: alleen concepten met architectuurstatus *in gebruik* of *einde ondersteuning* zichtbaar, *einde ondersteuning* niet meer te kiezen voor nieuwe toekenningen, de functioneel beheerder ziet alles; open vragen over concepten zonder status, technologiecomponenten en de API.
- Impact GIV-Gemeenten op de eisen, blok 2 ([plan](plannen/2026-12-12-impact-giv-gemeenten-op-de-eisen.md)): criteria die alleen modelinhoud herhalen, verwijzen naar het GIV-Gemeenten; koppelingen één per paar van een aanbieder, ontbrekende als concept naar een gekozen aanbieder, zelfbouw van de afnemer (Gebruik 40, Aanbod 6); hosting via *draait op* (Aanbod 14, 15, Gebruik 42); afgenomen diensten als eigen gebruik (Aanbod 17); aanmelder is aanspreekpunt, R8 en R9 bij aanwijzen en intrekken (Organisatie, Toegangsbeveiliging, met Wijzigingen-rijen); filters op documenttype en overeenkomsttype (Organisatie 68); AMEFF-views van het Archi-model niet leidend (Referentiearchitectuur 72); data-migratie: koppelingen per paar één concept met een gebruik per afnemer, hosting onvolledig.

## 2026-12-11

- GIV-Gemeenten: correcties, praatplaat (met overeenkomst), pagina's Afbeelding op het GIV en Eisen aan het logisch model; *API en informatiemodel* heet API, eis 93 staat in het GIV-Gemeenten.

## 2026-12-10

- Branch `GIV-gemeenten`: het informatiemodel wordt het GIV-Gemeenten, een zuiver conceptueel model (MIM niveau 2) met een afbeelding op het GIV; regels voor het informatiemodel herschreven ([plan](plannen/2026-12-10-giv-gemeenten-conceptueel.md)).
- Blok 3 en 4 van het plan: alle domeinen omgezet naar het GIV-Gemeenten, met specialisaties, relaties met uiteinden, regels R1–R7, afbeelding op het GIV, de pagina Vastlegging en een plaat per domein.

## 2026-12-08

- Antwoorden van de product owner verwerkt: aanmelden en organisaties, toegang vragen, accounts, migratie van gebruikers en bewaartermijnen.
- *Overnemen* en de overnamestatus vervangen door registrator, registratiebeheerder en in beheer nemen.
- Branch `development` ingericht; `main` is voor vrijgegeven versies.

## 2026-12-03

- Informatiemodel getoetst aan criteria, API's en AMEFF-export ([plan](plannen/2026-12-03-conceptueel-informatiemodel-gemeenten.md), Blok 4) en aangevuld; nieuwe momentopname van het Archi-model.
- Omzettingstabellen voor Data-migratie beslist.
- Open vragen in de specificaties doorgelopen; wat overbleef, is een vraag aan de product owner.
- Niet-functionele eisen uitgewerkt, met de bronduidingen van 15 issues.
- Aanbod en Gebruik: diensten en koppelingen van aanbieders, een applicatie terugtrekken, en standaardversies bij een applicatie (#284).
- Wizards uit specificaties en bronduidingen gehaald.
- Terminologie: *applicatie* in plaats van *pakket*.
- Steekproef uit het eerste plan afgesloten.
