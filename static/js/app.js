document.documentElement.classList.add("js");

document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".main-nav");
  const header = document.querySelector(".site-header");
  const backToTop = document.querySelector(".back-to-top");
  const progress = document.querySelector(".scroll-progress span");
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (toggle && nav) {
    const setNavOpen = (open) => {
      nav.classList.toggle("open", open);
      toggle.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", String(open));
      toggle.textContent = open ? "×" : "☰";
    };

    toggle.addEventListener("click", () => {
      setNavOpen(!nav.classList.contains("open"));
    });
    nav.querySelectorAll("a").forEach((link) => link.addEventListener("click", () => {
      setNavOpen(false);
    }));
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        setNavOpen(false);
      }
    });
  }

  const currentUrl = new URL(window.location.href);
  document.querySelectorAll(".main-nav a[href]").forEach((link) => {
    const linkUrl = new URL(link.href);
    if (linkUrl.pathname === currentUrl.pathname && linkUrl.search === currentUrl.search) {
      link.classList.add("active");
    }
  });

  let scrollTicking = false;
  const updateScrollUi = () => {
    const scrollable = document.documentElement.scrollHeight - window.innerHeight;
    const ratio = scrollable > 0 ? window.scrollY / scrollable : 0;
    if (progress) progress.style.transform = `scaleX(${Math.min(1, ratio)})`;
    if (header) header.classList.toggle("scrolled", window.scrollY > 24);
    if (backToTop) backToTop.classList.toggle("visible", window.scrollY > 520);
    scrollTicking = false;
  };
  window.addEventListener("scroll", () => {
    if (!scrollTicking) {
      window.requestAnimationFrame(updateScrollUi);
      scrollTicking = true;
    }
  }, { passive: true });
  updateScrollUi();

  if (backToTop) {
    backToTop.addEventListener("click", () => window.scrollTo({ top: 0, behavior: reducedMotion ? "auto" : "smooth" }));
  }

  const revealItems = document.querySelectorAll("[data-reveal]");
  revealItems.forEach((item, index) => {
    item.classList.add("reveal");
    item.style.setProperty("--reveal-delay", `${Math.min(index % 4, 3) * 80}ms`);
  });
  if ("IntersectionObserver" in window && !reducedMotion) {
    const revealObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px" });
    revealItems.forEach((item) => revealObserver.observe(item));
  } else {
    revealItems.forEach((item) => item.classList.add("is-visible"));
  }

  const hero = document.querySelector(".hero");
  const heroCover = document.querySelector(".hero-cover");
  if (hero && heroCover && !reducedMotion && window.matchMedia("(pointer: fine)").matches) {
    hero.addEventListener("pointermove", (event) => {
      const rect = hero.getBoundingClientRect();
      const x = (event.clientX - rect.left) / rect.width - 0.5;
      const y = (event.clientY - rect.top) / rect.height - 0.5;
      heroCover.style.setProperty("--hero-x", `${x * -8}px`);
      heroCover.style.setProperty("--hero-y", `${y * -5}px`);
    });
    hero.addEventListener("pointerleave", () => {
      heroCover.style.setProperty("--hero-x", "0px");
      heroCover.style.setProperty("--hero-y", "0px");
    });
  }

  if (!reducedMotion && window.matchMedia("(pointer: fine)").matches) {
    document.querySelectorAll(".vehicle-card").forEach((card) => {
      card.addEventListener("pointermove", (event) => {
        const rect = card.getBoundingClientRect();
        const x = (event.clientX - rect.left) / rect.width - 0.5;
        const y = (event.clientY - rect.top) / rect.height - 0.5;
        card.style.setProperty("--tilt-x", `${y * -3}deg`);
        card.style.setProperty("--tilt-y", `${x * 3}deg`);
      });
      card.addEventListener("pointerleave", () => {
        card.style.setProperty("--tilt-x", "0deg");
        card.style.setProperty("--tilt-y", "0deg");
      });
    });
  }

  document.querySelectorAll(".btn").forEach((button) => {
    button.addEventListener("pointerdown", (event) => {
      const rect = button.getBoundingClientRect();
      const ripple = document.createElement("span");
      ripple.className = "button-ripple";
      ripple.style.left = `${event.clientX - rect.left}px`;
      ripple.style.top = `${event.clientY - rect.top}px`;
      button.appendChild(ripple);
      ripple.addEventListener("animationend", () => ripple.remove());
    });
  });

  document.querySelectorAll(".thumb[data-image]").forEach((button) => {
    button.addEventListener("click", () => {
      const main = document.getElementById("mainVehicleImage");
      if (main) {
        main.classList.remove("image-changing");
        void main.offsetWidth;
        main.src = button.dataset.image;
        main.alt = button.dataset.alt || button.dataset.view || "Vehicle view";
        main.classList.add("image-changing");
        main.addEventListener("animationend", () => main.classList.remove("image-changing"), { once: true });
      }

      const caption = document.getElementById("galleryCaption");
      if (caption) caption.textContent = button.dataset.view || "Vehicle view";

      document.querySelectorAll(".thumb[data-image]").forEach((thumbnail) => {
        thumbnail.setAttribute("aria-pressed", String(thumbnail === button));
      });
    });
  });

  const comparisonCheckboxes = document.querySelectorAll("[data-comparison-checkbox]");
  const comparisonNotice = document.getElementById("comparisonNotice");
  comparisonCheckboxes.forEach((checkbox) => {
    const option = checkbox.closest(".comparison-option");
    if (option) option.classList.toggle("is-selected", checkbox.checked);
    checkbox.addEventListener("change", () => {
      if (option) {
        option.classList.remove("is-selected");
        void option.offsetWidth;
        option.classList.toggle("is-selected", checkbox.checked);
      }
      const checked = [...comparisonCheckboxes].filter((item) => item.checked);
      if (checked.length > 3) {
        checkbox.checked = false;
        if (comparisonNotice) {
          comparisonNotice.textContent = "Select up to three vehicles to compare.";
        }
      } else if (comparisonNotice) {
        comparisonNotice.textContent = "";
      }
    });
  });

  document.querySelectorAll("select").forEach((select) => {
    select.addEventListener("change", () => {
      select.classList.remove("option-changed");
      void select.offsetWidth;
      select.classList.add("option-changed");
      select.addEventListener("animationend", () => select.classList.remove("option-changed"), { once: true });
    });
  });

  document.querySelectorAll("details").forEach((details) => {
    const summary = details.querySelector("summary");
    if (summary) {
      summary.addEventListener("click", (event) => {
        if (!details.open || reducedMotion) return;
        event.preventDefault();
        const content = details.querySelector("form, .details-content");
        if (!content) {
          details.open = false;
          return;
        }
        content.classList.remove("details-closing");
        void content.offsetWidth;
        content.classList.add("details-closing");
        let finished = false;
        const finishClosing = () => {
          if (finished) return;
          finished = true;
          content.classList.remove("details-closing");
          details.open = false;
        };
        content.addEventListener("animationend", finishClosing, { once: true });
        window.setTimeout(finishClosing, 380);
      });
    }
    details.addEventListener("toggle", () => {
      const content = details.querySelector("form, .details-content");
      if (details.open && content) {
        content.classList.remove("details-opening");
        void content.offsetWidth;
        content.classList.add("details-opening");
        content.addEventListener("animationend", () => content.classList.remove("details-opening"), { once: true });
      }
    });
  });
});
