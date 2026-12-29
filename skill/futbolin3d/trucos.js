import * as T from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
const q = new URLSearchParams(location.search), K = +(q.get('k') || 1), W = 1080 * K, H = 1920 * K, V3 = (x, y, z) => new T.Vector3(x, y, z);
const AL = { zurdo: ['rosca', 1], beckham: ['vaselina', 0], ronaldinho: ['rasa', 1], zidane: ['mediavolea', 1], cristiano: ['sinrosca', 0], rcarlos: ['trivela', 1], baggio: ['colocado', 0], ghiggia: ['cruzado', 1], ceni: ['rosca', 0] }; // alias: [coreografía, espejo]
const TR0 = q.get('t'), MIR = !!(AL[TR0] || [])[1], TR = (AL[TR0] || [TR0])[0], BZ = { paradinha: -9, panenka: -9, vaselina: -6, escuadra: -9, colocado: -9, centro: -9 }[TR] || 0; // el balón está en (0, r, BZ)
const voz = await (await fetch('voz.json')).json();
await document.fonts.load('800 60px Archivo');
const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setPixelRatio(1); R.setSize(W, H, false);
R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = 1.0;
let seed = 7;
const S = new T.Scene(); { // salón desenfocado al fondo
  const k = document.createElement('canvas'); k.width = 2048; k.height = 1024; const x = k.getContext('2d'), gr = x.createLinearGradient(0, 0, 0, 1024); gr.addColorStop(0, '#1c1a2b'); gr.addColorStop(.3, '#4a2f2b'); gr.addColorStop(.5, '#a8623a'); gr.addColorStop(.56, '#5a3422'); gr.addColorStop(1, '#2a1a12'); x.fillStyle = gr; x.fillRect(0, 0, 2048, 1024);
  const R = () => (seed = (seed * 16807) % 2147483647) / 2147483647; x.filter = 'blur(26px)'; for (let i = 0; i < 26; i++) { x.fillStyle = ['#d98a4a', '#6b2f2a', '#2c3f5a', '#e9c48a', '#3b2a3a'][i % 5]; x.globalAlpha = .55; const w = 60 + R() * 170, h = 90 + R() * 190; x.fillRect(R() * 2048, 500 - h, w, h); }
  x.filter = 'blur(3px)'; for (let i = 0; i < 95; i++) { x.globalAlpha = .12 + R() * .4; x.fillStyle = ['#ffd9a0', '#ffb765', '#fff0d0', '#ff8f5a', '#9fc4ff'][i % 5]; x.beginPath(); x.arc(R() * 2048, 230 + R() * 250, 7 + R() * 21, 0, 7); x.fill(); }
  const t = new T.CanvasTexture(k); t.colorSpace = T.SRGBColorSpace; t.mapping = T.EquirectangularReflectionMapping; S.background = t; S.backgroundIntensity = .95; }
 S.fog = new T.Fog('#2b1d16', 26, 60);
S.environment = new T.PMREMGenerator(R).fromScene(new RoomEnvironment(), .04).texture; S.environmentIntensity = .42;
const sun = new T.DirectionalLight('#ffe2b8', 3.1); sun.position.set(-9, 15, 7); sun.target.position.set(1, 0, -9); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -15, right: 15, top: 16, bottom: -16, near: 1, far: 50 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .02; S.add(sun, sun.target);
const rim = new T.DirectionalLight('#8fb8ff', .7); rim.position.set(8, 6, -22); S.add(rim);
 const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const mat = (c, o = {}) => new T.MeshStandardMaterial({ color: c, roughness: .5, ...o });
const add = (g, m, p, par = S) => { const o = new T.Mesh(g, m); if (p) o.position.set(...p); o.castShadow = o.receiveShadow = true; par.add(o); return o; };

// mesa de futbolín: tapete con franjas y líneas, bordes de madera
const PW = 15, PL = 30, cz = -9, tx = document.createElement('canvas'); tx.width = 1536; tx.height = 3072; const g = tx.getContext('2d'), s = 1536 / PW;
for (let i = 0; i < 12; i++) { g.fillStyle = i % 2 ? '#3f8a3a' : '#4a9a42'; g.fillRect(0, i * 256, 1536, 256); }
for (let i = 0; i < 90000; i++) { g.fillStyle = rnd() > .5 ? 'rgba(255,255,190,.07)' : 'rgba(0,30,0,.09)'; g.fillRect(rnd() * 1536, rnd() * 3072, 2, 4 + rnd() * 5); }
const X = x => (x + PW / 2) * s, Z = z => (z - cz + PL / 2) * s; g.strokeStyle = 'rgba(255,255,250,.92)'; g.lineWidth = 11;
g.beginPath(); g.moveTo(0, Z(-20)); g.lineTo(1536, Z(-20)); g.stroke(); g.strokeRect(X(-5.4), Z(-20), 10.8 * s, 3.6 * s); g.strokeRect(X(-7.1), Z(-20), 14.2 * s, 9 * s - 60);
const tex = new T.CanvasTexture(tx); tex.colorSpace = T.SRGBColorSpace; tex.anisotropy = 8;
const felt = add(new T.PlaneGeometry(PW, PL), new T.MeshStandardMaterial({ map: tex, roughness: 1 }), [0, 0, cz]); felt.rotation.x = -Math.PI / 2; felt.castShadow = false;
const wc = document.createElement('canvas'); wc.width = 1024; wc.height = 128; const wg = wc.getContext('2d'); wg.fillStyle = '#a5693a'; wg.fillRect(0, 0, 1024, 128);
for (let i = 0; i < 130; i++) { wg.strokeStyle = `rgba(${60 + rnd() * 50 | 0},${25 + rnd() * 25 | 0},10,${.08 + rnd() * .2})`; wg.lineWidth = 1 + rnd() * 3; const y = rnd() * 128; wg.beginPath(); wg.moveTo(0, y); wg.bezierCurveTo(300, y + rnd() * 16 - 8, 700, y + rnd() * 16 - 8, 1024, y); wg.stroke(); }
const wt = new T.CanvasTexture(wc); wt.colorSpace = T.SRGBColorSpace; const wood = new T.MeshStandardMaterial({ map: wt, roughness: .38 });
for (const x of [-1, 1]) { const b = add(new RoundedBoxGeometry(PL + 1.4, 2, .7, 4, .15), wood, [x * (PW / 2 + .35), .3, cz]); b.rotation.y = Math.PI / 2; }
add(new RoundedBoxGeometry(PW + 1.4, 3.1, .7, 4, .15), wood, [0, .7, -24.4]);
// fibras del tapete junto al balón
const N = 26000, bl = new T.InstancedMesh(new T.ConeGeometry(.012, .11, 3), mat('#ffffff', { roughness: 1, envMapIntensity: .3 }), N), M = new T.Matrix4(), Q = new T.Quaternion(), E = new T.Euler(), C = new T.Color();
for (let i = 0; i < N; i++) { const r = 5 * Math.sqrt(rnd()), a = rnd() * 6.283, z = Math.sin(a) * r; E.set(rnd() * .8 - .4, 0, rnd() * .8 - .4); M.compose(V3(Math.cos(a) * r, .04, z + .5), Q.setFromEuler(E), V3(1, .5 + rnd() * .8, 1)); bl.setMatrixAt(i, M); bl.setColorAt(i, Math.abs(z + .5 + BZ + 20) < .05 ? C.set('#f2f2ea') : C.setHSL(.285 + rnd() * .035, .55, .1 + rnd() * .09)); }
bl.position.z = BZ; bl.receiveShadow = true; bl.frustumCulled = false; S.add(bl);

