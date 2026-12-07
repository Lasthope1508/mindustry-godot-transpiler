"""Register PayloadSeq.contains(PayloadStack) (N2609, bundled).

PayloadSeq.contains(PayloadStack) (PayloadSeq.java:82-84) is
the sixth of the nine bundled methods of N2609 (batch C8-26
SLOT-A4, Tier A, plan doc section 7.3 -- the whole
PayloadSeq/ItemSeq reads bundle bundles into 1 slice number: same
GD home, same frame; N2609 ports isEmpty + any + get +
contains(UnlockableContent, int) + contains(UnlockableContent) +
contains(PayloadStack) + has(Item) + has(Item, int) + get(Item)):
    public boolean contains(PayloadStack stack){
        return get(stack.item) >= stack.amount;
    }
on `public class PayloadSeq` (PayloadSeq.java:10). A pure
delegate into the get callee (A4.3) with the stack item and
amount unpacked from the stack Dictionary (the N2585 stack
model: item name + amount int). Two input symbols (payloads,
the field PayloadSeq.java:11, + stack) + one result symbol
(contains).

NOT a twin-register: the distinctive body literal
`return get(stack.item) >= stack.amount;` paired with the decl
`public boolean contains(PayloadStack stack){` is 0-hit in
ledger exact_exprs (main-thread verified).

Bundled-slice note: this script registers ONLY
the the PayloadSeq contains(PayloadStack). The other eight methods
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
PROOF = '/root/C08PayloadSeqContainsStackProof'
SOURCE_PAYLOAD_SEQ_CONTAINS_STACK_STATE_OWNER = 'SourceContentRegistryRuntimeState.source_payload_seq_contains_stack_state'
TESTS = ['test_c08_payload_seq_contains_stack_registration', 'test_all_c08_payload_seq_contains_stack_input_evidence_is_exact', 'test_payload_seq_contains_stack_state', 'test_reference_graph_and_actual_c08_payload_seq_contains_stack']
# The slice sources the N2609 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/PayloadSeq.java',
]
FORMULA = '        return get(stack.item) >= stack.amount;'
EXACT_EXPRS = [
    '    public boolean contains(PayloadStack stack){',
    '        return get(stack.item) >= stack.amount;',
    'public class PayloadSeq{',
]
JAVA_METHOD = 'PayloadSeq.contains(PayloadStack)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'PayloadSeq.contains(PayloadStack) Windows Godot proof -- debt in GOAL.md section 5: the N2609 proof runs headless on Linux here and waits for a Windows Godot run.',
    'PayloadSeq.contains(PayloadStack) is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `PayloadSeq.contains(PayloadStack)` is 0-hit (whitespace-normalized), the decl+return pair (`public boolean contains(PayloadStack stack){` + `return get(stack.item) >= stack.amount;`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_payload_seq_contains_stack_state` symbols before this slice. No GD function checks a PayloadSeq stack requirement yet.',
    'The other eight PayloadSeq/ItemSeq methods of the N2609 bundle (PayloadSeq.isEmpty(), PayloadSeq.any(), PayloadSeq.get(UnlockableContent), PayloadSeq.contains(UnlockableContent, int), PayloadSeq.contains(UnlockableContent), ItemSeq.has(Item), ItemSeq.has(Item, int), ItemSeq.get(Item)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the PayloadSeq contains(PayloadStack).',
    'The frame carries the payload amounts as a Dictionary of content name -> amount (field `payloads`, PayloadSeq.java:11) plus the required stack as a Dictionary (item name + amount, the N2585 stack model) -- the live ObjectIntMap and the live PayloadStack are never carried into the frame. The GD delegates into source_payload_seq_get_state (A4.3). The proof pins the held-enough branch (true), the held-short branch (false), the absent branch (false) and the missing-amount default (0, so any holding passes).',
    'PayloadSeq.contains(Seq<PayloadStack>) is NOT ported here (a different overload, draft section 4) and this slice holds no claim on it; PayloadSeq.total() is NOT ported here (twin evidence-only) either.',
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

    payload_seq_contains_stack_inputs = {
        'payloads': a('Dictionary', '    private ObjectIntMap<UnlockableContent> payloads = new ObjectIntMap<>();', 'The payload amounts by content (PayloadSeq.java:11, `private ObjectIntMap<UnlockableContent> payloads = new ObjectIntMap<>();`): a Dictionary of content name -> amount (the C8-25 G6 model) -- the live ObjectIntMap is never carried into the frame.'),
        'stack': a('Dictionary', '    public boolean contains(PayloadStack stack){', 'The required stack (PayloadSeq.java:82, the parameter `stack` of contains(PayloadStack)): a Dictionary with the `item` content name and the `amount` threshold (the N2585 stack model) -- the live PayloadStack is never carried into the frame; a missing item reads as "" and a missing amount reads as 0.'),
    }
    payload_seq_contains_stack_outputs = {
        'contains': a('bool', '        return get(stack.item) >= stack.amount;', 'Whether the stack requirement is met (PayloadSeq.java:82-84, `return get(stack.item) >= stack.amount;`): the stored amount for the stack item -- 0 when absent -- compared with >= against the stack amount -- a real bool (TYPE_BOOL).'),
    }
    return payload_seq_contains_stack_inputs, payload_seq_contains_stack_outputs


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
    payload_seq_contains_stack_inputs, payload_seq_contains_stack_outputs = definitions()

    entries = [
        ('N2609', SOURCE_PAYLOAD_SEQ_CONTAINS_STACK_STATE_OWNER, 'source_payload_seq_contains_stack_state', PAYLOADSEQ, 'mindustry.type.PayloadSeq', JAVA_METHOD, payload_seq_contains_stack_inputs, payload_seq_contains_stack_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PayloadSeq.contains(PayloadStack) state from PayloadSeq.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PayloadSeq.contains(PayloadStack) state from PayloadSeq.java.'))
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
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SOURCE_PAYLOAD_SEQ_CONTAINS_STACK_STATE_OWNER),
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
