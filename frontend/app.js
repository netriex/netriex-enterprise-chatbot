let token = "";
let sessionId = "session_" + Date.now();

function newSession() {
  sessionId = "session_" + Date.now();
  document.getElementById("messages").innerHTML = "";
}

function login() {
  fetch("http://127.0.0.1:8000/auth/login", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({
      email: document.getElementById("email").value,
      password: document.getElementById("password").value
    })
  })
  .then(res => res.json())
  .then(data => {
    token = data.access_token;
    document.getElementById("login-box").style.display = "none";
    document.getElementById("chat-box").style.display = "block";
  });
}

function sendMessage() {
  const msg = document.getElementById("message-input").value;
  document.getElementById("message-input").value = "";

  addMessage("user", msg);

  fetch("http://127.0.0.1:8000/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer " + token
    },
    body: JSON.stringify({
      message: msg,
      session_id: sessionId
    })
  })
  .then(res => res.json())
  .then(data => {
    addMessage("bot", data.reply);
  });
}

function addMessage(role, text) {
  const div = document.createElement("div");
  div.className = role;
  div.innerText = text;
  document.getElementById("messages").appendChild(div);
}
