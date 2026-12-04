// Dashboard: indicatori e grafici calcolati dal database

async function loadDashboard() {
  const d = await api("/api/admin/dashboard");

  const kpi = [
    ["Visitatori registrati", d.visitors],
    ["Prenotazioni totali", d.bookings],
    ["Confermate", d.confirmed],
    ["In attesa", d.pending],
    ["Annullate", d.cancelled],
    ["Schede nel catalogo", d.items],
    ["Voto medio", d.rating_average ? d.rating_average + " / 5" : "-"],
  ];
  document.getElementById("kpi").innerHTML = kpi.map(function (k) {
    return `<div class="kpi"><span>${k[0]}</span><strong>${k[1]}</strong></div>`;
  }).join("");

  new Chart(document.getElementById("chart-months"), {
    type: "bar",
    data: {
      labels: d.months,
      datasets: [
        { label: "Prenotazioni", data: d.bookings_per_month, backgroundColor: "#1d4e7e" },
        { label: "Visitatori", data: d.people_per_month, backgroundColor: "#c9a24b" },
      ],
    },
  });

  new Chart(document.getElementById("chart-ratings"), {
    type: "bar",
    data: {
      labels: ["1 stella", "2 stelle", "3 stelle", "4 stelle", "5 stelle"],
      datasets: [{ label: "Valutazioni", data: d.ratings, backgroundColor: "#5fa8d3" }],
    },
    options: { plugins: { legend: { display: false } } },
  });
}

loadDashboard();
