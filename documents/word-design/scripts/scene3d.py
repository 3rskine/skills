"""3D 示意圖：場景檔（JS）-> 用 three.js 和自訂 shader 算成 PNG。文字疊在畫面上，不進 3D，所以不會變形。

單獨試看：python scene3d.py 場景.js 輸出.png [寬 高]
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent / 'assets/three'
PAGE = """<!DOCTYPE html><meta charset="utf-8"><style>*{margin:0}body{width:WWpx;height:HHpx;overflow:hidden;background:#fff;position:relative;font:500 24px "Noto Sans TC","Microsoft JhengHei","PingFang TC",sans-serif}
canvas,svg{position:absolute;inset:0}.l{position:absolute;white-space:pre;line-height:1.28;paint-order:stroke;-webkit-text-stroke:7px #fff}.l b{font-weight:800}</style><body><script type="module">
import * as THREE from 'KIT/three.module.min.js'; import kit from 'KIT/kit.js'; import draw from 'SCENE';
const W=WW,H=HH, R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); R.setPixelRatio(2); R.setSize(W,H); R.setClearColor('#ffffff'); R.outputColorSpace=THREE.LinearSRGBColorSpace; THREE.ColorManagement.enabled=false; document.body.append(R.domElement);
const S=new THREE.Scene(), C=new THREE.OrthographicCamera(-1,1,1,-1,-500,1000), K=kit(S,C,W,H); draw(K); R.render(S,C);
const NS='http://www.w3.org/2000/svg', G=document.createElementNS(NS,'svg'); G.setAttribute('width',W); G.setAttribute('height',H); document.body.append(G); const out=[];
for(const t of K.labels){const v=new THREE.Vector3(...t.at).project(C), x=(v.x+1)/2*W, y=(1-v.y)/2*H, e=document.createElement('div'); e.className='l'; e.innerHTML=t.text; e.style.cssText=`font-size:${t.size}px;color:${t.color};text-align:${t.align}`; document.body.append(e);
  const b=e.getBoundingClientRect(), X=x+t.dx, Y=y+t.dy; e.style.left=(t.align=='left'?X:t.align=='right'?X-b.width:X-b.width/2)+'px'; e.style.top=Y-b.height/2+'px'; const q=e.getBoundingClientRect(); out.push([t.text.replace(/<[^>]+>/g,''),q.left,q.top,q.right,q.bottom]);
  if(t.line){const cx=Math.max(q.left,Math.min(x,q.right)), cy=Math.max(q.top,Math.min(y,q.bottom)); G.insertAdjacentHTML('beforeend',`<path d="M${cx} ${cy}L${x} ${y}" stroke="${t.color}" stroke-width="1.8"/><circle cx="${x}" cy="${y}" r="4" fill="${t.color}"/>`)}}
document.body.dataset.done=JSON.stringify(out);
</script>"""

def render(scene, png, width=1200, height=560):
    """回傳圖裡最小的字（以 PNG 像素計）。文字互相蓋到或超出畫面會直接報錯。"""
    from magazine import _chrome
    scene, png = Path(scene).resolve(), Path(png).resolve()
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        h = Path(t) / 's.html'; h.write_text(PAGE.replace('WW', str(width)).replace('HH', str(height)).replace('KIT', KIT.as_uri()).replace('SCENE', scene.as_uri()), encoding='utf-8')
        base = [_chrome(), '--headless=new', '--allow-file-access-from-files', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--hide-scrollbars', '--virtual-time-budget=20000', f'--window-size={width},{height}', f'--user-data-dir={t}/p']
        run = lambda *a: subprocess.run([*base, *a, h.as_uri()], capture_output=True, timeout=180)
        dom = run('--enable-logging=stderr', '--dump-dom'); m = re.search(r"data-done=\"([^\"]*)\"", dom.stdout.decode('utf-8', 'replace'))
        if not m: raise SystemExit('3D 場景沒有畫完：' + ' / '.join(re.findall(r'CONSOLE[^\n]*', dom.stderr.decode('utf-8', 'replace'))[:4]))
        run('--force-device-scale-factor=2', f'--screenshot={png}')
    B = json.loads(m[1].replace('&quot;', '"').replace('&amp;', '&')); bad = []
    for i, (a, *p) in enumerate(B):
        if p[0] < 0 or p[1] < 0 or p[2] > width or p[3] > height: bad.append(f'「{a}」超出畫面')
        bad += [f'「{a}」蓋到「{b}」' for b, *q in B[i + 1:] if p[0] < q[2] - 2 and q[0] < p[2] - 2 and p[1] < q[3] - 2 and q[1] < p[3] - 2]
    if bad: raise SystemExit('3D 圖的文字要移開：' + '；'.join(x.replace('\n', ' ') for x in bad))
    sizes = [int(x) for x in re.findall(r'size:\s*(\d+)', scene.read_text(encoding='utf-8'))] + [24]
    return 2 * min(sizes)

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, str(Path(__file__).parent))
    print('最小字', render(sys.argv[1], sys.argv[2], *map(int, sys.argv[3:5])), 'px')
