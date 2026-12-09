"""Register Maps.ShuffleMode.valid(Gamemode, Map) (N2651, bundled).

Maps.ShuffleMode.valid(Gamemode, Map) (Maps.java:513-518) is one of the thirteen bundled misc accessors of N2651 (batch C8-35 SLOT-A2, Tier A):
        private static boolean valid(Gamemode mode, Map map){
            boolean pvp = !map.custom && Structs.contains(pvpMaps, map.file.nameWithoutExtension());
            if(mode == Gamemode.survival || mode == Gamemode.attack || mode == Gamemode.sandbox) return !pvp;
            if(mode == Gamemode.pvp) return map.custom || pvp;
            return true;
        }
on the inner enum `public enum ShuffleMode implements MapProvider` (Maps.java:493) of `public class Maps` (Maps.java:30). Frame: the mode name, the map custom flag, the map file name and the pvp map list are all precomputed; GD only runs the bool logic. New GD home: SourceMapsState.gd (between byName and ShuffleMode.next in Java order). B5's Map.compareTo depends on this -- order A2 before B5 is satisfied.

The slice is CLEAN -- no twin-register: main
thread verified at HEAD e4e9ecb9 (2026-12-09)
that the java_method is 0-hit in the ledger
(whitespace-normalized), the decl+return pair
is 0-hit in every slice's exact_exprs, the
registry has 0 `source_maps_shuffle_mode_valid_state` symbols and the GD
symbol is 0-hit before this slice.

Bundled-slice note: this script registers ONLY
Maps.ShuffleMode.valid(Gamemode, Map). The other twelve methods of the
bundle have their own register scripts and
merge into the SAME N2651 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/maps/Maps.java'
PROOF = '/root/C08MapsShuffleModeValidProof'
OWNER = 'SourceMapsState.source_maps_shuffle_mode_valid_state'
TESTS = ['test_c08_maps_shuffle_mode_valid_registration', 'test_all_c08_maps_shuffle_mode_valid_input_evidence_is_exact', 'test_maps_shuffle_mode_valid_state', 'test_reference_graph_and_actual_c08_maps_shuffle_mode_valid']
# The slice sources the N2651 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/maps/Maps.java',
]
DECL = '        private static boolean valid(Gamemode mode, Map map){'
FORMULA = '            if(mode == Gamemode.pvp) return map.custom || pvp;'
EXACT_EXPRS = ['        private static boolean valid(Gamemode mode, Map map){', '            boolean pvp = !map.custom && Structs.contains(pvpMaps, map.file.nameWithoutExtension());', '            if(mode == Gamemode.survival || mode == Gamemode.attack || mode == Gamemode.sandbox) return !pvp;', '            if(mode == Gamemode.pvp) return map.custom || pvp;', '            return true;', '    public enum ShuffleMode implements MapProvider{']
JAVA_METHOD = 'Maps.ShuffleMode.valid(Gamemode, Map)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = ['Maps.ShuffleMode.valid(Gamemode, Map) Windows Godot proof -- debt in GOAL.md section 5: the N2651 proof runs headless on Linux here and waits for a Windows Godot run.', 'Maps.ShuffleMode.valid(Gamemode, Map) is CLEAN, verified by the main thread (2026-12-09, HEAD e4e9ecb9): java_method 0-hit (whitespace-normalized), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_maps_shuffle_mode_valid_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed.', 'Frame (C8-30 SLOT-A2): GD receives `mode_name` (Gamemode enum name), `map_custom`, `map_file_name` (nameWithoutExtension) and `pvp_maps` precomputed; pvp is `not map_custom and pvp_maps.has(map_file_name)` (Maps.java:514); survival/attack/sandbox return `not pvp`, pvp returns `map_custom or pvp`, any other mode returns true (Maps.java:515-517).', 'Bundled-slice note: this script registers ONLY Maps.ShuffleMode.valid(Gamemode, Map). The other twelve methods of the bundle have their own register scripts and merge into the SAME N2651 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.', 'NOT Gamemode.valid(Map) (Gamemode.java:74-76, a validator-lambda delegate) and NOT ShuffleMode.next (ported N2629): valid is the private static bool predicate the next/3 shuffle uses as a filter.']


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
        'mode_name': a('String', '            if(mode == Gamemode.survival || mode == Gamemode.attack || mode == Gamemode.sandbox) return !pvp;', 'The Gamemode enum name (Maps.java:515-517), precomputed; GD compares names, not live enum values.'),
        'map_custom': a('bool', '            boolean pvp = !map.custom && Structs.contains(pvpMaps, map.file.nameWithoutExtension());', 'The `map.custom` field (Maps.java:514), precomputed.'),
        'map_file_name': a('String', '            boolean pvp = !map.custom && Structs.contains(pvpMaps, map.file.nameWithoutExtension());', 'The `map.file.nameWithoutExtension()` value (Maps.java:514), precomputed.'),
        'pvp_maps': a('Array', '            boolean pvp = !map.custom && Structs.contains(pvpMaps, map.file.nameWithoutExtension());', 'The `pvpMaps` name list (Maps.java:514), precomputed as an Array of Strings.'),
    }
    method_outputs = {
        'valid': a('bool', '            if(mode == Gamemode.pvp) return map.custom || pvp;', 'Whether the map is valid for the mode (Maps.java:513-518): survival/attack/sandbox accept non-pvp maps, pvp accepts custom or pvp maps, any other mode accepts everything.'),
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
        ('N2651', OWNER, 'source_maps_shuffle_mode_valid_state', JAVA_FILE, 'mindustry.maps.Maps$ShuffleMode', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Maps.ShuffleMode.valid(Gamemode, Map) state from core/src/mindustry/maps/Maps.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Maps.ShuffleMode.valid(Gamemode, Map) state from core/src/mindustry/maps/Maps.java.'))
        all_names.extend(names)

    # The N2651 ledger entry is shared by the thirteen bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2651', {})
    source_symbols.upsert_source_slice(GODOT, 'N2651', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.Maps$ShuffleMode'),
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
