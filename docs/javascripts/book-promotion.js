(() => {
  const dialog = document.getElementById("book-promotion");
  if (!dialog || typeof dialog.showModal !== "function") return;

  const trigger = document.querySelector("[data-book-promotion-trigger]");
  const { campaign, delaySeconds, repeatHours, dismissalDays } = dialog.dataset;
  const storageKey = `book-promotion:${campaign}:until`;
  const hour = 60 * 60 * 1000;

  function recordImpression(delay) {
    try {
      const now = Date.now();
      const until = Number(localStorage.getItem(storageKey)) || 0;
      if (until > now) return false;
      localStorage.setItem(storageKey, String(now + delay));
      return true;
    } catch {
      // Automatic prompts require persistent storage to respect the frequency cap.
      return false;
    }
  }

  function openWhenVisible() {
    if (document.hidden) {
      document.addEventListener("visibilitychange", openWhenVisible, { once: true });
      return;
    }
    if (!dialog.open && recordImpression(Number(repeatHours) * hour)) {
      dialog.showModal();
    }
  }

  const timer = window.setTimeout(openWhenVisible, Number(delaySeconds) * 1000);

  trigger?.addEventListener("click", (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    window.clearTimeout(timer);
    document.removeEventListener("visibilitychange", openWhenVisible);
    recordImpression(Number(repeatHours) * hour);
    if (!dialog.open) dialog.showModal();
  });

  dialog.addEventListener("close", () => {
    try {
      const until = Number(localStorage.getItem(storageKey)) || 0;
      const dismissedUntil = Date.now() + Number(dismissalDays) * 24 * hour;
      localStorage.setItem(storageKey, String(Math.max(until, dismissedUntil)));
    } catch {
      // The dialog still closes when storage is disabled.
    }
  });
})();