// muñecos de futbolín
const steel = mat('#dfe3e8', { metalness: 1, roughness: .18 });
function player(shirt, shorts, hair, n) {
  const P = new T.Group(), gloss = { roughness: .22 }, sk = mat('#e0a27a', gloss), sh = mat(shirt, gloss);
  add(new T.CapsuleGeometry(.3, .42, 8, 24), sh, [0, 1.28, 0], P).scale.set(1.12, 1, .74);
  add(new T.CylinderGeometry(.3, .33, .32, 24), mat(shorts, gloss), [0, .86, 0], P).scale.z = .76;
  for (const x of [-.15, .15]) { add(new T.CapsuleGeometry(.115, .5, 6, 16), sk, [x, .5, 0], P); add(new T.CylinderGeometry(.125, .125, .3, 16), sh, [x, .34, 0], P); add(new RoundedBoxGeometry(.24, .2, .44, 4, .09), mat('#1d1d20', gloss), [x, .12, .06], P); }
  for (const x of [-1, 1]) { const a = add(new T.CapsuleGeometry(.095, .5, 6, 16), sh, [x * .4, 1.2, 0], P); a.rotation.z = x * .1; add(new T.SphereGeometry(.1, 16, 12), sk, [x * .435, .88, 0], P); }
  add(new T.CylinderGeometry(.1, .12, .16, 16), sk, [0, 1.76, 0], P); add(new T.SphereGeometry(.24, 32, 24), sk, [0, 1.98, 0], P); add(new T.SphereGeometry(.255, 32, 20, 0, 6.283, 0, 1.45), mat(hair, { roughness: .5 }), [0, 2.0, -.03], P).rotation.x = -.35;
  for (const x of [-.08, .08]) add(new T.SphereGeometry(.03, 12, 8), mat('#151515', gloss), [x, 2.0, .222], P);
  return P;
}
const rods = [], rod = (y, z) => { const r = add(new T.CylinderGeometry(.085, .085, PW + 5, 20), steel, [0, y, z]); r.rotation.z = Math.PI / 2; rods.push(r); };
const wall = []; ['#2a1a12', '#6b3d1c', '#1a1512', '#b98237'].forEach((h, i) => { const p = player('#c9292b', '#f3f0e8', h); p.position.set(-1.75 + i * 1.02, .12, -9.15); S.add(p); wall.push(p); }); rod(1.45, -9.15);
const gk = player('#f0b429', '#22252b', '#3a2416'); gk.position.set(-.3, .12, -19.2); S.add(gk); rod(1.45, -19.2);

// portería y red
const post = mat('#fbfbf8', { roughness: .25 }); for (const x of [-3.66, 3.66]) add(new T.CylinderGeometry(.1, .1, 2.54, 20), post, [x, 1.27, -20]);
const bar = add(new T.CylinderGeometry(.1, .1, 7.52, 20), post, [0, 2.5, -20]); bar.rotation.z = Math.PI / 2;
const net = [], nm = new T.LineBasicMaterial({ color: '#f4f4f0', transparent: true, opacity: .55 }), BU = V3({ panenka: .15, sinrosca: -2.4, rasa: 2.7, vaselina: 1.3, escuadra: -3.0, colocado: 3.1, cruzado: -3.1, trivela: 2.6, rosca: -2.9, fuerte: 2.8, palocorto: -2.6, centro: 0, bote: 2.4, mediavolea: -2.7, paradinha: -3.0 }[TR], { panenka: .8, sinrosca: 1.45, rasa: .4, vaselina: .7, escuadra: 2.15, colocado: .4, cruzado: .4, trivela: 1.3, rosca: 2.0, fuerte: 2.1, palocorto: 1.7, centro: 1.2, bote: .7, mediavolea: .9, paradinha: .4 }[TR], -21.9);
const nd = (x, y, k) => { const d = Math.hypot(x - BU.x, y - BU.y); return -21.6 - k * 1.0 * Math.exp(-d * d * 1.6); };
const lines = []; for (let x = -3.66; x <= 3.67; x += .244) lines.push([x, null]); for (let y = 0; y <= 2.5; y += .25) lines.push([null, y]);
for (const [x, y] of lines) { const n = 30, geo = new T.BufferGeometry(); geo.setAttribute('position', new T.BufferAttribute(new Float32Array((n + 1) * 3), 3)); const l = new T.Line(geo, nm); l.frustumCulled = false; l.userData = { x, y, n }; S.add(l); net.push(l); }
const side = []; for (let i = 0; i <= 10; i++) { const y = i * .25; for (const x of [-3.66, 3.66]) side.push(x, y, -20, x, y, -21.6); } for (let x = -3.66; x <= 3.67; x += .244) side.push(x, 2.5, -20, x, 2.5, -21.6);
S.add(new T.LineSegments(new T.BufferGeometry().setAttribute('position', new T.Float32BufferAttribute(side, 3)), nm));
function setNet(k) { for (const l of net) { const a = l.geometry.attributes.position, { x, y, n } = l.userData; for (let i = 0; i <= n; i++) { const px = x ?? -3.66 + 7.32 * i / n, py = y ?? 2.5 * i / n; a.setXYZ(i, px, py, nd(px, py, k)); } a.needsUpdate = true; } }

