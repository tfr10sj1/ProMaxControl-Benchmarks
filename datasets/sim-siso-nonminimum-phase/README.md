# Inverse-response process — SISO

**Synthetic system identification and feedback-control benchmark.** Not measured hardware data. Two parallel stable paths combine with opposite output signs. The immediate response has the opposite sign to the final response. The discrete transfer function has a zero outside the unit circle.

- 1 manipulated input(s), 1 output(s), 2 states, Ts = 0.1 s.
- 640 identification, 320 validation, 320 held-out test and 320 stress rows, each generated as a separate experiment.
- Exact simulator, truth parameters, reference diagnostics, test protocol and integrity manifest included.
- Controller performance requirements provided; no controller metrics invented.
- Four-lag input rank checked; full rank does not guarantee every possible model is identifiable.

[Download ZIP](sim-siso-nonminimum-phase.zip)
