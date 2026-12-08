"""Register ItemStack.list(Object...) (N2624, bundled).

ItemStack.list(Object...) (ItemStack.java:55-61) is
the fourth of the five bundled methods of N2624
(batch C8-28 SLOT-B3, Tier B, plan doc section 7.3
-- the ItemStack helpers bundle into 1 slice
number: same GD home, same frame; N2624 ports set
+ mult + with + list + copy(ItemStack[])):
    public static Seq<ItemStack> list(Object... items){
        Seq<ItemStack> stacks = new Seq<>(items.length / 2);
        for(int i = 0; i < items.length; i += 2){
            stacks.add(new ItemStack((Item)items[i], ((Number)items[i + 1]).intValue()));
        }
        return stacks;
    }
on `public class ItemStack implements
Comparable<ItemStack>` (ItemStack.java:7). The GD
frame does not distinguish Seq from a plain array,
so list has the same shape as with -- the varargs
arrive precomputed as a flat Array [name, amount,
...] and come out as an Array of fresh stack
Dictionaries (the N2457/N2498 Dictionary model) --
but it is registered separately because it is a
different Java method. One input symbol (pairs) +
one result symbol (stacks).

NOT a twin-register: the distinctive body literal
`stacks.add(new ItemStack((Item)items[i],
((Number)items[i + 1]).intValue());` paired with
the decl `public static Seq<ItemStack> list(Object...
items){` is 0-hit in ledger exact_exprs
(main-thread verified). The generic signature
line is not quoted by any other slice. One slice
source for the method itself: ItemStack.java.

Bundled-slice note: this script registers ONLY
the ItemStack list. The other four methods
(ItemStack.set, ItemStack.mult, ItemStack.with,
ItemStack.copy(ItemStack[])) have their own
register scripts and merge into the SAME N2624
ledger entry (combined java_method / godot_owner /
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
ITEM_STACK = 'core/src/mindustry/type/ItemStack.java'
PROOF = '/root/C08ItemStackListProof'
LIST_OWNER = 'SourceContentRegistryRuntimeState.source_item_stack_list_state'
TESTS = ['test_c08_item_stack_list_registration', 'test_all_c08_item_stack_list_input_evidence_is_exact', 'test_item_stack_list_state', 'test_reference_graph_and_actual_c08_item_stack_list']
# The 1 slice source the N2624 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/ItemStack.java',
]
FORMULA = '            stacks.add(new ItemStack((Item)items[i], ((Number)items[i + 1]).intValue()));'
EXACT_EXPRS = [
    '    public static Seq<ItemStack> list(Object... items){',
    FORMULA,
    'public class ItemStack implements Comparable<ItemStack>{',
]
JAVA_METHOD = 'ItemStack.list(Object...)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'ItemStack.list(Object...) Windows Godot proof -- debt in GOAL.md section 5: the N2624 proof runs headless on Linux here and waits for a Windows Godot run.',
    'ItemStack.list(Object...) is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `ItemStack.list(Object...)` is 0-hit, the decl+formula pair (`public static Seq<ItemStack> list(Object... items){` + `stacks.add(new ItemStack((Item)items[i], ((Number)items[i + 1]).intValue()));`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_item_stack_list_state` symbols before this slice. No GD function builds an ItemStack Seq from varargs yet.',
    'The other four ItemStack methods of the N2624 bundle (ItemStack.set(Item, int), ItemStack.mult(ItemStack[], float), ItemStack.with(Object...), ItemStack.copy(ItemStack[])) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the ItemStack list.',
    'The varargs arrive precomputed as a flat Array [name, amount, ...] -- the live Item objects and Number amounts are never carried into the frame (content is unique by name; amounts are real ints via int()). An odd-length input has no last amount and is out of frame (Java would throw IndexOutOfBounds). The ItemStack ctor null-guard (ItemStack.java:14, item null -> Items.copper) does NOT fire in the list frame: the input carries valid item names, so the guard is not modeled here. ItemStack.equals(Object) (ItemStack.java:77-79) is a DIFFERENT method -- NOT ported here.',
    'The list builds a NEW Array of fresh top-level Dictionaries from the flat pairs -- the pair order is preserved, and the input Array is never mutated (the shared Item reference of Java `new ItemStack((Item)items[i], ...)` is unobservable: content is unique by name). The GD frame does not distinguish Seq from a plain array, so list has the same shape as with -- but it is a separate GD function because it is a different Java method.',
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

    list_inputs = {
        'pairs': a('Array', '        Seq<ItemStack> stacks = new Seq<>(items.length / 2);', 'The flat (item, amount) pairs (ItemStack.java:56, `Seq<ItemStack> stacks = new Seq<>(items.length / 2);`): a flat Array [name, amount, ...] precomputed from the Object... varargs -- the live Item objects and Number amounts are never carried into the frame.'),
    }
    list_outputs = {
        'stacks': a('Array', '        return stacks;', 'The built stacks (ItemStack.java:55-61, `return stacks;`): a NEW Array of fresh Dictionaries {"item": <name>, "amount": <int>} in pair order -- the input Array is never mutated (the GD frame does not distinguish the Java Seq from a plain array).'),
    }
    return list_inputs, list_outputs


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
    list_inputs, list_outputs = definitions()

    entries = [
        ('N2624', LIST_OWNER, 'source_item_stack_list_state', ITEM_STACK, 'mindustry.type.ItemStack', JAVA_METHOD, list_inputs, list_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ItemStack.list(Object...) state from ItemStack.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ItemStack.list(Object...) state from ItemStack.java.'))
        all_names.extend(names)

    # The N2624 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2624', {})
    source_symbols.upsert_source_slice(GODOT, 'N2624', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), ITEM_STACK),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.ItemStack'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), LIST_OWNER),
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
