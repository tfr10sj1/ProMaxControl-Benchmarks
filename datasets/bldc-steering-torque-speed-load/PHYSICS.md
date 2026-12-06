# Physical system

Direct-drive BLDC steering actuator, nominal 350 W, 24.3 V DC supply, ODrive-class field-oriented drive and optical quadrature encoder. The 8 kHz FOC rate is not the CSV logging rate. Velocity saturation under active resistive counter-torques. Compare per-load peak speed and current to measured data and the subsequent Phase 2 capacity-envelope fit. The latter is not a new independent model fit.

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
