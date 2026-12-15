"""TypeIO.readObjectiveMarker(Reads) (N2796, bundled).

TypeIO.readObjectiveMarker(Reads) is one of the six methods of N2796
(research C8-39 SLOT-B2, canonical-only --
io/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN conditional stream-descriptor + JsonIO-callee-result descriptor frame khi cấp số 2026-12-16 (tiền lệ N2778-N2781/N2795; JsonIO chỉ callee-result, KHÔNG port thân F2 JsonIO-string) -- recorded here and in deferred.

Frame: read int length; length > maxByteArraySize (40000, TypeIO.java:40) throws ArcRuntimeException Objective marker too long (40000 itself passes); negative length throws NegativeArraySizeException; else UTF-8 decode and echo the JsonIO.read callee result.

GD home: stem convention -- all six in
SourceTypeIOState.gd in Java order
(writeRules 841, readRules 848, writeObjectives 856,
readObjectives 863, writeObjectiveMarker 870,
readObjectiveMarker 877; after readMarkerControl 837,
before writeVecNullable 884 of N2712).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 819d817f (2026-12-16) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix and
shorthand forms too), the decl+body pair 0-hit in
every slice's exact_exprs, the registry has 0
`source_type_io_read_objective_marker_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
TypeIO.readObjectiveMarker(Reads). The other methods of the bundle have their
own register scripts and merge into the SAME
N2796 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOReadObjectiveMarkerProof'
OWNER = 'SourceTypeIOState.source_type_io_read_objective_marker_state'
TESTS = ['test_c08_type_io_read_objective_marker_registration', 'test_all_c08_type_io_read_objective_marker_input_evidence_is_exact', 'test_type_io_read_objective_marker_state', 'test_reference_graph_and_actual_c08_type_io_read_objective_marker']
SLICE_SOURCES = [
    'core/src/mindustry/io/TypeIO.java',
]
EXACT_EXPRS = ['    public static ObjectiveMarker readObjectiveMarker(Reads read){', '        int length = read.i();', '        if(length > maxByteArraySize) throw new ArcRuntimeException("Objective marker too long");', '        String string = new String(read.b(new byte[length]), charset);', '        return JsonIO.read(MapObjectives.ObjectiveMarker.class, string);']
JAVA_METHOD = 'TypeIO.readObjectiveMarker(Reads)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TypeIO.readObjectiveMarker(Reads) Windows Godot proof -- debt in GOAL.md section 5: the N2796 proof runs headless on Linux here and waits for a Windows Godot run.', 'TypeIO.readObjectiveMarker(Reads) is CLEAN, verified FREE-check 6 steps at HEAD 819d817f (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, prefix/shorthand forms too), decl+body pair 0-hit in ledger exact_exprs, registry 0 source_type_io_read_objective_marker_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: stream-descriptor + JsonIO-callee-result descriptor -- read int length; length > maxByteArraySize (40000, TypeIO.java:40) throws ArcRuntimeException Objective marker too long (40000 itself passes); negative length throws NegativeArraySizeException; else UTF-8 decode and echo the JsonIO.read callee result. MAIN THREAD XÁC NHẬN conditional stream-descriptor + JsonIO-callee-result descriptor frame khi cấp số 2026-12-16 (tiền lệ N2778-N2781/N2795; JsonIO chỉ callee-result, KHÔNG port thân F2 JsonIO-string) -- recorded here and in deferred. (research C8-39 SLOT-B2)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2796 bundle (TypeIO.writeRules(Writes, Rules), TypeIO.readRules(Reads), TypeIO.writeObjectives(Writes, MapObjectives), TypeIO.readObjectives(Reads), TypeIO.writeObjectiveMarker(Writes, ObjectiveMarker), TypeIO.readObjectiveMarker(Reads)) have their own register scripts and merge into the SAME N2796 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- all six in SourceTypeIOState.gd in Java order writeRules 841/readRules 848/writeObjectives 856/readObjectives 863/writeObjectiveMarker 870/readObjectiveMarker 877 (after readMarkerControl 837, before writeVecNullable 884 of N2712). Canonical-only: io/ has no /type/, no mirror.', 'JsonIO.write/read/toJson bodies are F2 frame-blocked and only their callee results are modeled; charset is UTF-8 (Vars.java).']


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'length': a('int', '        int length = read.i();', 'The already-read int length prefix.'),
        'bytes': a('PackedByteArray', '        String string = new String(read.b(new byte[length]), charset);', 'The length bytes read.b produced, decoded UTF-8 via charset.'),
        'parsed': a('Variant', '        return JsonIO.read(MapObjectives.ObjectiveMarker.class, string);', 'The JsonIO.read(MapObjectives.ObjectiveMarker.class, string) callee-result descriptor (F2 body NOT ported).'),
    }
    method_outputs = {
        'throws': a('bool', '        if(length > maxByteArraySize) throw new ArcRuntimeException("Objective marker too long");', 'Whether length > maxByteArraySize (40000) or negative threw.'),
        'message': a('String', '        if(length > maxByteArraySize) throw new ArcRuntimeException("Objective marker too long");', 'The verbatim throw message, empty when no throw.'),
        'string': a('String', '        String string = new String(read.b(new byte[length]), charset);', 'The decoded UTF-8 string fed to JsonIO.read.'),
        'result': a('Variant', '        return JsonIO.read(MapObjectives.ObjectiveMarker.class, string);', 'The parsed callee-result descriptor, null on throw.'),
    }
    return method_inputs, method_outputs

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
        ('N2796', OWNER, 'source_type_io_read_objective_marker_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.readObjectiveMarker(Reads) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.readObjectiveMarker(Reads) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2796', {})
    source_symbols.upsert_source_slice(GODOT, 'N2796', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.TypeIO'),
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
