# Motor speed and position — SIMO

**Synthetic system identification and feedback-control benchmark.** Not measured hardware data. One signed normalized motor command drives speed and its integrated position. Two outputs share one actuator. Track speed or position individually; independent simultaneous arbitrary targets are not feasible.

- 1 manipulated input(s), 2 output(s), 2 states, Ts = 0.1 s.
- 640 identification, 320 validation, 320 held-out test and 320 stress rows, each generated as a separate experiment.
- Exact simulator, truth parameters, reference diagnostics, test protocol and integrity manifest included.
- Controller performance requirements provided; no controller metrics invented.
- Four-lag input rank checked; full rank does not guarantee every possible model is identifiable.

[Download ZIP](sim-simo-motor.zip)
