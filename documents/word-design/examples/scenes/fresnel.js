// 7 km 跨河鏈路。水平方向已壓縮；菲涅耳區的 60% 半徑（5.71 m）和淨空（6.43 m）彼此照比例。
export default function (K) {
  const r1 = 1.3, m1 = r1 / 9.52, river = -1.0, cx = -1.3, bump = x => .5 * (1 - (x / 9) ** 2), wob = z => cx + .35 * Math.sin(z * .6);
  const f = (x, z) => { const u = Math.abs(x - wob(z)); let h = river;                       // 河床 → 卵石岸 → 階地 → 山腳
    if (u > 1.5) h += .22 * Math.min(1, (u - 1.5) / .3); if (u > 3.4) h += 1.0 * Math.min(1, (u - 3.4) / 1.4) ** 1.5; if (Math.abs(x) > 5.4) h += 1.7 * ((Math.abs(x) - 5.4) / 3.6) ** 1.4;
    return h + bump(x) + (u > 1.8 ? .04 * Math.sin(x * 2.3 + z) * Math.cos(z * 1.7) : 0) };
  K.ground(-9, 9, -2.6, 2.6, f, { low: '#ddd2b4', high: '#8fb98a', step: .4, h0: -.3, h1: 2.2, base: -1.7 });
  const g = new K.THREE.PlaneGeometry(1, 1, 40, 30), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const z = p.getY(i) * 5.2, x = wob(z) + p.getX(i) * 3.24; p.setXYZ(i, x, river + bump(x) + .1, z) } g.computeVertexNormals();
  K.scene.add(new K.THREE.Mesh(g, K.mat('#6fb3dc')));
  const a = K.dish([-8, f(-8, 0), 0], 2.5, [8, 2.9, 0], .5), b = K.dish([8, f(8, 0), 0], 1.25, [-8, 4.3, 0], .5);
  K.lens(a.top, b.top, r1, '#1f5fbf', .5); K.tube([a.focus, b.focus], .04, '#1f5fbf');
  const y0 = river + .22 + bump(1), h1 = a.top[1] - y0, h2 = b.top[1] - y0, x0 = -8 + 16 * h1 / (h1 + h2), m = [x0, f(x0, 0) + .03, 0];      // 入射角＝反射角
  K.dash(a.focus, m, .035, '#c2452f', 18); K.dash(m, b.focus, .035, '#c2452f', 14);
  const c = [0, (a.top[1] + b.top[1]) / 2, 0]; K.dim(c, [0, c[1] - 6.43 * m1, 0], .03, '#8a5a00');
  K.label('<b>第一菲涅耳區</b>\n60% 半徑 5.71 m', [2.4, c[1] + .55, 0], { dx: 120, dy: -98, line: 1, color: '#1f5fbf' });
  K.label('<b>中點淨空 6.43 m</b>\n這段高度內不能有遮蔽', [0, c[1] - .55, 0], { dx: -40, dy: -176, line: 1, color: '#8a5a00' });
  K.label('<b>反射點移到卵石岸</b>\n避開平滑的河面', m, { dx: 205, dy: 66, line: 1, color: '#c2452f' });
  K.label('<b>兩端一高一低</b>\n相差 4.5–6.0 m', a.top, { dx: 88, dy: -88, line: 1 });
  K.label('河道', [wob(1.6), river + .7, 1.6], { size: 24, color: '#1b4f73' });
  K.look([1.5, 7.8, 16], [0, 2.1, 0], 8.7);
}
