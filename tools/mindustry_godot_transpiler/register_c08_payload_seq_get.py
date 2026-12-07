"""Register PayloadSeq.get(UnlockableContent) (N2609, bundled).

PayloadSeq.get(UnlockableContent) (PayloadSeq.java:66-68) is
the third of the nine bundled methods of N2609 (batch C8-26
SLOT-A4, Tier A, plan doc section 7.3 -- the whole
PayloadSeq/ItemSeq reads bundle bundles into 1 slice number: same
GD home, same frame; N2609 ports isEmpty + any + get +
contains(UnlockableContent, int) + contains(UnlockableContent) +
contains(PayloadStack) + has(Item) + has(Item, int) + get(Item)):
    public int get(UnlockableContent block){
        return payloads.get(block);
    }
on `public class PayloadSeq` (PayloadSeq.java:10). A pure
Dictionary read: the amount held for the content, 0 when
absent (ObjectIntMap.get returns 0 for a missing key). Two
input symbols (payloads, the field PayloadSeq.java:11, +
block_name) + one result symbol (amount). The callee for the
three contains methods below -- the get >= amount logic lives
in exactly one place.

Bundled-slice note: this script registers ONLY
the the PayloadSeq get. The other eight methods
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
PAYLOADSEQ = 'core/src/mindustry/type/PayloadSeq.java'
PROOF = '/root/C08PayloadSeqGetProof'
SOURCE_PAYLOAD_SEQ_GET_STATE_OWNER = 'SourceContentRegistryRuntimeState.source_payload_seq_get_state'
TESTS = ['test_c08_payload_seq_get_registration', 'test_all_c08_payload_seq_get_input_evidence_is_exact', 'test_payload_seq_get_state', 'test_reference_graph_and_actual_c08_payload_seq_get']
# The slice sources the N2609 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/PayloadSeq.java',
]
FORMULA = '        return payloads.get(block);'
EXACT_EXPRS = [
    '    public int get(UnlockableContent block){',
    '        return payloads.get(block);',
    'public class PayloadSeq{',
]
JAVA_METHOD = 'PayloadSeq.get(UnlockableContent)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'PayloadSeq.get(UnlockableContent) Windows Godot proof -- debt in GOAL.md section 5: the N2609 proof runs headless on Linux here and waits for a Windows Godot run.',
    'PayloadSeq.get(UnlockableContent) is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `PayloadSeq.get(UnlockableContent)` is 0-hit (whitespace-normalized), the decl+return pair (`public int get(UnlockableContent block){` + `return payloads.get(block);`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_payload_seq_get_state` symbols before this slice. No GD function reads a PayloadSeq amount yet.',
    'The other eight PayloadSeq/ItemSeq methods of the N2609 bundle (PayloadSeq.isEmpty(), PayloadSeq.any(), PayloadSeq.contains(UnlockableContent, int), PayloadSeq.contains(UnlockableContent), PayloadSeq.contains(PayloadStack), ItemSeq.has(Item), ItemSeq.has(Item, int), ItemSeq.get(Item)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the PayloadSeq get.',
    'The frame carries the payload amounts as a Dictionary of content name -> amount (field `payloads`, PayloadSeq.java:11, the C8-25 G6 model, name keys like the N2129 assembler frame) plus the content name -- the live ObjectIntMap is never carried into the frame. The proof pins the present branch (the stored amount) and the absent branch (0, never null).',
    'PayloadSeq.total() is NOT ported here (twin evidence-only, draft section 4) and this slice holds no claim on it.',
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
    def a(typ, expr, rule, source=PAYLOADSEQ, **extra):
        return backed(typ, source, expr, rule, **extra)

    payload_seq_get_inputs = {
        'payloads': a('Dictionary', '    private ObjectIntMap<UnlockableContent> payloads = new ObjectIntMap<>();', 'The payload amounts by content (PayloadSeq.java:11, `private ObjectIntMap<UnlockableContent> payloads = new ObjectIntMap<>();`): a Dictionary of content name -> amount (the C8-25 G6 model, name keys like the N2129 assembler frame) -- the live ObjectIntMap is never carried into the frame.'),
        'block_name': a('String', '    public int get(UnlockableContent block){', 'The content whose amount is read (PayloadSeq.java:66, the parameter `block` of get(UnlockableContent)): the content name String, passed through untouched -- the frame model of the UnlockableContent key.'),
    }
    payload_seq_get_outputs = {
        'amount': a('int', '        return payloads.get(block);', 'The amount held for the content (PayloadSeq.java:66-68, `return payloads.get(block);`): the stored amount, or 0 when the content is absent -- ObjectIntMap.get returns 0 for a missing key, so the absent branch is 0, never null -- a real int (TYPE_INT).'),
    }
    return payload_seq_get_inputs, payload_seq_get_outputs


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
    payload_seq_get_inputs, payload_seq_get_outputs = definitions()

    entries = [
        ('N2609', SOURCE_PAYLOAD_SEQ_GET_STATE_OWNER, 'source_payload_seq_get_state', PAYLOADSEQ, 'mindustry.type.PayloadSeq', JAVA_METHOD, payload_seq_get_inputs, payload_seq_get_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PayloadSeq.get(UnlockableContent) state from PayloadSeq.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PayloadSeq.get(UnlockableContent) state from PayloadSeq.java.'))
        all_names.extend(names)

    # The N2609 ledger entry is shared by the nine bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2609', {})
    source_symbols.upsert_source_slice(GODOT, 'N2609', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), PAYLOADSEQ),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.PayloadSeq'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SOURCE_PAYLOAD_SEQ_GET_STATE_OWNER),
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
