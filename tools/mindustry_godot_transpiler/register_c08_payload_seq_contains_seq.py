"""Register PayloadSeq.contains(Seq) (N2627, bundled).

PayloadSeq.contains(Seq) (PayloadSeq.java:70-72) is the
fourth of the six bundled methods of N2627 (batch C8-30,
C8-28 SLOT-B6, Tier B, draft section 2 -- the whole
mixed-singles bundle bundles into 1 slice number: same
frame style, mirror java_source; N2627 ports Sector.name
+ Planet.getLastSector + World.getQuadBounds +
PayloadSeq.contains(Seq) + ModMeta.getMinMajor +
ModListing.toString):
    public boolean contains(Seq<PayloadStack> stacks){
        return !stacks.contains(b -> get(b.item) < b.amount);
    }
on `public class PayloadSeq` (PayloadSeq.java:10). A pure
delegate into the get callee (N2609 A4.3): true iff no
stack asks for more than is held. Each stack is a
Dictionary (item name + amount, the N2585 model).

Bundled-slice note: this script registers ONLY
the PayloadSeq contains(Seq). The other five
methods have their own register scripts and merge
into the SAME N2627 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving, so the scripts
run in draft order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
PAYLOADSEQ = 'core/src/mindustry/type/PayloadSeq.java'
PROOF = '/root/C08PayloadSeqContainsSeqProof'
SOURCE_PAYLOAD_SEQ_CONTAINS_SEQ_STATE_OWNER = 'SourceContentRegistryRuntimeState.source_payload_seq_contains_seq_state'
TESTS = ['test_c08_payload_seq_contains_seq_registration', 'test_all_c08_payload_seq_contains_seq_input_evidence_is_exact', 'test_payload_seq_contains_seq_state', 'test_reference_graph_and_actual_c08_payload_seq_contains_seq']
# The slice sources the N2627 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/PayloadSeq.java',
]
FORMULA = '        return !stacks.contains(b -> get(b.item) < b.amount);'
EXACT_EXPRS = [
    '    public boolean contains(Seq<PayloadStack> stacks){',
    FORMULA,
    'public class PayloadSeq{',
]
JAVA_METHOD = 'PayloadSeq.contains(Seq)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'PayloadSeq.contains(Seq) Windows Godot proof -- debt in GOAL.md section 5: the N2627 proof runs headless on Linux here and waits for a Windows Godot run.',
    'PayloadSeq.contains(Seq) is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `PayloadSeq.contains(Seq)` is 0-hit (whitespace-normalized), the decl+return pair is 0-hit in ledger exact_exprs, and the registry has 0 `source_payload_seq_contains_seq_state` symbols before this slice. No GD function checks a whole stack Seq yet.',
    'The other five N2627 methods (Sector.name(), Planet.getLastSector(), World.getQuadBounds(Rect), ModMeta.getMinMajor(), ModListing.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the PayloadSeq contains(Seq).',
    'The GD loop delegates into source_payload_seq_get_state (the N2609 A4.3 callee) for each stack; each stack is a Dictionary (item name + amount, the N2585 model). The check fails only when get < amount -- holding exactly the requested amount passes.',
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

    payload_seq_contains_seq_inputs = {
        'payloads': a('Dictionary', '    private ObjectIntMap<UnlockableContent> payloads = new ObjectIntMap<>();', 'The payload amounts by content (PayloadSeq.java:11, `private ObjectIntMap<UnlockableContent> payloads = new ObjectIntMap<>();`): a Dictionary of content name -> amount (the C8-25 G6 model, name keys like the N2129 assembler frame) -- the live ObjectIntMap is never carried into the frame.'),
        'stacks': a('Array', '    public boolean contains(Seq<PayloadStack> stacks){', 'The requested stacks (PayloadSeq.java:70, the parameter `stacks` of contains(Seq)): an Array of stack Dictionaries (item name + amount, the N2585 model) -- the live Seq is never carried into the frame.'),
    }
    payload_seq_contains_seq_outputs = {
        'contains': a('bool', FORMULA, 'Whether every requested stack is covered (PayloadSeq.java:70-72, `return !stacks.contains(b -> get(b.item) < b.amount);`): true iff no stack asks for more than is held -- holding exactly the requested amount passes -- a real bool (TYPE_BOOL).'),
    }
    return payload_seq_contains_seq_inputs, payload_seq_contains_seq_outputs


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
    payload_seq_contains_seq_inputs, payload_seq_contains_seq_outputs = definitions()

    entries = [
        ('N2627', SOURCE_PAYLOAD_SEQ_CONTAINS_SEQ_STATE_OWNER, 'source_payload_seq_contains_seq_state', PAYLOADSEQ, 'mindustry.type.PayloadSeq', JAVA_METHOD, payload_seq_contains_seq_inputs, payload_seq_contains_seq_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed PayloadSeq.contains(Seq) state from PayloadSeq.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed PayloadSeq.contains(Seq) state from PayloadSeq.java.'))
        all_names.extend(names)

    # The N2627 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2627', {})
    source_symbols.upsert_source_slice(GODOT, 'N2627', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), PAYLOADSEQ),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.PayloadSeq'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SOURCE_PAYLOAD_SEQ_CONTAINS_SEQ_STATE_OWNER),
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
