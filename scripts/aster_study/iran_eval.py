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
tr+=load("blind")+load("blind2"); te=tr[-1:]; print("training areas",len(tr))
rng=np.random.default_rng(0); XX,Y,W=[],[],[]
for aoi,F,rc in tr:
    X=np.stack([F[k] for k in KS],-1); q=np.ones(aoi.shape,bool); q[rc[:,0],rc[:,1]]=False; d=ndi.distance_transform_edt(q)*100
    p=np.argwhere(aoi&(d<=200)); n=np.argwhere(aoi&(d>1000)); p=p[rng.choice(len(p),min(1500,len(p)),False)]; n=n[rng.choice(len(n),1500,False)]
    XX.append(np.r_[X[p[:,0],p[:,1]],X[n[:,0],n[:,1]]]); Y.append(np.r_[np.ones(len(p)),np.zeros(len(n))]); W.append(np.r_[np.full(len(p),1500/len(p)),np.ones(len(n))])
M=LogisticRegression(C=.01,max_iter=500).fit(np.concatenate(XX),np.concatenate(Y),sample_weight=np.concatenate(W))
def fit(ks):
    ix=[KS.index(k) for k in ks]; m=LogisticRegression(C=.01,max_iter=500).fit(np.concatenate(XX)[:,ix],np.concatenate(Y),sample_weight=np.concatenate(W))
    return lambda F:m.predict_proba(np.stack([F[k] for k in ks],-1).reshape(-1,len(ks)))[:,1].reshape(F["elev"].shape)
AS=[k for k in KS if k not in REL]

import csv,math; sys.argv=[sys.argv[0],S,"2000"]
import iran as IR
key=lambda n: re.sub(r"\W+","_",n); info={key(r["name"]):r for r in IR.rows}
MOD={"relief500":lambda F:F["relief500"],"relief+ASTER":lambda F:M.predict_proba(np.stack([F[k] for k in KS],-1).reshape(-1,len(KS)))[:,1].reshape(F["elev"].shape),"ASTER only":fit(AS)}
rows=[]
for n,r in info.items():
    try: m,X,rc,N=pickle.load(open(f"{S}/iran/a{n}.pkl","rb"))
    except OSError: print("missing",n); continue
    if not len(rc): print("outside box",n); continue
    F={k:X[...,N.index(k)] for k in KS}; R=max(500,r["acc"]); w=int(R/100); y,x=np.ogrid[-w:w+1,-w:w+1]; dk=x*x+y*y<=w*w; o=[]
    for f in MOD.values():
        q=ndi.maximum_filter(np.where(m,f(F),-9),footprint=dk); b=np.sort(q[m]); v=q[tuple(rc[0])]; o.append(.5*(np.searchsorted(b,v,"left")+np.searchsorted(b,v,"right"))/len(b))
    rows.append((n,r["type"],int(r["acc"]),o))
print("rank of each deposit inside its own 20 km box, 1 = best, 0.5 = chance   ",list(MOD))
for n,t,a,o in sorted(rows,key=lambda r:-r[3][1]): print(f"  {n[:30]:31s}{t[:26]:27s}{a:5d} m ",["%.2f"%v for v in o])
rng=np.random.default_rng(0)
for lab,sel in (("all",rows),("gold deposits (no porphyry copper)",[r for r in rows if not r[1].startswith("porphyry Cu")]),("position within 1 km",[r for r in rows if r[2]<=1000])):
    A=np.array([r[3] for r in sel]); bs=rng.integers(0,len(A),(5000,len(A))); print(lab,"n",len(A))
    for j,k in enumerate(MOD):
        q=np.percentile(A[bs,j].mean(1),[2.5,97.5]); g=np.percentile((A[:,j]-A[:,0])[bs].mean(1),[2.5,97.5]); print(f"   {k:13s} mean {A[:,j].mean():.3f} CI[{q[0]:.2f},{q[1]:.2f}]  in top 20%: {(A[:,j]>.8).sum()}/{len(A)}"+("" if j==0 else f"  gain {(A[:,j]-A[:,0]).mean():+.3f} CI[{g[0]:+.2f},{g[1]:+.2f}]"))
