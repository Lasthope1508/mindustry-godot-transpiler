import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapPreviewLoaderCheckPreviewsProof.gd'

PROOF_KEYS = ['check_previews_runs_when_present', 'check_previews_op', 'check_previews_absent_no_run', 'check_previews_absent_no_ops', 'check_previews_single_op', 'check_previews_ran_bool', 'check_previews_absent_bool', 'check_previews_deterministic']

EXPECTED_EXPRS = ['    public static void checkPreviews(){', '        if(check != null){', '            check.run();']

INPUT_SYMBOLS = ['source_map_preview_loader_check_previews_state_input.check_present', 'source_map_preview_loader_check_previews_state_result.ran', 'source_map_preview_loader_check_previews_state_result.ops']


class C08MapPreviewLoaderCheckPreviewsTests(unittest.TestCase):
    def test_c08_map_preview_loader_check_previews_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapPreviewLoader.checkPreviews()', ledger['N2763']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2763']['source_symbols'])
        self.assertIn('SourceMapsState.source_map_preview_loader_check_previews_state', ledger['N2763']['godot_owner'])
        self.assertIn('/root/C08MapPreviewLoaderCheckPreviewsProof', ledger['N2763']['runtime_proof'])
        for name in ['test_c08_map_preview_loader_check_previews_registration', 'test_all_c08_map_preview_loader_check_previews_input_evidence_is_exact', 'test_map_preview_loader_check_previews_state', 'test_reference_graph_and_actual_c08_map_preview_loader_check_previews']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2763']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_map_preview_loader_check_previews_state'))
        self.assertTrue(ledger['N2763']['deferred_exprs'])

    def test_all_c08_map_preview_loader_check_previews_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_map_preview_loader_check_previews_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/MapPreviewLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2763']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_preview_loader_check_previews_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_preview_loader_check_previews_state(check_present: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_map_preview_loader_get_dependencies_state("),
            state.index("static func source_map_preview_loader_check_previews_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_preview_loader_check_previews(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapPreviewLoaderCheckPreviewsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_PREVIEW_LOADER_CHECK_PREVIEWS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
