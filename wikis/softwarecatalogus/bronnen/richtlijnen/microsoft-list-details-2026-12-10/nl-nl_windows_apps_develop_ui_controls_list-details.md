Inhoudsopgave 

Editormodus afsluiten

Vraag het aan Learn

Vraag het aan Learn

Leesmodus

Inhoudsopgave
[Lezen in het Engels](#)

Toevoegen

Toevoegen aan plannen

---

Markdown kopiëren

Afdrukken

---

Notitie

Voor toegang tot deze pagina is autorisatie vereist. U kunt proberen [u aan te melden](#) of de directory te wijzigen.

Voor toegang tot deze pagina is autorisatie vereist. U kunt proberen de mappen te wijzigen.

# Patroon lijst/details

Feedback

Het patroon lijst/details heeft een lijstvenster (meestal met een [lijstweergave](lists)) en een detailvenster voor inhoud. Wanneer een item in de lijst is geselecteerd, wordt het detailvenster bijgewerkt. Dit patroon wordt vaak gebruikt voor e-mail- en adresboeken.

> **Belangrijke API's**: [ListView-klasse](/nl-nl/windows/windows-app-sdk/api/winrt/microsoft.UI.Xaml.Controls.ListView), [SplitView-klasse](/nl-nl/windows/windows-app-sdk/api/winrt/microsoft.ui.xaml.controls.splitview)

![Voorbeeld van lijstdetailspatroon](images/list-detail-pattern.png)

## Is dit het juiste patroon?

Het patroon lijst/details werkt goed als u het volgende wilt doen:

- Bouw een e-mail-app, adresboek of een app die is gebaseerd op een indeling met lijstdetails.
- Zoek en geef prioriteit aan een grote verzameling inhoud.
- Hiermee staat u het snel toevoegen en verwijderen van items uit een lijst toe terwijl u heen en weer werkt tussen contexten.

## De juiste stijl kiezen

Bij het implementeren van het patroon lijst/details wordt u aangeraden de gestapelde stijl of de stijl naast elkaar te gebruiken op basis van de hoeveelheid beschikbare schermruimte.

| Beschikbare vensterbreedte | Aanbevolen stijl |
| --- | --- |
| 320 epx-640 epx | Gestapeld |
| 641 epx of breder | Naast elkaar |

## Gestapelde stijl

In de gestapelde stijl is slechts één deelvenster tegelijk zichtbaar: de lijst of de details.

![Een lijstdetail in gestapelde modus](images/patterns-md-stacked.png)

De gebruiker begint bij het lijstvenster en zoomt in op het detailvenster door een item in de lijst te selecteren. Voor de gebruiker lijkt het alsof de lijst- en detailweergaven op twee afzonderlijke pagina's bestaan.

### Een gestapeld lijst-/detailpatroon maken

Een manier om het gestapelde lijst-/detailpatroon te maken, is door afzonderlijke pagina's te gebruiken voor het lijstvenster en het detailvenster. Plaats de lijstweergave op één pagina en het detailvenster op een afzonderlijke pagina.

![Onderdelen voor de gestapelde-stijl detailweergave van de lijst](images/patterns-ld-stacked-parts.png)

Voor de lijstweergavepagina werkt een [besturingselement voor lijstweergaven](lists) goed voor het presenteren van lijsten die afbeeldingen en tekst kunnen bevatten.

Gebruik voor de detailweergavepagina het [inhoudselement](../layout-panels) dat het meest zinvol is. Als u veel afzonderlijke velden hebt, kunt u overwegen om een **rasterindeling** te gebruiken om elementen in een formulier te rangschikken.

Voor navigatie tussen pagina's [raadpleegt u navigatiegeschiedenis en achterwaartse navigatie voor Windows-apps](../navigation/navigation-history-and-backwards-navigation).

## Zij-aan-zij stijl

In de stijl naast elkaar zijn het lijstvenster en detailvenster tegelijkertijd zichtbaar.

![Het lijst/detail-patroon](images/patterns-listdetail-400x227.png)

De lijst in het lijstvenster bevat een selectie-indicator om het momenteel geselecteerde item te markeren. Als u een nieuw item in de lijst selecteert, wordt het detailvenster bijgewerkt.

### Een lijst/detailpatroon naast elkaar maken

Een manier om een lijst-/detailpatroon naast elkaar te maken, is door het [besturingselement voor gesplitste weergave](split-view) te gebruiken. Plaats de lijstweergave in het deelvenster Gesplitste weergave en de detailweergave in de inhoud van de gesplitste weergave.

![onderdelen van gesplitste weergave voor lijstdetails](images/patterns-ld-splitview-parts.png)

Voor het lijstvenster werkt een [besturingselement voor lijstweergaven](lists) goed voor het presenteren van lijsten die afbeeldingen en tekst kunnen bevatten.

Gebruik voor de detailinhoud het [inhoudselement](../layout-panels) dat het meest zinvol is. Als u veel afzonderlijke velden hebt, kunt u overwegen om een **rasterindeling** te gebruiken om elementen in een formulier te rangschikken.

## Adaptieve indeling

Als u een lijst-/detailpatroon voor elke schermgrootte wilt implementeren, maakt u een responsieve [gebruikersinterface met een adaptieve indeling](../layouts-with-xaml).

![Detailindeling van adaptieve lijst](images/patterns_listdetail.png)

### Een patroon voor adaptieve lijsten/details maken

Als u een adaptieve indeling wilt maken, [**definieert u verschillende VisualStates**](/nl-nl/windows/windows-app-sdk/api/winrt/microsoft.ui.xaml.visualstate) voor uw gebruikersinterface en declareert u onderbrekingspunten voor de verschillende statussen met [**AdaptiveTriggers**](/nl-nl/windows/windows-app-sdk/api/winrt/microsoft.UI.Xaml.AdaptiveTrigger).

## De voorbeeldcode halen

De volgende voorbeelden implementeren het patroon lijst/details met adaptieve indelingen en demonstreren gegevensbinding voor statische, database- en onlineresources:

- [Voorbeeld van master/detail](https://github.com/Microsoft/Windows-universal-samples/tree/main/Samples/XamlMasterDetail)
- [ListView- en GridView-voorbeeld](https://github.com/Microsoft/Windows-universal-samples/tree/main/Samples/XamlListView)
- [Klantorderdatabasevoorbeeld](https://github.com/Microsoft/Windows-appsample-customers-orders-database)
- [Voorbeeld van RSS-lezer](https://github.com/Microsoft/Windows-appsample-rssreader)

## Verwante artikelen

- [Lijsten](lists)
- [App- en opdrachtbalken](command-bar)
- [ListView-klasse](/nl-nl/windows/windows-app-sdk/api/winrt/microsoft.UI.Xaml.Controls.ListView)
- [SplitView-klasse](/nl-nl/windows/windows-app-sdk/api/winrt/microsoft.ui.xaml.controls.splitview)

Met ons samenwerken op GitHub

De bron voor deze inhoud vindt u op GitHub, waar u ook problemen en pull-aanvragen kunt maken en controleren. Bekijk onze [gids voor inzenders](https://learn.microsoft.com/contribute/content/how-to-write-quick-edits) voor meer informatie.

![](https://learn.microsoft.com/windows/images/windows11.svg)
![](https://learn.microsoft.com/windows/images/windows11.svg)

Windows developer

[Een probleem met documentatie openen](#)
[Productfeedback geven](https://www.microsoft.com/en-us/windowsinsider/feedbackhub/fb)

---

## Feedback

Is deze pagina nuttig?

Ja

No

No

Hulp nodig bij dit onderwerp?

Wilt u Ask Learn gebruiken om iets te verduidelijken of u door dit onderwerp te leiden?

Vraag het aan Learn

Vraag het aan Learn

 Een oplossing voorstellen?

---

## Aanvullende resources

---

- Laatst bijgewerkt om 
  2026-09-27
