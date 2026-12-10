Laat gebruikers duidelijk weten welke informatie ingevuld moeten worden om een formulier te verzenden. Hiervoor heb je twee opties.

- Door de **niet-verplichte** velden te markeren.
- Door de **verplichte** velden te markeren.

Op basis van gebruikersonderzoek zouden wij de eerste optie aanbevelen.

Plaats de uitleg over wel of niet verplichte velden altijd boven het formulier, zodat de gebruiker weet wat te verwachten bij het invullen.

Maak de markering ook onderdeel van de labeltekst.

Gebruikers van screenreaders krijgen deze informatie daarnaast ook voorgelezen door `aria-required` of `required` in de code op te nemen bij de verplichte velden.

## Optie 1: ‘niet-verplichte’ velden markeren

Uitgaande van het gegeven dat je in formulieren enkel het broodnodige uitvraagt zullen de meeste velden verplicht zijn. Hierdoor vormen de niet-verplichte velden een uitzondering. Geef dit aan door bij de niet-verplichte velden de tekst ‘(niet verplicht)’ in het label op te nemen.

Gebruikersonderzoek over de toepassing van ‘niet verplicht’ versus ‘verplicht’:

- [4 common mistakes UI/UX designers make when trying to help users spot required form fields (and what user research shows is better)](https://adamsilver.io/blog/how-to-highlight-required-and-optional-form-fields/) van Adam Silver.
- [Blog post: Marking Required vs. Optional form fields](https://www.lukew.com/ff/entry.asp?725) van Luke Wroblewski.
- [Chatbot answer: Required versus optional fields](https://ask.lukew.com/chat?id=f6862342-64d1-4de9-a28a-16f4fe614452) van Luke Wroblewski.

**Let op**: Het woord ‘optioneel’ kan te moeilijk zijn voor mensen die laaggeletterd zijn. Gebruik dus ‘niet verplicht’.

## Voorbeelden

Doen

Geef boven het formulier aan hoe niet-verplichte velden worden aangegeven.

Vul alles in. Als iets niet verplicht is, staat dat erbij.

Code

```
<p>Vul alles in. Als iets niet verplicht is, staat dat erbij.</p>
<form>
  <p><label for="kleur1">Wat is je lievelingskleur</label></p>
  <p>
    <input
      type="text"
      id="kleur1"
      name="lievelingskleur"
      aria-required="true"
      aria-invalid="false"
    />
  </p>
  <p><label for="dier1">Wat is je lievelingsdier (niet verplicht)</label></p>
  <p>
    <input
      type="text"
      id="dier1"
      name="lievelingsdier"
    />
  </p>
  <p><button>Verstuur</button></p>
</form>
```

Kopieer code

Niet doen

De gebruiker laten raden wat er al dan niet verplicht is.

Code

```
<form>
  <p><label for="kleur2">Wat is je lievelingskleur</label></p>
  <p>
    <input
      type="text"
      id="kleur2"
      name="lievelingskleur"
      aria-required="true"
      aria-invalid="false"
    />
  </p>
  <p><label for="dier2">Wat is je lievelingsdier</label></p>
  <p>
    <input
      type="text"
      id="dier2"
      name="lievelingsdier"
    />
  </p>
  <p><button>Verstuur</button></p>
</form>
```

## Optie 2: ‘verplichte’ velden markeren

Zijn de meeste velden in een formulier ‘niet verplicht’? Of is het technisch niet mogelijk om de niet-verplichte velden te markeren? Geef dit dan aan door bij de verplichte velden de tekst ‘(verplicht)’ in het label op te nemen.

Een populaire manier om verplichte velden aan te duiden is door in het label een asterisk ’\*’ op te nemen. Dit heeft niet de voorkeur omdat dit een extra denkstap voor de gebruikers vergt, zoals blijkt uit bovenstaand gebruikersonderzoek.

Gebruik je deze constructie toch omdat je CMS of plug-in alleen deze mogelijkheid biedt, leg dan boven het formulier uit wat de asterisk betekent. Een asterisk alleen bij het formulierveld is niet voldoende, niet iedereen bezit deze voorkennis.

Uit onderzoek van Elevenways blijkt dat de asterisk goed wordt voorgelezen door screenreaders: [Hoe screenreaders speciale tekens lezen: een update](https://elevenways.be/nl/artikels/hoe-screen-readers-speciale-tekens-lezen).
Dit is wel afhankelijk van hoe de asterisk geïmplementeerd is. De test baseert zich op platte tekst, en niet op afbeeldingen, iconen of tekst die door middel van CSS toegevoegd is.

## Voorbeelden

Doen

Geef boven het formulier aan hoe verplichte velden worden aangegeven.

Als iets verplicht is, staat dit erbij.

Code

```
<p>Als iets verplicht is, staat dit erbij.</p>
<form>
  <p><label for="kleur3">Wat is je lievelingskleur (verplicht)</label></p>
  <p>
    <input
      type="text"
      id="kleur3"
      name="lievelingskleur"
      aria-required="true"
      aria-invalid="false"
    />
  </p>
  <p><label for="dier3">Wat is je lievelingsdier</label></p>
  <p>
    <input
      type="text"
      id="dier3"
      name="lievelingsdier"
    />
  </p>
  <p><button>Verstuur</button></p>
</form>
```

Kopieer code

Doen

Geef boven het formulier aan hoe verplichte velden worden aangegeven en leg uit wat asterisk betekent.

Als iets verplicht is, staat er een \* bij.

Code

```
<p>Als iets verplicht is, staat er een * bij.</p>
<form>
  <label for="kleur4">Wat is je lievelingskleur *</label>
  <input
    type="text"
    id="kleur4"
    name="lievelingskleur"
    aria-required="true"
    aria-invalid="false"
  />
  <label for="dier4">Wat is je lievelingsdier</label>
  <input
    type="text"
    id="dier4"
    name="lievelingsdier"
  />
  <button>Verstuur</button>
</form>
```

Kopieer code

Niet doen

Bij alle velden aangeven of het al dan niet verplicht is.

Code

```
<form>
  <p><label for="kleur5">Wat is je lievelingskleur (verplicht)</label></p>
  <p>
    <input
      type="text"
      id="kleur5"
      name="lievelingskleur"
      aria-required="true"
      aria-invalid="false"
    />
  </p>
  <p><label for="dier5">Wat is je lievelingsdier (niet verplicht)</label></p>
  <p>
    <input
      type="text"
      id="dier5"
      name="lievelingsdier"
    />
  </p>
  <p><button>Verstuur</button></p>
</form>
```

## Screenreaderfeedback

Vertel een gebruiker van hulptechnologieën (zoals screenreaders) dat een veld verplicht is met het ARIA-attribuut `aria-required="true"`.

Je kunt ook het HTML-attribuut `required` gebruiken in plaats van `aria-required`, maar dit vereist ook het attribuut [novalidate](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/form#novalidate) in het `<form>` element.
Novalidate voorkomt dat de formuliervalidatie van de browser in werking treedt. Voor aria-required=“true” hoeft dit niet. Alhoewel het gebruik van required in plaats van aria-required niet fout is, geven we daarom de voorkeur aan aria-required.

## Voorbeelden

Doen

Gebruik aria-required om aan te geven of een veld verplicht is.

Code

```
<form>
  <p><label for="kleur8">Wat is je lievelingskleur (verplicht)</label></p>
  <p>
    <input
      type="text"
      id="kleur8"
      name="lievelingskleur"
      aria-required="true"
      aria-invalid="false"
    />
  </p>
  <p><button>Verstuur</button></p>
</form>
```

Kopieer code

Doen

Gebruik required om aan te geven of een veld verplicht is, in combinatie met novalidate.

Code

```
<form novalidate>
  <p><label for="kleur9">Wat is je lievelingskleur (verplicht)</label></p>
  <p>
    <input
      type="text"
      id="kleur9"
      name="lievelingskleur"
      required
      aria-invalid="false"
    />
  </p>
  <p><button>Verstuur</button></p>
</form>
```

Kopieer code

Niet doen

Geef helemaal niet aan of een veld verplicht is, en laat de gebruiker dit pas weten bij de foutmeldingen.

Code

```
<form>
  <p><label for="kleur10">Wat is je lievelingskleur</label></p>
  <p id="fout10">Invoerfout: Vul de naam van een kleur in.</p>
  <p>
    <input
      type="text"
      id="kleur10"
      aria-describedby="fout10"
      name="lievelingskleur"
    />
  </p>
  <p><button>Verstuur</button></p>
</form>
```

## Meer lezen over gerelateerde WCAG-succescriteria op NL Design System

Op de WCAG succescriteria pagina’s op deze website lees je meer over veelgemaakte fouten en hoe je kunt testen of jouw website aan de succescriteria voldoet.

- [Succescriterium 1.3.1 Info en relaties](/wcag/1.3.1/)
- [Succescriterium 3.3.2 Labels of instructies](/wcag/3.3.2/)
- [Succescriterium 4.1.2 Naam, rol, waarde](/wcag/4.1.2/)

## Over deze richtlijnen

Deze richtlijnen worden onderhouden door NL Design System en zijn op dit moment in **beta**.

We willen graag van de community horen of ze werkbaar en nuttig zijn. Heb je vragen, aanvullingen of opmerkingen?
[Open een issue op GitHub](https://github.com/nl-design-system/documentatie/issues) en deel je mening.
