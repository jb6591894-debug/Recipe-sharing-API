document.addEventListener("DOMContentLoaded", () => {
  const editButtons = document.querySelectorAll(".table-edit");
  const fields = {
    id: "vehicle_id", brand: "vehicle_brand", model: "vehicle_model", year: "vehicle_year",
    trim: "vehicle_trim", category: "vehicle_category", powertrain: "vehicle_powertrain",
    price: "vehicle_price", availability: "vehicle_availability", image: "vehicle_image",
    description: "vehicle_description"
  };
  editButtons.forEach((button) => button.addEventListener("click", () => {
    const data = JSON.parse(button.dataset.vehicle);
    Object.entries(fields).forEach(([key, id]) => {
      const element = document.getElementById(id);
      if (element) element.value = data[key] ?? "";
    });
    document.getElementById("vehicle_featured").value = data.featured ? "yes" : "";
    document.getElementById("vehicle_specs").value = JSON.stringify(data.specifications || {}, null, 2);
    document.querySelector(".admin-form").scrollIntoView({ behavior: "smooth" });
  }));
  const reset = document.getElementById("resetVehicle");
  if (reset) reset.addEventListener("click", () => {
    const form = reset.closest("form");
    form.reset();
    document.getElementById("vehicle_id").value = "";
    document.getElementById("vehicle_specs").value = "{}";
  });
});
