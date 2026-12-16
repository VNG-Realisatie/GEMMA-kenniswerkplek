# Testbevindingen van Organisatie tegen de criteria

Stap 1 van pakket 1 ([plan](../plannen/2026-12-16-acceptatiecriteria-indikken.md#stappen-per-pakket)), 2026-12-16. Per bevinding welk criterium van [Organisatie](../../specificaties/eisen/organisatie.md) (PvE 63–71) zij raakt, of dat er een ontbreekt. De besluiten zijn op 2026-12-16 in de specificatie verwerkt (stap 3); de ingangsdatum en de tellingen bij een herindeling wachten op de product owner. De redacteur besliste op 2026-12-16 over alle uitkomsten, behalve de werkwijze bij een herindeling (product owner). De precieze besluiten en de uitleg voor de product owner staan in de [feedback](../../testbevindingen/organisatie-testronde-1-feedback.md).

Bronnen: de exports van 2026-12-14 ([63](../../testbevindingen/organisatie-testronde-1-2026-12-14/PvE-63_Beheren%20organisaties.md), [64](../../testbevindingen/organisatie-testronde-1-2026-12-14/PvE-64_Beheren%20organisaties.md), [65](../../testbevindingen/organisatie-testronde-1-2026-12-14/PvE-65_Beheren%20organisaties.md)) en die van 2026-12-09 ([63](../../testbevindingen/organisatie-testronde-1-2026-12-09/Softwarecatalogus_Organisatie_Testronde_1_PvE-63_2026-12-09.md)). De nummers ORG-B betekenen in beide iets anders; daarom staat de dag ervoor: *9-B001* en *14-B001*. *63-A1* is een code van de testers, *63-O1* een criterium van de specificatie.

## Wat opvalt

- **Tien geteste criteria staan niet in de specificatie**: 63-A1, A2, A4 en A5, 64-A1, A5 en A6, 65-A1 en Z4, en het deel van 63-A3 dat er meteen een gebruiker gekoppeld is. Drie spreken haar tegen (vragen 1, 2 en 3).
- **Niet getest**: het ondersteuningsniveau na samenvoegen (65-O4), de aanmelder als contactpersoon (63-O37) en PvE 66–71. Van PvE 66 is er alleen een *Akkoord* bij 66-A1, zonder de tekst van dat criterium.
- *Akkoord* betekent niet altijd dat de specificatie gevolgd is: 64-A5 (afgewezen registratie blijft staan) en 64-A22 (wordt verwijderd) kregen allebei *Akkoord*.

## Bevindingen van 2026-12-14

| Bevinding | Raakt | Uitkomst |
|---|---|---|
| 14-B001 Deelname te kiezen op het publieke formulier | 63-O21 | Aanvullen: het publieke formulier vraagt de deelname niet. Een leverancier of community is nooit afnemer (R1). Veld *Functie*: zie vraag 9 |
| 14-B002 Telefoonnummer anders vormgegeven | Geen van 63; [UX, Componenten](../../specificaties/eisen/ux-vormgeving.md#componenten-en-bediening) | Bouw |
| 14-B003 Alleen `https://` geaccepteerd | Geen van 63; [UX, Invoervelden](../../specificaties/eisen/ux-formulier-richtlijnen.md#invoervelden) | Bouw; de eis staat er al |
| 14-B004 *Uitgenodigd* niet zichtbaar voor de functioneel beheerder | 63-O27, O29, O32; 64-O1, O3 | Ontbreekt: wat er tussen insturen en bevestigen geldt. Vraag 4 |
| 14-B005 Andere tekst voor de stappen | 63-O30 | De voorgestelde tekst wordt de beginstand; VNG kan haar aanpassen (Beheren content en configuratie 23) |
| 14-B006 Soorten per formulier; teksten niet uit het informatiemodel | 63-O3, O20; 66-O1 | Herschrijven: publiek Leverancier en Community, functioneel beheerder alle vijf. De verwijzing naar definities vervalt; teksten zijn aanpasbaar |
| 14-B007 Uitleg over rechtsvormen achter een *i* | 63-O34 | Aanvullen: aanvullende uitleg achter een knop ([UX, Teksten](../../specificaties/eisen/ux-formulier-richtlijnen.md#teksten)) |
| 14-B008 Geen reden gevraagd bij Inactief | 64-O4 | Ontbreekt: het criterium vraagt alleen bevestiging. Vraag 6 |
| 14-B009 Afgewezen organisatie zonder naam | 64-O14, O15 | Tegenspraak en onvolledig. Vraag 1 |
| 14-B010 Inloggen werkt niet na samenvoegen | 65-O5; Toegangsbeveiliging 81-O9 | Bouw, hertesten. Aanvullen: inloggen blijft werken met hetzelfde wachtwoord |
| 14-B011 Werken vóór de ingangsdatum | 65-O10 | Onduidelijk. Vraag 8 |

## Opmerkingen bij criteria, 2026-12-14

| Opmerking | Raakt | Uitkomst |
|---|---|---|
| 63-A4, 64-A11: ook *Afgewezen* als status | 64-O1, O14 | Vraag 1 |
| 63-A3, 64-A27: tekst aanpassen | 63-O35; 64-O19 | Geen criterium; VNG past teksten zelf aan |
| 63-A11: concept bewaren vervalt | 63-O27 | Al besloten (2026-12-02) |
| 63-A28, A29: hoe te testen | 63-O13, O15 | Automatisch; de bouwer toont het aan |
| 63-A37, A38: welke beperking | 63-O22, O23, O24 | Samenvoegen tot één criterium dat op zichzelf staat: alleen de functioneel beheerder voert gemeenten en samenwerkingen op |
| 63-A39: dubbel | 63-O25, O26 | Samenvoegen; wanneer een aanmelding wordt geweigerd: vraag 2 |
| 63-A40: geen apart zoekvenster | 63-O26 | Staat er al; bouw |
| 63-A43: dubbel | 63-O30 | Blijft: de stappen staan nergens anders, en 14-B005 vraagt er tekst voor |
| 63-A47: onduidelijk | 63-O38 | Verwijzing vervalt |
| 64-A3: procesmatig | 64-O9, O10 | O9 gaat op in O10 (mogelijke dubbelen tonen) |
| 64-A5: reden beter tonen | 64-O14 | Vraag 1 |
| 64-A6: filter op status, sorteren, zoeken | 64-O5, O8 | Ontbreekt: het overzicht toont alleen Ter beoordeling, maar Actief en Inactief zetten vraagt een overzicht van alle organisaties. Aanvullen |
| 64-A9, A29: wie is *bezoeker* | 64-O20, O21, O22; 63-O28 | Onduidelijk. Vraag 5 |
| 64-A16: wekelijkse e-mail testen | 64-O7 | Automatisch, met één voorbeeldmail |
| 64-A23: logging | 64-O15 | Automatisch; inhoud: vraag 1 |
| 65-A1: aantallen vóór het samenvoegen | Geen van 65 | Ontbreekt: aanvullen bij de waarschuwing vooraf |
| 65-A11: hoe te testen | 65-O9 | Oude link openen; organisatie-ID automatisch |
| 65-Z4: onduidelijk | Geen van 65 | Geen criterium van de specificatie; valt onder [UX, Invoervelden](../../specificaties/eisen/ux-formulier-richtlijnen.md#invoervelden) |

## Bevindingen van 2026-12-09

| Bevinding | Raakt | Uitkomst |
|---|---|---|
| 9-B001, B014 Deelname kiezen | 63-O21 | Zie 14-B001 |
| 9-B002, B003 URL | UX | Zie 14-B003 |
| 9-B004, B007, B011, B013 Teksten te lang of onjuist | 63-O4, O33, O36 | UX is verwerkt; O33 vraagt nog een toelichting bij elke soort. Inkorten: de zin over gemeenten en samenwerkingen staat één keer, in de intro |
| 9-B005 Status Concept | 64-O1 | Opgelost: geen Concept |
| 9-B006, B008, B015 Leden toevoegen | 63-O5, O18, O19 | Op 2026-12-14 *Akkoord* |
| 9-B009 Beknopt overzicht na bevestigen | 63-O28 | Aanvullen: beknopt, zonder toelichtingen; UX regelt dit alleen bij een wizard |
| 9-B010 Link werkt voor iedereen | 63-O28; Toegangsbeveiliging 80-O10 | Tegenspraak. Vraag 5 |
| 9-B012 Beheerder kan geen gebruiker toevoegen | 63-O16; Toegangsbeveiliging 78 | Bouw; op 2026-12-14 *Akkoord*; hoort bij pakket 2 |
| 9-B016 Samenwerkingtype als lijst | 63-O19 | Opgelost (besluit van de product owner, 2026-12-15) |
| 9-B017 Minstens één lid | 63-O19 | Vraag 7 |
| 9-B018, B019, B020 Dubbel zoekveld, rolnaam, uitleg achter icoon | 63-O26, O30, O34 | Verwerkt; B020: zie 14-B007 |
| 63-A27 Wat is deelnamekeuze | 63-O10, O12; 64-O2 | Samenvoegen; deelname is verplicht, behalve bij een koepelorganisatie (R2) |

## Vragen

| # | Vraag | Raakt | Advies | Besluit |
|---|---|---|---|---|
| 1 | Wat blijft er over van een afgewezen aanmelding? | 64-O1, O14, O15 | Verwijderen; de audit-logging bewaart organisatienaam en reden | Akkoord met het advies (besluit van de redacteur, 2026-12-16) |
| 2 | Wanneer weigert het formulier een organisatie die al bestaat? | 63-O25; 64-O10; 67-O7 | Alleen bij de naam van een organisatie die Actief is en zelf haar gegevens bijhoudt | Akkoord met het advies (besluit van de redacteur, 2026-12-16) |
| 3 | Mag iemand met een account nog een organisatie aanmelden? | Toegangsbeveiliging 80-O8 | Ja, met hetzelfde account | Akkoord met het advies (besluit van de redacteur, 2026-12-16) |
| 4 | Wat geldt tussen insturen en het bevestigen van het e-mailadres? | 63-O27, O29, O32 | Nog geen aanmelding: voor niemand zichtbaar, na 7 dagen verwijderd | Afwijkend: de functioneel beheerder krijgt inzicht in de verstuurde uitnodigingen (besluit van de redacteur, 2026-12-16). Niet bevestigd na 7 dagen: verwijderd (besluit van de redacteur, 2026-12-16). Hij ziet alle drie soorten in één overzicht: aanmelders, nieuwe gebruikers (Toegangsbeveiliging 78-O14) en ontbrekende aanbieders (Aanbod 10-O11), met de datum van versturen en of er is gereageerd (besluit van de redacteur, 2026-12-16) |
| 5 | Wie ziet een organisatie die Ter beoordeling is, en werkt een gedeelde link? | 63-O28; 64-O20, O21 | Functioneel beheerder en wie de link heeft; de link vervalt bij het besluit; een VNG-raadpleger ziet haar niet | Akkoord met het advies (besluit van de redacteur, 2026-12-16) |
| 6 | Vraagt Inactief zetten een reden, en wie ziet de organisatie dan nog? | 64-O4, O22, O23 | Reden verplicht, alleen zichtbaar voor VNG; de organisatie zichtbaar voor VNG, en voor afnemers die haar aanbod gebruiken | Akkoord met het advies (besluit van de redacteur, 2026-12-16) |
| 7 | Heeft een community minstens één lid? | 63-O19 | Nee, optioneel | Akkoord met het advies (besluit van de redacteur, 2026-12-16) |
| 8 | Kunnen beheerders vóór de ingangsdatum blijven werken, ook aan het nieuwe landschap? | 65-O10 | Zie [Herindeling](#herindeling). Aanvulling op vraag 5 van [Organisatie](organisatie.md#bij-dit-voorstel) | Werkwijze: vraag aan de product owner. Besloten: 8b en 8c hieronder |
| 9 | Legt de catalogus een functie vast (14-B001)? | 63-O37; Toegangsbeveiliging 78-O17, O18; Organisatie 70-O6, O7; GIV-Gemeenten, Accountkoppeling | | Ja: een contactpersoon heeft een functie per organisatie; wijziging van het GIV-Gemeenten (besluit van de redacteur, 2026-12-16). Wie ook het e-mailadres ziet (Organisatie 70-O6), ziet de functie; zij is niet verplicht (besluit van de redacteur, 2026-12-16) |

## Herindeling

Uitwerking van vraag 8. In beide werkwijzen voert de functioneel beheerder de nieuwe gemeente vooraf op (66-O1) en werken de oude gemeenten door. Werkwijze A is die van de redacteur; de keuze is aan de product owner.

| | A. Vooraf overnemen | B. Samenvoegen op de ingangsdatum |
|---|---|---|
| Voorbereiden | VNG voert de nieuwe gemeente op, met de ingangsdatum en de oude gemeenten die erin opgaan | Zelfde |
| Vóór de ingangsdatum | De oude gemeente vinkt in haar eigen landschap aan welk gebruik overgaat. De catalogus kopieert het naar de nieuwe gemeente, met documenten, overeenkomsten, notities en andere relaties. De nieuwe gemeente werkt het verder bij | De nieuwe gemeente bouwt haar landschap zelf op |
| Op de ingangsdatum | De nieuwe gemeente telt mee, de oude niet meer. De oude gemeente ziet welk gebruik nog niet is overgenomen en bevestigt dat het mag vervallen; daarna verwijdert VNG haar | De catalogus voegt de oude gemeenten samen met de nieuwe. Gebruik dat de nieuwe nog niet heeft, gaat mee; dubbel gebruik van de oude wordt verwijderd, en wat eraan hangt gaat over |
| Wie kiest | De gemeenten zelf, per gebruik | Niemand vooraf; de nieuwe gemeente ruimt achteraf op |
| Risico | Wat niemand aanvinkt, verdwijnt; de bevestiging vooraf beperkt dat | Verouderd gebruik komt in het nieuwe landschap |
| Bouw | Extra: aanvinken en kopiëren in het landschap | Sluit aan op het samenvoegen dat er al is |

Besloten (besluit van de redacteur, 2026-12-16), voor beide werkwijzen:

- **8b.** Overeenkomsten, documenten en notities gaan over naar het gebruik dat blijft (65-O6, O8; beantwoordt voor een herindeling vraag 1 van [Organisatie](organisatie.md#bij-dit-voorstel)).
- **8c.** De nieuwe gemeente telt pas mee als afnemer vanaf de ingangsdatum; er zijn geen dubbele tellingen (Aanbod 20; Toegangsbeveiliging 79, *Aantal afnemers*).

Gevolgen om te verwerken na de keuze:

- **Beide:** een organisatie krijgt een ingangsdatum, een wijziging van het GIV-Gemeenten; alle tellingen houden er rekening mee. De zin in 65-O10 dat de organisaties tot die datum ongewijzigd blijven, vervalt. Het testgeval Herindeling in [Organisatie](organisatie.md) begint met een vooraf opgevoerde gemeente.
- **A:** nieuwe criteria bij PvE 65 voor aanvinken en kopiëren. Een gebruik-beheerder van een oude gemeente zet daarmee gegevens bij een andere organisatie; de autorisatiematrix (Toegangsbeveiliging 79) staat dat nu niet toe. Eigen aanbod dat anderen gebruiken, moet ook over: zo'n organisatie is niet te verwijderen (64-O17). De oude link en het organisatie-ID verwijzen ook na verwijderen naar de nieuwe gemeente (65-O9).
- **B:** heeft de nieuwe gemeente het gebruik al, dan kiest de functioneel beheerder niet meer welke gegevens blijven (65-O8).
- Een overname van een leverancier blijft samenvoegen zoals in PvE 65.
