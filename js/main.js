// Natuursteenwijzer – interactie
document.addEventListener("DOMContentLoaded", () => {
  // Mobiel menu
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".nav");
  if (toggle && nav) {
    const setMenu = (open) => {
      nav.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", open);
      toggle.innerHTML = open ? "&times;" : "&#9776;";
    };
    toggle.addEventListener("click", () => setMenu(!nav.classList.contains("open")));
    nav.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => setMenu(false)));
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") setMenu(false); });
  }

  // Donkere modus: volgt het apparaat, tenzij de bezoeker zelf kiest (wordt onthouden)
  const themeBtn = document.querySelector(".theme-toggle");
  const root = document.documentElement;
  const applyTheme = (t) => {
    root.setAttribute("data-theme", t);
    if (themeBtn) themeBtn.setAttribute("aria-pressed", t === "dark");
  };
  applyTheme(root.getAttribute("data-theme") || "light");
  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      applyTheme(next);
      try { localStorage.setItem("nsw-theme", next); } catch (e) {}
    });
  }
  const mq = window.matchMedia ? matchMedia("(prefers-color-scheme: dark)") : null;
  if (mq && mq.addEventListener) {
    mq.addEventListener("change", (e) => {
      let saved = null;
      try { saved = localStorage.getItem("nsw-theme"); } catch (err) {}
      if (!saved) applyTheme(e.matches ? "dark" : "light");
    });
  }

  // Taalkeuze
  const lang = document.querySelector(".lang");
  if (lang) {
    const btn = lang.querySelector(".lang__btn");
    const setOpen = (o) => { lang.classList.toggle("open", o); btn.setAttribute("aria-expanded", o); };
    btn.addEventListener("click", (e) => { e.stopPropagation(); setOpen(!lang.classList.contains("open")); });
    document.addEventListener("click", (e) => { if (!lang.contains(e.target)) setOpen(false); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") setOpen(false); });
  }

  // Hero-video: pauzeren voor bezoekers die minder beweging willen
  const video = document.querySelector(".hero-video__media");
  if (video) {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      video.removeAttribute("autoplay"); video.pause();
    } else {
      video.play().catch(() => {}); // sommige browsers starten pas na interactie; poster blijft dan zichtbaar
    }
  }

  // Reviews-slider
  const track = document.querySelector(".kiyoh__track");
  document.querySelectorAll(".kiyoh__btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const card = track.querySelector(".kcard");
      const step = card ? card.getBoundingClientRect().width + 24 : 300;
      track.scrollBy({ left: step * Number(btn.dataset.dir), behavior: "smooth" });
    });
  });

  // Voor & na schuifvergelijking
  document.querySelectorAll(".ba").forEach((ba) => {
    const range = ba.querySelector(".ba__range");
    const voor = ba.querySelector(".ba__label--voor");
    const na = ba.querySelector(".ba__label--na");
    const update = () => {
      const v = Number(range.value);
      ba.style.setProperty("--pos", v + "%");
      voor.style.opacity = v < 15 ? 0 : 1;
      na.style.opacity = v > 85 ? 0 : 1;
    };
    range.addEventListener("input", update);
    update();
  });

  // Ons werk: foto's en video's vergroot bekijken
  const lightbox = document.querySelector(".lightbox");
  if (lightbox) {
    const body = lightbox.querySelector(".lightbox__body");
    const close = () => { lightbox.close(); body.innerHTML = ""; };
    document.querySelectorAll(".gitem__open").forEach((btn) => {
      btn.addEventListener("click", () => {
        const { type, src } = btn.dataset;
        body.innerHTML = type === "video"
          ? `<video src="${src}" controls autoplay playsinline></video>`
          : `<img src="${src}" alt="${btn.querySelector("img")?.alt || ""}">`;
        lightbox.showModal();
      });
    });
    lightbox.querySelector(".lightbox__close").addEventListener("click", close);
    lightbox.addEventListener("click", (e) => { if (e.target === lightbox) close(); });
    lightbox.addEventListener("close", () => { body.innerHTML = ""; });
  }

  // Elementen laten infaden bij scrollen
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("visible"); io.unobserve(e.target); } });
  }, { threshold: 0.12 });
  document.querySelectorAll(".reveal").forEach((el) => io.observe(el));

  // Contactformulier: laat een bedankmelding zien (werkt samen met Formspree, zie README)
  const form = document.querySelector("#contact-form");
  if (form) {
    form.addEventListener("submit", async (e) => {
      const action = form.getAttribute("action") || "";
      if (!action.includes("formspree")) return; // valt terug op standaard gedrag
      e.preventDefault();
      try {
        const res = await fetch(action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
        if (res.ok) {
          form.reset();
          document.querySelector(".form-success").style.display = "block";
        } else { alert(document.documentElement.lang === "en" ? "Something went wrong. Please try again later or call us." : "Er ging iets mis. Probeer het later opnieuw of bel ons."); }
      } catch { alert(document.documentElement.lang === "en" ? "Something went wrong. Please try again later or call us." : "Er ging iets mis. Probeer het later opnieuw of bel ons."); }
    });
  }

  // Jaartal in footer
  document.querySelectorAll(".year").forEach((el) => (el.textContent = new Date().getFullYear()));
});
