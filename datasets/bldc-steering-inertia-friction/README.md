# BLDC steering actuator — inertia and friction

Complete test1_inertia_friction experimental series: 30 original dynamic CSV files plus one static torque calibration CSV; 3621 data rows, 36177 numeric fields. This is the entire named experiment subset, not the complete research repository. All original measurement bytes are preserved, with separate runs. Mechanical identification with step command recordings and separate static torque calibration. Torque and velocity measurements are used for estimation of mechanical inertia and friction; see source processing script for the regression and its limits.

Recorded sampling is irregular; use time_s, not the 8 kHz inner current-loop rate. See PHYSICS.md, VALIDATION.md, reference_results.csv, LICENSE-DATA.md and INTEGRITY.json.

Juan Camilo Díaz-López, Jesús Alberto Lastra-Robles and Francisco Javier Burgos-Flórez, Universidad Nacional de Colombia, Experimental Characterization of Load-Dependent Steering Capability and Its Integration into Predictive Path Tracking Control, source revision 2804e024cc5384aeb49a2fada341d9b707eac009, https://github.com/JCamiloD06/load-dependent-steering-mpc/tree/2804e024cc5384aeb49a2fada341d9b707eac009. Experimental datasets and documentation licensed CC BY 4.0, source README section 7.
