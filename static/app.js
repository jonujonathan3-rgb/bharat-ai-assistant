const form = document.getElementById("chatForm");
const input = document.getElementById("messageInput");
const messages = document.getElementById("chatMessages");
const sendButton = form.querySelector(".send-btn");

function addMessage(text, who = "assistant", data = null) {
  const row = document.createElement("div");
  row.className = `message ${who === "user" ? "user-message" : "assistant-message"}`;
  const avatar = document.createElement("div");
  avatar.className = "message-avatar";
  avatar.textContent = who === "user" ? "Y" : "B";
  const wrap = document.createElement("div");
  wrap.className = "bubble-wrap";
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  wrap.appendChild(bubble);

  if (who === "assistant" && data?.url) {
    const link = document.createElement("a");
    link.className = "answer-link";
    link.href = data.url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = `${data.label || "Open official website"} ↗`;
    wrap.appendChild(link);
    const meta = document.createElement("div");
    meta.className = "answer-meta";
    meta.textContent = data.matched ? `Topic: ${data.category} · Check the portal for current details.` : "Suggested starting point · Try a more specific question.";
    wrap.appendChild(meta);
  }
  const time = document.createElement("span");
  time.className = "message-time";
  time.textContent = "Just now";
  wrap.appendChild(time);
  row.append(avatar, wrap);
  messages.appendChild(row);
  messages.scrollTop = messages.scrollHeight;
}

async function askQuestion(question) {
  const clean = question.trim();
  if (!clean) return;
  addMessage(clean, "user");
  input.value = "";
  input.disabled = true;
  sendButton.disabled = true;
  const waiting = document.createElement("div");
  waiting.className = "message assistant-message";
  waiting.id = "typing";
  waiting.innerHTML = '<div class="message-avatar">B</div><div class="bubble-wrap"><div class="bubble">Checking the service guide…</div></div>';
  messages.appendChild(waiting);
  messages.scrollTop = messages.scrollHeight;

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message: clean})
    });
    if (!response.ok) throw new Error("The service guide could not respond.");
    const result = await response.json();
    waiting.remove();
    addMessage(result.answer, "assistant", result);
  } catch (error) {
    waiting.remove();
    addMessage("I couldn't connect to the local service right now. Please check that the app server is running, then try again.");
  } finally {
    input.disabled = false;
    sendButton.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  askQuestion(input.value);
});

document.querySelectorAll("[data-prompt]").forEach((button) => {
  button.addEventListener("click", () => askQuestion(button.dataset.prompt));
});

document.getElementById("clearChat").addEventListener("click", () => {
  messages.innerHTML = "";
  addMessage("Namaste! I'm here to help you find the right starting point for Indian public services. What would you like to know?");
  input.focus();
});
