// 3D 示意圖的共用零件。場景檔只要 export default function (K) { … }，座標單位自訂，y 朝上。
import * as THREE from './three.module.min.js';
const C = s => new THREE.Color(s);
// 自訂 shader：兩段式明暗＋上亮下暗＋淡淡的邊緣光，印在白紙上清楚，不會糊成灰色
const VS = `varying vec3 vN,vP,vV; void main(){ vec4 w=modelMatrix*vec4(position,1.); vP=w.xyz; vN=normalize(mat3(modelMatrix)*normal); vV=normalize(cameraPosition-w.xyz); gl_Position=projectionMatrix*viewMatrix*w; }`;
const FS = `varying vec3 vN,vP,vV; uniform vec3 c,c2; uniform float a,mode,step_,h0,h1;
void main(){ vec3 N=normalize(vN); if(!gl_FrontFacing) N=-N; vec3 L=normalize(vec3(-.45,.9,.5));
  float d=dot(N,L), k=mix(.66,1.,smoothstep(-.15,.55,d)); vec3 base=c;
  if(mode>.5&&mode<1.5){ float t=clamp((vP.y-h0)/(h1-h0),0.,1.); base=mix(c,c2,t);                       // 地形：依高度上色，加等高線
    float e=vP.y/step_, w=fwidth(e), l=1.-smoothstep(0.,1.6*w,abs(fract(e-.5)-.5)); base=mix(base,base*.72,l*.55); }
  vec3 o=base*k+vec3(.05)*smoothstep(.6,1.,N.y);
  if(mode>1.5){ float f=pow(1.-abs(dot(N,normalize(vV))),1.6); gl_FragColor=vec4(c,a*(.22+.78*f)); return; }  // 半透明體：邊緣較實，看得出體積
  gl_FragColor=vec4(o,a); }`;
export default function kit(scene, camera, W, H) {
  const mat = (color, o = {}) => new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS, side: THREE.DoubleSide,
    transparent: o.glass || (o.alpha ?? 1) < 1, depthWrite: !o.glass, uniforms: { c: { value: C(color) }, c2: { value: C(o.top || color) }, a: { value: o.alpha ?? 1 },
      mode: { value: o.glass ? 2 : o.terrain ? 1 : 0 }, step_: { value: o.step || 1 }, h0: { value: o.h0 || 0 }, h1: { value: o.h1 || 1 } } });
  const V = p => new THREE.Vector3(...p), labels = [];
  const add = (g, m, p, edges) => { const o = new THREE.Mesh(g, m); if (p) o.position.set(...p); scene.add(o);
    if (edges) { const l = new THREE.LineSegments(new THREE.EdgesGeometry(g, 25), new THREE.LineBasicMaterial({ color: C(edges) })); l.position.copy(o.position); scene.add(l); o.userData.edge = l } return o };
  const K = { THREE, scene, mat, V,
    box: (w, h, d, p, color, edge = '#5b6b7c') => add(new THREE.BoxGeometry(w, h, d), mat(color), p, edge),
    tube(pts, r, color, o = {}) { const c = pts.length > 2 ? new THREE.CatmullRomCurve3(pts.map(V)) : new THREE.LineCurve3(V(pts[0]), V(pts[1])); return add(new THREE.TubeGeometry(c, pts.length > 2 ? 90 : 1, r, 12), mat(color, o)) },
    dash(a, b, r, color, n = 12) { const A = V(a), B = V(b); for (let i = 0; i < n; i++) K.tube([A.clone().lerp(B, i / n).toArray(), A.clone().lerp(B, (i + .58) / n).toArray()], r, color) },
    cone(tip, from, r, color) { const T = V(tip), d = T.clone().sub(V(from)).normalize(), o = add(new THREE.ConeGeometry(r, r * 2.6, 20), mat(color)); o.position.copy(T.addScaledVector(d, -r * 1.3)); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d); return o },
    arrow(a, b, r, color) { K.tube([a, V(b).addScaledVector(V(b).sub(V(a)).normalize(), -r * 5).toArray()], r, color); K.cone(b, a, r * 2.6, color) },
    // 兩端帶箭頭的尺寸線
    dim(a, b, r, color) { const m = V(a).lerp(V(b), .5).toArray(); K.arrow(m, a, r, color); K.arrow(m, b, r, color) },
    // 桅桿＋碟形天線，to 是朝向
    dish(foot, h, to, R = .5, color = '#e9eef4') { const top = [foot[0], foot[1] + h, foot[2]]; K.tube([foot, top], R * .1, '#5b6b7c'); const d = V(to).sub(V(top)).normalize();
      const pts = []; for (let i = 0; i <= 14; i++) { const x = R * i / 14; pts.push(new THREE.Vector2(x, x * x / (R * 2.4))) }
      const o = add(new THREE.LatheGeometry(pts, 40), mat(color)); o.position.copy(V(top)); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d);
      const ring = add(new THREE.TorusGeometry(R, R * .045, 10, 48), mat('#40566d')); ring.position.copy(V(top).addScaledVector(d, R / 2.4)); ring.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), d);
      const f = V(top).addScaledVector(d, R * .75).toArray(); K.tube([top, f], R * .035, '#40566d'); add(new THREE.SphereGeometry(R * .1, 16, 12), mat('#c2452f'), f); return { top, focus: f } },
    // 以 a、b 為兩端的橢球（例如菲涅耳區），r 是中點半徑
    lens(a, b, r, color, alpha = .5) { const A = V(a), B = V(b), L = A.distanceTo(B), o = add(new THREE.SphereGeometry(1, 64, 40), mat(color, { glass: 1, alpha })); o.scale.set(r, L / 2, r); o.position.copy(A.clone().lerp(B, .5)); o.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), B.clone().sub(A).normalize()); o.renderOrder = 5; return o },
    // 地形：f(x,z) 回傳高度
    ground(x0, x1, z0, z1, f, o) { const nx = 150, nz = 70, g = new THREE.PlaneGeometry(1, 1, nx, nz), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = x0 + (p.getX(i) + .5) * (x1 - x0), z = z0 + (p.getY(i) + .5) * (z1 - z0); p.setXYZ(i, x, f(x, z), z) } g.computeVertexNormals(); add(g, mat(o.low, { terrain: 1, top: o.high, step: o.step, h0: o.h0, h1: o.h1 }));
      const s = new THREE.Shape(); s.moveTo(x0, o.base); for (let i = 0; i <= nx; i++) { const x = x0 + (x1 - x0) * i / nx; s.lineTo(x, f(x, z1)) } s.lineTo(x1, o.base); add(new THREE.ShapeGeometry(s), mat(o.cut || '#cdbfa6'), [0, 0, z1]) },
    // 文字：at 是 3D 錨點，dx、dy 是在畫面上移開幾像素；有移開就畫引線
    label: (text, at, o = {}) => labels.push({ text, at, dx: 0, dy: 0, size: 24, color: '#17293d', align: 'center', ...o }),
    look(from, to, height) { const r = W / H; camera.left = -height * r / 2; camera.right = height * r / 2; camera.top = height / 2; camera.bottom = -height / 2; camera.position.set(...from); camera.lookAt(...to); camera.updateProjectionMatrix() },
    labels };
  return K;
}
