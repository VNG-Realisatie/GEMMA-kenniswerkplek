---
id: 2026-ggm-wijzigingen-3-0-0
titel: GGM 3.0.0 Changes
uitgever: GGM-community
datum: '2026-12-16'
versie: 3.0.0
pad: sources/raw/2026-ggm-wijzigingen-3-0-0.md
hash: 34132ac9aad09a6b95cbb72db2a877d28142046f816c014bb1686cf148e93c15
tags:
- ggm
- release
brontype: model
beschrijving: Wijzigingslog van het GGM tot en met 3.0.0
url: https://raw.githubusercontent.com/Gemeente-Delft/Gemeentelijk-Gegevensmodel/v3.0.0/v3.0.0/GGM_Changes.md
url_pagina: https://github.com/Gemeente-Delft/Gemeentelijk-Gegevensmodel/tree/v3.0.0/v3.0.0
opgehaald: '2026-12-18'
---

# GGM 3.0.0 Changes

## Samenvatting
Het wijzigingslog (GGM_Changes.md) van het Gemeentelijk Gegevensmodel van 2.5.1 naar 3.0.0, gegenereerd met crunch_uml: een samenvatting met tellingen, de lijst van geraakte packages en per package de structurele wijzigingen per klasse (verwijderd, toegevoegd, attributen gewijzigd), associatie, generalisatie en enumeratie, tot op het niveau van attributen en enumeratiewaarden. De toelichting in gewone taal staat in de releasenotes.

## Trefwoorden
GGM, Gemeentelijk Gegevensmodel, release 3.0.0, wijzigingslog, changes, crunch_uml, package, klasse, attribuut, associatie, generalisatie, enumeratie, enumeratiewaarde, verwijderd, toegevoegd, gewijzigd

## Inhoud

Tekst: `sources/raw/2026-ggm-wijzigingen-3-0-0.md`, 211372 woorden. Regel = regelnummer in die tekst.

