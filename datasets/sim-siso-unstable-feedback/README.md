# Open-loop unstable process under feedback — SISO closed-loop

**Synthetic system identification and feedback-control benchmark.** Not measured hardware data. A two-state unstable discrete mode resembling a normalized balance system. Data are acquired with known stabilizing state feedback u=clip(excitation-2*x1-0.8*x2). The logged input is the actual applied u, not the independent excitation. A controller must stabilize the original open-loop plant; output-only designs require an observer or equivalent measured-output realization.

- 1 manipulated input(s), 1 output(s), 2 states, Ts = 0.1 s.
- 640 identification, 320 validation, 320 held-out test and 320 stress rows, each generated as a separate experiment.
- Exact simulator, truth parameters, reference diagnostics, test protocol and integrity manifest included.
- Controller performance requirements provided; no controller metrics invented.
- Four-lag input rank checked; full rank does not guarantee every possible model is identifiable.

[Download ZIP](sim-siso-unstable-feedback.zip)
