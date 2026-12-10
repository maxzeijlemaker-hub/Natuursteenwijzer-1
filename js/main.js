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

  // Hero-slider
  const slides = document.querySelectorAll(".slide");
  const counter = document.querySelector(".slide-counter");
  let current = 0, timer;
  const show = (i) => {
    if (!slides.length) return;
    slides[current].classList.remove("active");
    current = (i + slides.length) % slides.length;
    slides[current].classList.add("active");
    if (counter) counter.textContent = `${current + 1}/${slides.length}`;
  };
  const restart = () => { clearInterval(timer); timer = setInterval(() => show(current + 1), 6000); };
  document.querySelector(".slide-prev")?.addEventListener("click", () => { show(current - 1); restart(); });
  document.querySelector(".slide-next")?.addEventListener("click", () => { show(current + 1); restart(); });
  if (slides.length) { show(0); restart(); }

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
