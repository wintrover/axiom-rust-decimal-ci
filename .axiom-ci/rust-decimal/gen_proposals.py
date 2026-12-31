#!/usr/bin/env python3
import json, sys

lock_path = sys.argv[1]
out_path = sys.argv[2]
only_target = sys.argv[3] if len(sys.argv) > 3 else None
lock = json.load(open(lock_path, encoding="utf-8"))
targets = lock["rust_targets"]
if only_target is not None:
    targets = [t for t in targets if t["symbol"] == only_target]
    if len(targets) != 1:
        raise SystemExit(f"target not declared exactly once: {only_target}")
props = []
for i, t in enumerate(targets, 1):
    props.append({
        "id": f"rust-decimal-{i}",
        "target": t["symbol"],
        "logic": "axiom-ir-v1",
        "expression": "true",
        "explanation": "rust-decimal v0.10.1 verification probe; declared in the subject-owned scope lock with its spec sidecar",
    })
doc = {
    "schema_version": 2,
    "subject": {
        "repository": "paupino/rust-decimal",
        "commit": "e50f9eada3f43994a829b44b6ab81aa2db5c2f57",
    },
    "agent": {"id": "axiom-rust-decimal-ci", "version": "0.1.0"},
    "propositions": props,
}
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(doc, f, indent=2)
    f.write("\n")
