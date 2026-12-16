import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUniverseState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UniverseUpdateProof.gd'

PROOF_KEYS = ['upd_client_skips_time', 'upd_turn_runs_and_resets', 'upd_seconds_accumulate_and_save', 'upd_seconds_mod_ten_gate', 'upd_lighting_applied_alpha', 'upd_lighting_alpha_one_disables', 'upd_no_lighting_preset_skips', 'upd_no_sector_skips_lighting']

EXPECTED_EXPRS = ['    public void update(){', '            secondCounter += Time.delta / 60f;', '            if(turnCounter >= turnDuration){', '                seconds += (int)secondCounter;', '                if(seconds % 10 == 1){', '            float alpha = Mathf.clamp(Mathf.map(light, planet.lightSrcFrom, planet.lightSrcTo, planet.lightDstFrom, planet.lightDstTo));', '            state.rules.ambientLight.a = 1f - alpha;', '            state.rules.lighting = !Mathf.equal(alpha, 1f);']

INPUT_SYMBOLS = ['source_universe_update_state_input.net_client', 'source_universe_update_state_input.delta', 'source_universe_update_state_input.second_counter', 'source_universe_update_state_input.turn_counter', 'source_universe_update_state_input.turn_duration', 'source_universe_update_state_input.seconds', 'source_universe_update_state_input.has_sector', 'source_universe_update_state_input.update_lighting', 'source_universe_update_state_input.preset_present', 'source_universe_update_state_input.preset_no_lighting', 'source_universe_update_state_input.light', 'source_universe_update_state_input.light_src_from', 'source_universe_update_state_input.light_src_to', 'source_universe_update_state_input.light_dst_from', 'source_universe_update_state_input.light_dst_to', 'source_universe_update_state_input.ambient_a', 'source_universe_update_state_input.lighting', 'source_universe_update_state_result.second_counter', 'source_universe_update_state_result.turn_counter', 'source_universe_update_state_result.seconds', 'source_universe_update_state_result.ops', 'source_universe_update_state_result.ambient_a', 'source_universe_update_state_result.lighting', 'source_universe_update_state_result.lighting_applied', 'source_universe_update_state_result.alpha']


class C08UniverseUpdateTests(unittest.TestCase):
    def test_c08_universe_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Universe.update()', ledger['N2811']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2811']['source_symbols'])
        self.assertIn('SourceUniverseState.source_universe_update_state', ledger['N2811']['godot_owner'])
        self.assertIn('/root/C08UniverseUpdateProof', ledger['N2811']['runtime_proof'])
        for name in ['test_c08_universe_update_registration', 'test_all_c08_universe_update_input_evidence_is_exact', 'test_universe_update_state', 'test_reference_graph_and_actual_c08_universe_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2811']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_update_state'))
        self.assertTrue(ledger['N2811']['deferred_exprs'])

    def test_all_c08_universe_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Universe.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2811']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_universe_update_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_universe_update_planet_state('), state_text.index('static func source_universe_update_state('))
        self.assertLess(state_text.index('static func source_universe_update_state('), state_text.index('static func source_universe_clear_loadout_info_state('))
        self.assertIn('static func source_universe_update_state(net_client: bool, delta: float, second_counter: float, turn_counter: float, turn_duration: float, seconds: int, has_sector: bool, update_lighting: bool, preset_present: bool, preset_no_lighting: bool, light: float, light_src_from: float, light_src_to: float, light_dst_from: float, light_dst_to: float, ambient_a: float, lighting: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_universe_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UniverseUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIVERSE_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
