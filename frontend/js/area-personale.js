// Area personale: prenotazioni dell'utente e invio di una valutazione

const user = currentUser();
if (!user) {
  window.location.href = "/login.html";
}

async function loadBookings() {
  const bookings = await api("/api/bookings/mine");
  const table = document.getElementById("bookings");
  if (bookings.length === 0) {
    table.innerHTML = "<tr><td>Non hai ancora prenotazioni.</td></tr>";
    return;
  }
  table.innerHTML = "<tr><th>N.</th><th>Data</th><th>Orario</th><th>Persone</th><th>Totale</th><th>Stato</th><th></th></tr>"
    + bookings.map(function (b) {
      const canCancel = b.status !== "annullata" && b.visit_date >= todayIso();
      return `<tr>
        <td>${b.id}</td>
        <td>${formatDate(b.visit_date)}</td>
        <td>${b.time_slot}</td>
        <td>${b.people}</td>
        <td>${formatEuro(b.total)}</td>
        <td><span class="badge badge-${b.status}">${STATUS_LABELS[b.status]}</span></td>
        <td>${canCancel ? `<button class="btn btn-chiaro btn-piccolo" onclick="cancelBooking(${b.id})">Annulla</button>` : ""}</td>
      </tr>`;
    }).join("");
}

async function cancelBooking(id) {
  if (!confirm("Vuoi davvero annullare la prenotazione n. " + id + "?")) return;
  try {
    await api("/api/bookings/" + id + "/cancel", "POST");
    loadBookings();
  } catch (error) {
    alert(error.message);
  }
}

document.getElementById("feedback-form").addEventListener("submit", async function (event) {
  event.preventDefault();
  try {
    const result = await api("/api/feedback", "POST", {
      rating: Number(document.getElementById("rating").value),
      comment: document.getElementById("comment").value || null,
    });
    showMessage("message", result.message, "ok");
    event.target.reset();
  } catch (error) {
    showMessage("message", error.message, "errore");
  }
});

if (user) {
  document.getElementById("welcome").textContent = "Ciao " + user.first_name;
  loadBookings();
}
