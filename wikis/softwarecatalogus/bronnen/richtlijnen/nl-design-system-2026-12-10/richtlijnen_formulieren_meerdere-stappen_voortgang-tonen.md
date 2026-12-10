Als een formulier meerdere stappen heeft, is het in veel gevallen wenselijk dat een gebruiker weet in welke stap zij zich bevindt en hoeveel stappen er nog volgen. Dit kan duidelijkheid geven en onzekerheid bij de gebruiker verminderen, met name wanneer uit onderzoek blijkt dat hier behoefte aan is.

Een goed patroon in tekst hiervoor is bijvoorbeeld de tekst: **Stap 2 van 6** of **Vraag 2 van 6**.

Voeg deze informatie toe op twee plekken:

- In de `<title>` in de `<head>` van de pagina.
- Boven het formulier, bijvoorbeeld in het kopje van het formulier of vlak onder het kopje van het formulier.

Aanpassen van de `<title>` in de `<head>` geldt voor WCAG ook voor dynamisch gegenereerde formulieren en dus ook voor de verschillende stappen. Wanneer de gebruiker technisch gezien op dezelfde pagina blijft, en je met script de volgende formulierstap in beeld brengt, dan moet de paginatitel aangepast worden zodat die klopt bij de stap. Je kunt met script de titel aanpassen:

```
document.title = "Stap 3 van 6: Adresgegevens";
```

De stappen kort uitschrijven als tekst heeft de voorkeur boven een visuele weergave zoals in een progressbar. Tekst schaalt beter mee bij vergroting of op mobiele weergave. Bovendien is het sneller te lezen en wordt het beter gevonden.

Lees hierover [Using progress indicators](https://design-system.service.gov.uk/patterns/question-pages/#using-progress-indicators) en [Do less](https://designnotes.blog.gov.uk/2014/07/07/do-less-problems-as-shared-spaces/) op GOV.UK.

Op dit moment hebben we nog onvoldoende inzichten ‘of’, danwel ‘hoe’ dit patroon het best werkt bij formulieren waarbij het aantal stappen afhankelijk is van eerder gegeven antwoorden of gemaakte keuzes. Dit noemen we ook wel ‘conditionele stappen’. We leren hier graag meer over op basis van gebruikersonderzoek en praktijkervaringen.

Heb je inzichten of voorbeelden? Deel ze via de [GitHub Discussion ‘Voortgang indicatie - Meerstappenformulier’](https://github.com/orgs/nl-design-system/discussions/369) of op [gebruikersonderzoeken.nl].

## Voorbeelden

Doen

Beschrijf in de titel in welke stap van welk formulier de gebruiker is.

Met de titel bedoelen we hier het title-element. Bekijk de code voor een voorbeeld in HTML.

Stap 2 van 3, uw gegevens - Gemeente voorbeeld

Code

```
<title>Stap 2 van 3, uw gegevens - Gemeente voorbeeld</title>
```

Kopieer code

Niet doen

Voor elke (volgende) stap / dezelfde titel.

Met de titel bedoelen we hier het title-element. Bekijk de code voor een voorbeeld in HTML.

Contact opnemen - Gemeente voorbeeld

Code

```
<title>Contact opnemen - Gemeente voorbeeld</title>
```

Doen

Stap in het kopje van het formulier.

## Stap 2 van 3, uw gegevens

Code

```
<h2>Stap 2 van 3, uw gegevens</h2>
```

Kopieer code

Doen

Stap onder het kopje van het formulier.

## Uw gegevens

Stap 2 van 3

Code

```
<h2>Uw gegevens</h2>
<p>Stap 2 van 3</p>
```

Kopieer code

Doen

Stap onder het kopje van het formulier.

Gebruik hgroup om het kopje en de stappen semantisch aan elkaar te koppelen.

## Uw gegevens

Stap 2 van 3

Code

```
<hgroup>
  <h2>Uw gegevens</h2>
  <p>Stap 2 van 3</p>
</hgroup>
```

Kopieer code

Doen

De tekst van de stap opnemen in het kopje.

En deze visueel op een andere regel plaatsen.

## Stap 2 van 3 Titel van de stap

Code

```
<h2>
  <span class="exmaple-progress-indicator">Stap 2 van 3</span>
  Titel van de stap
</h2>
```

Kopieer code

Niet doen

In de HTML-code de stap boven het kopje van het formulier plaatsen.

Stap 2 van 3

## Uw gegevens

Code

```
<p>Stap 2 van 3</p>
<h2>Uw gegevens</h2>
```

## Meer lezen over gerelateerde WCAG-succescriteria op NL Design System

Op de WCAG succescriteria pagina’s op deze website lees je meer over veelgemaakte fouten en hoe je kunt testen of jouw website aan de succescriteria voldoet.

- [Succescriterium 1.3.2 Betekenisvolle volgorde](/wcag/1.3.2/)
- [Succescriterium 2.4.2 Paginatitel](/wcag/2.4.2/)
- [Succescriterium 3.2.3 Consistente navigatie](/wcag/3.2.3/)

## Over deze richtlijnen

Deze richtlijnen worden onderhouden door NL Design System en zijn op dit moment in **beta**.

We willen graag van de community horen of ze werkbaar en nuttig zijn. Heb je vragen, aanvullingen of opmerkingen?
[Open een issue op GitHub](https://github.com/nl-design-system/documentatie/issues) en deel je mening.
