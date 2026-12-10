“Dit veld is verplicht” geeft onvoldoende informatie. Een op maat geschreven foutmelding geeft de gebruiker veel meer houvast.

Geef de gebruiker ook nooit de schuld. De meeste mensen worstelen met alle informatie en functionaliteit op het web. Help gebruikers zo goed mogelijk om het formulier te versturen.

Maak foutmeldingen daarom zo veel mogelijk beschrijvend en op maat. Schrijf in plaats van “Ongeldige invoer” of “Dit veld is verplicht” bijvoorbeeld:

- Vul een geldig e-mailadres in, bijvoorbeeld [naam@voorbeeld.nl](mailto:naam@voorbeeld.nl).
- De geldigheidsdatum van uw paspoort moet in de toekomst zijn.
- Vul het huisnummer in zodat wij je bestelling kunnen opsturen.

Gebruik een punt aan het eind van de foutmelding (of andere melding). Dan stopt de screenreader even en is het duidelijker dat de foutmelding apart een zin is.

Het design system van GOV.UK geeft duidelijke (Engelstalige) informatie over de tekst van foutmeldingen [Be clear and concise](https://design-system.service.gov.uk/components/error-message/#be-clear-and-concise). In de video [Help Users Recognize, Diagnose, and Recover from Errors](https://www.nngroup.com/videos/usability-heuristic-recognize-errors/) geeft de Nielsen Norman Group tips voor goede hulp aan gebruikers voor het verhelpen van fouten.

## Voorbeelden

Doen

Leg uit waarom een datum wordt afgekeurd.

Geldig tot

Invoerfout: De geldigheidsdatum van uw paspoort moet in de toekomst liggen.

Code

```
<p><label for="passport-validity">Geldig tot</label></p>
<p id="description-passport-validity">
  Invoerfout: De geldigheidsdatum van uw paspoort moet in de toekomst liggen.
</p>
<p>
  <input
    id="passport-validity"
    type="text"
    name="passport-validity"
    aria-describedby="description-passport-validity"
  />
</p>
```

Kopieer code

Doen

Geef een voorbeeld van wat er verwacht wordt.

E-mail

Invoerfout: Vul een geldig e-mailadres in, bijvoorbeeld naam@voorbeeld.nl.

Code

```
<p><label for="email">E-mail</label></p>
<p id="description-email">
  Invoerfout: Vul een geldig e-mailadres in, bijvoorbeeld naam@voorbeeld.nl.
</p>
<p>
  <input
    id="email"
    type="email"
    name="email"
    aria-describedby="description-email"
  />
</p>
```

Kopieer code

Niet doen

Alleen beschrijven dat het veld verplicht is, zonder toelichting dat er informatie mist of aan welke voorwaarde niet is voldaan.

Geldig tot

Invoerfout: Dit veld is verplicht.

Code

```
<p><label for="passport-validity-2">Geldig tot</label></p>
<p id="description-passport-validity-2">Invoerfout: Dit veld is verplicht.</p>
<p>
  <input
    id="passport-validity-2"
    aria-invalid="false"
    type="text"
    name="passport-validity-2"
    aria-describedby="description-passport-validity-2"
  />
</p>
```

## Meer lezen over gerelateerde WCAG-succescriteria op NL Design System

Op de WCAG succescriteria pagina’s op deze website lees je meer over veelgemaakte fouten en hoe je kunt testen of jouw website aan de succescriteria voldoet.

- [Succescriterium 3.3.1 Foutidentificatie](/wcag/3.3.1/)
- [Succescriterium 3.3.3 Foutsuggestie](/wcag/3.3.3/)

## Over deze richtlijnen

Deze richtlijnen worden onderhouden door NL Design System en zijn op dit moment in **beta**.

We willen graag van de community horen of ze werkbaar en nuttig zijn. Heb je vragen, aanvullingen of opmerkingen?
[Open een issue op GitHub](https://github.com/nl-design-system/documentatie/issues) en deel je mening.
