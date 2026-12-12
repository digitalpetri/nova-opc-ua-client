// Without a saved choice, CSS and <picture> follow the system even without JavaScript.
const root = document.documentElement;
const prefersDark = matchMedia("(prefers-color-scheme: dark)");
const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)");
const switcher = document.querySelector(".theme");
const darkSources = document.querySelectorAll(".shot source[media]");

function savedTheme() {
  try {
    const value = localStorage.getItem("nova-theme");
    if (value === "light" || value === "dark") return value;
  } catch {}
  return null;
}

function apply(saved) {
  const theme = saved ?? (prefersDark.matches ? "dark" : "light");
  root.dataset.theme = theme;
  switcher.querySelector(`input[value="${theme}"]`).checked = true;
  const media = saved ? (saved === "dark" ? "all" : "not all") : prefersDark.media;
  for (const source of darkSources) {
    // Keep the browser’s native choice until the reader overrides it.
    if (source.media !== media) source.media = media;
  }
}

function change(theme) {
  if (document.startViewTransition && !reduceMotion.matches) {
    document.startViewTransition(async () => {
      apply(theme);
      // Wait for visible screenshots only, without holding up a switch on a slow network.
      const images = [...document.querySelectorAll(".shot img")].filter((img) => {
        const box = img.getBoundingClientRect();
        return box.bottom > 0 && box.top < innerHeight;
      });
      if (images.length) {
        await Promise.race([
          Promise.allSettled(images.map((img) => img.decode())),
          new Promise((resolve) => setTimeout(resolve, 400)),
        ]);
      }
    });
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
  if (!savedTheme()) change(null);
});

window.addEventListener("pageshow", (event) => {
  if (event.persisted) apply(savedTheme());
});

window.addEventListener("storage", (event) => {
  if (event.key === "nova-theme" || event.key === null) apply(savedTheme());
});

apply(savedTheme());
switcher.hidden = false;
