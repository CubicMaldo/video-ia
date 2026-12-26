(() => {
  const css = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  const token = (name, fallback) => {
    const probe = document.querySelector(".k");
    const v = probe ? getComputedStyle(probe).getPropertyValue(name).trim() : css(name);
    return v || fallback;
  };

  const K = {
    token,

    blurIn(tl, sel, at, o = {}) {
      return tl.fromTo(
        sel,
        { opacity: 0, filter: `blur(${o.blur ?? 8}px)`, y: o.y ?? 0 },
        { opacity: 1, filter: "blur(0px)", y: 0, duration: o.duration ?? 0.18, ease: o.ease ?? "expo.out", stagger: o.stagger ?? 0 },
        at,
      );
    },

    blurOut(tl, sel, at, o = {}) {
      return tl.to(sel, { opacity: 0, filter: `blur(${o.blur ?? 8}px)`, duration: o.duration ?? 0.15, ease: "power3.in", stagger: o.stagger ?? 0 }, at);
    },

    popIn(tl, sel, at, o = {}) {
      return tl.fromTo(
        sel,
        { opacity: 0, scale: o.from ?? 0.7 },
        { opacity: 1, scale: 1, duration: o.duration ?? 0.25, ease: "back.out(1.6)", stagger: o.stagger ?? 0 },
        at,
      );
    },

    boxIn(tl, sel, at) {
      return tl.fromTo(sel, { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.3, ease: "expo.out" }, at);
    },

    words(tl, sels, at, o = {}) {
      return tl.fromTo(
        sels,
        { opacity: 0, y: o.y ?? 24, filter: "blur(6px)" },
        { opacity: 1, y: 0, filter: "blur(0px)", duration: o.duration ?? 0.14, ease: "power4.out", stagger: o.stagger ?? 0.067 },
        at,
      );
    },

    whipIn(tl, sel, at, o = {}) {
      return tl.fromTo(
        sel,
        { y: o.from ?? 1100, filter: "blur(14px)" },
        { y: 0, filter: "blur(0px)", duration: o.duration ?? 0.6, ease: "expo.out" },
        at,
      );
    },

    wipe(tl, sel, at, o = {}) {
      return tl.fromTo(sel, { scaleX: 0 }, { scaleX: 1, duration: o.duration ?? 0.35, ease: o.ease ?? "power3.out" }, at);
    },

    drawPath(tl, sel, at, o = {}) {
      return tl.fromTo(
        sel,
        { strokeDashoffset: o.from ?? 110 },
        { strokeDashoffset: 0, duration: o.duration ?? 0.22, ease: o.ease ?? "power3.out", autoRound: false },
        at,
      );
    },

    cssVar(tl, sel, name, from, to, at, o = {}) {
      return tl.fromTo(sel, { [name]: from }, { [name]: to, duration: o.duration ?? 0.3, ease: o.ease ?? "power3.out" }, at);
    },

    highlight(tl, sel, at, o = {}) {
      return K.cssVar(tl, sel, "--k-hl", 0, 1, at, o);
    },

    strike(tl, sel, at, o = {}) {
      return K.cssVar(tl, sel, "--k-strike", 0, 1, at, o);
    },

    progress(tl, sel, to, at, o = {}) {
      return K.cssVar(tl, sel, "--k-p", o.from ?? 0, to, at, { duration: o.duration ?? 0.8, ease: o.ease ?? "power2.inOut" });
    },

    countUp(tl, el, from, to, at, o = {}) {
      const node = typeof el === "string" ? document.querySelector(el) : el;
      const state = { v: from };
      const fmt = o.format ?? ((v) => Math.round(v).toLocaleString("es-ES"));
      node.textContent = fmt(from);
      return tl.to(state, { v: to, duration: o.duration ?? 1, ease: o.ease ?? "power2.out", onUpdate: () => (node.textContent = fmt(state.v)) }, at);
    },

    typeOn(tl, el, text, at, o = {}) {
      const node = typeof el === "string" ? document.querySelector(el) : el;
      const state = { n: 0 };
      node.textContent = "";
      return tl.to(
        state,
        {
          n: text.length,
          duration: o.duration ?? text.length / (o.cps ?? 22),
          ease: "none",
          onUpdate: () => (node.textContent = text.slice(0, Math.round(state.n))),
        },
        at,
      );
    },

    click(tl, cursor, x, y, at, o = {}) {
      tl.to(cursor, { x, y, duration: o.travel ?? 0.45, ease: "power2.inOut" }, at);
      const press = at + (o.travel ?? 0.45) + 0.01;
      tl.to(cursor, { scale: 0.85, duration: 0.06, ease: "power2.in" }, press);
      tl.to(cursor, { scale: 1, duration: 0.12, ease: "power2.out" }, press + 0.06);
      if (o.ripple) {
        tl.fromTo(o.ripple, { left: x + 6, top: y + 6, opacity: 1, scale: 0.2 }, { scale: 1.4, opacity: 0, duration: 0.45, ease: "power2.out" }, press);
      }
      return press;
    },

    grow(tl, sel, from, at, o = {}) {
      return tl.fromTo(
        sel,
        { x: from.x ?? 0, y: from.y ?? 0, scaleX: from.scaleX ?? 1, scaleY: from.scaleY ?? 1, transformOrigin: "0 0" },
        { x: 0, y: 0, scaleX: 1, scaleY: 1, duration: o.duration ?? 0.5, ease: o.ease ?? "power2.inOut" },
        at,
      );
    },

    clock(tl, el, total, o = {}) {
      const node = typeof el === "string" ? document.querySelector(el) : el;
      const state = { t: 0 };
      const fmt = o.format ?? ((t) => {
        const s = Math.max(0, t);
        return `${String(Math.floor(s / 60)).padStart(2, "0")}:${(s % 60).toFixed(1).padStart(4, "0")}`;
      });
      return tl.fromTo(state, { t: 0 }, { t: total, duration: total, ease: "none", onUpdate: () => (node.textContent = fmt(state.t)) }, 0);
    },
  };

  window.K = K;
})();
