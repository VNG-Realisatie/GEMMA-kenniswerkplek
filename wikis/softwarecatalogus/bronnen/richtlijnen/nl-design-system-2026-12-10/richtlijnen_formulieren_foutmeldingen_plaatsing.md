Voor foutmeldingen geldt hetzelfde als voor descriptions: de beste locatie is boven het formulierveld. Bovendien moet de foutmelding `aria-describedby` gekoppeld zijn aan het formulierveld.

Hoe dit te doen is beschreven bij de richtlijn [Plaats descriptions tussen label en formulierveld](/richtlijnen/formulieren/descriptions/plaatsing/).

Doen

Plaats alle descriptions, ook de foutmeldingen, op een consistente plek, liefst tussen het label en het formulierveld.

Nieuw wachtwoord

Kies een wachtwoord van minimaal 8 karakters lang.

Invoerfout: Je gekozen wachtwoord is te kort.

Code

```
<p><label for="wachtwoord2">Nieuw wachtwoord</label></p>
<p id="description-wachtwoord2">
  Kies een wachtwoord van minimaal 8 karakters lang.
</p>
<p id="error-wachtwoord2">Invoerfout: Je gekozen wachtwoord is te kort.</p>
<p>
  <input
    id="wachtwoord2"
    type="password"
    name="nieuw-wachtwoord"
    aria-describedby="description-wachtwoord2 error-wachtwoord2"
  />
</p>
```

Kopieer code

Niet doen

Description boven het formulierveld en foutmelding eronder plaatsen.

Nieuw wachtwoord

Kies een wachtwoord van minimaal 8 karakters lang.

Invoerfout: Je gekozen wachtwoord is te kort.

Code

```
<p><label for="wachtwoord4">Nieuw wachtwoord</label></p>
<p id="description-wachtwoord4">
  Kies een wachtwoord van minimaal 8 karakters lang.
</p>
<p>
  <input
    id="wachtwoord4"
    type="password"
    name="nieuw-wachtwoord"
    aria-describedby="description-wachtwoord4 error-wachtwoord4"
  />
</p>
<p id="error-wachtwoord4">Invoerfout: Je gekozen wachtwoord is te kort.</p>
```

## Meer lezen over gerelateerde WCAG-succescriteria op NL Design System

Op de WCAG succescriteria pagina’s op deze website lees je meer over veelgemaakte fouten en hoe je kunt testen of jouw website aan de succescriteria voldoet.

- [Succescriterium 1.3.1 Info en relaties](/wcag/1.3.1/)
- [Succescriterium 1.3.2 Betekenisvolle volgorde](/wcag/1.3.2/)
- [Succescriterium 2.4.3 Focus volgorde](/wcag/2.4.3/)
- [Succescriterium 3.3.2 Labels of instructies](/wcag/3.3.2/)

## Over deze richtlijnen

Deze richtlijnen worden onderhouden door NL Design System en zijn op dit moment in **beta**.

We willen graag van de community horen of ze werkbaar en nuttig zijn. Heb je vragen, aanvullingen of opmerkingen?
[Open een issue op GitHub](https://github.com/nl-design-system/documentatie/issues) en deel je mening.
