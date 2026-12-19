---
id: gemma-ggm-markering
type: lijst
titel: Markering GGM-entiteiten
---

# Markering GGM-entiteiten

<!-- Gegenereerd door tools/gemma_ggm.py uit markering.yaml. Wijzig het register, niet deze pagina. -->

Per entiteit van het GGM (2026-vng-ggm-3-0-0) of zij een GEMMA-bedrijfsobject wordt, volgens het plan [GGM 3.0.0 als GEMMA-GGM-model](../../../plannen/2026-12-18-ggm-3-als-gemma-ggm-model.md). De bronnen: de oude markering in het [GEMMA-GGM-model](../bronduidingen/model/2026-vng-gemma-ggm-2024-12-13.md), de match vanuit deze wiki en de [Bedrijfsarchitectuur-wiki](../bronduidingen/overig/2026-vng-bedrijfsobjectenwiki-bedrijfsobjecten.md). Na het filter en de wiki-match valideert de AI elk object; de oude markering en de Bedrijfsarchitectuur-wiki wegen daarin mee.

## Stand

| Grond | BO | Geen BO | Open |
|---|---|---|---|
| besluit van de redacteur | 6 | 11 | 0 |
| filter | 0 | 1389 | 0 |
| match vanuit deze wiki | 9 | 0 | 0 |
| oordeel van de AI | 298 | 647 | 0 |

## Naam en definitie

Naam en definitie van elk BO komen uit een goedgekeurd wiki-element, de GEMMA-tekst, een verbetering door de AI van de GGM-tekst, of de GGM-tekst (besluit 3). Een tekst die afwijkt van het GGM staat hieronder; de GGM-tekst blijft in GGM-naam en GGM-definitie.

| Tekst uit | BO's |
|---|---|
| wiki-element | 11 |
| verbetering door de AI | 144 |
| GGM-tekst | 158 |

### Afwijkend van het GGM

