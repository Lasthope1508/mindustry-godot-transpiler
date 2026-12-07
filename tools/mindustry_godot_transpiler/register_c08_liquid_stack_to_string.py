"""Register LiquidStack.toString() (N2601, bundled).

LiquidStack.toString() (LiquidStack.java:74-78) is
one of the three bundled methods of N2601 (batch
C8-25 SLOT-A, plan doc §7.3 -- the whole stack
toString family bundles into 1 slice number: same
GD home, same frame; N2601 ports the toString of
all three stack classes):
    public String toString(){
        return "LiquidStack{" +
        "liquid=" + liquid +
        ", amount=" + amount +
        '}';
    }
on `public class LiquidStack implements
Comparable<LiquidStack>` (LiquidStack.java:7).
The liquid prints through Liquid.toString() =
localizedName (Liquid.java:184-186, ported in
N2584), so the frame carries the precomputed
localized name (String) plus the amount (float).
Two input symbols (liquid_name, amount) + one
result symbol (to_string).

NOT a twin-register: the distinctive body lines
(`return "LiquidStack{" +` and its continuation
lines) are 0-hit in ledger exact_exprs
(main-thread verified). The shared decl line
`public String toString(){` is quoted by 10+
slices but always with a different return --
decl-share only, the decl+return pair is empty
(the N2493/N2584 precedent). One slice source for
the method itself: LiquidStack.java.

Bundled-slice note: this script registers ONLY
the LiquidStack toString. The other two methods
(ItemStack.toString, PayloadStack.toString) have
their own register scripts and merge into the
SAME N2601 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N2585/N2599 precedent); the merge is
idempotent and order preserving, so the scripts
run in bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
LIQUID_STACK = 'core/src/mindustry/type/LiquidStack.java'
PROOF = '/root/C08LiquidStackToStringProof'
TO_STRING_OWNER = 'SourceContentRegistryRuntimeState.source_liquid_stack_to_string_state'
TESTS = ['test_c08_liquid_stack_to_string_registration', 'test_all_c08_liquid_stack_to_string_input_evidence_is_exact', 'test_liquid_stack_to_string_state', 'test_reference_graph_and_actual_c08_liquid_stack_to_string']
# The 1 slice source the N2601 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/LiquidStack.java',
]
FORMULA = '        return "LiquidStack{" +'
EXACT_EXPRS = [
    '    public String toString(){',
    FORMULA,
    '        "liquid=" + liquid +',
    '        ", amount=" + amount +',
    "        '}';",
    'public class LiquidStack implements Comparable<LiquidStack>{',
]
JAVA_METHOD = 'LiquidStack.toString()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'LiquidStack.toString() Windows Godot proof -- debt in GOAL.md section 5: the N2601 proof runs headless on Linux here and waits for a Windows Godot run.',
    'LiquidStack.toString() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `LiquidStack.toString()` is 0-hit (whitespace-normalized), the body lines are 0-hit in ledger exact_exprs, and the registry has 0 `liquid_stack_to_string` symbols before this slice. No GD function computes the LiquidStack toString yet. The shared decl `public String toString(){` is decl-share only (10+ slices quote it with other return lines).',
    'The other two stack toString methods of the N2601 bundle (ItemStack.toString(), PayloadStack.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the LiquidStack toString.',
    'The liquid prints through Liquid.toString() = localizedName (Liquid.java:184-186), already ported in N2584 -- this slice does NOT port Liquid.toString() again; the frame carries the precomputed localized name. LiquidStack.equals(Object) (LiquidStack.java:67-71, identity trap), LiquidStack.compareTo (C8-25 SLOT-C, a separate slice number) and LiquidStack.set/mult/with/list are NOT in this slice.',
    'FLOAT RENDERING TRAP: the amount is a float -- Java Float.toString and GD str(float) diverge at extreme magnitudes (scientific notation thresholds and format differ), so the proof pins only ordinary values (1.5, 2.0, 0.25, 0.5, 1234.5) where both renderings agree; extreme magnitudes are out of frame for this slice.',
]


def _merge_combined(existing, own):
    parts = [part for part in (existing or '').split('; ') if part]
    if own not in parts:
        parts.append(own)
    return '; '.join(parts)


def _merge_list(existing, own_items):
    merged = list(existing or [])
    for item in own_items:
        if item not in merged:
            merged.append(item)
    return merged


def definitions():
    def a(typ, expr, rule, source=LIQUID_STACK, **extra):
        return backed(typ, source, expr, rule, **extra)

    to_string_inputs = {
        'liquid_name': a('String', '    public Liquid liquid;', 'The precomputed print form of the stack liquid (LiquidStack.java:9, `public Liquid liquid;`): LiquidStack.toString() concatenates `liquid`, which prints through Liquid.toString() = localizedName (Liquid.java:184-186, ported in N2584) -- the frame carries that localized name as a real String, never the live Liquid object.'),
        'amount': a('float', '    public float amount;', 'The stack amount (LiquidStack.java:10, `public float amount;`): a real float, rendered by Java Float.toString / GD str(float) -- the two agree on ordinary magnitudes only (see the deferred float-rendering trap).'),
    }
    to_string_outputs = {
        'to_string': a('String', FORMULA, 'The rendered stack string (LiquidStack.java:74-78): the braced form "LiquidStack{liquid=<name>, amount=<amount>}", a real String (TYPE_STRING).'),
    }
    return to_string_inputs, to_string_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
    upstream = {}
    for source in SLICE_SOURCES:
        upstream[source] = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
    missing = []
    for expr in EXACT_EXPRS:
        if not any(expr in text for text in upstream.values()):
            missing.append(expr)
    inputs_outputs = definitions()
    total = len(EXACT_EXPRS)
    for keys in inputs_outputs:
        total += len(keys)
        for field, meta in keys.items():
            source = meta['java_source']
            text = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
            if meta['java_expr'] not in text:
                missing.append('%s: %s' % (field, meta['java_expr']))
    if missing:
        for expr in missing:
            print('MISSING: %s' % expr)
        print('%d/%d exprs present' % (total - len(missing), total))
        return 1
    print('%d/%d exprs present' % (total, total))
    return 0


def main():
    symbols = {}
    to_string_inputs, to_string_outputs = definitions()

    entries = [
        ('N2601', TO_STRING_OWNER, 'source_liquid_stack_to_string_state', LIQUID_STACK, 'mindustry.type.LiquidStack', JAVA_METHOD, to_string_inputs, to_string_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            # Zero params: skip the input schema entirely (the
            # N2486/N2422 precedent) -- an empty keys object fails
            # state-schema validation.
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed LiquidStack.toString() state from LiquidStack.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed LiquidStack.toString() state from LiquidStack.java.'))
        all_names.extend(names)

    # The N2601 ledger entry is shared by the three bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2601', {})
    source_symbols.upsert_source_slice(GODOT, 'N2601', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), LIQUID_STACK),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.LiquidStack'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), TO_STRING_OWNER),
        exact_exprs=_merge_list(existing.get('exact_exprs', []), EXACT_EXPRS),
        source_symbols=_merge_list(existing.get('source_symbols', []), all_names),
        tests=_merge_list(existing.get('tests', []), TESTS),
        runtime_proof=_merge_combined(existing.get('runtime_proof', ''), PROOF),
        deferred_exprs=_merge_list(existing.get('deferred_exprs', []), DEFERRED),
    ))

    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.write_source_symbol_audit_report(GODOT)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {definition[1] for definition in entries}
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if new_owners.intersection(selected):
                optional = module.setdefault('optional_mirror_fields', [])
                if 'return_type' not in optional:
                    optional.append('return_type')
    source_ssot.write_registered_json(GODOT, 'module_manifest', manifest)
    for canonical in ['slice_ledger', 'api_contracts', 'state_schema', 'registry', 'audit_report', 'module_manifest']:
        for name, module in modules.items():
            if module.get('canonical_module') == canonical:
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))


if __name__ == '__main__':
    if '--verify' in sys.argv:
        sys.exit(verify())
    main()
