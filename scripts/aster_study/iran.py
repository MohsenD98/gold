"""Does the US-trained model rank known Iranian gold deposits high? One 20 km box per deposit; model and score fixed beforehand.
Training: all 44 US areas, relief+ASTER logistic, same settings as the confirmed blind test."""
import sys,csv,json,re,glob,pickle,warnings; S=sys.argv[1]; sys.path[:0]=[S,r"m:\projects\gold"]; sys.path.append(S+"/sk"); warnings.filterwarnings("ignore")
import math
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
CSVF=Path(r"m:\projects\gold\research_notes")/"راه های اکتشاف طلا برای اپ"/"iran_gold_deposits.csv"
MAXACC=float(sys.argv[2]) if len(sys.argv)>2 else 1000
rows=[]
for r in csv.DictReader(open(CSVF,encoding="utf-8-sig")):
    try: la,lo,ac=float(r["lat"]),float(r["lon"]),float(r["accuracy_m"] or 1e9)
    except ValueError: continue
    if ac<=MAXACC and all(math.hypot(la-q["lat"],(lo-q["lon"])*.83)>.02 for q in rows): rows.append({"name":r["name_en"],"lat":la,"lon":lo,"acc":ac,"type":r["type"]})
print("usable deposits",len(rows),flush=True)
if __name__=="__main__":
    import blind as BL; BL.OUT=Path(S)/"iran"; BL.OUT.mkdir(exist_ok=True)
    # off-centre by a fixed pattern so the deposit is not always in the middle
    A=[([round(r["lon"]-.11+.05*((i%3)-1),4),round(r["lat"]-.09+.04*((i//3%3)-1),4),round(r["lon"]+.11+.05*((i%3)-1),4),round(r["lat"]+.09+.04*((i//3%3)-1),4)],[r]) for i,r in enumerate(rows)]
    def safe(a):
        i,x=a; key=re.sub(r"\W+","_",x[1][0]["name"])
        try: return key,BL.build((key,x))
        except Exception as e: return key,"FAILED",repr(e)[:120]
    with ThreadPoolExecutor(5) as ex:
        for r in ex.map(safe,enumerate(A)): print(r,flush=True)