| Entiteit | Beleidsdomein | Uit | Naam | Definitie | Reden |
|---|---|---|---|---|---|
| Bevinding | 1 Veiligheid en Vergunningen | verbetering door de AI |  | De uitkomst van een waarneming of onderzoek die aangeeft wat is geconstateerd bij beoordeling of inspectie. | opmaak (Markdown) verwijderd |
| Heffingsverordening | 1 Veiligheid en Vergunningen | wiki-element |  | Door de gemeenteraad vastgestelde verordening over de heffing en invordering van gemeentelijke belastingen of rechten. | wiki-element heffingsverordening |
| Indiener | 1 Veiligheid en Vergunningen | verbetering door de AI |  | Persoon of organisatie die bij de gemeente een aanvraag of melding indient. | tikfout (meldiing); de GGM-definitie is gelijk aan die van Indiener in Griffie, een ander begrip: deze indiener dient een aanvraag of melding in (relatie met AanvraagOfMelding) |
| MORAanvraagOfMelding | 1 Veiligheid en Vergunningen | verbetering door de AI | MOR-aanvraag of -melding | Een aanvraag of melding die een inwoner of organisatie bij de gemeente doet om een situatie in de openbare ruimte te melden of te laten beoordelen, zoals schade, overlast, een gevaarlijke situatie of een onderhoudsprobleem. | modelleursnaam; opmaak (Markdown) verwijderd. Overwogen namen: Melding openbare ruimte (gangbaar, maar dit object omvat ook aanvragen) |
| OpenbareActiviteit | 1 Veiligheid en Vergunningen | verbetering door de AI | Openbare activiteit | Activiteit in het publieke domein, zoals een evenement, met een begin, een einde en een locatie. | modelleursnaam; de definitie was onvolledig: de attributen (evenementnaam, datumStart, datumEinde, locatieOmschrijving) tonen wat het is |
| VOMAanvraagOfMelding | 1 Veiligheid en Vergunningen | verbetering door de AI | VOM-aanvraag of -melding | Een aanvraag voor een vergunning of een ontheffing, of een melding (VOM staat voor vergunning, ontheffing of melding). | modelleursnaam; de definitie herschreven als één zin met dezelfde inhoud |
| VTH-Melding | 1 Veiligheid en Vergunningen | verbetering door de AI | VTH-melding | Melding over vergunningverlening, toezicht en handhaving, zoals een geconstateerde overtreding. | hoofdletters in naam en definitie; de definitie was onvolledig: de attributen (overtredingscode, verbalisant) tonen wat een VTH-melding is |
| VTHzaak | 1 Veiligheid en Vergunningen | verbetering door de AI | VTH-zaak | Een zaak of dossier binnen de gemeentelijke administratie die betrekking heeft op vergunningverlening, toezicht en handhaving (VTH) van regels en voorschriften in de fysieke leefomgeving. | modelleursnaam; opmaak (Markdown) verwijderd |
| AanvraagOfMelding | 10 Dienstverlening | verbetering door de AI | Aanvraag of melding | Een aanvraag of melding die een inwoner, bedrijf of instelling bij de gemeente indient en die de gemeente behandelt, eventueel als zaak. | modelleursnaam; de GGM-definitie is een technische verwijzing (VJV, REQ_ID), geen definitie; geschreven uit de attributen en relaties (ingediend door Indiener, kan leiden tot Zaak) |
| Balieafspraak | 10 Dienstverlening | verbetering door de AI |  | Een afspraak voor een klantcontact, ongeacht of dat contact al heeft plaatsgevonden. | meervoud en uitweiding; de uitweiding staat ook in de GGM-toelichting |
| ProductOfDienst | 10 Dienstverlening | verbetering door de AI | Product of dienst | Een product of dienst van de gemeente waarvoor een klant een afspraak maakt of contact heeft, met een verwachte afhandeltijd. | modelleursnaam; de GGM-definitie is een technische bronverwijzing (QP_CALENDAR), geen definitie; geschreven uit de attributen en relaties |
| Fractie | Afval | verbetering door de AI |  | Soort afval dat gescheiden wordt ingezameld, zoals gft, papier of glas. | de GGM-definitie (onderdeel, deeltje) is een woordenboekbetekenis zonder de betekenis in de afvalinzameling (relaties met Container, Route en Milieustraat) |
| Pas | Afval | verbetering door de AI | Afvalpas | Pas waarmee een inwoner toegang krijgt tot de milieustraat om afval te storten. | de naam Pas is te algemeen (ook Stadspas is een pas) en de definitie een woordenboekbetekenis; relaties geldig voor Milieustraat en Storting. Overwogen namen: Milieupas |
| Prijsafspraak | Afval | verbetering door de AI |  | Afspraak over de prijzen die in een periode gelden voor het storten of laten ophalen van afval, vastgelegd in prijsregels. | de GGM-definitie (afspraak tussen concurrenten) is inhoudelijk fout: in Afval heeft een prijsafspraak prijsregels per fractie, met een begin- en einddatum |
| Route | Afval | verbetering door de AI |  | Route die wordt gereden om bepaalde afvalfracties op te halen, langs adressen, containers of andere locaties. | uitweiding en tikfout (containters); de opsomming per routesoort hoort in een toelichting |
| Vindplaats | Archeologie | verbetering door de AI |  | Plek waar archeologische resten zijn gevonden. | onvolledig: zonder de archeologische betekenis (Vindplaats hoort bij een archeologisch project) |
| Aanvraag | Archief | wiki-element |  | Verzoek van een belanghebbende aan een bestuursorgaan om een besluit te nemen. | wiki-element aanvraag |
| Uitgever | Archief | verbetering door de AI |  | Persoon of organisatie die een archiefstuk heeft uitgegeven. | woordenboekbetekenis met twee omschrijvingen; relatie heeft Archiefstuk |
| AdresseerbaarObject | BAG | verbetering door de AI | Adresseerbaar object |  | modelleursnaam |
| Ligplaats | BAG | verbetering door de AI |  | Een ligplaats is een door het bevoegde gemeentelijke orgaan als zodanig aangewezen plaats in het water al dan niet aangevuld met een op de oever aanwezig terrein of een gedeelte daarvan, die bestemd is voor het permanent afmeren van een voor woon-, bedrijfsmatige of recreatieve doeleinden geschikt drijvend object. Beschrijving: Een plaats in het water met soms ook een (deel van een) terrein op de oever. Deze plaats moet kunnen worden gebruikt door een drijvend object dat langere tijd daar wordt vastgemaakt. Het drijvende object moet geschikt zijn om in te wonen, om een bedrijf in te hebben of om voor plezier in te verblijven. Bijvoorbeeld een woonboot. De gemeente mag zeggen of er voor de BAG ergens een ligplaats komt. | opmaak: het kopje Definitie aan het begin weg, punt en dubbele punt gezet zoals bij de andere BAG-objecten |
| OpenbareRuimte | BAG | verbetering door de AI | Openbare ruimte |  | modelleursnaam |
| Woonplaats | BAG | verbetering door de AI |  | Een woonplaats is een door het bevoegde gemeentelijke orgaan als zodanig aangewezen en van een naam voorzien gedeelte van het grondgebied van de gemeente. Beschrijving: Een stuk grond binnen de gemeente dat als woonplaats is aangewezen en waaraan de gemeente ook een naam heeft gegeven. | leesteken: punt voor Beschrijving |
| Areaal | Beheer Openbare Ruimte | verbetering door de AI |  | Afgebakend gebied in de openbare ruimte dat als eenheid wordt beheerd en geschouwd. | de GGM-definitie (het verspreidingsgebied van een soort) is een biologische betekenis; in Beheer Openbare Ruimte ligt een areaal in een buurt en wijk en wordt het in schouwrondes gecontroleerd |
| Bouwwerk | Beheer Openbare Ruimte | verbetering door de AI |  | Met de aarde verbonden duurzame constructie die niet valt onder de definities van een pand of kunstwerk. | de GGM-definitie beschrijft gegevens in plaats van het object, met een taalfout (een duurzaam constructie) |
| Drainagestelsel | Beheer Openbare Ruimte | verbetering door de AI |  | Stelsel van drains en bijbehorende voorzieningen om het grondwater op peil te houden. | de GGM-definitie beschrijft een activiteit (het op peil houden) in plaats van het stelsel; delen Drain, Gemaal, Infiltratiereservoir |
| KadastraleMutatie | Beheer Openbare Ruimte | verbetering door de AI | Kadastrale mutatie | Wijziging in de kadastrale registratie. | modelleursnaam; tikfout (kadatrale) |
| MOOR-melding | Beheer Openbare Ruimte | verbetering door de AI |  | Melding aan de wegbeheerder van graafwerkzaamheden aan kabels en leidingen in de openbare ruimte, die de wegbeheerder goedkeurt. | de GGM-definitie beschrijft een proces in plaats van de melding; attributen wegbeheerder, datumGoedkeuring, herstelwerkzaamhedenVereist |
| Melding | Beheer Openbare Ruimte | verbetering door de AI | Beheermelding | Melding van een gebrek of probleem aan een object in de openbare ruimte, door een inwoner of medewerker, met advies en uitvoering van het herstel. | de GGM-definitie (de formulering van een waargenomen feit waaraan een waarde kan worden toegekend) is die van een waarneming; deze melding betreft een beheerobject, met constatering, advies en uitvoerder. De naam Melding is te algemeen naast andere meldingen. Overwogen namen: Melding openbare ruimte (bezet door MOR-aanvraag of -melding), Melding beheerobject |
| Opbreking | Beheer Openbare Ruimte | verbetering door de AI |  | Het openbreken van de weg of de bodem in de openbare ruimte voor werkzaamheden aan kabels en leidingen. | onvolledig (vorm van wegwerkzaamheid); relatie betreft MOOR-melding |
| Gebouw | Bouwen en Wonen | verbetering door de AI | Woningbouwgebouw | Gebouw in een woningbouwplan, met het aantal woningen, kamers en adressen en de duurzaamheidskenmerken. | de GGM-definitie (complex van ruimten voor één huishouden) is die van een woning, terwijl het object een aantal woningen, adressen en kamers heeft en deel is van een plan; de naam Gebouw botst met Pand. Overwogen namen: Gebouw (GGM) |
| Plan | Bouwen en Wonen | verbetering door de AI | Woningbouwplan |  | de naam Plan is te algemeen (Plan van aanpak, omgevingsplan); de definitie past |
| Dienst | Diensten | verbetering door de AI | Dienst Participatiewet | Een dienst uit het aanbod van de gemeente op grond van de Participatiewet die een burger of bedrijf na een aanvraag afneemt, zoals een uitkering. | homoniem: Dienst in ICT is een ander begrip; de GGM-definitie bevat een notitie (Let wel!) |
| Product | Financien | verbetering door de AI | Begrotingsproduct | Onderdeel van de begroting waarin de gemeente activiteiten en middelen bundelt om een doelstelling te bereiken. | de GGM-definitie (resultaat van een proces met een economische waarde) past niet bij dit object, dat bij een doelstelling, begrotingsregel en kostenplaats hoort; de naam Product botst met de producten en diensten van de gemeente |
| Gemeentebegrafenis | Gemeentebegrafenissen | wiki-element |  | Lijkbezorging waarvoor de gemeente zorgt en betaalt omdat niemand anders daarin voorziet. | wiki-element gemeentebegrafenis |
| AOM_AanvraagWmoJeugd | Generiek Jeugd en Wmo | verbetering door de AI | Aanvraag Wmo of Jeugdwet | Aanvraag van een cliënt om ondersteuning op grond van de Wmo of de Jeugdwet, van de start tot de beschikking of de afsluiting. | modelleursnaam; opmaak (Markdown) verwijderd en de definitie gezegd vanuit wat het is, niet als objecttype |
| Beperking | Generiek Jeugd en Wmo | verbetering door de AI |  | Een stoornis of conditie (lichamelijk, zintuiglijk en/of geestelijk) die een normaal maatschappelijk functioneren belemmert en nadelige sociale gevolgen met zich meebrengt. | verkeerde tekens (‚ in plaats van haakjes) |
| Beschikking | Generiek Jeugd en Wmo | wiki-element |  | Besluit van een bestuursorgaan in een concreet geval, zoals het verlenen van een vergunning. | wiki-element beschikking |
| Beschikte Voorziening | Generiek Jeugd en Wmo | verbetering door de AI | Beschikte voorziening |  | hoofdletter in de naam |
| Declaratie | Generiek Jeugd en Wmo | verbetering door de AI | Zorgdeclaratie | Opgave van een zorgaanbieder aan de gemeente van de kosten van geleverde zorg of ondersteuning. | homoniem: dezelfde GGM-definitie als Declaratie in HR, een ander begrip; deze declaratie dient een leverancier in (relatie Ingediend door Leverancier). Overwogen namen: Declaratie zorgaanbieder |
| Levering | Generiek Jeugd en Wmo | verbetering door de AI |  | Levering van zorg of ondersteuning door een zorgaanbieder aan een cliënt, uitgedrukt in eenheden maal tarief. | onvolledige zin en technische notitie (PxQ) |
| Melding Eigen bijdrage | Generiek Jeugd en Wmo | verbetering door de AI | Melding eigen bijdrage | Aangifte van de eventuele eigen bijdrage. | hoofdletter in de naam; tikfout (evetuele) |
| PGB-Toekenning | Generiek Jeugd en Wmo | verbetering door de AI | PGB-toekenning | Toekenning van een voorziening met als leveringsvorm een persoonsgebonden budget (pgb), zoals de gemeente die aan de SVB doorgeeft. | hoofdletter in de naam; de GGM-definitie is een technische notitie met een tikfout (Toekenninsgbericht) en een link |
| Toewijzing | Generiek Jeugd en Wmo | verbetering door de AI |  | Opdracht van de gemeente aan een zorgaanbieder om een toegekende voorziening aan een cliënt te leveren. | de GGM-definitie omschrijft toewijzing met toewijzing en verwijst naar een link |
| Verzoek om Toewijzing | Generiek Jeugd en Wmo | verbetering door de AI | Verzoek om toewijzing | Verzoek van een zorgaanbieder aan de gemeente om een voorziening voor een cliënt toe te wijzen. | hoofdletter in de naam; link en portaalnaam uit de definitie |
| Voorziening | Generiek Jeugd en Wmo | verbetering door de AI |  | Vorm van zorg of ondersteuning die de gemeente op grond van de Wmo of de Jeugdwet kan toekennen. | onvolledig (middel om services in te vullen); attributen wet, productcode, relatie met Beschikte voorziening |
| Erfgoed Object | Generieke Entiteiten Erfgoed | verbetering door de AI | Erfgoedobject |  | modelleursnaam |
| Aanwezige Deelnemer | Griffie | verbetering door de AI | Aanwezige deelnemer | Iemand die meedoet aan een college- of raadsvergadering. | hoofdletter in de naam; tikfout (eencollege) |
| Collegelid | Griffie | verbetering door de AI |  | Iemand die behoort tot het college van burgemeester en wethouders. | taalfout (behoort het college) |
| Indiener | Griffie | verbetering door de AI | Indiener raadsstuk | Raadslid, collegelid of andere persoon die een raadsstuk indient, zoals een motie, amendement of raadsvoorstel. | homoniem: dezelfde GGM-definitie als Indiener in 1 Veiligheid en Vergunningen, een ander begrip; deze indiener heeft een raadsstuk en is raadslid, collegelid of een ander persoon. Overwogen namen: Indiener (Griffie) |
| Raadslid | Griffie | verbetering door de AI |  | Iemand die behoort tot de gemeenteraad. | taalfout (behoort de gemeenteraad) |
| Stemming | Griffie | verbetering door de AI |  | Het uitbrengen van stemmen over een raadsstuk of agendapunt in een vergadering, met de uitslag. | de GGM-definitie is een woordenboekomschrijving; relaties met Raadsstuk en Agendapunt, attribuut resultaat |
| Beoordeling | HR | verbetering door de AI |  | Het oordeel van een leidinggevende over het functioneren van een werknemer. | de GGM-definitie spreekt over een leerling, terwijl de relaties Werknemer noemen (beoordeling van, beoordeeld door) |
| Declaratie | HR | verbetering door de AI | Onkostendeclaratie | Opgave van een werknemer van gemaakte kosten die de werkgever vergoedt. | homoniem: dezelfde GGM-definitie als Declaratie in Generiek Jeugd en Wmo, een ander begrip; deze declaratie dient een werknemer in. Overwogen namen: Declaratie werknemer |
| Disciplinaire Maatregel | HR | verbetering door de AI | Disciplinaire maatregel |  | hoofdletter in de naam |
| Individueel Keuzebudget | HR | verbetering door de AI | Individueel keuzebudget |  | hoofdletter in de naam |
| Dienst | ICT | verbetering door de AI | ICT-dienst |  | homoniem: Dienst in Diensten is een ander begrip; de GGM-definitie past |
| Netwerkcomponent | ICT | verbetering door de AI |  | Een hardware- of softwareonderdeel dat een specifieke functie vervult binnen een netwerk om communicatie, gegevensuitwisseling of het beheer van netwerkverkeer mogelijk te maken. | opmaak (Markdown) verwijderd |
| Asielstatushouder | Inburgering | verbetering door de AI |  | Inburgeringsplichtige die als asielzoeker een verblijfsvergunning heeft gekregen. | onvolledig: rechtmatig verblijf heeft elke inburgeringsplichtige; het onderscheid is de asielstatus. Hoofdletter verwijderd |
| Brede Intake | Inburgering | verbetering door de AI | Brede intake |  | hoofdletter in de naam |
| Gezinsmigrant en Overige migrant | Inburgering | verbetering door de AI | Gezinsmigrant of overige migrant | Inburgeringsplichtige die als gezinsmigrant of overige migrant naar Nederland is gekomen, en geen asielstatushouder is. | modelleursnaam; de GGM-definitie is een modelleursnotitie (Object Inburgeraar is gespecialiseerd in …), geen definitie |
| Inburgeraar | Inburgering | verbetering door de AI |  | Nieuwkomer die inburgeringsplichtig is en door de gemeente bij de inburgering wordt begeleid. | de GGM-definitie beschrijft wat de gemeente doet, niet wie de inburgeraar is |
| InburgeringsAanbod | Inburgering | verbetering door de AI | Inburgeringsaanbod |  | modelleursnaam |
| Ontheffing | Inburgering | verbetering door de AI | Ontheffing inburgeringsplicht |  | homoniem: Ontheffing in Werk is een ander begrip |
| Voorbereiding op Inburgering | Inburgering | verbetering door de AI | Voorbereiding op inburgering |  | hoofdletter in de naam |
| Vrijstelling | Inburgering | verbetering door de AI | Vrijstelling inburgeringsplicht |  | homoniem: Vrijstelling in Leerplicht en Leerlingenvervoer is een ander begrip |
| Aanbesteding | Inkoop | verbetering door de AI |  | Procedure waarmee de gemeente een opdracht in de markt zet en een leverancier kiest: onderhands, nationaal of Europees. | onvolledige zin (Kan een … aanbesteding) |
| Aanbesteding Inhuur | Inkoop | verbetering door de AI | Aanbesteding inhuur |  | hoofdletter in de naam |
| Aanvraag Inkooporder | Inkoop | verbetering door de AI | Aanvraag inkooporder | Intern verzoek om een inkooporder te plaatsen voor goederen of diensten. | hoofdletter in de naam; de GGM-definitie noemt alleen het formulier |
| Gunning | Inkoop | verbetering door de AI |  | Besluit waarmee de gemeente een opdracht na een aanbesteding, of voor de levering van personeel, aan een leverancier toekent. | onvolledige zin; omschrijft gunning met gunning |
| Inschrijving | Inkoop | verbetering door de AI | Aanbestedingsinschrijving |  | homoniem: Inschrijving in Onderwijs is een ander begrip |
| Offerteaanvraag | Inkoop | verbetering door de AI |  | Verzoek van de gemeente aan een of meer leveranciers om een offerte uit te brengen. | onvolledig (aanbesteding bij inschrijving); attributen datumAanvraag, datumSluiting, relatie gericht aan Leverancier |
| Aanvraag Leerlingenvervoer | Leerplicht en Leerlingenvervoer | verbetering door de AI | Aanvraag leerlingenvervoer |  | hoofdletter in de naam |
| Beschikking Leerlingenvervoer | Leerplicht en Leerlingenvervoer | verbetering door de AI | Beschikking leerlingenvervoer |  | hoofdletter in de naam |
| Beslissing | Leerplicht en Leerlingenvervoer | verbetering door de AI | Beslissing leerplicht | Beslissing van de leerplichtambtenaar over een leerling, bijvoorbeeld op een aanvraag om verlof. | de GGM-definitie is een algemene beslistheoretische omschrijving; dit object hoort bij de leerplichtambtenaar, een leerling, een school en een aanvraag of melding. De naam Beslissing is te algemeen. Overwogen namen: Leerplichtbeslissing |
| HALT-verwijzing | Leerplicht en Leerlingenvervoer | verbetering door de AI | Halt-verwijzing | Verwijzing van een jongere van 12 tot 18 jaar die een licht strafbaar feit heeft gepleegd naar Halt. | schrijfwijze Halt; de GGM-definitie beschrijft de jongeren, niet de verwijzing |
| Klacht Leerlingenvervoer | Leerplicht en Leerlingenvervoer | verbetering door de AI | Klacht leerlingenvervoer |  | hoofdletter in de naam |
| Procesverbaal Onderwijs | Leerplicht en Leerlingenvervoer | verbetering door de AI | Proces-verbaal onderwijs | Een officieel document dat een overtreding van de Leerplichtwet vastlegt. | spelling (proces-verbaal, Leerplichtwet) |
| Vrijstelling | Leerplicht en Leerlingenvervoer | verbetering door de AI | Vrijstelling leerplicht |  | homoniem: Vrijstelling in Inburgering is een ander begrip |
| Ziekmelding Leerlingenvervoer | Leerplicht en Leerlingenvervoer | verbetering door de AI | Ziekmelding leerlingenvervoer |  | hoofdletter in de naam |
| Regeling | Model Inkomen | verbetering door de AI | Inkomensregeling |  | homoniem: Regeling is in deze wiki de wet of verordening (de GGM-entiteit Regeling in Inkomen is daar als homoniem benoemd) |
| Beschermde Status | Monumenten | verbetering door de AI | Beschermde status | Status van de bescherming van een monument. Een monument of erfgoed is een overblijfsel van kunst, cultuur, architectuur of nijverheid dat van algemeen belang wordt geacht vanwege de historische, volkskundige, artistieke, wetenschappelijke, industrieel-archeologische of andere sociaal-culturele waarde. Een rijks-, provinciaal of gemeentelijk monument is beschermd op grond van een besluit van respectievelijk het Ministerie van OCW, de provincie of de gemeente. | hoofdletter in de naam; de laatste zin was onaf (eindigde op een komma) |
| Balieverkoop | Musea | verbetering door de AI |  | Verkoop van een product, zoals een toegangskaartje, aan de balie van een museum. | onvolledig (verkoop aan de balie) |
| Belanghebbende | Musea | verbetering door de AI | Belanghebbende museumobject | Persoon of organisatie met een belang in een museumobject, zoals de eigenaar of de bruikleengever, in een periode. | de GGM-definitie is die van een belanghebbende bij een besluit (Awb); dit object heeft een museumobject, met een begin- en einddatum. De naam botst met de belanghebbende uit de Awb |
| Incident | Musea | verbetering door de AI | Museumincident |  | homoniem: Incident in Sociaal Domein Generiek is een ander begrip |
| Museumobject | Musea | verbetering door de AI |  | Beschrijving van een fenomeen in de werkelijkheid met een zekere cultuurhistorische waarde die deel uitmaakt van de cultuurhistorische objectindex. Een museumobject kan gedefinieerd worden als een object met betrekking tot gebouwd, archeologisch, roerend of cultuurlandschappelijk erfgoed. Denk hierbij bijvoorbeeld aan een gebouwd of archeologisch rijksmonument, een schilderij of een beschermd stads- of dorpsgezicht. | tikfouten (culthuurhistorisch, gedifiniëerd) |
| Programma | Musea | verbetering door de AI | Museumprogramma |  | homoniem: Programma in Organisatie-indeling is een ander begrip |
| Boete | Normafwijking | verbetering door de AI |  | Een boete is de uitkomst van een onderzoek naar rechtmatigheid. Dit leidt in principe tot een terug te vorderen bedrag. | de GGM-definitie bevat na deze twee zinnen een modelleursverantwoording met tikfouten (ondekte, geschifte) |
| Maatregel | Normafwijking | verbetering door de AI |  | Een besluit of handeling waarmee een bestuursorgaan of rechter ingrijpt om een doel te bereiken, een probleem op te lossen of een regel te handhaven. | opmaak (Markdown) verwijderd |
| Normafwijking | Normafwijking | verbetering door de AI |  | Het constateren dat een bijstandsgerechtigde afwijkt van de verplichtingen die verbonden zijn aan het recht op bijstand (bijvoorbeeld de arbeids- of inlichtingenplicht), wat aanleiding kan geven tot een maatregel op de uitkering. | opmaak (Markdown) verwijderd |
| Bevoegd Gezag | Omgevingswet | verbetering door de AI | Bevoegd gezag |  | hoofdletter in de naam |
| Juridische Regel | Omgevingswet | verbetering door de AI | Juridische regel |  | hoofdletter in de naam |
| Toepasbare Regel | Omgevingswet | verbetering door de AI | Toepasbare regel | Regel, afgeleid uit juridische regels, waarmee een vragenboom bepaalt of een vergunning of melding nodig is en welke gegevens en documenten moeten worden aangeleverd. | hoofdletter in de naam; de GGM-definitie is een modelleursnotitie met voorbeelden |
| Verzoek | Omgevingswet | verbetering door de AI |  | Een vraag aan het bevoegd gezag om een specifiek product of een specifieke dienst te leveren. | tikfout (speficieke) |
| Inschrijving | Onderwijs | verbetering door de AI | Onderwijsinschrijving |  | homoniem: Inschrijving in Inkoop is een ander begrip |
| Ouder Of Verzorger | Onderwijs | verbetering door de AI | Ouder of verzorger |  | hoofdletters in de naam |
| School | Onderwijs | verbetering door de AI |  | Onderwijsinstelling of een vestiging daarvan waar leerlingen onderwijs volgen. | de GGM-definitie (een gebouw) past niet bij de relaties: een school heeft inschrijvingen, uitschrijvingen, verzuimmeldingen en een onderwijssoort |
| Uitschrijving | Onderwijs | verbetering door de AI |  | Beëindiging van een inschrijving van een leerling bij een school. | spelling (Beeindiging) |
| Programma | Organisatie-indeling | verbetering door de AI |  | Een tijdelijke, flexibele organisatiestructuur, die is opgezet om de implementatie van een verzameling met elkaar samenhangende projecten en activiteiten te coördineren, te sturen en te controleren teneinde te zorgen voor de realisatie van de eindresultaten en benefits die zijn gerelateerd aan de strategische doelstellingen van de organisatie. | verkeerde tekens (co√∂rdineren) |
| MulderFeit | Parkeren | verbetering door de AI | Mulderfeit |  | modelleursnaam |
| Parkeervergunning | Parkeren | verbetering door de AI |  | Officiële toestemming om op een bepaalde plek te parkeren. | spelling (Officiele) en spreektaal |
| Bedrijfsproces | RGBZPlus | verbetering door de AI |  | Reeks opeenvolgend uit te voeren activiteiten die bijdraagt aan een specifiek resultaat, zoals de levering van een product of dienst. | tikfout (product of product of dienst) |
| Besluit | RGBZPlus | wiki-element |  | Schriftelijke beslissing van een bestuursorgaan met rechtsgevolg, voor een concreet geval of van algemene strekking. | wiki-element besluit |
| Betaling | RGBZPlus | verbetering door de AI |  | Het overhandigen of overboeken van geld in ruil voor een goed of dienst. | tikfout (onderhandigen) |
| Heffing | RGBZPlus | wiki-element |  | Een door de overheid opgelegde verplichting tot betaling. | wiki-element heffing |
| Klantcontact | RGBZPlus | verbetering door de AI |  | Contactmoment tussen een klant en de gemeente dat werkelijk heeft plaatsgevonden, bijvoorbeeld aan de balie of aan de telefoon. | de GGM-definitie is een uitweiding over balieafspraken en telefoontjes |
| OrganisatorischeEenheid | RGBZPlus | verbetering door de AI | Organisatorische eenheid |  | modelleursnaam |
| Briefadres | RSGBPlus | wiki-element |  | Adres waar post voor een ingeschreven persoon zonder woonadres in ontvangst wordt genomen door een briefadresgever. | wiki-element briefadres |
| IngeschrevenPersoon | RSGBPlus | wiki-element | Ingeschreven persoon | Persoon die in de basisregistratie personen is ingeschreven, als ingezetene of als niet-ingezetene. | wiki-element ingeschreven-persoon |
| KadastraalPerceel | RSGBPlus | verbetering door de AI | Kadastraal perceel |  | modelleursnaam |
| KadastraleOnroerendeZaak | RSGBPlus | verbetering door de AI | Kadastrale onroerende zaak |  | modelleursnaam |
| MaatschappelijkeActiviteit | RSGBPlus | verbetering door de AI | Maatschappelijke activiteit |  | modelleursnaam |
| NatuurlijkPersoon | RSGBPlus | verbetering door de AI | Natuurlijk persoon | Een mens als drager van rechten en plichten, ingeschreven in de basisregistratie personen of niet. | modelleursnaam; de GGM-definitie noemt alleen de subtypen |
| NederlandseNationaliteitIngeschrevenPersoon | RSGBPlus | wiki-element | Nederlanderschap | De Nederlandse nationaliteit van een persoon, verkregen van rechtswege, door optie of door naturalisatie, tot het verlies ervan. | wiki-element nederlanderschap |
| NietNatuurlijkPersoon | RSGBPlus | verbetering door de AI | Niet-natuurlijk persoon | Een rechtspersoon, samenwerkingsverband of andere organisatie die rechten en plichten kan hebben, ingeschreven in het Handelsregister of buitenlands. | modelleursnaam; de GGM-definitie noemt alleen de subtypen |
| Rechtspersoon | RSGBPlus | verbetering door de AI | Persoon | Een natuurlijk persoon of een niet-natuurlijk persoon. | de GGM-naam Rechtspersoon is in het recht een niet-natuurlijk persoon (BW boek 2), terwijl dit object ook natuurlijke personen omvat; het RSGB noemt het Subject. Overwogen namen: Subject (RSGB), Rechtssubject |
| Reisdocument | RSGBPlus | wiki-element |  | Document van het Koninkrijk op naam van een persoon waarmee hij kan reizen en zich kan identificeren, zoals een paspoort of identiteitskaart. | wiki-element reisdocument |
| VerblijfadresIngeschrevenPersoon | RSGBPlus | wiki-element | Verblijfplaats | Het adres waar een ingeschreven persoon woont of, zonder woonadres, zijn post ontvangt, met de periode waarin dat adres geldt. | wiki-element verblijfplaats |
| Verblijfstitel | RSGBPlus | verbetering door de AI |  | Rechtsgrond op basis waarvan iemand bevoegd is in een land te verblijven. | de GGM-definitie bevat een modelleursopmerking (Key2Burgerzaken, RSGB 3.0) |
| WOZ-Waarde | RSGBPlus | verbetering door de AI | WOZ-waarde |  | hoofdletter in de naam |
| Contactpersoon | Schuldhulpverlening | verbetering door de AI |  | Persoon bij een organisatie, zoals een schuldhulporganisatie, die het aanspreekpunt is voor de gemeente. | de GGM-definitie omschrijft contactpersoon met contactpersoon |
| Leefsituatie | Schuldhulpverlening | verbetering door de AI |  | De combinatie van factoren zoals schulden, ondernemerschap, een partner en inkomen, die samen de sociale en economische omstandigheden van een persoon bepalen. | de tweede zin van de GGM-definitie is een modelleursopmerking |
| Moratorium | Schuldhulpverlening | verbetering door de AI |  | Afkoelingsperiode van hoogstens zes maanden, op verzoek uitgesproken door de rechter, waarin een schuldeiser zijn inningsmogelijkheden niet mag gebruiken, zodat het minnelijk traject kan doorgaan. | de GGM-definitie begint met de datum van het verzoek en is een uitleg in meer zinnen |
| Ondernemer | Schuldhulpverlening | verbetering door de AI |  | Een individu dat goederen of diensten levert aan anderen om winst te maken. | tikfout (die die) |
| PlanVanAanpak | Schuldhulpverlening | verbetering door de AI | Plan van aanpak | Document met de hulpvraag van de persoon, de voorgestelde ondersteuning, eventuele doorverwijzingen en de voorwaarden voor schuldhulpverlening. | modelleursnaam; de GGM-definitie is een opsomming met opmaaktekens en spreektaal |
| Schuld | Schuldhulpverlening | verbetering door de AI |  | Een schuld is een financiële verplichting waarbij een persoon nu of in de toekomst een bedrag moet betalen aan een derde. In het kader van schuldhulpverlening wordt over een schuld gesproken als de persoon niet aan deze verplichting kan voldoen. | leesteken (dubbele punt aan het eind) |
| Schuldhulptraject | Schuldhulpverlening | verbetering door de AI |  | Het geheel van stappen in de schuldhulpverlening aan een persoon, van aanmelding en stabilisatie tot schuldregeling en nazorg. | de GGM-definitie is een algemene omschrijving van een traject; relaties bevat Aanmelding, Stabilisatie, Schuldregeling, Nazorg |
| WSNP-traject | Schuldhulpverlening | verbetering door de AI |  | Traject onder de Wet schuldsanering natuurlijke personen (Wsnp) waarin iemand met problematische schulden onder toezicht van een bewindvoerder zo veel mogelijk aflost en daarna een schone lei kan krijgen. | de GGM-definitie omschrijft de wet, niet het traject, met een taalfout (een wettelijk regeling) |
| Client | Sociaal Domein Generiek | verbetering door de AI | Cliënt |  | spelling (Client) |
| Clientbegeleider | Sociaal Domein Generiek | verbetering door de AI | Cliëntbegeleider | De persoon die verantwoordelijk is voor het opstellen en uitvoeren van het ondersteuningsplan in samenwerking met de cliënt en personen uit zijn of haar omgeving. | spelling (Client, samenwering) |
| Draagkracht | Sociaal Domein Generiek | verbetering door de AI |  | Het deel van het inkomen of vermogen van een persoon dat hij zelf kan bijdragen in de kosten, bijvoorbeeld van bijzondere bijstand, vastgesteld voor een jaar. | de GGM-definitie bevat vraagtekens, spreektaal en een modelleursopmerking |
| Eigen bijdrage | Sociaal Domein Generiek | verbetering door de AI |  | Bedrag dat een persoon zelf betaalt in de kosten van een voorziening, bijvoorbeeld via het CAK of voor kinderopvang. | de GGM-definitie omschrijft eigen bijdrage met eigen bijdrage |
| Huishouden | Sociaal Domein Generiek | verbetering door de AI | Feitelijk huishouden |  | homoniem: de naam komt uit de markering (zie de reden daar); de GGM-definitie past |
| Incident | Sociaal Domein Generiek | verbetering door de AI |  | Een afzonderlijke gebeurtenis of voorval dat afwijkt van de normale gang van zaken, vaak onverwacht of onvoorzien. | opmaak (Markdown) verwijderd |
| Inkomstencomponent | Sociaal Domein Generiek | verbetering door de AI |  | Een deel van de totale inkomsten van een persoon uit één bron, zoals loon, alimentatie, een uitkering of een vergoeding, met het bedrag, de periode en de boekingsdatum. | de GGM-definitie is een lange uitleg over loon-in en loon-over |
| Stadspas | Sociaal Domein Generiek | verbetering door de AI |  | Pas waarmee inwoners met een laag inkomen korting of gratis toegang krijgen tot voorzieningen en activiteiten in de gemeente. | de GGM-definitie is een opmerking (Te specifiek, voorstel gemeentepas?), geen definitie |
| Vermogenscomponent | Sociaal Domein Generiek | verbetering door de AI |  | Een onderdeel van het totale vermogen van een persoon of huishouden dat afzonderlijk wordt weergegeven, zoals spaargeld, beleggingen, eigen woning of pensioenvermogen. | opmaak (Markdown) verwijderd |
| SociaalTeamDossier | Sociale Teams | verbetering door de AI | Sociaalteamdossier | Dossier van een sociaal team over een inwoner of gezin, met de gegevens over ondersteuning, gesprekken, interventies en de ontwikkeling van de casus. | modelleursnaam; opmaak (Markdown) en modelleurstaal (dossier-entiteit binnen het Model Sociale Teams) verwijderd |
| Binnenlocatie | Sport | verbetering door de AI |  | Sportaccommodatie binnen een gebouw, zoals een sporthal of gymzaal. | onvolledig (locatie binnen een gebouw); attributen sporthal, gymzaal |
| Subsidie | Subsidies | verbetering door de AI |  | Aan derden toegekende financiële middelen, bestemd voor het uitvoeren van bepaalde activiteiten. | spelling (financiele) |
| Aflossing | Terug- en invordering | verbetering door de AI |  | De betaling van een afgesproken of opgelegd bedrag op een vordering, in het kader van een aflossingsafspraak of eenzijdig opgelegd, zoals verrekening of beslag op loon. | tikfout (aflos-sing) en modelleursopmerking |
| Aflossingsplan | Terug- en invordering | verbetering door de AI |  | Een aflossingsplan bevat alle afspraken tussen de gemeente en de debiteur over op welke vordering hij of zij wanneer welk bedrag aflost. | tikfouten (per wanneer, ontbrekende spatie); het voorbeeld over het dwangbevel hoort in een toelichting |
| Afschrijving | Terug- en invordering | verbetering door de AI |  | Het afschrijven van een oninbare vordering waarvoor geen perspectief op invordering is, met de reden. | de GGM-definitie is een uitleg in losse zinnen, geen definitie |
| Debiteur | Terug- en invordering | verbetering door de AI | Invorderingsdebiteur |  | homoniem: de naam komt uit de markering (zie de reden daar); de GGM-definitie past |
| Kwijtschelding | Terug- en invordering | verbetering door de AI |  | Het kwijtschelden van het restant van een vordering, bijvoorbeeld als de debiteur zich 36 maanden aan de betaalafspraken heeft gehouden. | de GGM-definitie loopt over in tussenkopjes en notities zonder spaties |
| Vordering | Terug- en invordering | verbetering door de AI |  | Een eis op een persoon die een bedrag (terug) moet betalen aan de gemeente in het kader van de bijstand of een bijstandsgerelateerde uitkering. | de GGM-definitie loopt over in modelleursopmerkingen zonder spaties |
| Eigenaar | Vastgoed | verbetering door de AI |  | Persoon die het eigendom heeft van een gebouw of stuk grond, met alle rechten daarvan. | de GGM-definitie omschrijft eigenaar met eigenaar |
| Inspectie | Vastgoed | verbetering door de AI | Vastgoedinspectie |  | homoniem: Inspectie in 1 Veiligheid en Vergunningen is een ander begrip |
| Vastgoed Contract | Vastgoed | verbetering door de AI | Vastgoedcontract | Overeenkomst tussen de gemeente en een andere partij over de huur, pacht of het gebruik van vastgoed, met looptijd, bedrag en opzegtermijn. | modelleursnaam; de GGM-definitie is een algemene uitleg van een contract in spreektaal |
| Vastgoedobject | Vastgoed | verbetering door de AI |  | Perceel of vastgoed waarop de gemeente een zakelijk recht heeft, en dat eventueel is verhuurd, verpacht of anderszins in gebruik gegeven aan een derde partij. | tikfout (anderzinds) en een onaffe zin |
| Verhuurbaar Eenheid | Vastgoed | verbetering door de AI | Verhuurbare eenheid |  | taalfout in de naam |
| WOZ-Belang | Vastgoed | verbetering door de AI | WOZ-belang | De aanwijzing van een persoon door de gemeente als belanghebbende eigenaar, gebruiker of medebelanghebbende van een WOZ-object. | hoofdletter in de naam; de eerste zin van de GGM-definitie is een woordenboekbetekenis van belang |
| Vroegsignaalzaak | Vroegsignalering | verbetering door de AI |  | Een vroegsignaalzaak is een procesmatige eenheid binnen de gemeentelijke organisatie waarin de behandeling van één of meer vroegsignalen is ondergebracht. De vroegsignaalzaak omvat alle handelingen die de gemeente verricht naar aanleiding van het ontvangen vroegsignaal, zoals het vastleggen van het signaal, het uitvoeren van een eerste beoordeling, het leggen van contact met de inwoner, het registreren van contactpogingen en -resultaten, en het eventueel toeleiden naar schuldhulpverlening of andere passende ondersteuning. | taalfouten (is procesmatige eenheid, vroegsigna(a)len is/zijn) |
| Ontheffing | Werk | verbetering door de AI | Ontheffing arbeidsverplichtingen |  | homoniem: Ontheffing in Inburgering is een ander begrip |
| Reintegratievoorziening | Werk | verbetering door de AI | Re-integratievoorziening |  | spelling |
| Werkzoekende | Werk | verbetering door de AI |  | Persoon die werk zoekt en door de gemeente naar arbeid wordt begeleid, met diens arbeidspositie, bemiddelbaarheid en begeleidingsbehoefte. | de GGM-definitie noemt een werkprofiel, terwijl de naam een persoon noemt |

