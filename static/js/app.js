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

      document.querySelectorAll(".thumb[data-image]").forEach((thumbnail) => {
        thumbnail.setAttribute("aria-pressed", String(thumbnail === button));
      });
    });
  });

  const comparisonCheckboxes = document.querySelectorAll("[data-comparison-checkbox]");
  const comparisonNotice = document.getElementById("comparisonNotice");
  comparisonCheckboxes.forEach((checkbox) => {
    checkbox.addEventListener("change", () => {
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
});
