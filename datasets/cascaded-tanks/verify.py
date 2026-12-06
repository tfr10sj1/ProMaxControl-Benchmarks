"""Verify original MAT and all 4096 split CSV binary64 values; run with NumPy and SciPy installed."""
import csv, json, hashlib
from pathlib import Path
import numpy as np
from scipy.io import loadmat
p=Path(__file__).parent
manifest=json.loads((p/"INTEGRITY.json").read_text())
for item in manifest["original_data_members"]:
    assert hashlib.sha256((p/item["path"]).read_bytes()).hexdigest()==item["sha256"]
m=loadmat(p/"original/dataBenchmark.mat")
assert float(m["Ts"].item())==4
count=0
for item in manifest["runs"]:
    f=p/item["file"]
    assert hashlib.sha256(f.read_bytes()).hexdigest()==item["sha256"]
    with f.open(newline="") as s:
        rows=csv.DictReader(s)
        a=np.array([[float(r[k]) for k in item["columns"]] for r in rows],dtype=np.float64)
    assert a.shape==(1024,2)
    for i,k in enumerate(item["columns"]):
        assert np.array_equal(a[:,i].view(np.uint64),m[k].reshape(-1).astype(np.float64).view(np.uint64))
    count+=a.size
assert count==4096
print("PASS",count,"original numeric values")
