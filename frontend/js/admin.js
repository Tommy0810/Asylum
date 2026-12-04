// Controllo comune a tutte le pagine dell'area amministrativa:
// se l'utente non e' un amministratore viene mandato alla pagina di login.
const admin = currentUser();
if (!admin || admin.role !== "admin") {
  window.location.href = "/login.html";
}
