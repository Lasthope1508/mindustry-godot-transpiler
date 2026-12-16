import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PublishableExtraTagsProof.gd'

PROOF_KEYS = ['pet_tags_empty', 'pet_tags_is_array', 'pet_capacity_zero', 'pet_repeat_empty', 'pet_tags_not_shared', 'pet_no_error_key', 'pet_result_is_dictionary', 'pet_tags_size_zero']

EXPECTED_EXPRS = ['    default Seq<String> extraTags(){', '        return new Seq<>(0);']

INPUT_SYMBOLS = ['source_publishable_extra_tags_state_result.tags', 'source_publishable_extra_tags_state_result.capacity']


class PublishableExtraTagsTests(unittest.TestCase):
    def test_c08_publishable_extra_tags_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Publishable.extraTags()', ledger['N2817']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2817']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_publishable_extra_tags_state', ledger['N2817']['godot_owner'])
        self.assertIn('/root/C08PublishableExtraTagsProof', ledger['N2817']['runtime_proof'])
        for name in ['test_c08_publishable_extra_tags_registration', 'test_all_c08_publishable_extra_tags_input_evidence_is_exact', 'test_publishable_extra_tags_state', 'test_reference_graph_and_actual_c08_publishable_extra_tags']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2817']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_publishable_extra_tags_state'))
        self.assertTrue(ledger['N2817']['deferred_exprs'])

    def test_all_c08_publishable_extra_tags_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_publishable_extra_tags_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Publishable.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2817']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_publishable_extra_tags_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_get_content_type_state('), state_text.index('static func source_publishable_extra_tags_state('))
        self.assertLess(state_text.index('static func source_publishable_extra_tags_state('), state_text.index('static func source_publishable_has_steam_id_state('))
        self.assertIn('static func source_publishable_extra_tags_state() -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_publishable_extra_tags(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PublishableExtraTagsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PUBLISHABLE_EXTRA_TAGS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
