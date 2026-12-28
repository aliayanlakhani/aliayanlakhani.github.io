/* Hand-written canvas diagrams. No libraries.
   Each <canvas data-diagram="name"> gets an animation; animations pause when off-screen
   and render a single static frame if the user prefers reduced motion. */
(() => {
  let INK, MUTED, LINE, ACCENT, HOT, GOOD, ARGB, TH = {};
  function applyTheme() {
    const cs = getComputedStyle(document.documentElement), v = (n) => cs.getPropertyValue(n).trim();
    INK = v("--ink"); MUTED = v("--muted"); LINE = v("--line2"); ACCENT = v("--accent"); HOT = v("--hot"); GOOD = ACCENT; ARGB = v("--accent-rgb");
    TH = { solid: v("--c-solid"), grid: v("--c-grid"), dim: v("--c-dim"), box: v("--c-box"), strip: v("--c-strip"), mid: v("--c-mid"),
           onAccent: v("--on-accent"), shadow: v("--c-shadow"), base: v("--c-base").split(",").map(Number), body: v("--c-body").split(",").map(Number) };
  }
  applyTheme();
  const A = (a) => `rgba(${ARGB},${a})`;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const mono = (s) => `${(s * 1.2).toFixed(1)}px "JetBrains Mono", ui-monospace, monospace`;

  function setup(cv) {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    const r = cv.getBoundingClientRect();
    cv.width = r.width * dpr; cv.height = r.height * dpr;
    const c = cv.getContext("2d"); c.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { c, w: r.width, h: r.height };
  }
  const lerp = (a, b, t) => a + (b - a) * t;
  function stressColor(s) { // s in [-1,1] -> blue / white / orange
    const a = Math.min(1, Math.abs(s));
    const [r, g, b] = s < 0 ? ARGB.split(",").map(Number) : [230, 120, 50];
    return `rgb(${lerp(TH.base[0], r, a) | 0},${lerp(TH.base[1], g, a) | 0},${lerp(TH.base[2], b, a) | 0})`;
  }
  function axes(c, x, y, w, h, xl, yl) {
    c.strokeStyle = MUTED; c.lineWidth = 1; c.beginPath();
    c.moveTo(x, y); c.lineTo(x, y + h); c.lineTo(x + w, y + h); c.stroke();
    c.fillStyle = MUTED; c.font = mono(10);
    c.fillText(yl, x + 4, y + 10); c.textAlign = "right"; c.fillText(xl, x + w, y + h - 6); c.textAlign = "left";
  }
  function readout(c, x, y, rows) {
    c.font = mono(10.5);
    rows.forEach(([k, v], i) => { c.fillStyle = MUTED; c.fillText(k, x, y + i * 17); c.fillStyle = INK; c.fillText(v, x + 112, y + i * 17); });
  }

  /* 1. FE cantilever: Q4 mesh, oscillating tip load, bending stress contour */
  function fem(cv) {
    let g = setup(cv);
    const nx = 24, ny = 4;
    return (t) => {
      const { c, w, h } = g; c.clearRect(0, 0, w, h);
      const x0 = 46, L = w - 120, H = Math.min(46, h * 0.2), y0 = h * 0.42 - H / 2;
      const amp = Math.sin(t * 1.4) * h * 0.2;
      const v = (x) => amp * (x * x * (3 - x)) / 2; // Euler-Bernoulli shape, x in [0,1]
      const slope = (x) => amp * (6 * x - 3 * x * x) / 2 / L;
      const node = (i, j) => { const xi = i / nx, yy = (j / ny - 0.5) * H, th = Math.atan(slope(xi));
        return [x0 + xi * L - yy * Math.sin(th), y0 + H / 2 + yy * Math.cos(th) + v(xi)]; };
      c.fillStyle = TH.solid; c.fillRect(x0 - 14, y0 - 22, 14, H + 44);
      c.strokeStyle = MUTED; for (let k = -2; k < 9; k++) { c.beginPath(); c.moveTo(x0 - 14, y0 - 22 + k * 9); c.lineTo(x0 - 24, y0 - 12 + k * 9); c.stroke(); }
      for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) {
        const p = [node(i, j), node(i + 1, j), node(i + 1, j + 1), node(i, j + 1)];
        const s = -Math.sign(amp) * (1 - (i + 0.5) / nx) * ((j + 0.5) / ny - 0.5) * 2 * Math.min(1, Math.abs(amp) / (h * 0.2)) * 1.6;
        c.beginPath(); p.forEach(([a, b], k) => k ? c.lineTo(a, b) : c.moveTo(a, b)); c.closePath();
        c.fillStyle = stressColor(s); c.fill(); c.strokeStyle = TH.shadow; c.lineWidth = .6; c.stroke();
      }
      const [tx, ty] = node(nx, ny / 2);
      c.strokeStyle = HOT; c.lineWidth = 2; c.beginPath(); c.moveTo(tx + 26, ty - Math.sign(amp || 1) * 34); c.lineTo(tx + 26, ty); c.stroke();
      c.fillStyle = HOT; c.beginPath(); c.moveTo(tx + 21, ty - Math.sign(amp || 1) * 8); c.lineTo(tx + 31, ty - Math.sign(amp || 1) * 8); c.lineTo(tx + 26, ty); c.fill();
      c.fillStyle = HOT; c.font = mono(10.5); c.fillText("P(t)", tx + 32, ty - Math.sign(amp || 1) * 24);
      const gx = 30, gy = h - 18; c.font = mono(9.5);
      for (let k = 0; k < 9; k++) { c.fillStyle = stressColor(k / 4 - 1); c.fillRect(gx + k * 16, gy - 8, 16, 8); }
      c.fillStyle = MUTED; c.fillText("σxx  −", gx - 2, gy - 12); c.fillText("+", gx + 140, gy - 12);
      readout(c, w - 190, h - 44, [["element", "Q4, 2x2 Gauss"], ["tip defl.", (amp / (h * 0.2) * 1.92).toFixed(2) + " mm"]]);
    };
  }

  /* 2. Monte Carlo UQ: crash distance histogram filling up, live statistics */
  function montecarlo(cv) {
    let g = setup(cv);
    const bins = new Array(44).fill(0), lo = 80, hi = 135, limit = 120;
    let n = 0, sum = 0, sum2 = 0, over = 0;
    const gauss = () => Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random());
    const draw = () => {
      const sig = 280 + 14 * gauss(), t = 2.6 + 0.078 * gauss(), C = 60 + 0.6 * gauss();
      const F = 9.56 * sig * Math.pow(t, 5 / 3) * Math.cbrt(C);
      return 0.5 * 600 * (15 / 3.6) ** 2 / F * 1e3;
    };
    return () => {
      const { c, w, h } = g; c.clearRect(0, 0, w, h);
      if (n < 60000) for (let k = 0; k < 90; k++) { const s = draw(); n++; sum += s; sum2 += s * s; if (s > limit) over++;
        const b = Math.floor((s - lo) / (hi - lo) * bins.length); if (b >= 0 && b < bins.length) bins[b]++; }
      else { bins.fill(0); n = sum = sum2 = over = 0; }
      const px = 36, py = 22, pw = w - 72, ph = h - 70, mx = Math.max(...bins, 1);
      axes(c, px, py, pw, ph, "crush distance [mm]", "samples");
      bins.forEach((v, i) => { const bx = px + i * pw / bins.length, bh = v / mx * (ph - 8), val = lo + (i + .5) * (hi - lo) / bins.length;
        c.fillStyle = val > limit ? HOT : ACCENT; c.globalAlpha = .85; c.fillRect(bx + 1, py + ph - bh, pw / bins.length - 2, bh); });
      c.globalAlpha = 1;
      const lx = px + (limit - lo) / (hi - lo) * pw; c.setLineDash([4, 4]); c.strokeStyle = HOT; c.beginPath(); c.moveTo(lx, py); c.lineTo(lx, py + ph); c.stroke(); c.setLineDash([]);
      c.fillStyle = HOT; c.font = mono(10); c.fillText("stroke limit 120 mm", lx + 6, py + 12);
      for (const v of [80, 100, 120]) { c.fillStyle = MUTED; c.fillText(v, px + (v - lo) / (hi - lo) * pw - 8, py + ph + 14); }
      const m = sum / Math.max(n, 1), sd = Math.sqrt(Math.max(sum2 / Math.max(n, 1) - m * m, 0));
      readout(c, px + 8, h - 16 - 15, [["N", n.toLocaleString("en")], ["mean ± std", `${m.toFixed(1)} ± ${sd.toFixed(1)} mm`]]);
      readout(c, px + pw * .55, h - 16 - 15, [["P(> limit)", n ? (over / n * 100).toFixed(2) + " %" : "–"], ["inputs", "σ0, t, C ~ N"]]);
    };
  }

  /* 3. Pendulum state estimation: truth vs. filter estimate with uncertainty band */
  function estimator(cv) {
    let g = setup(cv);
    let th = 1.2, om = 0, eth = 0.5, P = 0.6, hist = [], step = 0;
    return () => {
      const { c, w, h } = g; c.clearRect(0, 0, w, h);
      for (let k = 0; k < 2; k++) { // physics at 100 Hz, simple filter-like convergence for illustration
        const dt = 0.01; om += (-9.81 * Math.sin(th) - 0.1 * om) * dt; th += om * dt;
        const meas = th + (Math.random() - .5) * 0.05; const K = P / (P + 0.02);
        eth += om * dt; eth += K * (meas - eth) * 0.08; P = Math.max(0.004, P * 0.985 + 1e-4);
        hist.push([th, eth, Math.sqrt(P)]); if (hist.length > 360) hist.shift(); step++;
      }
      if (step > 2400) { th = 1.2; om = 0; eth = 0.4; P = 0.6; hist = []; step = 0; }
      const cx = w * 0.22, cy = 34, l = Math.min(h - 80, w * 0.2);
      c.strokeStyle = MUTED; c.beginPath(); c.moveTo(cx - 40, cy); c.lineTo(cx + 40, cy); c.stroke();
      const bob = (a) => [cx + l * Math.sin(a), cy + l * Math.cos(a)];
      const [ex, ey] = bob(eth); c.strokeStyle = ACCENT; c.setLineDash([3, 3]); c.beginPath(); c.moveTo(cx, cy); c.lineTo(ex, ey); c.stroke(); c.setLineDash([]);
      const [bx, by] = bob(th); c.strokeStyle = INK; c.lineWidth = 2; c.beginPath(); c.moveTo(cx, cy); c.lineTo(bx, by); c.stroke(); c.lineWidth = 1;
      c.fillStyle = INK; c.beginPath(); c.arc(bx, by, 9, 0, 7); c.fill();
      c.fillStyle = HOT; c.fillRect(bx - 4, by - 4, 8, 8);
      c.strokeStyle = ACCENT; c.beginPath(); c.arc(ex, ey, 12, 0, 7); c.stroke();
      c.font = mono(9.5); c.fillStyle = HOT; c.fillText("IMU", bx + 12, by + 4);
      const px = w * 0.44, py = 18, pw = w * 0.52, ph = h - 64;
      axes(c, px, py, pw, ph, "time", "θ [rad]");
      const Y = (a) => py + ph / 2 - a / 1.4 * (ph / 2 - 6), X = (i) => px + i / 360 * pw;
      c.fillStyle = A(.12); c.beginPath();
      hist.forEach(([, e, s], i) => (i ? c.lineTo : c.moveTo).call(c, X(i), Y(e + 2 * s)));
      for (let i = hist.length - 1; i >= 0; i--) c.lineTo(X(i), Y(hist[i][1] - 2 * hist[i][2])); c.fill();
      for (const [idx, col, dash] of [[0, INK, []], [1, ACCENT, [4, 3]]]) {
        c.strokeStyle = col; c.setLineDash(dash); c.lineWidth = 1.5; c.beginPath();
        hist.forEach((p, i) => (i ? c.lineTo : c.moveTo).call(c, X(i), Y(p[idx]))); c.stroke(); c.setLineDash([]); c.lineWidth = 1;
      }
      const last = hist[hist.length - 1] || [0, 0, 0];
      readout(c, 16, h - 31, [["true θ", last[0].toFixed(3) + " rad"], ["estimate", last[1].toFixed(3) + " ± " + (2 * last[2]).toFixed(3)]]);
      c.font = mono(10); c.fillStyle = INK; c.fillText("— truth", px + pw - 130, py + 10); c.fillStyle = ACCENT; c.fillText("- - estimate ±2σ", px + pw - 130, py + 24);
    };
  }

  /* 4. Crash box: progressive folding and force-displacement curve */
  function crash(cv) {
    let g = setup(cv);
    return (t) => {
      const { c, w, h } = g; c.clearRect(0, 0, w, h);
      const cyc = (t % 7) / 5.5, u = Math.min(1, cyc); // crush progress
      const bx = w * 0.12, bw = Math.min(70, w * 0.12), base = h - 30, L0 = h - 80, L = L0 * (1 - 0.7 * u);
      const folds = 9, foldH = L0 / folds, crushed = u * 0.7 * L0, nf = crushed / (foldH * 0.75);
      c.fillStyle = TH.solid; c.fillRect(bx - 20, base, bw + 40, 8);
      const top = base - L;
      c.fillStyle = INK; c.fillRect(bx - 26, top - 14, bw + 52, 12);
      c.fillStyle = HOT; c.font = mono(10); c.fillText("v₀ = 15 km/h", bx - 26, top - 20);
      c.strokeStyle = ACCENT; c.lineWidth = 1.6;
      for (const side of [0, 1]) { c.beginPath(); let y = top; c.moveTo(bx + side * bw, y);
        const full = Math.floor(nf), part = nf - full;
        for (let k = 0; k < full; k++) { const fh = foldH * 0.25; c.lineTo(bx + side * bw + (side ? 1 : -1) * 10, y + fh / 2); c.lineTo(bx + side * bw, y + fh); y += fh; }
        if (part > 0) { const fh = foldH * (1 - 0.75 * part); c.lineTo(bx + side * bw + (side ? 1 : -1) * 10 * part, y + fh / 2); c.lineTo(bx + side * bw, y + fh); y += fh; }
        c.lineTo(bx + side * bw, base); c.stroke(); }
      c.lineWidth = 1;
      const px = w * 0.46, py = 18, pw = w * 0.5, ph = h - 64;
      axes(c, px, py, pw, ph, "displacement", "force");
      const F = (s) => s < 0.04 ? s / 0.04 * 1.0 : 0.55 + 0.12 * Math.sin(s * 2 * Math.PI * 6.5) * Math.exp(-0.3 * s);
      c.strokeStyle = A(.15); c.fillStyle = A(.08); c.beginPath(); c.moveTo(px, py + ph);
      const N = 200; for (let i = 0; i <= N * u; i++) { const s = i / N; c.lineTo(px + s * pw, py + ph - F(s) * (ph - 10)); }
      c.lineTo(px + u * pw, py + ph); c.fill();
      c.strokeStyle = ACCENT; c.lineWidth = 1.8; c.beginPath();
      for (let i = 0; i <= N * u; i++) { const s = i / N; (i ? c.lineTo : c.moveTo).call(c, px + s * pw, py + ph - F(s) * (ph - 10)); } c.stroke(); c.lineWidth = 1;
      const ym = py + ph - 0.55 * (ph - 10); c.setLineDash([4, 4]); c.strokeStyle = HOT; c.beginPath(); c.moveTo(px, ym); c.lineTo(px + pw, ym); c.stroke(); c.setLineDash([]);
      c.font = mono(10); c.setLineDash([4, 4]); c.strokeStyle = HOT; c.beginPath(); c.moveTo(px + pw - 168, py + 8); c.lineTo(px + pw - 146, py + 8); c.stroke(); c.setLineDash([]);
      c.fillStyle = HOT; c.fillText("mean crush force", px + pw - 140, py + 12);
      c.strokeStyle = ACCENT; c.lineWidth = 1.8; c.beginPath(); c.moveTo(px + pw - 168, py + 26); c.lineTo(px + pw - 146, py + 26); c.stroke(); c.lineWidth = 1;
      c.fillStyle = ACCENT; c.fillText("crush force", px + pw - 140, py + 30);
      c.fillStyle = A(.9); c.fillText("absorbed energy", px + 12, py + ph - 8);
      readout(c, 16, h - 6 - 15, [["crush", (u * 100).toFixed(0) + " %"]]);
    };
  }

  /* 5. Computer vision on a factory layout: scanning detector, boxes with confidence */
  function vision(cv) {
    let g = setup(cv);
    const rnd = (s) => { let x = Math.sin(s) * 1e4; return x - Math.floor(x); };
    const items = Array.from({ length: 9 }, (_, i) => ({ x: .06 + (i % 3) * .3 + rnd(i) * .08, y: .12 + Math.floor(i / 3) * .28 + rnd(i + 9) * .05,
      w: .12 + rnd(i + 3) * .08, h: .12 + rnd(i + 5) * .06, r: [0, 90, 180, 270][i % 4], conf: (.86 + rnd(i + 7) * .13).toFixed(2), cls: ["filler", "labeler", "conveyor"][i % 3] }));
    return (t) => {
      const { c, w, h } = g; c.clearRect(0, 0, w, h);
      c.strokeStyle = TH.grid; for (let x = 0; x < w; x += 16) { c.beginPath(); c.moveTo(x, 0); c.lineTo(x, h); c.stroke(); }
      for (let y = 0; y < h; y += 16) { c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); }
      const scan = ((t * 0.18) % 1.25) * w;
      c.strokeStyle = MUTED; c.lineWidth = 1;
      for (let k = 0; k < 2; k++) { c.beginPath(); c.moveTo(w * .03, h * (.4 + k * .28)); c.lineTo(w * .97, h * (.4 + k * .28)); c.stroke(); }
      items.forEach((it) => {
        const X = it.x * w, Y = it.y * h, W = it.w * w, H = it.h * h;
        c.save(); c.translate(X + W / 2, Y + H / 2); c.rotate(it.r * Math.PI / 180);
        c.strokeStyle = TH.dim; c.strokeRect(-W / 2.4, -H / 2.4, W / 1.2, H / 1.2);
        c.beginPath(); c.arc(0, 0, Math.min(W, H) / 5, 0, 7); c.moveTo(-W / 2.4, 0); c.lineTo(W / 2.4, 0); c.stroke(); c.restore();
        if (scan > X + W) {
          c.strokeStyle = ACCENT; c.lineWidth = 1.6; c.strokeRect(X - 3, Y - 3, W + 6, H + 6); c.lineWidth = 1;
          c.fillStyle = ACCENT; const lab = `${it.cls} ${it.conf} · ${it.r}°`; c.font = mono(9.5);
          const tw = c.measureText(lab).width + 8; c.fillRect(X - 3, Y - 17, tw, 14); c.fillStyle = TH.onAccent; c.fillText(lab, X + 1, Y - 6);
        }
      });
      c.fillStyle = A(.10); c.fillRect(scan - 30, 0, 30, h); c.strokeStyle = ACCENT; c.beginPath(); c.moveTo(scan, 0); c.lineTo(scan, h); c.stroke();
      const found = items.filter((it) => scan > (it.x + it.w) * w).length;
      c.fillStyle = TH.box; c.fillRect(w - 250, h - 50, 242, 44);
      readout(c, w - 242, h - 32, [["detections", `${found} / ${items.length}`], ["pipeline", "classical + DL"]]);
    };
  }

  /* Smooth sampling of recorded data: fractional index with linear interpolation (angles unwrapped). */
  const sampleAt = (arr, f) => { const i = Math.floor(f), a = arr[Math.min(i, arr.length - 1)], b = arr[Math.min(i + 1, arr.length - 1)]; return a + (b - a) * (f - i); };
  const unwrap = (arr) => { const out = [arr[0]]; for (let i = 1; i < arr.length; i++) { let d = arr[i] - arr[i - 1]; d -= 2 * Math.PI * Math.round(d / (2 * Math.PI)); out.push(out[i - 1] + d); } return out; };

  /* 6. REAL DATA: wind turbine rotor with a MEMS sensor on one blade (TUM × Wölfel project).
     Rotor angle and blade bending are the recorded truth and particle-filter estimate. */
  function beamreal(cv) {
    let g = setup(cv);
    const D = (window.SHOWCASE || {}).beam; if (!D) return () => {};
    const n = D.t.length, psi = unwrap(D.psi), psiH = unwrap(D.psi_hat);
    const qmin = Math.min(...D.q) - 3, qmax = Math.max(...D.q) + 3, SPEED = 0.35; // 0.35x real time
    return (t) => {
      const { c, w, h } = g; c.clearRect(0, 0, w, h);
      const f = ((t * 50 * SPEED) % (n - 1 + 40));
      const fi = Math.min(f, n - 1), k = Math.floor(fi);
      const a = sampleAt(psi, fi), aH = sampleAt(psiH, fi), q = sampleAt(D.q, fi), sd = sampleAt(D.psi_std, fi);

      // turbine
      const R = Math.min(h * 0.36, w * 0.15), cx = R + 28, cy = R + 30, base = h - 26;
      c.fillStyle = TH.strip; c.fillRect(cx - 40, base, 80, 3);
      c.fillStyle = TH.solid; c.beginPath(); c.moveTo(cx - 7, base); c.lineTo(cx - 3, cy + 6); c.lineTo(cx + 3, cy + 6); c.lineTo(cx + 7, base); c.fill();
      c.fillStyle = A(.10); c.beginPath(); c.moveTo(cx, cy); c.arc(cx, cy, R * 1.04, -aH - 2 * sd - Math.PI / 2, -aH + 2 * sd - Math.PI / 2); c.fill();
      for (let b = 0; b < 3; b++) {
        const ang = a + b * 2 * Math.PI / 3 + Math.PI / 2, ca = Math.cos(ang), sa = Math.sin(ang);
        const bend = b === 0 ? q / 25 * R * 0.08 : 0;           // sensor blade: recorded bending, scaled for visibility
        c.fillStyle = b === 0 ? INK : TH.dim; c.beginPath();
        const pts = [[0.08, 0.06], [0.25, 0.085], [1.0, 0.02], [1.0, -0.005], [0.25, -0.04], [0.08, -0.04]];
        pts.forEach(([r, wd], i) => { const off = wd * R + bend * r * r; const x = cx + r * R * ca - off * sa, y = cy - r * R * sa - off * ca; i ? c.lineTo(x, y) : c.moveTo(x, y); });
        c.closePath(); c.fill();
        if (b === 0) { const r = 0.8, off = bend * r * r; const x = cx + r * R * ca - off * sa, y = cy - r * R * sa - off * ca;
          c.fillStyle = HOT; c.fillRect(x - 4, y - 4, 8, 8); c.font = mono(9); c.fillText("MEMS", x + 7, y - 5); }
      }
      c.strokeStyle = ACCENT; c.setLineDash([4, 3]); c.lineWidth = 1.4; c.beginPath(); c.moveTo(cx, cy);
      c.lineTo(cx + R * 1.08 * Math.cos(aH + Math.PI / 2), cy - R * 1.08 * Math.sin(aH + Math.PI / 2)); c.stroke(); c.setLineDash([]); c.lineWidth = 1;
      c.fillStyle = TH.mid; c.beginPath(); c.ellipse(cx + 9, cy, 13, 7, 0, 0, 7); c.fill();
      c.fillStyle = INK; c.beginPath(); c.arc(cx, cy, 6, 0, 7); c.fill();
      const err = Math.abs(((aH - a + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI) * 180 / Math.PI;
      readout(c, 12, 16, [["t", D.t[k].toFixed(1) + " s"], ["ψ error", err.toFixed(2) + "°"]]);
      c.font = mono(9.5); c.fillStyle = ACCENT; c.fillText("- - estimated azimuth", 12, h - 8);

      // bending plot
      const px = cx + R + 50, py = 16, pw = w - px - 14, ph = h - 52;
      axes(c, px, py, pw, ph, "last 5 s", "blade bending [mm]");
      const WIN = 250, i0 = Math.max(0, Math.floor(fi) - WIN), X = (i) => px + (i - Math.max(0, fi - WIN)) / WIN * pw, Y = (v) => py + ph - (v - qmin) / (qmax - qmin) * ph;
      c.save(); c.beginPath(); c.rect(px, py, pw, ph); c.clip();
      c.fillStyle = A(.14); c.beginPath();
      for (let i = i0; i <= k; i++) (i > i0 ? c.lineTo : c.moveTo).call(c, X(i), Y(D.q_hat[i] + 2 * D.q_std[i]));
      for (let i = k; i >= i0; i--) c.lineTo(X(i), Y(D.q_hat[i] - 2 * D.q_std[i])); c.fill();
      for (const [arr, col, dash] of [[D.q, INK, []], [D.q_hat, ACCENT, [4, 2]]]) {
        c.strokeStyle = col; c.setLineDash(dash); c.lineWidth = 1.3; c.beginPath();
        for (let i = i0; i <= k; i++) (i > i0 ? c.lineTo : c.moveTo).call(c, X(i), Y(arr[i]));
        c.lineTo(X(fi), Y(sampleAt(arr, fi))); c.stroke(); c.setLineDash([]); c.lineWidth = 1;
      }
      c.fillStyle = HOT; c.beginPath(); c.arc(X(fi), Y(q), 3, 0, 7); c.fill(); c.restore();
      c.font = mono(10); c.fillStyle = INK; c.fillText("— truth", px + pw - 150, py + 12); c.fillStyle = ACCENT; c.fillText("- - PF estimate ±2σ", px + pw - 150, py + 26);
      readout(c, px + 8, h - 12, [["N = 2000", `ψ RMSE ${D.metrics.psi_rmse_deg}° · q RMSE ${D.metrics.q_rmse_mm} mm`]]);
    };
  }

  /* Real VTOL geometry (team STEP files, decimated) rendered with a tiny painter's-algorithm renderer. */
  const VTOL = (() => {
    const M = window.VTOL_MESH; if (!M) return null;
    const P = {}; M.parts.forEach((p) => { P[p.name] = { v: p.v, f: p.f }; });
    return P;
  })();
  function rot(v, yaw, pitch, roll) { // body -> world, z up
    let [x, y, z] = v;
    let c = Math.cos(roll), s = Math.sin(roll); [y, z] = [c * y - s * z, s * y + c * z];
    c = Math.cos(pitch); s = Math.sin(pitch); [x, z] = [c * x + s * z, -s * x + c * z];
    c = Math.cos(yaw); s = Math.sin(yaw); [x, y] = [c * x - s * y, s * x + c * y];
    return [x, y, z];
  }
  function renderVTOL(c, cx, cy, scale, att, camAz, camEl, rotorAng, wire) {
    if (!VTOL) return;
    const tris = [], L = [0.35, -0.45, 0.82];
    const ca = Math.cos(camAz), sa = Math.sin(camAz), ce = Math.cos(camEl), se = Math.sin(camEl);
    const view = ([x, y, z]) => { const xr = ca * x + sa * y, yr = -sa * x + ca * y; return [xr, ce * z - se * yr, se * z + ce * yr]; };
    const add = (part, xf, shade) => {
      const { v, f } = VTOL[part]; const pts = [];
      for (let i = 0; i < v.length; i += 3) pts.push(view(rot(xf([v[i], v[i + 1], v[i + 2]]), att.yaw, att.pitch, att.roll)));
      for (let i = 0; i < f.length; i += 3) {
        const a = pts[f[i]], b = pts[f[i + 1]], d = pts[f[i + 2]];
        const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2];
        let nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx; const nl = Math.hypot(nx, ny, nz) || 1;
        const lam = Math.abs(nx * L[0] + ny * L[1] + nz * L[2]) / nl;
        tris.push([a, b, d, (a[2] + b[2] + d[2]) / 3, shade(lam)]);
      }
    };
    const body = (l) => { const [b0, b1] = TH.body, g = b0 + b1 * l | 0; return `rgb(${g - 14},${g - 8},${g})`; };
    const prop = (l) => `rgba(${ARGB},${0.55 + 0.35 * l})`;
    add("fuselage", (p) => p, body);
    add("nacelle", (p) => p, body);
    const poly = (pts, shade) => {
      const w = pts.map((p) => view(rot(p, att.yaw, att.pitch, att.roll)));
      for (let i = 1; i < w.length - 1; i++) tris.push([w[0], w[i], w[i + 1], (w[0][2] + w[i][2] + w[i + 1][2]) / 3, shade]);
    };
    const disc = (cx0, cy0, cz0, r, axis, shade) => { if (wire) return; const pts = [];
      for (let i = 0; i < 40; i++) { const a = i / 40 * 2 * Math.PI, u = r * Math.cos(a), v = r * Math.sin(a);
        pts.push(axis === "z" ? [cx0 + u, cy0 + v, cz0] : [cx0, cy0 + u, cz0 + v]); } poly(pts, shade); };
    const blade = (p0, dir, len, wid, nrm, shade) => {
      const e = [p0[0] + dir[0] * len, p0[1] + dir[1] * len, p0[2] + dir[2] * len];
      poly([[p0[0] + nrm[0] * wid, p0[1] + nrm[1] * wid, p0[2] + nrm[2] * wid], [e[0] + nrm[0] * wid * .6, e[1] + nrm[1] * wid * .6, e[2] + nrm[2] * wid * .6],
            [e[0] - nrm[0] * wid * .6, e[1] - nrm[1] * wid * .6, e[2] - nrm[2] * wid * .6], [p0[0] - nrm[0] * wid, p0[1] - nrm[1] * wid, p0[2] - nrm[2] * wid]], shade);
    };
    const dark = body(0.15), discCol = A(0.05), bladeCol = A(0.85);
    poly([[-0.006, -0.006, 0.09], [0.006, -0.006, 0.09], [0.006, 0.006, 0.175], [-0.006, 0.006, 0.175]], dark);
    disc(0, 0, 0.175, 0.5, "z", discCol);
    for (const k of [0, 1]) { const a = rotorAng + k * Math.PI, d = [Math.cos(a), Math.sin(a), 0], n = [-Math.sin(a), Math.cos(a), 0];
      blade([0, 0, 0.176], d, 0.5, 0.018, n, bladeCol); }
    disc(0.245, 0, 0.0, 0.14, "x", discCol);
    for (const k of [0, 1]) { const a = rotorAng * 1.7 + k * Math.PI, d = [0, Math.cos(a), Math.sin(a)], n = [0, -Math.sin(a), Math.cos(a)];
      blade([0.246, 0, 0], d, 0.14, 0.012, n, bladeCol); }
    tris.sort((p, q) => p[3] - q[3]);
    if (wire) {
      c.lineWidth = 0.6;
      for (const [a, b, d, z] of tris) {
        c.strokeStyle = `rgba(${ARGB},${(0.10 + 0.28 * Math.max(0, Math.min(1, 0.5 + z))).toFixed(3)})`; c.beginPath();
        c.moveTo(cx + a[0] * scale, cy - a[1] * scale); c.lineTo(cx + b[0] * scale, cy - b[1] * scale); c.lineTo(cx + d[0] * scale, cy - d[1] * scale); c.closePath(); c.stroke();
      }
      return;
    }
    for (const [a, b, d, , col] of tris) {
      c.fillStyle = col; c.strokeStyle = col; c.lineWidth = 0.4; c.beginPath();
      c.moveTo(cx + a[0] * scale, cy - a[1] * scale); c.lineTo(cx + b[0] * scale, cy - b[1] * scale); c.lineTo(cx + d[0] * scale, cy - d[1] * scale);
      c.closePath(); c.fill(); c.stroke();
    }
  }

  /* 7. REAL DATA: my 3D A* reference flown by the multibody VTOL (TUM Software Lab × MathWorks).
     Left: planned vs. flown altitude over the 1.34 km corridor. Right: the real airframe geometry with the
     attitude implied by the flown path. */
  function flight(cv) {
    let g = setup(cv);
    const S = ((window.SHOWCASE || {}).drone || {}).multi_regime_corridor; if (!S) return () => {};
    const n = S.t.length, xmax = Math.max(...S.x, ...S.xp), zmin = Math.min(...S.z) - 0.5, zmax = Math.max(...S.z) + 1.5;
    const names = ["", "hover", "transition", "cruise"], SPEED = 6;
    let pitchS = 0;
    return (t) => {
      const { c, w, h } = g; c.clearRect(0, 0, w, h);
      const f = (t * SPEED) % (n - 1 + 25), fi = Math.min(f, n - 1), k = Math.floor(fi);
      const x = sampleAt(S.x, fi), z = sampleAt(S.z, fi), v = sampleAt(S.v, fi), reg = S.regime[k];
      const split = w * 0.56, px = 34, py = 16, pw = split - 46, ph = h - 70;
      axes(c, px, py, pw, ph, "downrange x [m]", "altitude [m]");
      const X = (xx) => px + xx / xmax * pw, Z = (zz) => py + ph - (zz - zmin) / (zmax - zmin) * ph;
      c.strokeStyle = MUTED; c.setLineDash([5, 4]); c.beginPath(); S.xp.forEach((xx, i) => (i ? c.lineTo : c.moveTo).call(c, X(xx), Z(S.zp[i]))); c.stroke(); c.setLineDash([]);
      c.lineWidth = 2;
      for (let i = 1; i <= k; i++) { c.strokeStyle = S.regime[i] === 2 ? HOT : ACCENT; c.beginPath(); c.moveTo(X(S.x[i - 1]), Z(S.z[i - 1])); c.lineTo(X(S.x[i]), Z(S.z[i])); c.stroke(); }
      c.beginPath(); c.moveTo(X(S.x[k]), Z(S.z[k])); c.lineTo(X(x), Z(z)); c.stroke(); c.lineWidth = 1;
      c.fillStyle = INK; c.beginPath(); c.arc(X(x), Z(z), 4, 0, 7); c.fill();
      c.font = mono(10); c.fillStyle = MUTED; c.fillText("- - my A* reference", px + 8, py + ph - 30);
      c.fillStyle = ACCENT; c.fillText("— flown", px + 8, py + ph - 16); c.fillStyle = HOT; c.fillText("— transition", px + 70, py + ph - 16);
      // progress
      const sy = h - 22; c.fillStyle = LINE; c.fillRect(px, sy, pw, 4); c.fillStyle = ACCENT; c.fillRect(px, sy, pw * fi / (n - 1), 4);
      c.fillStyle = MUTED; c.font = mono(9.5); c.fillText(`t = ${sampleAt(S.t, fi).toFixed(1)} s of ${S.t[n - 1].toFixed(0)} s`, px, sy - 4);

      // close-up of the real airframe; pitch from flight-path angle
      const j0 = Math.max(0, k - 2), j1 = Math.min(n - 1, k + 2);
      const gamma = Math.atan2(S.z[j1] - S.z[j0], Math.max(0.5, S.x[j1] - S.x[j0]));
      pitchS += (-gamma * 0.8 - pitchS) * 0.1;
      const ox = split + (w - split) / 2, oy = h * 0.46, sc = Math.min(w - split, h) * 0.78;
      c.strokeStyle = LINE; c.beginPath(); c.moveTo(split + 6, py); c.lineTo(split + 6, h - 12); c.stroke();
      c.fillStyle = TH.shadow; c.beginPath(); c.ellipse(ox, h - 46, sc * 0.33, 7, 0, 0, 7); c.fill();
      renderVTOL(c, ox, oy, sc, { yaw: 0, pitch: pitchS, roll: 0 }, -2.3 + 0.25 * Math.sin(t * 0.2), 0.42, t * 9);
      readout(c, split + 18, h - 44, [["regime", names[reg]], ["speed", `${v.toFixed(1)} m/s`], ["track error", `${sampleAt(S.err, fi).toFixed(2)} m`]]);
      c.fillStyle = MUTED; c.font = mono(9); c.fillText("team airframe geometry (STEP)", split + 18, py + 10);
    };
  }

  function wire(cv) {
    let g = setup(cv);
    return (t) => {
      const { c, w, h } = g; c.clearRect(0, 0, w, h);
      const az = (t * 0.22) % (2 * Math.PI), cx = w / 2, cy = h * 0.5, sc = Math.min(w, h) * 1.05;
      c.strokeStyle = A(.10); c.lineWidth = 1;
      for (let r = 1; r <= 3; r++) { c.beginPath(); c.ellipse(cx, h * 0.78, sc * 0.16 * r, sc * 0.035 * r, 0, 0, 7); c.stroke(); }
      renderVTOL(c, cx, cy, sc, { yaw: 0, pitch: 0.04 * Math.sin(t * 0.7), roll: 0.05 * Math.sin(t * 0.5) }, az, 0.38, t * 6, true);
      c.font = mono(9.5); c.fillStyle = MUTED;
      c.fillText("COMPOUND VTOL · TEAM AIRFRAME (STEP)", 8, 16);
      c.textAlign = "right"; c.fillText(`AZ ${String(Math.round(az * 180 / Math.PI)).padStart(3, "0")}°`, w - 8, h - 10); c.textAlign = "left";
    };
  }

  /* Hero: a 3-joint robot arm with a wrist camera. It scans a tray of word tiles, detects one
     (bounding box + confidence), picks it, and swaps it into the headline slot "its ___".
     Fully determined by t, so it loops cleanly. */
  function robot(cv) {
    let g = setup(cv);
    const words = JSON.parse(cv.dataset.words || '["error bar"]');
    const T = 9, NT = words.length - 1;
    const ease = (x) => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
    const em = document.querySelector(".hero h1 em"); let shown = words[0];
    function stateAt(c) { // slot word and tray after c completed swaps
      let slot = words[0], tray = words.slice(1);
      for (let i = 0; i < c; i++) { const j = i % NT, w = tray[j]; tray[j] = slot; slot = w; }
      return { slot, tray };
    }
    return (t) => {
      const { c, w, h } = g; c.clearRect(0, 0, w, h);
      const cyc = Math.floor(t / T), u = (t - cyc * T) * 6.5 / T, st = stateAt(cyc), j = cyc % NT;
      // layout
      const base = [w * 0.66, h * 0.93], L1 = h * 0.40, L2 = h * 0.38, L3 = h * 0.07;
      const tw = Math.min(150, w * 0.3), th = 30;
      const tray = st.tray.map((_, i) => [w * 0.03 + (i % 2) * (tw + 10) + tw / 2, h * 0.58 + Math.floor(i / 2) * (th + 14) + th / 2]);
      const slot = [w * 0.8, h * 0.3], home = [w * 0.62, h * 0.45];
      const above = (p, d) => [p[0], p[1] - d];
      // trajectory of the gripper tip
      const tgt = tray[j], hi = above(tgt, h * 0.16), sHi = above(slot, h * 0.13);
      const seg = [[0, home, home], [1.0, home, hi], [1.9, hi, above(tgt, th / 2 + 4)], [2.3, above(tgt, th / 2 + 4), hi],
                   [2.8, hi, sHi], [4.0, sHi, above(slot, th / 2 + 4)], [4.4, above(slot, th / 2 + 4), sHi], [4.8, sHi, home], [5.8, home, home]];
      let tip = home;
      for (let i = 0; i < seg.length; i++) { const t0 = seg[i][0], t1 = i + 1 < seg.length ? seg[i + 1][0] : T;
        if (u >= t0 && u < t1) { const s = ease((u - t0) / (t1 - t0)); tip = [lerp(seg[i][1][0], seg[i][2][0], s), lerp(seg[i][1][1], seg[i][2][1], s)]; break; } }
      // 2-link IK for the wrist (gripper hangs vertically)
      const wr = [tip[0], tip[1] - L3], dx = wr[0] - base[0], dy = wr[1] - base[1];
      const d = Math.min(Math.hypot(dx, dy), L1 + L2 - 1), cq2 = (d * d - L1 * L1 - L2 * L2) / (2 * L1 * L2);
      const q2 = -Math.acos(Math.max(-1, Math.min(1, cq2))), q1 = Math.atan2(dy, dx) - Math.atan2(L2 * Math.sin(q2), L1 + L2 * Math.cos(q2));
      const el = [base[0] + L1 * Math.cos(q1), base[1] + L1 * Math.sin(q1)];
      const holding = u > 2.1 && u < 4.2, grip = holding ? 6 : 13;
      const glow = (on) => { c.shadowColor = A(0.45); c.shadowBlur = on ? 6 : 0; };

      // floor grid in perspective
      c.strokeStyle = A(0.05); c.lineWidth = 1;
      for (let i = -6; i <= 6; i++) { c.beginPath(); c.moveTo(w / 2 + i * 60, h * 0.99); c.lineTo(w / 2 + i * 22, h * 0.5); c.stroke(); }
      for (let k = 0; k < 6; k++) { const y = h * (0.99 - k * 0.09); c.beginPath(); c.moveTo(0, y); c.lineTo(w, y); c.stroke(); }

      // slot (headline word)
      c.font = mono(9); c.fillStyle = MUTED; c.fillText("HEADLINE SLOT · its ___", slot[0] - tw / 2 - 6, slot[1] - th / 2 - 12);
      c.setLineDash([4, 4]); c.strokeStyle = A(0.6); c.strokeRect(slot[0] - tw / 2 - 6, slot[1] - th / 2 - 6, tw + 12, th + 12); c.setLineDash([]);
      const tile = (x, y, txt, hot) => {
        c.fillStyle = TH.box; c.strokeStyle = hot ? ACCENT : A(0.45); c.lineWidth = hot ? 1.6 : 1;
        glow(hot); c.beginPath(); c.roundRect(x - tw / 2, y - th / 2, tw, th, 4); c.fill(); c.stroke(); glow(false);
        c.fillStyle = hot ? ACCENT : INK; c.font = mono(9.5); c.textAlign = "center"; c.fillText(txt, x, y + 4); c.textAlign = "left"; c.lineWidth = 1;
      };
      // tray tiles (target leaves after pick; old slot word arrives in its place after the swap)
      const outgoing = st.slot, incoming = st.tray[j];
      st.tray.forEach((wd, i) => { if (i === j) return; tile(tray[i][0], tray[i][1], wd, false); });
      if (u < 2.1) tile(tgt[0], tgt[1], incoming, u > 0.6);
      // slot content: old word until placed, then ejected and slides back to the tray
      if (u < 4.0) tile(slot[0], slot[1], outgoing, false);
      else { const s = ease((u - 4.0) / 1.2), p = [lerp(slot[0], tgt[0], s), lerp(slot[1], tgt[1], s) - Math.sin(s * Math.PI) * h * 0.12];
        tile(p[0], p[1], outgoing, false); }
      if (u >= 4.2) tile(slot[0], slot[1], incoming, true);
      // headline sync
      const now = u >= 4.1 ? incoming : outgoing;
      if (em && now !== shown) { shown = now; em.classList.add("swap"); setTimeout(() => { em.textContent = shown; em.classList.remove("swap"); }, 300); }

      // perception: wrist camera cone + bounding box with confidence
      if (u > 0.2 && u < 1.9) {
        const sweep = u < 0.8 ? lerp(-0.5, 0.5, (u - 0.2) / 0.6) : 0, cam = el, dir = Math.atan2(tgt[1] - cam[1], tgt[0] - cam[0]) + sweep * 0.6;
        c.fillStyle = A(0.07); c.beginPath(); c.moveTo(wr[0], wr[1]);
        c.lineTo(wr[0] + Math.cos(dir - 0.28) * h * 0.6, wr[1] + Math.sin(dir - 0.28) * h * 0.6); c.lineTo(wr[0] + Math.cos(dir + 0.28) * h * 0.6, wr[1] + Math.sin(dir + 0.28) * h * 0.6); c.fill();
        if (u > 0.6) { const x0 = tgt[0] - tw / 2 - 5, y0 = tgt[1] - th / 2 - 5, bw = tw + 10, bh = th + 10, k = 8;
          c.strokeStyle = ACCENT; c.lineWidth = 1.6; glow(true); c.beginPath();
          for (const [x, y, sx, sy] of [[x0, y0, 1, 1], [x0 + bw, y0, -1, 1], [x0, y0 + bh, 1, -1], [x0 + bw, y0 + bh, -1, -1]]) { c.moveTo(x + sx * k, y); c.lineTo(x, y); c.lineTo(x, y + sy * k); }
          c.stroke(); glow(false); c.lineWidth = 1;
          const conf = (0.91 + 0.08 * ((cyc * 37) % 10) / 10).toFixed(2), lab = `detect · "${incoming}" ${conf}`;
          c.font = mono(9); const lw = c.measureText(lab).width + 10; c.fillStyle = ACCENT; c.fillRect(x0, y0 - 17, lw, 15); c.fillStyle = TH.onAccent; c.fillText(lab, x0 + 5, y0 - 6); }
      }

      // arm
      c.lineCap = "round"; glow(true);
      c.strokeStyle = A(0.9); c.lineWidth = 10; c.beginPath(); c.moveTo(base[0], base[1]); c.lineTo(el[0], el[1]); c.lineTo(wr[0], wr[1]); c.stroke();
      c.strokeStyle = TH.box; c.lineWidth = 6; c.beginPath(); c.moveTo(base[0], base[1]); c.lineTo(el[0], el[1]); c.lineTo(wr[0], wr[1]); c.stroke(); glow(false);
      c.strokeStyle = ACCENT; c.lineWidth = 1.5; c.beginPath(); c.moveTo(wr[0], wr[1]); c.lineTo(tip[0], tip[1] - 6); c.stroke();
      c.beginPath(); c.moveTo(tip[0] - grip, tip[1] - 6); c.lineTo(tip[0] + grip, tip[1] - 6);
      c.moveTo(tip[0] - grip, tip[1] - 6); c.lineTo(tip[0] - grip + 2, tip[1] + 6); c.moveTo(tip[0] + grip, tip[1] - 6); c.lineTo(tip[0] + grip - 2, tip[1] + 6); c.stroke();
      for (const [p, r] of [[base, 9], [el, 7], [wr, 5]]) { c.fillStyle = TH.box; c.strokeStyle = ACCENT; c.lineWidth = 1.5; glow(true); c.beginPath(); c.arc(p[0], p[1], r, 0, 7); c.fill(); c.stroke(); glow(false); }
      c.fillStyle = A(0.25); c.fillRect(base[0] - 34, base[1] + 6, 68, 5); c.lineWidth = 1; c.lineCap = "butt";
      if (holding) tile(tip[0], tip[1] + th / 2 + 2, incoming, true);

      // readouts
      const task = u < 1.0 ? "scan tray" : u < 2.1 ? `pick "${incoming}"` : u < 4.2 ? "place → headline" : "return home";
      readout(c, 10, 18, [["task", task], ["q1 / q2", `${(-q1 * 180 / Math.PI).toFixed(0)}° / ${(-q2 * 180 / Math.PI).toFixed(0)}°`]]);
      c.font = mono(9); c.fillStyle = MUTED; c.textAlign = "right"; c.fillText(`CYCLE ${String(cyc + 1).padStart(2, "0")} · 2-LINK IK`, w - 8, h - 8); c.textAlign = "left";
    };
  }

  /* Perception pipeline, animated illustration: drone camera sweeps a snow slope; YOLO boxes on the RGB
     stream, the same people as warm blobs on the LWIR stream, then pixel centre -> map coordinate. */
  function perceive(cv) {
    let g = setup(cv);
    const rnd = (s) => { const x = Math.sin(s * 91.7) * 43758.5; return x - Math.floor(x); };
    const people = Array.from({ length: 5 }, (_, i) => ({ x: 0.1 + 0.17 * i + rnd(i) * 0.04, y: 0.35 + rnd(i + 3) * 0.4, v: 0.004 + rnd(i + 7) * 0.004, c: (0.86 + rnd(i + 11) * 0.12).toFixed(2) }));
    const hidden = { x: 0.7, y: 0.62 };                       // only visible in thermal (under snow / in shadow)
    function terrain(c, x0, y0, W, Hh, off, thermal) {
      const gr = c.createLinearGradient(x0, y0, x0 + W, y0 + Hh);
      if (thermal) { gr.addColorStop(0, "#2a0b4a"); gr.addColorStop(0.6, "#4a1270"); gr.addColorStop(1, "#7a1f6a"); }
      else { gr.addColorStop(0, "#e9edf2"); gr.addColorStop(0.55, "#cfd6de"); gr.addColorStop(1, "#9aa6b3"); }
      c.fillStyle = gr; c.fillRect(x0, y0, W, Hh);
      c.strokeStyle = thermal ? "rgba(255,120,200,.18)" : "rgba(60,70,85,.25)"; c.lineWidth = 1;
      for (let k = 0; k < 7; k++) { c.beginPath();
        for (let i = 0; i <= 40; i++) { const x = x0 + i / 40 * W, y = y0 + Hh * (0.15 + k * 0.13) + 8 * Math.sin(i * 0.5 + k + off * 6) + 5 * Math.sin(i * 1.3 + k * 2);
          i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); }
      c.fillStyle = thermal ? "rgba(20,0,40,.55)" : "rgba(40,48,60,.55)";        // rock ridge
      c.beginPath(); c.moveTo(x0 + W * 0.62, y0); for (let i = 0; i <= 20; i++) c.lineTo(x0 + W * (0.62 + i * 0.019), y0 + Hh * (0.08 + 0.05 * Math.sin(i * 1.7))); c.lineTo(x0 + W, y0); c.fill();
    }
    return (t) => {
      const { c, w, h } = g; c.clearRect(0, 0, w, h);
      const pad = 12, top = 34, fw = (w - pad * 3) / 2, fh = h - top - 64, pan = (t * 0.012) % 0.3;
      const frames = [[pad, "RGB · optical", false], [pad * 2 + fw, "LWIR · thermal", true]];
      const det = t % 12, nShow = Math.min(people.length, Math.floor(det / 1.1));
      for (const [x0, label, th] of frames) {
        c.save(); c.beginPath(); c.rect(x0, top, fw, fh); c.clip();
        terrain(c, x0, top, fw, fh, pan, th);
        const P = people.map((p) => ({ ...p, X: x0 + ((p.x + p.v * t - pan) % 1) * fw, Y: top + p.y * fh }));
        for (const p of P) {
          if (th) { const gr = c.createRadialGradient(p.X, p.Y, 0, p.X, p.Y, 12); gr.addColorStop(0, "#fff6a0"); gr.addColorStop(0.4, "#ffb020"); gr.addColorStop(1, "rgba(255,80,0,0)");
            c.fillStyle = gr; c.beginPath(); c.arc(p.X, p.Y, 12, 0, 7); c.fill(); }
          else { c.fillStyle = "#2b2f36"; c.fillRect(p.X - 2.5, p.Y - 9, 5, 12); c.beginPath(); c.arc(p.X, p.Y - 11, 3, 0, 7); c.fill();
            c.fillStyle = "rgba(0,0,0,.18)"; c.beginPath(); c.ellipse(p.X + 6, p.Y + 4, 8, 2.5, 0.3, 0, 7); c.fill(); }
        }
        if (th) { const X = x0 + hidden.x * fw, Y = top + hidden.y * fh, gr = c.createRadialGradient(X, Y, 0, X, Y, 14);
          gr.addColorStop(0, "#ffffff"); gr.addColorStop(0.35, "#ffc040"); gr.addColorStop(1, "rgba(255,80,0,0)"); c.fillStyle = gr; c.beginPath(); c.arc(X, Y, 14, 0, 7); c.fill(); }
        // detections
        c.lineWidth = 1.6; c.font = mono(8.5);
        P.slice(0, nShow).forEach((p, i) => { const col = th ? "#ff4fd8" : ACCENT; c.strokeStyle = col; c.strokeRect(p.X - 9, p.Y - 17, 18, 26);
          if (i < 3) { const lab = th ? `T${i + 1} ${p.c}` : `person ${p.c}`; const lw = c.measureText(lab).width + 6; c.fillStyle = col; c.fillRect(p.X - 9, p.Y - 30, lw, 12); c.fillStyle = "#0b0f14"; c.fillText(lab, p.X - 6, p.Y - 21); } });
        if (th && det > 6) { const X = x0 + hidden.x * fw, Y = top + hidden.y * fh; c.strokeStyle = "#ff4fd8"; c.setLineDash([3, 2]); c.strokeRect(X - 12, Y - 12, 24, 24); c.setLineDash([]);
          c.fillStyle = "#ff4fd8"; c.fillText("thermal only", X - 26, Y + 24); }
        c.restore();
        // scan line
        const sy = top + ((t * 0.25) % 1) * fh; c.strokeStyle = A(0.35); c.beginPath(); c.moveTo(x0, sy); c.lineTo(x0 + fw, sy); c.stroke();
        c.strokeStyle = LINE; c.strokeRect(x0, top, fw, fh);
        c.font = mono(9); c.fillStyle = INK; c.fillText(label, x0, top - 10);
        c.fillStyle = MUTED; c.textAlign = "right"; c.fillText(th ? "YOLOv8 · thermal weights" : "YOLOv8 · RGB weights", x0 + fw, top - 10); c.textAlign = "left";
      }
      const fused = nShow + (det > 6 ? 1 : 0), tgt = people[0];
      readout(c, pad, h - 34, [["detections", `RGB ${nShow} · LWIR ${fused} · fused ${fused}`], ["target T1 →", `pixel (${(tgt.x * 640).toFixed(0)}, ${(tgt.y * 480).toFixed(0)}) → map (${(412 + tgt.v * t * 900).toFixed(0)} m, ${(87).toFixed(0)} m)`]]);
      c.font = mono(8.5); c.fillStyle = MUTED; c.textAlign = "right"; c.fillText("illustration of the pipeline", w - pad, h - 10); c.textAlign = "left";
    };
  }

  const FACTORY = { fem, montecarlo, estimator, crash, vision, beamreal, flight, wire, robot, perceive };
  const T0 = +new URLSearchParams(location.search).get("t0") || 0;
  const S = window.SHOWCASE || {};
  const PERIOD = {
    fem: 2 * Math.PI / 1.4, crash: 7, vision: 1.25 / 0.18, montecarlo: 30, estimator: 48, wire: 2 * Math.PI / 0.22, robot: 9 * 10, perceive: 24,
    beamreal: S.beam ? (S.beam.t.length - 1 + 40) / (50 * 0.35) : 30,
    flight: S.drone ? (S.drone.multi_regime_corridor.t.length - 1 + 25) / 6 : 30,
  };
  const fmt = (s) => `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(Math.floor(s % 60)).padStart(2, "0")}`;
  const players = [];
  document.querySelectorAll("canvas[data-diagram]").forEach((cv) => {
    const name = cv.dataset.diagram, make = FACTORY[name]; if (!make) return;
    const P = PERIOD[name] || 20;
    const st = { frame: make(cv), t: T0 % P, playing: !reduce, speed: 1, visible: false, drag: false, last: 0 };
    let ui = null;
    if (!cv.hasAttribute("data-noplayer")) {
      ui = document.createElement("div"); ui.className = "player";
      ui.innerHTML = '<button class="pp" aria-label="Play or pause">❚❚</button><input type="range" min="0" max="1000" value="0" aria-label="Scrub timeline"><span class="tc">00:00</span><button class="sp" aria-label="Playback speed">1×</button>';
      cv.insertAdjacentElement("afterend", ui);
      const [pp, rg, , sp] = ui.children;
      const sync = () => { pp.textContent = st.playing ? "❚❚" : "▶"; };
      pp.onclick = () => { st.playing = !st.playing; sync(); };
      sp.onclick = () => { st.speed = { 0.5: 1, 1: 2, 2: 4, 4: 0.5 }[st.speed]; sp.textContent = st.speed + "×"; };
      rg.addEventListener("pointerdown", () => { st.drag = true; });
      rg.addEventListener("input", () => { st.t = rg.value / 1000 * P; st.frame(st.t); ui.children[2].textContent = fmt(st.t); });
      addEventListener("pointerup", () => { st.drag = false; });
      sync();
      if (reduce) st.playing = false;
    }
    const tick = (now) => {
      if (!st.visible) return;
      const dt = st.last ? Math.min(0.1, (now - st.last) / 1000) : 0; st.last = now;
      if (st.playing && !st.drag) st.t = (st.t + dt * st.speed) % P;
      st.frame(st.t);
      if (ui && !st.drag) { ui.children[1].value = Math.round(st.t / P * 1000); ui.children[2].textContent = fmt(st.t); }
      requestAnimationFrame(tick);
    };
    st.frame(st.t);
    new IntersectionObserver(([e]) => { const was = st.visible; st.visible = e.isIntersecting; if (st.visible && !was) { st.last = 0; requestAnimationFrame(tick); } }, { threshold: 0.05 }).observe(cv);
    players.push(() => { st.frame = make(cv); st.frame(st.t); });
  });
  window.__retheme = () => { applyTheme(); players.forEach((re) => re()); };
  let rt; addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(() => players.forEach((re) => re()), 150); });

  // Clock in hero readout
  const clock = document.getElementById("session"); const start = Date.now();
  if (clock) setInterval(() => { const s = Math.floor((Date.now() - start) / 1000); clock.textContent = `${String(s / 60 | 0).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`; }, 1000);
})();
