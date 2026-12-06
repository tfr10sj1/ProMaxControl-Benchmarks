# Thermal process with input transport delay — SISO

**Synthetic system identification and feedback-control benchmark.** Not measured hardware data. First-order thermal response with three additional input-delay registers. x1[k+1]=0.88*x1[k]+0.15*u[k-3]. First nonzero output after four sample intervals for a step applied at k=0.

- 1 manipulated input(s), 1 output(s), 4 states, Ts = 0.2 s.
- 640 identification, 320 validation, 320 held-out test and 320 stress rows, each generated as a separate experiment.
- Exact simulator, truth parameters, reference diagnostics, test protocol and integrity manifest included.
- Controller performance requirements provided; no controller metrics invented.
- Four-lag input rank checked; full rank does not guarantee every possible model is identifiable.

[Download ZIP](sim-siso-deadtime.zip)
