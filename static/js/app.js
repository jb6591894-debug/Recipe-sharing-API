document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".main-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
  }
  document.querySelectorAll(".thumb[data-image]").forEach((button) => {
    button.addEventListener("click", () => {
      const main = document.getElementById("mainVehicleImage");
      if (main) {
        main.src = button.dataset.image;
        main.alt = button.dataset.alt || button.dataset.view || "Vehicle view";
      }

      const caption = document.getElementById("galleryCaption");
      if (caption) caption.textContent = button.dataset.view || "Vehicle view";

      const credit = document.getElementById("photoCredit");
      const source = document.getElementById("photoCreditSource");
      const attribution = document.getElementById("photoCreditAttribution");
      const license = document.getElementById("photoCreditLicense");
      if (credit && source && attribution && license) {
        credit.hidden = !button.dataset.source || button.dataset.license === "CC0 1.0";
        if (button.dataset.source) {
          source.href = button.dataset.source;
          attribution.textContent = button.dataset.credit || "";
          license.href = button.dataset.licenseUrl || "";
          license.textContent = button.dataset.license || "";
        }
      }

      document.querySelectorAll(".thumb[data-image]").forEach((thumbnail) => {
        thumbnail.setAttribute("aria-pressed", String(thumbnail === button));
      });
    });
  });
});