## Geen BO per type

| Type | Wat | Relaties (besluit 1) | Aantal |
|---|---|---|---|
| Variant | specialisatie, duplicaat, archiefkopie of kopie van één BO (`variant_van`) | Variant | 185 |
| Deel | onderdeel, fase of regel van één BO | Opgaan | 142 |
| Eigenschap | eigenschap, status of gegevensgroep | Opgaan | 99 |
| Koppeling | relatieklasse of rol | Schakel | 14 |
| Gebeurtenis | gebeurtenis | Opgaan of Schakel | 10 |
| Indeling | classificatie of typering | Gedeeld | 93 |
| Referentie | referentiegegeven, statistiek, geen gebruik | Gedeeld of Uiteinde | 24 |
| Verzamelbegrip | modelleursbegrip, IMBOR-detail | Overerving of Gedeeld | 33 |
| Hulpmiddel | drager, hulpmiddel, bedrijfsmiddel, technisch, modelleursnaam | Gedeeld of Uiteinde | 58 |

## Bedrijfsobjecten per beleidsdomein

### 1 Veiligheid en Vergunningen

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| AOMStatus | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Activiteit Omgevingswet | nee | oordeel van de AI | Variant van Activiteit (Omgevingswet) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| BOA | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Bevinding | ja | oordeel van de AI |  | uitkomst van een inspectie die de gemeente bij toezicht vastlegt en opvolgt; de Bedrijfsarchitectuur-wiki ziet het ook als BO |
| Combibon | nee | oordeel van de AI | Variant van VTH-Melding (1 Veiligheid en Vergunningen) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Fietsregistratie | nee | oordeel van de AI | Variant van VTH-Melding (1 Veiligheid en Vergunningen) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Heffinggrondslag | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Heffingsverordening | ja | match vanuit deze wiki |  |  |
| Indiener | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Inspectie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Ligplaatsontheffing | ja | oordeel van de AI |  | ontheffing die de gemeente verleent, met een eigen looptijd (stickernummer) |
| MORAanvraagOfMelding → MOR-aanvraag of -melding | ja | oordeel van de AI |  | melding openbare ruimte (MOR): een eigen begrip met een eigen werkwijze, niet alleen een soort aanvraag |
| OpenbareActiviteit → Openbare activiteit | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Precario | nee | oordeel van de AI | Indeling | oud BO, valt af want het criterium faalt duidelijk: een soort belasting zonder attributen; het object waarmee de gemeente werkt is de aanslag |
| Producttype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| SubProducttype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| VOMAanvraagOfMelding → VOM-aanvraag of -melding | ja | oordeel van de AI |  | aanvraag of melding voor een vergunning of ontheffing (VOM), met dossiernummer en eigen behandeling |
| VTH-Melding → VTH-melding | ja | oordeel van de AI |  | melding over vergunningen, toezicht of handhaving, met eigen afhandeling (sepot) en relaties met object en BOA |
| VTHAanvraagOfMelding | nee | oordeel van de AI | Variant van VOMAanvraagOfMelding (1 Veiligheid en Vergunningen) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| VTHzaak → VTH-zaak | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Vaartuig | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| WABOAanvraagOfMelding | nee | oordeel van de AI | Variant van VOMAanvraagOfMelding (1 Veiligheid en Vergunningen) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Waarneming | nee | oordeel van de AI | Variant van VTH-Melding (1 Veiligheid en Vergunningen) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| WoonfraudeAanvraagOfMelding | nee | oordeel van de AI | Variant van AanvraagOfMelding (10 Dienstverlening) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: melding van woonfraude: een soort aanvraag of melding zonder eigen gegevens of relaties |
| WoonoverlastAanvraagOfMelding | nee | oordeel van de AI | Variant van AanvraagOfMelding (10 Dienstverlening) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: melding over woonoverlast: een soort aanvraag of melding zonder eigen gegevens of relaties |

