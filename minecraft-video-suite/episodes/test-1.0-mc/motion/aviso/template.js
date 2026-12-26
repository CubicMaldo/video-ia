(function () {
  "use strict";

  const DEFAULTS = {
    icon_src: "assets/sprites/mc/textures/item/diamond.png",
    intro_title: "OBJECTIVE:",
    complete_title: "OBJECTIVE COMPLETE:",
    subtitle: "FIND DIAMONDS",
    mode: "transition",
    position: "top_center",
    intro_title_color: "#FF2626",
    complete_title_color: "#44FE05",
    subtitle_color: "#FFFFFF",
    banner_color: "#011C00",
    intro_banner_color: "#1C0000",
    glow_color: "#3CE205",
    intro_glow_color: "#E22521",
    toggle_icon: true,
    toggle_glow: true,
    toggle_border: true,
    toggle_sound: true,
    toggle_outro: true,
    short_form: false
  };

  const SCALE = [[0, 0.78], [6, 0.797], [8, 0.86], [10, 0.915], [12, 0.964], [14, 0.994], [16, 1.023], [18, 1.04],
    [20, 1.055], [22, 1.066], [24, 1.076], [28, 1.089], [32, 1.099], [36, 1.104], [44, 1.11], [54, 1.105], [60, 1.088],
    [62, 1.076], [64, 1.038], [66, 1.006], [68, 1.004], [72, 1]];
  const RISE = [[0, -244], [2, -234], [4, -220], [6, -203], [8, -175], [10, -133], [12, -104], [14, -77], [16, -67],
    [18, -49], [20, -39], [22, -32], [24, -24], [26, -18], [28, -15], [32, -8], [36, -3], [40, -1.4], [44, -0.5], [72, 0]];
  const SHIFT = [[0, -8], [6, -8], [10, -2], [12, 2], [16, 5], [20, 8], [28, 10], [40, 11], [54, 11], [60, 9], [62, 9],
    [64, 13], [66, 46], [68, 77], [70, 105], [72, 101], [74, 69], [76, 0], [78, -23], [80, -29], [84, -9], [88, 13],
    [94, 7], [104, 1.5], [119, 3]];
  const FRONT = [[0, -12], [8, -5], [10, -2.5], [12, 0], [14, 2.5], [16, 4.5], [18, 6], [20, 7], [22, 8], [26, 10],
    [30, 11], [34, 12], [40, 14], [44, 20]];
  const DROP = [[0, 0], [1, 0], [2, 3], [3, 9], [4, 17], [5, 30], [6, 47], [7, 62], [8, 80], [10, 115], [14, 180]];
  const GROW = [[0, 0], [8, 0.15], [10, 0.31], [12, 0.47], [14, 0.6], [16, 0.69], [18, 0.73], [20, 0.78], [22, 0.82],
    [24, 0.86], [28, 0.9], [32, 0.94], [40, 0.98], [44, 1]];
  const SPIN = [[60, 0], [62, 3], [64, 10], [66, 18], [68, 32], [70, 42], [72, 45], [74, 40], [76, 28], [78, 8],
    [80, -4], [84, 0]];
  const SPIN_Y = [[64, 0], [68, 3], [70, 11], [72, 14], [74, 8], [76, 3], [78, 0]];
  const LATE = [[67, -18], [68, -11], [70, -3], [72, 0]];
  const WIPE = [[151, 300, 0], [152, 276, 0.3], [154, 276, 0.65], [155, 276, 0.8], [156, 272, 1], [157, 248, 1],
    [158, 214, 1], [159, 180, 1], [160, 137, 1], [161, 80, 1], [162, 40, 1], [163, -12, 1]];
  const WAVE = [-36, -24, -14, -6, -2, -2, 0, -6, -22, -50, -70, -88, -96, -80, -48, -30, -16, -6, -27, -40, -64, -78,
    -86, -62, -34, -22, -18, -26, -38, -52];
  const SWAP = 1.11;
  const HEIGHT = 248;

  function sample(table, x, col) {
    const c = col || 1;
    if (x <= table[0][0]) return table[0][c];
    for (let i = 1; i < table.length; i++) {
      const a = table[i - 1];
      const b = table[i];
      if (x <= b[0]) return a[c] + (b[c] - a[c]) * (x - a[0]) / (b[0] - a[0]);
    }
    return table[table.length - 1][c];
  }

  function color(value, fallback) {
    const H = window.HFBase;
    const clean = H.sanitizeAccent(value, fallback);
    return /^#([0-9a-f]{3}|[0-9a-f]{6})$/i.test(clean) ? clean : fallback;
  }

  function mix(hex, percent, other) {
    return "color-mix(in srgb, " + hex + " " + percent + "%, " + (other || "#000000") + ")";
  }

  function build() {
    const H = window.HFBase;
    const ctx = H.initTemplate(document.getElementById("root"), DEFAULTS);
    const vars = ctx.vars;
    const short = ctx.isShort;
    const mode = ["incomplete", "complete"].indexOf(vars.mode) >= 0 ? vars.mode : "transition";
    const position = vars.position;
    const outro = H.toBool(vars.toggle_outro, true);
    const glow = H.toBool(vars.toggle_glow, true);
    const border = H.toBool(vars.toggle_border, true);
    const rig = document.getElementById("mo-rig");
    const wipe = document.getElementById("mo-wipe");
    const banner = document.getElementById("mo-banner");
    const iconBox = document.getElementById("mo-icon");

    const iconSrc = String(vars.icon_src).trim();
    const hasIcon = H.toBool(vars.toggle_icon, true) && iconSrc !== "";
    const spin = document.createElement("div");
    spin.className = "mo-spin";
    if (hasIcon) {
      for (let k = 8; k >= 0; k--) {
        const img = document.createElement("img");
        img.src = iconSrc;
        img.alt = "";
        img.style.translate = -1.15 * k + "px " + 1.15 * k + "px";
        img.style.filter = k ? "saturate(1.7) brightness(" + (k === 1 ? 0.85 : 0.62) + ")" : "saturate(1.8) brightness(1.16)";
        spin.appendChild(img);
      }
      iconBox.appendChild(spin);
    }
    iconBox.classList.toggle("hf-is-off", !hasIcon);

    const measure = document.createElement("canvas").getContext("2d");
    measure.font = '700 100px "Minecraft"';
    const probe = measure.measureText("E");
    const size = 46 * 100 / probe.actualBoundingBoxAscent;
    const baseline = size / 2 + (probe.fontBoundingBoxAscent - probe.fontBoundingBoxDescent) * size / 200;

    function ink(text) {
      const m = measure.measureText(text);
      return { left: m.actualBoundingBoxLeft * size / 100, width: (m.actualBoundingBoxLeft + m.actualBoundingBoxRight) * size / 100 };
    }

    function stretch(text, target) {
      return Math.min(1.35, Math.max(0.7, target / ink(text).width));
    }

    const titleStretch = stretch(DEFAULTS.complete_title, 818);
    const subStretch = stretch(DEFAULTS.subtitle, 552);

    function line(id, value, sx, tint) {
      const el = document.getElementById(id);
      const text = String(value == null ? "" : value).trim().toUpperCase();
      el.textContent = "";
      const chars = Array.from(text).map(function (ch) {
        const span = document.createElement("span");
        span.textContent = ch;
        el.appendChild(span);
        return span;
      });
      el.style.fontSize = size + "px";
      el.style.color = mix(tint, 87);
      return { el: el, chars: chars, text: text, sx: sx, width: text ? ink(text).width * sx : 0 };
    }

    const intro = line("mo-intro", vars.intro_title, titleStretch, color(vars.intro_title_color, DEFAULTS.intro_title_color));
    const done = line("mo-complete", vars.complete_title, titleStretch, color(vars.complete_title_color, DEFAULTS.complete_title_color));
    const sub = line("mo-subtitle", vars.subtitle, subStretch, color(vars.subtitle_color, DEFAULTS.subtitle_color));

    const textLeft = hasIcon ? 183 : 53;
    const titles = [];
    if (mode !== "complete") titles.push(intro.width + 27);
    if (mode !== "incomplete") titles.push(done.width);
    const wanted = Math.max.apply(null, titles.concat([sub.width + 27, 300]));
    const maxText = short ? 1100 : 1400;
    const fit = Math.min(1, maxText / wanted);
    const width = Math.round(wanted * fit) + textLeft + 53;

    function place(item, left, capTop) {
      const sx = item.sx * fit;
      item.el.style.left = left + (item.text ? ink(item.text).left * sx : 0) + "px";
      item.el.style.top = capTop + 46 - baseline * fit + "px";
      item.el.style.transform = "scale(" + sx + "," + fit + ")";
    }

    const single = !sub.text;
    place(intro, textLeft + 27 * fit, single ? 101 : 74);
    place(done, textLeft, single ? 101 : 74);
    place(sub, textLeft + 27 * fit, intro.text || done.text ? 140 : 101);

    rig.style.width = wipe.style.width = width + "px";

    const canvasW = short ? 1080 : 1920;
    const canvasH = short ? 1920 : 1080;
    const zoom = short ? Math.min(0.95, 856 / width) : 1;
    const punch = short ? 0.45 : 1;
    const bottom = position === "bottom_center";
    const restX = position === "top_left" && !short ? 80 + width * 0.555 : canvasW / 2;
    const half = HEIGHT * zoom / 2;
    const restY = short ? (bottom ? canvasH - 400 - half : 240 + half) : (bottom ? canvasH - 152 : 152);
    const travel = ((bottom ? canvasH - restY : restY) + half) / 276;
    const direction = bottom ? -1 : 1;

    const themes = {
      intro: {
        banner: color(vars.intro_banner_color, DEFAULTS.intro_banner_color),
        glow: color(vars.intro_glow_color, DEFAULTS.intro_glow_color)
      },
      done: {
        banner: color(vars.banner_color, DEFAULTS.banner_color),
        glow: color(vars.glow_color, DEFAULTS.glow_color)
      }
    };
    let current = "";

    function paint(name) {
      if (name === current) return;
      current = name;
      const theme = themes[name];
      banner.style.background = mix(theme.banner, 97, "transparent");
      banner.style.boxShadow = border ? "inset 0 0 0 3px " + mix(theme.banner, 96, theme.glow) : "none";
      wipe.style.filter = glow ? "drop-shadow(0 0 26px " + mix(theme.glow, 16, "transparent") + ")" : "none";
      iconBox.style.setProperty("--mo-halo", glow ? mix(theme.glow, 26, "transparent") : "transparent");
      spin.style.filter = glow ? "drop-shadow(0 0 16px " + mix(theme.glow, 45, "transparent") + ")" : "none";
      intro.el.style.visibility = name === "intro" ? "visible" : "hidden";
      done.el.style.visibility = name === "done" ? "visible" : "hidden";
    }

    function ripple(item, front, sign, late, lateFrom) {
      const last = item.chars.length - 1;
      const pace = last > 12 ? 12 / last : 1;
      item.chars.forEach(function (span, i) {
        const drop = sample(DROP, i * pace - front);
        const extra = i >= lateFrom ? late : 0;
        span.style.top = sign * drop + extra + "px";
      });
    }

    function render(t) {
      const n = t * 60;
      const morph = mode === "transition" ? n : mode === "complete" ? Math.max(n, 130) : Math.min(n, 44);
      const settle = mode === "complete" ? Math.min(1, n / 44) : 1;
      const entryScale = mode === "complete" ? sample(SCALE, Math.min(n, 44)) / 1.11 : 1;
      const base = mode === "complete" ? entryScale : sample(SCALE, morph);
      const drift = 1 + 0.006 * Math.sin(Math.PI * Math.min(1, Math.max(0, (t - 1.6) / 1.6)));
      const scale = (1 + (base - 1) * (short && n > 40 ? punch : 1)) * zoom * drift;
      const shiftFrame = mode === "transition" ? n : mode === "complete" ? 119 : Math.min(n, 44);
      const shift = sample(SHIFT, shiftFrame) * (short ? 0.25 : 1) * settle;
      const x = restX + shift;
      const y = restY + direction * sample(RISE, n) * travel;
      rig.style.transform = "translate(" + (x - width / 2) + "px," + (y - HEIGHT / 2) + "px) scale(" + scale + ")";

      paint(mode === "complete" || (mode === "transition" && t >= SWAP) ? "done" : "intro");

      const front = sample(FRONT, n);
      const late = mode === "transition" && t >= SWAP ? sample(LATE, n) : 0;
      ripple(intro, front - 1.6, -1, 0, 0);
      ripple(done, front - 1.6, -1, late, intro.chars.length);
      ripple(sub, front, 1, 0, 0);

      iconBox.style.scale = String(sample(GROW, n));
      const turn = mode === "transition" ? sample(SPIN, n) : 0;
      const dip = mode === "transition" ? sample(SPIN_Y, n) : 0;
      spin.style.transform = "translateY(" + dip + "px) rotate(" + (3 + turn) + "deg)";

      if (outro && n > WIPE[0][0]) {
        const level = sample(WIPE, n, 1);
        const amp = sample(WIPE, n, 2);
        const points = WAVE.map(function (w, j) {
          const px = (4 + 35 * j) * width / 1054;
          const edge = Math.min(HEIGHT + 60, level + w * amp - 28);
          return [px, bottom ? HEIGHT - edge : edge];
        });
        const far = bottom ? HEIGHT + 400 : -400;
        const first = points[0][1];
        const end = points[points.length - 1][1];
        const path = [[-200, far], [width + 200, far], [width + 200, end]].concat(points.slice().reverse(), [[-200, first]]);
        wipe.style.clipPath = "polygon(" + path.map(function (p) { return p[0] + "px " + p[1] + "px"; }).join(",") + ")";
        wipe.style.visibility = n >= 163 ? "hidden" : "visible";
      } else {
        wipe.style.clipPath = "none";
        wipe.style.visibility = "visible";
      }
    }

    const state = { t: 0 };
    const tl = gsap.timeline({ paused: true });
    tl.fromTo(state, { t: 0 }, {
      t: ctx.duration,
      duration: ctx.duration,
      ease: "none",
      onUpdate: function () { render(state.t); }
    }, 0);
    render(0);

    window.__timelines = window.__timelines || {};
    window.__timelines["main"] = tl;
  }

  if (document.fonts && document.fonts.load) {
    document.fonts.load('700 64px "Minecraft"').then(build, build);
  } else {
    build();
  }
})();
