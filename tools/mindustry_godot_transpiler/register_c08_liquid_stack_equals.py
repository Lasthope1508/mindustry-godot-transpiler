"""Register LiquidStack.equals(LiquidStack) (N2585, bundled).

LiquidStack.equals(LiquidStack) (LiquidStack.java:
33-35) is one of the four bundled methods of
N2585 (batch C8-21 SLOT-C, plan doc §7.3 -- the
whole stack family bundles into 1 slice number:
same GD home, same frame; N2585 ports copy + the
typed equals overload for both stack classes):
    public boolean equals(LiquidStack other){
        return other != null && other.liquid == liquid && other.amount == amount;
    }
on `public class LiquidStack implements
Comparable<LiquidStack>` (LiquidStack.java:6).
`other.liquid == liquid` is Java reference
identity; content is unique by name, so the data
frame compares the liquid names (the N2457
Dictionary model), and the amount by plain float
`==` (NOT Float.compare: NaN != NaN and -0.0 ==
0.0, and GD `==` on float has exactly those
semantics). Two input symbols (stack, other) +
one result symbol (equals).

NOT a twin-register: the distinctive body
literal `return other != null && other.liquid ==
liquid && other.amount == amount;` is 0-hit in
ledger exact_exprs (main-thread verified). The
generic signature line `public boolean
equals(LiquidStack other){` is not quoted by any
other slice. One slice source for the method
itself: LiquidStack.java.

Bundled-slice note: this script registers ONLY
the LiquidStack typed equals. The other three
methods (ItemStack.copy, ItemStack.equals,
LiquidStack.copy) have their own register
scripts and merge into the SAME N2585 ledger
entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in
Java order and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
LIQUID_STACK = 'core/src/mindustry/type/LiquidStack.java'
PROOF = '/root/C08LiquidStackEqualsProof'
EQUALS_OWNER = 'SourceContentRegistryRuntimeState.source_liquid_stack_equals_state'
TESTS = ['test_c08_liquid_stack_equals_registration', 'test_all_c08_liquid_stack_equals_input_evidence_is_exact', 'test_liquid_stack_equals_state', 'test_reference_graph_and_actual_c08_liquid_stack_equals']
# The 1 slice source the N2585 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/LiquidStack.java',
]
FORMULA = '        return other != null && other.liquid == liquid && other.amount == amount;'
EXACT_EXPRS = [
    '    public boolean equals(LiquidStack other){',
    FORMULA,
    'public class LiquidStack implements Comparable<LiquidStack>{',
]
JAVA_METHOD = 'LiquidStack.equals(LiquidStack)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'LiquidStack.equals(LiquidStack) Windows Godot proof -- debt in GOAL.md section 5: the N2585 proof runs headless on Linux here and waits for a Windows Godot run.',
    'LiquidStack.equals(LiquidStack) is CLEAN, verified by the main thread (2026-12-05), no twin-register needed: java_method `LiquidStack.equals(LiquidStack)` is 0-hit, the body literal `return other != null && other.liquid == liquid && other.amount == amount;` is 0-hit in ledger exact_exprs, and the registry has 0 `liquid_stack_equals` symbols before this slice. No GD function computes the LiquidStack typed equals yet.',
    'The other three stack methods of the N2585 bundle (ItemStack.copy(), ItemStack.equals(ItemStack), LiquidStack.copy()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the LiquidStack typed equals.',
    'LiquidStack.equals(Object) (LiquidStack.java:67-71, `if(this == o) return true; if(!(o instanceof LiquidStack stack)) return false; return amount == stack.amount && liquid == stack.liquid;`) is a DIFFERENT method -- NOT ported here and NOT bundled: only the typed overload equals(LiquidStack) is in N2585. The `this == o` identity shortcut of equals(Object) is not modeled anywhere in this slice: GDScript has no reference-identity operator for Dictionary, and the shortcut is unobservable for the typed overload (the field comparison returns true for a stack compared with itself).',
    '`other.liquid == liquid` (LiquidStack.java:34) is Java reference identity -- GD compares the liquid names as strings (data-driven model); the actual Liquid object identity is not ported, because content is unique by name. The amount uses Java plain float `==` (NOT Float.compare): NaN != NaN and -0.0 == 0.0, and GD `==` on float has exactly those semantics -- the N2457 _float_compare helper is deliberately NOT used here. Missing keys fall back to "" / 0.0 (the N2457/N2496 missing-key model, documented, out of frame -- the frame carries valid stacks).',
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

    equals_inputs = {
        'stack': a('Dictionary', 'public class LiquidStack implements Comparable<LiquidStack>{', 'The LiquidStack being compared (LiquidStack.java:6, `public class LiquidStack implements Comparable<LiquidStack>`): a Dictionary {"liquid": <name>, "amount": <float>} (the N2457 Dictionary model -- liquid is the content name, amount is a real float). Missing keys fall back to "" / 0.0 (the N2457/N2496 missing-key model); the frame carries a valid stack.'),
        'other': a('Variant', '    public boolean equals(LiquidStack other){', 'The stack to compare against (LiquidStack.java:33, `public boolean equals(LiquidStack other){`): a Dictionary for another stack, null, or any other type -- null and non-Dictionary values are never equal.'),
    }
    equals_outputs = {
        'equals': a('bool', FORMULA, 'Whether the two stacks are equal (LiquidStack.java:33-35): same liquid (by content name, the data-frame equivalent of Java reference identity) and same amount (plain float ==: NaN != NaN, -0.0 == 0.0).'),
    }
    return equals_inputs, equals_outputs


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
    equals_inputs, equals_outputs = definitions()

    entries = [
        ('N2585', EQUALS_OWNER, 'source_liquid_stack_equals_state', LIQUID_STACK, 'mindustry.type.LiquidStack', JAVA_METHOD, equals_inputs, equals_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed LiquidStack.equals(LiquidStack) state from LiquidStack.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed LiquidStack.equals(LiquidStack) state from LiquidStack.java.'))
        all_names.extend(names)

    # The N2585 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2585', {})
    source_symbols.upsert_source_slice(GODOT, 'N2585', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), LIQUID_STACK),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.LiquidStack'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), EQUALS_OWNER),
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
