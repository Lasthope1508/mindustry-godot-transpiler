"""Register MapObjectives.MapObjective.markers(ObjectiveMarker...) (N2680, bundled).

MapObjectives.MapObjective.markers(ObjectiveMarker...) (MapObjectives.java:269-272) is one of the six bundled
methods of N2680 (batch C8-40, C8-32 SLOT-B10, Tier B, CANONICAL-ONLY):
public MapObjective markers(ObjectiveMarker... markers){
    this.markers = markers;
    return this;
on `public static abstract class MapObjective implements Serializable{`
(MapObjectives.java). Frame (draft C8-32 SLOT-B10): markers is the varargs marker-descriptor Array (the live ObjectiveMarker objects are never carried into the frame); self_descriptor is the receiver objective descriptor. Java assigns the varargs array reference to the field and returns this; GD assigns the same Array (aliasing preserved, the N2679 setHash byte_hash precedent -- NOT duplicated) and returns the receiver descriptor as objective for chaining.

NOT a twin-register: java_method `MapObjectives.MapObjective.markers(ObjectiveMarker...)` is 0-hit in the ledger and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The generic `return this;` line is shared with earlier slices and the class line is decl-share with N2634/N2636/N2658 -- neither is a twin. The registry has 0 `source_map_objective_markers` symbols before this slice. No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/MapObjectives.java.

Bundled-slice note: this script registers ONLY MapObjectives.MapObjective.markers(ObjectiveMarker...). The other
five methods of N2680 (MapObjectives.MapObjective.child(MapObjective); MapObjectives.MapObjective.parent(MapObjective); MapObjectives.MapObjective.details(String); MapObjectives.MapObjective.flagsAdded(String...); MapObjectives.MapObjective.flagsRemoved(String...)) have their own register scripts
and merge into the SAME N2680 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: java_source is
game/MapObjectives.java (no /type/), so NO mirror contract is created
in the type JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
PROOF = '/root/C08MapObjectiveMarkersProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_map_objective_markers_state'
TESTS = ['test_c08_map_objective_markers_registration', 'test_all_c08_map_objective_markers_input_evidence_is_exact', 'test_map_objective_markers_state', 'test_reference_graph_and_actual_c08_map_objective_markers']
SLICE_SOURCES = ['core/src/mindustry/game/MapObjectives.java']
EXACT_EXPRS = ['        public MapObjective markers(ObjectiveMarker... markers){', '            this.markers = markers;', '            return this;', '    public static abstract class MapObjective implements Serializable{']
JAVA_METHOD = 'MapObjectives.MapObjective.markers(ObjectiveMarker...)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['MapObjectives.MapObjective.markers(ObjectiveMarker...) Windows Godot proof -- debt in GOAL.md section 5: the N2680 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapObjectives.MapObjective.markers(ObjectiveMarker...) is CLEAN, verified at HEAD bc5bbfe7: java_method `MapObjectives.MapObjective.markers(ObjectiveMarker...)` is 0-hit in the ledger (both the full inner-class form and the short MapObjective form) and every distinctive body line is 0-hit in ledger exact_exprs, so the decl+body pair is clean. The generic `return this;` line is shared with 13 earlier slices and the class line is decl-share with N2634/N2636/N2658 -- neither is a twin. The registry has 0 `source_map_objective_markers` symbols before this slice. No twin-register needed.', 'Frame (C8-32 SLOT-B10): markers is the varargs marker-descriptor Array (the live ObjectiveMarker objects are never carried into the frame); self_descriptor is the receiver objective descriptor. Java assigns the varargs array reference to the field and returns this; GD assigns the same Array (aliasing preserved, the N2679 setHash byte_hash precedent -- NOT duplicated) and returns the receiver descriptor as objective for chaining.', 'The varargs array is assigned by reference, not copied -- the proof pins aliasing (mutating the input Array after the call is visible in the result), order, duplicates, and the empty-markers case.', 'The other five methods of the N2680 bundle (MapObjectives.MapObjective.child(MapObjective); MapObjectives.MapObjective.parent(MapObjective); MapObjectives.MapObjective.details(String); MapObjectives.MapObjective.flagsAdded(String...); MapObjectives.MapObjective.flagsRemoved(String...)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY MapObjectives.MapObjective.markers(ObjectiveMarker...).', 'CANONICAL-ONLY bundle (java_source game/MapObjectives.java, no /type/): no mirror contract is created in the type JSONs for N2680. done() runs a logic script and stays excluded; text() was ported in N2638/N2647.']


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
        'markers': a('Array', '            this.markers = markers;', 'The varargs markers array assigned to the field (MapObjectives.java:269-270); the field defaults to an empty array (MapObjectives.java:186). Marker descriptors stand in for the live ObjectiveMarker objects.'),
        'self_descriptor': a('Variant', '            return this;', 'The receiver objective descriptor (this, MapObjectives.java:271), returned for chaining.'),
    }
    method_outputs = {
        'markers': a('Array', '            this.markers = markers;', 'The markers field after the call (MapObjectives.java:270): the assigned array itself, not a copy -- Java assigns the varargs array reference.'),
        'objective': a('Variant', '            return this;', 'The receiver objective descriptor (return this, MapObjectives.java:271), for chaining.'),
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
        ('N2680', OWNER, 'source_map_objective_markers', JAVA_FILE, 'mindustry.game.MapObjectives', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed MapObjectives.MapObjective.markers(ObjectiveMarker...) state from MapObjectives.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed MapObjectives.MapObjective.markers(ObjectiveMarker...) state from MapObjectives.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2680', {})
    source_symbols.upsert_source_slice(GODOT, 'N2680', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.MapObjectives'),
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
