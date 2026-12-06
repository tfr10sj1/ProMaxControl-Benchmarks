# Thermal process with input transport delay

First-order thermal response with three additional input-delay registers. x1[k+1]=0.88*x1[k]+0.15*u[k-3]. First nonzero output after four sample intervals for a step applied at k=0.

This is an original illustrative mathematical benchmark, not a measured physical dataset and not an official MATLAB example. All states, inputs and outputs are normalized deviation quantities. The exact discrete matrices, nonlinear terms, sampling time and initial state are specified in truth.json. The disturbance is an additive change to the first state update, not a manipulated input. The output timing is measured before applying the current row's input to advance the plant. No hidden unit conversion or filtering is used.
