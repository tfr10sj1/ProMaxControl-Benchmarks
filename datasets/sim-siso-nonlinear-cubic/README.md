# Nonlinear cubic restoring process — SISO nonlinear

**Synthetic system identification and feedback-control benchmark.** Not measured hardware data. A normalized discrete nonlinear state equation x[k+1]=0.9*x[k]+0.15*u[k]-0.04*x[k]^3. Excitation spans positive and negative amplitudes. Discrete polynomial sparse identification, nonlinear ARX and lifted models can be compared.

- 1 manipulated input(s), 1 output(s), 1 states, Ts = 0.1 s.
- 640 identification, 320 validation, 320 held-out test and 320 stress rows, each generated as a separate experiment.
- Exact simulator, truth parameters, reference diagnostics, test protocol and integrity manifest included.
- Controller performance requirements provided; no controller metrics invented.
- Four-lag input rank checked; full rank does not guarantee every possible model is identifiable.

[Download ZIP](sim-siso-nonlinear-cubic.zip)