| Kop | Regel | Woorden |
|---|---|---|
| Changes from v2.5.1 to v3.0.0 | 2 | 211359 |
| → Samenvatting | 8 | 115 |
| → Geraakte packages | 21 | 1558 |
| → Structurele wijzigingen | 171 | 176668 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/0 Bestuur, Politiek en Ondersteuning/Griffie/Model Griffie | 174 | 1271 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/1 Veiligheid en Vergunningen/Model VTH | 454 | 3502 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/10 Dienstverlening/Model Dienstverlening | 1192 | 2234 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/2 Verkeer, Vervoer en Waterstaat/Mobiliteit/Model Mobiliteit | 1643 | 983 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/2 Verkeer, Vervoer en Waterstaat/Parkeren/Model Parkeren | 1848 | 2646 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/3 Economie/Model Economie | 2370 | 500 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/4 Onderwijs/Leerplicht en Leerlingenvervoer/Model Leerplicht en Leerlingenvervoer | 2490 | 1219 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/4 Onderwijs/Onderwijs/Model Onderwijs | 2744 | 589 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Archeologie/Model Archeologie | 2888 | 3703 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Archief/Model Archief | 3605 | 1301 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Generieke Entiteiten Erfgoed/Model Erfgoed Generiek | 3887 | 442 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Monumenten/Model Monumenten | 3989 | 996 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Musea/Model Musea | 4191 | 3077 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Sport/Model Sport | 4853 | 1174 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Dak- en thuislozen/Model Dak- en thuislozen | 5128 | 119 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Gemeentebegrafenissen/Model Gemeentebegrafenissen | 5157 | 309 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Generiek Jeugd en Wmo/Model Jeugd en Wmo Generiek | 5223 | 3660 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inburgering/Model Inburgering | 5973 | 4064 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Diensten/Model Diensten | 6818 | 1167 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Model Inkomen | 7093 | 1135 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Normafwijking/Model Normafwijking | 7335 | 386 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Reden aanvraag/Reden aanvraag | 7420 | 935 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Terug- en invordering/Model Terug- en invordering | 7628 | 1305 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Jeugdbescherming en reclassering/Model Jeugdbescherming | 7930 | 492 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Schulden/Schuldhulpverlening/Model Schuldhulpverlening | 8042 | 2459 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Schulden/Vroegsignalering/Model Vroegsignalering | 8579 | 596 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Model Sociaal Domein Generiek | 8717 | 1298 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Model Sociaal Domein Generiek/Inkomsten/Datatypes | 8991 | 21 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Model Sociaal Domein Generiek/Inkomsten/Model Inkomsten | 9002 | 1974 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Model Sociaal Domein Generiek/Vermogen/Model Vermogen | 9412 | 539 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociale Teams/Model Sociale Teams | 9533 | 651 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Werk/Model Werk | 9685 | 4551 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/7 Volksgezondheid en Milieu/Afval/Model Afval | 10573 | 1371 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Beheer Openbare Ruimte/Model Basis IMBOR/Enumeratiesoort | 10882 | 39173 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Beheer Openbare Ruimte/Model Basis IMBOR/Model IMBOR | 20107 | 33605 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Beheer Openbare Ruimte/Model Beheer Openbare Ruimte | 27409 | 1243 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Bouwen en Wonen/Model Wonen | 27641 | 822 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Omgevingswet/Model Omgevingswet/Model Aanvragen en Meldingen | 27822 | 892 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Omgevingswet/Model Omgevingswet/Model Officiele Publicaties | 28005 | 162 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Omgevingswet/Model Omgevingswet/Model Omgevingswet | 28043 | 1321 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Omgevingswet/Model Omgevingswet/Model Toepasbare Regels | 28332 | 418 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Financien/Model Financien | 28424 | 3939 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/HR/Model HR | 29238 | 3882 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/ICT/Model ICT | 30069 | 3670 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Inkoop/Model Inkoop | 30793 | 3426 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Organisatie-indeling/Model Organisatie | 31475 | 66 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Samenwerkomgeving/Model Samenwerkomgeving | 31497 | 503 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Subsidies/Model Subsidies | 31658 | 1607 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Vastgoed/Model Vastgoed | 31983 | 3691 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/BAG/Model BAG | 32719 | 3148 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/Dimensies/Model | 33298 | 85 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/Generiek/Model Generiek | 33321 | 582 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RGBZPlus/Model RGBZ/Groepattribuutsoort | 33455 | 524 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RGBZPlus/Model RGBZ/Metagegevens | 33576 | 243 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RGBZPlus/Model RGBZ/Model Kern RGBZ | 33641 | 4969 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/Diagram RSGB/Catalogus RSGB/Tekenwijze | 34574 | 54 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/Complex datatype | 34588 | 739 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/Enumeratiesoort | 34748 | 20 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/Groepattribuutsoort | 34760 | 2625 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/Model Kern RSGB | 35340 | 8483 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/Referentielijsten | 36881 | 3178 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/Relatieklasse | 37526 | 34 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/Union | 37540 | 111 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/archief/Model Kern RSGB | 37566 | 2173 |
| → Beschrijvende wijzigingen | 37993 | 32926 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/0 Bestuur, Politiek en Ondersteuning | 37996 | 49 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/0 Bestuur, Politiek en Ondersteuning/Burgerzaken | 38005 | 47 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/0 Bestuur, Politiek en Ondersteuning/Burgerzaken/Model Burgerzaken | 38014 | 42 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/0 Bestuur, Politiek en Ondersteuning/Griffie | 38022 | 43 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/0 Bestuur, Politiek en Ondersteuning/Griffie/Model Griffie | 38031 | 93 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/0 Bestuur, Politiek en Ondersteuning/Politiek | 38050 | 14 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/1 Veiligheid en Vergunningen | 38058 | 33 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/1 Veiligheid en Vergunningen/Model VTH | 38067 | 376 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/10 Dienstverlening | 38197 | 38 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/10 Dienstverlening/Diagram | 38206 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/10 Dienstverlening/Model Dienstverlening | 38213 | 95 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/2 Verkeer, Vervoer en Waterstaat | 38247 | 34 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/2 Verkeer, Vervoer en Waterstaat/Mobiliteit | 38256 | 43 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/2 Verkeer, Vervoer en Waterstaat/Mobiliteit/Model Mobiliteit | 38264 | 43 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/2 Verkeer, Vervoer en Waterstaat/Parkeren | 38272 | 51 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/2 Verkeer, Vervoer en Waterstaat/Parkeren/Model Parkeren | 38281 | 46 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/3 Economie | 38289 | 29 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/3 Economie/Diagram | 38298 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/3 Economie/Model Economie | 38305 | 24 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/4 Onderwijs | 38313 | 33 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/4 Onderwijs/Leerplicht en Leerlingenvervoer | 38322 | 47 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/4 Onderwijs/Leerplicht en Leerlingenvervoer/Model Leerplicht en Leerlingenvervoer | 38331 | 134 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/4 Onderwijs/Onderwijs | 38345 | 45 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/4 Onderwijs/Onderwijs/Diagram | 38354 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/4 Onderwijs/Onderwijs/Model Onderwijs | 38361 | 28 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie | 38369 | 37 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed | 38378 | 14 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Archeologie | 38386 | 47 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Archeologie/Model Archeologie | 38395 | 54 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Archief | 38409 | 43 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Archief/Model Archief | 38418 | 38 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Generieke Entiteiten Erfgoed | 38426 | 28 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Generieke Entiteiten Erfgoed/Diagram | 38435 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Generieke Entiteiten Erfgoed/Model Erfgoed Generiek | 38442 | 24 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Monumenten | 38450 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Erfgoed/Monumenten/Model Monumenten | 38457 | 39 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Musea | 38465 | 36 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Musea/Diagram | 38473 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Musea/Model Musea | 38480 | 200 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Sport | 38500 | 46 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/5 Sport, Cultuur en Recreatie/Sport/Model Sport | 38509 | 75 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein | 38523 | 37 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Dak- en thuislozen | 38532 | 45 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Dak- en thuislozen/Diagram | 38541 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Dak- en thuislozen/Model Dak- en thuislozen | 38548 | 118 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Gemeentebegrafenissen | 38565 | 42 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Gemeentebegrafenissen/Model Gemeentebegrafenissen | 38574 | 37 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Generiek Jeugd en Wmo | 38582 | 34 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Generiek Jeugd en Wmo/Model Jeugd en Wmo Generiek | 38591 | 105 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inburgering | 38629 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inburgering/Diagram | 38636 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inburgering/Model Inburgering | 38643 | 2068 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Diensten/Model Diensten | 38956 | 230 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Model Inkomen | 39049 | 527 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Normafwijking/Model Normafwijking | 39108 | 103 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Reden aanvraag/Datatypes | 39143 | 164 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Reden aanvraag/Diagram | 39212 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Reden aanvraag/Reden aanvraag | 39219 | 246 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Inkomen/Terug- en invordering/Model Terug- en invordering | 39308 | 298 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Jeugd | 39429 | 38 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Jeugd/Model Jeugd | 39438 | 33 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Jeugdbescherming en reclassering | 39446 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Jeugdbescherming en reclassering/Diagram | 39453 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Jeugdbescherming en reclassering/Model Jeugdbescherming | 39460 | 39 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Schulden | 39468 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Schulden/Schuldhulpverlening | 39475 | 44 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Schulden/Schuldhulpverlening/Model Schuldhulpverlening | 39484 | 407 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Schulden/Vroegsignalering | 39633 | 14 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Schulden/Vroegsignalering/Diagram | 39641 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Schulden/Vroegsignalering/Model Vroegsignalering | 39648 | 167 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek | 39705 | 34 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Diagram | 39714 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Model Sociaal Domein Generiek | 39721 | 41 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Model Sociaal Domein Generiek/Inkomsten | 39735 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Model Sociaal Domein Generiek/Inkomsten/Datatypes | 39742 | 134 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Model Sociaal Domein Generiek/Inkomsten/Model Inkomsten | 39799 | 235 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Model Sociaal Domein Generiek/Vermogen | 39829 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Model Sociaal Domein Generiek/Vermogen/Datatypes | 39836 | 44 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociaal Domein Generiek/Model Sociaal Domein Generiek/Vermogen/Model Vermogen | 39857 | 54 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociale Teams | 39875 | 48 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Sociale Teams/Model Sociale Teams | 39884 | 65 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Werk | 39902 | 46 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Werk/Diagram | 39911 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Werk/Model Werk | 39918 | 1569 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Wmo | 40185 | 57 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/6 Sociaal Domein/Wmo/Model Wmo | 40194 | 52 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/7 Volksgezondheid en Milieu | 40202 | 28 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/7 Volksgezondheid en Milieu/Afval | 40211 | 38 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/7 Volksgezondheid en Milieu/Afval/Model Afval | 40220 | 24 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing | 40233 | 37 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Beheer Openbare Ruimte | 40242 | 53 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Beheer Openbare Ruimte/Model Basis IMBOR | 40251 | 24 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Beheer Openbare Ruimte/Model Basis IMBOR/Enumeratiesoort | 40259 | 634 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Beheer Openbare Ruimte/Model Basis IMBOR/Model IMBOR | 40444 | 10497 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Beheer Openbare Ruimte/Model Beheer Openbare Ruimte | 41503 | 143 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Bouwen en Wonen | 41522 | 41 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Bouwen en Wonen/Diagram | 41531 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Bouwen en Wonen/Model Wonen | 41538 | 19 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Meldingen Openbare Ruimte | 41546 | 53 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Meldingen Openbare Ruimte/Diagram | 41555 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Omgevingswet | 41562 | 40 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Omgevingswet/Model Omgevingswet | 41571 | 35 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Omgevingswet/Model Omgevingswet/Model Aanvragen en Meldingen | 41579 | 28 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Omgevingswet/Model Omgevingswet/Model Officiele Publicaties | 41587 | 25 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Omgevingswet/Model Omgevingswet/Model Omgevingswet | 41595 | 47 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/8 Volkshuisvesting, Leefomgeving en Stedelijke Vernieuwing/Omgevingswet/Model Omgevingswet/Model Toepasbare Regels | 41609 | 15 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie | 41618 | 39 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Financien | 41627 | 37 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Financien/Model Financien | 41636 | 147 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/HR | 41659 | 41 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/HR/Model HR | 41668 | 1897 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/ICT | 41893 | 38 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/ICT/Model ICT | 41902 | 175 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Inkoop | 41942 | 37 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Inkoop/Diagram | 41951 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Inkoop/Model Inkoop | 41958 | 61 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Organisatie-indeling | 41976 | 35 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Organisatie-indeling/Model Organisatie | 41984 | 35 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Subsidies | 41992 | 46 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Subsidies/Diagram | 42001 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Subsidies/Model Subsidies | 42008 | 41 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Vastgoed | 42016 | 39 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/9 Interne Organisatie/Vastgoed/Model Vastgoed | 42025 | 160 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern | 42052 | 36 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/BAG | 42060 | 50 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/BAG/Model BAG | 42069 | 664 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/Generiek/Model Generiek | 42197 | 55 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RGBZPlus | 42207 | 39 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RGBZPlus/Diagram | 42216 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RGBZPlus/Model RGBZ | 42223 | 29 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RGBZPlus/Model RGBZ/Model Kern RGBZ | 42230 | 131 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus | 42258 | 47 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/Diagram | 42267 | 9 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/Diagram RSGB/Catalogus RSGB/Tekenwijze | 42274 | 249 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model | 42314 | 26 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/Groepattribuutsoort | 42322 | 643 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/Model Kern RSGB | 42445 | 3770 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/Referentielijsten | 42687 | 606 |
| → → Package: Delfts Gemeentelijk Gegevensmodel/99 Kern/RSGBPlus/RSGB Model/archief/Model Kern RSGB | 42796 | 1269 |
