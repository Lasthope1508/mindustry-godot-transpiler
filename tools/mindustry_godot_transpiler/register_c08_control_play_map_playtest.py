"""Control.playMap(Map,Rules,boolean) (N2838, SLOT-B17).

Control.playMap(Map,Rules,boolean) is one of six methods of N2838 (research C8-40 SLOT-B17, canonical-only -- no /type/ source, nothing mirrors).

Frame: entity/file descriptor confirmed by main thread at numbering N2838; entities/files/callee results are descriptor values, no live entity is ported; no F1-F6, no twin-register. Generic lines already owned by other slices are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD f7ee1a87 (2026-12-17): java_method full-form 0-hit, prefix hits only sibling overloads already ported (World.loadMap(Map) N2776; Control.playMap/playSector shorthand N2737), bare shorthand only other classes, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2838 free. No twin.

GD home per draft stem: SourceGameHeadlessState.gd in Java order. Canonical-only: no /type/ source, no mirror. Pins: whole body inside ui.loadAnd, reset/load/rules order, playtestingMap only playtest, sector null and editor false always, save guard savecreate && !invalid && !playtest short-circuit with name+date format, newGame fired before invalid-playtest resume, dialog toFront only when present.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Control.java'
PROOF = '/root/C08ControlPlayMapPlaytestProof'
OWNER = 'SourceGameHeadlessState.source_control_play_map_playtest_state'
PREFIX = 'source_control_play_map_playtest_state'
TESTS = ['test_c08_control_play_map_playtest_registration', 'test_all_c08_control_play_map_playtest_input_evidence_is_exact', 'test_control_play_map_playtest_state', 'test_reference_graph_and_actual_c08_control_play_map_playtest']
SLICE_SOURCES = ['core/src/mindustry/core/Control.java']
EXACT_EXPRS = ['    public void playMap(Map map, Rules rules, boolean playtest){', '        ui.loadAnd(() -> {', '            world.loadMap(map, rules);', '            state.rules = rules;', '            if(playtest) state.playtestingMap = map;', '            state.rules.sector = null;', '            state.rules.editor = false;', '            logic.play();', '            if(settings.getBool("savecreate") && !world.isInvalidMap() && !playtest){', '                control.saves.addSave(map.name() + " " + new SimpleDateFormat("MMM dd h:mm", Locale.getDefault()).format(new Date()));', '            Events.fire(Trigger.newGame);', '            if(world.isInvalidMap() && playtest){', '                Dialog current = scene.getDialog();', '                ui.editor.resumeAfterPlaytest(map);', '                if(current != null){', '                    current.update(current::toFront);']
JAVA_METHOD = 'Control.playMap(Map,Rules,boolean)'
JAVA_CLASS = 'mindustry.core.Control'
DEFERRED = ['Control.playMap(Map,Rules,boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2838 proof runs headless on Linux here and waits for a Windows Godot run.', 'Control.playMap(Map,Rules,boolean) FREE-check: FREE-check 6 steps at HEAD f7ee1a87 (2026-12-17): java_method full-form 0-hit, prefix hits only sibling overloads already ported (World.loadMap(Map) N2776; Control.playMap/playSector shorthand N2737), bare shorthand only other classes, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2838 free. No twin.', 'Frame: entity/file descriptor confirmed by main thread at numbering N2838; entities/files/callee results are descriptor values, no live entity is ported; no F1-F6, no twin-register. Canonical-only: no /type/ source, no mirror.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceGameHeadlessState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'Control.playMap(Map,Rules,boolean) live side effects are descriptor values only; no live entity/file object is ported, callee results precomputed.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'map': a('Variant', '    public void playMap(Map map, Rules rules, boolean playtest){', 'Source-backed Control.playMap(Map,Rules,boolean) field map.'),
        'rules': a('Variant', '    public void playMap(Map map, Rules rules, boolean playtest){', 'Source-backed Control.playMap(Map,Rules,boolean) field rules.'),
        'playtest': a('bool', '    public void playMap(Map map, Rules rules, boolean playtest){', 'Source-backed Control.playMap(Map,Rules,boolean) field playtest.'),
        'context': a('Dictionary', '            if(settings.getBool("savecreate") && !world.isInvalidMap() && !playtest){', 'Source-backed Control.playMap(Map,Rules,boolean) field context.'),
    }
    method_outputs = {
        'ops': a('Array', '        ui.loadAnd(() -> {', 'Source-backed Control.playMap(Map,Rules,boolean) field ops.'),
        'playtesting_map': a('Variant', '            if(playtest) state.playtestingMap = map;', 'Source-backed Control.playMap(Map,Rules,boolean) field playtesting_map.'),
        'sector': a('Variant', '            state.rules.sector = null;', 'Source-backed Control.playMap(Map,Rules,boolean) field sector.'),
        'editor': a('bool', '            state.rules.editor = false;', 'Source-backed Control.playMap(Map,Rules,boolean) field editor.'),
        'save_added': a('Variant', '                control.saves.addSave(map.name() + " " + new SimpleDateFormat("MMM dd h:mm", Locale.getDefault()).format(new Date()));', 'Source-backed Control.playMap(Map,Rules,boolean) field save_added.'),
        'resumed': a('bool', '                ui.editor.resumeAfterPlaytest(map);', 'Source-backed Control.playMap(Map,Rules,boolean) field resumed.'),
    }
    return method_inputs, method_outputs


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
    entries = [('N2838', OWNER, PREFIX, JAVA_FILE, JAVA_CLASS, JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary')]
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
    existing = ledger.get('N2838', {})
    source_symbols.upsert_source_slice(GODOT, 'N2838', dict(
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
