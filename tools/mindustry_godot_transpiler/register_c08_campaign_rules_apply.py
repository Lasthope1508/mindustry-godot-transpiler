"""CampaignRules.apply(Planet, Rules) register (N2697, bundled).

CampaignRules.apply(Planet, Rules) (core/src/mindustry/game/CampaignRules.java:18-43) is one of the two bundled methods of N2697 (batch C8-44, C8-33 SLOT-C1, Tier C, CANONICAL-ONLY; last slot of research C8-33).
Frame (draft C8-33 SLOT-C1): campaign Dictionary carries the CampaignRules fields plus the three precomputed Difficulty multipliers (Difficulty itself is NOT ported); rules Dictionary mutated in place; wave_team_rules Dictionary is the precomputed rules.teams.get(rules.waveTeam) entry (Team.rules() is twin-pending and is NOT ported/called); planet_show_rts_ai_rule and is_game are precomputed bools; units is an Array of {team, is_player} descriptors and the resetController branch returns matching unit indexes instead of touching live Groups. sectorInvasion/legacyLaunchPads/clearSectorOnLose are never applied by the Java body (bug-faithful, pinned by proof). Float fields are float32.

NOT a twin-register: java_method is 0-hit in the ledger and every distinctive decl/body line is 0-hit in ledger exact_exprs at HEAD 06b02332. No twin-register needed.
One slice source for the method itself: core/src/mindustry/game/CampaignRules.java.

Bundled-slice note: this script registers ONLY CampaignRules.apply(Planet, Rules). The other method of N2697 (Gamemode.apply(Rules)) has its own register script and merges into the SAME N2697 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N1999 precedent); the merge is idempotent and order preserving, so the scripts run in draft order. CANONICAL-ONLY: no java_source is under /type/, so NO mirror contract is created in the type JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/game/CampaignRules.java'
PROOF = '/root/C08CampaignRulesApplyProof'
OWNER = 'SourceGameState.source_campaign_rules_apply_state'
TESTS = ['test_c08_campaign_rules_apply_registration', 'test_all_c08_campaign_rules_apply_input_evidence_is_exact', 'test_campaign_rules_apply_state', 'test_reference_graph_and_actual_c08_campaign_rules_apply']
SLICE_SOURCES = ['core/src/mindustry/game/CampaignRules.java']
EXACT_EXPRS = ['public class CampaignRules{', '    public void apply(Planet planet, Rules rules){', '        rules.staticFog = rules.fog = fog;', '        rules.hideSpawns = hideSpawns;', '        rules.randomWaveAI = randomWaveAI;', '        rules.pauseDisabled = pauseDisabled;', '        rules.objectiveTimerMultiplier = difficulty.waveTimeMultiplier;', '        if(planet.showRtsAIRule){', '            boolean enabled = rtsAI && rules.attackMode;', '            boolean swapped = rules.teams.get(rules.waveTeam).rtsAi != enabled;', '            rules.teams.get(rules.waveTeam).rtsAi = enabled;', '            rules.teams.get(rules.waveTeam).rtsMaxSquad = 15;', '            if(swapped && Vars.state.isGame()){', '                    if(u.team == rules.waveTeam && !u.isPlayer()){', '                        u.resetController();', '        rules.teams.get(rules.waveTeam).blockHealthMultiplier = difficulty.enemyHealthMultiplier;', '        rules.teams.get(rules.waveTeam).unitHealthMultiplier = difficulty.enemyHealthMultiplier;', '        rules.teams.get(rules.waveTeam).unitCostMultiplier = 1f / difficulty.enemySpawnMultiplier;', '        rules.teams.get(rules.waveTeam).unitBuildSpeedMultiplier = difficulty.enemySpawnMultiplier;']
JAVA_METHOD = 'CampaignRules.apply(Planet, Rules)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['CampaignRules.apply(Planet, Rules) Windows Godot proof -- debt in GOAL.md section 5: the N2697 proof runs headless on Linux here and waits for a Windows Godot run.', 'CampaignRules.apply(Planet, Rules) is CLEAN, verified at HEAD 06b02332: java_method is 0-hit in the ledger and every distinctive decl/body line is 0-hit in ledger exact_exprs. No twin-register needed.', 'Frame (C8-33 SLOT-C1): campaign Dictionary with precomputed Difficulty multipliers; wave_team_rules Dictionary instead of the twin-pending Team.rules() callee; resetController branch returns unit indexes; sectorInvasion/legacyLaunchPads/clearSectorOnLose never applied (bug-faithful).', 'The other method of the N2697 bundle (Gamemode.apply(Rules)) is a separate GD function in the same slice with its own register script -- this script ports ONLY CampaignRules.apply(Planet, Rules).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2697.']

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
        'campaign': a('Dictionary', '    public void apply(Planet planet, Rules rules){', 'CampaignRules fields plus precomputed Difficulty multipliers.'),
        'rules': a('Dictionary', '        rules.staticFog = rules.fog = fog;', 'Rules snapshot mutated in place.'),
        'wave_team_rules': a('Dictionary', '            boolean swapped = rules.teams.get(rules.waveTeam).rtsAi != enabled;', 'Precomputed wave-team TeamRules entry; Team.rules() not called.'),
        'planet_show_rts_ai_rule': a('bool', '        if(planet.showRtsAIRule){', 'Precomputed planet.showRtsAIRule.'),
        'is_game': a('bool', '            if(swapped && Vars.state.isGame()){', 'Precomputed Vars.state.isGame().'),
        'units': a('Array', '                    if(u.team == rules.waveTeam && !u.isPlayer()){', 'Unit descriptors {team, is_player} for the resetController branch.'),
    }
    method_outputs = {
        'rules': a('Dictionary', '        rules.objectiveTimerMultiplier = difficulty.waveTimeMultiplier;', 'Same rules Dictionary after apply.'),
        'wave_team_rules': a('Dictionary', '        rules.teams.get(rules.waveTeam).unitBuildSpeedMultiplier = difficulty.enemySpawnMultiplier;', 'Same wave-team rules Dictionary after apply.'),
        'reset_unit_indexes': a('Array', '                        u.resetController();', 'Indexes of units whose controller Java would reset.'),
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
        ('N2697', OWNER, 'source_campaign_rules_apply', JAVA_FILE, 'mindustry.game.CampaignRules', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed CampaignRules.apply(Planet, Rules) state from CampaignRules.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed CampaignRules.apply(Planet, Rules) state from CampaignRules.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2697', {})
    source_symbols.upsert_source_slice(GODOT, 'N2697', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.game.CampaignRules'),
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
