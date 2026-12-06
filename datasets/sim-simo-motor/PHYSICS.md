# Motor speed and position

One signed normalized motor command drives speed and its integrated position. Two outputs share one actuator. Track speed or position individually; independent simultaneous arbitrary targets are not feasible.

This is an original illustrative mathematical benchmark, not a measured physical dataset and not an official MATLAB example. All states, inputs and outputs are normalized deviation quantities. The exact discrete matrices, nonlinear terms, sampling time and initial state are specified in truth.json. The disturbance is an additive change to the first state update, not a manipulated input. The output timing is measured before applying the current row's input to advance the plant. No hidden unit conversion or filtering is used.
