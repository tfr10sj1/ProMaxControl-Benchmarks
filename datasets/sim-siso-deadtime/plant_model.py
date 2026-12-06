"""Independent plant simulator for this original synthetic benchmark.
No ProMaxControl imports. Python standard library only."""
import json
from pathlib import Path
TRUTH=json.loads((Path(__file__).parent/"truth.json").read_text())
def reset():
    return [0.0]*len(TRUTH["A"])
def output(x):
    return [sum(a*b for a,b in zip(row,x)) for row in TRUTH["C"]]
def step(x,u,d=0.0):
    """x[k+1]; u is actual applied command; disturbance additive to state 1."""
    if len(x)!=len(TRUTH["A"]) or len(u)!=len(TRUTH["B"][0]):
        raise ValueError("state/input dimension mismatch")
    v=[sum(a*b for a,b in zip(ar,x))+sum(a*b for a,b in zip(br,u)) for ar,br in zip(TRUTH["A"],TRUTH["B"])]
    kind=TRUTH.get("nonlinearity")
    if kind=="cubic":
        v[0]+=-0.04*x[0]**3
    elif kind=="coupled":
        v[0]+=-0.025*x[0]**3+0.04*x[0]*x[1]
        v[1]+=-0.03*x[1]**3-0.035*x[0]*x[1]
    v[0]+=d
    return v
def apply_limits(u):
    return [max(-1.0,min(1.0,v)) for v in u]