// balón: 12 pentágonos y 20 hexágonos con costuras hundidas
const r = .3, ph = (1 + Math.sqrt(5)) / 2, pent = [], hex = []; for (const a of [-1, 1]) for (const b of [-ph, ph]) pent.push(V3(0, a, b), V3(a, b, 0), V3(b, 0, a)); pent.forEach(v => v.normalize());
for (let i = 0; i < 12; i++) for (let j = i + 1; j < 12; j++) for (let k = j + 1; k < 12; k++) if (pent[i].dot(pent[j]) > .4 && pent[j].dot(pent[k]) > .4 && pent[i].dot(pent[k]) > .4) hex.push(pent[i].clone().add(pent[j]).add(pent[k]).normalize());
const bg = new T.IcosahedronGeometry(1, 60), bp = bg.attributes.position, bc = new Float32Array(bp.count * 3), v = V3(); 
for (let i = 0; i < bp.count; i++) { v.fromBufferAttribute(bp, i).normalize(); const c = [...pent.map(p => [Math.acos(Math.min(1, v.dot(p))) + .045, 1]), ...hex.map(p => [Math.acos(Math.min(1, v.dot(p))), 0])].sort((a, b) => a[0] - b[0]), e = c[1][0] - c[0][0], seam = Math.min(1, e / .045), w = seam < .45 ? [.1, .1, .1] : c[0][1] ? [.025, .025, .03] : [.93, .92, .88]; bc.set(w, i * 3); v.multiplyScalar(r * (.978 + .022 * Math.sqrt(seam))); bp.setXYZ(i, v.x, v.y, v.z); }
bg.setAttribute('color', new T.BufferAttribute(bc, 3)); bg.computeVertexNormals();
{ const nn = bg.attributes.normal; for (let i = 0; i < bp.count; i++) { v.fromBufferAttribute(bp, i).normalize(); nn.setXYZ(i, v.x, v.y, v.z); } }
const ball = new T.Group(), skin = new T.Group(); ball.add(skin); S.add(ball); add(bg, new T.MeshStandardMaterial({ vertexColors: true, roughness: .34 }), null, skin);
// cara de Tikitaka (solo al final)
const face = new T.Group(); ball.add(face); for (const x of [-.1, .1]) { const e = add(new T.SphereGeometry(.082, 28, 20), mat('#ffffff', { roughness: .12 }), [x, .06, .262], face); e.scale.set(1, 1.2, .5); const p = add(new T.SphereGeometry(.043, 20, 16), mat('#101010', { roughness: .08 }), [x * .86, .055, .3], face); p.scale.z = .5; add(new T.SphereGeometry(.013, 10, 8), new T.MeshBasicMaterial({ color: '#fff' }), [x * .86 + .015, .08, .32], face); const b = add(new T.CapsuleGeometry(.014, .08, 6, 10), mat('#101010'), [x * 1.08, .19, .235], face); b.rotation.z = Math.PI / 2 + Math.sign(x) * -.25; }
{ const m = add(new T.TorusGeometry(.065, .014, 10, 28, Math.PI), mat('#101010'), [0, -.055, .292], face); m.rotation.z = Math.PI; m.rotation.x = .2; }
// punto de golpeo
const hitDir = { panenka: V3(0, -.42, .9), sinrosca: V3(.03, -.1, 1), rasa: V3(.04, .04, 1), vaselina: V3(0, -.46, .88), escuadra: V3(0, -.14, 1), colocado: V3(.05, .04, 1), cruzado: V3(.07, .04, 1), trivela: V3(-.38, .05, 1), rosca: V3(.32, .05, 1), fuerte: V3(0, -.05, 1), palocorto: V3(0, .3, 1), centro: V3(0, -.1, 1), bote: V3(0, .14, 1), mediavolea: V3(0, .04, 1), paradinha: V3(-.05, .04, 1) }[TR].normalize(), dot = new T.Group(); ball.add(dot); const hm = new T.MeshBasicMaterial({ color: '#ff3b2f', transparent: true, depthTest: true, side: T.DoubleSide });
const d1 = new T.Mesh(new T.CircleGeometry(.055, 40), hm), d2 = new T.Mesh(new T.RingGeometry(.08, .095, 48), hm.clone()); dot.add(d1, d2); dot.position.copy(hitDir).multiplyScalar(r + .012); dot.lookAt(hitDir.clone().multiplyScalar(5));

// bota (interior del pie derecho)
const mkBoot = () => { const B = new T.Group(), k = mat('#1a1b20', { roughness: .32 }), red = mat('#e23a2e', { roughness: .3 }), wh = mat('#f4f2ec', { roughness: .45 });
  // cuerpo por secciones: [x, medio ancho, altura, desvío lateral] del talón a la puntera
  const st = [[-.47, .02, .2, 0], [-.45, .1, .36, 0], [-.4, .15, .47, 0], [-.3, .175, .54, 0], [-.15, .175, .56, 0], [0, .172, .52, 0], [.12, .18, .45, .005], [.25, .2, .37, .012], [.4, .215, .3, .018], [.54, .2, .24, .015], [.65, .16, .19, .005], [.72, .1, .14, -.005], [.755, .02, .08, -.01]];
  const loft = (S, lift, grow, yMax) => { const n = 40, m = 48, P = [], ix = [], cr = new T.CatmullRomCurve3(S.map(a => V3(a[1], a[2], a[3]))), cx = new T.CatmullRomCurve3(S.map(a => V3(a[0], 0, 0)));
    for (let i = 0; i <= m; i++) { const q = cr.getPoint(i / m), x = cx.getPoint(i / m).x; for (let j = 0; j <= n; j++) { const a = j / n * 6.2832, c = Math.cos(a), d = Math.sin(a), e = v => Math.sign(v) * Math.pow(Math.abs(v), .72), h = Math.min(q.y, yMax) / 2; P.push(x * (1 + grow * .12), lift + h + e(d) * (h + grow), q.z + e(c) * (q.x + grow) * (d > 0 ? 1 - d * .28 : 1)); } }
    for (let i = 0; i < m; i++) for (let j = 0; j < n; j++) { const a = i * (n + 1) + j, b = a + n + 1; ix.push(a, a + 1, b, b, a + 1, b + 1); } const o = new T.BufferGeometry(); o.setAttribute('position', new T.Float32BufferAttribute(P, 3)); o.setIndex(ix); o.computeVertexNormals(); return o; };
  k.side = wh.side = T.DoubleSide; add(loft(st, 0, 0, 9), k, null, B); add(loft(st, -.045, .014, .075), wh, null, B);
  for (const [x, z] of [[-.32, .1], [-.32, -.1], [.26, .13], [.26, -.13], [.5, .1], [.5, -.1]]) add(new T.CylinderGeometry(.038, .026, .1, 14), red, [x, -.1, z], B);
  for (let i = 0; i < 5; i++) { const x = .1 + i * .07, y = .47 - i * .046, l = add(new T.CapsuleGeometry(.013, .13, 4, 10), wh, [x, y, 0], B); l.rotation.x = Math.PI / 2; }
  for (const z of [-1, 1]) add(new T.TubeGeometry(new T.CatmullRomCurve3([V3(-.3, .16, z * .175), V3(-.1, .15, z * .177), V3(.08, .2, z * .172), V3(.2, .3, z * .15)]), 24, .022, 10), red, null, B);
  const sock = mat('#c9292b', { roughness: .95 }); add(new T.LatheGeometry([[.165, .4], [.17, .52], [.158, .62], [.165, .8], [.2, 1.1], [.215, 1.5], [.2, 2.1]].map(a => new T.Vector2(...a)), 36), sock, [-.17, 0, 0], B); const cu = add(new T.TorusGeometry(.168, .028, 12, 36), k, [-.17, .55, 0], B); cu.rotation.x = Math.PI / 2; return B; };
