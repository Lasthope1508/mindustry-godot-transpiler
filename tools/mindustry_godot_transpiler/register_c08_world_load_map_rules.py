"""World.loadMap(Map,Rules) (N2838, SLOT-B17).

World.loadMap(Map,Rules) is one of six methods of N2838 (research C8-40 SLOT-B17, canonical-only -- no /type/ source, nothing mirrors).

Frame: entity/file descriptor confirmed by main thread at numbering N2838; entities/files/callee results are descriptor values, no live entity is ported; no F1-F6, no twin-register. Generic lines already owned by other slices are descriptor results here, not re-claimed as exact_exprs.

FREE-check 6 steps at HEAD f7ee1a87 (2026-12-17): java_method full-form 0-hit, prefix hits only sibling overloads already ported (World.loadMap(Map) N2776; Control.playMap/playSector shorthand N2737), bare shorthand only other classes, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2838 free. No twin.

GD home per draft stem: SourceWorldState.gd in Java order. Canonical-only: no /type/ source, no mirror. Pins: custom loader returns before SaveIO, load throw logs and clears generating with UI only when not headless, state.map set only after load, invalid reset then default/pvp/attack branches in Java order, headless no-core throws MapException before menu post, invalid posts menu last.
"""
import json, os
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/World.java'
PROOF = '/root/C08WorldLoadMapRulesProof'
OWNER = 'SourceWorldState.source_world_load_map_rules_state'
PREFIX = 'source_world_load_map_rules_state'
TESTS = ['test_c08_world_load_map_rules_registration', 'test_all_c08_world_load_map_rules_input_evidence_is_exact', 'test_world_load_map_rules_state', 'test_reference_graph_and_actual_c08_world_load_map_rules']
SLICE_SOURCES = ['core/src/mindustry/core/World.java']
EXACT_EXPRS = ['    public void loadMap(Map map, Rules checkRules){', '        if(customMapLoaders.containsKey(map)){', '            customMapLoaders.get(map).run();', '            SaveIO.load(map.file, new FilterContext(map));', '                ui.showErrorMessage("@map.invalid");', '                Core.app.post(() -> state.set(State.menu));', '                invalidMap = true;', '            generating = false;', '        invalidMap = false;', '            if(state.teams.cores(checkRules.defaultTeam).size == 0 && !checkRules.pvp){', '                ui.showErrorMessage(Core.bundle.format("map.nospawn", checkRules.defaultTeam.coloredName()));', '            }else if(checkRules.pvp){ //pvp maps need two cores to be valid', '                if(state.teams.getActive().count(TeamData::hasCore) < 2){', '                    ui.showErrorMessage("@map.nospawn.pvp");', '            }else if(checkRules.attackMode){ //attack maps need two cores to be valid', '                invalidMap = state.rules.waveTeam.data().noCores();', '                    ui.showErrorMessage(Core.bundle.format("map.nospawn.attack", checkRules.waveTeam.coloredName()));', '            invalidMap = !state.teams.getActive().contains(TeamData::hasCore);', '                throw new MapException(map, "Map has no cores!");', '        if(invalidMap) Core.app.post(() -> state.set(State.menu));']
JAVA_METHOD = 'World.loadMap(Map,Rules)'
JAVA_CLASS = 'mindustry.core.World'
DEFERRED = ['World.loadMap(Map,Rules) Windows Godot proof -- debt in GOAL.md section 5: the N2838 proof runs headless on Linux here and waits for a Windows Godot run.', 'World.loadMap(Map,Rules) FREE-check: FREE-check 6 steps at HEAD f7ee1a87 (2026-12-17): java_method full-form 0-hit, prefix hits only sibling overloads already ported (World.loadMap(Map) N2776; Control.playMap/playSector shorthand N2737), bare shorthand only other classes, distinctive body lines 0-hit in ledger exact_exprs, registry stem_state 0-hit, planned files absent, GD symbol 0-hit, N2838 free. No twin.', 'Frame: entity/file descriptor confirmed by main thread at numbering N2838; entities/files/callee results are descriptor values, no live entity is ported; no F1-F6, no twin-register. Canonical-only: no /type/ source, no mirror.', 'Generic lines owned by other slices are descriptor results only here, not re-claimed as exact_exprs.', 'GD home per draft stem: SourceWorldState.gd in Java order. Canonical-only: no /type/ source, no mirror.', 'World.loadMap(Map,Rules) live side effects are descriptor values only; no live entity/file object is ported, callee results precomputed.']

def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'map': a('Variant', '    public void loadMap(Map map, Rules checkRules){', 'Source-backed World.loadMap(Map,Rules) field map.'),
        'check_rules': a('Dictionary', '    public void loadMap(Map map, Rules checkRules){', 'Source-backed World.loadMap(Map,Rules) field check_rules.'),
        'context': a('Dictionary', '        if(customMapLoaders.containsKey(map)){', 'Source-backed World.loadMap(Map,Rules) field context.'),
    }
    method_outputs = {
        'ops': a('Array', '            SaveIO.load(map.file, new FilterContext(map));', 'Source-backed World.loadMap(Map,Rules) field ops.'),
        'invalid_map': a('bool', '        invalidMap = false;', 'Source-backed World.loadMap(Map,Rules) field invalid_map.'),
        'generating': a('bool', '            generating = false;', 'Source-backed World.loadMap(Map,Rules) field generating.'),
        'state_map': a('Variant', '    public void loadMap(Map map, Rules checkRules){', 'Source-backed World.loadMap(Map,Rules) field state_map.'),
        'throws': a('bool', '                throw new MapException(map, "Map has no cores!");', 'Source-backed World.loadMap(Map,Rules) field throws.'),
        'error': a('Variant', '                throw new MapException(map, "Map has no cores!");', 'Source-backed World.loadMap(Map,Rules) field error.'),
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
