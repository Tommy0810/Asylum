// Gestione del catalogo: inserimento, modifica ed eliminazione delle schede

let items = [];

async function loadOptions() {
  const categories = await api("/api/categories");
  const rooms = await api("/api/rooms");
  document.getElementById("category_id").innerHTML = categories.map(function (c) {
    return `<option value="${c.id}">${escapeHtml(c.name)}</option>`;
  }).join("");
  rooms.forEach(function (r) {
    document.getElementById("room_id").innerHTML += `<option value="${r.id}">${escapeHtml(r.name)}</option>`;
  });
}

async function loadItems() {
  items = await api("/api/items");
  document.getElementById("items").innerHTML =
    "<tr><th>Codice</th><th>Titolo</th><th>Categoria</th><th>Sala</th><th>Azioni</th></tr>"
    + items.map(function (item) {
      return `<tr>
        <td>${escapeHtml(item.inventory_code)}</td>
        <td>${escapeHtml(item.title)} ${item.is_demo ? '<span class="badge badge-demo">Demo</span>' : ""}</td>
        <td>${escapeHtml(item.category.name)}</td>
        <td>${item.room ? escapeHtml(item.room.name) : "-"}</td>
        <td>
          <button class="btn btn-piccolo" onclick="editItem(${item.id})">Modifica</button>
          <button class="btn btn-chiaro btn-piccolo" onclick="deleteItem(${item.id})">Elimina</button>
        </td>
      </tr>`;
    }).join("");
}

function editItem(id) {
  const item = items.find(function (i) { return i.id === id; });
  document.getElementById("form-title").textContent = "Modifica: " + item.title;
  document.getElementById("item-id").value = item.id;
  document.getElementById("title").value = item.title;
  document.getElementById("inventory_code").value = item.inventory_code;
  document.getElementById("category_id").value = item.category.id;
  document.getElementById("room_id").value = item.room ? item.room.id : "";
  document.getElementById("image").value = item.image || "";
  document.getElementById("description").value = item.description;
  window.scrollTo(0, 0);
}

function resetForm() {
  document.getElementById("item-form").reset();
  document.getElementById("item-id").value = "";
  document.getElementById("form-title").textContent = "Nuova scheda";
}

async function deleteItem(id) {
  if (!confirm("Eliminare definitivamente questa scheda?")) return;
  await api("/api/admin/items/" + id, "DELETE");
  loadItems();
}

document.getElementById("item-form").addEventListener("submit", async function (event) {
  event.preventDefault();
  const id = document.getElementById("item-id").value;
  const data = {
    title: document.getElementById("title").value,
    inventory_code: document.getElementById("inventory_code").value,
    category_id: Number(document.getElementById("category_id").value),
    room_id: Number(document.getElementById("room_id").value) || null,
    image: document.getElementById("image").value || null,
    description: document.getElementById("description").value,
  };
  try {
    if (id) {
      await api("/api/admin/items/" + id, "PUT", data);
    } else {
      await api("/api/admin/items", "POST", data);
    }
    showMessage("message", "Scheda salvata", "ok");
    resetForm();
    loadItems();
  } catch (error) {
    showMessage("message", error.message, "errore");
  }
});

loadOptions();
loadItems();
