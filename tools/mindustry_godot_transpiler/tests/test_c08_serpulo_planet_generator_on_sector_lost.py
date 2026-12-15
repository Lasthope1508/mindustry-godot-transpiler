import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloPlanetGeneratorOnSectorLostProof.gd'

PROOF_KEYS = ['on_sector_lost_reload_op', 'on_sector_lost_sector_identity', 'on_sector_lost_null_sector', 'on_sector_lost_single_op', 'on_sector_lost_fresh_ops', 'on_sector_lost_dict_sector', 'on_sector_lost_no_other_ops', 'on_sector_lost_repeat_same']

EXPECTED_EXPRS = ['    public void onSectorLost(Sector sector){']

INPUT_SYMBOLS = ['source_serpulo_planet_generator_on_sector_lost_input.sector', 'source_serpulo_planet_generator_on_sector_lost_result.ops', 'source_serpulo_planet_generator_on_sector_lost_result.sector']


class C08SerpuloPlanetGeneratorOnSectorLostTests(unittest.TestCase):
    def test_c08_serpulo_planet_generator_on_sector_lost_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.onSectorLost(Sector)', ledger['N2787']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2787']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_planet_generator_on_sector_lost_state', ledger['N2787']['godot_owner'])
        self.assertIn('/root/C08SerpuloPlanetGeneratorOnSectorLostProof', ledger['N2787']['runtime_proof'])
        for name in ['test_c08_serpulo_planet_generator_on_sector_lost_registration', 'test_all_c08_serpulo_planet_generator_on_sector_lost_input_evidence_is_exact', 'test_serpulo_planet_generator_on_sector_lost_state', 'test_reference_graph_and_actual_c08_serpulo_planet_generator_on_sector_lost']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2787']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_on_sector_lost_state'))
        self.assertTrue(ledger['N2787']['deferred_exprs'])

    def test_all_c08_serpulo_planet_generator_on_sector_lost_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_planet_generator_on_sector_lost_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2787']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_planet_generator_on_sector_lost_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_erekir_planet_generator_raw_temp_state('), state_text.index('static func source_serpulo_planet_generator_on_sector_lost_state('))
        self.assertLess(state_text.index('static func source_serpulo_planet_generator_on_sector_lost_state('), state_text.index('static func source_serpulo_planet_generator_before_save_write_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_planet_generator_on_sector_lost(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloPlanetGeneratorOnSectorLostProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_PLANET_GENERATOR_ON_SECTOR_LOST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
