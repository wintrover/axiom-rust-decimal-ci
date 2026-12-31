# axiom-rust-decimal-ci

Consumer workflow for running the pinned official Axiom v0.10.1 release through
[`Archright/Axiom_for_Github_Actions`](https://github.com/Archright/Axiom_for_Github_Actions)
at full commit SHA `d7741e00a9a8580902c9cae12a2c2d01d6e6e1eeb2083ecf7534be32c3b94b3c`.

Subject: `paupino/rust-decimal@e50f9eada3f43994a829b44b6ab81aa2db5c2f57` (2.0.0-alpha.0).

The workflow declares 20 Rust-lane targets in
`.axiom-ci/rust-decimal/verification_scope.lock` with the sidecar
`.axiom-ci/rust-decimal/axiom.specs.json`, runs the Action in
`execution-bound` mode, and records the honest fail-closed outcomes.

Measured facts asserted by the workflow:

- `ax prove` exit code `1`; canonical verdict `FAIL` (0 verified / 20 unknown /
  0 error); no certificate is minted.
- The subject checkout had no `Cargo.lock` before the run, but
  `subject/Cargo.lock` exists after `ax prove` (zero-footprint violation).
- The scope-lock `signatureHash` for `rust_decimal::decimal::flags` is the hash
  of the same-named `Decimal::flags(&self)` method line, not the free function
  `flags(neg, scale)`, yet the binding is accepted.
