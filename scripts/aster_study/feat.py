"""Per-pixel features (200 m cells) for one evaluated area, from cached composites only."""
import sys,json,glob; sys.path.insert(0,r"m:\projects\gold")
import numpy as np
from pathlib import Path
from scipy import ndimage as ndi
from sarprospect import data as D, analysis as A
C=Path(r"m:\projects\gold\data\cache")
def nope(): raise RuntimeError("not cached")
def fill(a):
    a=np.where(np.isfinite(a),a,np.nan); return np.where(np.isnan(a),np.nanmedian(a),a).astype("float32")
def features(bbox,run):
    g=D.make_grid(bbox); L={}
    for n,k in (("dem",None),("palsar",None),("s1",4),("s2",None)): L.update(D.cached(C,n,g,k,nope,lambda f:None)[0])
    m=np.load(run+"/maps.npz"); r=g.res; z=fill(L["dem"]); F={}
    gs=lambda a,m_: ndi.gaussian_filter(a,m_/r)
    rng=lambda a,w: ndi.maximum_filter(a,int(w/r)|1)-ndi.minimum_filter(a,int(w/r)|1)
    F["relief500"]=rng(gs(z,20),500); F["relief2k"]=rng(gs(z,20),2000)
    gy,gx=np.gradient(gs(z,30),r); sl=np.hypot(gx,gy); F["slope"]=gs(sl,150); F["elev"]=z
    F["tpi500"]=gs(z,60)-gs(z,500); F["tpi2k"]=gs(z,150)-gs(z,2000)
    F["expo"]=m["expo"]; F["dens"]=m["dens"]
    c=np.nanmean(np.stack([fill(L[k]) for k in L if k.startswith("s1_")]),0); hh,hv=fill(L["palsar_hh"]),fill(L["palsar_hv"])
    for n,a in (("C",c),("Lhh",hh),("Lhv",hv),("L_C",hh-c),("hv_hh",hv-hh)): F[n]=gs(a,150)
    F["Ctex"]=np.sqrt(np.maximum(gs(c*c,150)-gs(c,150)**2,0)); F["Ltex"]=np.sqrt(np.maximum(gs(hh*hh,150)-gs(hh,150)**2,0))
    for n in ("iron","clay","ndvi"):
        a=fill(L["s2_"+n]); F[n]=gs(a,100); F[n+"_hi"]=gs(ndi.maximum_filter(gs(a,30),int(500/r)|1),100); F[n+"_1k"]=gs(a,1000)
    return g,m["aoi"],F
def ranks(a,ok):
    s=np.sort(a[ok][::5]); return (np.searchsorted(s,a)/len(s)).astype("float32")
