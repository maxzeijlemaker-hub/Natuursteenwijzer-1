# Natuursteenwijzer – website

Statische website (HTML, CSS en JavaScript), klaar voor GitHub Pages. Er is geen build-stap nodig.

## Structuur

```
index.html               Home (hero-slider, voordelen, diensten, steensoorten, reviews, contactformulier)
over-ons.html            Wie zijn wij
natuursteensoorten.html  Overzicht en vergelijkingstabel van steensoorten
werkwijze.html           Werkwijze in 4 stappen + veelgestelde vragen
contact.html             Contactgegevens + formulier
css/style.css            Alle opmaak (kleuren en lettertypes staan bovenaan in :root)
js/main.js               Mobiel menu, slider, scroll-animaties, formulier
images/                  Tijdelijke steen-texturen (vervangen door echte foto's)
```

## Online zetten met GitHub Pages

1. Sleep alle bestanden en mappen naar de hoofdmap van je repository en klik op **Commit changes**.
2. Ga naar **Settings → Pages**.
3. Kies bij *Source* **Deploy from a branch**, branch **main**, map **/ (root)** en klik **Save**.
4. Na een minuut staat de site op `https://<gebruikersnaam>.github.io/<repository>/`.

## Nog in te vullen

- **Contactgegevens**: telefoonnummer, e-mail, adres en KvK staan nu als voorbeeld in elke pagina (zoek op `020 - 123 45 67`, `Voorbeeldstraat` en `KvK 00000000`).
- **Regio**: op de homepage staat `[regio]` in de intro-kop.
- **Over ons**: de tekst onder "Ons verhaal" is een opzet.
- **Foto's**: vervang de `.svg`-texturen in `images/` door eigen foto's (bijv. `images/marmer.jpg`) en pas de bestandsnaam aan in de HTML.
- **Reviews** en **partnerlogo's** zijn voorbeelden.
- **Social media**: vul de links bij de IG/FB/PI-knoppen in de footer in.

## Contactformulier laten werken

GitHub Pages kan zelf geen formulieren versturen. Gebruik bijvoorbeeld [Formspree](https://formspree.io) (gratis):

1. Maak een formulier aan op formspree.io en kopieer je formulier-ID.
2. Vervang in `index.html` en `contact.html` de tekst `JOUW-FORM-ID` door jouw ID.

Daarna komen aanvragen in je mailbox en ziet de bezoeker een bedankmelding.
