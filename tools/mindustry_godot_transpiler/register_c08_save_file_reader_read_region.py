"""SaveFileReader.readRegion(String, DataInput, CounterInputStream, IORunner<DataInput>) (N2780, bundled).

SaveFileReader.readRegion(String, DataInput, CounterInputStream, IORunner<DataInput>) is one of the six methods of N2780
(research C8-38 SLOT-B3, Tier B, canonical-only --
io/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN stream-descriptor frame khi cấp số 2026-12-15 (cùng frame B1/B2; readChunkReads/readLegacyShortChunk F1 không slot) -- recorded here and in deferred.

Frame: reset_count first, read_chunk/cons descriptor, cons throw wrapped as Error reading region "name". with cause kept, mismatch when length != counter_count - 4 (actual computed in GD) with verbatim message; mismatch check skipped on cons throw.

GD home: stem convention -- all six in
SourceSaveIOState.gd in Java order (88-182,
after save_io_read_header, before
save_file_reader_custom_chunk_should_write).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 058119bd (2026-12-15) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms too), the decl+body pair 0-hit in every
slice's exact_exprs, the registry has 0
`source_save_file_reader_read_region_state` symbols, planned files absent, and
the GD symbol 0-hit before this slice. Generic lines
already owned not re-quoted.

Bundled-slice note: this script registers ONLY
SaveFileReader.readRegion(String, DataInput, CounterInputStream, IORunner<DataInput>). The other methods of the bundle
have their own register scripts and merge into
the SAME N2780 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/SaveFileReader.java'
PROOF = '/root/C08SaveFileReaderReadRegionProof'
OWNER = 'SourceSaveIOState.source_save_file_reader_read_region_state'
TESTS = ['test_c08_save_file_reader_read_region_registration', 'test_all_c08_save_file_reader_read_region_input_evidence_is_exact', 'test_save_file_reader_read_region_state', 'test_reference_graph_and_actual_c08_save_file_reader_read_region']
SLICE_SOURCES = [
    'core/src/mindustry/io/SaveFileReader.java',
]
EXACT_EXPRS = ['    public void readRegion(String name, DataInput stream, CounterInputStream counter, IORunner<DataInput> cons) throws IOException{', '        counter.resetCount();', '        int length;', '            length = readChunk(stream, (chunkStream, len) -> cons.accept(chunkStream));', '            throw new IOException("Error reading region \\"" + name + "\\".", e);', '        if(length != counter.count - 4){', '            throw new IOException("Error reading region \\"" + name + "\\": read length mismatch. Expected: " + length + "; Actual: " + (counter.count - 4));']
JAVA_METHOD = 'SaveFileReader.readRegion(String, DataInput, CounterInputStream, IORunner<DataInput>)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['SaveFileReader.readRegion(String, DataInput, CounterInputStream, IORunner<DataInput>) Windows Godot proof -- debt in GOAL.md section 5: the N2780 proof runs headless on Linux here and waits for a Windows Godot run.', 'SaveFileReader.readRegion(String, DataInput, CounterInputStream, IORunner<DataInput>) is CLEAN, verified FREE-check 6 steps at HEAD 058119bd (2026-12-15): java_method 0-hit (whitespace-normalized, `(` terminator, shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_save_file_reader_read_region_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed. Generic lines already owned not re-quoted: try{/}catch(Throwable e){/}finally{ and stream.writeUTF(entry.value); (N2779).', 'Frame: reset_count first, read_chunk/cons descriptor, cons throw wrapped as Error reading region "name". with cause kept, mismatch when length != counter_count - 4 (actual computed in GD) with verbatim message; mismatch check skipped on cons throw. MAIN THREAD XÁC NHẬN stream-descriptor frame khi cấp số 2026-12-15 (cùng frame B1/B2; readChunkReads/readLegacyShortChunk F1 không slot). (research C8-38 SLOT-B3)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778/N2779 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2780 bundle (SaveFileReader.readRegion(String, DataInput, CounterInputStream, IORunner<DataInput>); SaveFileReader.writeRegion(String, DataOutput, IORunner<DataOutput>); SaveFileReader.writeChunk(DataOutput, IORunner<Writes>); SaveFileReader.readChunk(DataInput, IORunnerLength<DataInput>); SaveFileReader.skipChunk(DataInput); SaveFileReader.writeStringMap(DataOutput, ObjectMap<String, String>)) have their own register scripts and merge into the SAME N2780 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- all six in SourceSaveIOState.gd in Java order readRegion 88/writeRegion 102/writeChunk 111/readChunk 135/skipChunk 151/writeStringMap 176 (after save_io_read_header, before save_file_reader_custom_chunk_should_write 214). Canonical-only: io/ has no /type/, no mirror.']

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
        'name': a('String', '    public void readRegion(String name, DataInput stream, CounterInputStream counter, IORunner<DataInput> cons) throws IOException{', 'Region name descriptor; used verbatim in both error messages built in GD.'),
        'length': a('int', '            length = readChunk(stream, (chunkStream, len) -> cons.accept(chunkStream));', 'Chunk length descriptor-result from readChunk.'),
        'counter_count': a('int', '        if(length != counter.count - 4){', 'Counter count descriptor; actual = counter_count - 4 computed in GD.'),
        'cons_throws': a('bool', '            throw new IOException("Error reading region \\"" + name + "\\".", e);', 'Whether the cons/readChunk descriptor throws; wrapped in region error.'),
        'error': a('String', '            throw new IOException("Error reading region \\"" + name + "\\".", e);', 'Cause descriptor preserved on cons throw.'),
    }
    method_outputs = {
        'ops': a('Array', '        counter.resetCount();', 'reset_count then read_chunk descriptor ops in Java order.'),
        'length': a('int', '            length = readChunk(stream, (chunkStream, len) -> cons.accept(chunkStream));', 'Chunk length returned.'),
        'actual': a('int', '        if(length != counter.count - 4){', 'counter.count - 4 computed in GD.'),
        'error': a('String', '            throw new IOException("Error reading region \\"" + name + "\\": read length mismatch. Expected: " + length + "; Actual: " + (counter.count - 4));', 'Region/mismatch error message built verbatim in GD; empty on success.'),
        'cause': a('String', '            throw new IOException("Error reading region \\"" + name + "\\".", e);', 'Original cause on cons throw; empty otherwise.'),
        'thrown': a('bool', '        if(length != counter.count - 4){', 'True when cons throws or length mismatches.'),
    }
    return method_inputs, method_outputs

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
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2780', OWNER, 'source_save_file_reader_read_region_state', JAVA_FILE, 'mindustry.io.SaveFileReader', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed SaveFileReader.readRegion(String, DataInput, CounterInputStream, IORunner<DataInput>) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed SaveFileReader.readRegion(String, DataInput, CounterInputStream, IORunner<DataInput>) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2780', {})
    source_symbols.upsert_source_slice(GODOT, 'N2780', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.SaveFileReader'),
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
