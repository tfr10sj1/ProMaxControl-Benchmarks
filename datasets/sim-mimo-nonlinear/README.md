# Nonlinear coupled two-state process — MIMO nonlinear

**Synthetic system identification and feedback-control benchmark.** Not measured hardware data. Normalized coupled reactor-like deviations with nonlinear cross terms and cubic restoring terms. x1 increment includes -0.025*x1^3+0.04*x1*x2, x2 includes -0.03*x2^3-0.035*x1*x2. The simulator is an original illustrative discrete model, not an actual chemical plant or published CSTR parameter set.

- 2 manipulated input(s), 2 output(s), 2 states, Ts = 0.1 s.
- 640 identification, 320 validation, 320 held-out test and 320 stress rows, each generated as a separate experiment.
- Exact simulator, truth parameters, reference diagnostics, test protocol and integrity manifest included.
- Controller performance requirements provided; no controller metrics invented.
- Four-lag input rank checked; full rank does not guarantee every possible model is identifiable.

[Download ZIP](sim-mimo-nonlinear.zip)
