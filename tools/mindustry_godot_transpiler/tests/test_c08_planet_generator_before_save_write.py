import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGeneratorBeforeSaveWriteProof.gd'

PROOF_KEYS = ['planet_generator_before_save_write_ops_empty', 'planet_generator_before_save_write_sector_identity', 'planet_generator_before_save_write_null_sector', 'planet_generator_before_save_write_fresh_ops', 'planet_generator_before_save_write_sector_unchanged', 'planet_generator_before_save_write_result_keys', 'planet_generator_before_save_write_ops_type', 'planet_generator_before_save_write_repeat_empty']

EXPECTED_EXPRS = ['public abstract class PlanetGenerator extends BasicGenerator implements HexMesher{', '    public void beforeSaveWrite(Sector sector){', '', '    }']

INPUT_SYMBOLS = ['source_planet_generator_before_save_write_input.sector', 'source_planet_generator_before_save_write_result.ops', 'source_planet_generator_before_save_write_result.sector']


class C08PlanetGeneratorBeforeSaveWriteTests(unittest.TestCase):
    def test_c08_planet_generator_before_save_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PlanetGenerator.beforeSaveWrite(Sector)', ledger['N2757']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2757']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_planet_generator_before_save_write_state', ledger['N2757']['godot_owner'])
        self.assertIn('/root/C08PlanetGeneratorBeforeSaveWriteProof', ledger['N2757']['runtime_proof'])
        for name in ['test_c08_planet_generator_before_save_write_registration', 'test_all_c08_planet_generator_before_save_write_input_evidence_is_exact', 'test_planet_generator_before_save_write_state', 'test_reference_graph_and_actual_c08_planet_generator_before_save_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2757']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_before_save_write_state'))
        self.assertTrue(ledger['N2757']['deferred_exprs'])

    def test_all_c08_planet_generator_before_save_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_before_save_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/PlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2757']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_generator_before_save_write_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_generator_before_save_write_state('), state_text.index('static func source_planet_generator_get_locked_text_state('))
        self.assertIn('static func source_planet_generator_before_save_write_state(sector: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_generator_before_save_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGeneratorBeforeSaveWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GENERATOR_BEFORE_SAVE_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
