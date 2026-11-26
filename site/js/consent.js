const COOKIE = "dyal_consent";
const MAX_AGE = "max-age=31536000";
const PATH = location.pathname.replace(/[^/]*$/, "");

const banner = document.getElementById("consent-banner");
const settings = document.getElementById("consent-settings");
const stats = document.getElementById("consent-stats");
const settingsBtn = banner?.querySelector('[data-consent="settings"]');

function readConsent() {
  const match = document.cookie.match(/(?:^|;\s*)dyal_consent=([^;]+)/);
  return match ? match[1] : null;
}

function saveConsent(value) {
  const secure = location.protocol === "https:" ? "; Secure" : "";
  document.cookie = `${COOKIE}=${value}; ${MAX_AGE}; path=${PATH}; SameSite=Lax${secure}`;
  banner.hidden = true;
  (opener ?? document.getElementById("main"))?.focus();
  opener = null;
}

let opener = null;

function openBanner(event) {
  opener = event.currentTarget;
  banner.hidden = false;
  stats.checked = readConsent() === "all";
  banner.querySelector("#consent-title").focus();
}

if (banner) {
  document.getElementById("main")?.setAttribute("tabindex", "-1");

  banner.addEventListener("click", (event) => {
    const action = event.target.closest("[data-consent]")?.dataset.consent;
    if (action === "all" || action === "necessary") saveConsent(action);
    if (action === "save") saveConsent(stats.checked ? "all" : "necessary");
    if (action === "settings") {
      settings.hidden = !settings.hidden;
      settingsBtn.setAttribute("aria-expanded", String(!settings.hidden));
      if (!settings.hidden) stats.focus();
    }
  });

  document.querySelectorAll("[data-consent-open]").forEach((btn) => btn.addEventListener("click", openBanner));

  if (!readConsent()) banner.hidden = false;
}
