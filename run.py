"""Exact, finite audit of ranking-metric axioms; no retrieval benchmark."""
from fractions import Fraction as F
from itertools import product
import hashlib
import json
import math
from pathlib import Path
import platform
import sys
import time

ROOT = Path(__file__).resolve().parent

def metric(labels, square=False):
    d = sum((F(r, 2**i) for i, r in enumerate(labels)), F(0))
    return d*d if square else d

def record(labels, changed, kind, detail):
    return dict(before=list(labels), after=list(changed), kind=kind, detail=detail,
                linear_before=str(metric(labels)),linear_after=str(metric(changed)),
                squared_before=str(metric(labels,True)),squared_after=str(metric(changed,True)))

def shapley(values, m):
    return [sum((F(math.factorial(s.bit_count())*math.factorial(m-s.bit_count()-1),math.factorial(m))
                 *(values[s | (1<<i)]-values[s]) for s in range(1<<m) if not s & (1<<i)),F(0)) for i in range(m)]

def main():
    start = time.perf_counter()
    cases=[]
    for n in [2,3]:
        for r in product(range(4),repeat=n):
            for i in range(n):
                for new in range(r[i]+1,4):
                    changed=list(r);changed[i]=new
                    cases.append(record(r,changed,'relevance',dict(position=i,new=new)))
            for i in range(n):
                for j in range(i+1,n):
                    if r[j]>r[i]:
                        changed=list(r);changed[i],changed[j]=changed[j],changed[i]
                        cases.append(record(r,changed,'position',dict(high=i,low=j)))
    witness={}
    for key,squared in [('linear',False),('squared',True)]:
        corners=[metric(x,squared) for x in [(0,0),(1,0),(0,1),(1,1)]]
        witness[key]=dict(corners=[str(v) for v in corners],mixed_difference=str(corners[3]-corners[1]-corners[2]+corners[0]))
    # Three meaningful binary features and one dummy; tie policy is document ID.
    docs=[[1,0,1,1],[0,1,1,0],[0,0,1,1]]
    weights=[3,2,0,0]
    rel=[3,2,0]
    games=[]
    for squared in [False,True]:
        vals=[];rankings=[]
        for mask in range(16):
            scores=[sum(x*w for i,(x,w) in enumerate(zip(doc,weights)) if mask & (1<<i)) for doc in docs]
            ordering=sorted(range(3),key=lambda j:(-scores[j],j))
            rankings.append(ordering);vals.append(metric([rel[j] for j in ordering],squared))
        phi=shapley(vals,4)
        games.append(dict(metric='squared' if squared else 'linear',documents=docs,weights=weights,
            relevance=rel,coalition_values=[str(v) for v in vals],rankings=rankings,
            attributions=[str(v) for v in phi],efficiency_residual=str(sum(phi)-(vals[-1]-vals[0]))))
    c=1/math.log2(3)
    result=dict(scope='Authored mathematical fixtures; not natural retrieval evaluation',
        census=dict(lengths=[2,3],labels=[0,1,2,3],vectors=80,comparisons=len(cases)),
        violations={key:sum(F(c[key+'_after'])<F(c[key+'_before']) for c in cases) for key in ['linear','squared']},
        rectangular_witness=witness,ndcg=dict(before=[1,0],after=[1,2],rational_before='1',rational_after='4/5',
            log_before=1.0,log_after=(1+2*c)/(2+c),log_discount=c),games=games,cases=cases)
    out=json.dumps(result,indent=2)+'\n'
    (ROOT/'results/audit.json').write_text(out)
    provenance=dict(protocol_sha256=hashlib.sha256((ROOT/'PROTOCOL.md').read_bytes()).hexdigest(),
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        output_sha256=hashlib.sha256(out.encode()).hexdigest(),python=sys.version,platform=platform.platform(),
        elapsed_seconds=time.perf_counter()-start)
    (ROOT/'results/run-metadata.json').write_text(json.dumps(provenance,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['cases','games']},indent=2))

if __name__=='__main__':main()
