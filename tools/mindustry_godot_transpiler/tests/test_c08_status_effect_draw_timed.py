import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEffectDrawTimedProof.gd'

PROOF_KEYS = ['draw_forwards_unit', 'time_ignored_negative', 'time_ignored_nan', 'time_never_forwarded', 'null_unit_forwarded', 'override_throw_propagates', 'base_body_not_run', 'timed_stem_reserves_root']

EXPECTED_EXPRS = ['    public void draw(Unit unit, float time){', '        draw(unit); //Backwards compatibility']

INPUT_SYMBOLS = ['source_status_effect_draw_timed_state_input.unit', 'source_status_effect_draw_timed_state_input.time', 'source_status_effect_draw_timed_state_input.draw_throws', 'source_status_effect_draw_timed_state_result.ops', 'source_status_effect_draw_timed_state_result.draw_called', 'source_status_effect_draw_timed_state_result.time_forwarded', 'source_status_effect_draw_timed_state_result.thrown_error', 'source_status_effect_draw_timed_state_result.thrown_stage']


class C08StatusEffectDrawTimedTests(unittest.TestCase):
    def test_c08_status_effect_draw_timed_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('StatusEffect.draw(Unit,float)', ledger['N2921']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2921']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_status_effect_draw_timed_state', ledger['N2921']['godot_owner'])
        self.assertIn('/root/C08StatusEffectDrawTimedProof', ledger['N2921']['runtime_proof'])
        for name in ['test_c08_status_effect_draw_timed_registration', 'test_all_c08_status_effect_draw_timed_input_evidence_is_exact', 'test_status_effect_draw_timed_state', 'test_reference_graph_and_actual_c08_status_effect_draw_timed']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2921']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_draw_timed_state'))
        self.assertTrue(ledger['N2921']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2921']['deferred_exprs']))

    def test_all_c08_status_effect_draw_timed_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_draw_timed_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/StatusEffect.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2921']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_status_effect_draw_timed_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_status_effect_draw_timed_state(', state)
        self.assertLess(state.index('static func source_status_effect_init_runnable_state('), state.index('static func source_status_effect_draw_timed_state('))
        self.assertLess(state.index('static func source_status_effect_draw_timed_state('), state.index('static func source_map_locales_write_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_effect_draw_timed(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEffectDrawTimedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_EFFECT_DRAW_TIMED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
