# Negative test: duplicate MIMO inputs — MIMO negative

**Synthetic system identification and feedback-control benchmark.** Not measured hardware data. Same known coupled plant as the positive MIMO case but u2 is exactly u1. The individual actuator effects are not independently identifiable from these records. Correct behavior is to report insufficient joint excitation and refuse unjustified individual gains or controller qualification.

- 2 manipulated input(s), 2 output(s), 2 states, Ts = 0.1 s.
- 640 identification, 320 validation, 320 held-out test and 320 stress rows, each generated as a separate experiment.
- Exact simulator, truth parameters, reference diagnostics, test protocol and integrity manifest included.
- Controller performance requirements provided; no controller metrics invented.
- Negative test; expect refusal, not high FIT.

[Download ZIP](sim-mimo-collinear-negative.zip)
