# Negative test: duplicate MIMO inputs

Same known coupled plant as the positive MIMO case but u2 is exactly u1. The individual actuator effects are not independently identifiable from these records. Correct behavior is to report insufficient joint excitation and refuse unjustified individual gains or controller qualification.

This is an original illustrative mathematical benchmark, not a measured physical dataset and not an official MATLAB example. All states, inputs and outputs are normalized deviation quantities. The exact discrete matrices, nonlinear terms, sampling time and initial state are specified in truth.json. The disturbance is an additive change to the first state update, not a manipulated input. The output timing is measured before applying the current row's input to advance the plant. No hidden unit conversion or filtering is used.
