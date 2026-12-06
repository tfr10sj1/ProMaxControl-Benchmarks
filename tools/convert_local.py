#!/usr/bin/env python3
"""Convert four known source archives locally; never write into tracked dataset folders."""
from pathlib import Path
import argparse, csv, hashlib, io, json, zipfile
import numpy as np
from scipy.io import loadmat

CONFIG = {
 'silverbox': ('SilverboxFiles.zip', {
  'SilverboxFiles/SNLS80mV.mat': [('SNLS80mV',['V1','V2'],1/610.35)],
  'SilverboxFiles/Schroeder80mV.mat': [('Schroeder80mV',['V1','V2'],1/610.35)]}),
 'wiener-hammerstein': ('WienerHammerstein2009Files.zip', {
  'WienerHammerstein2009Files/WienerHammerBenchMark.mat': [('WienerHammerBenchMark',['uBenchMark','yBenchMark'],'fs')]}),
 'emps': ('EMPS.zip', {
  'DATA_EMPS.mat': [('DATA_EMPS',['t','vir','qm','qg'],'t')],
  'DATA_EMPS_PULSES.mat': [('DATA_EMPS_PULSES',['t','vir','qm','qg','pulses_N'],'t')]}),
 'cascaded-tanks': ('CascadedTanksFiles.zip', {
  'CascadedTanksFiles/dataBenchmark.mat': [('estimation',['uEst','yEst'],'Ts'),('validation',['uVal','yVal'],'Ts')]})}

def sha(b): return hashlib.sha256(b).hexdigest()

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('dataset', choices=CONFIG);p.add_argument('archive',type=Path);args=p.parse_args()
 name,members=CONFIG[args.dataset]
 root=Path(__file__).resolve().parents[1]/'local-data';root.mkdir(exist_ok=True)
 dest=root/args.dataset
 if dest.exists(): raise SystemExit(f'Output already exists: {dest}; move it away before retrying.')
 # Fail before exporting when input structure is unexpected.
 reports=[];arrays=[]
 with zipfile.ZipFile(args.archive) as z:
  if z.testzip() is not None: raise ValueError('ZIP CRC failed')
  actual={n for n in z.namelist() if n.lower().endswith('.mat')}
  if actual!=set(members): raise ValueError(f'Unexpected MAT members: {actual ^ set(members)}')
  for member,specs in members.items():
   raw=z.read(member);d={k:v for k,v in loadmat(io.BytesIO(raw),verify_compressed_data_integrity=True).items() if not k.startswith('__')}
   allkeys={k for _,keys,_ in specs for k in keys}
   scalars={k:v.item() for k,v in d.items() if k not in allkeys and v.size==1}
   if set(d)!=allkeys|set(scalars): raise ValueError('Unmapped array in original MAT')
   for stem,keys,ts in specs:
    cols=[np.asarray(d[k]).reshape(-1) for k in keys]
    if len(set(map(len,cols)))!=1 or any(c.dtype.kind not in 'fiu' or not np.isfinite(c).all() for c in cols): raise ValueError('Unsupported or inconsistent sample vectors')
    if ts=='t': t=float(cols[0][1]-cols[0][0])
    elif ts=='fs': t=1/float(d['fs'].item())
    elif ts=='Ts': t=float(d['Ts'].item())
    else: t=ts
    arrays.append((stem,keys,cols,t,member,sha(raw),scalars))
 dest.mkdir()
 for stem,keys,cols,ts,member,mhash,scalars in arrays:
  target=dest/(stem+'.csv')
  # Python float repr round-trips IEEE binary64; integer values are serialized as exact decimal integers.
  with target.open('w',newline='',encoding='utf-8') as f:
   w=csv.writer(f);w.writerow(keys)
   for row in zip(*cols):w.writerow([str(int(v)) if np.issubdtype(v.dtype,np.integer) else repr(float(v)) for v in row])
  with target.open(newline='',encoding='utf-8') as f:
   r=csv.reader(f);assert next(r)==keys;back=list(zip(*r))
  for col,vals in zip(cols,back):
   restored=np.array(vals,dtype=col.dtype);assert restored.tobytes()==np.ascontiguousarray(col).tobytes()
  reports.append(dict(file=target.name,rows=len(cols[0]),columns=keys,values=sum(map(len,cols)),sha256=sha(target.read_bytes()),original_member=member,original_member_sha256=mhash,sampling_time_seconds=ts,scalars=scalars,roundtrip='bitwise identical in original numeric dtype'))
 (dest/'INTEGRITY.json').write_text(json.dumps(dict(archive=args.archive.name,archive_sha256=sha(args.archive.read_bytes()),files=reports),indent=2),encoding='utf-8')
 print(f'{args.dataset}: {sum(r["values"] for r in reports):,} values verified; saved to {dest}')
if __name__=='__main__': main()
