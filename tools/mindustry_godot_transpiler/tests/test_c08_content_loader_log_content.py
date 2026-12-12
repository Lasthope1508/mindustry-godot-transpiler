import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderLogContentProof.gd'

PROOF_KEYS = ['ordered_lines', 'total_count', 'out_of_order_throws', 'empty_map', 'second_type_mismatch', 'type_name_lines', 'no_lines_on_throw', 'extra_type_throws']

EXPECTED_EXPRS = ['    public void logContent(){', '        for(Seq<Content> arr : contentMap){', '                int id = arr.get(i).id;', '                    throw new IllegalArgumentException("Out-of-order IDs for content \'" + arr.get(i) + "\' (expected " + i + " but got " + id + ")");', '        Log.debug("--- CONTENT INFO ---");', '            Log.debug("[@]: loaded @", ContentType.all[k].name(), contentMap[k].size);', '        Log.debug("Total content loaded: @", Seq.with(ContentType.all).sum(c -> contentMap[c.ordinal()].size));', '        Log.debug("-------------------");']

INPUT_SYMBOLS = ['source_content_loader_log_content_input.content_map', 'source_content_loader_log_content_input.type_names', 'source_content_loader_log_content_result.throws', 'source_content_loader_log_content_result.error', 'source_content_loader_log_content_result.lines', 'source_content_loader_log_content_result.total']


class C08ContentLoaderLogContentTests(unittest.TestCase):
    def test_c08_content_loader_log_content_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.logContent()', ledger['N2730']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2730']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_log_content_state', ledger['N2730']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderLogContentProof', ledger['N2730']['runtime_proof'])
        for name in ['test_c08_content_loader_log_content_registration', 'test_all_c08_content_loader_log_content_input_evidence_is_exact', 'test_content_loader_log_content_state', 'test_reference_graph_and_actual_c08_content_loader_log_content']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2730']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_log_content_state'))
        self.assertTrue(ledger['N2730']['deferred_exprs'])

    def test_all_c08_content_loader_log_content_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_log_content_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2730']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_log_content_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_locales_current_locale_state('), state_text.index('static func source_content_loader_log_content_state('))
        self.assertLess(state_text.index('static func source_content_loader_log_content_state('), state_text.index('static func source_content_loader_get_last_added_state('))
        self.assertIn('static func source_content_loader_log_content_state(content_map: Array, type_names: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_log_content(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderLogContentProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_LOG_CONTENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
