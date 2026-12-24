import sys,pickle,glob,warnings; S=sys.argv[1]; sys.path[:0]=[S]; sys.path.append(S+"/sk"); warnings.filterwarnings("ignore")
import numpy as np
from pathlib import Path
from scipy import ndimage as ndi
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from feat import ranks,fill
cells=pickle.loads((Path(S)/"cells.pkl").read_bytes()); base=cells[0][4]; out=[]
for i,(g,aoi,X,rc,N) in enumerate(cells):
    z=np.load(f"{S}/aster/cell{i}.npz"); F=[];nn=[]
    for k in z.files:
        a=fill(z[k].astype("float32")); sm=ndi.gaussian_filter(a,100/40); hi=ndi.gaussian_filter(ndi.maximum_filter(ndi.gaussian_filter(a,1.2),13),2.5)
        for n,v in ((k,sm),(k+"_hi",hi)):   # stored at 40 m; resample to the 100 m grid
            r=(np.arange(aoi.shape[0])*5+2)/2; c=(np.arange(aoi.shape[1])*5+2)/2
            F.append(ndi.map_coordinates(v,np.meshgrid(r,c,indexing="ij"),order=1,mode="nearest")); nn.append(n)
    out.append((aoi,np.concatenate([X,np.stack([ranks(f,aoi) for f in F],-1)],-1),rc,N+nn))
N=out[0][3]; IX={k:i for i,k in enumerate(N)}
def auc(c,s,hill=False):
    aoi,X,rc,_=c; ok=aoi&(X[...,IX["relief500"]]>.5) if hill else aoi   # hill = upper half of relief
    y,x=np.ogrid[-5:6,-5:6]; q=ndi.maximum_filter(np.where(aoi,s,-9),footprint=x*x+y*y<=25); bg=np.sort(q[ok]); k=ok[rc[:,0],rc[:,1]]
    if k.sum()<4: return np.nan
    v=q[rc[k,0],rc[k,1]]; return float(np.mean(.5*(np.searchsorted(bg,v,"left")+np.searchsorted(bg,v,"right"))/len(bg)))
print("sites in upper-relief half:",[int((c[1][...,IX["relief500"]]>.5)[c[2][:,0],c[2][:,1]].sum()) for c in out])
rows=[]
for k in N:
    for sg in (1,-1):
        a=[auc(c,sg*c[1][...,IX[k]]) for c in out]; h=[auc(c,sg*c[1][...,IX[k]],True) for c in out]; rows.append((np.nanmean(h),np.nanmean(a),("+" if sg>0 else "-")+k,sum(v>.5 for v in h),np.isfinite(h).sum()))
rows.sort(reverse=True); print("single features by WITHIN-HILL AUC  (hill, all, name, areas>0.5)")
for r in rows[:14]: print(f"  {r[0]:.3f} {r[1]:.3f} {r[2]:14s} {r[3]}/{r[4]}")
rng=np.random.default_rng(0)
def sample(c):
    aoi,X,rc,_=c; m=np.ones(aoi.shape,bool); m[rc[:,0],rc[:,1]]=False; d=ndi.distance_transform_edt(m)*100
    p=np.argwhere(aoi&(d<=200)); n=np.argwhere(aoi&(d>1000)); p=p[rng.choice(len(p),min(1500,len(p)),False)]; n=n[rng.choice(len(n),1500,False)]
    return np.r_[X[p[:,0],p[:,1]],X[n[:,0],n[:,1]]],np.r_[np.ones(len(p)),np.zeros(len(n))],np.r_[np.full(len(p),1500/len(p)),np.ones(len(n))]
T=[sample(c) for c in out]
REL=["relief500","relief2k","slope","elev","tpi500","tpi2k","expo"]; AST=[k for k in N if k not in base]; RAD=["C","Lhh","Lhv","L_C","hv_hh","Ctex","Ltex","dens"]
print("LEAVE-ONE-AREA-OUT   relief500 alone: all %.3f hill %.3f"%tuple(np.nanmean([auc(c,c[1][...,IX["relief500"]],h) for c in out]) for h in(False,True)))
for sn,ks in {"relief":REL,"relief+radar":REL+RAD,"relief+ASTER":REL+AST,"relief+radar+ASTER":REL+RAD+AST,"ASTER only":AST}.items():
    ix=[IX[k] for k in ks]
    for mn,mk in {"logit":lambda:LogisticRegression(C=.01,max_iter=500),"forest":lambda:RandomForestClassifier(200,min_samples_leaf=60,max_features=.35,n_jobs=16,random_state=0)}.items():
        A,H=[],[]
        for j,c in enumerate(out):
            X,y,w=(np.concatenate([t[q] for i,t in enumerate(T) if i!=j]) for q in range(3)); m=mk().fit(X[:,ix],y,sample_weight=w)
            s=m.predict_proba(c[1][...,ix].reshape(-1,len(ix)))[:,1].reshape(c[0].shape); A.append(auc(c,s)); H.append(auc(c,s,True))
        print(f"  {sn:19s}{mn:7s} all {np.nanmean(A):.3f}  hill {np.nanmean(H):.3f}",[round(v,2) for v in H],flush=True)