### 10 Dienstverlening

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| AanvraagOfMelding → Aanvraag of melding | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Aanvraagdata | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: veldwaarde van een aanvraagformulier (definitie is een tabelnaam) |
| Afspraakstatus | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: status van een balieafspraak |
| Artikel | nee | besluit van de redacteur | Referentie | Oud BO zonder attributen of relaties in het GGM; de Bedrijfsarchitectuur-wiki zegt niets. Een gemeente publiceert wel artikelen (nieuws, gemeentepagina), maar het GGM laat geen gebruik zien. Advies: geen BO. |
| Balieafspraak | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| ExterneBron | nee | oordeel van de AI | Referentie | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Formuliersoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Formuliersoortveld | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Klantbeoordeling | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Klantbeoordelingreden | nee | oordeel van de AI | Indeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| MOR-AanvraagOfMelding | nee | oordeel van de AI | Variant van AanvraagOfMelding (10 Dienstverlening) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Onderwerp | nee | oordeel van de AI | Indeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: indeling van aanvragen en meldingen naar onderwerp |
| ProductOfDienst → Product of dienst | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Telefoononderwerp | nee | oordeel van de AI | Indeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: indeling van telefooncontacten naar onderwerp |
| Telefoonstatus | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Telefoontje | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: registratie van het telefoonsysteem; het gesprek mondt uit in een Klantcontact, dat het BO is |

