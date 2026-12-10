# Bouwscript Natuursteenwijzer: genereert alle Nederlandse pagina's (root) en Engelse pagina's (/en/).
# Gebruik: voer vanuit de hoofdmap van de repository uit:  python3 build/build.py
# Teksten aanpassen? Pas ze hier aan (NL) en in build/en_dict.py (EN), en draai het script opnieuw.
PHONE="020-7372536"; PHONE_LINK="+31207372536"; WA="31612345678"; MAIL="info@bathfloorandmore.nl"
ADRES1="Diemerparklaan 52-54"; ADRES2="1087 GM Amsterdam"
NAV=[("index.html","Home"),("over-ons.html","Wie zijn wij"),("natuursteensoorten.html","Natuursteensoorten"),("ons-werk.html","Ons werk"),("contact.html","Contact")]

def head(title,desc,active):
    def cls(h):
        c=[]
        if h==active: c.append("active")
        if h=="contact.html": c.append("nav-cta")
        return f' class="{" ".join(c)}"' if c else ""
    nav="".join(f'<a href="{h}"{cls(h)}>{t}</a>' for h,t in NAV)
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="theme-color" content="#f4f4f4" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#141414" media="(prefers-color-scheme: dark)">
  <script>(function(){{var t;try{{t=localStorage.getItem("nsw-theme")}}catch(e){{}}if(t!=="dark"&&t!=="light"){{t=window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"}}document.documentElement.setAttribute("data-theme",t)}})();</script>
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="icon" href="images/favicon.png" type="image/png">
  <link rel="apple-touch-icon" href="images/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/style.css">
<!--HREFLANG-->
</head>
<body>

<header class="header">
  <div class="container">
    <a href="index.html" class="logo"><img class="logo__light" src="images/logo.png" alt="Natuursteenwijzer" width="1600" height="190"><img class="logo__dark" src="images/logo-wit.png" alt="" aria-hidden="true" width="1600" height="190"></a>
    <nav class="nav" aria-label="Hoofdmenu">{nav}</nav>
    <button class="theme-toggle" type="button" aria-label="Donkere modus aan of uit" aria-pressed="false">
      <svg class="theme-toggle__moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 14.2A8.5 8.5 0 0 1 9.8 3.5a8.5 8.5 0 1 0 10.7 10.7Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>
      <svg class="theme-toggle__sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>
    </button>
<!--LANG-->
    <button class="menu-toggle" aria-label="Menu openen" aria-expanded="false">&#9776;</button>
  </div>
</header>
'''

FOOT=f'''
<section class="section section--alt">
  <div class="container guarantee">
    <div class="reveal"><strong>Sinds 1989</strong><p>Praktijkervaring met natuursteen, van vader op zoon doorgegeven</p></div>
    <div class="reveal"><strong>Gratis</strong><p>Bezoek aan huis, met een proefvlak op uw eigen vloer</p></div>
    <div class="reveal"><strong>8,9</strong><p>Gemiddelde klantbeoordeling uit 402 reviews op Kiyoh</p></div>
  </div>
</section>

<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a href="index.html" class="logo"><img src="images/logo-wit.png" alt="Natuursteenwijzer" width="1600" height="200"></a>
        <p>Specialist in het reinigen, herstellen, impregneren en beschermen van natuursteen. Sinds 1989, vanuit Amsterdam.</p>
        <div class="socials">
          <a href="#" aria-label="Instagram">IG</a>
          <a href="#" aria-label="Facebook">FB</a>
          <a href="#" aria-label="Pinterest">PI</a>
        </div>
      </div>
      <div>
        <h4>Navigatie</h4>
        <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)}</ul>
      </div>
      <div>
        <h4>Service</h4>
        <ul>
          <li><a href="ons-werk.html#faq">Veelgestelde vragen</a></li>
          <li><a href="index.html#diensten">Onze behandelingen</a></li>
          <li><a href="ons-werk.html#werkwijze">Werkwijze</a></li>
          <li><a href="#">Garantie &amp; klachten</a></li>
          <li><a href="#">Algemene voorwaarden</a></li>
          <li><a href="#">Privacyverklaring</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li>{ADRES1}</li>
          <li>{ADRES2}</li>
          <li><a href="tel:{PHONE_LINK}">{PHONE}</a></li>
          <li><a href="mailto:{MAIL}">{MAIL}</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span class="year">2026</span> Natuursteenwijzer. Alle rechten voorbehouden.</span>
      <span>KvK 00000000</span>
    </div>
  </div>
</footer>

<nav class="mobile-bar" aria-label="Snel contact">
  <a href="tel:{PHONE_LINK}" class="mobile-bar__item"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M6.6 3.5h-2a1.5 1.5 0 0 0-1.5 1.6c.3 4.3 2.1 8.3 5.1 11.2 2.9 3 6.9 4.8 11.2 5.1a1.5 1.5 0 0 0 1.6-1.5v-2a1.5 1.5 0 0 0-1.1-1.4l-3-.9a1.5 1.5 0 0 0-1.5.4l-1.2 1.2a12.2 12.2 0 0 1-5.4-5.4L10 9.6a1.5 1.5 0 0 0 .4-1.5l-.9-3a1.5 1.5 0 0 0-1.4-1.1Z"/></svg><span>Bellen</span></a>
  <a href="https://wa.me/{WA}" class="mobile-bar__item" target="_blank" rel="noopener"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16.04 3C8.86 3 3.05 8.8 3.05 15.98c0 2.29.6 4.53 1.74 6.5L3 29l6.68-1.75a12.95 12.95 0 0 0 6.36 1.63h.01c7.17 0 12.99-5.81 12.99-12.98A12.98 12.98 0 0 0 16.04 3Zm0 23.68h-.01c-1.94 0-3.84-.52-5.5-1.5l-.39-.23-3.97 1.04 1.06-3.87-.26-.4a10.75 10.75 0 0 1-1.65-5.74c0-5.96 4.85-10.8 10.82-10.8a10.8 10.8 0 0 1 10.8 10.81c0 5.96-4.85 10.79-10.9 10.79Z"/></svg><span>WhatsApp</span></a>
  <a href="contact.html#contact-form" class="mobile-bar__item mobile-bar__item--cta"><span>Gratis offerte</span></a>
</nav>
<script src="js/main.js"></script>
</body>
</html>
'''

CTA='''
<section class="section section--dark cta-band">
  <div class="container reveal">
    <span class="eyebrow">Gratis bezoek aan huis</span>
    <h2>Zie het resultaat <span class="hl">vóór u beslist</span></h2>
    <p>We komen langs, bekijken uw natuursteen en zetten een proefvlak op het slechtste stukje. Zo ziet u meteen wat er mogelijk is.</p>
    <a href="contact.html" class="btn btn--light">Vraag uw gratis offerte aan</a>
  </div>
</section>
'''

STONES=[
 ("marmer","Marmer","De klassieker in gangen, hallen en badkamers. Zacht en kalkhoudend, dus gevoelig voor vlekken en dof worden, maar goed te herstellen.",["Vloer","Wand","Vensterbank"]),
 ("travertin","Travertin","Warme kalksteen met een open, poreuze structuur. Na reinigen en impregneren is hij weer strak en beter bestand tegen vuil.",["Vloer","Terras","Wand"]),
 ("leisteen","Leisteen","Donker en gelaagd. Wordt na verloop van tijd grauw en vlekkerig; met de juiste behandeling komt de diepe kleur terug.",["Vloer","Terras","Wand"]),
 ("kwartsiet","Kwartsiet","Hard en sterk, met de uitstraling van marmer. Vraagt om een andere aanpak en de juiste middelen.",["Keukenblad","Vloer","Badkamer"]),
 ("zandkalksteen","Zandkalksteen","Lichte, zachte steen die snel vuil opneemt. Grondig reinigen en goed beschermen maakt het verschil.",["Vloer","Openhaard","Gevel"]),
 ("dolomiet","Dolomiet","Verwant aan marmer, iets harder. Vaak gebruikt voor vloeren en vensterbanken in oudere panden.",["Vloer","Vensterbank","Wand"]),
 ("basalt","Basalt","Donkere vulkanische steen, hard en dicht. Blijft mooi met regelmatige reiniging en bescherming.",["Vloer","Terras","Buiten"]),
]
def stone_cards(n=None):
    return "".join(f'''
      <article class="card reveal">
        <div class="card-img" style="background-image:url('images/{s}.svg')" role="img" aria-label="{t}"></div>
        <div class="card-body">
          <h3>{t}</h3>
          <p>{d}</p>
          <div class="card-meta">{"".join(f'<span class="tag">{x}</span>' for x in tags)}</div>
        </div>
      </article>''' for s,t,d,tags in STONES[:n])

KIYOH_URL="https://www.kiyoh.com/reviews/1047103/natuursteenwijzer-webshop"
REVIEWS=[
 ("Ton","Rosmalen","5 nov 2020",9,"Goed telefonisch advies","goed telefonisch advies, snelle verzending!"),
 ("J.","Vinkeveen","10 nov 2021",9,"Snelle levering","Snelle levering van de schoonmaak spullen. Mijn aanrechtblad is weer helemaal vlek- en kringloos."),
 ("Bert Heijnens","Voerendaal","10 aug 2021",10,"Prima","Mijn bestelling lithofin protector voor composiet was van uitstekende kwaliteit, dik tevreden."),
 ("Leen","Goeree-Overflakkee","14 dec 2020",10,"Uitstekend","Prima assortiment, snelle verzending, goede communicatie."),
 ("Marjolein","Leusden","15 aug 2020",10,"Prima!","Beschrijving van het product en toezegging aflevermoment kloppen helemaal."),
 ("Ineke","Almere","16 dec 2020",8,"Prima ervaring","Voor het eerst iets besteld, maar alles verliep perfect"),
 ("Ria","Alkmaar","11 jan 2021",10,"Uitstekend bevallen","Hele snelle levering, prima product"),
 ("Danielle","Assen","1 jun 2021",10,"Bestel er altijd","Ik bestel altijd mijn spullen bij dit bedrijf."),
]
def review_cards():
    out=""
    for n,pl,d,sc,t,txt in REVIEWS:
        out+=f'''
        <article class="kcard">
          <div class="kcard__top"><span class="kcard__score" aria-label="Cijfer {sc} van 10">{sc}</span><span class="kcard__stars">✓ Beveelt aan</span></div>
          <h3>{t}</h3>
          <p>“{txt}”</p>
          <footer><strong>{n}</strong>, {pl}<span>{d}</span></footer>
        </article>'''
    return out


# Voor & na-vergelijkingen: (voor-foto, na-foto, project, behandeling)
VOORNA=[
 ("images/voor-na/hal-voor.jpg","images/voor-na/hal-na.jpg","Marmeren hal, kantoorpand","Reinigen, polijsten en beschermen"),
 ("images/ons-werk/vloer-werk-in-uitvoering.jpg","images/ons-werk/vloer-gepolijst.jpg","Lichte natuurstenen vloer","Slijpen en polijsten"),
]
def ba_sliders():
    out=""
    for voor,na,proj,beh in VOORNA:
        out+=f'''
      <figure class="voorna__item reveal">
        <div class="ba" style="--pos:50%">
          <img src="{na}" alt="Na: {proj.lower()}" class="ba__img" loading="lazy">
          <div class="ba__before"><img src="{voor}" alt="Voor: {proj.lower()}" class="ba__img" loading="lazy"></div>
          <span class="ba__label ba__label--voor">Voor</span>
          <span class="ba__label ba__label--na">Na</span>
          <div class="ba__line" aria-hidden="true"><span class="ba__handle"><svg viewBox="0 0 24 24"><path d="M8 7 4 11l4 4M4 11h16M16 9l4 4-4 4M20 13H4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span></div>
          <input type="range" min="0" max="100" value="50" class="ba__range" aria-label="Schuif tussen voor en na: {proj}">
        </div>
        <figcaption><strong>{proj}</strong><span>{beh}</span></figcaption>
      </figure>'''
    return out

# ---------------- HOME ----------------
index = head("Natuursteenwijzer | Natuursteen reinigen, herstellen en beschermen","Natuursteenwijzer reinigt, impregneert, herstelt en beschermt natuursteen: marmer, travertin, leisteen en meer. Sinds 1989. Gratis bezoek aan huis met proefvlak.","index.html") + f'''
<main>
<section class="hero-video">
  <video class="hero-video__media" autoplay muted loop playsinline preload="auto" poster="images/hero-poster.jpg" aria-hidden="true">
    <source src="video/hero-mobiel.mp4" type="video/mp4" media="(max-width: 768px)">
    <source src="video/hero.mp4" type="video/mp4">
  </video>
  <div class="hero-video__overlay"></div>
  <div class="hero-video__content">
    <h1 class="hero-video__title"><span class="l1">Natuursteen</span><span class="l2">wijzer</span></h1>
    <p>Wij reinigen, herstellen en beschermen uw natuursteen, zodat het er weer uitziet als nieuw. Met vakkennis sinds 1989.</p>
    <div class="hero-video__buttons">
      <a href="contact.html" class="btn-white">Vraag uw gratis offerte aan</a>
      <div class="hero-contact">
        <a href="https://wa.me/{WA}" class="btn-white btn-white--wa" target="_blank" rel="noopener" aria-label="App ons via WhatsApp">
          <svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16.04 3C8.86 3 3.05 8.8 3.05 15.98c0 2.29.6 4.53 1.74 6.5L3 29l6.68-1.75a12.95 12.95 0 0 0 6.36 1.63h.01c7.17 0 12.99-5.81 12.99-12.98A12.98 12.98 0 0 0 16.04 3Zm0 23.68h-.01c-1.94 0-3.84-.52-5.5-1.5l-.39-.23-3.97 1.04 1.06-3.87-.26-.4a10.75 10.75 0 0 1-1.65-5.74c0-5.96 4.85-10.8 10.82-10.8a10.8 10.8 0 0 1 10.8 10.81c0 5.96-4.85 10.79-10.9 10.79Zm5.93-8.09c-.33-.16-1.93-.95-2.23-1.06-.3-.11-.52-.16-.73.16-.22.33-.84 1.06-1.03 1.27-.19.22-.38.24-.7.08-.33-.16-1.38-.51-2.62-1.62-.97-.86-1.62-1.93-1.81-2.25-.19-.33-.02-.5.14-.66.15-.15.33-.38.49-.57.16-.19.22-.33.33-.54.11-.22.05-.41-.03-.57-.08-.16-.73-1.76-1-2.41-.26-.63-.53-.55-.73-.56h-.62c-.22 0-.57.08-.87.41-.3.33-1.14 1.11-1.14 2.71s1.17 3.15 1.33 3.36c.16.22 2.3 3.51 5.57 4.92.78.34 1.39.54 1.86.69.78.25 1.5.21 2.06.13.63-.09 1.93-.79 2.2-1.55.27-.76.27-1.42.19-1.55-.08-.14-.3-.22-.62-.38Z"/></svg>
          <span>App ons</span>
        </a>
        <a href="tel:{PHONE_LINK}" class="btn-white btn-icon" aria-label="Bel ons">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" d="M6.6 3.5h-2a1.5 1.5 0 0 0-1.5 1.6c.3 4.3 2.1 8.3 5.1 11.2 2.9 3 6.9 4.8 11.2 5.1a1.5 1.5 0 0 0 1.6-1.5v-2a1.5 1.5 0 0 0-1.1-1.4l-3-.9a1.5 1.5 0 0 0-1.5.4l-1.2 1.2a12.2 12.2 0 0 1-5.4-5.4L10 9.6a1.5 1.5 0 0 0 .4-1.5l-.9-3a1.5 1.5 0 0 0-1.4-1.1Z"/></svg>
        </a>
        <a href="mailto:{MAIL}" class="btn-white btn-icon" aria-label="Mail ons">
          <svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="m3.5 6 8.5 7 8.5-7" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>
        </a>
      </div>
    </div>
  </div>
</section>

<section class="kiyoh" aria-label="Klantbeoordelingen">
  <div class="kiyoh__inner">
    <a class="kiyoh__score" href="{KIYOH_URL}" target="_blank" rel="noopener">
      <span class="kiyoh__label">Klanten beoordelen ons met</span>
      <span class="kiyoh__num"><span class="hl">8,9</span></span>
      <span class="kiyoh__stars">gemiddeld, van de 10</span>
      <span class="kiyoh__meta"><strong>402 reviews</strong> op Kiyoh<br>98% beveelt ons aan</span>
    </a>
    <div class="kiyoh__slider">
      <div class="kiyoh__track">{review_cards()}
      </div>
      <div class="kiyoh__nav">
        <button class="kiyoh__btn" data-dir="-1" aria-label="Vorige reviews">&larr;</button>
        <button class="kiyoh__btn" data-dir="1" aria-label="Volgende reviews">&rarr;</button>
        <a href="{KIYOH_URL}" target="_blank" rel="noopener" class="link-arrow">Lees alle reviews op Kiyoh</a>
      </div>
    </div>
  </div>
</section>

<section class="section section--alt voorna" aria-label="Voor en na">
  <div class="container">
    <div class="center reveal">
      <span class="eyebrow">Voor &amp; na</span>
      <h2>Het verschil zie je <span class="hl">direct</span></h2>
      <p class="lead">Natuursteen dat dof, vlekkerig of verweerd is, krijgt bij ons zijn uitstraling terug. Sleep de schuif om het resultaat te zien.</p>
    </div>
    <div class="voorna__grid">{ba_sliders()}
    </div>
    <div class="section-footer"><a href="contact.html" class="btn btn--primary">Vraag uw gratis offerte aan</a></div>
  </div>
</section>

<section class="section">
  <div class="container split">
    <div class="img reveal" style="background-image:url('images/marmer.svg')" role="img" aria-label="Marmer"></div>
    <div class="reveal">
      <span class="eyebrow">Welkom bij Natuursteenwijzer</span>
      <h2>Dé natuursteenspecialist van <span class="hl">Amsterdam</span> en omstreken.</h2>
      <p>Achter veel voordeuren in Amsterdam ligt een gang vol marmer. Prachtig materiaal, maar na jaren gebruik wordt het dof, vlekkerig of beschadigd. Daar zijn wij voor.</p>
      <p>Sinds 1989 behandelen wij natuursteen in de breedste zin van het woord: vloeren, wanden, openhaarden, vensterbanken, keukenbladen, balustrades en terrassen. We kennen elke steensoort en weten vooraf hoe het resultaat zal uitpakken. Waar een ander vastloopt, maken wij het verschil.</p>
      <a href="over-ons.html" class="btn btn--ghost">Lees ons verhaal</a>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="container">
    <div class="center reveal">
      <span class="eyebrow">Waarom u ons kiest</span>
      <h2>Natuursteen, <span class="hl">zorgeloos</span> geregeld</h2>
    </div>
    <div class="features">
      <div class="feature reveal"><span class="feature-num">01</span><h3>Gratis bezoek met proefvlak</h3><p>We behandelen een klein stukje van uw vloer, zodat u het resultaat ziet vóór u beslist.</p></div>
      <div class="feature reveal"><span class="feature-num">02</span><h3>Eerlijke offerte</h3><p>Alle behandelingen met prijs. En we zeggen het ook als iets níet kan of een vlek niet weggaat.</p></div>
      <div class="feature reveal"><span class="feature-num">03</span><h3>Ervaring sinds 1989</h3><p>Wij kennen elke steensoort en afwerking: gezoet, gepolijst, gevlamd, gebouchardeerd en getrommeld.</p></div>
      <div class="feature reveal"><span class="feature-num">04</span><h3>De beste middelen</h3><p>We hebben de producten op de markt getest en werken alleen met wat écht werkt.</p></div>
      <div class="feature reveal"><span class="feature-num">05</span><h3>Vertrouwd door professionals</h3><p>We werken ook in opdracht van monumentenzorg, overheidsinstellingen en natuursteenbedrijven.</p></div>
    </div>
  </div>
</section>

<section class="section" id="diensten">
  <div class="container">
    <div class="center reveal">
      <span class="eyebrow">Onze behandelingen</span>
      <h2>Uw natuursteen weer <span class="hl">als nieuw</span></h2>
      <p class="lead">Voor vloeren, wanden, openhaarden, vensterbanken, Amsterdamse profielen, balustrades, keukenbladen en terrassen.</p>
    </div>
    <div class="cards">
      <article class="card reveal">
        <div class="card-img" style="background-image:url('images/ons-werk/vloer-werk-in-uitvoering.jpg')"></div>
        <div class="card-body"><h3>Reinigen</h3><p>Diep reinigen van vuil, vet, kalkaanslag en oude coatings. Vaak is dit al genoeg om uw natuursteen weer te laten stralen.</p></div>
      </article>
      <article class="card reveal">
        <div class="card-img" style="background-image:url('images/ons-werk/marmeren-tafelblad.jpg')"></div>
        <div class="card-body"><h3>Herstellen</h3><p>Scheuren en gaten repareren, beschadigingen wegwerken en de oorspronkelijke uitstraling terugbrengen.</p></div>
      </article>
      <article class="card reveal">
        <div class="card-img" style="background-image:url('images/ons-werk/donkere-vloer-hoogglans.jpg')"></div>
        <div class="card-body"><h3>Impregneren, coaten &amp; beschermen</h3><p>Een beschermende laag tegen vlekken en vocht, zodat uw natuursteen langer mooi blijft. Met persoonlijk onderhoudsadvies.</p></div>
      </article>
    </div>
    <div class="section-footer"><a href="ons-werk.html" class="link-arrow">Bekijk ons werk</a></div>
  </div>
</section>

<section class="section section--alt">
  <div class="container">
    <div class="center reveal">
      <span class="eyebrow">Steensoorten</span>
      <h2>Welke natuursteen <span class="hl">behandelen wij?</span></h2>
    </div>
    <div class="cards">{stone_cards(3)}
    </div>
    <div class="section-footer"><a href="natuursteensoorten.html" class="link-arrow">Bekijk alle steensoorten en afwerkingen</a></div>
  </div>
</section>


<section class="section" id="contact">
  <div class="container contact-grid">
    <div class="contact-info reveal">
      <span class="eyebrow">Contact</span>
      <h2>Uw natuursteen laten behandelen?</h2>
      <p>Vul het formulier in of bel ons. We maken een afspraak om bij u langs te komen en het werk te bekijken.</p>
      <dl>
        <dt>Adres</dt><dd>{ADRES1}, {ADRES2}</dd>
        <dt>Telefoon</dt><dd><a href="tel:{PHONE_LINK}">{PHONE}</a></dd>
        <dt>E-mail</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd>
        <dt>Werkgebied</dt><dd>Amsterdam en omstreken, verder op aanvraag</dd>
      </dl>
    </div>
    <div class="reveal">
      <a href="contact.html" class="btn btn--primary">Naar het contactformulier</a>
    </div>
  </div>
</section>

<section class="section section--alt" style="padding:3rem 0">
  <div class="container partners">
    <span>Particulieren</span><span>Monumentenzorg</span><span>Overheidsinstellingen</span><span>Natuursteenbedrijven</span><span>Bouwbedrijven</span>
  </div>
</section>
</main>
''' + FOOT

# The home contact block should contain the full form like the reference site
FORM=f'''
      <form id="contact-form" class="form" action="https://formspree.io/f/JOUW-FORM-ID" method="POST">
        <div><label for="voornaam">Voornaam *</label><input id="voornaam" name="voornaam" required></div>
        <div><label for="achternaam">Achternaam *</label><input id="achternaam" name="achternaam" required></div>
        <div><label for="email">E-mail *</label><input id="email" name="email" type="email" required></div>
        <div><label for="telefoon">Telefoon</label><input id="telefoon" name="telefoon" type="tel"></div>
        <div class="full"><label for="adres">Adres</label><input id="adres" name="adres"></div>
        <div class="full"><label for="onderwerp">Welke behandeling zoekt u?</label>
          <select id="onderwerp" name="onderwerp">
            <option>Reinigen</option><option>Herstellen (scheuren, gaten)</option><option>Impregneren / beschermen</option><option>Coaten</option><option>Jaarlijks onderhoud</option><option>Anders / weet ik nog niet</option>
          </select></div>
        <div class="full"><label for="bericht">Bericht *</label><textarea id="bericht" name="bericht" required></textarea></div>
        <div class="full"><button type="submit" class="btn btn--primary">Verstuur aanvraag</button></div>
        <p class="full form-note">Wij gebruiken uw gegevens alleen om contact met u op te nemen.</p>
        <div class="full form-success">Bedankt voor uw bericht! We nemen zo snel mogelijk contact met u op.</div>
      </form>'''
index = index.replace('''      <a href="contact.html" class="btn btn--primary">Naar het contactformulier</a>''', FORM)

# ---------------- OVER ONS ----------------
over = head("Wie zijn wij | Natuursteenwijzer","Natuursteenwijzer: sinds 1989 specialist in het reinigen, herstellen en beschermen van natuursteen. Vakkennis van vader op zoon.","over-ons.html") + f'''
<main>
<section class="page-head">
  <div class="container">
    <span class="eyebrow">Wie zijn wij</span>
    <h1>Passie voor <span class="hl">steen</span></h1>
    <p>Sinds 1989 behandelen wij natuursteen. Vakkennis die van vader op zoon is doorgegeven.</p>
  </div>
</section>

<section class="section">
  <div class="container split">
    <div class="img reveal" style="background-image:url('images/travertin.svg')"></div>
    <div class="reveal">
      <span class="eyebrow">Ons verhaal</span>
      <h2>Meer dan 35 jaar <span class="hl">vakmanschap</span></h2>
      <p>Natuursteenwijzer begon in 1989 en groeide uit tot een vakbedrijf dat door heel Nederland actief was, op het hoogtepunt met twee bussen en zo'n twaalf vakmensen. Die ervaring zit nog steeds in alles wat we doen.</p>
      <p>We werken vooral voor particulieren, aan huis. Daarnaast komen we bij bedrijfsontvangstruimtes, banken, notaris- en advocatenkantoren en aula's van begraafplaatsen. En we werken in opdracht van monumentenzorg, overheidsinstellingen en erkende natuursteenbedrijven.</p>
      <p>We hebben alle producten die op de markt zijn getest en de beste eruit gekozen. We kennen elke natuursteensoort en elke afwerking, en kunnen vooraf inschatten hoe het resultaat zal uitpakken.</p>
      <a href="contact.html" class="btn btn--primary">Maak kennis</a>
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="container">
    <div class="center reveal">
      <span class="eyebrow">Onze waarden</span>
      <h2>Waar wij voor staan</h2>
    </div>
    <div class="steps">
      <div class="step reveal"><h3>Eerlijk</h3><p>In onze offerte staat ook wat níet kan, en welke vlekken niet weggaan.</p></div>
      <div class="step reveal"><h3>Vakkundig</h3><p>Sinds 1989 ervaring met elke steensoort en afwerking.</p></div>
      <div class="step reveal"><h3>Zorgvuldig</h3><p>We werken in uw huis alsof het ons eigen huis is, kamer voor kamer.</p></div>
      <div class="step reveal"><h3>Blijvend</h3><p>Onderhoudsadvies en jaarlijks onderhoud, zodat het resultaat mooi blijft.</p></div>
    </div>
  </div>
</section>
</main>
''' + CTA + FOOT

# ---------------- STEENSOORTEN ----------------
soorten = head("Natuursteensoorten | Natuursteenwijzer","Natuursteenwijzer behandelt marmer, travertin, leisteen, kwartsiet, zandkalksteen, dolomiet en basalt, in elke afwerking: gezoet, gepolijst, gevlamd, gebouchardeerd en getrommeld.","natuursteensoorten.html") + f'''
<main>
<section class="page-head">
  <div class="container">
    <span class="eyebrow">Natuursteensoorten</span>
    <h1>Elke steen vraagt om <span class="hl">een eigen aanpak</span></h1>
    <p>Wij kennen elke natuursteensoort en weten welke behandeling het beste resultaat geeft. Dit zijn de stenen die we het vaakst behandelen.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cards" style="margin-top:0">{stone_cards()}
    </div>
  </div>
</section>

<section class="section section--alt">
  <div class="container">
    <div class="center reveal">
      <span class="eyebrow">Afwerkingen &amp; oppervlakken</span>
      <h2>Wij kennen <span class="hl">elke afwerking</span></h2>
      <p class="lead">Elke afwerking vraagt om een eigen behandeling. Wij werken met alle afwerkingsvormen die in de loop der jaren zijn ontstaan.</p>
    </div>
    <div class="table-wrap reveal">
      <table>
        <thead><tr><th>Afwerking</th><th>Kenmerk</th></tr></thead>
        <tbody>
          <tr><td>Gezoet</td><td>Glad en mat of zijdeglans, zonder spiegeling</td></tr>
          <tr><td>Gepolijst</td><td>Hoogglans, de steen weerspiegelt het licht</td></tr>
          <tr><td>Gevlamd</td><td>Ruw en stroef oppervlak, vaak buiten</td></tr>
          <tr><td>Gebouchardeerd</td><td>Licht ruw, met een fijn gehamerde structuur</td></tr>
          <tr><td>Getrommeld</td><td>Afgeronde randen en een verweerde, rustieke uitstraling</td></tr>
        </tbody>
      </table>
    </div>
    <div class="surfaces reveal">
      <h3>Oppervlakken die wij behandelen</h3>
      <div class="card-meta"><span class="tag">Vloeren</span><span class="tag">Wanden en lambrisering</span><span class="tag">Openhaarden</span><span class="tag">Vensterbanken</span><span class="tag">Amsterdamse profielen</span><span class="tag">Balustrades</span><span class="tag">Keukenbladen</span><span class="tag">Buitenterrassen</span></div>
    </div>
  </div>
</section>
</main>
''' + CTA + FOOT

# ---------------- ONS WERK ----------------
# Voeg hier foto's en video's toe: ("foto", bestand, bijschrift) of ("video", bestand, posterbeeld, bijschrift)
GALLERY=[
 # (soort, bestand, bijschrift, formaat, poster, korte preview-video)   formaat: "big" (2x2), "tall" (1x2) of ""
 ("video","video/hero.mp4","Natuursteen in een woonkeuken","big","images/hero-poster.jpg","video/hero-mobiel.mp4"),
 ("video","video/vloer-slijpen.mp4","Slijpen en polijsten van een natuurstenen vloer","tall","images/ons-werk/vloer-slijpen-poster.jpg","video/vloer-slijpen-preview.mp4"),
 ("foto","images/ons-werk/vloer-werk-in-uitvoering.jpg","Werk in uitvoering: de vloer wordt opnieuw geslepen","tall"),
 ("foto","images/ons-werk/vloer-gepolijst.jpg","Natuurstenen vloer na slijpen en polijsten",""),
 ("foto","images/ons-werk/donkere-vloer-hoogglans.jpg","Donkere natuurstenen vloer in hoogglans",""),
 ("foto","images/ons-werk/marmeren-tafelblad.jpg","Marmeren tafelblad, opnieuw gepolijst",""),
 ("foto","images/ons-werk/entree-spiegelglans.jpg","Spiegelende natuursteenvloer in een entree",""),
 ("foto","images/voor-na/hal-na.jpg","Marmeren hal na reinigen en polijsten","big"),
 ("foto","images/voor-na/hal-voor.jpg","Dezelfde hal vóór de behandeling","tall"),
]
def gallery():
    out=""
    for g in GALLERY:
        kind,src,cap,size=g[:4]
        cls=f" gitem--{size}" if size else ""
        if kind=="video":
            poster,preview=g[4],g[5]
            out+=f'''
      <figure class="gitem gitem--video{cls} reveal">
        <button class="gitem__open" data-type="video" data-src="{src}" aria-label="Bekijk video: {cap}">
          <video src="{preview}" poster="{poster}" muted loop playsinline autoplay preload="metadata" aria-hidden="true"></video>
          <span class="gitem__play" aria-hidden="true">▶</span>
        </button>
        <figcaption>{cap}</figcaption>
      </figure>'''
        else:
            out+=f'''
      <figure class="gitem{cls} reveal">
        <button class="gitem__open" data-type="foto" data-src="{src}" aria-label="Vergroot foto: {cap}">
          <img src="{src}" alt="{cap}" loading="lazy">
        </button>
        <figcaption>{cap}</figcaption>
      </figure>'''
    return out

werk = head("Ons werk | Natuursteenwijzer","Bekijk foto\'s en video\'s van ons werk en lees hoe Natuursteenwijzer te werk gaat: van gratis bezoek met proefvlak tot behandeling en onderhoud.","ons-werk.html") + f'''
<main>
<section class="page-head">
  <div class="container">
    <span class="eyebrow">Ons werk</span>
    <h1>Zo gaan wij <span class="hl">te werk</span></h1>
    <p>Foto's en video's uit de praktijk: van de eerste behandeling tot het eindresultaat.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="gallery">{gallery()}
    </div>
  </div>
</section>

<dialog class="lightbox" aria-label="Vergrote weergave">
  <button class="lightbox__close" aria-label="Sluiten">&times;</button>
  <div class="lightbox__body"></div>
</dialog>

<section class="section section--alt" id="werkwijze">
  <div class="container">
    <div class="center reveal">
      <span class="eyebrow">Werkwijze</span>
      <h2>Van eerste contact tot <span class="hl">oplevering</span></h2>
    </div>
    <div class="steps">
      <div class="step reveal"><h3>Bezoek aan huis</h3><p>Na uw aanvraag komen we langs om het werk te bekijken. Op het slechtste stukje zetten we een proefvlak van zo'n 30 bij 30 cm, zodat u het resultaat direct ziet.</p></div>
      <div class="step reveal"><h3>Eerlijke offerte</h3><p>U ontvangt een offerte met alle behandelingen en prijzen. Daarin staat ook wat níet kan, of welke vlekken niet te verwijderen zijn.</p></div>
      <div class="step reveal"><h3>Behandeling</h3><p>Op een afgesproken dag voeren we het werk uit. Uw spullen zetten we aan één kant; de volgende dag doen we de andere kant.</p></div>
      <div class="step reveal"><h3>Oplevering &amp; onderhoud</h3><p>U krijgt persoonlijk onderhoudsadvies en de juiste middelen. Desgewenst plannen we jaarlijks onderhoud in.</p></div>
    </div>
  </div>
</section>

<section class="section" id="faq">
  <div class="container">
    <div class="center reveal">
      <span class="eyebrow">Veelgestelde vragen</span>
      <h2>Goed om te weten</h2>
    </div>
    <div class="faq">
      <details><summary>Kan ik het resultaat zien voordat ik beslis?</summary><p>Ja. Tijdens ons bezoek behandelen we een proefvlak van ongeveer 30 bij 30 cm, het liefst op het slechtste stukje van uw vloer. Zo ziet u meteen wat er mogelijk is.</p></details>
      <details><summary>Wat kost een behandeling?</summary><p>Voor kleinere oppervlakken, tot ongeveer 25 m², rekenen we een dagtarief. Grotere oppervlakken bieden we aan per m². Handwerk, bijvoorbeeld aan trappen of randen, schatten we in tegen een uurtarief. Na ons bezoek ontvangt u een duidelijke offerte.</p></details>
      <details><summary>Moet mijn huis leeg zijn?</summary><p>Nee. We zetten uw spullen aan één kant van de ruimte en behandelen de andere kant. De volgende dag wisselen we om. Is de woning leeg, dan gaat het natuurlijk sneller.</p></details>
      <details><summary>Hoe vaak heeft natuursteen onderhoud nodig?</summary><p>Meestal één keer per jaar. Dat hangt af van hoe intensief de vloer gebruikt wordt, bijvoorbeeld door kinderen of huisdieren, en van waar u woont: aan de kust komt meer zand binnen dan op de negende verdieping.</p></details>
      <details><summary>Werken jullie ook voor bedrijven?</summary><p>Ja. Naast particulieren werken we voor bedrijfsontvangstruimtes, banken, notaris- en advocatenkantoren, aula's van begraafplaatsen, monumentenzorg, overheidsinstellingen, bouwbedrijven en natuursteenbedrijven.</p></details>
      <details><summary>Rekenen jullie voorrijkosten?</summary><p>Ja. We vertrekken vanuit Amsterdam; hoe verder weg, hoe hoger de voorrijkosten. U ziet dit vooraf in de offerte.</p></details>
    </div>
  </div>
</section>
</main>
''' + CTA + FOOT

# ---------------- CONTACT ----------------
contact = head("Contact | Natuursteenwijzer","Neem contact op met Natuursteenwijzer voor een gratis bezoek aan huis met proefvlak.","contact.html") + f'''
<main>
<section class="contact-hero">
  <div class="contact-hero__shape" aria-hidden="true"></div>
  <div class="container contact-hero__grid">
    <div class="contact-hero__text">
      <h1>Wat kunnen we <span class="hl">voor u doen?</span></h1>
      <p>Heeft u een vraag over uw natuursteen, wilt u een offerte of gewoon even advies? Neem contact met ons op. We denken graag met u mee en komen vrijblijvend bij u langs.</p>
      <div class="contact-hero__buttons">
        <a href="mailto:{MAIL}" class="btn-outline">Mail ons: {MAIL}</a>
        <a href="tel:{PHONE_LINK}" class="btn-outline">Bel ons: {PHONE}</a>
      </div>
      <div class="contact-hero__socials">
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener" aria-label="WhatsApp"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16.04 3C8.86 3 3.05 8.8 3.05 15.98c0 2.29.6 4.53 1.74 6.5L3 29l6.68-1.75a12.95 12.95 0 0 0 6.36 1.63h.01c7.17 0 12.99-5.81 12.99-12.98A12.98 12.98 0 0 0 16.04 3Zm0 23.68h-.01c-1.94 0-3.84-.52-5.5-1.5l-.39-.23-3.97 1.04 1.06-3.87-.26-.4a10.75 10.75 0 0 1-1.65-5.74c0-5.96 4.85-10.8 10.82-10.8a10.8 10.8 0 0 1 10.8 10.81c0 5.96-4.85 10.79-10.9 10.79Zm5.93-8.09c-.33-.16-1.93-.95-2.23-1.06-.3-.11-.52-.16-.73.16-.22.33-.84 1.06-1.03 1.27-.19.22-.38.24-.7.08-.33-.16-1.38-.51-2.62-1.62-.97-.86-1.62-1.93-1.81-2.25-.19-.33-.02-.5.14-.66.15-.15.33-.38.49-.57.16-.19.22-.33.33-.54.11-.22.05-.41-.03-.57-.08-.16-.73-1.76-1-2.41-.26-.63-.53-.55-.73-.56h-.62c-.22 0-.57.08-.87.41-.3.33-1.14 1.11-1.14 2.71s1.17 3.15 1.33 3.36c.16.22 2.3 3.51 5.57 4.92.78.34 1.39.54 1.86.69.78.25 1.5.21 2.06.13.63-.09 1.93-.79 2.2-1.55.27-.76.27-1.42.19-1.55-.08-.14-.3-.22-.62-.38Z"/></svg></a>
        <a href="#" aria-label="Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"/></svg></a>
        <a href="#" aria-label="Facebook"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8v2.4H8.1v3h2.5V21h2.9Z"/></svg></a>
      </div>
    </div>
    <div class="contact-card">
      <h2>Vraag uw gratis offerte aan</h2>
      <p class="contact-card__intro">Laat uw gegevens achter. We nemen contact op en plannen een bezoek met proefvlak.</p>{FORM}
    </div>
  </div>
</section>
<section class="contact-strip">
  <div class="container">
    <dl class="contact-hero__details">
      <div><dt>Adres</dt><dd>{ADRES1}, {ADRES2}</dd></div>
      <div><dt>Werkgebied</dt><dd>Amsterdam en omstreken, verder op aanvraag</dd></div>
    </dl>
  </div>
</section>
</main>
''' + FOOT

# ---------------- TALEN: Nederlands (root) en Engels (/en/) ----------------
import re, os, html as _html
exec(open("build/en_dict.py", encoding="utf-8").read())

def flag_nl():
    return '<svg viewBox="0 0 9 6" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="9" height="2" fill="#AE1C28"/><rect y="2" width="9" height="2" fill="#fff"/><rect y="4" width="9" height="2" fill="#21468B"/></svg>'
def flag_gb(uid):
    return (f'<svg viewBox="0 0 60 30" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><clipPath id="gbt{uid}"><path d="M30,15h30v15zv15h-30zh-30v-15zv-15h30z"/></clipPath>'
            '<rect width="60" height="30" fill="#012169"/><path d="M0,0L60,30M60,0L0,30" stroke="#fff" stroke-width="6"/>'
            f'<path d="M0,0L60,30M60,0L0,30" clip-path="url(#gbt{uid})" stroke="#C8102E" stroke-width="4"/>'
            '<path d="M30,0v30M0,15h60" stroke="#fff" stroke-width="10"/><path d="M30,0v30M0,15h60" stroke="#C8102E" stroke-width="6"/></svg>')
GLOBE='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3Z" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'

def lang_switch(lang, page):
    nl_href = page if lang=="nl" else "../"+page
    en_href = "en/"+page if lang=="nl" else page
    cur = flag_nl() if lang=="nl" else flag_gb("b")
    label = "Taal kiezen" if lang=="nl" else "Choose language"
    return f'''    <div class="lang">
      <button class="lang__btn" aria-haspopup="true" aria-expanded="false" aria-label="{label}">
        <span class="lang__flag">{cur}</span><span class="lang__globe">{GLOBE}</span>
      </button>
      <ul class="lang__menu" role="menu">
        <li role="none"><a role="menuitem" href="{nl_href}" hreflang="nl" lang="nl"{' aria-current="true"' if lang=="nl" else ''}><span class="lang__flag lang__flag--sm">{flag_nl()}</span>Nederlands</a></li>
        <li role="none"><a role="menuitem" href="{en_href}" hreflang="en" lang="en"{' aria-current="true"' if lang=="en" else ''}><span class="lang__flag lang__flag--sm">{flag_gb("m")}</span>English</a></li>
      </ul>
    </div>'''

def hreflang(lang, page):
    pre = "" if lang=="nl" else "../"
    nl = pre+page; en = ("en/"+page) if lang=="nl" else page
    return f'  <link rel="alternate" hreflang="nl" href="{nl}">\n  <link rel="alternate" hreflang="en" href="{en}">'

def translate(h):
    for nl in sorted(EN, key=len, reverse=True):
        en = EN[nl]
        for key in {nl, nl.replace("&amp;","&"), _html.escape(nl.replace("&amp;","&"), quote=False)}:
            esc = re.escape(key)
            h = re.sub(r'(>\s*)' + esc + r'(\s*<)', lambda m: m.group(1)+en+m.group(2), h)
            h = re.sub(r'(="\s*)' + esc + r'(\s*")', lambda m: m.group(1)+en.replace('"','&quot;')+m.group(2), h)
    h = re.sub(r'aria-label="Cijfer (\d+) van 10"', r'aria-label="Score \1 out of 10"', h)
    h = h.replace('<html lang="nl">','<html lang="en">')
    h = re.sub(r'((?:src|href|poster|data-src)=")(css|js|images|video)/', r'\1../\2/', h)
    h = h.replace("url('images/", "url('../images/")
    return h

PAGES=[("index.html",index),("over-ons.html",over),("natuursteensoorten.html",soorten),("ons-werk.html",werk),("contact.html",contact)]
os.makedirs("en", exist_ok=True)
for name,h in PAGES:
    nl = h.replace("<!--LANG-->", lang_switch("nl",name)).replace("<!--HREFLANG-->", hreflang("nl",name))
    open(name,"w").write(nl)
    en = translate(h).replace("<!--LANG-->", lang_switch("en",name)).replace("<!--HREFLANG-->", hreflang("en",name))
    open(os.path.join("en",name),"w").write(en)
