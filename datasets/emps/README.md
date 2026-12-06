# EMPS

Electromechanical positioning system measured under closed-loop control.

- [Benchmark documentation](https://www.nonlinearbenchmark.org/benchmarks/emps)
- [Original source / access](https://drive.google.com/file/d/1zwoXYa9-3f8NQ0ohzmjpF7UxbNgRTHkS/view)
- Data license: Redistribution permission not verified.
- Status: Source link only.

## Test setup

DATA_EMPS and DATA_EMPS_PULSES: 24841 samples each, approximately 1 ms. Preserve measured t; vir is applied force, qm position, qg reference. Do not confuse reference and actuator input.

## Published reference results

[reference_results.csv](reference_results.csv): selected numerical results from Table 6, Schoukens, Champneys, Beintema and Rogers (2026), *Benchmarking for nonlinear system identification: Submission platform and baseline results*, https://doi.org/10.1017/dce.2026.10067. Article license: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Free-run RMSE; match evaluation windows, initialization and units. These are not MATLAB or ProMaxControl results.
