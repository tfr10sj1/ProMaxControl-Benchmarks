# Physical system

Direct-drive BLDC steering actuator, nominal 350 W, 24.3 V DC supply, ODrive-class field-oriented drive and optical quadrature encoder. The 8 kHz FOC rate is not the CSV logging rate. Mechanical identification with step command recordings and separate static torque calibration. Torque and velocity measurements are used for estimation of mechanical inertia and friction; see source processing script for the regression and its limits.

| Column | Meaning / unit |
|---|---|
| time_s | original elapsed time in s |
| pos_cmd_deg | position command, degrees; candidate closed-loop input |
| vel_cmd_deg_s | commanded speed, deg/s |
| torque_cmd_Nm | commanded torque, N m |
| pos_meas_deg | measured position, degrees; candidate output |
| vel_meas_deg_s | measured speed, deg/s |
| torque_meas_Nm | reported torque, N m |
| iq_meas_A | quadrature current, A |
| vbus_V | DC voltage, V |
| rep_id | repetition identifier |
| condition | text condition |

Do not treat command channels as independent excitations unless verified. No sensor transformations have been applied. Per-run sampling interval statistics are in INTEGRITY.json.

Static calibration CSV has original comment lines and seven columns: final_ff (command), tau_dem_Nm, iq_meas_A, tau_meas_Nm, error_tau_Nm, pos_meas_deg, vbus_V. It has no time base; do not treat it as a dynamic run. Keep comments intact; skip them only at import. Torque column names alone do not prove direct torque sensor measurement.