const boot = mkBoot(), stay = mkBoot(); S.add(boot, stay);

// trayectoria de cada truco (el último punto está en la red)
const path = {
  panenka: () => new T.CubicBezierCurve3(V3(0, r, BZ), V3(0, 3.3, -12.5), V3(.1, 3.3, -17), V3(.15, .8, -21.75)),
  sinrosca: () => new T.CatmullRomCurve3([V3(0, r, 0), V3(.4, 1.9, -4.6), V3(-.35, 3.0, -8.8), V3(.55, 3.0, -12.4), V3(-.25, 2.6, -15.6), V3(-1.1, 2.0, -18.6), V3(-2.4, 1.45, -21.75)]),
  rasa: () => new T.CubicBezierCurve3(V3(0, r, 0), V3(.1, r, -7), V3(.6, r, -14), V3(2.7, r, -21.75)),
  vaselina: () => new T.CubicBezierCurve3(V3(0, r, BZ), V3(.3, 5.3, -9.5), V3(.8, 4.6, -16), V3(1.3, .7, -21.75)),
  escuadra: () => new T.CubicBezierCurve3(V3(0, r, BZ), V3(-.8, 1.2, -13), V3(-2.0, 2.05, -18), V3(-3.0, 2.15, -21.75)),
  colocado: () => new T.CubicBezierCurve3(V3(0, r, BZ), V3(.8, r, -13), V3(2.0, r, -18), V3(3.1, r, -21.75)),
  cruzado: () => new T.CubicBezierCurve3(V3(0, r, 0), V3(-.6, r, -8), V3(-1.8, r, -15), V3(-3.1, r, -21.75)),
  rosca: () => new T.CatmullRomCurve3([V3(0, r, 0), V3(.9, 1.6, -5), V3(1.0, 2.6, -10), V3(.2, 2.9, -15), V3(-1.6, 2.5, -19), V3(-2.9, 2.0, -21.75)]),
  fuerte: () => new T.CubicBezierCurve3(V3(0, r, 0), V3(.6, 1.0, -7), V3(1.8, 1.9, -15), V3(2.8, 2.1, -21.75)),
  palocorto: () => new T.CubicBezierCurve3(V3(0, r, 0), V3(-.6, 3.5, -7), V3(-1.6, 3.7, -13), V3(-2.6, 1.7, -21.75)),
  centro: () => new T.CubicBezierCurve3(V3(0, r, BZ), V3(0, 1.0, -13), V3(0, 1.2, -18), V3(0, 1.2, -21.75)),
  bote: () => new T.CatmullRomCurve3([V3(0, r, 0), V3(.55, .95, -5), V3(1.25, .75, -10.5), V3(1.85, r, -16.3), V3(2.15, .62, -19), V3(2.4, .7, -21.75)]),
  mediavolea: () => new T.CubicBezierCurve3(V3(0, r, 0), V3(-.6, .95, -8), V3(-1.7, 1.05, -15), V3(-2.7, .9, -21.75)),
  paradinha: () => new T.CubicBezierCurve3(V3(0, r, BZ), V3(-.8, r, -13), V3(-2.0, r, -18), V3(-3.0, r, -21.75)),
  trivela: () => new T.CatmullRomCurve3([V3(0, r, 0), V3(-1.2, 1.6, -4.5), V3(-1.6, 2.65, -9.2), V3(-.6, 2.9, -13), V3(1.2, 2.3, -17.5), V3(2.6, 1.3, -21.75)]),
}[TR](), PN = 160, pp = path.getSpacedPoints(PN);
const tg = new T.BufferGeometry(); tg.setAttribute('position', new T.BufferAttribute(new Float32Array((PN + 1) * 6), 3)); { const ix = []; for (let i = 0; i < PN; i++) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); tg.setIndex(ix); }
const trail = new T.Mesh(tg, new T.MeshBasicMaterial({ color: '#ffd23c', side: T.DoubleSide, transparent: true, opacity: .92 })); trail.frustumCulled = false; S.add(trail);
const guia = new T.Group(); S.add(guia); { // trayectoria falsa, a puntos: lo que esperan o lo que no hay que hacer
  const g = TR === 'rasa' ? new T.CubicBezierCurve3(V3(0, r, 0), V3(-.4, 4.6, -6), V3(-.2, 4.8, -13), V3(1.8, 1.9, -20)) : TR === 'cruzado' ? new T.CubicBezierCurve3(V3(0, r, 0), V3(-.5, 3.0, -8), V3(-1, 4.2, -15), V3(-1.5, 3.8, -21)) : TR === 'escuadra' ? new T.LineCurve3(V3(0, r, BZ), V3(-1.5, .7, -19.2)) : TR === 'trivela' || TR === 'palocorto' ? new T.LineCurve3(V3(0, r, 0), V3(0, 1.5, -9)) : TR === 'rosca' ? new T.LineCurve3(V3(0, r, 0), V3(0, 1.3, -18.9)) : TR === 'fuerte' ? new T.CubicBezierCurve3(V3(0, r, 0), V3(.3, 3.0, -8), V3(.8, 4.4, -15), V3(1.2, 4.0, -21)) : TR === 'centro' ? new T.LineCurve3(V3(0, r, BZ), V3(-2.6, .5, -19.4)) : TR === 'bote' ? new T.LineCurve3(V3(0, r, 0), V3(.1, 1.35, -18.9)) : TR === 'mediavolea' ? new T.CubicBezierCurve3(V3(0, r, 0), V3(-.2, 3.4, -8), V3(-.6, 5.0, -15), V3(-.9, 4.6, -21)) : new T.LineCurve3(V3(0, r, BZ), V3(.1, .75, -11.4));
  const n = TR === 'rasa' ? 34 : TR === 'cruzado' || TR === 'fuerte' || TR === 'mediavolea' ? 24 : 12; for (let i = 1; i <= n; i++) { const m = new T.Mesh(new T.SphereGeometry(.11, 12, 10), new T.MeshBasicMaterial({ color: TR === 'rasa' ? '#ffd23c' : '#ff5a4a' })); m.position.copy(g.getPointAt(i / n)); guia.add(m); } }
