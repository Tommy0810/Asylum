// Registrazione di un nuovo visitatore

document.getElementById("register-form").addEventListener("submit", async function (event) {
  event.preventDefault();
  try {
    const data = await api("/api/auth/register", "POST", {
      first_name: document.getElementById("first_name").value,
      last_name: document.getElementById("last_name").value,
      email: document.getElementById("email").value,
      password: document.getElementById("password").value,
      city: document.getElementById("city").value || null,
    });
    localStorage.setItem("token", data.token);
    localStorage.setItem("user", JSON.stringify(data.user));
    window.location.href = "/area-personale.html";
  } catch (error) {
    showMessage("message", error.message, "errore");
  }
});
