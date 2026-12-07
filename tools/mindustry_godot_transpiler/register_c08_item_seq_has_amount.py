"""Register ItemSeq.has(Item, int) (N2609, bundled).

ItemSeq.has(Item, int) (ItemSeq.java:92-94) is the eighth
of the nine bundled methods of N2609 (batch C8-26 SLOT-A4, Tier A,
plan doc section 7.3 -- the whole PayloadSeq/ItemSeq reads bundle
bundles into 1 slice number: same GD home, same frame; N2609 ports
isEmpty + any + get + contains(UnlockableContent, int) +
contains(UnlockableContent) + contains(PayloadStack) + has(Item) +
has(Item, int) + get(Item)):
    public boolean has(Item item, int amount){
        return values[item.id] >= amount;
    }
on `public class ItemSeq` (ItemSeq.java:13). A pure Array
read with a threshold: the stored amount for the item id,
compared with >=. Three input symbols (values, the field
ItemSeq.java:14, + item_id + amount) + one result symbol (has).

NOT a twin-register: the distinctive body literal
`return values[item.id] >= amount;` paired with the decl
`public boolean has(Item item, int amount){` is 0-hit in ledger
exact_exprs (main-thread verified).

Bundled-slice note: this script registers ONLY
the the ItemSeq has(Item, int). The other eight methods
have their own register scripts and merge into the
SAME N2609 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in Java
order and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
ITEMSEQ = 'core/src/mindustry/type/ItemSeq.java'
PROOF = '/root/C08ItemSeqHasAmountProof'
SOURCE_ITEM_SEQ_HAS_AMOUNT_STATE_OWNER = 'SourceContentRegistryRuntimeState.source_item_seq_has_amount_state'
TESTS = ['test_c08_item_seq_has_amount_registration', 'test_all_c08_item_seq_has_amount_input_evidence_is_exact', 'test_item_seq_has_amount_state', 'test_reference_graph_and_actual_c08_item_seq_has_amount']
# The slice sources the N2609 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/ItemSeq.java',
]
FORMULA = '        return values[item.id] >= amount;'
EXACT_EXPRS = [
    '    public boolean has(Item item, int amount){',
    '        return values[item.id] >= amount;',
    'public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{',
]
JAVA_METHOD = 'ItemSeq.has(Item, int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'ItemSeq.has(Item, int) Windows Godot proof -- debt in GOAL.md section 5: the N2609 proof runs headless on Linux here and waits for a Windows Godot run.',
    'ItemSeq.has(Item, int) is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `ItemSeq.has(Item, int)` is 0-hit (whitespace-normalized), the decl+return pair (`public boolean has(Item item, int amount){` + `return values[item.id] >= amount;`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_item_seq_has_amount_state` symbols before this slice. No GD function checks an ItemSeq amount threshold yet.',
    'The other eight PayloadSeq/ItemSeq methods of the N2609 bundle (PayloadSeq.isEmpty(), PayloadSeq.any(), PayloadSeq.get(UnlockableContent), PayloadSeq.contains(UnlockableContent, int), PayloadSeq.contains(UnlockableContent), PayloadSeq.contains(PayloadStack), ItemSeq.has(Item), ItemSeq.get(Item)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the ItemSeq has(Item, int).',
    'The frame carries the per-item amounts as an Array indexed by item id (field `values`, ItemSeq.java:14) plus the precomputed item id and the threshold -- the live ItemSeq and the live Item are never carried into the frame. The proof pins the held-enough branch (true), the held-short branch (false) and the exact-amount boundary (true).',
    'ItemSeq.has(ItemSeq) is NOT ported here (a different overload, multi-line body, draft section 4) and this slice holds no claim on it; the ItemSeq total field goes with B2.',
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
    def a(typ, expr, rule, source=ITEMSEQ, **extra):
        return backed(typ, source, expr, rule, **extra)

    item_seq_has_amount_inputs = {
        'values': a('Array', '    protected final int[] values = new int[Vars.content.items().size];', 'The per-item amounts by item id (ItemSeq.java:14, `protected final int[] values = new int[Vars.content.items().size];`): an Array indexed by item id, the frame model of the int[] -- the live ItemSeq is never carried into the frame.'),
        'item_id': a('int', '    public boolean has(Item item, int amount){', 'The item id to check (ItemSeq.java:92, the parameter `item` of has(Item, int), read as item.id): the index into the values array -- the frame takes the precomputed id, never the live Item.'),
        'amount': a('int', '    public boolean has(Item item, int amount){', 'The amount that must be held (ItemSeq.java:92, the parameter `amount` of has(Item, int)): the threshold the stored amount is compared against -- no clamping, the comparison is a plain >=.'),
    }
    item_seq_has_amount_outputs = {
        'has': a('bool', '        return values[item.id] >= amount;', 'Whether at least the requested amount is held (ItemSeq.java:92-94, `return values[item.id] >= amount;`): the stored amount for the item id compared with >= against the threshold -- a real bool (TYPE_BOOL).'),
    }
    return item_seq_has_amount_inputs, item_seq_has_amount_outputs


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
    item_seq_has_amount_inputs, item_seq_has_amount_outputs = definitions()

    entries = [
        ('N2609', SOURCE_ITEM_SEQ_HAS_AMOUNT_STATE_OWNER, 'source_item_seq_has_amount_state', ITEMSEQ, 'mindustry.type.ItemSeq', JAVA_METHOD, item_seq_has_amount_inputs, item_seq_has_amount_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ItemSeq.has(Item, int) state from ItemSeq.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ItemSeq.has(Item, int) state from ItemSeq.java.'))
        all_names.extend(names)

    # The N2609 ledger entry is shared by the nine bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2609', {})
    source_symbols.upsert_source_slice(GODOT, 'N2609', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), ITEMSEQ),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.ItemSeq'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SOURCE_ITEM_SEQ_HAS_AMOUNT_STATE_OWNER),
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
