"""Measure exported, opaque sRGB slides. All coordinates are image pixels."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import argparse
import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.optimize import least_squares
from scipy.special import chndtr, ndtr

def load(path):
    with Image.open(path) as im:
        if ('A' in im.getbands() or 'transparency' in im.info) and im.convert('RGBA').getchannel('A').getextrema()[0]!=255:
            raise ValueError("Flatten transparent inputs first")
        return np.asarray(im.convert("RGB"),dtype=np.float32)

def color(h):
    rgb=bytes.fromhex(h.lstrip('#'))
    if len(rgb)!=3:
        raise ValueError("Use RRGGBB")
    return np.array(list(rgb),float)

def luminance(rgb):
    c=rgb/255.
    return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4) @ np.array([.2126,.7152,.0722])

def box(rgb,rect):
    x,y,w,h=rect
    if min(x,y)<0 or min(w,h)<1 or x+w>rgb.shape[1] or y+h>rgb.shape[0]:
        raise ValueError(f"Outside canvas: {rect}")
    return rgb[y:y+h,x:x+w].reshape(-1,3)

def brightness(rgb,fg=None):
    y=luminance(rgb)
    result=dict(Y_p05_p50_p95=np.percentile(y,[5,50,95]).tolist(),
                luma8_median=float(np.median(rgb @ np.array([.299,.587,.114]))))
    if fg:
        f=luminance(color(fg))
        result["contrast_min_p05"]=np.percentile((np.maximum(f,y)+.05)/(np.minimum(f,y)+.05),[0,5]).tolist()
    return result

def opacity(base,out,tint):
    # Solve out-base = alpha * (tint-base) on registered sRGB samples.
    d=color(tint)-base
    den=np.sum(d*d,axis=1)
    ok=den>25**2
    if ok.sum()<64:
        return dict(status="insufficient contrast or samples")
    per=np.sum((out-base)*d,axis=1)[ok]/den[ok]
    a=float(np.median(per))
    err=float(np.sqrt(np.mean((out-(base+a*d))**2)))
    spread=float(np.subtract(*np.percentile(per,[90,10])))
    info=dict(rgb_rmse=err,alpha_p90_minus_p10=spread,n=int(ok.sum()))
    if err>3 or spread>.08 or not -.005<=a<=1.005:
        return dict(status="inconsistent with uniform tint",**info)
    a=float(np.clip(a,0,1))
    return dict(status="estimate",opacity=a,transparency=1-a,**info)

def fit(im,spec):
    kind,cx,cy,*params=spec
    if kind=='edge':
        slope,r,w=params
        y,x=np.mgrid[-r:r+1,-w:w+1]
        y=y+np.rint(x*slope).astype(int)
    elif kind=='disc':
        r,guess=params
        y,x=np.mgrid[-r:r+1,-r:r+1]
        inside=x*x+y*y<=r*r
        x,y=x[inside],y[inside]
    else:
        raise ValueError("Unknown probe "+kind)
    if r<6 or cx+x.min()<0 or cy+y.min()<0 or cy+y.max()>=len(im) or cx+x.max()>=im.shape[1]:
        raise ValueError(f"Invalid probe {spec}")
    z=im[y+cy,x+cx]
    if kind=='edge':
        def residual(p):
            b,k,s,o,a,tx,ty=p
            return (o+tx*x+ty*y+a*ndtr((y-b-k*x)/np.hypot(1,k)/s)-z).ravel()
        start=[0,slope,r/5,z[0].mean(),z[-1].mean()-z[0].mean(),0,0]
        lo=[-r*.6,slope-.35,.25,0,-256,-.5,-.5]
        hi=[r*.6,slope+.35,r*.6,255,256,.5,.5]
        si,ai=2,4
    else:
        def residual(p):
            a,b,R,s,o,h,k,l=p
            return o+k*x+l*y+h*chndtr((R/s)**2,2,((x-a)**2+(y-b)**2)/s**2)-z
        outer=np.median(z[x*x+y*y>(.88*r)**2])
        start=[0,0,guess,guess/3,outer,np.median(z[x*x+y*y<(guess*.4)**2])-outer,0,0]
        lo=[-r*.3,-r*.3,guess*.6,.25,0,-256,-.5,-.5]
        hi=[r*.3,r*.3,min(guess*1.4,r),r*.55,255,256,.5,.5]
        si,ai=3,5
    res=least_squares(residual,start,bounds=(lo,hi),loss='soft_l1',max_nfev=100)
    sigma=float(res.x[si])
    rmse=float(np.sqrt(np.mean(res.fun**2)))
    amp=float(abs(res.x[ai]))
    valid=bool(res.success and not any(res.active_mask[:si+1]) and amp>=10 and rmse<amp*.15)
    return dict(probe=spec,valid=valid,sigma_px=sigma,rmse=rmse,amplitude=amp)

def shape_settings(path,part,shape_id):
    from zipfile import ZipFile
    from xml.etree import ElementTree as ET
    with ZipFile(path) as z:
        page=ET.fromstring(z.read(f"ppt/slides/slide{int(part)}.xml"))
    for sp in page.findall('.//{*}sp'):
        if sp.find('./{*}nvSpPr/{*}cNvPr').get('id')!=str(shape_id):
            continue
        c=sp.find('./{*}spPr/{*}solidFill/{*}srgbClr')
        if c is None or any(t.tag.split('}')[-1]!='alpha' for t in c) or len(c)>1:
            return {'status':'unsupported fill'}
        alpha=int(c[0].get('val'))/100000 if len(c) else 1
        effect=sp.find('./{*}style/{*}effectRef')
        return {'opacity':alpha,'transparency':1-alpha,'tint':c.get('val'),
                'theme_effect_index':effect.get('idx') if effect is not None else None}
    raise ValueError("Shape ID missing")

def measure(job,folder):
    img=load(folder/job['image'])
    h,w=img.shape[:2]
    base=load(folder/job['untinted']) if job.get('untinted') else None
    if base is not None and (base.shape!=img.shape or not job.get('tint')):
        raise ValueError("Same dimensions and a known tint required")
    regions={}
    for name,rect in job['regions'].items():
        out=box(img,rect)
        stats=brightness(out,job.get("foreground"))
        stats['overlay']=opacity(box(base,rect),out,job['tint']) if base is not None else dict(status="unknown")
        regions[name]=stats
    probes=[]
    if job.get('probes'):
        im=img @ np.array([.299,.587,.114])
        probes=[fit(im,s) for s in job['probes']]
    vals=[p['sigma_px'] for p in probes if p['valid']]
    result=dict(image=job['image'],width=w,height=h,regions=regions,probes=probes,accepted=len(vals))
    if job.get("pptx"):
        result["declared"]=shape_settings(folder/job["pptx"],job["part"],job["shape_id"])
        for region in regions.values():
            estimate=region["overlay"].get("opacity")
            setting=result["declared"].get("opacity")
            if setting is not None and estimate is not None:
                region["setting_disagreement"]=bool(abs(setting-estimate)>.03 or
                    result["declared"]["tint"].lower()!=job["tint"].lstrip("#").lower())
    if len(vals)>=3:
        result.update(sigma_px=float(np.median(vals)),sigma_width=float(np.median(vals)/w),
                      sigma_range=[min(vals),max(vals)])
        if 'target_sigma_width' in job:
            result['target_px']=w*job['target_sigma_width']
            result['delta_px']=result['sigma_px']-result['target_px']
    else:
        result['blur_status']="fewer than three accepted probes"
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('config',type=Path)
    parser.add_argument('-o',type=Path)
    args=parser.parse_args()
    data=json.loads(args.config.read_text(encoding='utf-8-sig'))
    report=[measure(j,args.config.parent) for j in data]
    text=json.dumps(report,indent=2,allow_nan=False,ensure_ascii=False)
    if args.o:
        args.o.write_text(text+'\n',encoding='utf-8')
    else:
        print(text)
