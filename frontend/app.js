const API_URL = "/api"; // через nginx можно будет проксировать на /

async function startApp() {
  const res = await fetch(`${API_URL}/start`, { method: "POST" });
  const data = await res.json();
  document.getElementById("output").innerText = JSON.stringify(data, null, 2);
}

async function stopApp() {
  const res = await fetch(`${API_URL}/stop`, { method: "POST" });
  const data = await res.json();
  document.getElementById("output").innerText = JSON.stringify(data, null, 2);
}

async function checkStatus() {
  const res = await fetch(`${API_URL}/status`);
  const data = await res.json();
  document.getElementById("output").innerText = JSON.stringify(data, null, 2);
}
