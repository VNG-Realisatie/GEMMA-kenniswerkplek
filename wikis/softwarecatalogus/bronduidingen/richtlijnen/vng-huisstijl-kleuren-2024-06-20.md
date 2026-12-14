---
id: vng-huisstijl-kleuren-2024-06-20
type: bronduiding
document: VNG kleurenschema en kleurbibliotheken
versie: '2024-06-20'
status: referentie
pve:
- '88'
raakt_ook:
- '89'
functionaliteitgroep: Gebruikersvriendelijk
bijgewerkt: 2026-12-14
---

# VNG huisstijl: kleuren, 2024-06-20

Bron: [momentopname](../../bronnen/richtlijnen/vng-huisstijl-kleuren-2024-06-20/) · [manifest](../../bronnen/richtlijnen/vng-huisstijl-kleuren-2024-06-20/manifest.json) · [kleurenschema](../../bronnen/richtlijnen/vng-huisstijl-kleuren-2024-06-20/vng-kleurenschema.md)

## Kern

Het kleurenschema is het deel van de VNG-huisstijl dat deze wiki als referentie opneemt; de leverancier beschikt over de huisstijldocumenten van VNG zelf. Het schema bevat twee hoofdkleuren, twaalf accentkleuren met elk een donkere variant, en per kleur welke tekst erop leesbaar is. Het maakt "de huisstijl van VNG" ([UX, Vormgeving en componenten](../../specificaties/eisen/ux-vormgeving.md#huisstijl-en-weergave)) en het contrastcriterium van [89](../../specificaties/eisen/niet-functioneel.md#89-digitale-toegankelijkheid) toetsbaar.

## Inhoud

Vindplaats: `vng-kleurenschema.md` (omzetting van de PDF) en de kleurbibliotheken `vng-kleuren-rgb.ase` en `vng-kleuren-cmyk.ase`.

- **Hoofdkleuren**: VNG Donkerblauw (#143462) en VNG Cyaan (#00a1e5). *Aanvullend* op 88.
- **Accentkleuren en aanvullend palet**: twaalf accentkleuren (VNG Rood tot VNG Roze) en van elk een donkere variant (Donker VNG Rood tot Donker VNG Roze), met CMYK, RGB en HEX. *Aanvullend*.
- **Tekst op kleurvlakken**: alleen zwarte of witte tekst op een kleurvlak, en VNG Donkerblauwe tekst op wit. Per kleur staat of zwarte en witte tekst groot, normaal of niet leesbaar zijn; groot is vanaf 14 punt Figtree Bold of 18 punt Figtree Regular. Op VNG Cyaan alleen zwarte tekst; witte tekst in normale grootte alleen op VNG Donkerblauw, VNG Blauw, VNG Paars, VNG Paarsroze en het aanvullende palet. *Aanvullend* op 89.

## Inzichten

- De indeling in groot en normaal en de keuze per kleur volgen de contrastnorm van WCAG 2.2 (1.4.3: 4,5:1 voor normale tekst, 3:1 voor grote tekst; groot is 14 punt vet of 18 punt). Nagerekend klopt het schema: wit op VNG Cyaan is 2,9:1, zwart erop 7,2:1; VNG Donkerblauw op wit is 12,4:1 *(afgeleid)*.
- Daarmee is de contrastfout van de huisstijl uit [#100](../issues/100.md) te voorkomen: VNG Cyaan is geen kleur voor tekst of voor een knop met witte tekst *(afgeleid)*.
- Het schema noemt Figtree als lettertype van de huisstijl, alleen om de grootte van tekst te bepalen *(afgeleid)*.

## Conflicten

Geen.

## Ontbrekend en verbeteringen

Alleen kleuren. Logo, typografie, beeld en design tokens staan in de huisstijldocumenten waarover de leverancier beschikt; deze wiki neemt ze niet op. Het schema zegt niets over een donkere weergave.

## Verantwoording

Status *referentie*: vastgesteld kader van VNG, aangeleverd door de redacteur als referentie voor de huisstijl; de leverancier beschikt over de volledige huisstijldocumenten (besluit van de redacteur, 2026-12-14). Niet overgenomen: de Pantone- en CMYK-waarden, die voor drukwerk zijn.
