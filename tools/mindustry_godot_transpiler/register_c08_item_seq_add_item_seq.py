"""ItemSeq.add(ItemSeq) register (N2676, bundled).

ItemSeq.add(ItemSeq) (ItemSeq.java:114-116) is one of the five
bundled add overloads of N2676 (batch C8-40, C8-32
SLOT-B7, Tier B, MIRROR): pure array ops over the
precomputed values array on `public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{` (ItemSeq.java:12).
Frame (draft C8-32 SLOT-B7): the values Array, the total and the source stacks list (the nonzero entries seq.each would visit); GD threads the state through the add(Item, int) callee per entry.

NOT a twin-register: java_method `ItemSeq.add(ItemSeq)` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (main-thread FREE-check plus
body-literal check at HEAD f773feb8; only generic
fragments are shared with other methods, and the
decl+body pair decides). One slice source for the method
itself: core/src/mindustry/type/ItemSeq.java.

Bundled-slice note: this script registers ONLY
ItemSeq.add(ItemSeq). The other four methods of N2676 (ItemSeq.add(ItemStack[]), ItemSeq.add(ItemStack), ItemSeq.add(Item), ItemSeq.add(Item, int))
have their own register scripts and merge into the SAME
N2676 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in Java order. MIRROR:
java_source is under /type/, so after all five register
scripts run, the merged contract keyed by the
"; "-joined godot_owner is created manually
(upsert_source_api_contract + shard rebuild, slices
shard before contracts shard) -- it does not
auto-generate from this script.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/type/ItemSeq.java'
PROOF = '/root/C08ItemSeqAddItemSeqProof'
OWNER = 'SourceContentRegistryRuntimeState.source_item_seq_add_item_seq_state'
TESTS = ['test_c08_item_seq_add_item_seq_registration', 'test_all_c08_item_seq_add_item_seq_input_evidence_is_exact', 'test_item_seq_add_item_seq_state', 'test_reference_graph_and_actual_c08_item_seq_add_item_seq']
SLICE_SOURCES = ['core/src/mindustry/type/ItemSeq.java']
EXACT_EXPRS = ['    public void add(ItemSeq seq){', '        seq.each(this::add);', 'public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{']
JAVA_METHOD = 'ItemSeq.add(ItemSeq)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ItemSeq.add(ItemSeq) Windows Godot proof -- debt in GOAL.md section 5: the N2676 proof runs headless on Linux here and waits for a Windows Godot run.', 'ItemSeq.add(ItemSeq) is CLEAN, verified at HEAD f773feb8: java_method `ItemSeq.add(ItemSeq)` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs (only generic fragments shared with other methods), and the registry has 0 `source_item_seq_add` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B7): the values Array, the total and the source stacks list (the nonzero entries seq.each would visit); GD threads the state through the add(Item, int) callee per entry. VOID in Java (mutates values/total in place); GD returns the new state in the Dictionary envelope and never mutates the input values Array.', "GD delegates each entry to this slice's source_item_seq_add_item_amount_state, mirroring seq.each(this::add) resolving to add(Item, int); zero entries never appear in the frame list (each skips them), and a zero entry passed anyway adds nothing.", 'ItemSeq.add(ItemModule) is NOT ported here: it iterates a live ItemModule.each callback (excluded spare in draft C8-32 SLOT-B7); only the five pure add overloads are in this slice.', 'The other four methods of the N2676 bundle (ItemSeq.add(ItemStack[]), ItemSeq.add(ItemStack), ItemSeq.add(Item), ItemSeq.add(Item, int)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ItemSeq.add(ItemSeq).', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all five register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'values': a('Array', '    protected final int[] values = new int[Vars.content.items().size];', 'The precomputed values array (ItemSeq.java:13, sized by Vars.content.items()): the per-item amounts indexed by item id, zero-filled. GD duplicates it before adding, so the input is never mutated.'),
        'total': a('int', '    public int total;', 'The precomputed total field (ItemSeq.java:14): the running sum of all values, carried through the frame and adjusted by the same amount as the slot.'),
        'seq_stacks': a('Array', '        seq.each(this::add);', 'The precomputed source stacks list (ItemSeq.java:115): seq.each visits only nonzero entries and calls add(item, amount) per entry, so the frame passes those entries as an Array of stack Dictionaries (item_id + amount). The live ItemSeq is never carried into the frame; the callback is internal iteration, not a user callback.'),
    }
    method_outputs = {
        'values': a('Array', '    protected final int[] values = new int[Vars.content.items().size];', 'The values array after ItemSeq.add(ItemSeq) (ItemSeq.java:114-116): a fresh Array with the added amounts applied; the input Array is left untouched.'),
        'total': a('int', '    public int total;', 'The total after ItemSeq.add(ItemSeq) (ItemSeq.java:114-116): adjusted by exactly the added amount(s), so it stays the sum of values when the frame total was.'),
    }
    return method_inputs, method_outputs

def verify():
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
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2676', OWNER, 'source_item_seq_add_item_seq', JAVA_FILE, 'mindustry.type.ItemSeq', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ItemSeq.add(ItemSeq) state from ItemSeq.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ItemSeq.add(ItemSeq) state from ItemSeq.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2676', {})
    source_symbols.upsert_source_slice(GODOT, 'N2676', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.ItemSeq'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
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
