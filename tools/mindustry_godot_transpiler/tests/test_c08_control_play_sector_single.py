import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlPlaySectorSingleProof.gd'

PROOF_KEYS = ['control_play_sector_single_delegate', 'control_play_sector_single_origin_identity', 'control_play_sector_single_sector_identity', 'control_play_sector_single_same_object', 'control_play_sector_single_null', 'control_play_sector_single_shape', 'control_play_sector_single_matches_two_arg', 'control_play_sector_single_origin_not_null']

EXPECTED_EXPRS = ['    public void playSector(Sector sector){', '        playSector(sector, sector);']

INPUT_SYMBOLS = ['source_control_play_sector_single_input.sector', 'source_control_play_sector_single_result.delegate', 'source_control_play_sector_single_result.origin', 'source_control_play_sector_single_result.sector']


class C08ControlPlaySectorSingleTests(unittest.TestCase):
    def test_c08_control_play_sector_single_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.playSector(Sector)', ledger['N2737']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2737']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_play_sector_single_state', ledger['N2737']['godot_owner'])
        self.assertIn('/root/C08ControlPlaySectorSingleProof', ledger['N2737']['runtime_proof'])
        for name in ['test_c08_control_play_sector_single_registration', 'test_all_c08_control_play_sector_single_input_evidence_is_exact', 'test_control_play_sector_single_state', 'test_reference_graph_and_actual_c08_control_play_sector_single']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2737']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_play_sector_single_state'))
        self.assertTrue(ledger['N2737']['deferred_exprs'])

    def test_all_c08_control_play_sector_single_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_play_sector_single_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2737']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_play_sector_single_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_control_play_sector_single_state('), state_text.index('static func source_control_play_sector_state('))
        self.assertIn('static func source_control_play_sector_single_state(sector: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_play_sector_single(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlPlaySectorSingleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_PLAY_SECTOR_SINGLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
