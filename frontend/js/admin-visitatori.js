// Elenco dei visitatori registrati

async function loadVisitors() {
  const visitors = await api("/api/admin/visitors");
  document.getElementById("visitors").innerHTML =
    "<tr><th>Nome</th><th>E-mail</th><th>Citta'</th><th>Registrato il</th><th>Prenotazioni</th></tr>"
    + visitors.map(function (v) {
      return `<tr>
        <td>${escapeHtml(v.first_name + " " + v.last_name)}</td>
        <td>${escapeHtml(v.email)}</td>
        <td>${escapeHtml(v.city || "-")}</td>
        <td>${formatDate(v.created_at.slice(0, 10))}</td>
        <td>${v.bookings}</td>
      </tr>`;
    }).join("");
}

loadVisitors();
