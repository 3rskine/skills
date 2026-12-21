"""Optional photo calibration regression. Install Pillow, scipy, numpy for this suite."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
try:
    import numpy as np
    from scipy.ndimage import gaussian_filter
    from calibrate_photo import fit, opacity, brightness, box, color, shape_settings
except ModuleNotFoundError as exc:
    if exc.name not in ('PIL','numpy','scipy'):
        raise
    print("SKIP photo measurement dependencies",exc)
    sys.exit(0)

y,x=np.mgrid[-100:101,-100:101]
for scale in (2,5,10):
    step=gaussian_filter(np.where(y>=0,200.,45.),scale)
    disk=gaussian_filter(np.where(x*x+y*y<=30**2,30.,120.),scale)
    for scene,spec in [(step,['edge',100,100,0,45,20]),(disk,['disc',100,100,48,30])]:
        m=fit(scene,spec)
        assert m['valid'] and abs(m['sigma_px']-scale)<.25,m
assert not fit(np.ones_like(x),['edge',100,100,0,45,20])['valid']
a=np.random.default_rng(19).uniform(0,255,(2000,3))
for tint in ('FFFFFF','000000','172326'):
    for alpha in (0,.2,.62,1):
        m=opacity(a,np.round((1-alpha)*a+alpha*color(tint)),tint)
        assert abs(m['opacity']-alpha)<.002 and abs(m['transparency']+alpha-1)<.002
assert 'opacity' not in opacity(a,a[::-1],'172326')
assert 'opacity' not in opacity(a*0,a*0,'000000')
assert brightness(a*0,'FFFFFF')['contrast_min_p05'][0]==21
assert abs(brightness(a*0+128)['Y_p05_p50_p95'][1]-.21586)<.0001
try:
    box(a.reshape(40,50,3),[-1,0,1,1])
    raise AssertionError
except ValueError:
    pass
print('PASS photo blur, contrast, tint recovery, rejection and bounds')
