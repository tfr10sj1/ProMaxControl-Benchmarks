# Two-actuator thermal process — MISO

**Synthetic system identification and feedback-control benchmark.** Not measured hardware data. Two independent normalized heater commands act through distinct thermal paths to one sensor. Allocation of two manipulated inputs is underdetermined at steady state without a control effort penalty.

- 2 manipulated input(s), 1 output(s), 2 states, Ts = 0.2 s.
- 640 identification, 320 validation, 320 held-out test and 320 stress rows, each generated as a separate experiment.
- Exact simulator, truth parameters, reference diagnostics, test protocol and integrity manifest included.
- Controller performance requirements provided; no controller metrics invented.
- Four-lag input rank checked; full rank does not guarantee every possible model is identifiable.

[Download ZIP](sim-miso-thermal.zip)
