"""Save11.read(DataInputStream,CounterInputStream,WorldContext) (N2820, bundled).

Save11.read(DataInputStream,CounterInputStream,WorldContext) is one of the five methods of N2820
(research C8-40 SLOT-B3, canonical-only --
io/ has no /type/, nothing mirrors into the type
JSONs). Draft title says x6 but the table has
5 rows; deviation: exactly the 5 table methods.

MAIN THREAD XÁC NHẬN conditional stream-descriptor frame khi cấp số 2026-12-16 (tiền lệ SaveVersion B3/C1 C8-39 N2797/N2798) -- recorded here and in deferred.

Frame: Region ops meta/content outside the try, then patches/map/entities/markers/custom inside it: patches sit BEFORE the map (unlike >= 12, content header has no patches yet) and inside the try, so patches..custom throws clear the temporary mapper in finally while meta/content throws do not. Body lines shared with SaveVersion.read already belong to N2778/N2773 exact_exprs and are not re-claimed. readDataPatches itself is twin-risk via N2791/N2798 and is NOT taken here.

GD home: stem convention -- SourceSaveIOState.gd,
Java order within its file.

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD acc93fc9 (2026-12-16) verified the
java_method 0-hit in the ledger
(whitespace-normalized, `(` terminator, prefix and
shorthand forms too), the decl+body pair 0-hit in
every slice's exact_exprs (lines already owned by
N2778/N2779/N2798 are not re-claimed), the registry has
0 `source_save11_read_state` symbols, planned files
absent, and the GD symbol 0-hit before this slice.

Bundled-slice note: this script registers ONLY
Save11.read(DataInputStream,CounterInputStream,WorldContext). The other methods of the bundle have their
own register scripts and merge into the SAME
N2820 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/versions/Save11.java'
PROOF = '/root/C08Save11ReadProof'
OWNER = 'SourceSaveIOState.source_save11_read_state'
TESTS = ['test_c08_save11_read_registration', 'test_all_c08_save11_read_input_evidence_is_exact', 'test_save11_read_state', 'test_reference_graph_and_actual_c08_save11_read']
SLICE_SOURCES = [
    'core/src/mindustry/io/versions/Save11.java',
]
EXACT_EXPRS = ['public class Save11 extends SaveVersion{', '        readRegion("content", stream, counter, this::readContentHeader);', '            readRegion("patches", stream, counter, this::readDataPatches);', '            readRegion("markers", stream, counter, this::readMarkers);']
JAVA_METHOD = 'Save11.read(DataInputStream,CounterInputStream,WorldContext)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Save11.read(DataInputStream,CounterInputStream,WorldContext) Windows Godot proof -- debt in GOAL.md section 5: the N2820 proof runs headless on Linux here and waits for a Windows Godot run.', 'Save11.read(DataInputStream,CounterInputStream,WorldContext) is CLEAN, verified FREE-check 6 steps at HEAD acc93fc9 (2026-12-16): java_method 0-hit (whitespace-normalized, `(` terminator, prefix/shorthand forms too), decl+body pair 0-hit in ledger exact_exprs (shared lines owned by N2778/N2779/N2798 not re-claimed), registry 0 source_save11_read_state symbols, planned test/register/proof files absent, GD symbol 0-hit. No twin-register needed.', 'Frame: Region ops meta/content outside the try, then patches/map/entities/markers/custom inside it: patches sit BEFORE the map (unlike >= 12, content header has no patches yet) and inside the try, so patches..custom throws clear the temporary mapper in finally while meta/content throws do not. Body lines shared with SaveVersion.read already belong to N2778/N2773 exact_exprs and are not re-claimed. readDataPatches itself is twin-risk via N2791/N2798 and is NOT taken here. MAIN THREAD XÁC NHẬN conditional stream-descriptor frame khi cấp số 2026-12-16 (tiền lệ SaveVersion B3/C1 C8-39 N2797/N2798) -- recorded here and in deferred. (research C8-40 SLOT-B3; draft title says x6 but the table has 5 rows -- deviation: exactly the 5 table methods are taken.)', 'Canonical-only slice: io/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2778 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2820 bundle (Save1.readEntities(DataInput), Save2.readEntities(DataInput), Save3.readEntities(DataInput), Save4.readEntities(DataInput), Save11.read(DataInputStream,CounterInputStream,WorldContext)) have their own register scripts and merge into the SAME N2820 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: stem convention -- SourceSaveIOState.gd in Java order within its file. Canonical-only: io/ has no /type/, no mirror.', 'Callee bodies (readLegacyEntities/readTeamBlocks/readWorldEntities/readRegion legs) are callee results, not ported here.']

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
        'context': a('Variant', '        readRegion("content", stream, counter, this::readContentHeader);', 'WorldContext token passed to meta/map regions.'),
        'throws_at': a('String', '            readRegion("patches", stream, counter, this::readDataPatches);', 'Throw site region name or empty.'),
        'error': a('String', '            readRegion("patches", stream, counter, this::readDataPatches);', 'Throw message token.'),
    }
    method_outputs = {
        'ops': a('Array', '            readRegion("patches", stream, counter, this::readDataPatches);', 'Region descriptor ops in Java order.'),
        'mapper_cleared': a('bool', '            readRegion("markers", stream, counter, this::readMarkers);', 'True only when the finally block ran (patches..custom leg).'),
        'error': a('String', '            readRegion("patches", stream, counter, this::readDataPatches);', 'Throw message, empty when completed.'),
        'completed': a('bool', '            readRegion("markers", stream, counter, this::readMarkers);', 'True when all seven regions read.'),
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
        ('N2820', OWNER, 'source_save11_read_state', JAVA_FILE, 'mindustry.io.versions.Save11', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Save11.read(DataInputStream,CounterInputStream,WorldContext) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Save11.read(DataInputStream,CounterInputStream,WorldContext) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2820', {})
    source_symbols.upsert_source_slice(GODOT, 'N2820', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.versions.Save11'),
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
