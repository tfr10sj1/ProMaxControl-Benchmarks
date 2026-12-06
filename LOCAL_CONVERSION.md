# Convert original downloads locally

Download the archives using the links in the dataset directory. Keep any source data outside tracked repository folders. The `local-data/` output folder is ignored by Git. Local conversion is not a permission to redistribute data; comply with the original terms.

Python 3 with NumPy and SciPy is required:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install numpy scipy
.venv/bin/python tools/convert_local.py silverbox ~/Downloads/SilverboxFiles.zip
.venv/bin/python tools/convert_local.py wiener-hammerstein ~/Downloads/WienerHammerstein2009Files.zip
.venv/bin/python tools/convert_local.py emps ~/Downloads/EMPS.zip
.venv/bin/python tools/convert_local.py cascaded-tanks ~/Downloads/CascadedTanksFiles.zip
```

This converter is specific to the four named archive layouts. It preserves all mapped sample arrays, sample order and original units; scalar parameters are recorded in INTEGRITY.json. It rejects unexpected MAT files or unmapped sample arrays. No time vector is synthesized. The original archive is read only. The CSV's round-trip values are compared bitwise in the original numeric dtype. It does not convert other dataset formats or train a model.
