// Gestione delle prenotazioni: elenco, filtro per stato, conferma e annullamento

async function loadBookings() {
  const status = document.getElementById("status").value;
  const bookings = await api("/api/admin/bookings" + (status ? "?status=" + status : ""));
  document.getElementById("bookings").innerHTML =
    "<tr><th>N.</th><th>Visitatore</th><th>Data</th><th>Orario</th><th>Persone</th><th>Totale</th><th>Stato</th><th>Azioni</th></tr>"
    + bookings.map(function (b) {
      return `<tr>
        <td>${b.id}</td>
        <td>${escapeHtml(b.user.first_name + " " + b.user.last_name)}<br><span class="small">${escapeHtml(b.user.email)}</span></td>
        <td>${formatDate(b.visit_date)}</td>
        <td>${b.time_slot}</td>
        <td>${b.people}</td>
        <td>${formatEuro(b.total)}</td>
        <td><span class="badge badge-${b.status}">${STATUS_LABELS[b.status]}</span></td>
        <td>
          ${b.status !== "confermata" ? `<button class="btn btn-piccolo" onclick="setStatus(${b.id}, 'confermata')">Conferma</button>` : ""}
          ${b.status !== "annullata" ? `<button class="btn btn-chiaro btn-piccolo" onclick="setStatus(${b.id}, 'annullata')">Annulla</button>` : ""}
        </td>
      </tr>`;
    }).join("");
}

async function setStatus(id, status) {
  if (status === "annullata" && !confirm("Annullare la prenotazione n. " + id + "?")) return;
  await api("/api/admin/bookings/" + id, "PATCH", { status: status });
  loadBookings();
}

document.getElementById("status").addEventListener("change", loadBookings);
loadBookings();
