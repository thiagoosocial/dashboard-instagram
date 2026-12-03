(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* reveal on scroll */
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
    });
  }, { threshold: 0.18, rootMargin: "0px 0px -6% 0px" });
  document.querySelectorAll(".reveal, .section__head, .cta__title, .comp").forEach((el) => io.observe(el));

  /* hero lines play on load */
  requestAnimationFrame(() => document.querySelector(".hero__title")?.classList.add("in"));

  /* scroll progress + parallax shapes + active nav link */
  const bar = document.getElementById("progress");
  const shapes = document.querySelectorAll(".shape");
  const links = [...document.querySelectorAll("#navLinks a")];
  const sections = links.map((a) => document.querySelector(a.getAttribute("href")));
  let ticking = false;
  const onScroll = () => {
    const y = scrollY;
    const max = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = `scaleX(${max > 0 ? y / max : 0})`;
    if (!reduce) shapes.forEach((s) => (s.style.transform = `translateY(${y * -s.dataset.speed}px)`));
    const mid = y + innerHeight * 0.4;
    sections.forEach((s, i) => s && links[i].classList.toggle("active", s.offsetTop <= mid && s.offsetTop + s.offsetHeight > mid));
    ticking = false;
  };
  addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  /* mobile menu */
  const menu = document.getElementById("menu");
  const btn = document.getElementById("menuBtn");
  const setMenu = (open) => {
    menu.classList.toggle("open", open);
    btn.textContent = open ? "Fechar" : "Menu";
    btn.setAttribute("aria-expanded", open);
    document.body.style.overflow = open ? "hidden" : "";
  };
  btn.addEventListener("click", () => setMenu(!menu.classList.contains("open")));
  menu.querySelectorAll("a").forEach((a) => a.addEventListener("click", () => setMenu(false)));

  /* count-up (usa data-count; "0" = placeholder, mantém o texto) */
  const counters = document.querySelectorAll("[data-count]");
  const cio = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      cio.unobserve(e.target);
      const end = +e.target.dataset.count;
      if (!end || reduce) return;
      const t0 = performance.now(), dur = 1600;
      const tick = (t) => {
        const p = Math.min((t - t0) / dur, 1);
        e.target.textContent = "+" + Math.round(end * (1 - Math.pow(1 - p, 3)));
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    });
  }, { threshold: 0.6 });
  counters.forEach((c) => cio.observe(c));
})();
