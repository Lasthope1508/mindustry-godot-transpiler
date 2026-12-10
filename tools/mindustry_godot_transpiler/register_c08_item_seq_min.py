"""ItemSeq.min(int) register (N2677, bundled).

ItemSeq.min(int) (ItemSeq.java:73-77) is one of the six
bundled remove/misc methods of N2677 (batch C8-40, C8-32
SLOT-B8, Tier B, MIRROR): pure array ops over the
precomputed values array on `public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{` (ItemSeq.java:12).
Frame (draft C8-32 SLOT-B8): the values Array, the total, the item ids list (Vars.content.items() precomputed) and the cap number; GD threads each listed slot through the set callee with mini(current, number).

NOT a twin-register: java_method `ItemSeq.min(int)` is 0-hit in
the ledger and the distinctive decl/body lines are 0-hit
in ledger exact_exprs (main-thread FREE-check plus
body-literal check at HEAD 2b1bdef4; only generic
fragments are shared with other methods, and the
decl+body pair decides). One slice source for the method
itself: core/src/mindustry/type/ItemSeq.java.

Bundled-slice note: this script registers ONLY
ItemSeq.min(int). The other five methods of N2677 (ItemSeq.checkNegative(), ItemSeq.set(Item, int), ItemSeq.remove(ItemStack), ItemSeq.remove(Item), ItemSeq.remove(Item, int))
have their own register scripts and merge into the SAME
N2677 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in Java order. MIRROR:
java_source is under /type/, so after all six register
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
PROOF = '/root/C08ItemSeqMinProof'
OWNER = 'SourceContentRegistryRuntimeState.source_item_seq_min_state'
TESTS = ['test_c08_item_seq_min_registration', 'test_all_c08_item_seq_min_input_evidence_is_exact', 'test_item_seq_min_state', 'test_reference_graph_and_actual_c08_item_seq_min']
SLICE_SOURCES = ['core/src/mindustry/type/ItemSeq.java']
EXACT_EXPRS = ['    public void min(int number){', '        for(Item item : Vars.content.items()){', '            set(item, Math.min(get(item), number));', 'public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{']
JAVA_METHOD = 'ItemSeq.min(int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['ItemSeq.min(int) Windows Godot proof -- debt in GOAL.md section 5: the N2677 proof runs headless on Linux here and waits for a Windows Godot run.', 'ItemSeq.min(int) is CLEAN, verified at HEAD 2b1bdef4: java_method `ItemSeq.min(int)` is 0-hit in the ledger, the distinctive decl/body lines are 0-hit in ledger exact_exprs (only generic fragments shared with other methods), and the registry has 0 `source_item_seq_min` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B8): the values Array, the total, the item ids list (Vars.content.items() precomputed) and the cap number; GD threads each listed slot through the set callee with mini(current, number). VOID in Java (mutates values/total in place); GD returns the new state in the Dictionary envelope and never mutates the input values Array.', "GD delegates to this slice's source_item_seq_set_state per listed item id, mirroring the Java set(item, Math.min(get(item), number)) loop; get(item) reads the current threaded slot. TRAP: a negative number sets slots negative via Math.min -- nothing clamps at zero.", 'ItemSeq.clear() is a spare (trivial void reset), each/iterator are callback/awkward, read/write are JsonIO and toString is F2 frame-blocked (draft C8-32 SLOT-B8); only the six remove/misc methods are in this slice.', 'The other five methods of the N2677 bundle (ItemSeq.checkNegative(), ItemSeq.set(Item, int), ItemSeq.remove(ItemStack), ItemSeq.remove(Item), ItemSeq.remove(Item, int)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY ItemSeq.min(int).', 'min sits between toArray (58) and has (79) in Java order; the GD function sits between source_item_seq_to_array_state and source_item_seq_has_state.', 'MIRROR bundle (java_source under /type/): the merged contract keyed by the "; "-joined godot_owner is created manually after all six register scripts run (upsert_source_api_contract + shard rebuild, slices shard before contracts shard); the individual contracts stay canonical-only.']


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
        'item_id': a('int', '        values[item.id] += amount;', 'The precomputed item.id (ItemSeq.java:127): the values slot the amount is added to. The live Item is never carried into the frame.'),
        'amount': a('int', '        values[item.id] += amount;', 'The amount argument (ItemSeq.java:126): added to both values[item.id] and total, negative amounts subtract (the remove overloads delegate here with negated amounts).'),
    }
    method_outputs = {
        'values': a('Array', '    protected final int[] values = new int[Vars.content.items().size];', 'The values array after ItemSeq.min(int) (ItemSeq.java:126-129): a fresh Array with the added amounts applied; the input Array is left untouched.'),
        'total': a('int', '    public int total;', 'The total after ItemSeq.min(int) (ItemSeq.java:126-129): adjusted by exactly the added amount(s), so it stays the sum of values when the frame total was.'),
    }
    return method_inputs, method_outputs


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'values': a('Array', '    protected final int[] values = new int[Vars.content.items().size];', 'The precomputed values array (ItemSeq.java:13, sized by Vars.content.items()): the per-item amounts indexed by item id, zero-filled. GD duplicates it before capping, so the input is never mutated.'),
        'total': a('int', '    public int total;', 'The precomputed total field (ItemSeq.java:14): carried through the frame and adjusted by every set delta, so it stays the sum of values when the frame total was.'),
        'item_ids': a('Array', '        for(Item item : Vars.content.items()){', 'The precomputed Vars.content.items() iteration (ItemSeq.java:74) as an Array of item ids, in content order: every listed slot is capped at number; unlisted slots are untouched. The live content registry is never carried into the frame.'),
        'number': a('int', '    public void min(int number){', 'The number argument (ItemSeq.java:73): the cap each listed slot is set to via Math.min(get(item), number) -- a negative number sets slots negative, nothing clamps at zero.'),
    }
    method_outputs = {
        'values': a('Array', '    protected final int[] values = new int[Vars.content.items().size];', 'The values array after ItemSeq.min(int) (ItemSeq.java:73-77): a fresh Array with the operation applied; the input Array is left untouched.'),
        'total': a('int', '    public int total;', 'The total after ItemSeq.min(int) (ItemSeq.java:73-77).'),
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
        ('N2677', OWNER, 'source_item_seq_min', JAVA_FILE, 'mindustry.type.ItemSeq', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ItemSeq.min(int) state from ItemSeq.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ItemSeq.min(int) state from ItemSeq.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2677', {})
    source_symbols.upsert_source_slice(GODOT, 'N2677', dict(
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
