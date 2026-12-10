Zet het label boven het formulierveld. Niet ernaast, niet eronder en niet in het formulierveld, maar op de regel boven het formulierveld. Doe dit consequent voor alle formuliervelden. Voor left-to-right talen is het label links uitgelijnd.

Deze plaatsing heeft meerdere voordelen:

- Het biedt voldoende ruimte voor labels van verschillende lengtes. Het kan zijn dat gebruikers vertaalsoftware gebruiken op de pagina, waardoor labels langer of korter kunnen zijn dan je verwacht.
- Dit werkt beter voor gebruikers die de tekst inzoomen.
- Door labels, formuliervelden en acties verticaal uit te lijnen, wordt een natuurlijke ‘scan-lijn’ gecreëerd. Hierdoor kunnen mensen hun aandacht gemakkelijk op deze lijn richten.

Waarom is dit belangrijk? Mensen lezen van boven naar beneden en verwachten dat de informatie in die volgorde staat.

Je brein verbindt automatisch wat er bij elkaar is geplaatst, dus zorg er ook voordat het label visueel dicht bij het formulierveld staat. Dan is duidelijk wat bij elkaar hoort. Lees hierover mee over bij [de richtlijnen over stijl: Ruimte](/richtlijnen/stijl/ruimte/).

Plaats labels buiten het formulierveld en niet daarbinnen. Op deze manier heeft het label altijd een vaste positie en kan het in een leesbare grootte worden getoond.

Gebruik geen zogenaamde “floating labels”. Deze zijn moeilijker te begrijpen. Zie: [Material Design Text Fields Are Badly Designed in Smashing Magazine](https://www.smashingmagazine.com/2021/02/material-design-text-fields/).

## Voorbeelden

Niet doen

Het label inconsequent plaatsen in een formulier (visueel en in code).

Wat is je lievelingskleur?

Rood
Blauw
Wit

Wat is je lievelingsdier?

Code

```
<p><label for="lievelingskleur">Wat is je lievelingskleur?</label></p>
<p>
  <select
    name="lievelingskleur"
    id="lievelingskleur"
  >
    <option>Rood</option>
    <option>Blauw</option>
    <option>Wit</option>
  </select>
</p>
<p>
  <input
    type="text"
    id="dier"
    name="lievelingsdier"
  />
</p>
<p><label for="dier">Wat is je lievelingsdier?</label></p>
```

## Meer lezen over gerelateerde WCAG-succescriteria op NL Design System

Op de WCAG succescriteria pagina’s op deze website lees je meer over veelgemaakte fouten en hoe je kunt testen of jouw website aan de succescriteria voldoet.

- [Succescriterium 1.3.1 Info en relaties](/wcag/1.3.1/)
- [Succescriterium 1.3.2 Betekenisvolle volgorde](/wcag/1.3.2/)
- [Succescriterium 3.3.2 Labels of instructies](/wcag/3.3.2/)

## Over deze richtlijnen

Deze richtlijnen worden onderhouden door NL Design System en zijn op dit moment in **beta**.

We willen graag van de community horen of ze werkbaar en nuttig zijn. Heb je vragen, aanvullingen of opmerkingen?
[Open een issue op GitHub](https://github.com/nl-design-system/documentatie/issues) en deel je mening.
