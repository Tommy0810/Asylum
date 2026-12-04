// Login di visitatori e amministratori

document.getElementById("login-form").addEventListener("submit", async function (event) {
  event.preventDefault();
  try {
    const data = await api("/api/auth/login", "POST", {
      email: document.getElementById("email").value,
      password: document.getElementById("password").value,
    });
    localStorage.setItem("token", data.token);
    localStorage.setItem("user", JSON.stringify(data.user));
    if (data.user.role === "admin") {
      window.location.href = "/admin/index.html";
    } else if (new URLSearchParams(window.location.search).get("next") === "prenota") {
      window.location.href = "/prenota.html";
    } else {
      window.location.href = "/area-personale.html";
    }
  } catch (error) {
    showMessage("message", error.message, "errore");
  }
});
