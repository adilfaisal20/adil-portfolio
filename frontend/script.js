// ---------- typed terminal line ----------
const typedEl = document.getElementById("typedLine");
const phrases = [
  "student · builder · lahore, pakistan",
  "learning ai, one project at a time",
  "open to internships →",
];
let phraseIndex = 0;
let charIndex = 0;
let deleting = false;

function typeLoop() {
  const current = phrases[phraseIndex];

  if (!deleting) {
    charIndex++;
    typedEl.textContent = current.slice(0, charIndex);
    if (charIndex === current.length) {
      deleting = true;
      setTimeout(typeLoop, 1400);
      return;
    }
  } else {
    charIndex--;
    typedEl.textContent = current.slice(0, charIndex);
    if (charIndex === 0) {
      deleting = false;
      phraseIndex = (phraseIndex + 1) % phrases.length;
    }
  }

  setTimeout(typeLoop, deleting ? 30 : 55);
}

if (typedEl) {
  typedEl.textContent = "";
  typeLoop();
}

// ---------- contact form ----------
const form = document.getElementById("contactForm");
const statusEl = document.getElementById("formStatus");
const submitBtn = document.getElementById("submitBtn");

const fields = {
  name: { input: document.getElementById("name"), error: document.getElementById("nameError") },
  email: { input: document.getElementById("email"), error: document.getElementById("emailError") },
  message: { input: document.getElementById("message"), error: document.getElementById("messageError") },
};

function clearErrors() {
  Object.values(fields).forEach(({ error }) => (error.textContent = ""));
  statusEl.textContent = "";
  statusEl.className = "form-status";
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  clearErrors();

  const payload = {
    name: fields.name.input.value.trim(),
    email: fields.email.input.value.trim(),
    message: fields.message.input.value.trim(),
  };

  submitBtn.disabled = true;
  submitBtn.textContent = "Sending…";

  try {
    const res = await fetch("/api/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();

    if (!res.ok) {
      if (data.errors) {
        Object.entries(data.errors).forEach(([key, msg]) => {
          if (fields[key]) fields[key].error.textContent = msg;
        });
      }
      statusEl.textContent = "Please fix the highlighted fields.";
      statusEl.className = "form-status err";
    } else {
      statusEl.textContent = data.message || "Message sent — thanks!";
      statusEl.className = "form-status ok";
      form.reset();
    }
  } catch (err) {
    statusEl.textContent = "Something went wrong. Please try again in a moment.";
    statusEl.className = "form-status err";
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = "Send message";
  }
});
