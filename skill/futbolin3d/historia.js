import * as T from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
const q = new URLSearchParams(location.search), K = +(q.get('k') || 1), W = 1080 * K, H = 1920 * K, V3 = (x, y, z) => new T.Vector3(x, y, z);
const TR = 'rasa', MIR = false, BZ = 0, HS = (await (await fetch('historias.json')).json())[q.get('s')];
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


// ===== HISTORIAS en el futbolín: cada escena = un plano (historias.json) =====
const SC = HS.scenes, PN = 160; let pp = [];
const tg = new T.BufferGeometry(); tg.setAttribute('position', new T.BufferAttribute(new Float32Array((PN + 1) * 6), 3)); { const ix = []; for (let i = 0; i < PN; i++) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); tg.setIndex(ix); }
const trail = new T.Mesh(tg, new T.MeshBasicMaterial({ color: '#ffd23c', side: T.DoubleSide, transparent: true, opacity: .92 })); trail.frustumCulled = false; S.add(trail);
const cam = new T.PerspectiveCamera(42, W / H, .05, 90);
const curves = SC.map(s => { const [tx, ty] = s.to || [0, 1], sx = s.from || 0, hi = s.alto || 0;
  return new T.CubicBezierCurve3(V3(sx, r, 0), V3(sx + (tx - sx) * .25, r + .4 + hi, -7), V3(sx + (tx - sx) * .7, ty + .3 + hi * .6, -15), V3(tx, ty, -21.75)); });
const setPath = c => { pp = c.getSpacedPoints(PN); };
// equipo blanco (los que atacan) y la copa, el balón de oro y la tarjeta
const whites = [0, 1, 2].map(j => { const p = player('#f1efe8', '#2a3a6a', ['#2a1a12', '#c08a3e', '#141010'][j]); p.position.set(-2.4 + j * 2.4, .12, 3.2); p.rotation.y = Math.PI; S.add(p); return p; });
const gold = mat('#f2c14e', { metalness: .7, roughness: .26, emissive: '#3a2600', emissiveIntensity: .35 });
const copa = new T.Group(); S.add(copa); {
  const prof = [[0, 0], [.42, 0], [.42, .08], [.18, .14], [.12, .34], [.1, .62], [.16, .7], [.36, .86], [.46, 1.12], [.5, 1.46], [.47, 1.5], [.4, 1.2], [0, 1.08]].map(a => new T.Vector2(...a));
  add(new T.LatheGeometry(prof, 64), gold, null, copa); for (const s of [-1, 1]) { const h = add(new T.TorusGeometry(.2, .035, 16, 40, Math.PI * 1.15), gold, [s * .5, 1.17, 0], copa); h.rotation.z = s > 0 ? -1.0 : Math.PI + 1.0; }
  add(new RoundedBoxGeometry(.95, .3, .95, 4, .06), mat('#2b1a10', { roughness: .35 }), [0, -.15, 0], copa); copa.position.set(0, .3, -5); }
