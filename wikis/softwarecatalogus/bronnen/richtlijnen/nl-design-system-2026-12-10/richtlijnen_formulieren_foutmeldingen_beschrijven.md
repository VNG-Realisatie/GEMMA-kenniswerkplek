Schrijf de foutmelding altijd uit in tekst. Dus niet alleen met een rood randje om het veld heen of met een icoontje van een uitroepteken, maar in duidelijke taal.

Je kunt zeker kleur en icoontjes gebruiken, maar niet als **enige** foutindicatie.

Doen

Naast een visuele indicatie ook een foutmelding in tekst tonen.

In dit voorbeeld staat er een rood randje om het invoerveld heen, plus de foutmelding in tekst.

Geldig tot

Invoerfout: Vul een geldige datum in (bijvoorbeeld 6 januari 2030).

Code

```
<p><label for="passport-validity-1">Geldig tot</label></p>
<p id="passport-validity-date-1">
  Invoerfout: Vul een geldige datum in (bijvoorbeeld 6 januari 2030).
</p>
<p>
  <input
    id="passport-validity-1"
    aria-invalid="true"
    type="text"
    name="passport-validity-1"
    aria-describedby="description-passport-validity-1"
  />
</p>
```

Kopieer code

Niet doen

Alleen een visuele indicatie geven dat er iets fout is gegaan.

In dit voorbeeld staat er alleen een rood randje om het invoerveld heen.

Geldig tot

Code

```
<p><label for="passport-validity-2">Geldig tot</label></p>
<p>
  <input
    id="passport-validity-2"
    aria-invalid="true"
    type="text"
    name="passport-validity-2"
  />
</p>
```

## Meer lezen over gerelateerde WCAG-succescriteria op NL Design System

Op de WCAG succescriteria pagina’s op deze website lees je meer over veelgemaakte fouten en hoe je kunt testen of jouw website aan de succescriteria voldoet.

- [Succescriterium 1.3.1 Info en relaties](/wcag/1.3.1/)
- [Succescriterium 1.4.1 Gebruik van kleur](/wcag/1.4.1/)
- [Succescriterium 3.3.1 Foutidentificatie](/wcag/3.3.1/)

## Over deze richtlijnen

Deze richtlijnen worden onderhouden door NL Design System en zijn op dit moment in **beta**.

We willen graag van de community horen of ze werkbaar en nuttig zijn. Heb je vragen, aanvullingen of opmerkingen?
[Open een issue op GitHub](https://github.com/nl-design-system/documentatie/issues) en deel je mening.
