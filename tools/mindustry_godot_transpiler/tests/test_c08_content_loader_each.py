import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderEachProof.gd'

PROOF_KEYS = ['each_ordinal_order', 'each_seq_order', 'each_empty_seqs_skipped', 'each_empty_map_empty', 'each_identity_preserved', 'each_count_total', 'each_input_not_mutated', 'each_single']

EXPECTED_EXPRS = ['    public void each(Cons<Content> cons){', '        for(Seq<Content> seq : contentMap){', '            seq.each(cons);', 'public class ContentLoader{']

INPUT_SYMBOLS = ['source_content_loader_each_input.content_map', 'source_content_loader_each_result.visited']


class C08ContentLoaderEachTests(unittest.TestCase):
    def test_c08_content_loader_each_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.each(Cons<Content>)', ledger['N2703']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2703']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_each_state', ledger['N2703']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderEachProof', ledger['N2703']['runtime_proof'])
        for name in ['test_c08_content_loader_each_registration', 'test_all_c08_content_loader_each_input_evidence_is_exact', 'test_content_loader_each_state', 'test_reference_graph_and_actual_c08_content_loader_each']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2703']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_each_state'))
        self.assertTrue(ledger['N2703']['deferred_exprs'])

    def test_all_c08_content_loader_each_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_each_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2703']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_each_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_loader_get_content_map_state('), state_text.index('static func source_content_loader_each_state('))
        self.assertLess(state_text.index('static func source_content_loader_each_state('), state_text.index('static func source_content_loader_get_by_name_state('))
        self.assertIn('static func source_content_loader_each_state(content_map: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_each(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderEachProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_EACH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
