# Nonlinear coupled two-state process

Normalized coupled reactor-like deviations with nonlinear cross terms and cubic restoring terms. x1 increment includes -0.025*x1^3+0.04*x1*x2, x2 includes -0.03*x2^3-0.035*x1*x2. The simulator is an original illustrative discrete model, not an actual chemical plant or published CSTR parameter set.

This is an original illustrative mathematical benchmark, not a measured physical dataset and not an official MATLAB example. All states, inputs and outputs are normalized deviation quantities. The exact discrete matrices, nonlinear terms, sampling time and initial state are specified in truth.json. The disturbance is an additive change to the first state update, not a manipulated input. The output timing is measured before applying the current row's input to advance the plant. No hidden unit conversion or filtering is used.
