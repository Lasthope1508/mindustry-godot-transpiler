# LVar canonical value Completion prerequisite — Windows

This additive prerequisite supplies source-qualified `obj()`/`num()` entrypoints
and a closed invocation boundary. It does not add a completed Java method:
N3014 remains the sole owner of both methods; the ledger and method totals are
unchanged. Existing typed entrypoints, constructor defaults, numeric accessors
and SetI contracts remain intact.

Base: `7e604732c355ea7964945f55d5832cfea19a9317` on
`codex/windows-java-completion-foundation`. This is local integration work;
the passing full gate for the earlier source does not accept these edits.
Newer main revisions must be reviewed/integrated at the next batch freeze.

## Implementation

- The guarded emitter adds direct same-receiver canonical getters and exact
  source-qualified metadata. Bodies read source fields; they do not wrap or
  redispatch through a legacy getter. Canonical `num()` retains lexical base
  `invalid()` and binary64 values.
- Positive bindings independently check source Object/double versus physical
  Variant Completion, source `long` versus signed64 storage, seven fields and
  the exact three source constructors with the retained defaulted physical ABI.
  Existing void/shoot transport remains unchanged.
- Production enrollment is generated only after source equality with guarded
  upstream emission, canonicalizing only CRLF to LF for cross-platform checkout.
  Loaded-source and disk-source digests use the same newline rule; other source
  changes remain rejected. Each source descriptor has a separate closed Script cohort.
  Unknown or legacy-only descendants cannot inherit admission. No receiver
  markers, `has_method`, or inherited method-list guesses grant eligibility.
- Every loaded Script in the exact ancestry must match both source-code and
  on-disk digests before getter effects. A native RED demonstrated the initial
  leaf-only check incorrectly admitted a changed parent; the full-chain check
  repairs this without changing the assertion.
- `JavaInfrastructureFailure` is a distinct compatibility carrier, with zero
  source credit. It is not a fourth Completion kind or Java Throwable. Exact
  refusal and source THROW instances propagate before later effects; malformed
  carriers and unsupported payloads refuse rather than return Java defaults.
- Separately pinned synthetic subclasses prove same-instance virtual calls,
  immediate lexical `super` through a grandchild, parent THROW identity, explicit
  no-override inheritance, per-method admission and refusal through two callers.
  These fixtures never enroll in the production cohort or count as source classes.

## Evidence so far

Windows Godot `4.6.2.stable.official.71f334935`, visible scene
`tools/runtime_proofs/LVarValueDispatchNativeProof.tscn`: **43/43 flags PASS**,
including a repeated evaluation initiated through runtime MCP. Debug output has
no script/runtime errors and three existing constructor parameter-shadow
warnings (`name`, `id`, `constant`). The owned project was stopped and TCP7777
released after collection.

Selected regressions: **70 tests / 169 subtests, 0F/0E/0skip**, plus **4 SetI
tests PASS**. Registry, ledger, contracts, schema, JSON modules and source-catalog
validators all return zero errors; the catalog validates eleven positive bindings.
The fixed wiring set passes **32/32 tests**. A subsequent focused **12-test**
rerun covers the newline repair, unchanged-content rejection, native CRLF
checkout and the base/inheritance graph. Final batch acceptance remains pending.

Original RED, intermediate fixture parse/type failures, the changed-parent RED
and subsequent reruns are retained in
`evidence/2026-12-10-lvar-canonical-value-completion/evidence.zip`; its manifest
records individual evidence hashes and tested source hashes. A temporary witness
self-reference produced an exit leak during fixture preparation; using WeakRef
preserves the same-instance assertion and removes that fixture cycle. The clean
parent-integrity RED then has only the intended failed condition. The three
historical whole-byte baseline hashes/assertions are
unchanged; their helper validates/removes only the additive value ABI before
performing the original comparison.

## Remaining scope

This is not completed ConditionOp, enum/lambda/Structs.eq lowering, a universal
Java Object domain, full Throwable behavior, Java catch/finally, generated
production callers, or arbitrary Java subclass support. The selected object
boundary currently supports null and Object references; host primitive/String
boxing and reference adapters remain unsupported explicitly. Legacy `numi()`
retains its existing normal-only physical ABI until its caller/override cohort
is migrated together.

The zero-credit registration records adapter API/state/temporaries and both
positive getter bindings without rewriting existing owners or adding an SSOT
shard. This local prerequisite still requires final batch mirror/full gate on
the exact integrated tree before publication. No new full-gate or merged-main
claim is made here.
