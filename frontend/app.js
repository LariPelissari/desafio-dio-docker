const API_URL = "http://localhost:5000";

async function criarUsuario() {
  const nome = document.getElementById("nome").value;
  const email = document.getElementById("email").value;

  await fetch(`${API_URL}/usuarios`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ nome, email })
  });

  listarUsuarios();
}

async function listarUsuarios() {
  const res = await fetch(`${API_URL}/usuarios`);
  const usuarios = await res.json();

  const lista = document.getElementById("lista");
  lista.innerHTML = "";
  usuarios.forEach(u => {
    const li = document.createElement("li");
    li.textContent = `${u.nome} (${u.email})`;
    lista.appendChild(li);
  });
}

listarUsuarios();
