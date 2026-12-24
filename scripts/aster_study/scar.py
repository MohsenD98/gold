"""Second blind test, fixed before any of these areas was scored. Training: all 24 earlier areas.
Primary: logit relief+ASTER against relief500, within hills. Secondary: logit ASTER, logit relief."""
import sys,pickle,glob,re,warnings; S=sys.argv[1]; sys.path[:0]=[S]; sys.path.append(S+"/sk"); warnings.filterwarnings("ignore")
import numpy as np
from scipy import ndimage as ndi
from sklearn.linear_model import LogisticRegression
from feat import ranks,fill
REL=["relief500","relief2k","slope","elev","tpi500","tpi2k","expo"]; tr=[]
for i,(g,aoi,X,rc,N) in enumerate(pickle.load(open(S+"/cells.pkl","rb"))):
    z=np.load(f"{S}/aster/cell{i}.npz"); F={k:X[...,N.index(k)] for k in REL}
    r=(np.arange(aoi.shape[0])*5+2)/2; c=(np.arange(aoi.shape[1])*5+2)/2; m=np.meshgrid(r,c,indexing="ij")
    for k in z.files:
        a=fill(z[k].astype("float32"))
        for n,v in ((k,ndi.gaussian_filter(a,2.5)),(k+"_hi",ndi.gaussian_filter(ndi.maximum_filter(ndi.gaussian_filter(a,1.2),13),2.5))): F[n]=ranks(ndi.map_coordinates(v,m,order=1,mode="nearest"),aoi)
    tr.append((aoi,F,rc))
KS=list(tr[0][1])
def load(d):
    o=[]
    for f in sorted(glob.glob(S+"/"+d+"/a*.pkl"),key=lambda p:int(re.findall(r"a(\d+)\.pkl",p)[0])):
        m,X,rc,N=pickle.load(open(f,"rb")); o.append((m,{k:X[...,N.index(k)] for k in KS},rc))
    return o
tr+=load("blind"); te=load("blind2"); print("training areas",len(tr))

# Is the model just seeing mined ground? Ignore everything within 400 m of a site, for training and for scoring.
# Smoothed features only: the *_hi ones carry values from up to 260 m away and would leak the pit back in.
SM=[k for k in KS if not k.endswith("_hi")]; AS=[k for k in SM if k not in REL]
def dist(aoi,rc): q=np.ones(aoi.shape,bool); q[rc[:,0],rc[:,1]]=False; return ndi.distance_transform_edt(q)*100
def disk(a,b): y,x=np.ogrid[-9:10,-9:10]; r=np.hypot(x,y)*100; return (r>a)&(r<=b)
def train(ks,a,b,seed=0):
    rng=np.random.default_rng(seed); X,Y,W=[],[],[]
    for aoi,F,rc in tr:
        d=dist(aoi,rc); p=np.argwhere(aoi&(d>a)&(d<=b)); n=np.argwhere(aoi&(d>1200)); p=p[rng.choice(len(p),min(1500,len(p)),False)]; n=n[rng.choice(len(n),min(1500,len(n)),False)]
        q=np.r_[p,n]; X.append(np.stack([F[k][q[:,0],q[:,1]] for k in ks],-1)); Y.append(np.r_[np.ones(len(p)),np.zeros(len(n))]); W.append(np.r_[np.full(len(p),1500/len(p)),np.full(len(n),1500/len(n))])
    m=LogisticRegression(C=.01,max_iter=500).fit(np.concatenate(X),np.concatenate(Y),sample_weight=np.concatenate(W))
    return lambda F:m.predict_proba(np.stack([F[k] for k in ks],-1).reshape(-1,len(ks)))[:,1].reshape(F["elev"].shape)
def auc(c,s,a,b,hill):   # mean score in the ring around a site, against the same ring around every other point
    aoi,F,rc=c; k=disk(a,b).astype("float32"); s=np.where(aoi,s,0); q=ndi.convolve(s.astype("float32"),k)/np.maximum(ndi.convolve(aoi.astype("float32"),k),1)
    ok=aoi&(F["relief500"]>.5) if hill else aoi; bg=np.sort(q[ok&(dist(aoi,rc)>1200)]); t=ok[rc[:,0],rc[:,1]]
    if t.sum()<4 or len(bg)<200: return np.nan
    return float(np.mean(np.searchsorted(bg,q[rc[t,0],rc[t,1]])/len(bg)))
bs=np.random.default_rng(0).integers(0,len(te),(4000,len(te)))
for a,b,label in((-1,300,"including the mine itself (0-300 m)"),(400,800,"mine excluded (ring 400-800 m)")):
    fs={"relief500":lambda F:F["relief500"],"relief+ASTER":train(REL+AS,a,b),"ASTER only":train(AS,a,b)}; R={n:np.array([[auc(c,f(c[1]),a,b,h) for h in(False,True)] for c in te]) for n,f in fs.items()}; print(label)
    for n,r in R.items():
        o=f"  {n:13s} all {np.nanmean(r[:,0]):.3f} hill {np.nanmean(r[:,1]):.3f}"
        if n!="relief500":
            d=r-R["relief500"]
            for j,t in((0,"all"),(1,"hill")): q=np.nanpercentile(np.nanmean(d[bs,j],1),[2.5,97.5]); o+=f" | {t} gain {np.nanmean(d[:,j]):+.3f} CI[{q[0]:+.3f},{q[1]:+.3f}] {np.nansum(d[:,j]>0):.0f}/{np.isfinite(d[:,j]).sum()}"
        print(o,flush=True)
