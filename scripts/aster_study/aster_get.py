import sys,json,glob,time; sys.path.insert(0,r"m:\projects\gold"); S=sys.argv[1]
import numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from sarprospect import data as D
n1,n2,n3,n4,n5,n6=[f"SWIR_b{i}" for i in range(1,7)]   # ASTER bands 4..9
E1=[(f"({n1}+{n3})/{n2}",1.4,3.0),(f"({n2}+{n4})/{n3}",1.4,2.8),(f"({n4}+{n6})/{n5}",1.4,2.8)]
E2=[(f"({n3}+{n6})/({n4}+{n5})",.6,1.6),(f"{n1}/{n3}",.7,2.2),(f"{n1}",0,255)]
E3=[("TIR_b2*TIR_b2/(TIR_b1*TIR_b3)",.9,1.1),("TIR_b4/TIR_b5",.85,1.15),("TIR_b3/TIR_b4",.8,1.1)]
NAMES=["kao_alun","sericite","carb_chl","mgoh","b4_b6","b4","quartz","carbonate","mafic"]
def pick(b,n=4):
    a=D.box(*b); its=D.search("aster-l1t",b,"2000-03-01/2008-04-01",max_items=500); o=[]
    for i in its:
        if not {"SWIR","TIR"}<=set(i["assets"]): continue
        cov=D.shape(i["geometry"]).intersection(a).area/a.area; cc=i["properties"].get("eo:cloud_cover",0) or 0; m=int(i["properties"]["datetime"][5:7])
        o.append((round(cov,1)-cc/20-abs(m-6.5)/12,i["id"],i))
    o.sort(key=lambda t:t[:2],reverse=True); return [t[2] for t in o[:n]]
def norm(a):
    v=np.log(a); return v-np.nanmedian(v)
def cell(d):
    b=json.load(open(d+"/result.json",encoding="utf8"))["grid"]["bbox"]; f=Path(S)/"aster"/(Path(d).name+".npz")
    if f.exists(): return d,"cached"
    g=D.make_grid(b); its=pick(b); t=time.time()
    def one(a):
        i,(asset,bands)=a
        for k in range(2):
            try: return D.crop("aster-l1t",i,g,(asset,),bands,multiband=True)
            except D.DataError as e: err=e
        print('LOST',i['id'],asset,err,flush=True)
        return [np.full(g.shape,np.nan,"float32")]*3
    jobs=[(i,x) for i in its for x in (("SWIR",E1),("SWIR",E2),("TIR",E3))]
    with ThreadPoolExecutor(4) as ex: r=list(ex.map(one,jobs))
    out={}
    for k,nm in enumerate(NAMES):
        st=[norm(np.maximum(r[3*s+k//3][k%3],1e-3)) for s in range(len(its))]; out[nm]=D._nanmedian(st)[::2,::2].astype("float16")
    np.savez_compressed(f,**out); return d,[i["id"][8:30] for i in its],"nan",round(float(np.isnan(out["sericite"]).mean()),3),round(time.time()-t,1)
if __name__=="__main__":
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(cell,sys.argv[2:] or sorted(glob.glob(r"m:\projects\gold\data\eval\cell*"))): print(r,flush=True)
