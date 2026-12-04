// Valutazioni lasciate dai visitatori

async function loadFeedback() {
  const list = await api("/api/admin/feedback");
  if (list.length > 0) {
    const average = list.reduce(function (sum, f) { return sum + f.rating; }, 0) / list.length;
    document.getElementById("average").innerHTML =
      "Valutazioni ricevute: <strong>" + list.length + "</strong> - voto medio: <strong>" + average.toFixed(1) + " / 5</strong>";
  }
  document.getElementById("feedback").innerHTML =
    "<tr><th>Data</th><th>Visitatore</th><th>Voto</th><th>Commento</th><th></th></tr>"
    + list.map(function (f) {
      return `<tr>
        <td>${formatDate(f.created_at.slice(0, 10))}</td>
        <td>${f.user ? escapeHtml(f.user.first_name + " " + f.user.last_name) : "-"}</td>
        <td>${"&#9733;".repeat(f.rating)}</td>
        <td>${escapeHtml(f.comment || "")}</td>
        <td><button class="btn btn-chiaro btn-piccolo" onclick="deleteFeedback(${f.id})">Elimina</button></td>
      </tr>`;
    }).join("");
}

async function deleteFeedback(id) {
  if (!confirm("Eliminare questa valutazione?")) return;
  await api("/api/admin/feedback/" + id, "DELETE");
  loadFeedback();
}

loadFeedback();
