"""Register ItemSeq.copy() (N2623, bundled).

ItemSeq.copy() (ItemSeq.java:30-35) is the first of
the four bundled methods of N2623 (batch C8-28 SLOT-B2, Tier B,
plan doc section 7.3 -- the whole ItemSeq builders bundle
bundles into 1 slice number: same GD home, same frame; N2623 ports
copy + toSeq + toArray + has(ItemSeq)):
    public ItemSeq copy(){
        ItemSeq out = new ItemSeq();
        out.total = total;
        System.arraycopy(values, 0, out.values, 0, values.length);
        return out;
    }
on `public class ItemSeq` (ItemSeq.java:13). A pure copy of the
frame model: the values Array is duplicated and the total carried
over -- the copy is independent of the source (mutation of one
never touches the other, the N2585 precedent). Two input symbols
(values, the field ItemSeq.java:14, + total, the field
ItemSeq.java:15) + one result symbol (copy, the new ItemSeq
frame model).

NOT a twin-register: the distinctive body literal
`System.arraycopy(values, 0, out.values, 0, values.length);`
paired with the decl `public ItemSeq copy(){` is 0-hit in ledger
exact_exprs (main-thread verified).

Bundled-slice note: this script registers ONLY
the ItemSeq copy. The other three methods
have their own register scripts and merge into the
SAME N2623 ledger entry (combined java_method /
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
PROOF = '/root/C08ItemSeqCopyProof'
SOURCE_ITEM_SEQ_COPY_STATE_OWNER = 'SourceContentRegistryRuntimeState.source_item_seq_copy_state'
TESTS = ['test_c08_item_seq_copy_registration', 'test_all_c08_item_seq_copy_input_evidence_is_exact', 'test_item_seq_copy_state', 'test_reference_graph_and_actual_c08_item_seq_copy']
# The slice sources the N2623 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/ItemSeq.java',
]
FORMULA = '        System.arraycopy(values, 0, out.values, 0, values.length);'
EXACT_EXPRS = [
    '    public ItemSeq copy(){',
    '        out.total = total;',
    '        System.arraycopy(values, 0, out.values, 0, values.length);',
    'public class ItemSeq implements Iterable<ItemStack>, JsonSerializable{',
]
JAVA_METHOD = 'ItemSeq.copy()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'ItemSeq.copy() Windows Godot proof -- debt in GOAL.md section 5: the N2623 proof runs headless on Linux here and waits for a Windows Godot run.',
    'ItemSeq.copy() is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `ItemSeq.copy()` is 0-hit (whitespace-normalized), the decl+arraycopy pair (`public ItemSeq copy(){` + `System.arraycopy(values, 0, out.values, 0, values.length);`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_item_seq_copy_state` symbols before this slice. No GD function copies an ItemSeq yet.',
    'The other three ItemSeq methods of the N2623 bundle (ItemSeq.toSeq(), ItemSeq.toArray(), ItemSeq.has(ItemSeq)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the ItemSeq copy.',
    'The frame carries the per-item amounts as an Array indexed by item id (field `values`, ItemSeq.java:14) plus the held total (field `total`, ItemSeq.java:15) -- the live ItemSeq is never carried into the frame. The copy duplicates the values Array (Array.duplicate()) so mutating the copy never touches the source -- the proof pins mutation independence (the N2585 precedent).',
    'ItemSeq.total() is NOT ported here (a twin, draft section 4) and this slice holds no claim on it; the ItemSeq has/get reads already ported in N2609 stay untouched.',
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

    item_seq_copy_inputs = {
        'values': a('Array', '    protected final int[] values = new int[Vars.content.items().size];', 'The per-item amounts by item id (ItemSeq.java:14, `protected final int[] values = new int[Vars.content.items().size];`): an Array indexed by item id, the frame model of the int[] -- the live ItemSeq is never carried into the frame.'),
        'total': a('int', '    public int total;', 'The held total (ItemSeq.java:15, `public int total;`): the sum of the held amounts, carried over into the copy unchanged.'),
    }
    item_seq_copy_outputs = {
        'copy': a('Dictionary', '        System.arraycopy(values, 0, out.values, 0, values.length);', 'The copied ItemSeq frame model (ItemSeq.java:30-35, `System.arraycopy(values, 0, out.values, 0, values.length);`): a Dictionary {"values": duplicated Array, "total": total} -- an independent copy, not an alias of the source.'),
    }
    return item_seq_copy_inputs, item_seq_copy_outputs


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
    item_seq_copy_inputs, item_seq_copy_outputs = definitions()

    entries = [
        ('N2623', SOURCE_ITEM_SEQ_COPY_STATE_OWNER, 'source_item_seq_copy_state', ITEMSEQ, 'mindustry.type.ItemSeq', JAVA_METHOD, item_seq_copy_inputs, item_seq_copy_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ItemSeq.copy() state from ItemSeq.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ItemSeq.copy() state from ItemSeq.java.'))
        all_names.extend(names)

    # The N2623 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2623', {})
    source_symbols.upsert_source_slice(GODOT, 'N2623', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), ITEMSEQ),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.ItemSeq'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SOURCE_ITEM_SEQ_COPY_STATE_OWNER),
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
