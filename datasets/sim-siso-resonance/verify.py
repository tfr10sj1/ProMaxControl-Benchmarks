"""Run python3 verify.py after extracting the ZIP.
Checks bytes, row timing and independent Python plant replay. No fitting."""
import csv, hashlib, json, math
from pathlib import Path
from plant_model import TRUTH, reset, step, output
root=Path(__file__).parent
manifest=json.loads((root/"INTEGRITY.json").read_text())
for item in manifest["files"]:
    data=(root/item["path"]).read_bytes()
    assert hashlib.sha256(data).hexdigest()==item["sha256"],item["path"]
nu=len(TRUTH["B"][0]); ny=len(TRUTH["C"])
for name in ("identification","validation","test","stress"):
    x=reset(); err=0.; count=0
    with (root/(name+".csv")).open(newline="") as f:
        for k,r in enumerate(csv.DictReader(f)):
            assert abs(float(r["time_s"])-k*TRUTH["Ts_seconds"])<1e-10
            u=[float(r[f"u{j+1}"]) for j in range(nu)]
            y=[float(r[f"y{j+1}"]) for j in range(ny)]
            yp=output(x)
            d=float(r.get("d1",0))
            for j in range(ny):
                yp[j]+=float(r.get(f"measurement_noise_y{j+1}",0))
                err=max(err,abs(y[j]-yp[j]))
            x=step(x,u,d); count+=1
    assert count==manifest["records"][name]["rows"]
    assert err<1e-9,(name,err)
    print(name,count,"rows","max_abs_replay_error",err)
print("PASS: file hashes, time grid and plant replay")