### 3 Economie

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Contact | nee | oordeel van de AI | Gebeurtenis | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Hotel | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Hotelbezoek | nee | oordeel van de AI | Referentie | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: statistisch gegeven over hotelverblijf, geen object dat de gemeente behandelt |
| Verkooppunt | nee | oordeel van de AI | Variant van Vestiging (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een vestiging waar iets wordt verkocht; alleen het attribuut winkelformule |
| Werkgelegenheid | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: kengetal van een vestiging (aantallen werkzame personen) |
| Winkelvloeroppervlak | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |

### 99 Kern

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Foto | nee | oordeel van de AI | Hulpmiddel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: beeldbestand bij andere objecten (VTH-melding, monument, erfgoed); geen eigen begrip in het gemeentelijk werk |
| Gebied | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Gebiedengroep | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Lijn | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Lijnengroep | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Locatie | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: ruimtelijke afbakening van een ander object (regel, activiteit, verzoek); in Onderwijs is Locatie al geen BO |
| Periode | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: tijdsduur van een ander object |
| Punt | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Puntengroep | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Video-opname | nee | oordeel van de AI | Hulpmiddel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: beeldbestand bij andere objecten (vergadering, erfgoed); geen eigen begrip in het gemeentelijk werk |

### Afval

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Categorie | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Container | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Containertype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Fractie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Locatie | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: halteplaats op een inzamelroute |
| Melding | nee | oordeel van de AI | Variant van AanvraagOfMelding (10 Dienstverlening) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: afvalmelding: een soort aanvraag of melding |
| Milieustraat | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Ophaalmoment | nee | oordeel van de AI | Gebeurtenis | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een stop tijdens een rit, met alleen tijdstip en gewicht |
| Pas → Afvalpas | ja | oordeel van de AI |  | afvalpas die de gemeente aan een huishouden verstrekt en die toegang geeft tot de milieustraat |
| Prijsafspraak | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Prijsregel | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Rit | nee | oordeel van de AI | Gebeurtenis | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: uitvoering van een inzamelroute; het BO is de Route |
| Route | ja | oordeel van de AI |  | inzamelroute die de gemeente of haar inzamelaar plant en beheert |
| Storting | nee | oordeel van de AI | Gebeurtenis | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: één keer afval wegbrengen met een pas; een registratie bij de Pas |
| Vuilniswagen | nee | oordeel van de AI | Hulpmiddel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: materieel van de inzamelaar, geen object van de gemeentelijke taak |
| Vulgraadmeting | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |

### Archeologie

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Archeologiebesluit | ja | oordeel van de AI |  | besluit over archeologie in een project (zoals een selectiebesluit) dat de gemeente neemt |
| Artefact | ja | oordeel van de AI |  | voorwerp uit een opgraving dat de gemeente in haar archeologisch depot registreert en beheert |
| Artefactsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Doos | nee | oordeel van de AI | Hulpmiddel | opbergmiddel in het depot |
| Kaart | ja | besluit van de redacteur |  | Oud BO: geografische weergave (naam, omschrijving, content), zonder relaties. Gemeenten stellen archeologische verwachtings- en beleidskaarten vast, maar in het GGM is het een drager zonder koppeling. Advies: geen BO. |
| Magazijnlocatie | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: vak in een stelling van het depot |
| Magazijnplaatsing | nee | oordeel van de AI | Koppeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: plaatsing van een doos of artefact op een magazijnlocatie |
| Project | nee | oordeel van de AI | Variant van Project (Organisatie-indeling) | duplicaat: dezelfde definitie als Project in Organisatie-indeling, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| Put | nee | oordeel van de AI | Deel | oud BO, valt af want het criterium faalt duidelijk: put in een opgraving, onderdeel van het project |
| Spoor | nee | oordeel van de AI | Deel | oud BO, valt af want het criterium faalt duidelijk: spoor in een vlak van een put, onderdeel van de opgraving |
| Stelling | nee | oordeel van de AI | Hulpmiddel | opbergsysteem in het depot |
| Vindplaats | ja | oordeel van de AI |  | archeologische vindplaats die de gemeente registreert (archeologische waardenkaart) |
| Vlak | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: vlak in een put, onderdeel van de opgraving |
| Vondst | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Vulling | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: vulling van een spoor, onderdeel van de opgraving |
| boring | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: grondmonster in een project |
| locatie | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: plaats van een put of project |

### Archief

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aanvraag | ja | match vanuit deze wiki |  |  |
| Archief | ja | oordeel van de AI |  | archief(bestand) dat het gemeentearchief beheert, met openbaarheidsbeperking en rechthebbende |
| Archiefcategorie | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Archiefstuk | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Auteur | nee | oordeel van de AI | Variant van NatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: persoon die een archiefstuk heeft gemaakt: een rol van een (historisch) persoon |
| Bezoeker | nee | oordeel van de AI | Variant van NatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een persoon die het archief bezoekt |
| Depot | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: bewaarplaats in het archief; de inrichting van het depot |
| DigitaalBestand | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Indeling | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Index | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Kast | nee | oordeel van de AI | Hulpmiddel | opbergmiddel in het depot |
| Nadere Toegang | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: ontsluiting van archiefstukken, zonder eigen gegevens |
| Ordeningsschema | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Plank | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Rechthebbende | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Stelling | nee | oordeel van de AI | Hulpmiddel | opbergsysteem in het depot |
| Uitgever | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Vindplaats | nee | oordeel van de AI | Eigenschap | plaats van een archiefstuk in depot, kast of plank; zonder eigen gegevens |

### BAG

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| AdresseerbaarObject → Adresseerbaar object | ja | oordeel van de AI |  | abstract supertype dat gemeenten als begrip kennen (adresseerbaar object in de BAG) |
| BinnenlandsAdres | nee | oordeel van de AI | Eigenschap | adresgegevens; het BO is Nummeraanduiding |
| Buurt | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Gemeente | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Ligplaats | ja | oordeel van de AI |  | BAG-object dat de gemeente registreert; in het oude model alleen als data-object, de Bedrijfsarchitectuur-wiki ziet het als BO |
| Nummeraanduiding | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Onderzoek | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| OpenbareRuimte → Openbare ruimte | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Pand | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Standplaats | ja | oordeel van de AI |  | BAG-object dat de gemeente registreert; in het oude model alleen als data-object, de Bedrijfsarchitectuur-wiki ziet het als BO |
| Verblijfsobject | ja | oordeel van de AI |  | BAG-object dat de gemeente registreert; neemt het oude BO over van de archiefkopie in RSGB |
| Wijk | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Woonplaats | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### Beheer Openbare Ruimte

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aansluiting | nee | oordeel van de AI | Deel | huisaansluiting als onderdeel van het rioolstelsel |
| Absoluut rioolstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Actie | nee | oordeel van de AI | Variant van Melding (Beheer Openbare Ruimte) | een soort melding in het beheer openbare ruimte |
| Afvalwatersysteem | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Afwateringsysteem | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Apparaat | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Areaal | ja | oordeel van de AI |  | beheergebied in de openbare ruimte, met geometrie, schouwrondes en ligging in wijk en buurt |
| Bak | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Bebouwingskern | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Bedrijfslocatie | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Begroeiing | nee | oordeel van de AI | Verzamelbegrip | verzamelbegrip; de beheerobjecten zijn Groenobject en Vegetatieobject |
| Benoemde plaats | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Bodem | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Bord | ja | oordeel van de AI |  | IMBOR-hoofdgroep: bord in de openbare ruimte dat de gemeente beheert; 16 soorten in GGM-specialisaties |
| Bouwblokdrainage | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Bouwwerk | ja | oordeel van de AI |  | IMBOR-hoofdgroep: bouwwerk in de openbare ruimte (geen pand of kunstwerk) dat de gemeente beheert; 9 soorten |
| CROW-Melding | nee | oordeel van de AI | Variant van Melding (Beheer Openbare Ruimte) | melding volgens de CROW-standaard: een soort melding |
| Constructielaag | nee | oordeel van de AI | Deel | laag onder begroeiing of verharding |
| Constructieonderdeel | nee | oordeel van de AI | Deel | onderdeel van een ander beheerobject (volgens de eigen definitie) |
| Cunetdrainage | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Drainage transportstelsel | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Drainage/infiltratie transportstelsel | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Drainagestelsel | ja | oordeel van de AI |  | IMBOR-hoofdgroep: drainage die de gemeente voor haar grondwaterzorgplicht aanlegt en beheert |
| Drukriolering | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Duikerstelsel | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| FunctioneelGebied | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | IMBOR-kopie van FunctioneelGebied, dat in de BGT een soort IMGeo-object is |
| Functionele zonering | ja | oordeel van de AI |  | IMBOR-hoofdgroep: zone in de openbare ruimte met een functie die de gemeente aanwijst en beheert; 36 soorten |
| Gebouw | nee | oordeel van de AI | Variant van Pand (BAG) | in de BAG is Pand het BO |
| Gebouwcomponent | nee | oordeel van de AI | Deel | onderdeel van een gebouw |
| Gebouwzone | nee | oordeel van de AI | Deel | deel van een gebouw |
| Gemeentegrens | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Gemengd rioolstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Gescheiden systeem | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Gestuwd rioolstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Groeiplaats | nee | oordeel van de AI | Deel | groeiplaats van een boom |
| Groenobject | ja | oordeel van de AI |  | IMBOR-hoofdgroep: groenobject dat de gemeente beheert; 18 soorten in GGM-specialisaties |
| Grondbeheerder | nee | oordeel van de AI | Variant van Rechtspersoon (RSGBPlus) | oud BO, valt af want het criterium faalt duidelijk: rol van een rechtspersoon die grond beheert |
| Grondsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Grondwatermeetnet | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Grondwatersysteem | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Hemelwaterstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Horizontale drainage | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Hybride drukriolering | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| IMGeo-object | ja | oordeel van de AI |  | object uit de BGT/IMGeo die de gemeente als bronhouder bijhoudt; supertype van 20 objecten |
| Infiltratiestelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Inspectie | nee | oordeel van de AI | Variant van Melding (Beheer Openbare Ruimte) | een soort melding: inspectie van een beheerobject |
| Installatie | ja | oordeel van de AI |  | IMBOR-hoofdgroep: technische installatie in de openbare ruimte (zoals een gemaal) die de gemeente beheert; 14 soorten |
| KadastraleMutatie → Kadastrale mutatie | ja | oordeel van de AI |  | wijziging in de kadastrale registratie die de gemeente ontvangt en verwerkt (onder andere voor de WOZ) |
| Kast | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Komgrens | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Kunstwerk | ja | oordeel van de AI |  | IMBOR-hoofdgroep: kunstwerk (brug, tunnel, duiker, kademuur) dat de gemeente beheert; 19 soorten |
| Kunstwerkdeel | nee | oordeel van de AI | Deel | onderdeel van een kunstwerk |
| Kwaliteitscatalogus Openbare Ruimte | nee | oordeel van de AI | Referentie | oud BO, valt af want het criterium faalt duidelijk: landelijke catalogus van CROW die de gemeente alleen raadpleegt |
| Landschappelijk gebied | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Leiding | ja | oordeel van de AI |  | IMBOR-hoofdgroep: leiding (riool, kabel) die de gemeente beheert |
| Leidingelement | nee | oordeel van de AI | Deel | onderdeel van een leiding |
| Logboek | nee | oordeel van de AI | Deel | oud BO, valt af want het criterium faalt duidelijk: registratie van gebeurtenissen bij een beheerobject |
| Luchtpersriolering | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| MOOR-melding | ja | oordeel van de AI |  | melding van werkzaamheden aan kabels en leidingen (MOOR), met eigen behandeling en goedkeuring |
| Markering | nee | oordeel van de AI | Deel | tekens op het wegdek; beheerd met de verharding |
| Mast | nee | oordeel van de AI | Deel | draagconstructie, beheerd met wat erop zit (verlichting, installatie) |
| Mechanisch drainagestelsel | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Mechanisch rioolstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Meetinrichting | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Melding → Beheermelding | ja | oordeel van de AI |  | melding in het beheer openbare ruimte, met status, advies en uitvoerder; supertype van 5 soorten |
| MeldingOngeval | nee | oordeel van de AI | Variant van Melding (Beheer Openbare Ruimte) | een soort melding: aangifte van een ongeval |
| Meubilair | nee | oordeel van de AI | Verzamelbegrip | verzamelbegrip; het BO is Straatmeubilair |
| Natuurgebied | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Nummeraanduiding | nee | oordeel van de AI | Variant van Nummeraanduiding (BAG) | IMBOR-kopie van de BAG-nummeraanduiding, die BO is |
| Omgevingsvergunning | ja | oordeel van de AI |  | vergunning als bedoeld in de Omgevingswet, die de gemeente verleent |
| Onbegroeid terreindeel | nee | oordeel van de AI | Verzamelbegrip | het BO is Terreindeel |
| Onderbemaling | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Opbreking | ja | oordeel van de AI |  | opbreking van de weg, die de gemeente bij een MOOR-melding behandelt |
| Openbaar hemelwaterstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Openbaar ontwateringsstelsel | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Openbaar vuilwaterstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Openbare ruimtegrens | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Oppervlaktewater | ja | oordeel van de AI |  | IMBOR-hoofdgroep: oppervlaktewater dat de gemeente beheert |
| Oppervlaktewatersysteem | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Paalconstructie | nee | oordeel van de AI | Deel | draagconstructie, beheerd met wat erop zit (bord, installatie) |
| Persleidingstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Privédrainage | nee | oordeel van de AI | Referentie | drainage op particulier terrein; de gemeente is er volgens de definitie niet verantwoordelijk voor |
| Proces-verbaal-MOOR-melding | nee | oordeel van de AI | Deel | oud BO, valt af want het criterium faalt duidelijk: verslag bij een MOOR-melding |
| Project | nee | oordeel van de AI | Eigenschap | begrenzing van een project |
| Put | nee | oordeel van de AI | Deel | put als onderdeel van een riool- of drainagestelsel |
| RTC-sturing | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Recreatiebedrijf | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Regelinrichting | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Reliëfzone | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Riooldrainage | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Rioolstelsel | ja | oordeel van de AI |  | IMBOR-hoofdgroep: rioolstelsel dat de gemeente voor haar zorgplicht aanlegt en beheert; de soorten rioolstelsel staan in GGM-specialisaties |
| Ruimte | nee | oordeel van de AI | Deel | ruimte in een gebouw |
| RuimtelijkGebied | nee | oordeel van de AI | Verzamelbegrip | abstracte tussenlaag van IMBOR |
| Scheiding | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | in de BGT een soort IMGeo-object (Scheiding) |
| Schouwronde | ja | oordeel van de AI |  | schouwronde waarin de gemeente controleert of de opdrachtnemer de afspraken nakomt |
| Sensor | ja | oordeel van de AI |  | IMBOR-hoofdgroep: sensor in de openbare ruimte die de gemeente beheert; 18 soorten |
| Spoorverkeerruimte | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Sport- en speldrainage | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Stelsel | nee | oordeel van de AI | Verzamelbegrip | abstract begrip uit IMBOR (netwerk van leidingen) |
| Storing | nee | oordeel van de AI | Variant van Melding (Beheer Openbare Ruimte) | een soort melding: storing |
| Straatmeubilair | ja | oordeel van de AI |  | IMBOR-hoofdgroep: straatmeubilair dat de gemeente beheert; 51 soorten in GGM-specialisaties |
| Streek | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Systeem | nee | oordeel van de AI | Verzamelbegrip | abstract begrip uit IMBOR (samenstelling van stelsels) |
| Terreindeel | ja | oordeel van de AI |  | IMBOR-hoofdgroep: terreindeel dat de gemeente beheert |
| Terreinriolering | nee | oordeel van de AI | Referentie | riolering op particulier terrein |
| Transportstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Transportsysteem | nee | oordeel van de AI | Verzamelbegrip | abstract begrip uit IMBOR (systemen voor watertransport) |
| Tunneldeel | nee | oordeel van de AI | Deel | onderdeel van een tunnel (kunstwerk) |
| Tunnelobject | nee | oordeel van de AI | Deel | onderdeel van een tunnel (kunstwerk) |
| Uitvoerder Graafwerkzaamheden | nee | oordeel van de AI | Variant van Leverancier (Inkoop) | oud BO, valt af want het criterium faalt duidelijk: rol van een leverancier die graafwerkzaamheden uitvoert |
| Vacuümriolering | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Vegetatieobject | ja | oordeel van de AI |  | IMBOR-hoofdgroep: vegetatieobject (zoals een boom of haag) dat de gemeente beheert; 6 soorten |
| Verbeterd gemengd rioolstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Verbeterd gescheiden systeem | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Verbeterd hemelwaterstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Verblijfsobject | nee | oordeel van de AI | Variant van Verblijfsobject (BAG) | IMBOR-kopie van het BAG-verblijfsobject, dat BO is |
| Verharding | nee | oordeel van de AI | Verzamelbegrip | het BO is Verhardingsobject |
| Verhardingsobject | ja | oordeel van de AI |  | IMBOR-hoofdgroep: verhardingsobject (weg, pad, plein) dat de gemeente beheert |
| Verlichtingsobject | ja | oordeel van de AI |  | IMBOR-hoofdgroep: object van de openbare verlichting dat de gemeente beheert |
| Vertikale drainage | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Verzameldrainage | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Vrijverval drainagestelsel | nee | oordeel van de AI | Variant van Drainagestelsel (Beheer Openbare Ruimte) | een soort drainagestelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort drainage |
| Vrijverval rioolstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Vrijverval transportstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Vuilwaterstelsel | nee | oordeel van de AI | Variant van Rioolstelsel (Beheer Openbare Ruimte) | een soort rioolstelsel; in IMBOR een eigen subtype van Geo-object, maar gemeenten kennen het als soort rioolstelsel |
| Warmtewinningsnet | nee | oordeel van de AI | Referentie | warmtenet; de gemeente beheert het niet zelf |
| Waterinrichtingsobject | nee | oordeel van de AI | Verzamelbegrip | systeem- of verzamelbegrip uit IMBOR zonder eigen beheergegevens; gemeenten beheren de onderdelen |
| Waterobject | nee | oordeel van de AI | Verzamelbegrip | het BO is Oppervlaktewater |
| Waterverplaatsingsruimte | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Wegconstructie | nee | oordeel van de AI | Deel | opbouw van een weg |
| Weginrichtingsobject | ja | oordeel van de AI |  | IMBOR-hoofdgroep: object voor de inrichting van de openbare weg (zoals een verkeersdrempel) dat de gemeente beheert; 8 soorten |
| Wegverkeerruimte | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |
| Woonplaatsgrens | nee | oordeel van de AI | Eigenschap | gebiedsaanduiding of grens uit IMBOR; geen object dat de gemeente beheert |

### Bouwen en Wonen

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Gebouw → Woningbouwgebouw | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Huurwoningen | nee | oordeel van de AI | Variant van Gebouw (Bouwen en Wonen) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Koopwoningen | nee | oordeel van de AI | Variant van Gebouw (Bouwen en Wonen) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Plan → Woningbouwplan | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Projectleider | nee | oordeel van de AI | Variant van NatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een natuurlijk persoon in een plan |
| Projectontwikkelaar | nee | oordeel van de AI | Variant van NietNatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een niet-natuurlijk persoon in een plan |
| Studentenwoningen | nee | oordeel van de AI | Variant van Gebouw (Bouwen en Wonen) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |

### Dak- en thuislozen

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Dakloosheid | ja | oordeel van de AI |  | periode van dakloosheid van een cliënt, waarop briefadres en nachtopvang steunen; de Bedrijfsarchitectuur-wiki ziet het als BO |

### Diensten

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aanvraag | nee | besluit van de redacteur | Variant van Aanvraag (Archief) | duplicaat: hetzelfde begrip als het goedgekeurde wiki-element Aanvraag, toegepast op de Participatiewet (besluit 3, Duplicaten) |
| Aanvraagtype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Beschikking | nee | besluit van de redacteur | Variant van Beschikking (Generiek Jeugd en Wmo) | duplicaat: hetzelfde begrip als het goedgekeurde wiki-element Beschikking, toegepast op de Participatiewet (besluit 3, Duplicaten) |
| Besluit | nee | besluit van de redacteur | Variant van Besluit (RGBZPlus) | duplicaat: hetzelfde begrip als het goedgekeurde wiki-element Besluit, toegepast op de Participatiewet (besluit 3, Duplicaten) |
| Betalingsblokkade | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Dienst → Dienst Participatiewet | ja | oordeel van de AI |  | dienst die een burger afneemt onder de Participatiewet (bijvoorbeeld een uitkering), met looptijd |
| Diensttype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Individuele plicht | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Leveringscomponent | nee | oordeel van de AI | Deel | samenstellend deel van een Dienst |
| Leveringscomponenttype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Leveringsopdracht | nee | oordeel van de AI | Hulpmiddel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Leveringsspecificatie | nee | oordeel van de AI | Deel | specificatie van de levering van een Dienst |
| Onderdeel beschikking | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Periodiek dienst Bijz. bijstand | nee | oordeel van de AI | Deel | volgens de GGM-definitie zelf redundant met leveringscomponenten |
| Recht | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Referteperiode | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Regeling | nee | oordeel van de AI | Indeling | de wet of regeling waaronder een diensttype valt |
| Uitsluitingsgrond | nee | oordeel van de AI | Deel | soort voorwaarde bij het recht op een dienst |
| Verstrekkingsvorm | nee | oordeel van de AI | Indeling | vorm van verstrekking (gift, lening) |
| Voorliggende voorziening | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Voorwaarde | nee | oordeel van de AI | Deel | conclusie over een voorwaarde, onderdeel van het recht op een dienst |
| Voorwaardetype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |

### Financien

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Activa | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Activasoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Bankafschrift | ja | oordeel van de AI |  | bankafschrift dat de gemeente in haar financiële administratie verwerkt |
| Bankafschriftregel | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Bankrekening | ja | oordeel van de AI |  | bankrekening van de gemeente of van een betrokkene, met tenaamstelling |
| Batch | nee | oordeel van de AI | Hulpmiddel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: verzameling posten voor automatische verwerking |
| Batchregel | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: regel van een batch |
| Begroting | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Begrotingregel | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: regel van een begroting |
| Debiteur | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Doelstelling | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Factuur | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Factuurregel | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Hoofdrekening | nee | oordeel van de AI | Indeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: grootboekrekening: indeling van mutaties naar kostensoort |
| Hoofdstuk | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: onderdeel van een begroting |
| Inkooporder | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Inkooporderregel | nee | oordeel van de AI | Deel | regel van een inkooporder |
| Kostenplaats | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Mutatie | ja | oordeel van de AI |  | boeking in de financiële administratie van de gemeente |
| Opdrachtgever | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Opdrachtnemer | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Product → Begrotingsproduct | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Referentiegrootboekrekening | nee | oordeel van de AI | Referentie | landelijke standaardindeling (RGS), van buiten |
| Subrekening | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Taakveld | nee | oordeel van de AI | Referentie | landelijke indeling van de begroting (BBV); classificatie van kostenplaatsen |
| Verbijzondering | nee | oordeel van de AI | Eigenschap | kenmerk van een mutatie |
| Verbijzonderingsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Verdeelkenmerk | nee | oordeel van de AI | Eigenschap | waarde van een verdeelsleutel voor een kostenplaats |
| Verdeelregel | nee | oordeel van de AI | Deel | regel voor de kostenverdeling tussen kostenplaatsen |
| Verdeelsleutel | nee | oordeel van de AI | Indeling | maatstaf voor de kostenverdeling |
| Werkorder | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### Gemeentebegrafenissen

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Gemeentebegrafenis | ja | match vanuit deze wiki |  |  |

### Generiek Jeugd en Wmo

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| AOMMeldingWmoJeugd | nee | oordeel van de AI | Variant van AanvraagOfMelding (10 Dienstverlening) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| AOM_AanvraagWmoJeugd → Aanvraag Wmo of Jeugdwet | ja | oordeel van de AI |  | aanvraag om ondersteuning onder de Wmo of de Jeugdwet, met eigen behandeling (gesprek, plan, beschikking) |
| Beperking | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Beperkingscategorie | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Beperkingscore | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Beperkingscoresoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Beschikking | ja | match vanuit deze wiki |  |  |
| Beschikkingsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Beschikte Voorziening → Beschikte voorziening | ja | oordeel van de AI |  | voorziening waarover een beschikking is gedaan, met omvang, looptijd en toewijzing |
| Budgetuitputting | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Declaratie → Zorgdeclaratie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Declaratieregel | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Leefgebied | nee | oordeel van de AI | Indeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: indeling van de zelfredzaamheidmatrix |
| Levering | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Leveringsvorm | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Melding Eigen bijdrage → Melding eigen bijdrage | ja | oordeel van de AI |  | melding voor de eigen bijdrage bij een beschikking, met begin en einde |
| PGB-Toekenning → PGB-toekenning | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Score | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: score in een zelfredzaamheidmatrix |
| Scoresoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Tarief | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: bedrag bij een voorziening of contract |
| Team | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: onderdeel van de organisatie, zonder eigen gegevens behalve naam |
| Toewijzing | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Verplichting Wmo Jeugd | nee | oordeel van de AI | Variant van Inkooporder (Financien) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: verplichting tegenover een zorgaanbieder: een soort inkooporder |
| Verzoek om Toewijzing → Verzoek om toewijzing | ja | oordeel van de AI |  | verzoek om toewijzing van een zorgaanbieder (iWmo/iJw) dat de gemeente behandelt |
| Voorziening | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Voorzieningsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Zelfredzaamheidmatrix | nee | oordeel van de AI | Indeling | oud BO, valt af want het criterium faalt duidelijk: meetinstrument; de scores zijn het gegeven |

### Generieke Entiteiten Erfgoed

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Erfgoed Object → Erfgoedobject | ja | oordeel van de AI |  | erfgoedobject dat de gemeente registreert; supertype van monument en museumobject |
| Historisch Persoon | nee | oordeel van de AI | Variant van NatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: natuurlijk persoon uit het verleden: een soort natuurlijk persoon |
| Objectclassificatie | nee | oordeel van de AI | Indeling | indeling van erfgoedobjecten |

### Griffie

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aanwezige Deelnemer → Aanwezige deelnemer | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Agendapunt | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: onderwerp van een vergadering |
| Categorie | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Collegelid | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Dossier | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: verzameling stukken bij een raadsstuk, alleen een naam |
| Indiener → Indiener raadsstuk | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Programma | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Raadscommissie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Raadslid | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Raadsstuk | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Stemming | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Taakveld | nee | oordeel van de AI | Referentie | landelijke indeling van de begroting (BBV) |
| Vergadering | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### HR

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aanstellingscontract | ja | oordeel van de AI |  | aanstelling van een werknemer: abstract supertype van arbeids-, inhuur- en overige overeenkomsten dat gemeenten als begrip kennen |
| Arbeidsovereenkomst | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Beoordeling | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Declaratie → Onkostendeclaratie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Declaratiesoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Disciplinaire Maatregel → Disciplinaire maatregel | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Formatieplaats | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Functie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Functiehuis | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: verzameling functiebeschrijvingen; het BO is de Functie |
| GenotenOpleiding | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Geweldsincident | ja | oordeel van de AI |  | incident met agressie of geweld tegen een werknemer, dat de gemeente registreert |
| Individueel Keuzebudget → Individueel keuzebudget | ja | oordeel van de AI |  | individueel keuzebudget van een werknemer, met toekenning en besteding |
| Inhuurovereenkomst | nee | oordeel van de AI | Variant van Aanstellingscontract (HR) | een soort aanstellingscontract |
| Inzet | nee | oordeel van de AI | Koppeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| KeuzebudgetBesteding | nee | oordeel van de AI | Gebeurtenis | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| KeuzebudgetBestedingsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Looncomponent | nee | oordeel van de AI | Deel | bestanddeel van de loonsom van een arbeidsovereenkomst |
| NormProfiel | nee | oordeel van de AI | Referentie | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Onderwijsinstituut | nee | oordeel van de AI | Variant van NietNatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort niet-natuurlijk persoon |
| Opleiding | ja | oordeel van de AI |  | opleiding die de gemeente aanbiedt of vergoedt, met prijs en instituut |
| Opleidingsbudget | nee | oordeel van de AI | Eigenschap | begroot bedrag van een organisatorische eenheid |
| OrganisatorischeEenheidHR | nee | oordeel van de AI | Variant van OrganisatorischeEenheid (RGBZPlus) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| OverigeAanstelling | nee | oordeel van de AI | Variant van Aanstellingscontract (HR) | een soort aanstellingscontract |
| Relatie | nee | oordeel van de AI | Variant van NatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: kind of partner van een werknemer: een rol van een natuurlijk persoon |
| Rol | nee | oordeel van de AI | Koppeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: taak van een werknemer in een organisatorische eenheid |
| Sollicitant | nee | oordeel van de AI | Variant van NatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een natuurlijk persoon die solliciteert |
| Sollicitatie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Sollicitatiegesprek | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: gesprek in het kader van een sollicitatie |
| SoortDisciplinaireMaatregel | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Uren | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Vacature | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Verlof | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Verzuim | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Werknemer | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### ICT

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aanvraag | nee | besluit van de redacteur | Variant van Aanvraag (Archief) | duplicaat: dezelfde GGM-definitie als Aanvraag in Archief (besluit 3, Duplicaten) |
| Applicatie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Attribuutsoort | nee | oordeel van de AI | Hulpmiddel | metamodelbegrip van de gegevenscatalogus, geen object van gemeentelijk werk |
| CMDB-item | ja | oordeel van de AI |  | configuratie-item dat de ICT-afdeling beheert; supertype van 8 soorten |
| Classificatie | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Database | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Datatype | nee | oordeel van de AI | Hulpmiddel | metamodelbegrip van de gegevenscatalogus, geen object van gemeentelijk werk |
| Dienst → ICT-dienst | ja | oordeel van de AI |  | dienst uit de dienstencatalogus die een zaaktype start |
| Domein/Taakveld | nee | oordeel van de AI | Indeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: indeling van diensten en producten |
| Externe Bron | nee | oordeel van de AI | Hulpmiddel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: bron van gegevens in het gegevensbeheer |
| Gegeven | nee | oordeel van de AI | Verzamelbegrip | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: element van een gegevensmodel (stereotype, ea_guid) |
| Generalisatie | nee | oordeel van de AI | Verzamelbegrip | element van een gegevensmodel (generalisatie, ea_guid) |
| Hardware | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Inventaris | nee | oordeel van de AI | Variant van CMDB-item (ICT) | oud BO, valt af want het criterium faalt duidelijk: een soort CMDB-item, zonder eigen gegevens |
| Koppeling | ja | oordeel van de AI |  | koppeling tussen systemen die de ICT-afdeling als configuratie-item beheert; de Bedrijfsarchitectuur-wiki ziet het als BO |
| Licentie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Linkbaar CMDB-item | nee | oordeel van de AI | Verzamelbegrip | oud BO, valt af want het criterium faalt duidelijk: abstracte tussenlaag van CMDB-item zonder eigen gegevens |
| Log | nee | oordeel van de AI | Deel | oud BO, valt af want het criterium faalt duidelijk: wijzigingslog van een CMDB-item |
| Melding | nee | oordeel van de AI | Referentie | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: geen attributen of relaties in dit beleidsdomein |
| Netwerkcomponent | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Notitie | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: aantekening bij een applicatie |
| Objecttype | nee | oordeel van de AI | Hulpmiddel | metamodelbegrip van de gegevenscatalogus, geen object van gemeentelijk werk |
| Onderwerp | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Package | nee | oordeel van de AI | Hulpmiddel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: bestand of map van een applicatie |
| Prijzenboek | nee | oordeel van de AI | Referentie | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Product | nee | oordeel van de AI | Variant van Product (Financien) | duplicaat: dezelfde definitie als Product in Financien, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| Relatiesoort | nee | oordeel van de AI | Hulpmiddel | metamodelbegrip van de gegevenscatalogus, geen object van gemeentelijk werk |
| Server | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Software | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Storing | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Telefoniegegevens | nee | oordeel van de AI | Referentie | oud BO, valt af want het criterium faalt duidelijk: geen attributen of relaties |
| Toegangsmiddel | nee | oordeel van de AI | Variant van CMDB-item (ICT) | oud BO, valt af want het criterium faalt duidelijk: een soort CMDB-item, zonder eigen gegevens |
| Versie | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: versie van een applicatie |
| Vervoersmiddel | nee | oordeel van de AI | Variant van CMDB-item (ICT) | oud BO, valt af want het criterium faalt duidelijk: een soort CMDB-item, zonder eigen gegevens |
| Wijzigingsverzoek | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### Inburgering

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aandachtspunt | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Aanvraag verlenging Inburgeringstermijn | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Asielstatushouder | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| B1-route | nee | oordeel van de AI | Variant van Leerroute (Inburgering) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Brede Intake → Brede intake | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Diplomawaardering | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Educatie | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Examen | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Examenonderdeel | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Gezinsmigrant en Overige migrant → Gezinsmigrant of overige migrant | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Hoofddoel | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| ICT-Vaardigheid | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Inburgeraar | ja | oordeel van de AI |  | inburgeringsplichtige die de gemeente begeleidt: een eigen begrip met een eigen werkwijze (brede intake, PIP) |
| InburgeringsAanbod → Inburgeringsaanbod | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Inburgeringsplicht | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Inburgeringstermijn | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Inburgeringstraject | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Introductiemodule | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Leerroute | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| MAP | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Ontheffing → Ontheffing inburgeringsplicht | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Ontwikkelwens | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| PIP | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| PVT | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Subdoel Aandachtspunt | nee | oordeel van de AI | Deel | deel van het persoonlijk plan inburgering |
| Subdoel Ontwikkelwens | nee | oordeel van de AI | Deel | deel van het persoonlijk plan inburgering |
| Taalvaardigheid | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Training | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Verblijfplaats AZC | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: verblijfsadres in een AZC |
| Verlengingsgrond | nee | oordeel van de AI | Indeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Voorbereiding op Inburgering → Voorbereiding op inburgering | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Vreemdeling | nee | oordeel van de AI | Variant van NatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: natuurlijk persoon zonder Nederlandse nationaliteit; de gemeente werkt met de specialisatie Inburgeraar |
| Vrijstelling → Vrijstelling inburgeringsplicht | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Werk | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Z-route | nee | oordeel van de AI | Variant van Leerroute (Inburgering) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |

### Inkoop

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aanbesteding | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Aanbesteding Inhuur → Aanbesteding inhuur | ja | oordeel van de AI |  | aanbesteding voor inhuur, met publicatie, kandidaten en gunning |
| Aankondiging | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: publicatie van een aanbesteding |
| Aanvraag Inkooporder → Aanvraag inkooporder | ja | oordeel van de AI |  | aanvraag voor een inkooporder die als zaak wordt afgehandeld |
| CPV-code | nee | oordeel van de AI | Referentie | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: Europese codelijst |
| Categorie | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Contract | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| FormulierInhuur | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| FormulierVerlengingInhuur | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Gunning | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Inkooppakket | nee | oordeel van de AI | Indeling | indeling van uitgaven in pakketten (met CPV-codes) |
| Inschrijving → Aanbestedingsinschrijving | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Kandidaat | nee | oordeel van de AI | Koppeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: persoon die een leverancier aanbiedt bij een inhuuraanbesteding |
| Kwalificatie | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Leverancier | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Offerte | nee | besluit van de redacteur | Variant van Offerte (RGBZPlus) | duplicaat: dezelfde definitie als Offerte in RGBZPlus, dat het BO draagt (besluit 3, Duplicaten) |
| Offerteaanvraag | ja | oordeel van de AI |  | offerteaanvraag aan leveranciers, met eigen sluitingsdatum |
| SelectietabelAanbesteding | nee | oordeel van de AI | Referentie | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| StartformulierAanbesteden | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Uitnodiging | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: uitnodiging in een inhuuraanbesteding |

### Jeugdbescherming en reclassering

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Informering | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: vastlegging van het informeren bij een incident; definitie ontbreekt |
| Leefgebied | nee | oordeel van de AI | Indeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: indeling van zorgen naar leefgebied |
| Zorgelijke Situatie | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: situatieschets bij een zorgmelding |
| Zorgmelding | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### Leerplicht en Leerlingenvervoer

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aanvraag Leerlingenvervoer → Aanvraag leerlingenvervoer | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| AanvraagOfMelding | nee | oordeel van de AI | Variant van AanvraagOfMelding (10 Dienstverlening) | oud BO, valt af want het criterium faalt duidelijk: aanvraag of verzuimmelding in de leerplicht: een soort aanvraag of melding |
| AanvraagVrijstelling | nee | oordeel van de AI | Variant van AanvraagOfMelding (10 Dienstverlening) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Beschikking Leerlingenvervoer → Beschikking leerlingenvervoer | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Beslissing → Beslissing leerplicht | ja | oordeel van de AI |  | beslissing van de leerplichtambtenaar over een leerling; supertype van 5 soorten |
| Doorgeleiding OM | nee | oordeel van de AI | Variant van Beslissing (Leerplicht en Leerlingenvervoer) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort beslissing in de leerplicht |
| HALT-verwijzing → Halt-verwijzing | ja | besluit van de redacteur |  | Oud BO, subtype van Beslissing met eigen gegevens (afdoening, datum retour). Besluit 2: een subtype is alleen een eigen BO als gemeenten het als eigen begrip met een eigen werkwijze kennen; de verwijzing naar Halt door de leerplichtambtenaar is zo'n werkwijze. Advies: BO. |
| Klacht Leerlingenvervoer → Klacht leerlingenvervoer | ja | oordeel van de AI |  | klacht over het leerlingenvervoer die de gemeente behandelt |
| Leerplichtambtenaar | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Procesverbaal Onderwijs → Proces-verbaal onderwijs | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Verlofaanvraag | nee | oordeel van de AI | Variant van AanvraagOfMelding (10 Dienstverlening) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Vervoerder | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Verzuimmelding | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Vrijstelling → Vrijstelling leerplicht | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Ziekmelding Leerlingenvervoer → Ziekmelding leerlingenvervoer | ja | oordeel van de AI |  | ziekmelding die het leerlingenvervoer van een leerling stopt |

### Mobiliteit

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Stremming | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Strooidag | nee | oordeel van de AI | Gebeurtenis | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Strooiroute | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| StrooirouteUitvoering | nee | oordeel van de AI | Gebeurtenis | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| VLogInfo | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Verkeersbesluit | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Verkeerstelling | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### Model Inkomen

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Component | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| ComponentSoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Huisvestingsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Inkomensvoorziening | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Inkomensvoorzieningsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| RedenBlokkering | nee | oordeel van de AI | Indeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| RedenInstroom | nee | oordeel van de AI | Indeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| RedenUitstroom | nee | oordeel van de AI | Indeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Regeling → Inkomensregeling | ja | oordeel van de AI |  | regeling voor inkomensondersteuning die aan een cliënt is toegekend, met looptijd |
| Regelingsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| UitkeringsRun | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |

### Monumenten

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Ambacht | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: kenmerk van een monument |
| Beschermde Status → Beschermde status | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Bouwactiviteit | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: kenmerk van een monument (bouwjaar) |
| Bouwstijl | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: kenmerk van een monument |
| Bouwtype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| OorspronkelijkeFunctie | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |

### Musea

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Activiteit | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: onderdeel van een museumprogramma |
| Activiteitsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Balieverkoop | ja | oordeel van de AI |  | verkoop aan de balie van een museum, met prijs en kanaal |
| Balieverkoop Entreekaart | nee | oordeel van de AI | Variant van Balieverkoop (Musea) | oud BO, valt af want het criterium faalt duidelijk: een soort balieverkoop |
| Belanghebbende → Belanghebbende museumobject | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Bruikleen | ja | oordeel van de AI |  | bruikleen van een museumobject, met aanvraag, toestemming en looptijd |
| Collectie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Doelgroep | nee | oordeel van de AI | Indeling | oud BO, valt af want het criterium faalt duidelijk: indeling van museumrelaties |
| Entreekaart | nee | oordeel van de AI | Indeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort museumproduct; Product in Musea is zelf geen BO (duplicaat) |
| Incident → Museumincident | ja | oordeel van de AI |  | incident met schade aan een museumobject, dat het museum registreert |
| Lener | nee | oordeel van de AI | Variant van Rechtspersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een rechtspersoon die iets leent |
| Mailing | nee | besluit van de redacteur | Gebeurtenis | Oud BO: per post verstuurde inhoud aan museumrelaties (naam, omschrijving, datum). Er is een exemplaar met datum, maar het is vooral een verzending van één museum aan zijn relaties. Advies: geen BO. |
| Museumobject | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Museumrelatie | nee | oordeel van de AI | Variant van Rechtspersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een rechtspersoon in relatie tot het museum |
| Omzetgroep | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Prijs | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: prijs van een product |
| Product | nee | oordeel van de AI | Variant van Product (Financien) | duplicaat: dezelfde definitie als Product in Financien, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| Productgroep | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Productie-eenheid | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Programma → Museumprogramma | ja | oordeel van de AI |  | programma van een museum in een periode, met activiteiten en kostenplaats |
| Programmasoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Reservering | ja | oordeel van de AI |  | reservering van een zaal, voorziening of activiteit |
| Rondleiding | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: onderdeel van een museumactiviteit |
| Samensteller | nee | oordeel van de AI | Variant van Medewerker (RGBZPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een medewerker die een tentoonstelling samenstelt |
| Standplaats | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: plaats van een museumobject |
| Tentoonstelling | ja | oordeel van de AI |  | tentoonstelling van een museum, met looptijd, bruiklenen en samensteller |
| Voorziening | nee | oordeel van de AI | Hulpmiddel | oud BO, valt af want het criterium faalt duidelijk: reserveerbaar middel van het museum |
| Winkelverkoopgroep | nee | oordeel van de AI | Indeling | oud BO, valt af want het criterium faalt duidelijk: groepering van verkopen, zonder gegevens |
| Winkelvoorraaditem | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Zaal | nee | besluit van de redacteur | Hulpmiddel | Oud BO: ruimte in een museumgebouw met capaciteit, die gereserveerd wordt en tentoonstellingen huisvest; de Bedrijfsarchitectuur-wiki twijfelt tussen Museumobject en Voorziening. Advies: geen BO, een bedrijfsmiddel van het museum. |

### Normafwijking

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Afwijkende maatregel | nee | oordeel van de AI | Variant van Maatregel (Normafwijking) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Boete | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Maatregel | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Maatregel op uitkering | nee | oordeel van de AI | Variant van Maatregel (Normafwijking) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Normafwijking | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### Omgevingswet

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Activiteit | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Beperkingsgebied | nee | oordeel van de AI | Variant van Gebiedsaanwijzing (Omgevingswet) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Bevoegd Gezag → Bevoegd gezag | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Conclusie | nee | oordeel van de AI | Variant van Toepasbare Regel (Omgevingswet) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort toepasbare regel |
| Functie | nee | oordeel van de AI | Variant van Gebiedsaanwijzing (Omgevingswet) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Gebiedsaanwijzing | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Gemachtigde | nee | oordeel van de AI | Variant van Rechtspersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een persoon die een initiatiefnemer vertegenwoordigt |
| Idealisatie | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: interpretatie van de begrenzing van een locatie |
| Indieningsvereisten | nee | oordeel van de AI | Variant van Toepasbare Regel (Omgevingswet) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort toepasbare regel |
| Initiatiefnemer | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Instructieregel | nee | oordeel van de AI | Variant van Juridische Regel (Omgevingswet) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort juridische regel |
| Juridische Regel → Juridische regel | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Maatregelen | nee | oordeel van de AI | Variant van Toepasbare Regel (Omgevingswet) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort toepasbare regel |
| Norm | ja | oordeel van de AI |  | omgevingswaarde of omgevingsnorm die de gemeente in het omgevingsplan vastlegt |
| Normwaarde | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: waarde van een norm |
| Omgevingsdocument | ja | oordeel van de AI |  | omgevingsdocument (zoals het omgevingsplan) dat de gemeente vaststelt |
| Omgevingsnorm | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Omgevingswaarde | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Omgevingswaarderegel | nee | oordeel van de AI | Variant van Juridische Regel (Omgevingswet) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort juridische regel |
| Project | nee | oordeel van de AI | Variant van Project (Organisatie-indeling) | duplicaat: dezelfde definitie als Project in Organisatie-indeling, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| Projectactiviteit | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Projectlocatie | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: plaats van een project |
| Regel voor Iedereen | nee | oordeel van de AI | Variant van Juridische Regel (Omgevingswet) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort juridische regel |
| Regeltekst | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Specificatie | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Thema | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Toepasbare Regel → Toepasbare regel | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| ToepasbareRegelBestand | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Uitvoerende instantie | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: onderdeel van het bevoegd gezag |
| Uitvoeringsregel | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: uitwerking van een toepasbare regel |
| Verzoek | ja | oordeel van de AI |  | verzoek aan het bevoegd gezag (aanvraag of melding via het Omgevingsloket), met eigen behandeling |

### Onderwijs

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Inschrijving → Onderwijsinschrijving | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Leerjaar | nee | oordeel van de AI | Indeling | oud BO, valt af want het criterium faalt duidelijk: codering van het leerjaar |
| Leerling | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Locatie | nee | oordeel van de AI | Variant van Vastgoedobject (Vastgoed) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Loopbaanstap | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: stap in een onderwijsloopbaan |
| Onderwijsloopbaan | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: verzameling loopbaanstappen van een leerling |
| Onderwijsniveau | nee | oordeel van de AI | Indeling | oud BO, valt af want het criterium faalt duidelijk: niveau van onderwijs |
| Onderwijssoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Ouder Of Verzorger → Ouder of verzorger | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| School | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Startkwalificatie | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: kenmerk van een leerling (diploma behaald) |
| Uitschrijving | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### Organisatie-indeling

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Programma | ja | oordeel van de AI |  | programma dat samenhangende projecten coördineert |
| Project | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### Parkeren

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Belprovider | nee | oordeel van de AI | Variant van Leverancier (Inkoop) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een leverancier van mobiele parkeerdiensten |
| MulderFeit → Mulderfeit | ja | oordeel van de AI |  | administratieve sanctie (Wet Mulder) voor parkeren, die de gemeente oplegt; de Bedrijfsarchitectuur-wiki ziet het als BO |
| Naheffing | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Parkeergarage | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Parkeerrecht | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Parkeerscan | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Parkeervergunning | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Parkeervlak | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Parkeerzone | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Productgroep | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Productsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Straatsectie | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Voertuig | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### RGBZPlus

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Bedrijfsproces | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Bedrijfsprocestype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Besluit | ja | match vanuit deze wiki |  |  |
| Besluittype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Betaling | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Betrokkene | nee | oordeel van de AI | Variant van Rechtspersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een persoon of organisatie in een zaak |
| Brondocumenten | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Deelproces | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Deelprocestype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Document | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Documenttype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| EnkelvoudigDocument | nee | oordeel van de AI | Variant van Document (RGBZPlus) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| FormeleHistorie | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Heffing | ja | match vanuit deze wiki |  |  |
| Identificatiekenmerk | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| InOnderzoek | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Klantcontact | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| MaterieleHistorie | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Medewerker | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Object | nee | oordeel van de AI | Verzamelbegrip | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: abstract verzamelbegrip voor elk object waarop een zaak betrekking kan hebben |
| Offerte | ja | besluit van de redacteur |  | Offerte is een algemeen begrip; van de duplicaten draagt de entiteit in een kern-package het BO (besluit 3, Duplicaten) |
| OrganisatorischeEenheid → Organisatorische eenheid | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| SamengesteldDocument | nee | oordeel van de AI | Variant van Document (RGBZPlus) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Status | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: status van een zaak |
| Statustype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| StrijdigheidOfNietigheid | nee | oordeel van de AI | Hulpmiddel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| VestigingVanZaakbehandelendeOrganisatie | nee | oordeel van de AI | Hulpmiddel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: vestiging van de eigen organisatie; het begrip is Vestiging |
| ZAAK - Origineel | nee | oordeel van de AI | Hulpmiddel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: kopie van Zaak uit het RGBZ (naam "Origineel"), zonder relaties |
| Zaak | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Zaaktype | ja | oordeel van de AI |  | zaaktype uit de zaaktypecatalogus die de gemeente beheert, met eigen versies; de Bedrijfsarchitectuur-wiki ziet het als BO |

### RSGBPlus

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aantekening | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| AdresBuitenland | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| AdresseerbaarObjectAanduiding | nee | oordeel van de AI | Verzamelbegrip | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: archiefkopie in RSGB archief; RSGB-supertype met dezelfde definitie als Nummeraanduiding |
| Appartementsrecht | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Appartementsrechtsplitsing | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: splitsing van een kadastrale onroerende zaak in appartementsrechten |
| BegroeidTerreindeel | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| BenoemdObject | nee | oordeel van de AI | Verzamelbegrip | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: archiefkopie in RSGB archief; abstract RSGB-supertype (gebouwd object of benoemd terrein) |
| BenoemdTerrein | nee | oordeel van de AI | Verzamelbegrip | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: archiefkopie in RSGB archief; abstract RSGB-supertype (standplaats, ligplaats, overig benoemd terrein) |
| Briefadres | ja | match vanuit deze wiki |  |  |
| Buurt | nee | oordeel van de AI | Variant van Buurt (BAG) | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| FunctioneelGebied | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Gebied | nee | oordeel van de AI | Indeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| GebouwdObject | nee | oordeel van de AI | Verzamelbegrip | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: archiefkopie in RSGB archief; abstract RSGB-supertype (verblijfsobject of overig gebouwd object) |
| Gebouwinstallatie | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Gemeente | nee | oordeel van de AI | Variant van Gemeente (BAG) | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| Huishouden | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| IngeschrevenPersoon → Ingeschreven persoon | ja | match vanuit deze wiki |  |  |
| Ingezetene | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Inrichtingselement | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| KadastraalPerceel → Kadastraal perceel | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| KadastraleGemeente | nee | oordeel van de AI | Referentie | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: landelijke tabel van het Kadaster |
| KadastraleOnroerendeZaak → Kadastrale onroerende zaak | ja | oordeel van de AI |  | kadastrale onroerende zaak: een begrip dat gemeenten kennen (WOZ, grondzaken); supertype van perceel en appartementsrecht |
| KadastraleOnroerendeZaakAantekening | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: aantekening bij een kadastrale onroerende zaak |
| Kunstwerkdeel | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Land | nee | oordeel van de AI | Referentie | oud BO, valt af want het criterium faalt duidelijk: landelijke tabel (Landentabel) |
| LandOfgebied | nee | oordeel van de AI | Referentie | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: landelijke tabel (Landentabel) |
| LocatieaanduidingAdresWOZObject | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| MaatschappelijkeActiviteit → Maatschappelijke activiteit | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Nationaliteit | ja | oordeel van de AI |  | nationaliteit van een natuurlijk persoon in de BRP, met verkrijging en verlies |
| Nationaliteit | nee | oordeel van de AI | Referentie | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: landelijke tabel (Nationaliteitentabel) |
| NatuurlijkPersoon → Natuurlijk persoon | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| NederlandseNationaliteitIngeschrevenPersoon → Nederlanderschap | ja | oordeel van de AI |  | het goedgekeurde wiki-element Nederlanderschap matcht hierop; het GGM heeft het als groepattribuutsoort, maar de wiki ziet het als BO |
| NietNatuurlijkPersoon → Niet-natuurlijk persoon | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Nummeraanduiding | nee | oordeel van de AI | Variant van Nummeraanduiding (BAG) | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| ObjecttypeA | nee | oordeel van de AI | Hulpmiddel | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeB | nee | oordeel van de AI | Hulpmiddel | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeC | nee | oordeel van de AI | Hulpmiddel | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeD | nee | oordeel van de AI | Hulpmiddel | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeE | nee | oordeel van de AI | Hulpmiddel | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeF | nee | oordeel van de AI | Hulpmiddel | voorbeeldobject uit de tekenwijze van het RSGB |
| ObjecttypeG | nee | oordeel van de AI | Hulpmiddel | voorbeeldobject uit de tekenwijze van het RSGB |
| OnbegroeidTerreindeel | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Onbestemd Adres | nee | besluit van de redacteur | Eigenschap | Oud BO: adresaanduiding die de gemeente vastlegt zonder vastgesteld verblijfsobject; subtype van het abstracte Object in RSGB. Herkenbaar en door de gemeente vastgelegd, maar het is een gegevensgroep van een adres. Advies: geen BO. |
| OndersteunendWaterdeel | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| OndersteunendWegdeel | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| OpenbareRuimte | nee | oordeel van de AI | Variant van OpenbareRuimte (BAG) | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| Overbruggingsdeel | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| OverigBenoemdTerrein | nee | oordeel van de AI | Variant van AdresseerbaarObject (BAG) | RSGB-object (overig benoemd terrein): een soort adresseerbaar object |
| OverigBouwwerk | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| OverigGebouwdObject | nee | oordeel van de AI | Variant van AdresseerbaarObject (BAG) | RSGB-object (overig gebouwd object): een soort adresseerbaar object |
| OverigeAdresseerbaarObjectAanduiding | nee | oordeel van de AI | Variant van Nummeraanduiding (BAG) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: aanduiding van een overig gebouwd object of benoemd terrein: een soort nummeraanduiding |
| OverigeScheiding | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Pand | nee | oordeel van de AI | Variant van Pand (BAG) | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| Partij | nee | oordeel van de AI | Referentie | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: landelijke tabel van de BRP |
| Provincie | nee | oordeel van de AI | Referentie | oud BO, valt af want het criterium faalt duidelijk: landelijke tabel; geen relaties |
| Rechtspersoon → Persoon | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Reisdocument | ja | match vanuit deze wiki |  |  |
| Scheiding | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Spoor | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Tenaamstelling | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Tunneldeel | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Vegetatieobject | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| VerblijfadresIngeschrevenPersoon → Verblijfplaats | ja | oordeel van de AI |  | het goedgekeurde wiki-element Verblijfplaats matcht hierop; het GGM heeft het als groepattribuutsoort, maar de wiki ziet het als BO |
| Verblijfsobject | nee | oordeel van de AI | Variant van Verblijfsobject (BAG) | archiefkopie in RSGB archief; de levende kopie Verblijfsobject in BAG wordt BO en neemt het oude BO over |
| Verblijfstitel | ja | oordeel van de AI |  | verblijfstitel van een vreemdeling in de BRP, met ingang en einde |
| Vestiging | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| WOZ-Waarde → WOZ-waarde | ja | oordeel van de AI |  | WOZ-waarde die de gemeente per peildatum vaststelt en beschikt, met eigen bezwaar; de Bedrijfsarchitectuur-wiki ziet het als BO |
| WOZ-deelobject | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| WOZ-object | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Waterdeel | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Wegdeel | nee | oordeel van de AI | Variant van IMGeo-object (Beheer Openbare Ruimte) | BGT-object: een soort IMGeo-object, met dezelfde werkwijze (bijhouding van de BGT) |
| Wijk | nee | oordeel van de AI | Variant van Wijk (BAG) | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| Woonplaats | nee | oordeel van de AI | Variant van Woonplaats (BAG) | archiefkopie in RSGB archief; de levende kopie in BAG is BO en houdt haar eigen oude BO |
| ZakelijkRecht | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Zekerheidsrecht | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### Reden aanvraag

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Andere reden afwijkende startdatum | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Andere reden verzoek | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Diensten::Aanvraag | nee | oordeel van de AI | Hulpmiddel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Diensten::Aanvraag levensonderhoud | nee | oordeel van de AI | Hulpmiddel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Gestopt betaald werk | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopt of verkocht eigen bedrijf | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopte bijstanduitkering | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopte detentie | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopte of verlaagde alimentatie | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopte studiefinanciering | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Gestopte uitkering | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Ingang bijstandsuitkering | nee | oordeel van de AI | Deel | gegevens over de ingangsdatum bij een aanvraag om levensonderhoud |
| Levenssituatie::Levenssituatie | nee | oordeel van de AI | Verzamelbegrip | abstracte reden zonder gegevens |
| Opname instelling | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Overleden partner | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Reden aanvraag | nee | oordeel van de AI | Indeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Reden aanvraag Levensonderhoud | nee | oordeel van de AI | Indeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Reden afwijkende startdatum | nee | oordeel van de AI | Indeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Verbroken relatie | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Vertrek uit asielzoekerscentrum | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Wachten DigiD | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |
| Wachten beslissing instantie | nee | oordeel van de AI | Deel | reden bij een aanvraag om levensonderhoud; onderdeel van de aanvraag |

### Samenwerkomgeving

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| AgendaItem | nee | oordeel van de AI | Deel | afspraak in de mailbox van een team |
| Bestand | nee | oordeel van de AI | Hulpmiddel | bestand in de samenwerkomgeving |
| Bibliotheek | nee | oordeel van de AI | Hulpmiddel | groepering van bestanden in de samenwerkomgeving |
| Chatbericht | nee | oordeel van de AI | Hulpmiddel | bericht in een kanaal |
| Emailbericht | nee | oordeel van de AI | Hulpmiddel | bericht in de mailbox van een team |
| Inhoudstype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Kanaal | nee | oordeel van de AI | Hulpmiddel | onderdeel van de samenwerkomgeving |
| Kolom | nee | oordeel van de AI | Hulpmiddel | veld van een lijst |
| Lijst | nee | oordeel van de AI | Hulpmiddel | lijst in de samenwerkomgeving |
| Lijstitem | nee | oordeel van de AI | Hulpmiddel | waarde in een lijst |
| Mailbox | nee | oordeel van de AI | Hulpmiddel | mailbox van een team |
| Samenwerkomgeving | ja | oordeel van de AI |  | digitale werkomgeving van een team (zoals een Teams- of SharePoint-site) die de gemeente beheert en archiveert |
| Team | nee | oordeel van de AI | Deel | groep leden van een samenwerkomgeving |
| Teamlid | nee | oordeel van de AI | Koppeling | medewerker of externe persoon als lid van een team |
| Teamlidmaatschap | nee | oordeel van de AI | Koppeling | lidmaatschap van een teamlid |
| Teamtaak | nee | oordeel van de AI | Deel | taak in de mailbox van een team |

### Schuldhulpverlening

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aanmelding | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: fase van het schuldhulptraject |
| Begeleiding | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: fase van het schuldhulptraject |
| Begeleidingssoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Contactpersoon | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Crisisinterventie | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: fase van het schuldhulptraject |
| InformatieEnAdvies | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: fase van het schuldhulptraject |
| Inkomen | nee | oordeel van de AI | Eigenschap | oud BO, valt af want het criterium faalt duidelijk: inkomen in de leefsituatie van een cliënt |
| Intake | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: fase van het schuldhulptraject |
| Leefsituatie | ja | besluit van de redacteur |  | Oud BO: de financiële en sociale situatie van een cliënt op een moment (met geldigheid), verbonden met Client, Inkomen, Partner, Woningbezit en WSNP-traject. De Bedrijfsarchitectuur-wiki twijfelt tussen Ondernemer en WSNP-traject. Advies: geen BO, een eigenschap van de cliënt in het traject. |
| Moratorium | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Nazorg | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: fase van het schuldhulptraject |
| Ondernemer | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Oplossing | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: fase van het schuldhulptraject (de schuldregeling of kwijtschelding) |
| Oplossingssoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Partner | nee | oordeel van de AI | Variant van NatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een natuurlijk persoon in de leefsituatie van een cliënt |
| PlanVanAanpak → Plan van aanpak | ja | oordeel van de AI |  | plan van aanpak in de schuldhulpverlening, dat de Wgs voorschrijft en dat de gemeente vaststelt |
| Schuld | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Schuldeiser | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Schuldhulporganisatie | nee | oordeel van de AI | Variant van NietNatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort niet-natuurlijk persoon |
| Schuldhulptraject | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Schuldregeling | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Stabilisatie | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: fase van het schuldhulptraject |
| Uitstroom | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: gegevens over de beëindiging van een schuldhulptraject |
| VoorlopigeVoorziening | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: tijdelijke regeling binnen een schuldhulptraject |
| WSNP-traject | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| WSNP-verklaring | ja | besluit van de redacteur |  | Oud BO zonder attributen of relaties. Het is de verklaring (art. 285 Faillissementswet) die de gemeente of kredietbank afgeeft voor toelating tot de WSNP: een eigen product van de gemeente. Advies: BO. |
| Woningbezit | nee | oordeel van de AI | Eigenschap | oud BO, valt af want het criterium faalt duidelijk: woningbezit in de leefsituatie van een cliënt |

### Sociaal Domein Generiek

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| AanvraagStadspas | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Alimentatie | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Ander inkomen | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Bankrekening | nee | oordeel van de AI | Variant van Vermogenscomponent (Sociaal Domein Generiek) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: bankrekening als vermogensbestanddeel van een cliënt |
| Beslag op inkomen | nee | oordeel van de AI | Variant van Kostencomponent (Sociaal Domein Generiek) | een soort kostencomponent |
| Betaald werk | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Client → Cliënt | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Clientbegeleider → Cliëntbegeleider | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Dertiende maand - eindejaarsuitkering | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Draagkracht | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Draagkrachtregime | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Eigen bedrijf | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Eigen bijdrage | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Gerechtelijke uitspraak | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: grondslag van een gezagsverhouding, zonder eigen gegevens |
| Gezagsverhouding | ja | oordeel van de AI |  | gezag of curatele over een persoon, met ingang en einde, dat de gemeente registreert |
| Heffingskorting | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort inkomstencomponent |
| Hobby | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Huishouden → Feitelijk huishouden | ja | oordeel van de AI |  | eigen definitie: de personen die in een woning samen een huishouden voeren en dezelfde voorzieningen gebruiken, wat het sociaal domein vaststelt; Huishouden in RSGBPlus is de geregistreerde samenlevingsvorm op een adres. Overwogen namen: Feitelijk huishouden, Leefeenheid |
| Hypotheek | nee | oordeel van de AI | Variant van Vermogenscomponent (Sociaal Domein Generiek) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort vermogenscomponent |
| Incident | ja | oordeel van de AI |  | incident waarop een zorgelijke situatie berust, met tijd, plaats en informering van betrokkenen |
| Inkomstencomponent | ja | oordeel van de AI |  | inkomsten van een cliënt die de gemeente vastlegt en controleert voor het recht op een dienst; supertype van alle soorten inkomsten |
| Inkomstenverhouding | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: groepering van inkomstencomponenten van een cliënt |
| Inkomstenvermindering | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Kostencomponent | ja | oordeel van de AI |  | kosten van een cliënt die het berekende inkomen verlagen en die de gemeente vastlegt; supertype van 4 soorten |
| Leverancier | nee | oordeel van de AI | Variant van Leverancier (Inkoop) | duplicaat: dezelfde definitie als Leverancier in Inkoop, dat BO is, en geen eigen toelichting; besluit van de redacteur (2026-12-19): een echt duplicaat wordt geen eigen BO |
| Loonbeslag | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | een soort inkomstencomponent |
| Maaltijdvergoeding | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | een soort inkomstencomponent |
| Motorvoertuig | nee | oordeel van de AI | Variant van Vermogenscomponent (Sociaal Domein Generiek) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort vermogenscomponent |
| Onderhoudsplicht | nee | oordeel van de AI | Koppeling | wettelijke plicht binnen een onderhoudsverhouding |
| Onderhoudsverhouding | nee | oordeel van de AI | Koppeling | verhouding tussen onderhoudsplichtige en onderhoudsgerechtigde |
| Onkostenvergoeding | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | een soort inkomstencomponent |
| Onroerend goed | nee | oordeel van de AI | Variant van Vermogenscomponent (Sociaal Domein Generiek) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort vermogenscomponent |
| Pensioen | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Primair inkomstencomponent | nee | oordeel van de AI | Verzamelbegrip | oud BO, valt af want het criterium faalt duidelijk: tussenlaag van Inkomstencomponent zonder eigen gegevens |
| Profiel | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: bundeling van gegevens van een cliënt; definitie ontbreekt |
| Reiskosten naar het werk | nee | oordeel van de AI | Variant van Kostencomponent (Sociaal Domein Generiek) | een soort kostencomponent |
| Reiskostenvergoeding | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | een soort inkomstencomponent |
| Relatie | nee | oordeel van de AI | Variant van NatuurlijkPersoon (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: rol van een natuurlijk persoon tegenover een cliënt |
| Relatiesoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Secundair inkomstencomponent | nee | oordeel van de AI | Verzamelbegrip | oud BO, valt af want het criterium faalt duidelijk: tussenlaag van Inkomstencomponent zonder eigen gegevens |
| Sociale Groep | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: groep waartoe een persoon behoort |
| Sociale Relatie | nee | oordeel van de AI | Koppeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: relatie tussen personen |
| Stadspas | ja | besluit van de redacteur |  |  |
| Stage | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Studiefinanciering | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Te betalen alimentatie | nee | oordeel van de AI | Variant van Kostencomponent (Sociaal Domein Generiek) | een soort kostencomponent |
| Uitkering | nee | besluit van de redacteur | Variant van Inkomstencomponent (Sociaal Domein Generiek) | Oud BO, hier een soort Inkomstencomponent: inkomsten van een cliënt uit een uitkering (beslag, toeslag, verlaging). Besluit 2 noemt Uitkering als voorbeeld van een eigen BO, maar de uitkering die de gemeente zelf verstrekt is Inkomensvoorziening (BO); dit object is het inkomen dat de gemeente over de cliënt vastlegt. Advies: geen BO. |
| Vakantiegeld | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Vergoeding | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | oud BO, valt af want het criterium faalt duidelijk: een soort inkomstencomponent |
| Vergoeding in natura | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | een soort inkomstencomponent |
| Verlaging door boete | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Verlaging door maatregel | nee | oordeel van de AI | Variant van Inkomstencomponent (Sociaal Domein Generiek) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Vermogenscomponent | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Vrijlating inkomsten | nee | oordeel van de AI | Deel | deel van de inkomsten dat bij de berekening buiten beschouwing blijft |
| Waardepeiling | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: waarde van een vermogenscomponent op een peilmoment |

### Sociale Teams

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Behandeling | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: onderdeel van een sociaal-teamdossier |
| Behandelsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Bijzonderheid | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: onderdeel van een sociaal-teamdossier |
| Bijzonderheidsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Caseaanmelding | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: aanmelding binnen een sociaal-teamdossier, alleen een datum |
| Doelstelling | nee | besluit van de redacteur | Deel | Oud BO; dezelfde GGM-definitie als Doelstelling in Financien (BO), maar hier het doel in een sociaal-teamdossier, met een eigen typering (Doelstellingsoort). Volgens besluit 3 is een ander begrip een BO met een specifiekere naam. Advies: geen BO, deel van het dossier. |
| Doelstellingsoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| SociaalTeamDossier → Sociaalteamdossier | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| SociaalteamDossiersoort | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |

### Sport

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Afnemer | nee | oordeel van de AI | Variant van Rechtspersoon (RSGBPlus) | rol van een persoon die een sportlocatie gebruikt |
| Belijning | nee | oordeel van de AI | Deel | oud BO, valt af want het criterium faalt duidelijk: onderdeel van een sportveld |
| Bezetting | nee | oordeel van de AI | Eigenschap | oud BO, valt af want het criterium faalt duidelijk: aantal deelnemers |
| Binnenlocatie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Gebruik | ja | oordeel van de AI |  | gebruik van een sportlocatie door een afnemer in een periode, dat tot een factuur leidt |
| Gebruikstype | nee | oordeel van de AI | Indeling | typering (naam op -soort, -type of Categorie): een indeling zonder eigen exemplaren met levenscyclus |
| Onderhoudskosten | nee | oordeel van de AI | Eigenschap | oud BO, valt af want het criterium faalt duidelijk: bedrag |
| Rooster | ja | oordeel van de AI |  | rooster van een sportlocatie dat een organisatorische eenheid onderhoudt, met status en looptijd |
| Roosteractiviteit | nee | oordeel van de AI | Deel | activiteit in een rooster |
| Sportlocatie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Sportmateriaal | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Sportpark | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Sportvereniging | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Veld | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Zwembad | nee | oordeel van de AI | Deel | bassin in een zwembadgebouw op een sportlocatie |

### Subsidies

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Betaalmoment | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Rapportagemoment | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: moment van verantwoording bij een subsidie |
| Sector | nee | oordeel van de AI | Indeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: indeling van subsidies naar sector |
| Subsidie | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Subsidieaanvraag | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Subsidiebeschikking | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Subsidiecomponent | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Subsidieprogramma | ja | oordeel van de AI |  | subsidieprogramma waaruit de gemeente samenhangende subsidies verleent, met looptijd en begroting |
| Taak | nee | oordeel van de AI | Deel | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: activiteiten in het kader van een subsidie |

### Terug- en invordering

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aflossing | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Aflossingsafspraak | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Aflossingsplan | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Afschrijving | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Betaalcomponent | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Boetevordering | nee | oordeel van de AI | Variant van Vordering (Terug- en invordering) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Conservatoir beslag | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Correctie | nee | oordeel van de AI | Gebeurtenis | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Debiteur → Invorderingsdebiteur | ja | oordeel van de AI |  | eigen definitie: een persoon op wie de gemeente vorderingen heeft in de terug- en invordering, met aflossingsplan en leenbijstand; Debiteur in Financien is iemand aan wie de gemeente heeft geleverd. Overwogen namen: Invorderingsdebiteur, Terugvorderingsdebiteur |
| Incassokostenvordering | nee | oordeel van de AI | Variant van Vordering (Terug- en invordering) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Interventie | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Interventieverzoek | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Invorderingsbasis | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Krediethypotheek | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Krediethypotheekvordering | nee | oordeel van de AI | Variant van Vordering (Terug- en invordering) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Kwijtschelding | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Leenbijstand | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Leenbijstandvordering | nee | oordeel van de AI | Variant van Vordering (Terug- en invordering) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Loonbeslagafspraak | nee | oordeel van de AI | Deel | een soort aflossingsafspraak, onderdeel van een aflossingsplan; Aflossingsafspraak is geen BO |
| Rechtmaand | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Rentevordering | nee | oordeel van de AI | Variant van Vordering (Terug- en invordering) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Restitutie | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Terugvorderingsverzoek | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Uitstel aflossing | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Vermindering terugvordering | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Verrekening | nee | oordeel van de AI | Variant van Vordering (Terug- en invordering) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Verwijtbare vordering | nee | oordeel van de AI | Variant van Vordering (Terug- en invordering) | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Vordering | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Vorderingscomponent | nee | oordeel van de AI | Deel | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |

### Vastgoed

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Aanbesteding Vastgoed | nee | oordeel van de AI | Variant van Aanbesteding (Inkoop) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort aanbesteding |
| Adresaanduiding | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Bouwdeel | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Bouwdeelelement | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| CultuurOnbebouwd | nee | oordeel van de AI | Indeling | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: soort cultuur van een onroerende zaak |
| Eigenaar | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Gebruiksdoel | nee | oordeel van de AI | Indeling | oud BO, valt af want het criterium faalt duidelijk: gebruiksdoel van een gebouwd object |
| Huurder | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Inspectie → Vastgoedinspectie | ja | oordeel van de AI |  | inspectie van een vastgoedobject die tot een meerjarenonderhoudsplan leidt |
| KpBetrokkenBij | nee | oordeel van de AI | Koppeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| KpOnstaanUit | nee | oordeel van de AI | Koppeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| LocatieaanduidingWozObject | nee | oordeel van de AI | Eigenschap | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: nadere locatie van een WOZ-object |
| Locatieonroerendezaak | nee | oordeel van de AI | Eigenschap | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| MJOP | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| MJOP-Item | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| NADAanvullingBRP | nee | oordeel van de AI | Variant van Nummeraanduiding (BAG) | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Objectrelatie | nee | oordeel van de AI | Koppeling | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Offerte | nee | oordeel van de AI | Variant van Offerte (RGBZPlus) | duplicaat: dezelfde definitie als Offerte in RGBZPlus, dat het BO draagt, en geen eigen toelichting (besluit 3, Duplicaten) |
| Pachter | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Prijzenboekitem | nee | oordeel van de AI | Referentie | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Vastgoed Contract → Vastgoedcontract | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Vastgoedcontractregel | nee | oordeel van de AI | Deel | oude markering en Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Vastgoedobject | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Verhuurbaar Eenheid → Verhuurbare eenheid | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| WOZ-Belang → WOZ-belang | ja | oordeel van de AI |  | belang van een persoon bij een WOZ-object (eigenaar of gebruiker), waarop de WOZ-beschikking steunt; de Bedrijfsarchitectuur-wiki ziet het als BO |
| Werkbon | ja | oordeel van de AI |  | oude markering en Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Zakelijk Recht | nee | oordeel van de AI | Variant van ZakelijkRecht (RSGBPlus) | oud BO, valt af; de Bedrijfsarchitectuur-wiki noemt het ook geen BO: een soort zakelijk recht |

### Vroegsignalering

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| AanleverendeOrganisatie | nee | oordeel van de AI | Koppeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Contactpersoon | nee | oordeel van de AI | Eigenschap | contactgegevens van een aanleverende organisatie |
| Contactpoging | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Signaalpartner | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Vroegsignaal | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Vroegsignaalzaak | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |

### Werk

| Entiteit | BO | Grond | Type | Reden |
|---|---|---|---|---|
| Arbeidsmarktkwalificaties | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Arbeidsperiode | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Arbeidsverhouding | nee | oordeel van de AI | Koppeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Arbeidsvermogen | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Bemiddelingsactiviteit | nee | oordeel van de AI | Gebeurtenis | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Bemiddelingsberoep | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| BeschikbaarVoorArbeid | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| BeschikbaarVoorBemiddeling | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| DoelReintegratievoorziening | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Doelgroep | nee | oordeel van de AI | Indeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Doelgroepenregister | nee | oordeel van de AI | Referentie | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Flexibiliteit | nee | oordeel van de AI | Eigenschap | kenmerk van een werkzoekende |
| Loonkostensubsidie | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Mobiliteit | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Ontheffing → Ontheffing arbeidsverplichtingen | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Opleiding | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Opleidingsnaam | nee | oordeel van de AI | Indeling | naam van een opleiding |
| OpleidingsnaamGecodeerd | nee | oordeel van de AI | Indeling | codering van een opleidingsnaam |
| OpleidingsnaamOngecodeerd | nee | oordeel van de AI | Indeling | naam van een opleiding als tekst |
| Opleidingsniveau | nee | oordeel van de AI | Indeling | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Reintegratievoorziening → Re-integratievoorziening | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| Rijbewijs /Certificaat | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Taalbeheersing | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| TaalbeheersingNederlands | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Vaardigheidsvaststelling | nee | oordeel van de AI | Eigenschap | vastgestelde vaardigheid van een werkzoekende |
| Voorkeur | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| VrijstellingArbeidsplicht | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Werkervaring | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Werkzaamheden als mantelzorger | nee | oordeel van de AI | Eigenschap | werkzaamheden van een werkzoekende naast arbeid |
| Werkzaamheden anders dan in arbeidsverhouding | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |
| Werkzoekende | ja | oordeel van de AI |  | Bedrijfsarchitectuur-wiki: BO; licht getoetst, de vier criteria houden stand |
| ZelfredzaamheidScore | nee | oordeel van de AI | Eigenschap | Bedrijfsarchitectuur-wiki: geen BO; licht getoetst |

## Gefilterd

| Type | Betekenis | Aantal |
|---|---|---|
| Waardelijst | enumeratie, geen object | 838 |
| Techniek | class zonder stereotype Objecttype, attribuutgroep, codetabel of extern | 101 |
| Archiefkopie | verouderde kopie in een package archief | 2 |
| IMBOR-bovenlaag | abstracte indeling van IMBOR, geen beheerobject | 6 |
| IMBOR-subtype | IMBOR onder het hoofdgroepniveau: staat in GGM-specialisaties van zijn hoofdgroep | 442 |
