"""Register Maps.getNextMap(Gamemode, Map) (N2679, bundled).

Maps.getNextMap(Gamemode, Map) (Maps.java:74-83) is one of the six bundled
methods of N2679 (batch C8-40, C8-32 SLOT-B9, Tier B, CANONICAL-ONLY):
    public @Nullable Map getNextMap(Gamemode mode, @Nullable Map previous){
        if(nextMapOverride != null){
            Map next = nextMapOverride;
            nextMapOverride = null;
            return next;
        }

        if(shuffler != null) return shuffler.next(mode, previous);
        return shuffleMode.next(mode, previous);
    }
on `public class Maps{`
(Maps.java). Frame (draft C8-32 SLOT-B9): next_map_override is the precomputed nextMapOverride field (a map descriptor String or null); shuffler_present is the shuffler != null bool; shuffler_next and shuffle_mode_next are the precomputed MapProvider.next(mode, previous) results for the shuffler and the shuffleMode (each a map descriptor or null -- the shuffle itself is random/live and never modeled, the N2629 ShuffleMode.next precedent). The override-clear side effect is modeled in the return state: next_map_override always reads null after the call. The live Maps, Gamemode and Map are never carried into the frame.

NOT a twin-register: java_method `Maps.getNextMap(Gamemode, Map)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_maps_get_next_map_state` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. One slice source
for the method itself: core/src/mindustry/maps/Maps.java.

Bundled-slice note: this script registers ONLY Maps.getNextMap(Gamemode, Map). The other
five methods of N2679 (NetServer.isWaitingForPlayers(), Mods.orderedMods(), DataAsset.setHash(byte[]), DataAsset.setPath(String), Renderer.clampScale()) have their own register scripts
and merge into the SAME N2679 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/Maps.java'
PROOF = '/root/C08MapsGetNextMapProof'
OWNER = 'SourceMapsState.source_maps_get_next_map_state'
TESTS = ['test_c08_maps_get_next_map_registration', 'test_all_c08_maps_get_next_map_input_evidence_is_exact', 'test_maps_get_next_map_state', 'test_reference_graph_and_actual_c08_maps_get_next_map']
SLICE_SOURCES = ['core/src/mindustry/maps/Maps.java']
EXACT_EXPRS = ['    public @Nullable Map getNextMap(Gamemode mode, @Nullable Map previous){', '        if(nextMapOverride != null){', '            Map next = nextMapOverride;', '            nextMapOverride = null;', '            return next;', '        if(shuffler != null) return shuffler.next(mode, previous);', '        return shuffleMode.next(mode, previous);', 'public class Maps{']
JAVA_METHOD = 'Maps.getNextMap(Gamemode, Map)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Maps.getNextMap(Gamemode, Map) Windows Godot proof -- debt in GOAL.md section 5: the N2679 proof runs headless on Linux here and waits for a Windows Godot run.', 'Maps.getNextMap(Gamemode, Map) is CLEAN, verified at HEAD 6ead9a88: java_method `Maps.getNextMap(Gamemode, Map)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry has 0 `source_maps_get_next_map_state` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B9): next_map_override is the precomputed nextMapOverride field (a map descriptor String or null); shuffler_present is the shuffler != null bool; shuffler_next and shuffle_mode_next are the precomputed MapProvider.next(mode, previous) results for the shuffler and the shuffleMode (each a map descriptor or null -- the shuffle itself is random/live and never modeled, the N2629 ShuffleMode.next precedent). The override-clear side effect is modeled in the return state: next_map_override always reads null after the call. The live Maps, Gamemode and Map are never carried into the frame.', 'Maps.getNextMap override branch wins over both providers and clears nextMapOverride -- the proof pins the clear in the return state; a null provider result is a legal return (the server should be stopped).', 'The other five methods of the N2679 bundle (NetServer.isWaitingForPlayers(), Mods.orderedMods(), DataAsset.setHash(byte[]), DataAsset.setPath(String), Renderer.clampScale()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Maps.getNextMap(Gamemode, Map).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2679.']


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
        'next_map_override': a('Variant', '        if(nextMapOverride != null){', 'The precomputed nextMapOverride field (Maps.java:75): a map descriptor String, or null when no override is set.'),
        'shuffler_present': a('bool', '        if(shuffler != null) return shuffler.next(mode, previous);', 'The shuffler != null bool (Maps.java:81): whether a custom MapProvider was set via setMapProvider.'),
        'shuffler_next': a('Variant', '        if(shuffler != null) return shuffler.next(mode, previous);', 'The precomputed shuffler.next(mode, previous) result (Maps.java:81): a map descriptor or null. The provider shuffle is never modeled in GD.'),
        'shuffle_mode_next': a('Variant', '        return shuffleMode.next(mode, previous);', 'The precomputed shuffleMode.next(mode, previous) result (Maps.java:82): a map descriptor or null. The shuffle itself is never modeled in GD.'),
    }
    method_outputs = {
        'next_map': a('Variant', '        return shuffleMode.next(mode, previous);', 'The next map descriptor (Maps.java:74-83), or null when the provider returned null.'),
        'next_map_override': a('Variant', '            nextMapOverride = null;', 'The nextMapOverride field after the call (Maps.java:77): always null -- the override branch clears it, and it was already null on the provider branches.'),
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
        ('N2679', OWNER, 'source_maps_get_next_map', JAVA_FILE, 'mindustry.maps.Maps', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Maps.getNextMap(Gamemode, Map) state from Maps.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Maps.getNextMap(Gamemode, Map) state from Maps.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2679', {})
    source_symbols.upsert_source_slice(GODOT, 'N2679', dict(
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
