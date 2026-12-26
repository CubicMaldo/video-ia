/* ==========================================================================
   Minecraft Video Suite — HyperFrames Deterministic Primitives (v3)
   Contrato estricto:
   - Cero Date.now(), cero Math.random() sin semilla, cero timers/rAF.
   - Todo estado visual es función pura del tiempo de timeline t.
   ========================================================================== */
(function (global) {
  "use strict";

  // Colores slop violeta/magenta que venían por defecto en algunas referencias ccLeaf
  const BANNED_SLOP_HEX = new Set([
    "#e300ff",
    "#ff00ff",
    "#d900ff",
    "#a855f7",
    "#9333ea",
    "#8b5cf6",
    "#7c3aed"
  ]);

  function mulberry32(seed) {
    let a = (seed >>> 0) || 1;
    return function () {
      a |= 0;
      a = (a + 0x6d2b79f5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function hashString(str) {
    let h = 2166136261 >>> 0;
    const s = String(str || "");
    for (let i = 0; i < s.length; i++) {
      h ^= s.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return h >>> 0;
  }

  function sanitizeAccent(hex, fallback) {
    const fb = fallback || "#45F3FF";
    if (!hex || typeof hex !== "string") return fb;
    const norm = hex.trim().toLowerCase();
    if (BANNED_SLOP_HEX.has(norm)) return fb;
    return hex.trim();
  }

  function hexToRgb(hex) {
    const clean = String(hex || "#45F3FF").replace("#", "").trim();
    const full = clean.length === 3
      ? clean.split("").map(function (c) { return c + c; }).join("")
      : clean.padEnd(6, "0").slice(0, 6);
    const n = parseInt(full, 16);
    return {
      r: (n >> 16) & 255,
      g: (n >> 8) & 255,
      b: n & 255
    };
  }

  function hexToRgba(hex, alpha) {
    const c = hexToRgb(hex);
    return "rgba(" + c.r + ", " + c.g + ", " + c.b + ", " + alpha + ")";
  }

  function toBool(v, fallback) {
    if (typeof v === "boolean") return v;
    if (typeof v === "string") {
      const s = v.trim().toLowerCase();
      if (s === "true" || s === "1" || s === "on" || s === "yes") return true;
      if (s === "false" || s === "0" || s === "off" || s === "no") return false;
    }
    if (typeof v === "number") return v !== 0;
    return Boolean(fallback);
  }

  function toNum(v, fallback) {
    const n = Number(v);
    return Number.isFinite(n) ? n : fallback;
  }

  /**
   * Resuelve variables de HyperFrames + overrides de aspecto (16:9 / 9:16),
   * aplica data-var-text / data-var-src / CSS custom properties y toggles.
   */
  function initTemplate(rootEl, defaults) {
    const root = rootEl || document.getElementById("root");
    const rawVars = (global.__hyperframes && typeof global.__hyperframes.getVariables === "function")
      ? global.__hyperframes.getVariables()
      : {};

    // Permite sobrescribir vía query string en pruebas locales (?preview_bg=1&short_form=1)
    const params = new URLSearchParams(global.location ? global.location.search : "");
    const vars = Object.assign({}, defaults || {}, rawVars || {});

    params.forEach(function (val, key) {
      if (key in vars || key === "preview_bg" || key === "short_form") {
        if (val === "true" || val === "false") vars[key] = val === "true";
        else if (val !== "" && !Number.isNaN(Number(val)) && typeof vars[key] === "number") vars[key] = Number(val);
        else vars[key] = val;
      }
    });

    const w = toNum(root.getAttribute("data-width"), 1920);
    const h = toNum(root.getAttribute("data-height"), 1080);
    const isShort = toBool(vars.short_form, h > w) || h > w;
    vars.short_form = isShort;

    const aspect = isShort ? "9:16" : "16:9";
    root.setAttribute("data-aspect", aspect);
    document.documentElement.setAttribute("data-aspect", aspect);

    // Aplica acento saneado
    if (vars.accent) {
      vars.accent = sanitizeAccent(vars.accent, (defaults && defaults.accent) || "#45F3FF");
      root.style.setProperty("--accent", vars.accent);
      root.style.setProperty("--hf-accent", vars.accent);
      root.style.setProperty("--hf-accent-rgb", (function (c) { return c.r + ", " + c.g + ", " + c.b; })(hexToRgb(vars.accent)));
    }

    // Aplica cualquier otra variable de color como CSS custom property
    Object.keys(vars).forEach(function (k) {
      const v = vars[k];
      if (typeof v === "string" && /^#[0-9a-f]{3,8}$/i.test(v.trim())) {
        const clean = sanitizeAccent(v, v);
        vars[k] = clean;
        root.style.setProperty("--" + k, clean);
      }
    });

    // Vincula data-var-text y data-var-src
    root.querySelectorAll("[data-var-text]").forEach(function (el) {
      const key = el.getAttribute("data-var-text");
      if (key && vars[key] !== undefined && vars[key] !== null) {
        el.textContent = String(vars[key]);
      }
    });

    root.querySelectorAll("[data-var-src]").forEach(function (el) {
      const key = el.getAttribute("data-var-src");
      if (key && vars[key]) {
        el.setAttribute("src", String(vars[key]));
      }
    });

    // Vincula toggles declarativos data-toggle="<var_name>"
    root.querySelectorAll("[data-toggle]").forEach(function (el) {
      const key = el.getAttribute("data-toggle");
      if (key && vars[key] !== undefined) {
        el.classList.toggle("hf-is-off", !toBool(vars[key], true));
      }
    });

    // Backdrop opcional de escena oscura para QA visual (preview_16x9.png / preview_9x16.png)
    const previewBg = root.querySelector(".hf-preview-backdrop");
    if (previewBg) {
      previewBg.classList.toggle("is-active", toBool(vars.preview_bg, false));
    }

    return {
      root: root,
      vars: vars,
      aspect: aspect,
      isShort: isShort,
      width: w,
      height: h,
      duration: toNum(root.getAttribute("data-duration"), 4.0)
    };
  }

  /**
   * Cadencia variable (referencia Spider-Verse — references/cadencia-variable.md §6).
   * segments: [[startSec, endSec, holdFrames], ...]
   * Niveles a 30fps: C1=1, C2=2 (base), C3=3, C4=4, C6=6.
   */
  function holdEase(steps) {
    const n = Math.max(1, Math.round(steps));
    return function (p) {
      return Math.floor(p * n + 1e-6) / n;
    };
  }

  function cadence(tl, poseTl, segments, fps) {
    const rate = fps || 30;
    segments.forEach(function (seg) {
      const a = seg[0];
      const b = seg[1];
      const h = seg[2];
      const dur = Math.max(0.001, b - a);
      if (h <= 1) {
        tl.fromTo(
          poseTl,
          { time: a },
          { time: b, duration: dur, ease: "none", immediateRender: false },
          a
        );
      } else {
        const steps = Math.max(1, Math.round((dur * rate) / h));
        tl.fromTo(
          poseTl,
          { time: a },
          { time: b, duration: dur, ease: holdEase(steps), immediateRender: false },
          a
        );
      }
    });
    return tl;
  }

  /**
   * Scramble determinista de texto (de izq. a der., 100% reversible en seek).
   */
  function scrambleText(tl, el, finalText, opts) {
    if (!el) return tl;
    const o = opts || {};
    const target = String(finalText != null ? finalText : el.textContent || "");
    const start = toNum(o.start, 0);
    const duration = toNum(o.duration, 0.7);
    const charset = o.charset || "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#%*+";
    const baseSeed = toNum(o.seed, hashString(target) || 1337);
    const stepsPerChar = toNum(o.steps, 6);

    const state = { p: 0 };
    function render(p) {
      if (p >= 0.999) {
        el.textContent = target;
        return;
      }
      const len = target.length;
      const locked = Math.floor(p * len);
      const tick = Math.floor(p * len * stepsPerChar);
      let out = "";
      for (let i = 0; i < len; i++) {
        const ch = target[i];
        if (ch === " " || ch === "\n" || i < locked) {
          out += ch;
        } else if (i < locked + Math.max(2, Math.ceil(len * 0.45))) {
          const rnd = mulberry32(baseSeed + i * 97 + tick * 31)();
          out += charset[Math.floor(rnd * charset.length)];
        } else {
          out += ch === " " ? " " : "_";
        }
      }
      el.textContent = out;
    }

    render(0);
    tl.fromTo(
      state,
      { p: 0 },
      {
        p: 1,
        duration: duration,
        ease: "none",
        immediateRender: false,
        onUpdate: function () { render(state.p); }
      },
      start
    );
    return tl;
  }

  /**
   * Contador numérico determinista con formato tabular.
   */
  function countNumber(tl, el, opts) {
    if (!el) return tl;
    const o = opts || {};
    const fromVal = toNum(o.from, 0);
    const toVal = toNum(o.to, 100);
    const start = toNum(o.start, 0);
    const duration = toNum(o.duration, 1.0);
    const prefix = o.prefix != null ? String(o.prefix) : "";
    const suffix = o.suffix != null ? String(o.suffix) : "";
    const decimals = toNum(o.decimals, 0);
    const ease = o.ease || "power2.out";
    const formatter = typeof o.format === "function"
      ? o.format
      : function (v) {
          const val = decimals > 0 ? v.toFixed(decimals) : String(Math.round(v));
          return prefix + val + suffix;
        };

    const state = { v: fromVal };
    el.textContent = formatter(fromVal);
    tl.fromTo(
      state,
      { v: fromVal },
      {
        v: toVal,
        duration: duration,
        ease: ease,
        immediateRender: false,
        onUpdate: function () { el.textContent = formatter(state.v); }
      },
      start
    );
    return tl;
  }

  /**
   * Campo de partículas pixel determinista en <canvas> (función pura de t).
   * Soporta modos: "ambient" (flotan alrededor de un foco), "rise" (suben), "burst" (irradian).
   */
  function createParticleField(canvas, opts) {
    if (!canvas) return { renderAt: function () {} };
    const ctx = canvas.getContext("2d");
    const o = opts || {};
    const width = toNum(o.width, canvas.width || 1920);
    const height = toNum(o.height, canvas.height || 1080);
    canvas.width = width;
    canvas.height = height;

    const count = toNum(o.count, 56);
    const seed = toNum(o.seed, 4201);
    const rand = mulberry32(seed);
    const cx = toNum(o.cx, width * 0.5);
    const cy = toNum(o.cy, height * 0.5);
    const spreadX = toNum(o.spreadX, width * 0.28);
    const spreadY = toNum(o.spreadY, height * 0.28);
    const mode = o.mode || "ambient";
    const color = sanitizeAccent(o.color || "#45F3FF", "#45F3FF");
    const rgb = hexToRgb(color);
    const minSize = toNum(o.minSize, 3);
    const maxSize = toNum(o.maxSize, 8);
    const speed = toNum(o.speed, 38);
    const fadeIn = toNum(o.fadeIn, 0.35);
    const fadeOutStart = toNum(o.fadeOutStart, 999);
    const fadeOutDur = toNum(o.fadeOutDur, 0.35);

    const particles = [];
    for (let i = 0; i < count; i++) {
      const angle = rand() * Math.PI * 2;
      const radius = Math.pow(rand(), 0.65);
      particles.push({
        x0: cx + Math.cos(angle) * spreadX * radius,
        y0: cy + Math.sin(angle) * spreadY * radius,
        vx: (rand() - 0.5) * speed * 1.1,
        vy: mode === "rise" ? -(speed * (0.5 + rand() * 1.1)) : (rand() - 0.5) * speed * 0.9,
        size: Math.round(minSize + rand() * (maxSize - minSize)),
        phase: rand() * Math.PI * 2,
        freq: 1.2 + rand() * 2.2,
        alpha: 0.28 + rand() * 0.68,
        whiteMix: rand() > 0.72 ? 0.65 : 0
      });
    }

    function renderAt(t) {
      ctx.clearRect(0, 0, width, height);
      const time = Math.max(0, toNum(t, 0));
      let env = 1;
      if (fadeIn > 0 && time < fadeIn) env = Math.max(0, time / fadeIn);
      if (time > fadeOutStart) {
        env *= Math.max(0, 1 - (time - fadeOutStart) / Math.max(0.05, fadeOutDur));
      }
      if (env <= 0.001) return;

      for (let i = 0; i < particles.length; i++) {
        const p = particles[i];
        let x, y;
        if (mode === "burst") {
          const easeT = 1 - Math.pow(1 - Math.min(1, time / 1.1), 3);
          x = cx + (p.x0 - cx) * (0.25 + easeT * 1.15) + p.vx * time * 0.4;
          y = cy + (p.y0 - cy) * (0.25 + easeT * 1.15) + p.vy * time * 0.4;
        } else {
          x = p.x0 + p.vx * time + Math.sin(time * p.freq + p.phase) * 14;
          y = p.y0 + p.vy * time + Math.cos(time * p.freq * 0.8 + p.phase) * 10;
        }

        const twinkle = 0.55 + 0.45 * Math.sin(time * p.freq * 2.1 + p.phase);
        const a = p.alpha * twinkle * env;
        if (a <= 0.01) continue;

        const r = Math.round(rgb.r + (255 - rgb.r) * p.whiteMix);
        const g = Math.round(rgb.g + (255 - rgb.g) * p.whiteMix);
        const b = Math.round(rgb.b + (255 - rgb.b) * p.whiteMix);

        ctx.fillStyle = "rgba(" + r + "," + g + "," + b + "," + a.toFixed(3) + ")";
        ctx.fillRect(Math.round(x - p.size / 2), Math.round(y - p.size / 2), p.size, p.size);
      }
    }

    return { renderAt: renderAt };
  }

  /**
   * Primitiva mc-diorama-intro: item-pop (entrada elástica controlada + rotación leve).
   */
  function itemPop(tl, el, opts) {
    if (!el) return tl;
    const o = opts || {};
    const start = toNum(o.start, 0);
    const duration = toNum(o.duration, 0.45);
    return tl.fromTo(
      el,
      {
        opacity: 0,
        scale: toNum(o.fromScale, 0.35),
        rotation: toNum(o.fromRot, -8),
        y: toNum(o.fromY, 24)
      },
      {
        opacity: 1,
        scale: toNum(o.toScale, 1),
        rotation: toNum(o.toRot, 0),
        y: toNum(o.toY, 0),
        duration: duration,
        ease: o.ease || "back.out(1.55)",
        immediateRender: false
      },
      start
    );
  }

  /**
   * Primitiva mc-diorama-intro: item-arc (arco radial en cascada).
   */
  function itemArc(tl, elements, opts) {
    const list = Array.prototype.slice.call(elements || []);
    if (!list.length) return tl;
    const o = opts || {};
    const cx = toNum(o.cx, 0);
    const cy = toNum(o.cy, 0);
    const radius = toNum(o.radius, 240);
    const startAngle = toNum(o.startAngle, Math.PI * 0.85);
    const endAngle = toNum(o.endAngle, Math.PI * 0.15);
    const start = toNum(o.start, 0);
    const stagger = toNum(o.stagger, 0.04);
    const duration = toNum(o.duration, 0.38);

    list.forEach(function (el, idx) {
      const frac = list.length === 1 ? 0.5 : idx / (list.length - 1);
      const theta = startAngle + (endAngle - startAngle) * frac;
      const tx = cx + Math.cos(theta) * radius;
      const ty = cy - Math.sin(theta) * radius;
      tl.fromTo(
        el,
        { opacity: 0, scale: 0.3, x: cx, y: cy + 30 },
        {
          opacity: 1,
          scale: 1,
          x: tx,
          y: ty,
          duration: duration,
          ease: "back.out(1.6)",
          immediateRender: false
        },
        start + idx * stagger
      );
    });
    return tl;
  }

  /**
   * Primitiva mc-diorama-intro: item-fountain (física balística determinista con rebote).
   */
  function itemFountain(tl, elements, opts) {
    const list = Array.prototype.slice.call(elements || []);
    if (!list.length) return tl;
    const o = opts || {};
    const start = toNum(o.start, 0);
    const duration = toNum(o.duration, 1.8);
    const x0 = toNum(o.x0, 0);
    const y0 = toNum(o.y0, 0);
    const groundY = toNum(o.groundY, 260);
    const gravity = toNum(o.gravity, 1650);
    const restitution = toNum(o.restitution, 0.42);
    const rand = mulberry32(toNum(o.seed, 9012));

    const bodies = list.map(function (el, idx) {
      return {
        el: el,
        delay: idx * toNum(o.stagger, 0.055),
        vx: (rand() - 0.5) * toNum(o.spreadVx, 540),
        vy: -(toNum(o.launchVy, 680) * (0.75 + rand() * 0.45)),
        spin: (rand() - 0.5) * 260
      };
    });

    const state = { t: 0 };
    function updateAll(localT) {
      for (let i = 0; i < bodies.length; i++) {
        const b = bodies[i];
        const dt = localT - b.delay;
        if (dt <= 0) {
          gsap.set(b.el, { opacity: 0, x: x0, y: y0, scale: 0.4, rotation: 0 });
          continue;
        }
        let x = x0 + b.vx * dt;
        let y = y0 + b.vy * dt + 0.5 * gravity * dt * dt;
        // Rebote amortiguado determinista contra groundY
        if (y > groundY) {
          const disc = b.vy * b.vy + 2 * gravity * (groundY - y0);
          const tHit = disc > 0 ? (-b.vy + Math.sqrt(disc)) / gravity : 0.1;
          const after = Math.max(0, dt - tHit);
          const vHit = Math.abs(b.vy + gravity * tHit) * restitution;
          const yBounce = groundY - vHit * after + 0.5 * gravity * after * after;
          y = Math.min(groundY, yBounce);
          x = x0 + b.vx * tHit + b.vx * 0.55 * after;
        }
        const op = Math.min(1, dt / 0.1);
        gsap.set(b.el, {
          opacity: op,
          x: x,
          y: y,
          scale: Math.min(1, 0.45 + dt * 3.5),
          rotation: b.spin * Math.min(dt, 0.9)
        });
      }
    }

    updateAll(0);
    tl.fromTo(
      state,
      { t: 0 },
      {
        t: duration,
        duration: duration,
        ease: "none",
        immediateRender: false,
        onUpdate: function () { updateAll(state.t); }
      },
      start
    );
    return tl;
  }

  /**
   * Brillo diagonal limpio (light sweep).
   */
  function lightSweep(tl, barEl, opts) {
    if (!barEl) return tl;
    const o = opts || {};
    const start = toNum(o.start, 0.8);
    const duration = toNum(o.duration, 0.75);
    const fadeIn = duration * 0.28;
    const fadeOut = duration * 0.28;
    return tl
      .fromTo(
        barEl,
        { xPercent: -60 },
        { xPercent: 520, duration: duration, ease: "power2.inOut", immediateRender: false },
        start
      )
      .fromTo(
        barEl,
        { opacity: 0 },
        { opacity: 0.9, duration: fadeIn, ease: "power1.out", immediateRender: false },
        start
      )
      .to(
        barEl,
        { opacity: 0, duration: fadeOut, ease: "power1.in" },
        start + duration - fadeOut
      );
  }

  /**
   * Conecta un canvas renderAt(t) tanto a hf-seek como al timeline GSAP principal.
   */
  function bindCanvasTimeline(tl, renderFn, totalDuration) {
    const driver = { t: 0 };
    renderFn(0);
    tl.fromTo(
      driver,
      { t: 0 },
      {
        t: totalDuration,
        duration: totalDuration,
        ease: "none",
        immediateRender: false,
        onUpdate: function () { renderFn(driver.t); }
      },
      0
    );
    global.addEventListener("hf-seek", function (e) {
      if (e && e.detail && typeof e.detail.time === "number") {
        renderFn(e.detail.time);
      }
    });
  }

  global.HFBase = {
    mulberry32: mulberry32,
    hashString: hashString,
    sanitizeAccent: sanitizeAccent,
    hexToRgb: hexToRgb,
    hexToRgba: hexToRgba,
    toBool: toBool,
    toNum: toNum,
    initTemplate: initTemplate,
    cadence: cadence,
    scrambleText: scrambleText,
    countNumber: countNumber,
    createParticleField: createParticleField,
    itemPop: itemPop,
    itemArc: itemArc,
    itemFountain: itemFountain,
    lightSweep: lightSweep,
    bindCanvasTimeline: bindCanvasTimeline
  };
})(window);
