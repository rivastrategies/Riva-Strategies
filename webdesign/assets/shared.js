/* Riva Design Menu: Consent-Gated Baseline, Scroll Transitions, Touchable Surface, Accent Swap */
(() => {
  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* 1. Strict Consent-Gated Analytics Banner */
  const CONSENT_KEY = "riva_design_menu_consent";
  const banner = document.getElementById("cookie-banner");
  if (banner) {
    const saved = (() => {
      try { return localStorage.getItem(CONSENT_KEY); } catch { return null; }
    })();
    if (!saved) {
      banner.hidden = false;
    }
    const setChoice = (choice) => {
      try { localStorage.setItem(CONSENT_KEY, choice); } catch {}
      banner.hidden = true;
      window.__rivaConsent = choice;
    };
    const acceptBtn = banner.querySelector("[data-consent='accept']");
    const declineBtn = banner.querySelector("[data-consent='decline']");
    if (acceptBtn) acceptBtn.addEventListener("click", () => setChoice("accepted"));
    if (declineBtn) declineBtn.addEventListener("click", () => setChoice("declined"));
  }

  /* 2. Transition As Scroll (GPU-composited CSS custom property driver) */
  const scrollStages = document.querySelectorAll("[data-scroll-stage]");
  if (scrollStages.length > 0 && !prefersReduced) {
    let ticking = false;
    const updateScroll = () => {
      ticking = false;
      const vh = window.innerHeight || 1;
      scrollStages.forEach((stage) => {
        const rect = stage.getBoundingClientRect();
        const travel = Math.max(stage.offsetHeight - vh, 1);
        const progress = Math.min(1, Math.max(0, -rect.top / travel));
        stage.style.setProperty("--scroll-p", progress.toFixed(4));
      });
    };
    const onScroll = () => {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(updateScroll);
      }
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll, { passive: true });
    updateScroll();
  }

  /* 3. Touchable Surface Wipe (Mouse, Touch, Click-To-Jump, Keyboard ARIA Slider) */
  document.querySelectorAll("[data-touch-surface]").forEach((root) => {
    const stage = root.querySelector(".touch-stage");
    const knob = root.querySelector(".touch-knob");
    const readout = root.querySelector(".touch-readout");
    const presets = root.querySelectorAll(".touch-preset");
    if (!stage || !knob) return;

    let pct = Number(stage.getAttribute("data-initial") || 52);
    let dragging = false;

    const render = (next) => {
      pct = Math.max(6, Math.min(94, Math.round(next)));
      stage.style.setProperty("--wipe", pct + "%");
      knob.setAttribute("aria-valuenow", String(pct));
      if (readout) {
        const leftName = stage.getAttribute("data-left-label") || "Finished";
        const rightName = stage.getAttribute("data-right-label") || "Blueprint";
        readout.textContent = leftName + " " + pct + "% / " + rightName + " " + (100 - pct) + "%";
      }
      presets.forEach((btn) => {
        const val = Number(btn.getAttribute("data-wipe-preset"));
        btn.setAttribute("aria-pressed", String(Math.abs(val - pct) <= 4));
      });
    };

    const setFromClientX = (clientX) => {
      const rect = stage.getBoundingClientRect();
      if (!rect.width) return;
      const ratio = ((clientX - rect.left) / rect.width) * 100;
      render(ratio);
    };

    stage.addEventListener("pointerdown", (e) => {
      dragging = true;
      stage.setPointerCapture(e.pointerId);
      setFromClientX(e.clientX);
    });
    stage.addEventListener("pointermove", (e) => {
      if (!dragging) return;
      setFromClientX(e.clientX);
    });
    const endDrag = () => { dragging = false; };
    stage.addEventListener("pointerup", endDrag);
    stage.addEventListener("pointercancel", endDrag);

    knob.addEventListener("keydown", (e) => {
      if (e.key === "ArrowLeft") { e.preventDefault(); render(pct - 5); }
      else if (e.key === "ArrowRight") { e.preventDefault(); render(pct + 5); }
      else if (e.key === "Home") { e.preventDefault(); render(10); }
      else if (e.key === "End") { e.preventDefault(); render(90); }
    });

    presets.forEach((btn) => {
      btn.addEventListener("click", () => {
        render(Number(btn.getAttribute("data-wipe-preset") || 52));
      });
    });

    render(pct);
  });

  /* 4. Live Quanova Group 20 Accent-Swap Switcher */
  const swapButtons = document.querySelectorAll("[data-accent-swap]");
  if (swapButtons.length > 0) {
    const activeLabel = document.getElementById("accent-active-label");
    swapButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        const hex = btn.getAttribute("data-accent-hex");
        const ink = btn.getAttribute("data-accent-ink") || "#111316";
        const name = btn.getAttribute("data-accent-name") || "";
        if (hex) {
          document.documentElement.style.setProperty("--accent", hex);
          document.documentElement.style.setProperty("--accent-ink", ink);
        }
        swapButtons.forEach((b) => b.setAttribute("aria-pressed", String(b === btn)));
        if (activeLabel) activeLabel.textContent = name + " " + hex;
      });
    });
  }

  /* 5. Non-Submitting Preview Forms */
  document.querySelectorAll("[data-preview-form]").forEach((form) => {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const out = form.querySelector(".preview-status");
      if (out) {
        out.textContent = "Preview Mode: Inquiry Captured Locally Only. Production Builds Route Directly To Client CRM Or Email.";
      }
    });
  });
})();
