# Natuursteenwijzer – website

Statische website (HTML, CSS en JavaScript), klaar voor GitHub Pages. Er is geen build-stap nodig.

## Structuur

```
index.html               Home (hero-slider, voordelen, diensten, steensoorten, reviews, contactformulier)
over-ons.html            Wie zijn wij
natuursteensoorten.html  Overzicht en vergelijkingstabel van steensoorten
ons-werk.html            Ons werk: foto's en video's, werkwijze in 4 stappen, veelgestelde vragen
contact.html             Contactgegevens + formulier
css/style.css            Alle opmaak (kleuren en lettertypes staan bovenaan in :root)
js/main.js               Mobiel menu, slider, scroll-animaties, formulier
images/                  Tijdelijke steen-texturen (vervangen door echte foto's)
```

## Talen en bouwscript

- Nederlands staat in de hoofdmap, Engels in `en/`. Bezoekers wisselen met de ronde vlag-knop in de header.
- Alle pagina's worden gegenereerd met `python3 build/build.py`. De Nederlandse teksten staan in `build/build.py`, de Engelse vertalingen in `build/en_dict.py`.
- Pas teksten dus aan in het bouwscript, niet direct in de HTML, anders worden ze bij de volgende run overschreven.

## Huisstijl

- **Logo**: `images/logo.png` (zwart, voor lichte achtergronden) en `images/logo-wit.png` (voor de zwarte footer). Favicon: `images/favicon.png`.
- **Kleuren**: zwart `#000000`, wit `#ffffff`, accent-geel `#dddf63`.
- **Uitgelichte tekst**: zet een stuk tekst tussen `<span class="hl">…</span>`. Op wit krijgt het een gele markeerstreep, op zwart wordt de tekst geel.
- **Lettertypes**: Poppins Bold (700) voor koppen, Poppins Light (300) voor lopende tekst.

## Online zetten met GitHub Pages

1. Sleep alle bestanden en mappen naar de hoofdmap van je repository en klik op **Commit changes**.
2. Ga naar **Settings → Pages**.
3. Kies bij *Source* **Deploy from a branch**, branch **main**, map **/ (root)** en klik **Save**.
4. Na een minuut staat de site op `https://<gebruikersnaam>.github.io/<repository>/`.

## Nog in te vullen

- **WhatsApp-nummer**: de knop "App ons" gebruikt nog een voorbeeldnummer (`WA` bovenaan het bouwscript / `wa.me/31612345678` in index.html).
- **KvK-nummer** in de footer.
- **Regio**: op de homepage staat `[regio]` in de intro-kop.
- **Over ons**: de tekst onder "Ons verhaal" is een opzet.
- **Foto's**: vervang de `.svg`-texturen in `images/` door eigen foto's (bijv. `images/marmer.jpg`) en pas de bestandsnaam aan in de HTML.
- **Reviews** en **partnerlogo's** zijn voorbeelden.
- **Social media**: vul de links bij de IG/FB/PI-knoppen in de footer in.

## Foto's en video's toevoegen aan "Ons werk"

Zet foto's in `images/ons-werk/` en video's (mp4) in `video/`, en voeg ze toe aan de galerij in `ons-werk.html` (kopieer een bestaand `<figure class="gitem">`-blok).

## Contactformulier laten werken

GitHub Pages kan zelf geen formulieren versturen. Gebruik bijvoorbeeld [Formspree](https://formspree.io) (gratis):

1. Maak een formulier aan op formspree.io en kopieer je formulier-ID.
2. Vervang in `index.html` en `contact.html` de tekst `JOUW-FORM-ID` door jouw ID.

Daarna komen aanvragen in je mailbox en ziet de bezoeker een bedankmelding.
