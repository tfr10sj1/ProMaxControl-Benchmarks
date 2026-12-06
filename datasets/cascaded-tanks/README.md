# Cascaded Tanks

Two coupled water tanks, free outflow and overflow; pump command to lower-tank level measurement.

- [Benchmark documentation](https://www.nonlinearbenchmark.org/benchmarks/cascaded-tanks)
- [Original source / access](https://doi.org/10.4121/12960104)
- Data license: CC BY-SA 4.0.
- Status: CSV included.

## Test setup

Use estimation.csv (uEst, yEst) for fitting and validation.csv (uVal, yVal) as untouched final free-run test. Both have 1024 samples, Ts = 4 s. No original time vector; set sampling time manually. Input is pump command, output is lower tank level measurement; signals are voltages, not physical water height or flow. See [license and attribution](LICENSE-DATA.md) and [integrity manifest](INTEGRITY.json).

[Estimation CSV](estimation.csv) · [Validation CSV](validation.csv)

Schoukens, M. and Noël, J. P. (2020). *Cascaded Tanks Benchmark Combining Soft and Hard Nonlinearities*. 4TU.ResearchData. DOI: https://doi.org/10.4121/12960104. CC BY-SA 4.0. Only MAT-to-CSV formatting changed. Original archive obtained via benchmark distribution; the 4TU copy was not retrieved for byte comparison.

## Published reference results

[reference_results.csv](reference_results.csv): selected numerical results from Table 6, Schoukens, Champneys, Beintema and Rogers (2026), *Benchmarking for nonlinear system identification: Submission platform and baseline results*, https://doi.org/10.1017/dce.2026.10067. Article license: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Free-run RMSE; match evaluation windows, initialization and units. These are not MATLAB or ProMaxControl results.

[Download complete data ZIP](Cascaded_Tanks.zip). The archive contains both complete original data files (MAT and supplied CSV), full-precision split CSVs and documentation. Setup images/video and the original paper are not repackaged; see the linked source. M. Schoukens, P. Mattsson, T. Wigren and J.-P. Noël (2020), Cascaded Tanks Benchmark Combining Soft and Hard Nonlinearities, 4TU.ResearchData, https://doi.org/10.4121/12960104.
