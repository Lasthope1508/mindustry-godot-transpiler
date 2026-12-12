import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldAddDarknessProof.gd'

PROOF_KEYS = ['add_darkness_all_darkened_3x3_full_five', 'add_darkness_single_dark_center_erodes_zero', 'add_darkness_none_darkened_unchanged', 'add_darkness_dark_column_erodes_zero', 'add_darkness_single_tile_darkened_five', 'add_darkness_half_dark_row_gradient', 'add_darkness_one_key', 'add_darkness_input_not_mutated']

EXPECTED_EXPRS = ['    public void addDarkness(Tiles tiles){', '        byte[] dark = new byte[tiles.width * tiles.height];', '        byte darkIterations = darkRadius;', '                writeBuffer[idx] = (byte)Math.max(0, dark[idx] - Mathf.num(min));', '            System.arraycopy(writeBuffer, 0, dark, 0, writeBuffer.length);', '                tile.data = dark[idx];', '                    if(tiles.in(px, py) && !(tile.isDarkened() && dark[nidx] == 4)){', '                if(full) tile.data = darkRadius + 1;', 'public class World{']

INPUT_SYMBOLS = ['source_world_add_darkness_input.width', 'source_world_add_darkness_input.height', 'source_world_add_darkness_input.darkened', 'source_world_add_darkness_input.data', 'source_world_add_darkness_result.data']


class C08WorldAddDarknessTests(unittest.TestCase):
    def test_c08_world_add_darkness_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.addDarkness(Tiles)', ledger['N2715']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2715']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_add_darkness_state', ledger['N2715']['godot_owner'])
        self.assertIn('/root/C08WorldAddDarknessProof', ledger['N2715']['runtime_proof'])
        for name in ['test_c08_world_add_darkness_registration', 'test_all_c08_world_add_darkness_input_evidence_is_exact', 'test_world_add_darkness_state', 'test_reference_graph_and_actual_c08_world_add_darkness']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2715']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_add_darkness_state'))
        self.assertTrue(ledger['N2715']['deferred_exprs'])

    def test_all_c08_world_add_darkness_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_add_darkness_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2715']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_add_darkness_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_world_filter_context_state('), state_text.index('static func source_world_add_darkness_state('))
        self.assertLess(state_text.index('static func source_world_add_darkness_state('), state_text.index('static func source_world_get_wall_darkness_state('))
        self.assertIn('static func source_world_add_darkness_state(width: int, height: int, darkened: Array, data: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_add_darkness(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldAddDarknessProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_ADD_DARKNESS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
