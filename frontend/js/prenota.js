// Prenotazione: scelta di data, orario e biglietti con calcolo del totale

const dateInput = document.getElementById("date");
let tariffs = [];
let chosenSlot = null;

// Sconto per gruppi, uguale a quello calcolato dal server
function groupDiscount(people) {
  if (people >= 25) return 30;
  if (people >= 10) return 20;
  return 0;
}

function updateTotal() {
  let people = 0;
  let subtotal = 0;
  tariffs.forEach(function (t) {
    const quantity = Number(document.getElementById("qty-" + t.id).value) || 0;
    people += quantity;
    subtotal += quantity * t.price;
  });
  const discount = groupDiscount(people);
  const total = subtotal * (100 - discount) / 100;
  document.getElementById("total").textContent = formatEuro(total);
  document.getElementById("discount").textContent =
    discount > 0 ? "(" + people + " persone, sconto gruppi " + discount + "%)" : "(" + people + " persone)";
}

async function loadTariffs() {
  tariffs = await api("/api/tariffs");
  document.getElementById("tickets").innerHTML = tariffs.map(function (t) {
    return `<tr>
      <td>${escapeHtml(t.name)}<br><span class="small">${escapeHtml(t.note || "")}</span></td>
      <td>${t.price > 0 ? formatEuro(t.price) : "Gratuito"}</td>
      <td style="width:100px"><input type="number" id="qty-${t.id}" min="0" max="30" value="0"></td>
    </tr>`;
  }).join("");
  tariffs.forEach(function (t) {
    document.getElementById("qty-" + t.id).addEventListener("input", updateTotal);
  });
}

async function loadSlots() {
  chosenSlot = null;
  const slots = await api("/api/availability?visit_date=" + dateInput.value);
  const container = document.getElementById("slots");
  container.innerHTML = slots.map(function (s) {
    const full = s.free === 0;
    return `<div class="slot ${full ? "pieno" : ""}" data-slot="${s.time_slot}">
      <strong>${s.time_slot}</strong><br><span class="small">${full ? "Completo" : s.free + " posti"}</span></div>`;
  }).join("");
  container.querySelectorAll(".slot:not(.pieno)").forEach(function (box) {
    box.addEventListener("click", function () {
      container.querySelectorAll(".slot").forEach(function (b) { b.classList.remove("scelto"); });
      box.classList.add("scelto");
      chosenSlot = box.dataset.slot;
    });
  });
}

document.getElementById("booking-form").addEventListener("submit", async function (event) {
  event.preventDefault();
  if (!chosenSlot) {
    showMessage("message", "Scegli un orario", "errore");
    return;
  }
  const tickets = tariffs.map(function (t) {
    return { tariff_id: t.id, quantity: Number(document.getElementById("qty-" + t.id).value) || 0 };
  });
  try {
    const booking = await api("/api/bookings", "POST", {
      visit_date: dateInput.value,
      time_slot: chosenSlot,
      tickets: tickets,
    });
    showMessage("message", "Prenotazione n. " + booking.id + " inviata! Totale da pagare in biglietteria: "
      + formatEuro(booking.total) + ". La trovi nella tua area personale.", "ok");
    loadSlots();
  } catch (error) {
    showMessage("message", error.message, "errore");
  }
});

// La data minima e' oggi
dateInput.min = todayIso();
dateInput.addEventListener("change", loadSlots);

if (!currentUser()) {
  document.getElementById("login-needed").style.display = "block";
  document.querySelector("#booking-form button").disabled = true;
}
loadTariffs();
