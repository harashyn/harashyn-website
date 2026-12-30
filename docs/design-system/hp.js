/* Harashyn & Partners Design System 2.12.01: behaviour for the HTML version. React does not need this file. */
/* one pressed button per group: SegmentedControl, FilterChips */
document.addEventListener("click", (e) => {
  const b = e.target.closest("[data-hp-single] > button");
  if (!b) return;
  for (const x of b.parentElement.children) x.setAttribute("aria-pressed", String(x === b));
  b.parentElement.dispatchEvent(new CustomEvent("hp-change", { bubbles: true, detail: b.textContent }));
});

/* Menu: open, arrow keys, Escape, click outside */
(() => {
  const set = (menu, open, focus) => {
    const b = menu.querySelector(".hp-menu__button"), list = menu.querySelector(".hp-menu__list");
    b.setAttribute("aria-expanded", String(open)); list.hidden = !open;
    if (open) list.querySelector("[role=menuitem]")?.focus(); else if (focus) b.focus();
  };
  document.addEventListener("click", (e) => {
    const here = e.target.closest(".hp-menu");
    for (const m of document.querySelectorAll(".hp-menu")) if (m !== here && !m.querySelector(".hp-menu__list").hidden) set(m, false);
    if (!here) return;
    if (e.target.closest(".hp-menu__button")) set(here, here.querySelector(".hp-menu__list").hidden, true);
    else if (e.target.closest("[role=menuitem]")) set(here, false, true);
  });
  document.addEventListener("keydown", (e) => {
    const m = e.target.closest?.(".hp-menu");
    if (!m || m.querySelector(".hp-menu__list").hidden) return;
    if (e.key === "Escape") return set(m, false, true);
    if (e.key === "Tab") return set(m, false);
    const all = [...m.querySelectorAll("[role=menuitem]")], i = all.indexOf(document.activeElement), n = all.length;
    const to = { ArrowDown: (i + 1) % n, ArrowUp: (i - 1 + n) % n, Home: 0, End: n - 1 }[e.key];
    if (to !== undefined) { e.preventDefault(); all[to].focus(); }
  });
})();

/* SiteHeader: open and close the mobile menu */
document.addEventListener("click", (e) => {
  const b = e.target.closest("[data-hp-menu]");
  if (b) b.setAttribute("aria-expanded", String(b.getAttribute("aria-expanded") !== "true"));
});

/* Tabs: mouse, arrow keys, Home and End */
(() => {
  const pick = (tab) => {
    for (const t of tab.parentElement.children) {
      const on = t === tab;
      t.setAttribute("aria-selected", String(on));
      t.tabIndex = on ? 0 : -1;
      const panel = document.getElementById(t.getAttribute("aria-controls"));
      if (panel) panel.hidden = !on;
    }
  };
  document.addEventListener("click", (e) => { const t = e.target.closest(".hp-tabs__tab"); if (t) pick(t); });
  document.addEventListener("keydown", (e) => {
    const t = e.target.closest?.(".hp-tabs__tab");
    if (!t) return;
    const all = [...t.parentElement.children], i = all.indexOf(t), n = all.length;
    const to = { ArrowRight: (i + 1) % n, ArrowLeft: (i - 1 + n) % n, Home: 0, End: n - 1 }[e.key];
    if (to === undefined) return;
    e.preventDefault(); pick(all[to]); all[to].focus();
  });
})();

/* TestimonialRail: arrow buttons */
document.addEventListener("click", (e) => {
  const b = e.target.closest("[data-hp-rail]");
  if (!b) return;
  const rail = b.closest(".hp-rail").querySelector(".hp-rail__list");
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  rail.scrollBy({ left: Number(b.dataset.hpRail) * (rail.firstElementChild.offsetWidth + 20), behavior: calm ? "auto" : "smooth" });
});

/* Toast: hpToast("Task moved to Done", { action: "Undo", onAction() {} }) */
window.hpToast = (message, { action, onAction, duration = 6000, theme } = {}) => {
  document.querySelector(".hp-toast[data-live]")?.remove();
  const el = document.createElement("div"), text = document.createElement("span");
  el.className = "hp-toast"; el.dataset.live = ""; el.setAttribute("role", "status");
  if (theme) el.dataset.hpTheme = theme;
  document.body.append(el);
  text.className = "hp-toast__text"; text.textContent = message; el.append(text);
  const close = () => el.remove();
  if (action) {
    const b = document.createElement("button");
    b.type = "button"; b.className = "hp-toast__action"; b.textContent = action;
    b.onclick = () => { close(); onAction?.(); };
    el.append(b);
  }
  const x = document.createElement("button");
  x.type = "button"; x.className = "hp-toast__close"; x.textContent = "Close"; x.onclick = close;
  el.append(x); el.dataset.open = "";
  if (duration) setTimeout(close, duration);
};
document.addEventListener("click", (e) => {
  const b = e.target.closest("[data-hp-toast]");
  if (b) window.hpToast(b.dataset.hpToast, { action: b.dataset.hpAction });
});

/* Dialog: open with data-hp-open="dialog-id", close with data-hp-close or a click on the backdrop */
document.addEventListener("click", (e) => {
  const o = e.target.closest("[data-hp-open]");
  if (o) return document.getElementById(o.dataset.hpOpen)?.showModal();
  const c = e.target.closest("[data-hp-close]");
  if (c) return c.closest("dialog")?.close();
  if (e.target.matches?.(".hp-dialog")) e.target.close();
});
