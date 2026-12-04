// Funzioni comuni a tutte le pagine: chiamate alle API, login, piccoli aiuti.

// Esegue una richiesta alle API e restituisce i dati JSON.
// Se l'utente ha fatto il login, invia anche il token.
async function api(url, method = "GET", body = null) {
  const options = { method: method, headers: {} };
  const token = localStorage.getItem("token");
  if (token) {
    options.headers["Authorization"] = "Bearer " + token;
  }
  if (body) {
    options.headers["Content-Type"] = "application/json";
    options.body = JSON.stringify(body);
  }
  const response = await fetch(url, options);
  // Se il server non risponde in JSON (es. errore imprevisto) si evita l'errore di lettura
  let data = {};
  try {
    data = await response.json();
  } catch (error) {
    data = { detail: "Errore del server (" + response.status + ")" };
  }
  if (!response.ok) {
    // FastAPI restituisce l'errore nel campo "detail"
    let message = data.detail;
    if (Array.isArray(message)) {
      message = "Controlla i dati inseriti (" + message[0].loc.slice(-1) + ")";
    }
    if (response.status === 401) {
      localStorage.removeItem("token");
      localStorage.removeItem("user");
    }
    throw new Error(message || "Errore " + response.status);
  }
  return data;
}

// Utente collegato (oppure null)
function currentUser() {
  const user = localStorage.getItem("user");
  return user ? JSON.parse(user) : null;
}

function logout() {
  localStorage.removeItem("token");
  localStorage.removeItem("user");
  window.location.href = "/index.html";
}

// Evita che testi inseriti dagli utenti vengano interpretati come HTML
function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text == null ? "" : String(text);
  return div.innerHTML;
}

function formatDate(isoDate) {
  return new Date(isoDate + "T00:00:00").toLocaleDateString("it-IT", { day: "numeric", month: "long", year: "numeric" });
}

// Data di oggi nel formato AAAA-MM-GG (ora locale)
function todayIso() {
  const d = new Date();
  return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
}

function formatEuro(value) {
  return Number(value).toLocaleString("it-IT", { style: "currency", currency: "EUR" });
}

function showMessage(elementId, text, type) {
  const box = document.getElementById(elementId);
  box.textContent = text;
  box.className = "messaggio " + type;
}

const STATUS_LABELS = { in_attesa: "In attesa", confermata: "Confermata", annullata: "Annullata" };

// Nel menu mostra "Accedi" oppure il nome dell'utente collegato
document.addEventListener("DOMContentLoaded", function () {
  const link = document.getElementById("nav-account");
  const user = currentUser();
  if (!link || !user) return;
  if (user.role === "admin") {
    link.textContent = "Area admin";
    link.href = "/admin/index.html";
  } else {
    link.textContent = user.first_name;
    link.href = "/area-personale.html";
  }
});
