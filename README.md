# axiom-rust-decimal-ci

Consumer workflow for running the pinned official Axiom v0.10.1 release through
[`Archright/Axiom_for_Github_Actions`](https://github.com/Archright/Axiom_for_Github_Actions)
at full commit SHA `d7741e00a9a8580902c9cae12a2c2d01d6e6e1eeb2083ecf7534be32c3b94b3c`.

Subject: `paupino/rust-decimal@e50f9eada3f43994a829b44b6ab81aa2db5c2f57` (2.0.0-alpha.0).

The workflow is a 20-job matrix, one target per job (the `--proposals` intake
rejects a document naming more than one distinct target with `MULTIPLE_TARGETS`).
All 20 targets are declared in `.axiom-ci/rust-decimal/verification_scope.lock`
with the sidecar `.axiom-ci/rust-decimal/axiom.specs.json`; each job runs the
Action in `execution-bound` mode and asserts the honest fail-closed outcome.

Measured facts asserted by every job:

- `ax prove` exit code `1`; canonical `runOutcome.verdict = INCONCLUSIVE`,
  `gateVerdict = FAIL`; the selected unit is `unknown` with its expected named
  reason; no certificate is minted.
- The two `rust_decimal::ops::wide::*` targets are gated behind the non-default
  `maths` Cargo feature, so the default extraction does not contain them:
  `ax prove` exits `3 INVALID_INPUT` with the documented NotFound refusal.
- The subject checkout had no `Cargo.lock` before the run, but
  `subject/Cargo.lock` exists after `ax prove` (zero-footprint violation).
- The scope-lock `signatureHash` for `rust_decimal::decimal::flags` is the hash
  of the same-named `Decimal::flags(&self)` method line, not the free function
  `flags(neg, scale)`, yet the binding is accepted.

Local batch-mode evidence (official v0.10.1 binary, no `--proposals`): all 20
declared targets run in one extraction, `coverage: total=1086 addressable=20`,
`done: verified=0/20 failed=0 unknown=20 error=0`, exit `1`.
