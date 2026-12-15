import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechNodeIconProof.gd'

PROOF_KEYS = ['tech_node_icon_present_identity', 'tech_node_icon_null_creates', 'tech_node_icon_ui_icon_identity', 'tech_node_icon_created_flag', 'tech_node_icon_repeat_created', 'tech_node_icon_null_ui_icon', 'tech_node_icon_result_shape', 'tech_node_icon_dict_unchanged']

EXPECTED_EXPRS = ['        public Drawable icon(){', '            return icon == null ? new TextureRegionDrawable(content.uiIcon) : icon;']

INPUT_SYMBOLS = ['source_tech_node_icon_state_input.icon', 'source_tech_node_icon_state_input.content_ui_icon', 'source_tech_node_icon_state_result.icon', 'source_tech_node_icon_state_result.created']


class C08TechNodeIconTests(unittest.TestCase):
    def test_c08_tech_node_icon_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TechTree.TechNode.icon()', ledger['N2802']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2802']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_tech_node_icon_state', ledger['N2802']['godot_owner'])
        self.assertIn('/root/C08TechNodeIconProof', ledger['N2802']['runtime_proof'])
        for name in ['test_c08_tech_node_icon_registration', 'test_all_c08_tech_node_icon_input_evidence_is_exact', 'test_tech_node_icon_state', 'test_reference_graph_and_actual_c08_tech_node_icon']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2802']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTechTreeState.source_tech_node_icon_state'))
        self.assertTrue(ledger['N2802']['deferred_exprs'])

    def test_all_c08_tech_node_icon_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_node_icon_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2802']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_node_icon_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_tech_node_icon_state(icon: Variant, content_ui_icon: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_tech_node_add_planet_state('),
            state.index('static func source_tech_node_icon_state('),
        )
        self.assertLess(
            state.index('static func source_tech_node_icon_state('),
            state.index('static func source_tech_node_setup_requirements_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_node_icon(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechNodeIconProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_NODE_ICON_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