const oro = new T.Mesh(bg, gold); oro.castShadow = true; oro.scale.setScalar(r * 1.8); S.add(oro); oro.position.set(0, r * 1.8 + .02, -5);
const card = add(new RoundedBoxGeometry(.5, .74, .03, 4, .04), mat('#d4161c', { roughness: .32 }), [0, 1, -16]);
const spot = new T.SpotLight('#fff2d6', 0, 14, .42, .5, 1.2); spot.position.set(1.5, 7, -3); spot.target.position.set(0, .8, -5); spot.castShadow = true; S.add(spot, spot.target);
const gaps = SC.map((s, i) => i === SC.length - 1 ? 1.2 : .35); let T0 = 0;
const SH = voz.map((x, i) => { const o = { t: T0, d: Math.max(x.d + gaps[i], SC[i].min || 2.0), w: x.w }; T0 += o.d; return o; }); window.DUR = T0; window.SHOTS = SH.map(x => [x.t, x.d]);
function pose(t) {
  let i = SH.length - 1; while (i && t < SH[i].t) i--; const s = SC[i], D = SH[i].d, L = t - SH[i].t, k = Math.min(1, L / D), shot = s.shot;
  face.visible = dot.visible = boot.visible = stay.visible = false; rods.forEach(x => x.visible = false); setNet(0); trail.visible = false;
  wall.forEach((p, j) => { p.visible = shot === 'mesa' || shot === 'muro'; p.position.y = .12; p.rotation.set(0, 0, 0); }); whites.forEach(p => { p.visible = shot === 'mesa' || shot.startsWith('gol'); p.position.y = .12; });
  copa.visible = shot === 'copa'; oro.visible = shot === 'oro'; card.visible = shot === 'tarjeta'; spot.intensity = shot === 'copa' ? 110 : shot === 'oro' ? 45 : 0; sun.intensity = (shot === 'copa' || shot === 'oro') ? 1.4 : 3.1;
  gk.position.set(0, .12, -19.2); gk.rotation.set(0, 0, 0); ball.visible = true; ball.position.set(0, r, 0); skin.rotation.set(.35, .5 + t * .6, .15); cam.fov = 42; let look = V3(0, 1, -12), u = 0;
  const tirarse = (a, d) => { gk.position.x = d * 1.55 * a; gk.position.y = .12 + .25 * Math.sin(Math.PI * Math.min(1, a)); gk.rotation.z = -d * 1.25 * a; };
  const saltar = h => wall.forEach((p, j) => p.position.y = .12 + h * Math.abs(Math.sin(L * 7 + j * 1.3)));
  if (shot === 'mesa') { const a = -.5 + k * .45; cam.position.set(Math.sin(a) * 9, 6.2 - k * .8, -8 + Math.cos(a) * 12); look = V3(0, .4, -9 - k); cam.fov = 44; ball.position.set(0, r, 0); }
  if (shot === 'marcador') { ball.visible = !s.nobal; cam.position.set(-.25 + k * .2, .95, 3.4 - k * .45); look = V3(.05, .3, -12); cam.fov = 40; skin.rotation.set(.35, .5 + L * 1.2, .15); }
  if (shot === 'muro') { saltar(s.quieto ? 0 : .5); cam.position.set(2.6 - k * 1.4, 2.0, -1.6 - k * .5); look = V3(-.25, 1.0, -9.15); cam.fov = 46; ball.visible = false; }
  if (shot === 'gol' || shot === 'golfrente') { setPath(curves[i]); const c = .95; u = L < c ? Math.pow(L / c, .9) : 1; if (s.para) tirarse(sm(.15, .8, L) * .85, Math.sign(s.to[0]) * -1); else tirarse(sm(.25, .85, L) * .7, s.tira || -Math.sign(s.to[0] || 1));
    const b = at(u); ball.position.copy(b); skin.rotation.set(.35 - u * 4, u * 9, .15); if (L > c) { const f = L - c; ball.position.y = Math.max(r, b.y - 3.6 * f * f); setNet(Math.exp(-f * 3) * (1 + .3 * Math.sin(f * 14))); }
    BU.set(s.to[0], s.to[1], -21.9); trail.visible = true; setTrail(Math.min(u, .999) || .001);
    if (shot === 'gol') { const e = s.to[0]; cam.position.set(e * .6 + mix(1.6, 1.1, k), mix(3.2, 2.1, sm(0, c, L)), -23.75); look = V3(e * .3, 1.3, -12).lerp(V3(e, s.to[1], -21.5), sm(.45, c + .1, L)); cam.fov = 50; }
    else { cam.position.set(-1.1 + k * .3, 1.7, 3.6 - k * .6); look = V3(s.to[0] * .5, 1.0, -16); cam.fov = 40; } }
  if (shot === 'parada') { const d = s.lado || 1, hit = V3(d * 1.45, .95, -19.0), c = .85; tirarse(sm(.05, c, L), d); setPath(new T.CubicBezierCurve3(V3(0, r, 0), V3(d * .4, .7, -7), V3(d * 1.0, 1.0, -14), hit)); u = Math.min(1, L / c);
    const b = at(u); if (L > c) { const f = L - c; b.add(V3(d * 2.2 * f, 1.6 * f - 3 * f * f, 3.2 * f)); b.y = Math.max(r, b.y); } ball.position.copy(b); trail.visible = true; setTrail(u);
    cam.position.set(-.9 + k * .3, 2.3, 4.2 - k * .7); look = V3(d * .6, 1.0, -18); cam.fov = 34; }
  if (shot === 'copa' || shot === 'oro') { const o = shot === 'copa' ? copa : oro, a = .6 + L * .35; o.rotation.y = L * .5; ball.visible = false; const rr = shot === 'copa' ? 4.3 : 1.9; cam.position.set(Math.sin(a) * rr, (shot === 'copa' ? 1.25 : .75) + k * .25, -5 + Math.cos(a) * rr); look = V3(0, (shot === 'copa' ? .95 : .55) + (s.txt ? .45 : 0), -5); cam.fov = 38; }
  if (shot === 'tarjeta') { const p = sm(0, .6, L); card.position.set(.35, .6 + p * 1.0, -16.2); card.rotation.set(0, (1 - p) * 2.6 + Math.sin(L * 2) * .12, (1 - p) * .4); cam.position.set(-.5 + k * .3, 1.7, -13.2 - k * .4); look = V3(.2, 1.4, -17); cam.fov = 40; ball.visible = false; }
  if (shot === 'cara') { ball.position.set(0, r + Math.abs(Math.sin(L * 5.2)) * .05, -2); ball.rotation.z = .1 * Math.sin(L * 5.2); face.visible = true; face.scale.setScalar(1); face.rotation.x = -.2; skin.quaternion.setFromUnitVectors(hex[4], V3(0, .1, 1).normalize());
    cam.position.set(.3 - k * .1, .62, -2 + 1.7 - k * .25); look = V3(0, r + .05, -2); cam.fov = 42;
    const bk = q => Math.max(.08, 1 - Math.exp(-(((L - q) / .055) ** 2))); face.children.forEach(m => { m.userData.s ??= m.scale.y; if (m.geometry.type === 'SphereGeometry') m.scale.y = m.userData.s * bk(.5) * bk(2.0); }); }
  if (shot !== 'cara') ball.rotation.set(0, 0, 0);
  cam.updateProjectionMatrix(); cam.lookAt(look); return { i, L };
}
const out = document.createElement('canvas'); out.width = W; out.height = H; const c = out.getContext('2d'); document.body.append(out);
function rot(i, L) { const s = SC[i].txt; if (!s) return; const p = Math.min(1, L / .22), sc = .6 + .4 * (1 - Math.pow(1 - p, 3)) + .05 * Math.sin(Math.min(1, L / .5) * Math.PI);
  c.save(); c.scale(K, K); c.translate(540, SC[i].ty || 430); c.scale(sc, sc); c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; const lines = s.split('|'); let fs = 200; c.font = `800 ${fs}px Archivo`; while (Math.max(...lines.map(x => c.measureText(x).width)) > 900) { fs -= 4; c.font = `800 ${fs}px Archivo`; }
  lines.forEach((x, j) => { const y = (j - (lines.length - 1) / 2) * fs * 1.02; c.shadowColor = 'rgba(0,0,0,.55)'; c.shadowBlur = 30; c.shadowOffsetY = 10; c.strokeStyle = '#1a0f0a'; c.lineWidth = fs * .16; c.strokeText(x, 0, y); c.shadowColor = 'transparent'; c.fillStyle = j % 2 ? '#ffd23c' : '#ffffff'; c.fillText(x, 0, y); }); c.restore(); }
