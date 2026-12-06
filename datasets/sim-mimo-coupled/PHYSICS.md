# Cross-coupled two-zone process

Two coupled normalized thermal zones and two independent manipulated variables. Nonzero off-diagonal terms create dynamic and static interaction; both outputs are measured.

This is an original illustrative mathematical benchmark, not a measured physical dataset and not an official MATLAB example. All states, inputs and outputs are normalized deviation quantities. The exact discrete matrices, nonlinear terms, sampling time and initial state are specified in truth.json. The disturbance is an additive change to the first state update, not a manipulated input. The output timing is measured before applying the current row's input to advance the plant. No hidden unit conversion or filtering is used.
