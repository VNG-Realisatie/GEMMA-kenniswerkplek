Het HTML-attribuut [aria-describedby](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Attributes/aria-describedby), waarmee je een description toevoegt, mag alleen ‘platte tekst’ bevatten. Platte tekst staat voor tekst zonder verdere opmaak en heeft geen extra HTML voor opmaak of betekenis.

Opgemaakte tekst noemen we [‘rich text’](https://github.com/orgs/nl-design-system/discussions/289). Screenreaders geven deze informatie niet goed door of slaan het zelfs helemaal over in een description.

**Let op**: NL Design System adviseert ook geen tooltip te gebruiken voor het verbergen van **essentiële informatie**. Zie de discussie over [Toggletip](https://github.com/orgs/nl-design-system/discussions/298) op GitHub.

## Demo video

In de demo-video kun je zien en/of horen dat VoiceOver de opsomming uit de description overslaat als een formulierveld de toetsenbordfocus krijgt. NVDA in Firefox doet hetzelfde.

![Demo video opsomming uit de description in VoiceOver - YouTube Thumbnail](https://i.ytimg.com/vi_webp/ejiB-JSJzPE/maxresdefault.webp)

## Description-beslisboom

Wat zijn de opties om informatie en uitleg toe te voegen aan een formulier en de invoervelden?
Volg de beslisboom.

### Vraag 1: Gaat de informatie over alle formuliervelden?

- **Ja**: Plaats de informatie vlak boven het formulier en onder het bijbehorende kopje. Je kunt hierbij rich text gebruiken.
- **Nee**: Ga naar vraag 2.

### Vraag 2: Gaat de informatie over een enkel veld of een groep velden, gegroepeerd in een fieldset?

- **Een enkel veld**: Ga naar vraag 3a.
- **Een groep velden**: Ga naar vraag 4a.

### Vraag 3a: Is de informatie bij het formulierveld platte tekst?

- **Ja**: Plaats de informatie in een description.
- **Nee**: Ga naar vraag 3b.

### Vraag 3b: Is het noodzakelijk dat de informatie bij het formulierveld rich text bevat?

- **Ja**: Overweeg een [meerstappenformulier](/richtlijnen/formulieren/meerdere-stappen/), waarbij de informatie vlak boven het formulier en onder het bijbehorende kopje van de betreffende stap staat.
- **Nee**: Herschrijf de tekst van de description, zodat deze alleen platte tekst bevat.

### Vraag 4a: Is de informatie bij de gegroepeerde velden platte tekst?

- **Ja**: Plaats de informatie in een description gekoppelt aan de [`<fieldset>`](/richtlijnen/formulieren/descriptions/plaatsing-bij-fieldset/).
- **Nee**: Ga naar vraag 4b.

### Vraag 4b: Is het noodzakelijk dat de informatie bij de gegroepeerde velden rich text bevat?

- **Ja**: Overweeg een [meerstappenformulier](/richtlijnen/formulieren/meerdere-stappen/), waarbij de informatie vlak boven het formulier van de betreffende stap staat.
- **Nee**: Herschrijf de tekst van de description, zodat deze toch alleen platte tekst bevat. Dan ben je er zeker van dat àlle gebruikers de informatie kunnen lezen.

## Voorbeelden

Niet doen

Een opsomming in een description.

Nieuw wachtwoord

Je wachtwoord moet de volgende elementen bevatten:

- Minimaal 9 karakters.
- Een hoofdletter.
- Een cijfer.

Code

```
<p><label for="wachtwoord-dont">Nieuw wachtwoord</label></p>
<div id="description-wachtwoord-dont">
  <p>Je wachtwoord moet de volgende elementen bevatten:</p>
  <ul>
    <li>Minimaal 9 karakters.</li>
    <li>Een hoofdletter.</li>
    <li>Een cijfer.</li>
  </ul>
</div>
<p>
  <input
    id="wachtwoord-dont"
    type="password"
    name="nieuw-wachtwoord"
    autocomplete="new-password"
    aria-describedby="description-wachtwoord-dont"
  />
</p>
```

Doen

Alleen tekst in een description.

Nieuw wachtwoord

Je wachtwoord moet de volgende elementen bevatten: minimaal 9 karakters, een
hoofdletter en een cijfer.

Code

```
<p><label for="wachtwoord">Nieuw wachtwoord</label></p>
<p id="description-wachtwoord">
  Je wachtwoord moet de volgende elementen bevatten: minimaal 9 karakters, een
  hoofdletter en een cijfer.
</p>
<p>
  <input
    id="wachtwoord"
    type="password"
    name="nieuw-wachtwoord"
    autocomplete="new-password"
    aria-describedby="description-wachtwoord"
  />
</p>
```

Kopieer code

Doen

Zet informatie in rich tekst boven het formulier en onder het bijbehorende kopje.

### Open een spaarrekening

Om een spaarrekening te openen hebben we de volgende gegevens nodig:

- Het nummer van je paspoort of identiteitskaart.
- Je Burgerservicenummer (BSN), dit kun je vinden op je paspoort of
  identiteitskaart.
- Je adresgegevens.
- Je e-mailadres.

Code

```
<h3>Open een spaarrekening</h3>
<p>Om een spaarrekening te openen hebben we de volgende gegevens nodig:</p>
<ul>
  <li>Het nummer van je paspoort of identiteitskaart.</li>
  <li>
    Je Burgerservicenummer (BSN), dit kun je vinden op je paspoort of
    identiteitskaart.
  </li>
  <li>Je adresgegevens.</li>
  <li>Je e-mailadres.</li>
</ul>
<form>[het formulier]</form>
```

Kopieer code

## Meer lezen over gerelateerde WCAG-succescriteria op NL Design System

Op de WCAG succescriteria pagina’s op deze website lees je meer over veelgemaakte fouten en hoe je kunt testen of jouw website aan de succescriteria voldoet.

- [Succescriterium 1.3.1 Info en relaties](/wcag/1.3.1/)
- [Succescriterium 1.3.2 Betekenisvolle volgorde](/wcag/1.3.2/)
- [Succescriterium 2.4.3 Focus volgorde](/wcag/2.4.3/)
- [Succescriterium 2.4.6 Koppen en labels](/wcag/2.4.6/)
- [Succescriterium 3.3.2 Labels of instructies](/wcag/3.3.2/)

## Over deze richtlijnen

Deze richtlijnen worden onderhouden door NL Design System en zijn op dit moment in **beta**.

We willen graag van de community horen of ze werkbaar en nuttig zijn. Heb je vragen, aanvullingen of opmerkingen?
[Open een issue op GitHub](https://github.com/nl-design-system/documentatie/issues) en deel je mening.
