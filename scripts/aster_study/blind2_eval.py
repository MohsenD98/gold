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
rng=np.random.default_rng(0); XX,Y,W=[],[],[]
for aoi,F,rc in tr:
    X=np.stack([F[k] for k in KS],-1); q=np.ones(aoi.shape,bool); q[rc[:,0],rc[:,1]]=False; d=ndi.distance_transform_edt(q)*100
    p=np.argwhere(aoi&(d<=200)); n=np.argwhere(aoi&(d>1000)); p=p[rng.choice(len(p),min(1500,len(p)),False)]; n=n[rng.choice(len(n),1500,False)]
    XX.append(np.r_[X[p[:,0],p[:,1]],X[n[:,0],n[:,1]]]); Y.append(np.r_[np.ones(len(p)),np.zeros(len(n))]); W.append(np.r_[np.full(len(p),1500/len(p)),np.ones(len(n))])
M=LogisticRegression(C=.01,max_iter=500).fit(np.concatenate(XX),np.concatenate(Y),sample_weight=np.concatenate(W))
def auc(c,s,hill):
    aoi,F,rc=c; ok=aoi&(F["relief500"]>.5) if hill else aoi; y,x=np.ogrid[-5:6,-5:6]; q=ndi.maximum_filter(np.where(aoi,s,-9),footprint=x*x+y*y<=25); bg=np.sort(q[ok]); k=ok[rc[:,0],rc[:,1]]
    if k.sum()<4: return np.nan
    v=q[rc[k,0],rc[k,1]]; return float(np.mean(.5*(np.searchsorted(bg,v,"left")+np.searchsorted(bg,v,"right"))/len(bg)))
def cap(c,s,frac=.1):  # share of sites inside the best 10% of the area (500 m tolerance)
    aoi,F,rc=c; t=np.quantile(s[aoi],1-frac); d=ndi.distance_transform_edt(~(aoi&(s>=t)))*100; b=(d[aoi]<=500).mean(); return float((d[rc[:,0],rc[:,1]]<=500).mean()),float(b)
def fit(ks):
    ix=[KS.index(k) for k in ks]; m=LogisticRegression(C=.01,max_iter=500).fit(np.concatenate(XX)[:,ix],np.concatenate(Y),sample_weight=np.concatenate(W))
    return lambda F:m.predict_proba(np.stack([F[k] for k in ks],-1).reshape(-1,len(ks)))[:,1].reshape(F["elev"].shape)
AS=[k for k in KS if k not in REL]
S_={"baseline relief500":lambda F:F["relief500"],
    "PRIMARY relief+ASTER":lambda F:M.predict_proba(np.stack([F[k] for k in KS],-1).reshape(-1,len(KS)))[:,1].reshape(F["elev"].shape),
    "logit relief":fit(REL),"logit ASTER":fit(AS)}
print("BLIND areas",len(te),"sites",sum(len(c[2]) for c in te)); R={}
for n,f in S_.items():
    R[n]=np.array([[auc(c,f(c[1]),h) for h in(False,True)]+list(cap(c,f(c[1]))) for c in te])
B=R["baseline relief500"]; bs=np.random.default_rng(0).integers(0,len(te),(4000,len(te)))
for n,r in R.items():
    o=f"{n:23s} all {np.nanmean(r[:,0]):.3f}  hill {np.nanmean(r[:,1]):.3f}  sites near top10% {np.mean(r[:,2]):.2f} (chance {np.mean(r[:,3]):.2f})"
    if r is not B:
        for j,t in((0,"all"),(1,"hill")): d=r[:,j]-B[:,j]; q=np.nanpercentile(np.nanmean(d[bs],1),[2.5,97.5]); o+=f" | {t} gain {np.nanmean(d):+.3f} CI[{q[0]:+.3f},{q[1]:+.3f}] better in {np.nansum(d>0):.0f}/{np.isfinite(d).sum()}"
    print(o)
