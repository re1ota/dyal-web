const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

const PLANS = {
  free: "Dyal Free, 0 €",
  monthly: "Premium - Monatsabo, 6,99 € pro Monat",
  yearly: "Premium - Jahresabo 49,99 € pro Jahr",
};

const MESSAGES = {
  name: "Bitte gib deinen Vor- und Nachnamen an.",
  email: "Bitte gib deine E-Mail-Adresse an.",
  emailInvalid: "Bitte gib eine gültige E-Mail-Adresse an, z. B. name@beispiel.at.",
  strasse: "Bitte gib Straße und Hausnummer an.",
  plz: "Bitte gib deine Postleitzahl an.",
  ort: "Bitte gib deinen Ort an.",
  nachricht: "Bitte schreib eine Nachricht.",
  zahlungsart: "Bitte wähle eine Zahlungsart.",
  agb: "Bitte bestätige die Lizenzbedingungen.",
  art9: "Bitte bestätige die Einwilligung zur Verarbeitung deiner Gesundheitsdaten.",
  fagg: "Bitte bestätige den vorzeitigen Beginn der Leistung.",
};

function currentPlan() {
  const key = new URLSearchParams(location.search).get("plan");
  return Object.hasOwn(PLANS, key ?? "") ? key : "monthly";
}

function hidePaidOnlyParts(form) {
  form.querySelectorAll("[data-paid-only]").forEach((part) => {
    part.hidden = true;
    part.querySelectorAll("[required]").forEach((field) => field.removeAttribute("required"));
  });
  form.querySelector("[data-submit-label]").textContent = "Kostenlos registrieren (Demo)";
}

function setError(form, name, message) {
  const error = form.querySelector(`#${name}-error`);
  const fields = form.querySelectorAll(`[name="${name}"]`);
  fields.forEach((f) => (message ? f.setAttribute("aria-invalid", "true") : f.removeAttribute("aria-invalid")));
  error.textContent = message || "";
  error.hidden = !message;
}

function errorFor(form, field) {
  if (field.type === "radio") {
    return form.querySelector(`[name="${field.name}"]:checked`) ? "" : MESSAGES[field.name];
  }
  if (field.type === "checkbox") return field.checked ? "" : MESSAGES[field.name];
  const value = field.value.trim();
  if (!value) return MESSAGES[field.name];
  if (field.type === "email" && !EMAIL.test(value)) return MESSAGES.emailInvalid;
  return "";
}

function validate(form) {
  const seen = new Set();
  let firstInvalid = null;
  form.querySelectorAll("[required]").forEach((field) => {
    if (seen.has(field.name)) return;
    seen.add(field.name);
    const message = errorFor(form, field);
    setError(form, field.name, message);
    if (message && !firstInvalid) firstInvalid = field;
  });
  return firstInvalid;
}

function attach(form, successMessage) {
  const status = form.querySelector(".form-status");
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    status.textContent = "";
    const firstInvalid = validate(form);
    if (firstInvalid) {
      firstInvalid.focus();
      return;
    }
    status.textContent = successMessage();
  });
}

const contact = document.getElementById("contact-form");
if (contact) {
  attach(contact, () => "Demo: Deine Nachricht wurde nicht gesendet, da dies ein fiktiver Shop ist.");
}

const checkout = document.getElementById("checkout-form");
if (checkout) {
  const plan = currentPlan();
  document.querySelector("[data-plan-name]").textContent = PLANS[plan];
  if (plan === "free") hidePaidOnlyParts(checkout);
  attach(checkout, () => `Demo: Bestellung von „${PLANS[plan]}“ simuliert - es wurde nichts bezahlt.`);
}
