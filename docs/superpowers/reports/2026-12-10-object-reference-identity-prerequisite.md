# Default Object identity prerequisite for Windows logic

This prerequisite introduces a separate selected `java.lang.Object.equals`
identity operation for the accepted Windows logic dependency chain. It adds no
Mindustry method or slice credit. It preserves existing VM classes/helpers,
Arc Structs projections, exception skeletons and all existing LVar behavior.

Base: local `ebaa7b0243a62ec74a0b7ce8cad0d2e4ba15c8ed`. This work remains local
until the final integrated batch mirror/full gate passes.

## Source and behavior

Microsoft OpenJDK `17.0.19.10-hotspot`, `lib/src.zip`,
`java.base/java/lang/Object.java:162–164`:

```java
public boolean equals(Object obj) {
    return (this == obj);
}
```

Pinned full-file SHA256:
`4fb9d1f78f3d6dcdd8b206580d7bdeec30cb3560cc0c4c97690bbc09c99887f6`.
The registration command accepts an explicit source archive for independent
checksum/body verification. Changed source or pin is rejected; no dependency is
implicitly read from another agent's checkout.

`JavaObjectReference.gd` is a selected compatibility foundation, not a full
Object implementation. Its canonical equals entrypoint returns
`JavaCompletion.NORMAL_VALUE(boolean)` using same-reference identity. Separate
allocations remain unequal even when their fields have identical values. Null
is unequal to the non-null receiver. Wrong host arity, scalars and Dictionary
arguments return infrastructure refusal, not a Java default or Throwable.

Direct synthetic inheritance/override witnesses preserve the actual receiver,
Completion and Throwable identity. These witnesses do not establish admission
for a future production virtual equals caller; that closed cohort is a separate
required step. Source Objects are not manufactured from host numbers or Strings.

## Verification

Actual Windows Godot `4.6.2.stable.official.71f334935`: **14/14 native flags PASS**
through the visible `JavaObjectReferenceNativeProof.tscn`, including a fresh
evaluation initiated through runtime MCP. Debug output has **no errors or
warnings**. Only the owned project was stopped after proof collection.

Targeted **3 tests PASS**, including source-pin mutation checks, registration
and the native isolated reference graph. Affected Completion/null/LVar/reference
regressions pass **11 tests**; the fixed wiring set passes **32 tests** and all
six integration validators return zero errors. Original implementation,
registration and authority RED logs are retained in the sibling evidence ZIP
with per-file/source hashes. No full gate is claimed.

The registry entry explicitly records adapter API, metadata, argument temporaries,
source provenance, zero source-method credit and incomplete domains.

## Remaining requirements

Production virtual equals admission, String and boxed primitive references,
source-specific equals overrides, Structs.eq, full enum/lambda initialization,
ConditionOp.test and its real callers remain open. The adapter does not silently
substitute identity for an unsupported subclass override. Neither Java Object's
other methods nor general allocation/lifecycle are completed by this prerequisite.

Final batch publication requires refreshed-main ownership/integration review,
mirror and complete frozen full gate. The earlier gate for other source does
not accept these additions.
