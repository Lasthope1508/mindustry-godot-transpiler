"""MapObjectives.registerMarker(Prov<? extends ObjectiveMarker>...) register (N2706, bundled).

MapObjectives.registerMarker(Prov<? extends ObjectiveMarker>...) is one of the six bundled MapObjectives registry + flatten methods of N2706 (batch C8-46, C8-34 SLOT-B8, Tier B, canonical-only).
Frame (draft C8-34 SLOT-B8): provider simple-name descriptors plus current allMarkerTypes, allMarkerTypeNames and markerNameToType; GD appends, derives name by removing every Marker substring, puts both name and camelize(name) into the map, and returns ordered classTag pairs without porting JsonIO.

NOT a twin-register: java_method `MapObjectives.registerMarker(Prov<? extends ObjectiveMarker>...)` is 0-hit in the ledger and the distinctive decl/body lines are 0-hit in ledger exact_exprs (main-thread FREE-check plus body-literal check at HEAD 67514dca). One slice source for the method itself: core/src/mindustry/game/MapObjectives.java. clear() is deliberately excluded from this bundle (twin-risk N1613/N900).

Bundled-slice note: this script registers ONLY MapObjectives.registerMarker(Prov<? extends ObjectiveMarker>...). The other five methods of N2706 (MapObjectives.registerObjective(Prov<? extends MapObjective>...), MapObjectives.registerLegacyMarker(String, Prov<? extends ObjectiveMarker>), MapObjectives.add(MapObjective...), MapObjectives.flatten(MapObjective), MapObjectives.eachRunning(Cons<MapObjective>)) have their own register scripts and merge into the SAME N2706 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. Canonical-only: java_source game/MapObjectives.java has no /type/, so no type mirror contract.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
JAVA_CLASS = 'mindustry.game.MapObjectives'
PROOF = '/root/C08MapObjectivesRegisterMarkerProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_register_marker_state'
PREFIX = 'source_map_objectives_register_marker'
TESTS = ['test_c08_map_objectives_register_marker_registration', 'test_all_c08_map_objectives_register_marker_input_evidence_is_exact', 'test_map_objectives_register_marker_state', 'test_reference_graph_and_actual_c08_map_objectives_register_marker']
SLICE_SOURCES = ['core/src/mindustry/game/MapObjectives.java']
EXACT_EXPRS = ['    public static void registerMarker(Prov<? extends ObjectiveMarker>... providers){', '            allMarkerTypes.add(prov);', '            Class<? extends ObjectiveMarker> type = prov.get().getClass();', '            String name = type.getSimpleName().replace("Marker", "");', '            allMarkerTypeNames.add(Strings.camelize(name));', '            markerNameToType.put(name, prov);', '            markerNameToType.put(Strings.camelize(name), prov);', '            JsonIO.classTag(Strings.camelize(name), type);', '            JsonIO.classTag(name, type);']
JAVA_METHOD = 'MapObjectives.registerMarker(Prov<? extends ObjectiveMarker>...)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['MapObjectives.registerMarker(Prov<? extends ObjectiveMarker>...) Windows Godot proof -- debt in GOAL.md section 5: the N2706 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapObjectives.registerMarker(Prov<? extends ObjectiveMarker>...) is CLEAN, verified at HEAD 67514dca: java_method `MapObjectives.registerMarker(Prov<? extends ObjectiveMarker>...)` is 0-hit in the ledger (whitespace-normalized), the distinctive decl/body lines are 0-hit in ledger exact_exprs, and the registry has 0 `source_map_objectives_register_marker` symbols before this slice. No twin-register needed. clear() is deliberately NOT in this bundle (twin-risk N1613/N900 per draft C8-34 SLOT-B8).', 'Frame (C8-34 SLOT-B8): provider simple-name descriptors plus current allMarkerTypes, allMarkerTypeNames and markerNameToType; GD appends, derives name by removing every Marker substring, puts both name and camelize(name) into the map, and returns ordered classTag pairs without porting JsonIO. GD returns the result in the Dictionary envelope and never mutates frame inputs.', 'TRAP: duplicate registration appends to both lists again while the name map entries are overwritten; allMarkerTypeNames holds camelize(name), not name.', 'The other five methods of the N2706 bundle (MapObjectives.registerObjective(Prov<? extends MapObjective>...), MapObjectives.registerLegacyMarker(String, Prov<? extends ObjectiveMarker>), MapObjectives.add(MapObjective...), MapObjectives.flatten(MapObjective), MapObjectives.eachRunning(Cons<MapObjective>)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY MapObjectives.registerMarker(Prov<? extends ObjectiveMarker>...).', 'Canonical-only bundle: java_source is game/MapObjectives.java (no /type/), so no type mirror contract is created for N2706.']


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
        'providers': a('Array', '    public static void registerMarker(Prov<? extends ObjectiveMarker>... providers){', 'Provider class simple-name descriptors, in varargs order.'),
        'all_marker_types': a('Array', '            allMarkerTypes.add(prov);', 'Current allMarkerTypes simple-name list.'),
        'all_marker_type_names': a('Array', '            allMarkerTypeNames.add(Strings.camelize(name));', 'Current allMarkerTypeNames list.'),
        'marker_name_to_type': a('Dictionary', '            markerNameToType.put(name, prov);', 'Current markerNameToType map (name to provider simple name).'),
    }
    method_outputs = {
        'all_marker_types': a('Array', '            allMarkerTypes.add(prov);', 'allMarkerTypes after appending every provider.'),
        'all_marker_type_names': a('Array', '            allMarkerTypeNames.add(Strings.camelize(name));', 'allMarkerTypeNames after appending camelize(name) per provider.'),
        'marker_name_to_type': a('Dictionary', '            markerNameToType.put(Strings.camelize(name), prov);', 'markerNameToType after putting name and camelize(name) per provider.'),
        'class_tags': a('Array', '            JsonIO.classTag(Strings.camelize(name), type);', 'Ordered [tag, simple_name] JsonIO.classTag pairs: camelize(name) then name, per provider.'),
        'derived_names': a('Array', '            String name = type.getSimpleName().replace("Marker", "");', 'Derived name per provider (every Marker substring removed).'),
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
        ('N2706', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ' + JAVA_METHOD + ' state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2706', {})
    source_symbols.upsert_source_slice(GODOT, 'N2706', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), JAVA_CLASS),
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
