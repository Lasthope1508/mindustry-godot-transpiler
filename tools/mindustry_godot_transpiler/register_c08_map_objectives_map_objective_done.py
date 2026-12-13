"""MapObjectives.MapObjective.done() register (N2741, bundled).

MapObjectives.MapObjective.done() (core/src/mindustry/game/MapObjectives.java) is one of the six bundled methods of N2741
(batch C8-53 slice 1/5, research C8-36 SLOT-B6, Tier B, CANONICAL-ONLY).
Frame: objectiveFlags set descriptor as an ordered Array; GD removes flags_removed then adds flags_added (set semantics, Java order), sets completed, and returns the runLogicScript call descriptor with the completion logic code (null included).

NOT a twin-register: java_method `MapObjectives.MapObjective.done()` is 0-hit in the ledger (exact,
shorthand and raw-type forms) and every distinctive body line is 0-hit as a
full exact_expr line and as a substring, so the decl+body pair is clean; only
generic shared lines exist (the write(Json) decl shared with other writers and
the all.iterator() return shared with MapMarkers.iterator() N2740, different
decl). The registry has 0 `source_map_objectives_map_objective_done_state` symbols before this slice.
MapObjectives.clear() is NOT in this bundle (twin-risk via N1613/N900) and
eachRunning(Cons) stays with N2706; only the Boolf+Cons overload is taken.

Bundled-slice note: this script registers ONLY MapObjectives.MapObjective.done(). The other
methods of N2741 have their own register scripts and merge into the SAME
N2741 ledger entry (combined java_method / godot_owner / runtime_proof
joined with "; ", the N1800/N1999 precedent); the merge is idempotent and
order preserving, so the scripts run in draft order. CANONICAL-ONLY: no
java_source is under /type/, so NO mirror contract is created in the type
JSONs for this bundle. Stem follows the SourceMapObjectivesState home
convention (source_ prefix, _state suffix), not the bare draft stem.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/MapObjectives.java'
JAVA_CLASS = 'mindustry.game.MapObjectives.MapObjective'
PROOF = '/root/C08MapObjectivesMapObjectiveDoneProof'
OWNER = 'SourceMapObjectivesState.source_map_objectives_map_objective_done_state'
PREFIX = 'source_map_objectives_map_objective_done_state'
TESTS = ['test_c08_map_objectives_map_objective_done_registration', 'test_all_c08_map_objectives_map_objective_done_input_evidence_is_exact', 'test_map_objectives_map_objective_done_state', 'test_reference_graph_and_actual_c08_map_objectives_map_objective_done']
SLICE_SOURCES = ['core/src/mindustry/game/MapObjectives.java']
EXACT_EXPRS = ['        public void done(){', '            state.rules.objectiveFlags.removeAll(flagsRemoved);', '            state.rules.objectiveFlags.addAll(flagsAdded);', '            completed = true;', '            LExecutor.runLogicScript(completionLogicCode);']
JAVA_METHOD = 'MapObjectives.MapObjective.done()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['MapObjectives.MapObjective.done() Windows Godot proof -- debt in GOAL.md section 5: the N2741 proof runs headless on Linux here and waits for a Windows Godot run.', 'MapObjectives.MapObjective.done() is CLEAN, verified at HEAD 6e139902: java_method exact/shorthand/raw-type 0-hit in the ledger and every distinctive body line 0-hit as a full exact_expr line and as a substring, so the decl+body pair is clean. Registry stem source_map_objectives_map_objective_done_state 0-hit before this slice. No twin-register needed.', 'Frame: objectiveFlags set descriptor as an ordered Array; GD removes flags_removed then adds flags_added (set semantics, Java order), sets completed, and returns the runLogicScript call descriptor with the completion logic code (null included). (research C8-36 SLOT-B6 descriptor-frame).', 'The other methods of the N2741 bundle (MapObjectives.TextureHolder.write(Json), MapObjectives.each(Cons<? super MapObjective>), MapObjectives.iterator(), MapObjectives.eachRunning(Boolf<? super MapObjective>, Cons<T>), MapObjectives.MapObjective.done(), MapObjectives.ObjectiveMarker.write(Json)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY MapObjectives.MapObjective.done(). MapObjectives.clear() is excluded (twin-risk via N1613/N900, conditional) and eachRunning(Cons) stays with N2706.', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2741.', 'Stem source_map_objectives_map_objective_done_state follows the SourceMapObjectivesState home convention (source_ prefix, _state suffix), not the bare draft stem.']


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
        'flags': a('Array', '            state.rules.objectiveFlags.removeAll(flagsRemoved);', 'Current objectiveFlags set as ordered flag names.'),
        'flags_removed': a('Array', '            state.rules.objectiveFlags.removeAll(flagsRemoved);', 'flagsRemoved names removed first.'),
        'flags_added': a('Array', '            state.rules.objectiveFlags.addAll(flagsAdded);', 'flagsAdded names added after removal.'),
        'completion_logic_code': a('Variant', '            LExecutor.runLogicScript(completionLogicCode);', 'completionLogicCode text or null.'),
    }
    method_outputs = {
        'flags': a('Array', '            state.rules.objectiveFlags.addAll(flagsAdded);', 'Objective flags after remove-then-add set mutation.'),
        'completed': a('bool', '            completed = true;', 'Completed flag, always true after done.'),
        'calls': a('Array', '            LExecutor.runLogicScript(completionLogicCode);', 'Ordered runLogicScript call descriptor with the code.'),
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
        ('N2741', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
    existing = ledger.get('N2741', {})
    source_symbols.upsert_source_slice(GODOT, 'N2741', dict(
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
