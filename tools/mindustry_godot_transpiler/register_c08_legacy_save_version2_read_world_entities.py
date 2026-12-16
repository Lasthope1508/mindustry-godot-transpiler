"""LegacySaveVersion2.readWorldEntities(DataInput,Prov[]) (N2821, bundled).

One of the three methods of N2821 (research C8-40
SLOT-B4, canonical-only -- io/ has no /type/,
nothing mirrors into the type JSONs).

MAIN THREAD XÁC NHẬN conditional stream/entity-descriptor frame khi cấp số N2821 (tiền lệ N2818/N2819/N2820 stream-descriptor) -- recorded here and in deferred. No F1-F6 opened, no twin-register.

Frame: readInt amount, per entity a legacy short
chunk whose first unsigned byte is the type id;
unmapped types skip len - 1, mapped types
get/read/add with NO entity id read and NO
afterReadAll pass (unlike the SaveVersion
override in N2798). The decl text is identical
to SaveVersion's override and the ub/skip/
entity-read lines are shared with N2798
exact_exprs; those shared lines are not
re-claimed -- the distinctive readLegacyShortChunk
line and class comment anchor this override.

GD home: stem convention -- SourceSaveIOState.gd,
Java order within its file.

FREE-check 6 steps at HEAD 5f7611b3 (2026-12-17):
java_method 0-hit (prefix LegacySaveVersion2.
and shorthand forms too), decl+distinctive-body
0-hit, registry 0 symbols, planned files absent,
GD symbol 0-hit. No twin-register: N2798 ported
the SaveVersion override, not this one.

Bundled-slice note: this script registers ONLY
its own method; the bundle merges into the SAME
N2821 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/versions/LegacySaveVersion2.java'
PROOF = '/root/C08LegacySaveVersion2ReadWorldEntitiesProof'
OWNER = 'SourceSaveIOState.source_legacy_save_version2_read_world_entities_state'
TESTS = ['test_c08_legacy_save_version2_read_world_entities_registration', 'test_all_c08_legacy_save_version2_read_world_entities_input_evidence_is_exact', 'test_legacy_save_version2_read_world_entities_state', 'test_reference_graph_and_actual_c08_legacy_save_version2_read_world_entities']
SLICE_SOURCES = [
    'core/src/mindustry/io/versions/LegacySaveVersion2.java',
]
EXACT_EXPRS = ['/** This version did not read/write entity IDs to the save. */', 'public class LegacySaveVersion2 extends LegacyRegionSaveVersion{', '    public void readWorldEntities(DataInput stream, Prov[] mapping) throws IOException{', '            readLegacyShortChunk(stream, (in, len) -> {']
JAVA_METHOD = 'LegacySaveVersion2.readWorldEntities(DataInput,Prov[])'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['LegacySaveVersion2.readWorldEntities(DataInput,Prov[]) Windows Godot proof -- debt in GOAL.md section 5: the N2821 proof runs headless on Linux here and waits for a Windows Godot run.', 'LegacySaveVersion2.readWorldEntities(DataInput,Prov[]) verified FREE-check 6 steps at HEAD 5f7611b3 (2026-12-17): java_method 0-hit (whitespace-normalized, `(` terminator, prefix LegacySaveVersion2. and shorthand forms too; N2798 holds SaveVersion.readWorldEntities, a different override), distinctive body line readLegacyShortChunk(stream, (in, len) -> { 0-hit in exact_exprs, registry 0 source_legacy_save_version2_read_world_entities_state symbols, planned files absent, GD symbol 0-hit, N2821 free. Shared decl/ub/skip/entity-read lines owned by N2798 not re-claimed. No twin-register needed.', 'Frame: readInt amount, legacy short chunk per entity, ub type id, unmapped skip len-1, mapped get/read/add, no id read, no afterReadAll. Negative amount runs zero chunks. MAIN THREAD XÁC NHẬN conditional stream/entity-descriptor frame khi cấp số N2821 (tiền lệ N2818/N2819/N2820 stream-descriptor) -- recorded here and in deferred. No F1-F6 opened, no twin-register. (research C8-40 SLOT-B4.)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2821 bundle (SaveVersion.readMap(DataInput,WorldContext), LegacySaveVersion.readLegacyEntities(DataInput), LegacySaveVersion2.readWorldEntities(DataInput,Prov[])) have their own register scripts and merge into the SAME N2821 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- SourceSaveIOState.gd in Java order within its file. Canonical-only: io/ has no /type/, no mirror.', 'Callee bodies (readLegacyShortChunk/skipLegacyShortChunk/readChunkReads/skipChunk/entity read/context create/tile/setBlock legs) are callee results, not ported here.']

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
        'amount': a('int', '            readLegacyShortChunk(stream, (in, len) -> {', 'Entity count read from the stream.'),
        'entries': a('Array', '            readLegacyShortChunk(stream, (in, len) -> {', 'Per-entity type/length/mapped descriptors.'),
        'throws_at': a('String', '            readLegacyShortChunk(stream, (in, len) -> {', 'Throw site or empty.'),
        'error': a('String', '            readLegacyShortChunk(stream, (in, len) -> {', 'Throw message token.'),
    }
    method_outputs = {
        'ops': a('Array', '            readLegacyShortChunk(stream, (in, len) -> {', 'Descriptor ops in Java order.'),
        'added': a('Array', '            readLegacyShortChunk(stream, (in, len) -> {', 'Entities added, mapped only.'),
        'count': a('int', '            readLegacyShortChunk(stream, (in, len) -> {', 'Amount as read.'),
        'error': a('String', '            readLegacyShortChunk(stream, (in, len) -> {', 'Throw message, empty when completed.'),
        'completed': a('bool', '            readLegacyShortChunk(stream, (in, len) -> {', 'True when all chunks read.'),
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
        ('N2821', OWNER, 'source_legacy_save_version2_read_world_entities_state', JAVA_FILE, 'mindustry.io.versions.LegacySaveVersion2', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed LegacySaveVersion2.readWorldEntities(DataInput,Prov[]) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed LegacySaveVersion2.readWorldEntities(DataInput,Prov[]) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2821', {})
    source_symbols.upsert_source_slice(GODOT, 'N2821', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.versions.LegacySaveVersion2'),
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
