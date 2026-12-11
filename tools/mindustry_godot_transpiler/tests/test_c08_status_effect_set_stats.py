import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEffectSetStatsProof.gd'

PROOF_KEYS = ['status_effect_set_stats_defaults_empty', 'status_effect_set_stats_mult_modifiers', 'status_effect_set_stats_damage_per_second', 'status_effect_set_stats_healing_negative_damage', 'status_effect_set_stats_interval_rows', 'status_effect_set_stats_opposites_affinities', 'status_effect_set_stats_reactive_suppresses_affinities', 'status_effect_set_stats_affinity_transition_row']

EXPECTED_EXPRS = ['    public void setStats(){', '        if(damageMultiplier != 1) stats.addMultModifier(Stat.damageMultiplier, damageMultiplier);', '        if(healthMultiplier != 1) stats.addMultModifier(Stat.healthMultiplier, healthMultiplier);', '        if(speedMultiplier != 1) stats.addMultModifier(Stat.speedMultiplier, speedMultiplier);', '        if(reloadMultiplier != 1) stats.addMultModifier(Stat.reloadMultiplier, reloadMultiplier);', '        if(buildSpeedMultiplier != 1) stats.addMultModifier(Stat.buildSpeedMultiplier, buildSpeedMultiplier);', '        if(damage > 0) stats.add(Stat.damage, damage * 60f, StatUnit.perSecond);', '        if(damage < 0) stats.add(Stat.healing, -damage * 60f, StatUnit.perSecond);', '        if(intervalDamageTime > 0f && intervalDamage > 0){', '            stats.add(Stat.damage, intervalDamage);', '            stats.add(Stat.frequency, 60f / intervalDamageTime, StatUnit.perSecond);', '        boolean reacts = false;', '        for(var e : opposites.toSeq().sort()){', '            stats.add(Stat.opposites, e.emoji() + e);', '        if(reactive){', '            var other = Vars.content.statusEffects().find(f -> f.affinities.contains(this));', '            if(other != null && other.transitionDamage > 0){', '                stats.add(Stat.reactive, other.emoji() + other + " / [accent]" + (int)other.transitionDamage + "[lightgray] " + Stat.damage.localized());', '                reacts = true;', '        if(!reacts){', '            for(var e : affinities.toSeq().sort()){', '                stats.add(Stat.affinities, e.emoji() + e);', '            if(affinities.size > 0 && transitionDamage != 0){', '                stats.add(Stat.affinities, "/ [accent]" + (int)transitionDamage + " " + Stat.damage.localized());', 'public class StatusEffect extends UnlockableContent{']

INPUT_SYMBOLS = ['source_status_effect_set_stats_input.damage_multiplier', 'source_status_effect_set_stats_input.health_multiplier', 'source_status_effect_set_stats_input.speed_multiplier', 'source_status_effect_set_stats_input.reload_multiplier', 'source_status_effect_set_stats_input.build_speed_multiplier', 'source_status_effect_set_stats_input.damage', 'source_status_effect_set_stats_input.interval_damage_time', 'source_status_effect_set_stats_input.interval_damage', 'source_status_effect_set_stats_input.opposites', 'source_status_effect_set_stats_input.reactive', 'source_status_effect_set_stats_input.reactive_other', 'source_status_effect_set_stats_input.reactive_transition_damage', 'source_status_effect_set_stats_input.affinities', 'source_status_effect_set_stats_input.transition_damage', 'source_status_effect_set_stats_input.damage_localized', 'source_status_effect_set_stats_result.stats']


class C08StatusEffectSetStatsTests(unittest.TestCase):
    def test_c08_status_effect_set_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('StatusEffect.setStats()', ledger['N2686']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2686']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_status_effect_set_stats_state', ledger['N2686']['godot_owner'])
        self.assertIn('/root/C08StatusEffectSetStatsProof', ledger['N2686']['runtime_proof'])
        for name in ['test_c08_status_effect_set_stats_registration', 'test_all_c08_status_effect_set_stats_input_evidence_is_exact', 'test_status_effect_set_stats_state', 'test_reference_graph_and_actual_c08_status_effect_set_stats']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2686']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_set_stats_state'))
        self.assertTrue(ledger['N2686']['deferred_exprs'])

    def test_all_c08_status_effect_set_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_set_stats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/StatusEffect.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2686']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_status_effect_set_stats_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_liquid_set_stats_state('), state_text.index('static func source_status_effect_set_stats_state('))
        self.assertLess(state_text.index('static func source_status_effect_set_stats_state('), state_text.index('static func source_unlockable_content_check_stats_state('))
        self.assertIn('static func source_status_effect_set_stats_state(damage_multiplier: float, health_multiplier: float, speed_multiplier: float, reload_multiplier: float, build_speed_multiplier: float, damage: float, interval_damage_time: float, interval_damage: float, opposites: Array, reactive: bool, reactive_other: Variant, reactive_transition_damage: float, affinities: Array, transition_damage: float, damage_localized: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_effect_set_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEffectSetStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_EFFECT_SET_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
