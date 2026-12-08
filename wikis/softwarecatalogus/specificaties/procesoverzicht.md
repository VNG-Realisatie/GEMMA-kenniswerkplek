---
id: procesoverzicht
type: specificaties
bijgewerkt: 2026-12-08
---

# Procesoverzicht

Overkoepelende BPMN-plaat van de Softwarecatalogus: de processen van alle functiegebieden in volgorde, van de overgang naar de nieuwe catalogus tot het raadplegen en de API's, met per actor een baan. Elk proces is een ingeklapt subproces in de kleur van zijn functiegebied, met de PvE-eisen; de uitwerking staat hieronder per functiegebied, in dezelfde kleuren, en bovenaan de pagina van dat functiegebied. Zijpaden (afwijzen, samenvoegen, intrekken, voordoen als een account) staan alleen in die swimlanes. De beheerder van de organisatie is de aanmelder, daarna een aanbod-beheerder of gebruik-beheerder ([Toegangsbeveiliging](toegangsbeveiliging.md)); een bezoeker zoekt het aanbod zonder account. Bron van de plaat: [procesoverzicht.bpmn](platen/procesoverzicht.bpmn) (BPMN 2.0, te openen in een BPMN-editor); de SVG wordt daaruit gemaakt met `tools/bpmn_svg.py`.

![Procesoverzicht](platen/procesoverzicht.svg)

## Data-migratie

Paars. De functioneel beheerder stelt de bijlage en de samenvoegtabel vast, controleert het verslag van de proefmigratie en bevriest de huidige catalogus; de opdrachtnemer migreert binnen twee dagen. Na goedkeuring opent de catalogus, en de beheerders loggen in met hun gemigreerde account en vullen onvolledige gegevens aan. Details: [Data-migratie](data-migratie.md).

![Swimlane: data-migratie](platen/data-migratie-proces.svg)

## Beheren content en configuratie

Blauw. De functioneel beheerder maakt content, past menu, teksten, foutmeldingen en filters aan en stelt het dashboard en het zoeken in, direct en zonder ontwikkelaar. Een gebruiker of bezoeker leest daarna het dashboard met de werkvoorraad, navigeert, zoekt en vult formulieren met toelichting in. Details: [Beheren content en configuratie](beheren-content-en-configuratie.md).

![Swimlane: beheren content en configuratie](platen/beheren-content-en-configuratie-proces.svg)

## Referentiearchitectuur

Groenblauw. De functioneel beheerder importeert een nieuwe GEMMA-release als AMEFF-bestand; de catalogus valideert het, werkt het model bij en ontsluit de concepten in filters, API, uitleg en links naar GEMMA Online. Een gebruiker zoekt op GEMMA-concepten, plot een view of downloadt haar als SVG, en een gebruik-raadpleger exporteert een applicatieoverzicht naar een architectuurtool. Details: [Referentiearchitectuur](referentiearchitectuur.md).

![Swimlane: referentiearchitectuur](platen/referentiearchitectuur-proces.svg)

## Organisatie

Oranje. Een aanbieder meldt haar organisatie aan of neemt de registratie door een derde in beheer; de functioneel beheerder beoordeelt en activeert, voert gemeenten en samenwerkingen zelf op en voegt organisaties samen na een herindeling. Daarna is de organisatie te raadplegen en houdt de aanbod-beheerder haar gegevens bij. Details: [Organisatie](organisatie.md).

![Swimlane: registratie van organisaties](platen/organisatie-proces.svg)

## Toegangsbeveiliging

Rood. Voor een actieve organisatie maakt de functioneel beheerder het eerste beheeraccount; de beheerder van de organisatie voegt gebruikers toe, kiest hun rol en trekt rechten in als een collega vertrekt. Een gebruiker activeert zijn account, kiest de actieve organisatie en werkt binnen zijn rol. Details: [Toegangsbeveiliging](toegangsbeveiliging.md).

![Swimlane: toegangsbeveiliging](platen/toegangsbeveiliging-proces.svg)

## Aanbod

Groen. De aanbod-beheerder registreert en classificeert een applicatie, legt contactpersonen en diensten vast en houdt het aanbod actueel; een gebruik-beheerder kan een ontbrekende applicatie opvoeren namens de aanbieder, die de registratie in beheer neemt of dat weigert. Bezoekers en raadplegers zoeken, filteren en vergelijken het aanbod. Details: [Aanbod](aanbod.md).

![Swimlane: aanbod](platen/aanbod-proces.svg)

## Gebruik

Geel. De gebruik-beheerder legt vast welke applicaties de organisatie gebruikt, met contract, deelnemers en koppelingen, en bevestigt het gebruik dat een aanbieder voorstelt. De gebruik-raadpleger bekijkt het eigen applicatieoverzicht, statistieken en het gebruik bij andere gemeenten. Details: [Gebruik](gebruik.md).

![Swimlane: gebruik](platen/gebruik-proces.svg)

## API en informatiemodel

Grijsbruin. Een externe toepassing leest de OpenAPI-beschrijving en leest het aanbod zonder account, of krijgt een autorisatie om gebruik te lezen en aanbod of gebruik te registreren. De catalogus past rechten en controles toe; de gebruik-beheerder vult aan wat de bron niet levert. Details: [API en informatiemodel](api-en-informatiemodel.md).

![Swimlane: API en informatiemodel](platen/api-en-informatiemodel-proces.svg)
