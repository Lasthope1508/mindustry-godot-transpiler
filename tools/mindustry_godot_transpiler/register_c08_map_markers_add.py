"""MapMarkers.add(int, ObjectiveMarker) register (N2693, bundled).

MapMarkers.add(int, ObjectiveMarker) (core/src/mindustry/game/MapMarkers.java) is one of the five bundled
methods of N2693 (batch C8-43, C8-33 SLOT-B6, Tier B, CANONICAL-ONLY).
Frame (draft C8-33 SLOT-B6): map Dictionary id -> marker Dictionary {token, array_index} plus all Array of the same marker Dictionaries; mutation is in place as in Java, map updated before all.set so an out-of-bounds prev array_index reports the Seq.set error text with the map already replaced.

NOT a twin-register: java_method `MapMarkers.add(int, ObjectiveMarker)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs (generic clear/update declarations and the class line are decl-share with other methods, not twins), so the decl+body pair is clean. The registry has 0 `source_map_markers_add_state` symbols before this slice. No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/MapMarkers.java.

Bundled-slice note: this script registers ONLY MapMarkers.add(int, ObjectiveMarker). The other
four methods of N2693 (MapMarkers.remove(int); AttackIndicators.add(int, int); AttackIndicators.clear(); AttackIndicators.update()) have their own register scripts
and merge into the SAME N2693 ledger entry (combined java_method /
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
JAVA_FILE = 'core/src/mindustry/game/MapMarkers.java'
PROOF = '/root/C08MapMarkersAddProof'
OWNER = 'SourceMapObjectivesState.source_map_markers_add_state'
TESTS = ['test_c08_map_markers_add_registration', 'test_all_c08_map_markers_add_input_evidence_is_exact', 'test_map_markers_add_state', 'test_reference_graph_and_actual_c08_map_markers_add']
SLICE_SOURCES = ['core/src/mindustry/game/MapMarkers.java']
EXACT_EXPRS = ['public class MapMarkers implements Iterable<ObjectiveMarker>{', '    public void add(int id, ObjectiveMarker marker){', '        if(marker == null) return;', '        var prev = map.put(id, marker);', '        if(prev != null){', '            all.set(prev.arrayIndex, marker);', '            marker.arrayIndex = prev.arrayIndex;', '        }else{', '            all.add(marker);', '            marker.arrayIndex = all.size - 1;']
JAVA_METHOD = 'MapMarkers.add(int, ObjectiveMarker)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['MapMarkers.add(int, ObjectiveMarker) Windows Godot proof -- debt in GOAL.md section 5: the N2693 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapMarkers.add(int, ObjectiveMarker) is CLEAN, verified at HEAD c525235e: java_method `MapMarkers.add(int, ObjectiveMarker)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs (generic clear/update declarations and the class line are decl-share with other methods, not twins), so the decl+body pair is clean. The registry has 0 `source_map_markers_add_state` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B6): map Dictionary id -> marker Dictionary {token, array_index} plus all Array of the same marker Dictionaries; mutation is in place as in Java, map updated before all.set so an out-of-bounds prev array_index reports the Seq.set error text with the map already replaced.', 'The other four methods of the N2693 bundle (MapMarkers.remove(int); AttackIndicators.add(int, int); AttackIndicators.clear(); AttackIndicators.update()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY MapMarkers.add(int, ObjectiveMarker).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2693.']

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
        'id': a('int', '    public void add(int id, ObjectiveMarker marker){', 'Marker unique ID key into the map frame.'),
        'marker': a('Variant', '        if(marker == null) return;', 'Marker Dictionary {token, array_index}, or null for the Java null no-op.'),
        'map': a('Dictionary', '        var prev = map.put(id, marker);', 'IntMap frame id -> marker Dictionary; mutated in place.'),
        'all': a('Array', '            all.add(marker);', 'Seq frame of marker Dictionaries in array order; mutated in place.'),
    }
    method_outputs = {
        'map': a('Dictionary', '        var prev = map.put(id, marker);', 'Same map Dictionary, updated in place.'),
        'all': a('Array', '            all.set(prev.arrayIndex, marker);', 'Same all Array, replaced or appended in place.'),
        'marker': a('Variant', '            marker.arrayIndex = all.size - 1;', 'The marker Dictionary with its array_index set, or null.'),
        'error': a('String', '            all.set(prev.arrayIndex, marker);', 'Empty, or the Seq.set out-of-bounds text when prev array_index is stale.'),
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
        ('N2693', OWNER, 'source_map_markers_add', JAVA_FILE, 'mindustry.game.MapMarkers', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapMarkers.add(int, ObjectiveMarker) state from MapMarkers.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapMarkers.add(int, ObjectiveMarker) state from MapMarkers.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2693', {})
    source_symbols.upsert_source_slice(GODOT, 'N2693', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.MapMarkers'),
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
