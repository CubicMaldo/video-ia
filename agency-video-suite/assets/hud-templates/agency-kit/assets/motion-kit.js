(() => {
  /* Agency Motion Kit v4 (window.AM)
   * Primitivas deterministas para GSAP + HyperFrames (compatibles con seek frame a frame).
   * Curvas medidas sobre @tempolabb / @bezier_lab / @eth.motion / @itswylvo / candela-promo.
   */
  const cubic = (x1, y1, x2, y2) => (x) => {
    if (x <= 0) return 0;
    if (x >= 1) return 1;
    const f = (a, b, t) => 3 * a * t * (1 - t) ** 2 + 3 * b * t * t * (1 - t) + t ** 3;
    let lo = 0;
    let hi = 1;
    for (let i = 0; i < 28; i++) {
      const m = (lo + hi) * 0.5;
      if (f(x1, x2, m) < x) lo = m;
      else hi = m;
    }
    return f(y1, y2, lo);
  };

  const quad = (p0, c, p1, k) => [
    (1 - k) ** 2 * p0[0] + 2 * k * (1 - k) * c[0] + k * k * p1[0],
    (1 - k) ** 2 * p0[1] + 2 * k * (1 - k) * c[1] + k * k * p1[1],
  ];

  const nodes = (sel) => (typeof sel === "string" ? [...document.querySelectorAll(sel)] : Array.isArray(sel) ? sel : [sel]);
  const node = (sel) => (typeof sel === "string" ? document.querySelector(sel) : sel);
  const clamp01 = (v) => Math.min(1, Math.max(0, v));
  const token = (el, name, fallback) => getComputedStyle(el).getPropertyValue(name).trim() || fallback;

  const spring = ({ stiffness = 170, damping = 22, mass = 1 } = {}) => {
    const w = Math.sqrt(stiffness / mass);
    const z = Math.min(0.9999, damping / (2 * Math.sqrt(stiffness * mass)));
    const wd = w * Math.sqrt(1 - z * z);
    const settle = Math.log(1000) / (z * w);
    const raw = (t) => 1 - Math.exp(-z * w * t) * (Math.cos(wd * t) + ((z * w) / wd) * Math.sin(wd * t));
    const rest = 1 - raw(settle);
    const fn = (p) => (p <= 0 ? 0 : p >= 1 ? 1 : raw(p * settle) + rest * p);
    fn.duration = settle;
    return fn;
  };

  const atTime = (tl, t, read) => {
    const back = tl.time();
    tl.time(t, true);
    const out = read();
    tl.time(back, true);
    return out;
  };

  const hostOf = (el) => {
    let p = el.parentElement;
    while (p !== document.body && getComputedStyle(p).position === "static") p = p.parentElement;
    return p;
  };

  const boxIn = (el, host) => {
    const h = host.getBoundingClientRect();
    const r = el.getBoundingClientRect();
    const k = h.width / host.offsetWidth || 1;
    return { x: (r.left - h.left) / k - host.clientLeft, y: (r.top - h.top) / k - host.clientTop, w: r.width / k, h: r.height / k };
  };

  const radiusOf = (el) => Math.min(parseFloat(getComputedStyle(el).borderTopLeftRadius) || 0, el.offsetHeight / 2);

  const routes = new WeakMap();
  const route = (tl, el, leg) => {
    const legs = routes.get(el) ?? [];
    routes.set(el, legs);
    legs.push(leg);
    legs.sort((a, b) => a.at - b.at);
    const draw = () => {
      const t = tl.time();
      const cur = legs.findLast((l) => l.at <= t) ?? legs[0];
      cur.draw(clamp01((t - cur.at) / cur.duration));
    };
    draw();
    tl.to({ p: 0 }, { p: 1, duration: leg.duration, ease: "none", onUpdate: draw }, leg.at);
  };

  const SVG = "http://www.w3.org/2000/svg";
  const svgNode = (tag, attrs, parent) => {
    const el = document.createElementNS(SVG, tag);
    for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, v);
    parent.append(el);
    return el;
  };
  const span = (cls, text = "") => {
    const el = document.createElement("span");
    el.className = cls;
    el.textContent = text;
    return el;
  };

  const ease = {
    expo: cubic(0.0, 0.8, 0.18, 1.0),
    whip: cubic(0.79, 0.0, 0.19, 0.99),
    travel: cubic(0.6, 0.0, 0.2, 1.0),
    settle: cubic(0.16, 1.0, 0.3, 1.0),
    spring: spring(),
  };

  const AM = {
    ease,
    cubic,
    quad,
    spring,

    ready: () => Promise.all([...document.fonts].map((f) => f.load())),

    ensureFilters() {
      return (
        document.querySelector("#am-filters") ??
        svgNode("svg", { id: "am-filters", width: 0, height: 0, "aria-hidden": "true", "data-layout-ignore": "", style: "position:absolute" }, document.body)
      );
    },

    directionalBlur(tl, sel, at, o = {}) {
      const defs = AM.ensureFilters();
      const id = `am-dblur-${defs.childElementCount}`;
      const dev = (v) => (o.axis === "y" ? `0 ${v}` : `${v} 0`);
      const from = o.from ?? 28;
      const to = o.to ?? 0;
      const dur = o.duration ?? 0.3;
      const filter = svgNode("filter", { id, x: "-25%", y: "-25%", width: "150%", height: "150%", "color-interpolation-filters": "sRGB" }, defs);
      const fe = svgNode("feGaussianBlur", { stdDeviation: dev(from) }, filter);
      tl.set(sel, { filter: `url(#${id})` }, at);
      tl.fromTo(fe, { attr: { stdDeviation: dev(from) } }, { attr: { stdDeviation: dev(to) }, duration: dur, ease: o.ease ?? ease.expo, immediateRender: false }, at);
      if (!to) tl.set(sel, { filter: "none" }, at + dur);
      return at + dur;
    },

    blurWords(tl, sel, at, o = {}) {
      return tl.fromTo(
        sel,
        { opacity: 0, y: o.y ?? 22, filter: `blur(${o.blur ?? 10}px)` },
        {
          opacity: 1,
          y: 0,
          filter: "blur(0px)",
          duration: o.duration ?? 0.34,
          stagger: o.stagger ?? 0.055,
          ease: o.ease ?? ease.expo,
          immediateRender: o.immediateRender ?? true,
        },
        at,
      );
    },

    maskSlide(tl, sel, at, o = {}) {
      return tl.fromTo(
        sel,
        { y: o.fromY ?? "110%", opacity: o.opacity ?? 1 },
        {
          y: "0%",
          opacity: 1,
          duration: o.duration ?? 0.42,
          stagger: o.stagger ?? 0.05,
          ease: o.ease ?? ease.expo,
        },
        at,
      );
    },

    polarityFlip(tl, hideSel, showSel, at, o = {}) {
      tl.set(hideSel, { autoAlpha: 0 }, at);
      tl.set(showSel, { autoAlpha: 1 }, at);
      if (o.onFlip) tl.call(o.onFlip, [], at);
      return at;
    },

    cameraMove(tl, sel, from, to, at, o = {}) {
      if (o.sheen) AM.lightSweep(tl, sel, at, { duration: o.duration ?? 1.8, ease: o.ease, reverse: (to.rotateY ?? 0) < (from.rotateY ?? 0) });
      return tl.fromTo(
        sel,
        from,
        { ...to, duration: o.duration ?? 1.8, ease: o.ease ?? ease.expo, immediateRender: o.immediateRender ?? true },
        at,
      );
    },

    lightSweep(tl, hostSel, at, o = {}) {
      const host = node(hostSel);
      let sheen = host.querySelector(":scope > .am-sheen");
      if (!sheen) {
        sheen = span("am-sheen");
        sheen.setAttribute("data-layout-ignore", "");
        host.append(sheen);
      }
      const from = o.reverse ? 100 : -100;
      const dur = o.duration ?? 1.1;
      tl.fromTo(sheen, { xPercent: from, opacity: o.opacity ?? 1 }, { xPercent: -from, duration: dur, ease: o.ease ?? ease.travel }, at);
      return at + dur;
    },

    parallaxLayer(tl, sel, depth, at, o = {}) {
      return tl.to(sel, { x: (o.x ?? -160) * depth, y: (o.y ?? 0) * depth, duration: o.duration ?? 2, ease: o.ease ?? "sine.inOut" }, at);
    },

    rackFocus(tl, focusSel, blurSel, at, o = {}) {
      const vars = { duration: o.duration ?? 0.55, ease: o.ease ?? ease.travel };
      tl.to(focusSel, { filter: "blur(0px)", ...vars }, at);
      tl.to(blurSel, { filter: `blur(${o.blur ?? 10}px)`, ...vars }, at);
      return at + vars.duration;
    },

    cameraWhip(tl, outSel, inSel, at, o = {}) {
      const dur = o.duration ?? 0.42;
      const dist = o.dist ?? 200;
      const blur = o.blur ?? 28;
      const axis = o.dir === "y" ? "y" : "x";
      const half = dur * 0.46;
      const inAt = at + half * 0.65;
      tl.to(outSel, { [axis]: -dist, autoAlpha: 0, duration: half, ease: "power3.in" }, at);
      AM.directionalBlur(tl, outSel, at, { axis, from: 0, to: blur, duration: half, ease: "power3.in" });
      tl.set(inSel, { visibility: "inherit" }, inAt);
      tl.fromTo(inSel, { [axis]: dist, opacity: 0 }, { [axis]: 0, opacity: 1, duration: dur * 0.64, ease: ease.expo }, inAt);
      AM.directionalBlur(tl, inSel, inAt, { axis, from: blur, duration: dur * 0.64 });
      return at + half;
    },

    matchCut(tl, outSel, inSel, at, o = {}) {
      const dur = o.duration ?? 0.48;
      const blur = o.blur ?? 10;
      tl.to(outSel, { scale: o.scaleTo ?? 1.24, autoAlpha: 0, filter: `blur(${blur}px)`, duration: dur * 0.45, ease: "power3.in" }, at);
      tl.set(inSel, { visibility: "inherit" }, at + dur * 0.35);
      tl.fromTo(
        inSel,
        { scale: o.scaleFrom ?? 0.86, opacity: 0, filter: `blur(${blur}px)` },
        { scale: 1, opacity: 1, filter: "blur(0px)", duration: dur * 0.65, ease: ease.expo },
        at + dur * 0.35,
      );
      return at + dur * 0.45;
    },

    steppedBox(tl, sel, at, o = {}) {
      const fromClip = o.from ?? "inset(50% 50% 50% 50% round 24px)";
      const toClip = o.to ?? "inset(0% 0% 0% 0% round 24px)";
      return tl.fromTo(
        sel,
        { clipPath: fromClip, opacity: 0.4 },
        { clipPath: toClip, opacity: 1, duration: o.duration ?? 0.42, ease: ease.expo },
        at,
      );
    },

    arcTravel(tl, sel, p0, ctrl, p1, at, o = {}) {
      const el = node(sel);
      const duration = o.duration ?? 0.62;
      const fn = o.ease ?? ease.travel;
      const d0 = o.fromD ?? 40;
      const d1 = o.toD ?? d0;
      const draw = (p) => {
        const k = fn(p);
        const [x, y] = quad(p0, ctrl, p1, k);
        const d = d0 + (d1 - d0) * k;
        gsap.set(el, { x: x - d * 0.5, y: y - d * 0.5, width: d, height: d });
      };
      route(tl, el, { at, duration, draw });
      if (o.show !== false) tl.set(el, { opacity: 1, visibility: "inherit" }, at);
      return at + duration;
    },

    cursorArc(tl, cursorSel, from, to, at, o = {}) {
      const el = node(cursorSel);
      const duration = o.duration ?? 0.52;
      const press = at + duration + 0.04;
      const aim = o.aim ?? [0.5, 0.5];
      const dest = Array.isArray(to) ? null : node(to);
      const pointFor = (ref) => {
        const host = hostOf(ref);
        if (host === hostOf(dest) && ref !== el) return [dest.offsetLeft + dest.offsetWidth * aim[0], dest.offsetTop + dest.offsetHeight * aim[1]];
        const b = boxIn(dest, host);
        return [b.x + b.w * aim[0], b.y + b.h * aim[1]];
      };
      const ripple = o.ripple && node(o.ripple);
      const hit = dest && atTime(tl, press, () => ({ tip: pointFor(el), ripple: ripple && pointFor(ripple) }));
      const end = hit ? [hit.tip[0] - 7, hit.tip[1] - 5] : to;
      const start = from ?? routes.get(el).at(-1).end;
      const ctrl = [(start[0] + end[0]) * 0.5, Math.min(start[1], end[1]) + (o.arcLift ?? -70)];
      route(tl, el, {
        at,
        duration,
        end,
        draw: (p) => {
          const [x, y] = quad(start, ctrl, end, ease.expo(p));
          gsap.set(el, { x, y });
        },
      });
      tl.set(el, { opacity: 0 }, 0);
      tl.to(el, { opacity: 1, duration: 0.14, ease: "power2.out" }, at);
      tl.to(el, { scale: 0.86, duration: 0.08, ease: "power2.in" }, press);
      tl.to(el, { scale: 1.0, duration: 0.18, ease: ease.expo }, press + 0.08);
      const target = o.target ?? dest;
      if (target) {
        tl.to(target, { scale: 0.94, duration: 0.08, ease: "power2.in" }, press);
        tl.to(target, { scale: 1.0, duration: 0.24, ease: ease.expo }, press + 0.08);
      }
      if (ripple) {
        const pos = { x: o.rippleX ?? hit?.ripple[0] ?? 0, y: o.rippleY ?? hit?.ripple[1] ?? 0 };
        tl.fromTo(
          ripple,
          { ...pos, scale: 0.28, opacity: 0.85 },
          { ...pos, scale: o.rippleScale ?? 2.6, opacity: 0, duration: 0.56, ease: "power2.out", immediateRender: false },
          press,
        );
      }
      if (o.exit !== false) tl.to(el, { opacity: 0, duration: 0.2, ease: "power2.in" }, press + 0.34);
      return press;
    },

    morphPill(tl, btnSel, toState, at, o = {}) {
      const btn = node(btnSel);
      const dur = o.duration ?? 0.3;
      const out = dur * 0.36;
      const labelIn = toState.labelIn && node(toState.labelIn);
      const labelOut = toState.labelOut && node(toState.labelOut);
      const shown = toState.displayIn ?? "inline-flex";
      const props = { duration: dur, ease: o.ease ?? ease.expo };
      if (toState.bg) props.backgroundColor = toState.bg;
      if (toState.color) props.color = toState.color;
      if (toState.width === "auto") {
        const keep = [btn.style.width, labelIn.style.display, labelOut.style.display];
        [btn.style.width, labelIn.style.display, labelOut.style.display] = ["auto", shown, "none"];
        props.width = btn.offsetWidth;
        [btn.style.width, labelIn.style.display, labelOut.style.display] = keep;
      } else if (toState.width !== undefined) props.width = toState.width;
      if (toState.radius !== undefined) {
        btn.style.borderRadius = `${radiusOf(btn)}px`;
        props.borderRadius = Math.min(parseFloat(toState.radius), btn.offsetHeight / 2);
      }
      const { width, ...skin } = props;
      tl.to(btn, skin, at);
      if (width !== undefined) {
        const wait = labelOut && parseFloat(width) < btn.offsetWidth ? out * 0.7 : 0;
        tl.to(btn, { width, duration: dur - wait, ease: props.ease }, at + wait);
      }
      if (labelOut) {
        tl.to(labelOut, { opacity: 0, y: -10, filter: "blur(4px)", duration: out, ease: "power2.in" }, at);
        tl.set(labelOut, { display: "none" }, at + out);
      }
      if (labelIn) {
        tl.set(labelIn, { display: shown }, at + out);
        tl.fromTo(
          labelIn,
          { opacity: 0, y: 10, filter: "blur(4px)" },
          { opacity: 1, y: 0, filter: "blur(0px)", duration: dur * 0.72, ease: ease.expo },
          at + out,
        );
      }
      return at + Math.max(dur, labelIn ? out + dur * 0.72 : 0);
    },

    segSwitch(tl, thumbSel, xTo, at, o = {}) {
      const thumb = node(thumbSel);
      const dur = o.duration ?? 0.3;
      const pick = (opt) => (typeof opt === "number" ? thumb.parentElement.querySelectorAll(".am-seg__opt")[opt] : opt && node(opt));
      const active = pick(o.activeOpt);
      const prev = pick(o.prevOpt);
      const box = xTo == null ? { x: active.offsetLeft - thumb.offsetLeft, width: active.offsetWidth } : { x: xTo };
      tl.to(thumb, { ...box, duration: dur, ease: o.ease ?? ease.expo }, at);
      if (prev) tl.to(prev, { color: o.dimColor ?? token(prev, "--k-dim", "#b3aca2"), duration: 0.16 }, at);
      if (active) tl.to(active, { color: o.activeColor ?? token(active, "--k-ink", "#161513"), duration: 0.16 }, at + 0.06);
      if (o.outSel && o.inSel) {
        tl.to(o.outSel, { autoAlpha: 0, y: -12, filter: "blur(6px)", duration: 0.14, ease: "power2.in" }, at);
        tl.set(o.inSel, { visibility: "inherit" }, at + 0.12);
        tl.fromTo(
          o.inSel,
          { opacity: 0, y: 14, filter: "blur(6px)" },
          { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.28, ease: ease.expo },
          at + 0.12,
        );
      }
      return at + dur;
    },

    sharedMorph(tl, fromSel, toSel, at, o = {}) {
      const from = node(fromSel);
      const to = node(toSel);
      const body = to.firstElementChild;
      const dur = o.duration ?? 0.62;
      const move = { duration: dur, ease: o.ease ?? ease.travel, immediateRender: false };
      const look = (el) => ({ borderRadius: radiusOf(el), backgroundColor: getComputedStyle(el).backgroundColor });
      const [a, b, size] = atTime(tl, at, () => [
        { ...boxIn(from, hostOf(to)), ...look(from) },
        { x: to.offsetLeft, y: to.offsetTop, w: to.offsetWidth, h: to.offsetHeight, ...look(to) },
        { width: body.offsetWidth, height: body.offsetHeight },
      ]);
      gsap.set(body, { ...size, transformOrigin: "0 0" });
      tl.set(to, { visibility: "inherit" }, at);
      tl.fromTo(
        to,
        { x: a.x - b.x, y: a.y - b.y, width: a.w, height: a.h, borderRadius: a.borderRadius, backgroundColor: a.backgroundColor },
        { x: 0, y: 0, width: b.w, height: b.h, borderRadius: b.borderRadius, backgroundColor: b.backgroundColor, ...move },
        at,
      );
      tl.fromTo(body, { scale: a.w / b.w }, { scale: 1, ...move }, at);
      tl.set(body, { opacity: 0 }, at);
      tl.fromTo(body, { opacity: 0 }, { opacity: 1, duration: dur * 0.45, ease: "power2.out", immediateRender: false }, at + dur * 0.3);
      tl.set(from, { backgroundColor: "transparent", borderColor: "transparent", boxShadow: "none", zIndex: 60 }, at);
      tl.to(from, { x: `+=${b.x + b.w / 2 - a.x - a.w / 2}`, y: `+=${b.y + b.h / 2 - a.y - a.h / 2}`, ...move }, at);
      tl.to(from, { autoAlpha: 0, duration: dur * 0.28, ease: "power2.in" }, at);
      return at + dur;
    },

    odometer(tl, sel, value, at, o = {}) {
      const el = node(sel);
      const from = o.from ?? 0;
      const dur = o.duration ?? 1.2;
      const text = (o.format ?? ((v) => v.toLocaleString("es-ES", { useGrouping: "always" })))(value);
      const strips = [];
      let place = 10 ** (text.match(/\d/g).length - 1);
      el.textContent = "";
      el.classList.add("am-odo");
      for (const ch of text) {
        if (!/\d/.test(ch)) {
          const sep = span("am-odo__sep", ch);
          el.append(sep);
          if (strips.length && from < place * 10) tl.fromTo(sep, { opacity: 0 }, { opacity: 1, duration: dur * 0.3, ease: "power2.out" }, at + dur * 0.3);
          continue;
        }
        const start = Math.floor(from / place);
        const turns = Math.floor(value / place) - start;
        const steps = Math.abs(turns) > 20 ? 20 + (Math.abs(turns) % 10) : Math.abs(turns);
        const col = span("am-odo__col");
        const strip = span("am-odo__strip");
        for (let i = 0; i <= steps; i++) strip.append(span("am-odo__d", (((start + Math.sign(turns) * i) % 10) + 10) % 10));
        if (from < place && place > 1) strip.firstChild.textContent = "";
        [...strip.children].slice(0, -1).forEach((d) => d.setAttribute("data-layout-ignore", ""));
        col.append(strip);
        el.append(col);
        strips.unshift(strip);
        const delay = (o.stagger ?? 0.06) * Math.log10(place);
        tl.fromTo(strip, { yPercent: 0 }, { yPercent: (-100 * steps) / (steps + 1), duration: dur, ease: o.ease ?? ease.travel }, at + delay);
        place /= 10;
      }
      const end = at + dur + (o.stagger ?? 0.06) * (strips.length - 1);
      const blur = o.blur ?? 5;
      const fast = strips.filter((s) => s.childElementCount > 9);
      if (blur && fast.length) {
        AM.directionalBlur(tl, fast, at, { axis: "y", from: 0, to: blur, duration: dur * 0.4, ease: "power2.in" });
        AM.directionalBlur(tl, fast, at + dur * 0.4, { axis: "y", from: blur, duration: dur * 0.4, ease: "power2.out" });
      }
      return end;
    },

    pillSwap(tl, pillSel, words, at, o = {}) {
      const pill = node(pillSel);
      const every = o.every ?? 0.9;
      const dur = o.duration ?? 0.42;
      const roll = { duration: dur, ease: o.ease ?? ease.expo };
      const list = words.map((w) => span("am-pillswap__w", w));
      pill.classList.add("am-pillswap");
      pill.replaceChildren(...list);
      const widths = list.map((w) => w.offsetWidth + 1);
      list.forEach((w, i) => (w.style.width = `${widths[i]}px`));
      pill.style.width = `${widths[0]}px`;
      for (let i = 1; i < list.length; i++) {
        const t = at + (i - 1) * every;
        tl.to(list[i - 1], { yPercent: -105, ...roll }, t);
        tl.fromTo(list[i], { yPercent: 105 }, { yPercent: 0, ...roll }, t);
        AM.directionalBlur(tl, [list[i - 1], list[i]], t, { axis: "y", from: o.blur ?? 9, duration: dur * 0.7 });
        tl.to(pill, { width: widths[i], duration: ease.spring.duration, ease: ease.spring }, t);
      }
      return at + (list.length - 2) * every + dur;
    },

    typeCaret(tl, sel, text, at, o = {}) {
      const el = node(sel);
      const cps = o.cps ?? 18;
      const hold = o.hold ?? 0.8;
      const caret = span("am-caret");
      const chars = [...text].map((c) => span("am-type__c", c));
      el.classList.add("am-type");
      el.replaceChildren(...chars, caret);
      const blink = (from, to) => {
        for (let t = from + 0.4, on = 0; t < to; t += 0.4, on = 1 - on) tl.set(caret, { opacity: on }, t);
      };
      let t = at + (o.lead ?? 0);
      tl.set(caret, { opacity: 1 }, at);
      blink(at, t);
      tl.set(caret, { opacity: 1 }, t);
      chars.forEach((c, i) => {
        tl.set(c, { display: "inline" }, t);
        t += (1 + 0.35 * Math.sin(i * 2.4 + (o.seed ?? 1))) / cps;
      });
      blink(t, t + hold);
      if (o.handoff) AM.sharedMorph(tl, caret, o.handoff, t + hold, o.morph);
      else if (!o.keep) tl.set(caret, { opacity: 0 }, t + hold);
      return t + hold;
    },

    trimConnect(tl, svgSel, fromSel, toSel, at, o = {}) {
      const svg = node(svgSel);
      const host = hostOf(svg);
      const down = o.dir === "y";
      const dur = o.duration ?? 0.7;
      const gap = o.stagger ?? 0.09;
      const sources = nodes(fromSel);
      const boxes = atTime(tl, at, () => [...sources, node(toSel)].map((el) => boxIn(el, host)));
      const end = boxes.pop();
      boxes.forEach((b, i) => {
        const [x0, y0] = down ? [b.x + b.w / 2, b.y + b.h] : [b.x + b.w, b.y + b.h / 2];
        const [x1, y1] = down ? [end.x + end.w / 2, end.y] : [end.x, end.y + end.h / 2];
        const [mx, my] = [(x0 + x1) / 2, (y0 + y1) / 2];
        const d = down ? `M${x0} ${y0}C${x0} ${my} ${x1} ${my} ${x1} ${y1}` : `M${x0} ${y0}C${mx} ${y0} ${mx} ${y1} ${x1} ${y1}`;
        const path = svgNode("path", { d, pathLength: 100, "stroke-dasharray": "100 100", "stroke-dashoffset": 100, opacity: 0 }, svg);
        const t = at + i * gap;
        tl.set(path, { attr: { opacity: 1 } }, t);
        tl.fromTo(path, { attr: { "stroke-dashoffset": 100 } }, { attr: { "stroke-dashoffset": 0 }, duration: dur, ease: o.ease ?? ease.travel }, t);
      });
      return at + (boxes.length - 1) * gap + dur;
    },

    toast(tl, sel, at, o = {}) {
      const y = (o.from === "bottom" ? 1 : -1) * (o.dist ?? 110);
      const fn = o.ease ?? ease.spring;
      const dur = o.duration ?? fn.duration ?? 0.6;
      tl.fromTo(sel, { y, scale: 0.95 }, { y: 0, scale: 1, duration: dur, ease: fn }, at);
      tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.16, ease: "power2.out" }, at);
      AM.directionalBlur(tl, sel, at, { axis: "y", from: o.blur ?? 10, duration: 0.26 });
      if (o.hold === false) return at + dur;
      const out = at + dur + (o.hold ?? 1.4);
      tl.to(sel, { y: y * 0.6, scale: 0.97, opacity: 0, duration: 0.24, ease: "power3.in" }, out);
      return out + 0.24;
    },

    focusLoupe(tl, loupeSel, sourceSel, stops, at, o = {}) {
      const loupe = node(loupeSel);
      const source = node(sourceSel);
      const zoom = o.zoom ?? 2.2;
      const travel = o.duration ?? 0.7;
      const hold = o.hold ?? 0.7;
      const { src, points } = atTime(tl, at, () => ({
        src: boxIn(source, hostOf(loupe)),
        points: stops.map((s) => {
          if (Array.isArray(s)) return s;
          const b = boxIn(node(s), source);
          return [b.x + b.w / 2, b.y + b.h / 2];
        }),
      }));
      const lens = span("am-loupe__lens");
      const view = source.cloneNode(true);
      const size = { width: source.offsetWidth, height: source.offsetHeight };
      lens.append(view);
      loupe.replaceChildren(lens);
      loupe.setAttribute("data-layout-ignore", "");
      const inherit = getComputedStyle(source);
      for (const p of ["color", "fontFamily", "fontSize", "fontWeight", "fontStretch", "letterSpacing", "lineHeight", "textAlign"]) view.style[p] = inherit[p];
      gsap.set(view, { position: "absolute", left: 0, top: 0, right: "auto", bottom: "auto", margin: 0, ...size, scale: zoom, transformOrigin: "0 0", visibility: "inherit" });
      const r = lens.clientWidth / 2;
      const place = ([x, y]) => [
        { x: src.x + x, y: src.y + y },
        { x: r - x * zoom, y: r - y * zoom },
      ];
      const [l0, v0] = place(points[0]);
      tl.fromTo(loupe, { ...l0, scale: 0.6 }, { ...l0, scale: 1, duration: ease.spring.duration, ease: ease.spring }, at);
      tl.fromTo(loupe, { opacity: 0 }, { opacity: 1, duration: 0.16, ease: "power2.out" }, at);
      gsap.set(view, v0);
      let t = at + ease.spring.duration;
      for (const p of points.slice(1)) {
        const [l, v] = place(p);
        tl.to(loupe, { ...l, duration: travel, ease: o.ease ?? ease.travel }, t);
        tl.to(view, { ...v, duration: travel, ease: o.ease ?? ease.travel }, t);
        t += travel + hold;
      }
      if (o.exit !== false) tl.to(loupe, { opacity: 0, scale: 0.8, duration: 0.22, ease: "power2.in" }, t);
      return o.exit === false ? t : t + 0.22;
    },

    waveform(tl, barsSel, at, dur, o = {}) {
      const list = nodes(barsSel);
      const seed = o.seed ?? 1.7;
      const min = o.min ?? 0.18;
      const max = o.max ?? 1.0;
      const speed = o.speed ?? 7.5;
      const s = { t: 0 };
      const draw = (t) => {
        for (let i = 0; i < list.length; i++) {
          const wave =
            0.5 +
            0.3 * Math.sin(t * speed + i * 0.72 + seed) +
            0.2 * Math.sin(t * (speed * 1.63) - i * 1.15 + seed * 2.1);
          const sc = min + (max - min) * Math.min(1, Math.max(0, wave));
          list[i].style.transform = `scaleY(${sc.toFixed(3)})`;
        }
      };
      draw(0);
      return tl.fromTo(s, { t: 0 }, { t: dur, duration: dur, ease: "none", onUpdate: () => draw(s.t), immediateRender: false }, at);
    },

    scrubber(tl, fillsSel, durs, o = {}) {
      const fills = nodes(fillsSel);
      let cursor = 0;
      for (let i = 0; i < fills.length && i < durs.length; i++) {
        tl.fromTo(fills[i], { scaleX: 0 }, { scaleX: 1, duration: durs[i], ease: "none" }, cursor);
        if (o.labelEl && o.labels && o.labels[i]) {
          const lbl = node(o.labelEl);
          const txt = o.labels[i];
          tl.set(lbl, { textContent: txt }, cursor);
        }
        cursor += durs[i];
      }
      return cursor;
    },

    breathe(tl, sel, at, dur, o = {}) {
      const amp = o.amp ?? 0.025;
      const y = o.y ?? -8;
      const half = dur * 0.5;
      tl.to(sel, { scale: 1 + amp, y, duration: half, ease: "sine.inOut" }, at);
      return tl.to(sel, { scale: 1, y: 0, duration: half, ease: "sine.inOut" }, at + half);
    },
    sceneCamera(tl, layersSel, at, duration, o = {}) {
      const settle = Math.min(o.settle ?? 1.3, duration);
      for (const layer of nodes(layersSel)) {
        const depth = 1 + Number(layer.dataset.z ?? 0);
        const from = { scale: (o.from ?? 1.12) ** depth, y: (o.y ?? 50) * depth };
        tl.fromTo(layer, from, { scale: 1, y: 0, duration: settle, ease: ease.travel }, at);
        tl.to(layer, { scale: (o.creep ?? 1.04) ** depth, y: (o.driftY ?? -12) * depth, duration: duration - settle, ease: "none" }, at + settle);
      }
      return at + duration;
    },

    landOn(tl, sel, at, o = {}) {
      const fall = o.fall ?? 0.38;
      tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.01 }, at - fall);
      tl.fromTo(sel, { y: -(o.height ?? 1920) }, { y: 0, duration: fall, ease: "power2.in" }, at - fall);
      tl.to(sel, { y: -(o.bounce ?? 16), duration: 0.09, ease: "power2.out" }, at);
      tl.to(sel, { y: 0, duration: 0.14, ease: "power2.in" }, at + 0.09);
      return at;
    },

    sayWords(tl, sel, words, o = {}) {
      const list = nodes(sel);
      if (words.length !== list.length) throw new Error(`sayWords ${sel}: ${list.length} palabras y ${words.length} tiempos`);
      const duration = o.duration ?? 0.5;
      const times = words.map((w) => (w.start ?? w) + (o.offset ?? 0));
      list.forEach((word, i) => {
        tl.fromTo(
          word,
          { opacity: 0, scale: o.pop ?? 0.86, filter: `blur(${o.blur ?? 8}px)` },
          { opacity: 1, scale: 1, filter: "blur(0px)", duration, ease: ease.expo },
          times[i],
        );
      });
      return Math.max(...times) + duration;
    },

    cutoutLight(tl, sel, at, o = {}) {
      const duration = o.duration ?? 2.4;
      for (const cutout of nodes(sel)) {
        let light = cutout.querySelector(":scope > .am-cutout__light");
        if (!light) {
          light = span("am-cutout__light");
          light.setAttribute("data-layout-ignore", "");
          cutout.append(light);
        }
        const mask = `url("${cutout.querySelector("img").getAttribute("src")}")`;
        light.style.webkitMaskImage = mask;
        light.style.maskImage = mask;
        tl.fromTo(light, { backgroundPosition: "100% 0%" }, { backgroundPosition: "0% 0%", duration, ease: "sine.inOut" }, at);
      }
      return at + duration;
    },
  };

  window.AM = AM;
})();
