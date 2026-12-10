// Natuursteenwijzer – interactie
document.addEventListener("DOMContentLoaded", () => {
  // Mobiel menu
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", nav.classList.contains("open"));
    });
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
        } else { alert("Er ging iets mis. Probeer het later opnieuw of bel ons."); }
      } catch { alert("Er ging iets mis. Probeer het later opnieuw of bel ons."); }
    });
  }

  // Jaartal in footer
  document.querySelectorAll(".year").forEach((el) => (el.textContent = new Date().getFullYear()));
});
