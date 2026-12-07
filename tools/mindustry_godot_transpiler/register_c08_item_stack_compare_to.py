"""Register ItemStack.compareTo(ItemStack) (N2603, bundled).

ItemStack.compareTo(ItemStack) (ItemStack.java:
72-74) is the second of the four bundled methods
of N2603 (batch C8-25 SLOT-C, plan doc §7.3 -- the
whole compareTo family bundles into 1 slice
number: Content.compareTo is the callee and the
three stack compareTo methods delegate into it):
    public int compareTo(ItemStack itemStack){
        return item.compareTo(itemStack.item);
    }
on `public class ItemStack implements
Comparable<ItemStack>` (ItemStack.java:7). Item
does NOT override compareTo, so the call lands on
Content.compareTo (Content.java:69-71); the frame
carries the precomputed content ids of the two
stack items (item field, ItemStack.java:10). Two
input symbols (item_id, other_item_id) + one
result symbol (compare_to).

NOT a twin-register: the distinctive body
literal `return item.compareTo(itemStack.item);`
is 0-hit in ledger exact_exprs (main-thread
verified); the registry prefix
`source_item_stack_compare_to_state` is 0-hit
before this slice. One slice source for the
method itself: ItemStack.java.

Bundled-slice note: this script registers ONLY
the ItemStack compareTo. The other three methods
(Content.compareTo, LiquidStack.compareTo,
PayloadStack.compareTo) have their own register
scripts and merge into the SAME N2603 ledger
entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585/N2601 precedent); the merge is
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
ITEM_STACK = 'core/src/mindustry/type/ItemStack.java'
PROOF = '/root/C08ItemStackCompareToProof'
COMPARE_TO_OWNER = 'SourceContentRegistryRuntimeState.source_item_stack_compare_to_state'
TESTS = ['test_c08_item_stack_compare_to_registration', 'test_all_c08_item_stack_compare_to_input_evidence_is_exact', 'test_item_stack_compare_to_state', 'test_reference_graph_and_actual_c08_item_stack_compare_to']
# The 1 slice source the N2603 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/ItemStack.java',
]
FORMULA = '        return item.compareTo(itemStack.item);'
EXACT_EXPRS = [
    '    public int compareTo(ItemStack itemStack){',
    FORMULA,
    'public class ItemStack implements Comparable<ItemStack>{',
]
JAVA_METHOD = 'ItemStack.compareTo(ItemStack)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'ItemStack.compareTo(ItemStack) Windows Godot proof -- debt in GOAL.md section 5: the N2603 proof runs headless on Linux here and waits for a Windows Godot run.',
    'ItemStack.compareTo(ItemStack) is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `ItemStack.compareTo(ItemStack)` is 0-hit (whitespace-normalized), the body literal `return item.compareTo(itemStack.item);` is 0-hit in ledger exact_exprs, and the registry has 0 `source_item_stack_compare_to_state` symbols before this slice. No GD function computes the ItemStack compareTo yet.',
    'The other three compareTo methods of the N2603 bundle (Content.compareTo(Content), LiquidStack.compareTo(LiquidStack), PayloadStack.compareTo(PayloadStack)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the ItemStack compareTo.',
    'Item does NOT override compareTo (upstream grep 0-hit), so ItemStack.compareTo delegates to Content.compareTo (Content.java:69-71), ported in this same slice as the GD callee -- the GD function calls the GD callee and never duplicates the comparison logic. ItemStack.equals(Object) (ItemStack.java:77-79, identity trap) and ItemStack.set/mult/with/list are NOT in this slice.',
    'The comparison reads only the item content ids (Content.id, a Java short promoted to int); the stack amount plays no role, and the result is exactly -1, 0 or 1 as a real int. This is an INT compare -- the float helper `_float_compare` of N2457 is NOT used here.',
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
    def a(typ, expr, rule, source=ITEM_STACK, **extra):
        return backed(typ, source, expr, rule, **extra)

    compare_to_inputs = {
        'item_id': a('int', '    public Item item;', 'The precomputed content id of this stack item (ItemStack.java:10, `public Item item;`): ItemStack.compareTo calls item.compareTo(...), which is Content.compareTo on the item id (Content.java:14) -- the frame carries that id as a real int, never the live Item object.'),
        'other_item_id': a('int', '    public Item item;', 'The precomputed content id of the other stack item (the same field, ItemStack.java:10, `public Item item;`, read on the argument `itemStack`): the frame carries its Content id as a real int, never the live Item object.'),
    }
    compare_to_outputs = {
        'compare_to': a('int', FORMULA, 'The comparison result (ItemStack.java:72-74, `return item.compareTo(itemStack.item);`): the Content.compareTo result for the two item ids -- exactly -1, 0 or 1, a real int (TYPE_INT).'),
    }
    return compare_to_inputs, compare_to_outputs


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
    compare_to_inputs, compare_to_outputs = definitions()

    entries = [
        ('N2603', COMPARE_TO_OWNER, 'source_item_stack_compare_to_state', ITEM_STACK, 'mindustry.type.ItemStack', JAVA_METHOD, compare_to_inputs, compare_to_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ItemStack.compareTo(ItemStack) state from ItemStack.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ItemStack.compareTo(ItemStack) state from ItemStack.java.'))
        all_names.extend(names)

    # The N2603 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2603', {})
    source_symbols.upsert_source_slice(GODOT, 'N2603', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), ITEM_STACK),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.ItemStack'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), COMPARE_TO_OWNER),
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
