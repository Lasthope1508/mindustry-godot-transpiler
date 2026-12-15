"""Maps.writeCache(Map) (N2784, bundled).

Maps.writeCache(Map) is one of the six methods of N2784
(research C8-38 SLOT-B7, Tier B, canonical-only --
maps/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN frame khi cấp số 2026-12-15: loadInternalMap file descriptor; writeCache/readCache stream-descriptor (tiền lệ B1 N2778/B2 N2779/B3 N2780 C8-38); loadMap createMap descriptor + throw wrap nguyên văn; next arrays visited-order + Rand-result precomputed (không port Rand bit-exact, không đụng F5); Map.rules delegate, Map.rules(Rules) F2-adjacent KHÔNG slot -- recorded here and in deferred. (research C8-38 SLOT-B7)

Frame: Stream descriptor: open cache file write(false, 8192), write_byte 0 version, write_int spawns, write_byte teams.size low byte, one write_byte per team id low byte in iterator order; try-with-resources closes also on throw, IOException propagates unwrapped.

GD home: SourceMapsState.gd, Maps.java:438 between queueNewPreview (412) and readCache (450).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 7b7e326e (2026-12-15) verified the
java_method exact 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms checked), the decl+body pair 0-hit in
every slice's exact_exprs, the registry has 0
`source_maps_write_cache_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice. Generic
lines already owned not re-quoted.

Bundled-slice note: this script registers ONLY
Maps.writeCache(Map). The other methods of the bundle
have their own register scripts and merge into
the SAME N2784 ledger entry.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/Maps.java'
PROOF = '/root/C08MapsWriteCacheProof'
OWNER = 'SourceMapsState.source_maps_write_cache_state'
TESTS = ['test_c08_maps_write_cache_registration', 'test_all_c08_maps_write_cache_input_evidence_is_exact', 'test_maps_write_cache_state', 'test_reference_graph_and_actual_c08_maps_write_cache']
SLICE_SOURCES = [
    'core/src/mindustry/maps/Maps.java',
]
EXACT_EXPRS = ['    private void writeCache(Map map) throws IOException{', '        try(DataOutputStream stream = new DataOutputStream(map.cacheFile().write(false, Streams.defaultBufferSize))){', '            stream.write(0);', '            stream.writeInt(map.spawns);', '            stream.write(map.teams.size);', '            IntSetIterator iter = map.teams.iterator();', '                stream.write(iter.next());']
JAVA_METHOD = 'Maps.writeCache(Map)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Maps.writeCache(Map) Windows Godot proof -- debt in GOAL.md section 5: the N2784 proof runs headless on Linux here and waits for a Windows Godot run.', 'Maps.writeCache(Map) is CLEAN, verified FREE-check 6 steps at HEAD 7b7e326e (2026-12-15): java_method exact 0-hit (whitespace-normalized, `(` terminator, shorthand checked; Maps.next pair N2629 is ShuffleMode.next(Gamemode, Map), a different overload), decl+distinctive body pair 0-hit in ledger exact_exprs, registry 0 source_maps_write_cache_state symbols, planned test/register/proof files absent, GD symbol 0-hit, N2784 free. No twin-register needed. Generic lines already owned not re-quoted.', 'Frame: Stream descriptor: open cache file write(false, 8192), write_byte 0 version, write_int spawns, write_byte teams.size low byte, one write_byte per team id low byte in iterator order; try-with-resources closes also on throw, IOException propagates unwrapped. MAIN THREAD XÁC NHẬN frame khi cấp số 2026-12-15: loadInternalMap file descriptor; writeCache/readCache stream-descriptor (tiền lệ B1 N2778/B2 N2779/B3 N2780 C8-38); loadMap createMap descriptor + throw wrap nguyên văn; next arrays visited-order + Rand-result precomputed (không port Rand bit-exact, không đụng F5); Map.rules delegate, Map.rules(Rules) F2-adjacent KHÔNG slot -- recorded here and in deferred. (research C8-38 SLOT-B7)', 'Canonical-only slice: maps/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2781 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2784 bundle (Maps.loadInternalMap(String); Maps.writeCache(Map); Maps.readCache(Map); Maps.loadMap(Fi, boolean); Maps.ShuffleMode.next(Gamemode, Map, Seq<Map>...); Map.rules()) have their own register scripts and merge into the SAME N2784 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: SourceMapsState.gd, Maps.java:438 between queueNewPreview (412) and readCache (450). Canonical-only: maps/ has no /type/, no mirror.']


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
        'cache_file': a('String', '        try(DataOutputStream stream = new DataOutputStream(map.cacheFile().write(false, Streams.defaultBufferSize))){', 'Map.cacheFile() path descriptor.'),
        'spawns': a('int', '            stream.writeInt(map.spawns);', 'Map spawns count written as write_int.'),
        'teams': a('Array', '            stream.write(map.teams.size);', 'Team ids in IntSet iterator order; each written as low byte.'),
        'throws_at': a('String', '            stream.write(0);', 'Which descriptor step throws: open/write_version/write_spawns/write_teamsize/write_team, empty for success.'),
        'error': a('String', '            stream.write(0);', 'IOException descriptor propagated unwrapped.'),
    }
    method_outputs = {
        'ops': a('Array', '            stream.write(0);', 'Stream descriptor ops in Java order, close last.'),
        'bytes': a('Array', '            stream.write(0);', 'Byte values written before any throw, low-byte narrowed.'),
        'thrown': a('bool', '            stream.write(0);', 'True when a descriptor step throws.'),
        'error': a('String', '            stream.write(0);', 'Propagated IOException; empty on success.'),
        'completed': a('bool', '                stream.write(iter.next());', 'True when every team byte is written.'),
        'stream_closed': a('bool', '        try(DataOutputStream stream = new DataOutputStream(map.cacheFile().write(false, Streams.defaultBufferSize))){', 'Try-with-resources always closes once opened.'),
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
        ('N2784', OWNER, 'source_maps_write_cache_state', JAVA_FILE, 'mindustry.maps.Maps', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Maps.writeCache(Map) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Maps.writeCache(Map) state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2784', {})
    source_symbols.upsert_source_slice(GODOT, 'N2784', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.Maps'),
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
