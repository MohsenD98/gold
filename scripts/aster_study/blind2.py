"""Blind test. Hypotheses fixed before looking at any of these areas:
 H1 mgoh_hi alone, H2 mean rank of relief500 and mgoh_hi, H3 logistic relief+ASTER trained on the 8 tuning areas.
 Baseline: relief500. Areas: seed 1, same rule (>=8 MRDS gold sites), none overlapping the tuning areas."""
import sys,json,glob,time,pickle; S=sys.argv[1]; sys.path[:0]=[S,r"m:\projects\gold"]; sys.path.append(S+"/sk")
import numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from scipy import ndimage as ndi
from sarprospect import data as D, analysis as A
from feat import ranks,fill
import aster_get as G
OUT=Path(S)/"blind2"; WANT=int(sys.argv[2])
old=[json.load(open(f,encoding="utf8"))["grid"]["bbox"] for f in glob.glob(r"m:\projects\gold\data\eval\cell*\result.json")]
old+=[g[0] for g in json.loads((Path(S)/"blind"/"areas.json").read_text())]
def choose():
    f=OUT/"areas.json"
    if f.exists(): return json.loads(f.read_text())
    rng=np.random.default_rng(2); got=[]
    while len(got)<WANT:
        C=[]
        for _ in range(12):
            w,s=rng.uniform(-119.5,-113.2),rng.uniform(33.5,39.8); C.append([round(float(v),3) for v in (w,s,w+.2,s+.2)])
        with ThreadPoolExecutor(4) as ex: K=list(ex.map(D.known_gold,C))
        for b,k in zip(C,K):
            if len(k)>=8 and len(got)<WANT and all(abs(b[0]-o[0])>=.2 or abs(b[1]-o[1])>=.2 for o in old+[g[0] for g in got]): got.append((b,k))
    f.write_text(json.dumps(got)); return got
def build(a):
    i,(b,sites)=a; f=OUT/f"a{i}.pkl"
    if f.exists(): return i,"cached"
    t=time.time(); g=D.make_grid(b); z=fill(D.load_dem(g,lambda x:None)[0]["dem"]); r=g.res; F={}
    gs=lambda q,m: ndi.gaussian_filter(q,m/r)
    rg=lambda q,w: ndi.maximum_filter(q,int(w/r)|1)-ndi.minimum_filter(q,int(w/r)|1)
    F["relief500"]=rg(gs(z,20),500); F["relief2k"]=rg(gs(z,20),2000); gy,gx=np.gradient(gs(z,30),r); F["slope"]=gs(np.hypot(gx,gy),150); F["elev"]=z
    F["tpi500"]=gs(z,60)-gs(z,500); F["tpi2k"]=gs(z,150)-gs(z,2000); F["expo"]=A.exposure(z,r)[0]
    its=G.pick(b); lost=0
    def one(x):
        it,asset,bands=x
        for k in range(3):
            try: return D.crop("aster-l1t",it,g,(asset,),bands,multiband=True)
            except D.DataError: time.sleep(1)
        return None
    R=[one(x) for x in [(it,a_,b_) for it in its for a_,b_ in (("SWIR",G.E1),("SWIR",G.E2),("TIR",G.E3))]]; lost=sum(x is None for x in R)
    R=[x or [np.full(g.shape,np.nan,"float32")]*3 for x in R]
    for k,nm in enumerate(G.NAMES):
        a_=fill(D._nanmedian([G.norm(np.maximum(R[3*s+k//3][k%3],1e-3)) for s in range(len(its))])[::2,::2]); up=lambda v: np.repeat(np.repeat(v,2,0),2,1)[:g.height,:g.width]
        F[nm]=up(ndi.gaussian_filter(a_,2.5)); F[nm+"_hi"]=up(ndi.gaussian_filter(ndi.maximum_filter(ndi.gaussian_filter(a_,1.2),13),2.5))
    aoi=g.aoi_mask(); X=np.stack([ranks(F[k],aoi) for k in F],-1)[2::5,2::5]; m=aoi[2::5,2::5]; rc=[]
    for s in sites:
        p,q=(int(round(float(v)))//5 for v in g.rowcol(s["lon"],s["lat"]))
        if 0<=p<m.shape[0] and 0<=q<m.shape[1] and m[p,q]: rc.append((p,q))
    f.write_bytes(pickle.dumps((m,X,np.array(rc),list(F)),5)); return i,b,"sites",len(rc),"lost requests",lost,round(time.time()-t),"s"
if __name__=="__main__":
    ar=choose(); print("areas",len(ar),"sites",sum(len(k) for _,k in ar),flush=True)
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(build,enumerate(ar)): print(r,flush=True)
