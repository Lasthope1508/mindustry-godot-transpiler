import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEffectUpdateProof.gd'

PROOF_KEYS = ['status_effect_update_damage_pierce_continuous', 'status_effect_update_heal_scaled_delta', 'status_effect_update_zero_damage_no_op', 'status_effect_update_interval_modulo_pierce', 'status_effect_update_interval_below_threshold', 'status_effect_update_effect_gate_short_circuit', 'status_effect_update_effect_at_parent', 'status_effect_update_result_shape']

EXPECTED_EXPRS = ['    public void update(Unit unit, StatusEntry entry){', '            unit.damageContinuousPierce(damage);', '            unit.heal(-1f * damage * Time.delta);', '            entry.damageTime %= intervalDamageTime;', '        if(!Vars.headless && effect != Fx.none && Mathf.chanceDelta(effectChance) && !unit.inFogTo(Vars.player.team())){', '            effect.at(unit.x + Tmp.v1.x, unit.y + Tmp.v1.y, 0, color, parentizeEffect ? unit : null);']

INPUT_SYMBOLS = ['source_status_effect_update_state_input.damage', 'source_status_effect_update_state_input.interval_damage_time', 'source_status_effect_update_state_input.interval_damage', 'source_status_effect_update_state_input.interval_damage_pierce', 'source_status_effect_update_state_input.entry_damage_time', 'source_status_effect_update_state_input.delta', 'source_status_effect_update_state_input.headless', 'source_status_effect_update_state_input.effect_none', 'source_status_effect_update_state_input.chance_delta', 'source_status_effect_update_state_input.in_fog', 'source_status_effect_update_state_input.hit_size', 'source_status_effect_update_state_input.range_value', 'source_status_effect_update_state_input.rnd_x', 'source_status_effect_update_state_input.rnd_y', 'source_status_effect_update_state_input.unit_x', 'source_status_effect_update_state_input.unit_y', 'source_status_effect_update_state_input.color', 'source_status_effect_update_state_input.parentize_effect', 'source_status_effect_update_state_input.unit', 'source_status_effect_update_state_result.ops', 'source_status_effect_update_state_result.damage_time', 'source_status_effect_update_state_result.chance_checked', 'source_status_effect_update_state_result.fog_checked']


class C08StatusEffectUpdateTests(unittest.TestCase):
    def test_c08_status_effect_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('StatusEffect.update(Unit,StatusEntry)', ledger['N2802']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2802']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_status_effect_update_state', ledger['N2802']['godot_owner'])
        self.assertIn('/root/C08StatusEffectUpdateProof', ledger['N2802']['runtime_proof'])
        for name in ['test_c08_status_effect_update_registration', 'test_all_c08_status_effect_update_input_evidence_is_exact', 'test_status_effect_update_state', 'test_reference_graph_and_actual_c08_status_effect_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2802']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_update_state'))
        self.assertTrue(ledger['N2802']['deferred_exprs'])

    def test_all_c08_status_effect_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/StatusEffect.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2802']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_status_effect_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_status_effect_update_state(damage: float, interval_damage_time: float, interval_damage: float, interval_damage_pierce: bool, entry_damage_time: float, delta: float, headless: bool, effect_none: bool, chance_delta: bool, in_fog: bool, hit_size: float, range_value: float, rnd_x: float, rnd_y: float, unit_x: float, unit_y: float, color: Variant, parentize_effect: bool, unit: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_status_effect_show_unlock_state('),
            state.index('static func source_status_effect_update_state('),
        )
        self.assertLess(
            state.index('static func source_status_effect_update_state('),
            state.index('static func source_unlockable_content_show_unlock_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_effect_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEffectUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_EFFECT_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