const air = new T.Group(); ball.parent.add(air); for (let i = 0; i < 3; i++) { const a = new T.Group(), m = new T.MeshBasicMaterial({ color: '#bfe6ff', transparent: true, opacity: .9 }); const c = new T.Mesh(new T.CylinderGeometry(.022, .022, .42, 10), m), h = new T.Mesh(new T.ConeGeometry(.07, .15, 16), m); c.rotation.z = h.rotation.z = Math.PI / 2; h.position.x = -.27; a.add(c, h); a.position.set(0, (i - 1) * .2, 0); air.add(a); }
const cam = new T.PerspectiveCamera(42, W / H, .05, 90);
function setTrail(u, w = .045) { const n = Math.max(1, Math.round(u * PN)), a = tg.attributes.position, up = V3(0, 1, 0); for (let i = 0; i <= PN; i++) { const k = Math.min(i, n), p = pp[k], tn = pp[Math.min(PN, k + 1)].clone().sub(pp[Math.max(0, k - 1)]).normalize(), sd = cam.position.clone().sub(p).cross(tn).normalize().multiplyScalar(w * (.25 + .75 * k / n)); a.setXYZ(i * 2, p.x + sd.x, p.y + sd.y, p.z + sd.z); a.setXYZ(i * 2 + 1, p.x - sd.x, p.y - sd.y, p.z - sd.z); } a.needsUpdate = true; tg.setDrawRange(0, n * 6); trail.visible = u > .01; if (window.CUT) tg.setDrawRange(Math.max(0, n - window.CUT) * 6, Math.min(n, window.CUT) * 6); }
const at = u => { const f = Math.min(1, Math.max(0, u)) * PN, i = Math.min(PN - 1, Math.floor(f)), p = pp[i].clone().lerp(pp[i + 1], f - i); p.y = Math.max(r, p.y); return p; };
const sm = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); }, mix = (a, b, k) => a + (b - a) * k;

