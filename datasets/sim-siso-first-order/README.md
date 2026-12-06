# First-order thermal process — SISO

**Synthetic system identification and feedback-control benchmark.** Not measured hardware data. Normalized thermal capacity with heat loss and signed incremental heating/cooling command. A discrete first-order deviation model with a known steady-state gain of 1.2.

- 1 manipulated input(s), 1 output(s), 1 states, Ts = 0.1 s.
- 640 identification, 320 validation, 320 held-out test and 320 stress rows, each generated as a separate experiment.
- Exact simulator, truth parameters, reference diagnostics, test protocol and integrity manifest included.
- PI, LQR and constrained MPC reference trajectories and metrics computed on the known plant.
- Four-lag input rank checked; full rank does not guarantee every possible model is identifiable.

[Download ZIP](sim-siso-first-order.zip)
