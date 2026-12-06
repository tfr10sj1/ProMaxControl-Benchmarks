# Nonlinear cubic restoring process

A normalized discrete nonlinear state equation x[k+1]=0.9*x[k]+0.15*u[k]-0.04*x[k]^3. Excitation spans positive and negative amplitudes. Discrete polynomial sparse identification, nonlinear ARX and lifted models can be compared.

This is an original illustrative mathematical benchmark, not a measured physical dataset and not an official MATLAB example. All states, inputs and outputs are normalized deviation quantities. The exact discrete matrices, nonlinear terms, sampling time and initial state are specified in truth.json. The disturbance is an additive change to the first state update, not a manipulated input. The output timing is measured before applying the current row's input to advance the plant. No hidden unit conversion or filtering is used.
