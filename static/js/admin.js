const initializeAdminDashboard = () => {
  const form = document.getElementById("vehicleForm");
  const formPanel = document.getElementById("vehicleFormPanel");
  const formTitle = document.getElementById("vehicleFormTitle");
  const saveButton = document.getElementById("saveVehicle");
  const specsField = document.getElementById("vehicle_specs");
  const fields = {
    id: "vehicle_id", brand: "vehicle_brand", model: "vehicle_model", year: "vehicle_year",
    trim: "vehicle_trim", category: "vehicle_category", powertrain: "vehicle_powertrain",
    price: "vehicle_price", availability: "vehicle_availability", image: "vehicle_image",
    description: "vehicle_description"
  };

  const setVehicleMode = (editing) => {
    formTitle.textContent = editing ? "Edit vehicle" : "Add vehicle";
    saveButton.textContent = editing ? "Update Vehicle" : "Save Vehicle";
  };

  document.querySelectorAll(".table-edit").forEach((button) => button.addEventListener("click", () => {
    const data = JSON.parse(button.dataset.vehicle);
    Object.entries(fields).forEach(([key, id]) => {
      const element = document.getElementById(id);
      if (element) element.value = data[key] ?? "";
    });
    document.getElementById("vehicle_featured").value = data.featured ? "yes" : "";
    specsField.value = JSON.stringify(data.specifications || {}, null, 2);
    setVehicleMode(true);
    formPanel.open = true;
    form.scrollIntoView({ behavior: "smooth", block: "start" });
    document.getElementById("vehicle_brand").focus({ preventScroll: true });
  }));

  const reset = document.getElementById("resetVehicle");
  if (reset) reset.addEventListener("click", () => {
    form.reset();
    document.getElementById("vehicle_id").value = "";
    specsField.value = "{}";
    specsField.setCustomValidity("");
    setVehicleMode(false);
  });

  form.addEventListener("submit", (event) => {
    try {
      const parsed = JSON.parse(specsField.value || "{}");
      if (!parsed || Array.isArray(parsed) || typeof parsed !== "object") {
        throw new Error("Specifications must be a JSON object.");
      }
      specsField.setCustomValidity("");
    } catch (error) {
      specsField.setCustomValidity(error.message || "Enter valid JSON.");
      specsField.reportValidity();
      event.preventDefault();
    }
  });

  const setupTableFilter = (searchId, statusId, tableId, countId) => {
    const search = document.getElementById(searchId);
    const status = statusId ? document.getElementById(statusId) : null;
    const table = document.getElementById(tableId);
    const count = document.getElementById(countId);
    if (!search || !table || !count) return;

    const filterRows = () => {
      const query = search.value.trim().toLowerCase();
      const statusValue = status ? status.value : "";
      let visible = 0;
      table.querySelectorAll("[data-admin-row]").forEach((row) => {
        const matchesSearch = !query || row.dataset.search.includes(query);
        const matchesStatus = !statusValue || row.dataset.status === statusValue;
        row.hidden = !(matchesSearch && matchesStatus);
        if (!row.hidden) visible += 1;
      });
      count.textContent = `${visible} ${visible === 1 ? "result" : "results"}`;
    };

    search.addEventListener("input", filterRows);
    if (status) status.addEventListener("change", filterRows);
  };

  setupTableFilter("inventorySearch", null, "vehicleTable", "inventoryCount");
  setupTableFilter("enquirySearch", "enquiryStatus", "enquiryTable", "enquiryCount");

  const navLinks = document.querySelectorAll(".admin-sidebar nav a");
  const sections = document.querySelectorAll(".admin-section");
  if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver((entries) => {
      const visible = entries.filter((entry) => entry.isIntersecting).sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
      if (!visible) return;
      navLinks.forEach((link) => link.classList.toggle("active", link.hash === `#${visible.target.id}`));
    }, { rootMargin: "-20% 0px -70% 0px" });
    sections.forEach((section) => observer.observe(section));
  }
};

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", initializeAdminDashboard);
} else {
  initializeAdminDashboard();
}
