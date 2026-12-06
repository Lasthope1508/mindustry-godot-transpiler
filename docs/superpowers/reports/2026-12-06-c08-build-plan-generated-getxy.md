# N3013: actual generated BuildPlan.getX/getY

Status: frozen implementation, native proof and complete gate PASS.
Base: `cf9515d6c408eab916dd99db54fb12575255f1ab`.
Upstream: `2bdedfed25932ebf11330d3584092c50e2e26d96`, BuildPlan.java179-186.

The generated getters previously returned null. They now return exactly one
virtual call to drawx/drawy on the current receiver, with the source float ABI
and zero source arguments. Arithmetic remains owned by N3012; no formula,
rounding, new object, snapshot helper or production field is introduced.
The complete pinned BuildPlan source guard protects signatures and bodies.

## Validation

- Static RED retained: exact getter call/float-ABI assertion fails on old null wrappers.
- Visible Windows Godot4.6.2 GUI/MCP RED retained: getters fail without script/runtime errors.
- Visible Windows Godot4.6.2 GUI/MCP GREEN:66/66 exact flags, errors0,
  own process stopped and port7777 free. MCP re-invokes the actual proof.
- Two separate derived fixtures override only drawx or only drawy. Inherited
  getters observe the current instance/sentinel, invoke exactly once, preserve
  the opposite inherited axis and distinguish independent receivers.
- Base getters preserve N3012 exact int32/float32 edge values, null/non-null
  Block references, live mutations and all12 receiver-field snapshots.
- Targeted42 PASS, failures/errors/skips0. Includes unchanged N3009 copy,
  N3012 position, BuildPlan helper and neighboring generated receiver tests.
- N3012 preservation fixture only reconstructs the two later getters as their
  old null stubs before its unchanged historical hash assertion. N3013
  independently normalizes only these getters against the exact N3012 hash.

Wiring32/250subtests and all six canonical/catalog validators PASS; registration
is byte-idempotent and preserves all prior canonical entries and order.
Additions: registry2, ledger1, contracts0, schemas0.

Full7,699 tests/177 resumable chunks PASS, failures/errors/skips0, baseline
exemptions[]. All4,733 frozen sources remained unchanged. Exact native RED
and GREEN, targeted/wiring/validators, driver manifests and terminal chunk
logs are retained in the evidence archive. Canonical totals12969/2047/2098/3925.

## Credit and limits

Two new BuildPlan getter methods only. N3012 drawx/drawy/Block.offset and
N3009 copy/defaults receive no duplicate credit. Previous canonical entries
and ordering remain unchanged. samePos/set generated binding,
parameterized constructors, interfaces and live callers remain open.
Linux OR Windows actual matching PASS is sufficient; no second-OS debt.
The inherited VM finding N2593-getSectorSize-float32-before-int remains pending;
this slice neither repairs it nor claims broad numeric parity.

Evidence: [summary](evidence/2026-12-06-c08-build-plan-generated-getxy/summary.json), [frozen context](evidence/2026-12-06-c08-build-plan-generated-getxy/tested-source-blobs.json), [raw logs and execution tools](evidence/2026-12-06-c08-build-plan-generated-getxy/engine-evidence.zip), [manifest](evidence/2026-12-06-c08-build-plan-generated-getxy/manifest.sha256).
