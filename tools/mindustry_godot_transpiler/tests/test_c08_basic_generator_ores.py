import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BasicGeneratorOresProof.gd'

PROOF_KEYS = ['ores_last_entry_wins', 'ores_break_stops_scan', 'ores_no_surface_skips', 'ores_first_threshold_strict', 'ores_second_threshold_strict', 'ores_no_match_keeps', 'ores_visited_x_major', 'ores_second_noise_short_circuit']

EXPECTED_EXPRS = ['    public void ores(Seq<Block> ores){', '            if(!floor.asFloor().hasSurface()) return;', '            int offsetX = x - 4, offsetY = y + 23;', '            for(int i = ores.size - 1; i >= 0; i--){', '                Block entry = ores.get(i);', '                if(Math.abs(0.5f - noise(offsetX, offsetY + i*999, 2, 0.7, (40 + i * 2))) > 0.26f &&', '                Math.abs(0.5f - noise(offsetX, offsetY - i*999, 1, 1, (30 + i * 4))) > 0.37f){', '                    ore = entry;']

INPUT_SYMBOLS = ['source_basic_generator_ores_input.width', 'source_basic_generator_ores_input.height', 'source_basic_generator_ores_input.ore', 'source_basic_generator_ores_input.has_surface', 'source_basic_generator_ores_input.entries', 'source_basic_generator_ores_input.noise_first', 'source_basic_generator_ores_input.noise_second', 'source_basic_generator_ores_result.ore', 'source_basic_generator_ores_result.visited', 'source_basic_generator_ores_result.noise_second_evaluated']


class C08BasicGeneratorOresTests(unittest.TestCase):
    def test_c08_basic_generator_ores_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BasicGenerator.ores(Seq<Block>)', ledger['N2786']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2786']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_basic_generator_ores_state', ledger['N2786']['godot_owner'])
        self.assertIn('/root/C08BasicGeneratorOresProof', ledger['N2786']['runtime_proof'])
        for name in ['test_c08_basic_generator_ores_registration', 'test_all_c08_basic_generator_ores_input_evidence_is_exact', 'test_basic_generator_ores_state', 'test_reference_graph_and_actual_c08_basic_generator_ores']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2786']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_ores_state'))
        self.assertTrue(ledger['N2786']['deferred_exprs'])

    def test_all_c08_basic_generator_ores_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_basic_generator_ores_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BasicGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2786']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_basic_generator_ores_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_basic_generator_median_full_state('), state_text.index('static func source_basic_generator_ores_state('))
        self.assertLess(state_text.index('static func source_basic_generator_ores_state('), state_text.index('static func source_basic_generator_ore_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_basic_generator_ores(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BasicGeneratorOresProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASIC_GENERATOR_ORES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
