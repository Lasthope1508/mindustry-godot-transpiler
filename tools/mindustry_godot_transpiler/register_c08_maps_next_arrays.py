"""Maps.ShuffleMode.next(Gamemode, Map, Seq<Map>...) (N2784, bundled).

Maps.ShuffleMode.next(Gamemode, Map, Seq<Map>...) is one of the six methods of N2784
(research C8-38 SLOT-B7, Tier B, canonical-only --
maps/ has no /type/, nothing mirrors into the type
JSONs).

MAIN THREAD XÁC NHẬN frame khi cấp số 2026-12-15: loadInternalMap file descriptor; writeCache/readCache stream-descriptor (tiền lệ B1 N2778/B2 N2779/B3 N2780 C8-38); loadMap createMap descriptor + throw wrap nguyên văn; next arrays visited-order + Rand-result precomputed (không port Rand bit-exact, không đụng F5); Map.rules delegate, Map.rules(Rules) F2-adjacent KHÔNG slot -- recorded here and in deferred. (research C8-38 SLOT-B7)

Frame: Visited-order + Rand-result precomputed: GD flattens the arrays in order, walks the precomputed shuffled order, first entry with (entry != prev or size == 1) and valid(mode, entry) computed in GD wins; null when none. Shuffle itself never modeled, no Rand port (F5 untouched). Distinct overload from ShuffleMode.next(Gamemode, Map) N2629.

GD home: SourceMapsState.gd, Maps.java:506 between loadMap (477) and ShuffleMode.valid (513).

The slice is CLEAN -- no twin-register: FREE-check
6 steps at HEAD 7b7e326e (2026-12-15) verified the
java_method exact 0-hit in the ledger
(whitespace-normalized, `(` terminator, shorthand
forms checked), the decl+body pair 0-hit in
every slice's exact_exprs, the registry has 0
`source_maps_next_arrays_state` symbols, planned files absent,
and the GD symbol 0-hit before this slice. Generic
lines already owned not re-quoted.

Bundled-slice note: this script registers ONLY
Maps.ShuffleMode.next(Gamemode, Map, Seq<Map>...). The other methods of the bundle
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
PROOF = '/root/C08MapsNextArraysProof'
OWNER = 'SourceMapsState.source_maps_next_arrays_state'
TESTS = ['test_c08_maps_next_arrays_registration', 'test_all_c08_maps_next_arrays_input_evidence_is_exact', 'test_maps_next_arrays_state', 'test_reference_graph_and_actual_c08_maps_next_arrays']
SLICE_SOURCES = [
    'core/src/mindustry/maps/Maps.java',
]
EXACT_EXPRS = ['        private static Map next(Gamemode mode, Map prev, Seq<Map>... mapArray){', '            Seq<Map> maps = Seq.withArrays((Object[])mapArray);', '            maps.shuffle();', '            return maps.find(m -> (m != prev || maps.size == 1) && valid(mode, m));']
JAVA_METHOD = 'Maps.ShuffleMode.next(Gamemode, Map, Seq<Map>...)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
# Exactly 6 entries.
DEFERRED = ['Maps.ShuffleMode.next(Gamemode, Map, Seq<Map>...) Windows Godot proof -- debt in GOAL.md section 5: the N2784 proof runs headless on Linux here and waits for a Windows Godot run.', 'Maps.ShuffleMode.next(Gamemode, Map, Seq<Map>...) is CLEAN, verified FREE-check 6 steps at HEAD 7b7e326e (2026-12-15): java_method exact 0-hit (whitespace-normalized, `(` terminator, shorthand checked; Maps.next pair N2629 is ShuffleMode.next(Gamemode, Map), a different overload), decl+distinctive body pair 0-hit in ledger exact_exprs, registry 0 source_maps_next_arrays_state symbols, planned test/register/proof files absent, GD symbol 0-hit, N2784 free. No twin-register needed. Generic lines already owned not re-quoted.', 'Frame: Visited-order + Rand-result precomputed: GD flattens the arrays in order, walks the precomputed shuffled order, first entry with (entry != prev or size == 1) and valid(mode, entry) computed in GD wins; null when none. Shuffle itself never modeled, no Rand port (F5 untouched). Distinct overload from ShuffleMode.next(Gamemode, Map) N2629. MAIN THREAD XÁC NHẬN frame khi cấp số 2026-12-15: loadInternalMap file descriptor; writeCache/readCache stream-descriptor (tiền lệ B1 N2778/B2 N2779/B3 N2780 C8-38); loadMap createMap descriptor + throw wrap nguyên văn; next arrays visited-order + Rand-result precomputed (không port Rand bit-exact, không đụng F5); Map.rules delegate, Map.rules(Rules) F2-adjacent KHÔNG slot -- recorded here and in deferred. (research C8-38 SLOT-B7)', 'Canonical-only slice: maps/ has no /type/ segment, so nothing mirrors into the type JSONs (the N2781 precedent).', "Bundled-slice note: this script registers ONLY its own method. The other methods of the N2784 bundle (Maps.loadInternalMap(String); Maps.writeCache(Map); Maps.readCache(Map); Maps.loadMap(Fi, boolean); Maps.ShuffleMode.next(Gamemode, Map, Seq<Map>...); Map.rules()) have their own register scripts and merge into the SAME N2784 ledger entry (combined java_method / godot_owner / runtime_proof joined with '; ', the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.", 'GD home: SourceMapsState.gd, Maps.java:506 between loadMap (477) and ShuffleMode.valid (513). Canonical-only: maps/ has no /type/, no mirror.']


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
        'mode': a('String', '        private static Map next(Gamemode mode, Map prev, Seq<Map>... mapArray){', 'Gamemode name descriptor.'),
        'prev': a('Variant', '            return maps.find(m -> (m != prev || maps.size == 1) && valid(mode, m));', 'Previous map descriptor by identity, or null.'),
        'map_arrays': a('Array', '            Seq<Map> maps = Seq.withArrays((Object[])mapArray);', 'Arrays of map entry descriptors flattened in order.'),
        'shuffled': a('Array', '            maps.shuffle();', 'Precomputed shuffle result, same entry objects.'),
        'pvp_maps': a('Array', '            return maps.find(m -> (m != prev || maps.size == 1) && valid(mode, m));', 'pvpMaps name list for the valid check.'),
    }
    method_outputs = {
        'next': a('Variant', '            return maps.find(m -> (m != prev || maps.size == 1) && valid(mode, m));', 'First matching entry by identity; null when none.'),
        'flattened': a('Array', '            Seq<Map> maps = Seq.withArrays((Object[])mapArray);', 'Flattened entry names in array order.'),
        'visited': a('Array', '            return maps.find(m -> (m != prev || maps.size == 1) && valid(mode, m));', 'Entry names examined in shuffled order until the find stops.'),
        'size': a('int', '            return maps.find(m -> (m != prev || maps.size == 1) && valid(mode, m));', 'Flattened size used by the size == 1 exception.'),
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
        ('N2784', OWNER, 'source_maps_next_arrays_state', JAVA_FILE, 'mindustry.maps.Maps', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Maps.ShuffleMode.next(Gamemode, Map, Seq<Map>...) state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Maps.ShuffleMode.next(Gamemode, Map, Seq<Map>...) state.'))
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
