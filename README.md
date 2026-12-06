# ProMaxControl Independent Benchmarks

Independent public catalog for system identification and control engineering. Not the ProMaxControl production code and not affiliated with MathWorks or dataset authors.

| Dataset | Availability | Data license |
|---|---|---|
| [Cascaded Tanks](datasets/cascaded-tanks/README.md) | CSV included | CC BY-SA 4.0 |
| [Silverbox](datasets/silverbox/README.md) | Source link only | Redistribution permission not verified |
| [Wiener–Hammerstein (2009)](datasets/wiener-hammerstein/README.md) | Source link only | Redistribution permission not verified |
| [EMPS](datasets/emps/README.md) | Source link only | Redistribution permission not verified |
| [Coupled Electric Drives](datasets/coupled-electric-drives/README.md) | Not downloaded; source link only | Redistribution permission not verified |
| [F-16 GVT](datasets/f16-gvt/README.md) | Not downloaded; source link only | CC BY-SA 4.0 reported; verify source terms before mirroring |
| [MATLAB Two Tank](datasets/matlab-two-tank/README.md) | Source link only | Redistribution permission not verified |
| [MATLAB Motorized Camera](datasets/matlab-motorized-camera/README.md) | Source link only | Redistribution permission not verified |
| [Robot Arm](datasets/robot-arm/README.md) | Source link only | Provenance and redistribution permission not verified |

## Download

[Cascaded Tanks estimation CSV](datasets/cascaded-tanks/estimation.csv) · [validation CSV](datasets/cascaded-tanks/validation.csv)

Download the repository via Code → Download ZIP. See [dataset index](DATASET_INDEX.csv) and [licensing](LICENSING.md).

## Test protocol

Use original sampling, units and signal roles. Keep final validation untouched; compare free simulation on matching windows and initialization. Report fit, RMSE, residuals and stability. Good fit does not qualify a controller or its C code. The published research baselines are not results obtained by this repository. Cascaded Tanks and the complete BLDC actuator experiment packages contain mirrored measurement CSVs. Other entries link to original sources.

[Local lossless conversion guide](LOCAL_CONVERSION.md) · [Further dataset candidates](CANDIDATES.md)

- [BLDC steering actuator — frequency chirp](datasets/bldc-steering-frequency-chirp/README.md): complete 10-run experiment, [ZIP](datasets/bldc-steering-frequency-chirp/BLDC_Frequency_Chirp.zip), CC BY 4.0.

- [BLDC steering actuator — inertia and friction](datasets/bldc-steering-inertia-friction/README.md): complete 30-run experiment plus calibration, [ZIP](datasets/bldc-steering-inertia-friction/BLDC_Inertia_Friction.zip), CC BY 4.0.

- [BLDC steering actuator — transport delay](datasets/bldc-steering-time-delay/README.md): complete 30-run experiment, [ZIP](datasets/bldc-steering-time-delay/BLDC_Transport_Delay.zip), CC BY 4.0.

- [BLDC steering actuator — rate saturation](datasets/bldc-steering-rate-saturation/README.md): complete 40-run experiment, [ZIP](datasets/bldc-steering-rate-saturation/BLDC_Rate_Saturation.zip), CC BY 4.0.

- [BLDC steering actuator — torque and speed under load](datasets/bldc-steering-torque-speed-load/README.md): complete 25-run experiment, [ZIP](datasets/bldc-steering-torque-speed-load/BLDC_Torque_Speed_Load.zip), CC BY 4.0.

## Independent synthetic system-identification and control benchmarks

These are original mathematical processes, not measured research data. All ZIPs contain exact plant truth, independent simulation code, fixed data splits and integrity checks. No ProMaxControl results are claimed. Public test data are holdouts, not blind tests.

- [First-order thermal process (SISO)](datasets/sim-siso-first-order/README.md) — [ZIP](datasets/sim-siso-first-order/sim-siso-first-order.zip).
- [Thermal process with input transport delay (SISO)](datasets/sim-siso-deadtime/README.md) — [ZIP](datasets/sim-siso-deadtime/sim-siso-deadtime.zip).
- [Motor speed and position (SIMO)](datasets/sim-simo-motor/README.md) — [ZIP](datasets/sim-simo-motor/sim-simo-motor.zip).
- [Two-actuator thermal process (MISO)](datasets/sim-miso-thermal/README.md) — [ZIP](datasets/sim-miso-thermal/sim-miso-thermal.zip).
- [Cross-coupled two-zone process (MIMO)](datasets/sim-mimo-coupled/README.md) — [ZIP](datasets/sim-mimo-coupled/sim-mimo-coupled.zip).
- [Inverse-response process (SISO)](datasets/sim-siso-nonminimum-phase/README.md) — [ZIP](datasets/sim-siso-nonminimum-phase/sim-siso-nonminimum-phase.zip).
- [Flexible resonant mode (SISO)](datasets/sim-siso-resonance/README.md) — [ZIP](datasets/sim-siso-resonance/sim-siso-resonance.zip).
- [Nonlinear cubic restoring process (SISO nonlinear)](datasets/sim-siso-nonlinear-cubic/README.md) — [ZIP](datasets/sim-siso-nonlinear-cubic/sim-siso-nonlinear-cubic.zip).
- [Nonlinear coupled two-state process (MIMO nonlinear)](datasets/sim-mimo-nonlinear/README.md) — [ZIP](datasets/sim-mimo-nonlinear/sim-mimo-nonlinear.zip).
- [Open-loop unstable process under feedback (SISO closed-loop)](datasets/sim-siso-unstable-feedback/README.md) — [ZIP](datasets/sim-siso-unstable-feedback/sim-siso-unstable-feedback.zip).
- [Negative test: duplicate MIMO inputs (MIMO negative)](datasets/sim-mimo-collinear-negative/README.md) — [ZIP](datasets/sim-mimo-collinear-negative/sim-mimo-collinear-negative.zip).

[Coverage targets and remaining qualification](SYNTHETIC_COVERAGE.json)

[Complete measured Cascaded Tanks dataset ZIP](datasets/cascaded-tanks/Cascaded_Tanks.zip) — official estimation/test data, original MAT/CSV, CC BY-SA 4.0.