function setTrail(u, w = .045) { const n = Math.max(1, Math.round(u * PN)), a = tg.attributes.position, up = V3(0, 1, 0); for (let i = 0; i <= PN; i++) { const k = Math.min(i, n), p = pp[k], tn = pp[Math.min(PN, k + 1)].clone().sub(pp[Math.max(0, k - 1)]).normalize(), sd = cam.position.clone().sub(p).cross(tn).normalize().multiplyScalar(w * (.25 + .75 * k / n)); a.setXYZ(i * 2, p.x + sd.x, p.y + sd.y, p.z + sd.z); a.setXYZ(i * 2 + 1, p.x - sd.x, p.y - sd.y, p.z - sd.z); } a.needsUpdate = true; tg.setDrawRange(0, n * 6); trail.visible = u > .01; if (window.CUT) tg.setDrawRange(Math.max(0, n - window.CUT) * 6, Math.min(n, window.CUT) * 6); }
const at = u => { const f = Math.min(1, Math.max(0, u)) * PN, i = Math.min(PN - 1, Math.floor(f)), p = pp[i].clone().lerp(pp[i + 1], f - i); p.y = Math.max(r, p.y); return p; };
const sm = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); }, mix = (a, b, k) => a + (b - a) * k;
function subs(i, L) { const w = SH[i].w.map(x => ({ a: x[0] + .1, b: x[1] + .1, t: x[2] })), raw = window.TXT[i].split(' '); const gr = []; let cur = []; w.forEach((x, j) => { cur.push({ ...x, t: raw[j] || x.t }); if (/[.,?!…]$/.test(raw[j] || '') || cur.length === 4 && !/[.,?!…]$/.test(raw[j + 1] || '') || cur.length === 5) { gr.push(cur); cur = []; } }); if (cur.length) gr.push(cur);
  let G = gr[0]; for (const y of gr) if (L >= y[0].a - .03) G = y; if (!G || L > w.at(-1).b + .5) return; c.save(); c.scale(K, K); c.font = '800 74px Archivo'; c.textBaseline = 'middle'; c.lineJoin = 'round'; const sp = 20, tw = G.map(x => c.measureText(x.t).width), rows = [[]]; let acc = 0; G.forEach((x, j) => { if (acc + tw[j] > 760 && rows.at(-1).length) { rows.push([]); acc = 0; } rows.at(-1).push(j); acc += tw[j] + sp; });
  rows.forEach((row, ri) => { let x = 540 - (row.reduce((s, j) => s + tw[j], 0) + sp * (row.length - 1)) / 2; const y = 1360 + (ri - (rows.length - 1) / 2) * 88; for (const j of row) { const on = L >= G[j].a - .02; c.shadowColor = 'rgba(0,0,0,.65)'; c.shadowBlur = 18; c.shadowOffsetY = 4; c.strokeStyle = 'rgba(20,12,8,.75)'; c.lineWidth = 8; c.strokeText(G[j].t, x, y); c.shadowColor = 'transparent'; c.fillStyle = on ? (j === G.length - 1 || L < G[j + 1].a ? '#ffd23c' : '#fff') : 'rgba(255,255,255,.55)'; c.fillText(G[j].t, x, y); x += tw[j] + sp; } }); c.restore(); }
window.TXT = voz.map(x => x.txt);
window.shot = t => { const { i, L } = pose(t); R.render(S, cam); c.drawImage(R.domElement, 0, 0); rot(i, L); if (!SC[i].txt) subs(i, L); return out.toDataURL('image/jpeg', .93); };
window.ready = 1;