const gaps = [.45, .25, .35, .3, .35, .75, .9]; let T0 = 0; const SH = voz.map((x, i) => { const o = { t: T0, d: x.d + gaps[i], w: x.w }; T0 += o.d; return o; }); window.DUR = T0; window.SHOTS = SH.map(x => [x.t, x.d]);
const G = TR === 'panenka' ? 4 : 5, TC = TR === 'panenka' ? 1.45 : 1.12; // escena del gol y segundo en que entra
function pose(t) {
  let i = SH.length - 1; while (i && t < SH[i].t) i--; const D = SH[i].d, own = t - SH[i].t, k = Math.min(1, own / D), L = t - SH[Math.min(i, G)].t;
  face.visible = dot.visible = air.visible = boot.visible = stay.visible = guia.visible = false; rods.forEach(x => x.visible = false); setNet(0); let u = 0, spin = 0, show = 0, look = V3(0, 1, -12); cam.fov = 42; window.CUT = 0;
  const falta = TR === 'sinrosca' || TR === 'rasa' || TR === 'trivela' || TR === 'palocorto' || TR0 === 'ceni', O = V3(0, 0, BZ), at0 = (x, y, z) => V3(x, y, z).add(O), wv = Math.sin(L * 9);
  gk.position.set(0, .12, -19.2); gk.rotation.set(0, 0, 0); wall.forEach(p => { p.visible = falta; p.position.y = .12; });
  const tirarse = (a, d) => { gk.position.x = d * 1.55 * a; gk.position.y = .12 + .25 * Math.sin(Math.PI * Math.min(1, a)); gk.rotation.z = -d * 1.25 * a; };
  const saltar = (a, b, h = .85) => wall.forEach((p, j) => p.position.y = .12 + h * Math.sin(Math.PI * sm(a + j * .02, b + j * .02, L)));
  const punto = () => { cam.position.copy(at0(mix(.36, .16, k), mix(.42, .34, k), mix(1.75, 1.45, k))); look = at0(.02, .16, 0); cam.fov = 43; dot.visible = L > .2; const p = sm(.2, .45, L); dot.scale.setScalar(p || .001); const w = (L * 1.6) % 1; d2.scale.setScalar(1 + w * .7); d2.material.opacity = 1 - w; };
  // tipo: 'interior', 'empeine' (se frena tras el golpe) o 'picar' (la punta entra por debajo)
  const golpe = (tipo, c, v) => { const a = L < c ? sm(.05, c, L) : 1, f = Math.max(0, L - c); boot.visible = true; boot.scale.setScalar(.82);
    if (tipo === 'interior') { boot.position.copy(V3(1.25, .34, 1.75).lerp(V3(.47, .26, .4), a * a)).addScaledVector(V3(-.35, .3, -1.1), sm(0, 1.1, f) * 1.1); boot.rotation.set(0, mix(.2, .72, a) + f * .35, mix(-.25, .02, a) + f * .25, 'YXZ'); }
    if (tipo === 'empeine') { boot.position.copy(V3(.12, .95, 2.1).lerp(V3(.04, .4, .8), a * a)).addScaledVector(V3(0, .05, -.22), sm(0, .18, f)); boot.rotation.set(0, Math.PI / 2, mix(-1.15, -.62, a * a), 'YXZ'); }
    if (tipo === 'picar') { boot.position.copy(V3(.1, .3, 1.9).lerp(V3(.02, .13, .78), a * a)).addScaledVector(V3(0, .1, -.16), sm(0, .22, f)); boot.rotation.set(0, Math.PI / 2, mix(-.3, -.04, a * a) + .2 * sm(0, .25, f), 'YXZ'); }
    if (tipo === 'exterior') { boot.position.copy(V3(-1.3, .34, 1.6).lerp(V3(-.5, .26, .36), a * a)).addScaledVector(V3(.4, .3, -1.1), sm(0, 1.1, f) * 1.1); boot.rotation.set(0, mix(2.0, 2.45, a) - f * .3, mix(.25, -.02, a) - f * .2, 'YXZ'); }
    boot.position.add(O); u = f * v; const b = at(u); if (tipo === 'interior') { cam.position.copy(at0(-1.7 + k * .2, 1.5, -.95 - k * .3)); look = at0(.22 - f * .1, .2, -f * .6); cam.fov = 40; } else if (tipo === 'exterior') { cam.position.copy(at0(1.7 - k * .2, 1.5, -.95 - k * .3)); look = at0(-.22 + f * .1, .2, -f * .6); cam.fov = 40; } else { cam.position.copy(at0(-1.9 + k * .1, .85, -1.55 - k * .25)); look = at0(.05, .36, .3).lerp(b, .3); cam.fov = 50; } };
  const seguir = (u0, u1, dy = .45, back = 2.7) => { u = mix(u0, u1, k); show = u; const b = at(u); cam.position.set(b.x * .5 + .35, b.y + dy, b.z + back); look = b.clone(); look.y -= .4; look.z -= 1; cam.fov = 46; window.CUT = 42; };
  const flechas = d => { air.visible = true; air.position.copy(at(u)).add(V3(d * .85, 0, 0)); air.rotation.y = d > 0 ? 0 : Math.PI; };
  // desde detrás de la portería
  const gol = (u0, c = TC) => { u = L < c ? mix(u0, 1, Math.pow(L / c, .95)) : 1; show = u; const e = BU.x, d = 1; cam.position.set(e + d * mix(3.0, 2.2, sm(0, c, L)), mix(3.9, 2.3, sm(0, c, L)), -23.75); look = V3(e * .5, 1.7, -13).lerp(V3(e, BU.y, -21.5), sm(.45, c + .1, L)); cam.fov = 50; if (L > c) { const f = L - c; setNet(Math.exp(-f * 3) * (1 + .3 * Math.sin(f * 14))); } };
  const corto = (x, m = .8) => x * (1 - Math.pow(1 - Math.min(1, L / m), 2.2));
  if (TR === 'panenka') {
    if (i === 0) { u = corto(.5, 1.5); show = u; spin = u * 6; cam.position.set(-.7 + k * .35, 2.0, BZ + 5.6 - k * .5); look = V3(.05, 1.35, -20); cam.fov = 36; }
    if (i === 1) { boot.visible = stay.visible = true; const w = L * 11, z = mix(3.6, 1.0, k); for (const [o, x, h] of [[boot, .3, w], [stay, -.3, w + Math.PI]]) { o.scale.setScalar(.82); o.position.set(x, .12 + Math.max(0, Math.sin(h)) * .55, z + Math.cos(h) * .5).add(O); o.rotation.set(0, Math.PI / 2, -Math.max(0, Math.sin(h)) * .55, 'YXZ'); } cam.position.copy(at0(-1.7 + k * .3, .55, -1.7)); look = at0(.1, .6, .62); cam.fov = 58; }
    if (i === 2) { tirarse(sm(.25, .85, L), 1); cam.position.set(-.3, 1.7, -10.4 - k * .6); look = V3(1.15, 1.2, -20); cam.fov = 50; u = 0; }
    if (i === 3) { golpe('picar', 1.0, .085); spin = -Math.max(0, L - 1.0) * 5; }
    if (i >= 4) { gol(.12); spin = u * 5; tirarse(1, 1); }
  }
  if (TR === 'sinrosca') {
    if (i === 0) { u = corto(.62, 1.7); show = u; cam.position.set(-.3 + k * .2, 2.5, 5.2 - k * .5); look = V3(.05, 1.6, -10); cam.fov = 40; }
    if (i === 1) { seguir(.12, .34, .35, 2.1); show = 0; }
    if (i === 2) punto();
    if (i === 3) { golpe('empeine', 1.0, .04); }
    if (i === 4) { seguir(.2, .74); const tn = at(u + .02).x - at(u - .02).x; if (L > .5) flechas(tn > 0 ? -1 : 1); }
    if (i >= 5) { gol(.3); tirarse(sm(.45, 1.1, L), 1); gk.position.x -= .7; }
  }
  if (TR === 'rasa') {
    if (i === 0) { u = corto(.31, .9); show = u; spin = u * 60; saltar(.05, 3.2, .95); cam.position.set(-1.5 + k * .4, 1.15, 4.4 - k * .6); look = V3(0, 1.0, -9); cam.fov = 41; }
    if (i === 1) { cam.position.set(-4.4 + k * .4, 4.6, 6.4); look = V3(-.1, 1.5, -8); cam.fov = 46; guia.visible = true; guia.children.forEach((m, j) => m.visible = j < (L - .2) * 28); }
    if (i === 2) punto();
    if (i === 3) { golpe('interior', 1.0, .1); spin = Math.max(0, L - 1.0) * 20; }
    if (i === 4) { u = mix(.24, .62, k); show = u; spin = u * 60; const m = .42 * D; saltar(m - .75, m + .75, .95); cam.position.set(2.9, .75, -5.9 - k * .8); look = V3(.05, .75, -9.2); cam.fov = 50; }
    if (i >= 5) { gol(.45, 1.12); spin = 30 + u * 50; saltar(-.4, .5, .6); tirarse(sm(.75, 1.25, L) * .75, 1); }
  }
  if (TR === 'vaselina') {
    const sale = z => gk.position.set(0, .12 + Math.abs(wv) * .07, z);
    if (i === 0) { sale(mix(-18.5, -12.4, sm(0, 1.3, L))); cam.position.set(-.8 + k * .3, 1.75, BZ + 4.6 - k * .5); look = V3(.05, 1.0, -14); cam.fov = 40; }
    if (i === 1) { sale(-11.8); gk.position.y = .12; cam.position.set(-3.0 + k * .3, 2.9, -1.6); look = V3(.05, .75, -9); cam.fov = 46; guia.visible = true; guia.children.forEach((m, j) => m.visible = j < (L - .3) * 13); }
    if (i === 2) { punto(); sale(-11.8); gk.position.y = .12; }
    if (i === 3) { sale(-11.8); golpe('picar', 1.0, .08); spin = -Math.max(0, L - 1.0) * 6; }
    if (i === 4) { u = mix(.1, .62, k); show = u; spin = -u * 14; sale(-11.4); gk.position.y = .12 + .35 * Math.sin(Math.PI * sm(.4, 1.3, L)); cam.position.set(-6.9, 2.1, -7.4 - k * 1.2); look = V3(.3, 2.35, mix(at(u).z, -11.4, .5)); cam.fov = 58; }
    if (i >= 5) { gol(.55, 1.12); spin = -u * 14; gk.position.set(.1, .12, -12.5); gk.rotation.y = Math.PI * sm(.1, .6, L); }
  }
  if (TR === 'escuadra') {
    if (i === 0) { u = corto(.5, 1.5); show = u; spin = u * 6; cam.position.set(-.7 + k * .35, 2.0, BZ + 5.6 - k * .5); look = V3(-.7, 1.5, -20); cam.fov = 36; }
    if (i === 1) { cam.position.set(-.4, 2.6, BZ + 4.2 - k * .4); look = V3(-.7, 1.1, -19); cam.fov = 40; guia.visible = true; guia.children.forEach((m, j) => m.visible = j < (L - .2) * 13); tirarse(sm(.7, 1.4, L) * .9, -1); }
    if (i === 2) punto();
    if (i === 3) { golpe('empeine', 1.0, .07); }
    if (i === 4) { seguir(.12, .66, .45, 2.7); }
    if (i >= 5) { gol(.6); tirarse(sm(.15, .9, L) * .85, -1); }
  }
  if (TR === 'colocado') {
    const amaga = a => { gk.position.x = -.45 * a; gk.rotation.z = .18 * a; };
    if (i === 0) { u = corto(.5, 1.5); show = u; spin = u * 30; cam.position.set(-.7 + k * .35, 1.6, BZ + 5.6 - k * .5); look = V3(.6, 1.1, -20); cam.fov = 36; }
    if (i === 1) { amaga(sm(.3, 1.3, L)); cam.position.set(.6, 1.9, BZ + 3.2 - k * .3); look = V3(-.6, 1.0, -19); cam.fov = 42; }
    if (i === 2) { punto(); amaga(1); }
    if (i === 3) { amaga(1); golpe('interior', 1.0, .09); spin = Math.max(0, L - 1.0) * 20; }
    if (i === 4) { amaga(1); seguir(.14, .66, .3, 2.4); spin = u * 60; }
    if (i >= 5) { gol(.55, 1.12); spin = 30 + u * 40; tirarse(sm(0, .6, L), -1); }
  }
  if (TR === 'cruzado') {
    const gx = () => gk.position.x = 1.0;
    if (i === 0) { gx(); u = corto(.4, 1.2); show = u; spin = u * 30; cam.position.set(1.4 - k * .3, 1.4, 4.4 - k * .6); look = V3(-.9, .8, -14); cam.fov = 41; }
    if (i === 1) { gx(); cam.position.set(-4.4 + k * .4, 4.6, 6.4); look = V3(-.6, 2.0, -10); cam.fov = 46; guia.visible = true; guia.children.forEach((m, j) => m.visible = j < (L - .2) * 24); }
    if (i === 2) { gx(); punto(); }
    if (i === 3) { gx(); golpe('interior', 1.0, .1); spin = Math.max(0, L - 1.0) * 20; }
    if (i === 4) { gx(); seguir(.2, .68, .35, 2.4); spin = u * 60; }
    if (i >= 5) { gol(.5, 1.12); spin = 30 + u * 50; tirarse(sm(.45, 1.05, L) * .9, -1); gk.position.x += 1.0; }
  }
  if (TR === 'trivela') {
    gk.position.x = -.9;
    if (i === 0) { u = corto(.62, 1.7); show = u; spin = u * 10; cam.position.set(-.3 + k * .2, 2.5, 5.2 - k * .5); look = V3(.05, 1.6, -10); cam.fov = 40; }
    if (i === 1) { cam.position.set(-4.4 + k * .4, 4.6, 6.4); look = V3(-.1, 1.5, -8); cam.fov = 46; guia.visible = true; guia.children.forEach((m, j) => m.visible = j < (L - .2) * 13); }
    if (i === 2) punto();
    if (i === 3) { golpe('exterior', 1.0, .05); spin = -Math.max(0, L - 1.0) * 8; }
    if (i === 4) { seguir(.2, .74); spin = -u * 20; }
    if (i >= 5) { gol(.3); spin = -u * 20; tirarse(sm(.6, 1.2, L) * .8, 1); gk.position.x -= .9; }
  }
  if (TR === 'paradinha') {
    const pa = .5 * D; // frena aquí
    if (i === 0) { u = corto(.5, 1.5); show = u; spin = u * 30; cam.position.set(.7 - k * .35, 1.6, BZ + 5.6 - k * .5); look = V3(-.6, 1.1, -20); cam.fov = 36; }
    if (i === 1) { boot.visible = stay.visible = true; const w = Math.min(L, pa) * 11, z = mix(3.6, 1.25, Math.min(1, L / pa)); for (const [o, x, h] of [[boot, .3, w], [stay, -.3, w + Math.PI]]) { o.scale.setScalar(.82); const lift = L > pa ? 0 : Math.max(0, Math.sin(h)); o.position.set(x, .12 + lift * .55, z + (L > pa ? 0 : Math.cos(h) * .5)).add(O); o.rotation.set(0, Math.PI / 2, -lift * .55, 'YXZ'); }
      if (L < pa) { cam.position.copy(at0(-1.7 + k * .3, .55, -1.7)); look = at0(.1, .6, .62); cam.fov = 58; } else { tirarse(sm(pa + .1, pa + .75, L), 1); boot.visible = stay.visible = false; cam.position.set(-.9 + k * .2, 2.4, BZ + 3.8 - k * .4); look = V3(.4, .9, -19.5); cam.fov = 42; } }
    if (i === 2) { punto(); tirarse(1, 1); }
    if (i === 3) { tirarse(1, 1); golpe('interior', 1.0, .09); spin = Math.max(0, L - 1.0) * 20; }
    if (i === 4) { tirarse(1, 1); seguir(.14, .66, .3, 2.4); spin = u * 60; }
    if (i >= 5) { gol(.55, 1.12); spin = 30 + u * 40; tirarse(1, 1); }
  }
  const GEN = { rosca: ['interior', .1, -1, 1.2, 20], fuerte: ['empeine', .1, 1, .6, 6], palocorto: ['empeine', .05, -1, 1.1, -8], centro: ['empeine', .08, -1, 0, 6], bote: ['empeine', .095, -1, .7, 6], mediavolea: ['empeine', .1, -1, 1.0, 6] }[TR];
  if (GEN) { const [tipo, vel, dir, late, sp] = GEN, pen = TR === 'centro';
    if (i === 0) { u = corto(pen ? .5 : .55, 1.5); show = u; spin = u * sp; cam.position.set(-.5 + k * .3, pen ? 2.0 : 2.3, BZ + 5.2 - k * .5); look = V3(BU.x * .4, 1.4, -14); cam.fov = 38; }
    if (i === 1) { cam.position.set(-4.4 + k * .4, 4.6, BZ + 6.4); look = V3(-.1, 1.5, BZ - 8); cam.fov = 46; guia.visible = true; guia.children.forEach((m, j) => m.visible = j < (L - .2) * (guia.children.length + 1)); if (pen) tirarse(sm(.8, 1.5, L) * .9, -1); }
    if (i === 2) punto();
    if (i === 3) { golpe(tipo, 1.0, vel); spin = Math.max(0, L - 1.0) * sp; }
    if (i === 4) { seguir(.2, .72); spin = u * sp * 3; if (pen) tirarse(sm(0, .6, L), -1); }
    if (i >= 5) { gol(pen ? .45 : .35, 1.12); spin = u * sp * 3; if (pen) tirarse(1, -1); else if (TR !== 'fuerte') tirarse(sm(.55, 1.15, L) * .8, dir); } }
  if (i > G || i === G && L > TC + .4) show = 0;
  const b = at(u); ball.position.copy(b); if (TR === 'mediavolea' && i === 3 && own < 1.0) ball.position.y = r + 1.7 * (1 - Math.min(1, own / .96) ** 2); if (i >= G && L > TC) { const f = L - TC; ball.position.y = Math.max(r, b.y - 3.6 * f * f); ball.position.z += .0; ball.position.z += .0 * f; face.visible = f > .3; face.scale.setScalar(sm(.3, .5, f) || .001); face.rotation.x = -.2; look.lerp(ball.position.clone().add(V3(0, .02, 0)), sm(.05, .6, f)); cam.position.lerp(ball.position.clone().add(V3(.35, .5, -1.75)), sm(.1, .85, f)); const tc = cam.position.clone().sub(ball.position); ball.rotation.set(0, Math.atan2(tc.x, tc.z), 0); } else ball.rotation.set(0, 0, 0);
  if (face.visible) skin.quaternion.setFromUnitVectors(hex[4], V3(0, .1, 1).normalize()); else skin.rotation.set(.35 - spin * .12, spin + .5, .15); cam.updateProjectionMatrix(); cam.lookAt(look); setTrail(show);
  const bk = q => Math.max(.08, 1 - Math.exp(-(((own - q) / .055) ** 2))); face.children.forEach(m => { m.userData.s ??= m.scale.y; if (m.geometry.type === 'SphereGeometry') m.scale.y = m.userData.s * (i === SH.length - 1 ? bk(.5) * bk(2.1) : 1); });
  if (i === SH.length - 1) { ball.rotation.z = .1 * Math.sin(own * 5.2); ball.position.y += Math.abs(Math.sin(own * 5.2)) * .05; cam.position.lerp(ball.position, .12 * sm(0, 2.2, own)); cam.lookAt(look); }
  return { i, L: own };
}
const out = document.createElement('canvas'); out.width = W; out.height = H; const c = out.getContext('2d'); document.body.append(out);
function subs(i, L) { const w = SH[i].w.map(x => ({ a: x[0] + .1, b: x[1] + .1, t: x[2] })), raw = window.TXT[i].split(' '); const gr = []; let cur = []; w.forEach((x, j) => { cur.push({ ...x, t: raw[j] || x.t }); if (/[.,?!…]$/.test(raw[j] || '') || cur.length === 4 && !/[.,?!…]$/.test(raw[j + 1] || '') || cur.length === 5) { gr.push(cur); cur = []; } }); if (cur.length) gr.push(cur);
  let G = gr[0]; for (const y of gr) if (L >= y[0].a - .03) G = y; if (!G || L > w.at(-1).b + .5) return; c.save(); c.scale(K, K); c.font = '800 74px Archivo'; c.textBaseline = 'middle'; c.lineJoin = 'round'; const sp = 20, tw = G.map(x => c.measureText(x.t).width), rows = [[]]; let acc = 0; G.forEach((x, j) => { if (acc + tw[j] > 760 && rows.at(-1).length) { rows.push([]); acc = 0; } rows.at(-1).push(j); acc += tw[j] + sp; });
  rows.forEach((row, ri) => { let x = 540 - (row.reduce((s, j) => s + tw[j], 0) + sp * (row.length - 1)) / 2; const y = 1360 + (ri - (rows.length - 1) / 2) * 88; for (const j of row) { const on = L >= G[j].a - .02; c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 18; c.shadowOffsetY = 4; c.strokeStyle = 'rgba(20,12,8,.75)'; c.lineWidth = 8; c.strokeText(G[j].t, x, y); c.shadowColor = 'transparent'; c.fillStyle = on ? (j === G.length - 1 || L < G[j + 1].a ? '#ffd23c' : '#fff') : 'rgba(255,255,255,.55)'; c.fillText(G[j].t, x, y); x += tw[j] + sp; } }); c.restore(); }
window.TXT = voz.map(x => x.txt);
window.shot = t => { const { i, L } = pose(t); R.render(S, cam); if (MIR) { c.save(); c.translate(W, 0); c.scale(-1, 1); c.drawImage(R.domElement, 0, 0); c.restore(); } else c.drawImage(R.domElement, 0, 0); subs(i, L); return out.toDataURL('image/jpeg', .93); };
window.ready = 1;
