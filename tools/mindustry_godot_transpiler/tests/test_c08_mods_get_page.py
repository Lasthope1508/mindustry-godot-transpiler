import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsGetPageProof.gd'

PROOF_KEYS = ['get_page_environment', 'get_page_override_environment', 'get_page_rubble', 'get_page_ui', 'get_page_main', 'get_page_environment_first', 'get_page_one_key_envelope', 'get_page_deterministic']

EXPECTED_EXPRS = ['    private PageType getPage(Fi file){', '        String path = file.path();', '        return', '            path.contains("sprites/blocks/environment") || path.contains("sprites-override/blocks/environment") ? PageType.environment :', '            path.contains("sprites/rubble") || path.contains("sprites-override/rubble") ? PageType.rubble :', '            path.contains("sprites/ui") || path.contains("sprites-override/ui") ? PageType.ui :', '            PageType.main;', 'public class Mods implements Loadable{']


class C08ModsGetPageTests(unittest.TestCase):
    def test_c08_mods_get_page_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Mods.getPage(Fi) (mod/Mods.java) is one
        # of the thirteen bundled misc accessors
        # of N2651 (batch C8-35 SLOT-A2, Tier A).
        self.assertIn(
            'Mods.getPage(Fi)',
            ledger['N2651']['java_method'],
        )
        for symbol_name in ['source_mods_get_page_state_input.path', 'source_mods_get_page_state_result.page']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2651']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_mods_get_page_state',
            ledger['N2651']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModsGetPageProof',
            ledger['N2651']['runtime_proof'],
        )
        for name in ['test_c08_mods_get_page_registration', 'test_all_c08_mods_get_page_input_evidence_is_exact', 'test_mods_get_page_state', 'test_reference_graph_and_actual_c08_mods_get_page']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2651']['tests'])
        for symbol_name in ['source_mods_get_page_state_input.path', 'source_mods_get_page_state_result.page']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_get_page_state'))
        self.assertTrue(ledger['N2651']['deferred_exprs'])

    def test_all_c08_mods_get_page_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_mods_get_page_state_input.path', 'source_mods_get_page_state_result.page']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_get_page_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2651']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_get_page_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # Mods.getPage(Fi) (mod/Mods.java):
        # the GD function follows the frame of the
        # C8-30 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_mods_get_page_state(path: String) -> Dictionary:', state_text)
        self.assertIn('return {"page": "environment"}', state_text)
        self.assertLess(state_text.index('static func source_mods_get_mod_string_state'), state_text.index('static func source_mods_get_page_state'))
        self.assertLess(state_text.index('static func source_mods_get_page_state'), state_text.index('static func source_mods_has_scripts_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_get_page(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsGetPageProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_GET_PAGE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
