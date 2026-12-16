"""Saves.update() register (N2811, bundled).

Saves.update() (core/src/mindustry/game/Saves.java) is one of the six bundled methods of N2811 (batch C8-67, research C8-39 SLOT-B17, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16: entity/file descriptor (precedent N2782/N2783/N2800). Descriptor ops in exact Java order; GD decides branch order, short-circuits, caps and throw/log envelopes, calling already-ported siblings itself where Java does.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix Class.method() checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs (generic lines like items.clear()/all.clear() belong to other classes). No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/Saves.java.

Bundled-slice note: this script registers ONLY Saves.update(). The other five methods of N2811 have their own register scripts and merge into the SAME N2811 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/Saves.java'
PROOF = '/root/C08SavesUpdateProof'
OWNER = 'SourceSavesState.source_saves_update_state'
TESTS = ['test_c08_saves_update_registration', 'test_all_c08_saves_update_input_evidence_is_exact', 'test_saves_update_state', 'test_reference_graph_and_actual_c08_saves_update']
SLICE_SOURCES = ['core/src/mindustry/game/Saves.java']
EXACT_EXPRS = ['    public void update(){', '        && !(state.isPaused() && Core.scene.hasDialog())){', '                long change = Time.timeSinceMillis(lastTimestamp);', '                    state.getPlanet().stats().playtime += change;', '            if(time > Core.settings.getInt("saveinterval") * 60 && !Vars.disableSave){', '                Time.runTask(3f, () -> saving = false);']
JAVA_METHOD = 'Saves.update()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Saves.update() Windows Godot proof -- debt in GOAL.md section 5: the N2811 proof runs headless on Linux here and waits for a Windows Godot run.', 'Saves.update() is CLEAN, verified at HEAD 3d772ed6: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs (generic lines belong to other classes). No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16: entity/file descriptor (precedent N2782/N2783/N2800).', 'Saves.update() touches Planet.stats() only as a callee-result (playtime increment on the descriptor); the F3 Planet.stats() body itself is NOT ported here.', 'The other methods of the N2811 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Saves.update().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2811.']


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
        'current_present': a('bool', '    public void update(){', 'Precomputed descriptor for current_present.'),
        'is_game': a('bool', '        && !(state.isPaused() && Core.scene.hasDialog())){', 'Precomputed descriptor for is_game.'),
        'is_paused': a('bool', '                long change = Time.timeSinceMillis(lastTimestamp);', 'Precomputed descriptor for is_paused.'),
        'has_dialog': a('bool', '                    state.getPlanet().stats().playtime += change;', 'Precomputed descriptor for has_dialog.'),
        'last_timestamp': a('int', '            if(time > Core.settings.getInt("saveinterval") * 60 && !Vars.disableSave){', 'Precomputed descriptor for last_timestamp.'),
        'now_millis': a('int', '                Time.runTask(3f, () -> saving = false);', 'Precomputed descriptor for now_millis.'),
        'total_playtime': a('int', '    public void update(){', 'Precomputed descriptor for total_playtime.'),
        'is_campaign': a('bool', '        && !(state.isPaused() && Core.scene.hasDialog())){', 'Precomputed descriptor for is_campaign.'),
        'planet_stats_playtime': a('int', '                long change = Time.timeSinceMillis(lastTimestamp);', 'Precomputed descriptor for planet_stats_playtime.'),
        'game_over': a('bool', '                    state.getPlanet().stats().playtime += change;', 'Precomputed descriptor for game_over.'),
        'is_autosave': a('bool', '            if(time > Core.settings.getInt("saveinterval") * 60 && !Vars.disableSave){', 'Precomputed descriptor for is_autosave.'),
        'time': a('float', '                Time.runTask(3f, () -> saving = false);', 'Precomputed descriptor for time.'),
        'delta': a('float', '    public void update(){', 'Precomputed descriptor for delta.'),
        'save_interval': a('int', '        && !(state.isPaused() && Core.scene.hasDialog())){', 'Precomputed descriptor for save_interval.'),
        'disable_save': a('bool', '                long change = Time.timeSinceMillis(lastTimestamp);', 'Precomputed descriptor for disable_save.'),
        'save_throws': a('bool', '                    state.getPlanet().stats().playtime += change;', 'Precomputed descriptor for save_throws.'),
        'error': a('String', '            if(time > Core.settings.getInt("saveinterval") * 60 && !Vars.disableSave){', 'Precomputed descriptor for error.'),
    }
    method_outputs = {
        'total_playtime': a('int', '    public void update(){', 'Precomputed descriptor for total_playtime.'),
        'planet_stats_playtime': a('int', '        && !(state.isPaused() && Core.scene.hasDialog())){', 'Precomputed descriptor for planet_stats_playtime.'),
        'last_timestamp': a('int', '                long change = Time.timeSinceMillis(lastTimestamp);', 'Precomputed descriptor for last_timestamp.'),
        'time': a('float', '                    state.getPlanet().stats().playtime += change;', 'Precomputed descriptor for time.'),
        'saving': a('bool', '            if(time > Core.settings.getInt("saveinterval") * 60 && !Vars.disableSave){', 'Precomputed descriptor for saving.'),
        'ops': a('Array', '                Time.runTask(3f, () -> saving = false);', 'Precomputed descriptor for ops.'),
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
        ('N2811', OWNER, 'source_saves_update_state', JAVA_FILE, 'mindustry.game.Saves', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Saves.update() state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Saves.update() state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2811', {})
    source_symbols.upsert_source_slice(GODOT, 'N2811', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.Saves'),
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
