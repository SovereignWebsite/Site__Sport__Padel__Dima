/* A padel court in WebGL with balls flying in arcs, for design 5 (Court in Motion) of Dima's site.
   Plain WebGL 1, no library, nothing loaded from elsewhere, no cookies. By dima.b@SovereignWebsite.dinis, 4 Dec 2026.
   Draws into <canvas data-court-gl>. Slow camera orbit; pauses when off screen; one still frame for reduced motion;
   if WebGL is missing the canvas stays empty and the page's own background shows. */
(function () {
  const cv = document.querySelector('canvas[data-court-gl]');
  if (!cv) return;
  const gl = cv.getContext('webgl', { alpha: true, antialias: true, premultipliedAlpha: false });
  if (!gl) return;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const vs = 'attribute vec3 p;attribute float s;uniform mat4 m;varying float d;void main(){vec4 q=m*vec4(p,1.0);gl_Position=q;d=q.w;gl_PointSize=s*140.0/q.w;}';
  const fs = 'precision mediump float;uniform vec4 c;uniform float pt;varying float d;void main(){float a=c.a;if(pt>0.5){vec2 u=gl_PointCoord-0.5;float r=length(u);if(r>0.5)discard;a*=smoothstep(0.5,0.25,r);}float f=clamp(1.6-d/45.0,0.45,1.0);gl_FragColor=vec4(c.rgb,a*f);}';
  function sh(t, src) { const o = gl.createShader(t); gl.shaderSource(o, src); gl.compileShader(o); return o; }
  const pr = gl.createProgram();
  gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr);
  if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return;
  gl.useProgram(pr);
  const aP = gl.getAttribLocation(pr, 'p'), aS = gl.getAttribLocation(pr, 's');
  const uM = gl.getUniformLocation(pr, 'm'), uC = gl.getUniformLocation(pr, 'c'), uPt = gl.getUniformLocation(pr, 'pt');
  const buf = gl.createBuffer(), sbuf = gl.createBuffer();

  // The court: 10 m by 20 m, centred on the origin, x across, z along, y up. Glass 3 m high at the ends.
  const L = [];
  const seg = (a, b) => L.push(...a, ...b);
  const X = 5, Z = 10;
  seg([-X, 0, -Z], [X, 0, -Z]); seg([X, 0, -Z], [X, 0, Z]); seg([X, 0, Z], [-X, 0, Z]); seg([-X, 0, Z], [-X, 0, -Z]);
  seg([-X, 0, -6.95], [X, 0, -6.95]); seg([-X, 0, 6.95], [X, 0, 6.95]); seg([0, 0, -6.95], [0, 0, 6.95]);
  for (const z of [-Z, Z]) { seg([-X, 0, z], [-X, 3, z]); seg([X, 0, z], [X, 3, z]); seg([-X, 3, z], [X, 3, z]); }
  for (const x of [-X, X]) for (const z of [-Z, Z]) { const z2 = z < 0 ? -Z + 4 : Z - 4; seg([x, 3, z], [x, 3, z2]); seg([x, 0, z2], [x, 3, z2]); }
  const net = []; // the net: posts and top band
  net.push(-X - .3, .88, 0, X + .3, .88, 0, -X - .3, 0, 0, -X - .3, .88, 0, X + .3, 0, 0, X + .3, .88, 0);
  for (let x = -X; x <= X; x += .5) net.push(x, 0, 0, x, .88, 0);

  // Balls: each flies from one half to the other along a parabola, then picks a new shot.
  const shots = [];
  function newShot(b, t) {
    const side = b.to ? b.to[2] > 0 ? 1 : -1 : (Math.random() < .5 ? 1 : -1);
    const from = b.to || [(Math.random() * 2 - 1) * 4, .6 + Math.random() * 1.6, side * (2 + Math.random() * 7)];
    const to = [(Math.random() * 2 - 1) * 4.2, .2, -side * (2 + Math.random() * 7.5)];
    const lob = Math.random() < .3;
    b.from = from; b.to = to; b.h = lob ? 5 + Math.random() * 2 : 1.3 + Math.random() * 1.2;
    b.t0 = t; b.dur = (lob ? 1.9 : .9) + Math.random() * .5; b.trail = [];
  }
  for (let i = 0; i < 7; i++) { const b = {}; newShot(b, -Math.random() * 2); shots.push(b); }
  function pos(b, k) {
    const x = b.from[0] + (b.to[0] - b.from[0]) * k, z = b.from[2] + (b.to[2] - b.from[2]) * k;
    const y = b.from[1] + (b.to[1] - b.from[1]) * k + 4 * b.h * k * (1 - k);
    return [x, y, z];
  }

  function persp(f, a, n, fa) { const t = 1 / Math.tan(f / 2); return [t / a, 0, 0, 0, 0, t, 0, 0, 0, 0, (fa + n) / (n - fa), -1, 0, 0, 2 * fa * n / (n - fa), 0]; }
  function look(e, c) {
    const zx = e[0] - c[0], zy = e[1] - c[1], zz = e[2] - c[2], zl = Math.hypot(zx, zy, zz);
    const z = [zx / zl, zy / zl, zz / zl]; let x = [z[2], 0, -z[0]]; const xl = Math.hypot(...x); x = x.map(v => v / xl);
    const y = [z[1] * x[2] - z[2] * x[1], z[2] * x[0] - z[0] * x[2], z[0] * x[1] - z[1] * x[0]];
    return [x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0,
      -(x[0] * e[0] + x[1] * e[1] + x[2] * e[2]), -(y[0] * e[0] + y[1] * e[1] + y[2] * e[2]), -(z[0] * e[0] + z[1] * e[1] + z[2] * e[2]), 1];
  }
  function mul(a, b) { const o = new Array(16); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + j] * b[i * 4 + k]; o[i * 4 + j] = s; } return o; }

  function draw(arr, sizes, mode, rgba, point) {
    gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(arr), gl.DYNAMIC_DRAW);
    gl.enableVertexAttribArray(aP); gl.vertexAttribPointer(aP, 3, gl.FLOAT, false, 0, 0);
    gl.bindBuffer(gl.ARRAY_BUFFER, sbuf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(sizes || new Array(arr.length / 3).fill(1)), gl.DYNAMIC_DRAW);
    gl.enableVertexAttribArray(aS); gl.vertexAttribPointer(aS, 1, gl.FLOAT, false, 0, 0);
    gl.uniform4fv(uC, rgba); gl.uniform1f(uPt, point ? 1 : 0); gl.drawArrays(mode, 0, arr.length / 3);
  }

  let on = true, paused = false;
  const btn = document.querySelector('[data-court-pause]');
  if (btn) {
    if (still) btn.hidden = true;
    btn.addEventListener('click', () => { paused = !paused; btn.setAttribute('aria-pressed', String(paused)); btn.textContent = paused ? 'Play animation' : 'Pause animation'; if (!paused) requestAnimationFrame(frame); });
  }
  new IntersectionObserver(es => { on = es[0].isIntersecting; if (on && !still && !paused) requestAnimationFrame(frame); }).observe(cv);
  function frame(ms) {
    const t = ms / 1000;
    const w = cv.clientWidth, h = cv.clientHeight, dpr = Math.min(devicePixelRatio || 1, 2);
    if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); }
    gl.viewport(0, 0, cv.width, cv.height);
    gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    const ang = still ? .7 : .7 + t * .06, r = 21;
    const m = mul(persp(.85, w / Math.max(h, 1), .5, 80), look([Math.sin(ang) * r, 9.5, Math.cos(ang) * r], [0, .5, 0]));
    gl.uniformMatrix4fv(uM, false, new Float32Array(m));
    draw(L, null, gl.LINES, [.6, .88, 1, .9], false);
    draw(net, null, gl.LINES, [1, 1, 1, .7], false);
    const pts = [], sz = [], tr = [], tsz = [];
    for (const b of shots) {
      let k = (t - b.t0) / b.dur;
      if (still) k = .5;
      if (k >= 1) { newShot(b, t); k = 0; }
      if (k < 0) continue;
      const p = pos(b, k);
      b.trail.push(p); if (b.trail.length > 26) b.trail.shift();
      pts.push(...p); sz.push(2.2);
      b.trail.forEach((q, i) => { tr.push(...q); tsz.push(.4 + 1.2 * i / b.trail.length); });
      pts.push(p[0], .01, p[2]); sz.push(1.6); // shadow
    }
    if (tr.length) draw(tr, tsz, gl.POINTS, [.85, .97, .29, .35], true);
    if (pts.length) draw(pts, sz, gl.POINTS, [.85, .97, .29, 1], true);
    if (!still && on && !paused) requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
