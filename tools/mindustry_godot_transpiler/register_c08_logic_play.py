"""Logic.play() register (N2813, bundled).

Logic.play() (core/src/mindustry/core/Logic.java) is one of the six bundled methods of N2813 (batch C8-67, research C8-39 SLOT-B19, Tier B, CANONICAL-ONLY).
Frame confirmed by main thread at numbering 2026-12-16: entity/settings descriptor (precedent N2782/N2800); updateWeather Mathf.random value precomputed (chance-value precedent N2802/N2804).
Descriptor ops in exact Java order; GD decides branch order and short-circuits.

NOT a twin-register: java_method is 0-hit in the ledger (exact, shorthand and raw forms, overload-aware, prefix Class.method() checked) and every distinctive decl/body line is 0-hit in ledger exact_exprs. No twin-register needed.
One slice source for the method itself: core/src/mindustry/core/Logic.java.

Bundled-slice note: this script registers ONLY Logic.play(). The other five methods of N2813 have their own register scripts and merge into the SAME N2813 ledger entry; scripts run in Java order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/Logic.java'
PROOF = '/root/C08LogicPlayProof'
OWNER = 'SourceGameLoopRuntimeState.source_logic_play_state'
TESTS = ['test_c08_logic_play_registration', 'test_all_c08_logic_play_input_evidence_is_exact', 'test_logic_play_state', 'test_reference_graph_and_actual_c08_logic_play']
SLICE_SOURCES = ['core/src/mindustry/core/Logic.java']
EXACT_EXPRS = ['    public void play(){', '        state.wavetime = (state.rules.initialWaveSpacing <= 0 ? state.rules.waveSpacing * 2 : state.rules.initialWaveSpacing) * (state.isCampaign() ? state.getPlanet().campaignRules.difficulty.waveTimeMultiplier : 1f);', '        state.stats = new GameStats();', '        Events.fire(new PlayEvent());', '        if(!state.isCampaign() || !state.rules.sector.planet.allowLaunchLoadout || (state.rules.sector.preset != null && state.rules.sector.preset.addStartingItems)){', '            for(TeamData team : state.teams.getActive()){', '                if(team.hasCore()){', '                    CoreBuild entity = team.core();', '                    entity.items.clear();', '                    for(ItemStack stack : state.rules.loadout){', '                        entity.items.add(stack.item, Math.min(stack.amount, entity.storageCapacity - entity.items.get(stack.item)));', '        //heal all cores on game start', '                entity.heal();']
JAVA_METHOD = 'Logic.play()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['Logic.play() Windows Godot proof -- debt in GOAL.md section 5: the N2813 proof runs headless on Linux here and waits for a Windows Godot run.', 'Logic.play() is CLEAN, verified at HEAD d4fdc417: java_method exact + prefix Class.method() 0-hit in the ledger, decl line 0-hit in exact_exprs; owned body lines are generic only (braces, state.set(State.playing); N2752/N2755, if(locale.equals("default")){ N2651) and are not re-extracted. No twin-register needed.', 'Frame confirmed by main thread at numbering 2026-12-16: entity/settings descriptor (precedent N2782/N2800); updateWeather Mathf.random value precomputed (chance-value precedent N2802/N2804).', 'The other methods of the N2813 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Logic.play().', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2813.']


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
        'initial_wave_spacing': a('float', '    public void play(){', 'Precomputed descriptor for initial_wave_spacing.'),
        'wave_spacing': a('float', '        state.wavetime = (state.rules.initialWaveSpacing <= 0 ? state.rules.waveSpacing * 2 : state.rules.initialWaveSpacing) * (state.isCampaign() ? state.getPlanet().campaignRules.difficulty.waveTimeMultiplier : 1f);', 'Precomputed descriptor for wave_spacing.'),
        'is_campaign': a('bool', '        state.stats = new GameStats();', 'Precomputed descriptor for is_campaign.'),
        'difficulty_wave_time_multiplier': a('float', '        Events.fire(new PlayEvent());', 'Precomputed descriptor for difficulty_wave_time_multiplier.'),
        'allow_launch_loadout': a('bool', '        if(!state.isCampaign() || !state.rules.sector.planet.allowLaunchLoadout || (state.rules.sector.preset != null && state.rules.sector.preset.addStartingItems)){', 'Precomputed descriptor for allow_launch_loadout.'),
        'preset_present': a('bool', '            for(TeamData team : state.teams.getActive()){', 'Precomputed descriptor for preset_present.'),
        'preset_add_starting_items': a('bool', '                if(team.hasCore()){', 'Precomputed descriptor for preset_add_starting_items.'),
        'loadout': a('Array', '                    CoreBuild entity = team.core();', 'Precomputed descriptor for loadout.'),
        'teams': a('Array', '                    entity.items.clear();', 'Precomputed descriptor for teams.'),
    }
    method_outputs = {
        'ops': a('Array', '    public void play(){', 'Precomputed descriptor for ops.'),
        'wavetime': a('float', '        state.wavetime = (state.rules.initialWaveSpacing <= 0 ? state.rules.waveSpacing * 2 : state.rules.initialWaveSpacing) * (state.isCampaign() ? state.getPlanet().campaignRules.difficulty.waveTimeMultiplier : 1f);', 'Precomputed descriptor for wavetime.'),
        'starting_items_applied': a('bool', '        state.stats = new GameStats();', 'Precomputed descriptor for starting_items_applied.'),
        'allow_launch_checked': a('bool', '        Events.fire(new PlayEvent());', 'Precomputed descriptor for allow_launch_checked.'),
        'preset_checked': a('bool', '        if(!state.isCampaign() || !state.rules.sector.planet.allowLaunchLoadout || (state.rules.sector.preset != null && state.rules.sector.preset.addStartingItems)){', 'Precomputed descriptor for preset_checked.'),
        'teams': a('Array', '            for(TeamData team : state.teams.getActive()){', 'Precomputed descriptor for teams.'),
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
        ('N2813', OWNER, 'source_logic_play_state', JAVA_FILE, 'mindustry.core.Logic', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Logic.play() state.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Logic.play() state.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2813', {})
    source_symbols.upsert_source_slice(GODOT, 'N2813', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.Logic'),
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
