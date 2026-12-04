// Pagina "Il museo": sale e tabella delle tariffe

async function showTariffs() {
  const table = document.getElementById("tariffs");
  const tariffs = await api("/api/tariffs");
  table.innerHTML = tariffs.map(function (t) {
    const price = t.price > 0 ? formatEuro(t.price) : "Gratuito";
    return `<tr><td>${escapeHtml(t.name)}<br><span class="small">${escapeHtml(t.note || "")}</span></td><td>${price}</td></tr>`;
  }).join("");
}

showTariffs();
