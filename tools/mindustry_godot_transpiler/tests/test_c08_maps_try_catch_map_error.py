import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsTryCatchMapErrorProof.gd'

PROOF_KEYS = ['try_catch_success', 'try_catch_legacy', 'try_catch_header', 'try_catch_header_substring', 'try_catch_other_message', 'try_catch_null_message', 'try_catch_log_err_first', 'try_catch_legacy_exact_only']

EXPECTED_EXPRS = ['    public void tryCatchMapError(UnsafeRunnable run){', '            run.run();', '            Log.err(e);', '            if("Outdated legacy map format".equals(e.getMessage())){', '                ui.showErrorMessage("@editor.errornot");', '            }else if(e.getMessage() != null && e.getMessage().contains("Incorrect header!")){', '                ui.showErrorMessage("@editor.errorheader");', '                ui.showException("@editor.errorload", e);']

INPUT_SYMBOLS = ['source_maps_try_catch_map_error_state_input.run_throws', 'source_maps_try_catch_map_error_state_input.error_message', 'source_maps_try_catch_map_error_state_result.ops', 'source_maps_try_catch_map_error_state_result.shown_key', 'source_maps_try_catch_map_error_state_result.shown_kind']


class C08MapsTryCatchMapErrorTests(unittest.TestCase):
    def test_c08_maps_try_catch_map_error_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.tryCatchMapError(UnsafeRunnable)', ledger['N2762']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2762']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_try_catch_map_error_state', ledger['N2762']['godot_owner'])
        self.assertIn('/root/C08MapsTryCatchMapErrorProof', ledger['N2762']['runtime_proof'])
        for name in ['test_c08_maps_try_catch_map_error_registration', 'test_all_c08_maps_try_catch_map_error_input_evidence_is_exact', 'test_maps_try_catch_map_error_state', 'test_reference_graph_and_actual_c08_maps_try_catch_map_error']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2762']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_try_catch_map_error_state'))
        self.assertTrue(ledger['N2762']['deferred_exprs'])

    def test_all_c08_maps_try_catch_map_error_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_try_catch_map_error_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2762']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_try_catch_map_error_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        for line in ['static func source_maps_try_catch_map_error_state(run_throws: bool, error_message: Variant) -> Dictionary:', '\tif error_message == "Outdated legacy map format":']:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_maps_try_catch_map_error_state("),
            state.index("static func source_maps_remove_map_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_try_catch_map_error(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsTryCatchMapErrorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_TRY_CATCH_MAP_ERROR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
