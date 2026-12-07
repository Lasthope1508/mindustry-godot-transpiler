# N3014: actual LVar receiver and object/number transitions

Status: original slice native/full gate PASS; final integrated batch also PASS. See [integrated batch acceptance](2026-12-07-windows-n3014-n3016-final-batch.md); the historical gate below retains its original snapshot.
Base: `e19f8e5346e6304916377f97e429de99c402e06d`.
Upstream: `2bdedfed25932ebf11330d3584092c50e2e26d96`,
`core/src/mindustry/logic/LVar.java`.

The generated LVar previously contained metadata and seventeen null stubs.
This slice installs its seven actual source fields, the three source
constructor overloads through required-name/default-delegation binding, and
nine actual receiver methods: obj, bool, num, numOrNan, setbool, setnum,
setobj, setconst and static invalid. There is no Dictionary receiver or
projection-only helper. Credit is nine source methods; fields and constructor
prerequisites receive no additional method credit.

The constructor requires nullable String name; optional id=-1 and
constant=false represent the exact Java delegation chain. Fresh object,
boolean, binary64 numeric and signed64 timestamp defaults are per instance.
Source int id remains in the signed32 domain. Java final-name metadata and
constructor-only Java writes are retained; arbitrary external GDScript writes
are not claimed to enforce Java final access.

Invalid setnum retains the old numval, clears objval and selects object mode.
Constant setters leave all fields unchanged. setconst bypasses the constant
guard without changing that flag. Readers use explicit reference nullness,
including nonnull false-like values. Numeric NaN is false for bool; numeric
infinities are true, while num/numOrNan normalize invalid numeric values to
zero. Object-null numOrNan returns NaN. setbool invokes setnum virtually once
on the same receiver; internal invalid calls bind to the base static method,
even when a derived script hides that static name.

## RED, integration repair and verification

- Static RED retained: the old generated class has none of the seven fields.
- Visible Windows Godot 4.6.2 GUI/MCP RED retained: old required-constructor
  capability absent, all original 47 behavior flags false, runtime errors0.
- Direct receiver GREEN47 preceded integration coverage. The existing generic
  registry loader still invoked `.new()` without arguments. The unchanged
  power-graph wiring test exposed its LVar construction error; this RED is
  retained separately rather than treating a true matches flag as a pass.
- A narrow inspection allocation adapter now supplies explicit null String
  name only for the exact LVar resource path, at both registry and generic
  method inspection allocation sites. Other class construction is unchanged.
  This is an inspection probe value, not a new Java default/noarg constructor
  or a live LAssembler allocation policy. PortGame is unchanged.
- Final visible Windows GUI/MCP proof:49/49, errors0, independent fresh and
  MCP-invoked results agree, own process stopped and port7777 free. Added
  assertions cover load-all/load-selected allocation and method inspection.
- Actual base/derived receivers cover virtual setnum dispatch and static
  hiding, live transitions, independent objects, unchanged receiver fields,
  opaque reference identity, constant bypass, exact binary64 threshold
  neighbors, signed zero, minimum subnormal, nonfinite values and int limits.
- Targeted642 PASS, failures/errors/skips0. Includes emitter regression,
  deterministic selective regeneration, full tokenized Java source drift
  rejection and preservation of all eight deferred wrappers and metadata
  against the previous exact LVar hash. The new test's output parser was
  corrected to the actual engine label `C_08L_VAR_GENERATED_RECEIVER_PROOF`;
  behavioral assertions were retained.
- Wiring32 tests/250subtests and all six canonical/catalog validators PASS.
  Registration is byte-idempotent; all previous canonical values and entry
  order remain unchanged. Additions: registry22, ledger1, contracts0, schemas1.

Full7,735 tests/177 resumable chunks PASS, failures/errors/skips0, baseline
exemptions[]. All4,767 frozen source files remained unchanged. Canonical
totals13003/2050/2107/3938. The complete ordered census, terminal chunk
records, native RED/GREEN/MCP transcripts and integration RED are retained
in the evidence archive.

## Limits

building, team, numf, numfWorld, numfOrNan, numi, set and toString remain open,
as do actual LAssembler/LExecutor variable lifecycle and broader gameplay.
Opaque Object transport preserves nullness and reference identity, without
claiming boxed object construction, Building/Team typing or Java formatting.
The inspection adapter does not close those live dependencies. Existing
BuildPlan and VM-owned pending findings remain separate work.

Actual matching Godot PASS on Linux OR Windows is sufficient. This Windows
proof creates no duplicate Linux testing obligation.

Evidence: [summary](evidence/2026-12-07-c08-lvar-generated-receiver/summary.json), [frozen context](evidence/2026-12-07-c08-lvar-generated-receiver/tested-source-blobs.json), [raw logs and tools](evidence/2026-12-07-c08-lvar-generated-receiver/engine-evidence.zip), [manifest](evidence/2026-12-07-c08-lvar-generated-receiver/manifest.sha256).

Frozen-context hashes describe raw tested Windows worktree bytes. The summary
also records staged Git hashes for the12 selected source/fixture files: seven
have only Git CRLF-to-LF normalization; all remaining selected bytes match.
This is an export-byte audit, not another test run or a claim about a later
integrated batch tree. That later tree is verified separately in the [integrated batch acceptance](2026-12-07-windows-n3014-n3016-final-batch.md).
