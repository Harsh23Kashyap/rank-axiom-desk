"""Independent audit using Decimal metrics and permutation Shapley averaging."""
import copy
from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import itertools
import json
import math
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def value(r, squared=False):
    v=Decimal(0)
    for i,x in enumerate(r):v+=Decimal(x)/(Decimal(2)**i)
    return v**2 if squared else v

def number(x):
    n,d=Fraction(x).as_integer_ratio()
    return Decimal(n)/Decimal(d)

def validate(d):
    with localcontext() as ctx:
        ctx.prec=60
        expected=[]
        for n in (2,3):
            for vec in itertools.product((0,1,2,3),repeat=n):
                for pos,old in enumerate(vec):
                    for new in (0,1,2,3):
                        if new>old:
                            other=list(vec);other[pos]=new
                            expected.append((tuple(vec),tuple(other),'relevance'))
                for a,b in itertools.combinations(range(n),2):
                    if vec[a]<vec[b]:
                        other=list(vec);other[a],other[b]=other[b],other[a]
                        expected.append((tuple(vec),tuple(other),'position'))
        actual=[(tuple(c['before']),tuple(c['after']),c['kind']) for c in d['cases']]
        assert sorted(actual)==sorted(expected),'Cohort mismatch'
        assert len(actual)==414 and d['census']['comparisons']==414 and d['census']['vectors']==80
        for c in d['cases']:
            for key,sq in [('linear',False),('squared',True)]:
                for side in ('before','after'):
                    assert value(c[side],sq)==number(c[key+'_'+side]),'Bad metric arithmetic'
                assert number(c[key+'_after'])>=number(c[key+'_before']),'Axiom failure'
        for key,sq in [('linear',False),('squared',True)]:
            w=d['rectangular_witness'][key]
            vals=[value(r,sq) for r in [(0,0),(1,0),(0,1),(1,1)]]
            assert list(map(number,w['corners']))==vals
            assert number(w['mixed_difference'])==vals[3]-vals[1]-vals[2]+vals[0]
            assert d['violations'][key]==0
        assert number(d['rectangular_witness']['squared']['mixed_difference'])==1
        assert d['ndcg']['rational_before']=='1' and d['ndcg']['rational_after']=='4/5'
        c=Decimal(2).ln()/Decimal(3).ln()
        assert abs(float((1+2*c)/(2+c))-d['ndcg']['log_after'])<1e-14
        for game in d['games']:
            reconstructed=[]
            for coalition in range(16):
                scores=[]
                for doc in game['documents']:
                    scores.append(sum(doc[i]*game['weights'][i] for i in range(4) if (coalition>>i)&1))
                ordered=sorted(enumerate(scores),key=lambda t:(-t[1],t[0]))
                ids=[p[0] for p in ordered]
                assert ids==game['rankings'][coalition]
                val=value([game['relevance'][i] for i in ids],game['metric']=='squared')
                assert val==number(game['coalition_values'][coalition])
                reconstructed.append(val)
            phis=[Decimal(0)]*4
            for perm in itertools.permutations(range(4)):
                coalition=0
                for i in perm:
                    new=coalition+2**i
                    phis[i]+=reconstructed[new]-reconstructed[coalition]
                    coalition=new
            phis=[p/24 for p in phis]
            for a,b in zip(phis,map(number,game['attributions'])):assert abs(a-b)<Decimal('1e-50')
            assert abs(sum(phis)-(reconstructed[-1]-reconstructed[0]))<Decimal('1e-50')
            assert phis[2]==phis[3]==0
            assert game['efficiency_residual']=='0'
    return True

if __name__=='__main__':
    d=json.loads((ROOT/'results/audit.json').read_text());validate(d)
    corrupt=copy.deepcopy(d);corrupt['cases'][0]['linear_after']='999'
    caught=False
    try:validate(corrupt)
    except AssertionError:caught=True
    assert caught,'Planted arithmetic corruption accepted'
    corrupt=copy.deepcopy(d);corrupt['cases'].pop()
    missing=False
    try:validate(corrupt)
    except AssertionError:missing=True
    assert missing,'Missing cohort record accepted'
    report=dict(passed=True,comparisons_checked=len(d['cases']),metrics_per_comparison=2,
        corners_checked=8,coalitions_checked=32,permutations_per_game=24,
        planted_arithmetic_corruption_rejected=caught,planted_missing_case_rejected=missing,
        input_sha256=hashlib.sha256((ROOT/'results/audit.json').read_bytes()).hexdigest(),
        checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope='Same environment independent numerical implementation; no external peer review')
    (ROOT/'results/independent-check.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
