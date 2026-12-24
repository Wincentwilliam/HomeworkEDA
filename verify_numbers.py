"""Recompute the headline numbers in README.md from the CSV.

Usage: python3 analysis/verify_numbers.py [path/to/mrbeast_videos_clean.csv]
Defaults to data/mrbeast_videos_clean.csv relative to the repo root.
"""
import csv, json, statistics, collections, math, sys
path = sys.argv[1] if len(sys.argv) > 1 else "data/mrbeast_videos_clean.csv"
rows=list(csv.DictReader(open(path,encoding='utf-8-sig')))
def f(r,k):
    v=r.get(k,'')
    return float(v) if v not in ('',None) else None
def med(vals):
    vals=[v for v in vals if v is not None]
    return statistics.median(vals) if vals else None
def spearman(pairs):
    pairs=[p for p in pairs if p[0] is not None and p[1] is not None]
    def ranks(vals):
        order=sorted(range(len(vals)),key=lambda i:vals[i]); r=[0]*len(vals); i=0
        while i<len(vals):
            j=i
            while j+1<len(vals) and vals[order[j+1]]==vals[order[i]]: j+=1
            avg=(i+j)/2+1
            for k in range(i,j+1): r[order[k]]=avg
            i=j+1
        return r
    x=ranks([p[0] for p in pairs]); y=ranks([p[1] for p in pairs])
    mx=sum(x)/len(x); my=sum(y)/len(y)
    num=sum((a-mx)*(b-my) for a,b in zip(x,y)); den=math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
    return len(pairs), num/den
print("rows",len(rows),"cols",list(rows[0].keys()))
print("years",min(int(r['tahun']) for r in rows),max(int(r['tahun']) for r in rows))
print("total_views",sum(f(r,'views') or 0 for r in rows))
print("formats",collections.Counter(r['format'] for r in rows))
print("kategori",collections.Counter(r['kategori'] for r in rows))
print("ada_uang",collections.Counter(r['ada_uang_di_judul'] for r in rows))
print(">3600",sum(1 for r in rows if (f(r,'durasi_detik') or 0)>3600))
print("missing",{k:sum(1 for r in rows if r[k]=='') for k in rows[0]})
default=[r for r in rows if 2018<=int(r['tahun'])<=2026 and r['format']=='長影片' and (f(r,'durasi_detik') or 0)<=3600]
print("default319?",len(default))
# findings scope guesses: a likely default scope? try variants
for name,scope in [
 ("default",default),
 ("2018-2026 long no dur cap",[r for r in rows if 2018<=int(r['tahun'])<=2026 and r['format']=='長影片']),
 ("all <=3600",[r for r in rows if (f(r,'durasi_detik') or 0)<=3600]),
 ("2018-2026 all <=3600",[r for r in rows if 2018<=int(r['tahun'])<=2026 and (f(r,'durasi_detik') or 0)<=3600]),
]:
    print(name, len(scope), "spear views",spearman([(f(r,'nominal_usd'),f(r,'views')) for r in scope]), "spear indeks",spearman([(f(r,'nominal_usd'),f(r,'indeks_tahun_sama')) for r in scope]))
    cats={}
    for r in scope: cats.setdefault(r['kategori'],[]).append(f(r,'indeks_tahun_sama'))
    print(" cats median indeks",sorted([(k,round(med(v),4),len([x for x in v if x is not None])) for k,v in cats.items()],key=lambda x:-x[1]))
# shorts vs long 2022-2026 <=3600
for fmt in ['Shorts','長影片']:
    s=[r for r in rows if 2022<=int(r['tahun'])<=2026 and r['format']==fmt and (f(r,'durasi_detik') or 0)<=3600]
    print(fmt,len(s),"med views",med([f(r,'views') for r in s]),"med eng",med([f(r,'engagement_rate_persen') for r in s]))
print("default KPIs med views",med([f(r,'views') for r in default]),"med eng",med([f(r,'engagement_rate_persen') for r in default]),"pct money",100*sum(1 for r in default if r['ada_uang_di_judul']=='有')/len(default))
print("top10 default",[(r['judul'],f(r,'views')) for r in sorted(default,key=lambda r:-f(r,'views'))[:10]])
