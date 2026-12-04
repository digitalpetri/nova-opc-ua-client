// The Theme switch shows the page, and every picture on it, in Light or Dark.
//
// The page starts in the reader's last choice, else their light or dark preference, which it
// follows until they choose. Without this script, it follows the preference always and the switch
// stays hidden.

const root = document.documentElement;
const prefersDark = matchMedia("(prefers-color-scheme: dark)");
const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)");
const switcher = document.querySelector(".theme");

function currentTheme() {
  return root.dataset.theme ?? (prefersDark.matches ? "dark" : "light");
}

function apply(theme) {
  root.dataset.theme = theme;
  switcher.querySelector(`input[value="${theme}"]`).checked = true;
}

function change(theme) {
  if (theme === currentTheme()) return;

  // The browser wipes the new theme across the old one, where it can.
  if (document.startViewTransition && !reduceMotion.matches) {
    document.startViewTransition(() => apply(theme));
  } else {
    apply(theme);
  }
}

switcher.addEventListener("change", (event) => {
  const theme = event.target.value;
  try {
    localStorage.setItem("nova-theme", theme);
  } catch {}
  change(theme);
});

prefersDark.addEventListener("change", () => {
  let saved = null;
  try {
    saved = localStorage.getItem("nova-theme");
  } catch {}
  if (!saved) change(prefersDark.matches ? "dark" : "light");
});

apply(currentTheme());
switcher.hidden = false;
