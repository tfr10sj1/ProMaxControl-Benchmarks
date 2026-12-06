# Open-loop unstable process under feedback

A two-state unstable discrete mode resembling a normalized balance system. Data are acquired with known stabilizing state feedback u=clip(excitation-2*x1-0.8*x2). The logged input is the actual applied u, not the independent excitation. A controller must stabilize the original open-loop plant; output-only designs require an observer or equivalent measured-output realization.

This is an original illustrative mathematical benchmark, not a measured physical dataset and not an official MATLAB example. All states, inputs and outputs are normalized deviation quantities. The exact discrete matrices, nonlinear terms, sampling time and initial state are specified in truth.json. The disturbance is an additive change to the first state update, not a manipulated input. The output timing is measured before applying the current row's input to advance the plant. No hidden unit conversion or filtering is used.
