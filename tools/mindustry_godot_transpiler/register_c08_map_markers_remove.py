"""MapMarkers.remove(int) register (N2693, bundled).

MapMarkers.remove(int) (core/src/mindustry/game/MapMarkers.java) is one of the five bundled
methods of N2693 (batch C8-43, C8-33 SLOT-B6, Tier B, CANONICAL-ONLY).
Frame (draft C8-33 SLOT-B6): map Dictionary id -> marker Dictionary {token, array_index} plus all Array of the same marker Dictionaries; map entry removed before all.remove, arc Seq is unordered so the last element swaps into the hole and only that swapped element gets its array_index fixed (bug-faithful).

NOT a twin-register: java_method `MapMarkers.remove(int)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs (generic clear/update declarations and the class line are decl-share with other methods, not twins), so the decl+body pair is clean. The registry has 0 `source_map_markers_remove_state` symbols before this slice. No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/MapMarkers.java.

Bundled-slice note: this script registers ONLY MapMarkers.remove(int). The other
four methods of N2693 (MapMarkers.add(int, ObjectiveMarker); AttackIndicators.add(int, int); AttackIndicators.clear(); AttackIndicators.update()) have their own register scripts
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
PROOF = '/root/C08MapMarkersRemoveProof'
OWNER = 'SourceMapObjectivesState.source_map_markers_remove_state'
TESTS = ['test_c08_map_markers_remove_registration', 'test_all_c08_map_markers_remove_input_evidence_is_exact', 'test_map_markers_remove_state', 'test_reference_graph_and_actual_c08_map_markers_remove']
SLICE_SOURCES = ['core/src/mindustry/game/MapMarkers.java']
EXACT_EXPRS = ['public class MapMarkers implements Iterable<ObjectiveMarker>{', '    public void remove(int id){', '        var prev = map.remove(id);', '        if(prev != null){', '            if(all.size > prev.arrayIndex + 1){ //there needs to be something above the index to replace it with', '                all.remove(prev.arrayIndex);', '                //update its index', '                all.get(prev.arrayIndex).arrayIndex = prev.arrayIndex;', '            }else{', '                //no sense updating the index of the replaced element when it was not replaced']
JAVA_METHOD = 'MapMarkers.remove(int)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['MapMarkers.remove(int) Windows Godot proof -- debt in GOAL.md section 5: the N2693 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapMarkers.remove(int) is CLEAN, verified at HEAD c525235e: java_method `MapMarkers.remove(int)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs (generic clear/update declarations and the class line are decl-share with other methods, not twins), so the decl+body pair is clean. The registry has 0 `source_map_markers_remove_state` symbols before this slice. No twin-register needed.', 'Frame (C8-33 SLOT-B6): map Dictionary id -> marker Dictionary {token, array_index} plus all Array of the same marker Dictionaries; map entry removed before all.remove, arc Seq is unordered so the last element swaps into the hole and only that swapped element gets its array_index fixed (bug-faithful).', 'The other four methods of the N2693 bundle (MapMarkers.add(int, ObjectiveMarker); AttackIndicators.add(int, int); AttackIndicators.clear(); AttackIndicators.update()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY MapMarkers.remove(int).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2693.']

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
        'id': a('int', '    public void remove(int id){', 'Marker unique ID key into the map frame.'),
        'map': a('Dictionary', '        var prev = map.remove(id);', 'IntMap frame id -> marker Dictionary; mutated in place.'),
        'all': a('Array', '                all.remove(prev.arrayIndex);', 'Seq frame of marker Dictionaries in array order; mutated in place.'),
    }
    method_outputs = {
        'map': a('Dictionary', '        var prev = map.remove(id);', 'Same map Dictionary with the entry removed.'),
        'all': a('Array', '                all.get(prev.arrayIndex).arrayIndex = prev.arrayIndex;', 'Same all Array with the last element swapped into the hole.'),
        'error': a('String', '                all.remove(prev.arrayIndex);', 'Empty, or the Seq.remove out-of-bounds text when prev array_index is stale.'),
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
        ('N2693', OWNER, 'source_map_markers_remove', JAVA_FILE, 'mindustry.game.MapMarkers', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapMarkers.remove(int) state from MapMarkers.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapMarkers.remove(int) state from MapMarkers.java.'))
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
