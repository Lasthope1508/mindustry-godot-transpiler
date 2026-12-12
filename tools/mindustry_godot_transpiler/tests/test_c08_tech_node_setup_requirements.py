import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechNodeSetupRequirementsProof.gd'

PROOF_KEYS = ['setup_requirements_finished_from_settings', 'setup_requirements_settings_absent_zero', 'setup_requirements_requirements_preserved', 'setup_requirements_settings_keys', 'setup_requirements_empty', 'setup_requirements_duplicate_items', 'setup_requirements_null_throws', 'setup_requirements_order_preserved']

EXPECTED_EXPRS = ['        public void setupRequirements(ItemStack[] requirements){', '            this.requirements = requirements;', '            this.finishedRequirements = new ItemStack[requirements.length];', '            for(int i = 0; i < requirements.length; i++){', '                finishedRequirements[i] = new ItemStack(requirements[i].item, Core.settings == null ? 0 : Core.settings.getInt("req-" + content.name + "-" + requirements[i].item.name));']

INPUT_SYMBOLS = ['source_tech_node_setup_requirements_input.requirements', 'source_tech_node_setup_requirements_input.content_name', 'source_tech_node_setup_requirements_input.settings_present', 'source_tech_node_setup_requirements_input.finished_amounts', 'source_tech_node_setup_requirements_result.requirements', 'source_tech_node_setup_requirements_result.finished_requirements', 'source_tech_node_setup_requirements_result.settings_keys', 'source_tech_node_setup_requirements_result.throws']


class C08TechNodeSetupRequirementsTests(unittest.TestCase):
    def test_c08_tech_node_setup_requirements_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TechTree.TechNode.setupRequirements(ItemStack[])', ledger['N2727']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2727']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_tech_node_setup_requirements_state', ledger['N2727']['godot_owner'])
        self.assertIn('/root/C08TechNodeSetupRequirementsProof', ledger['N2727']['runtime_proof'])
        for name in ['test_c08_tech_node_setup_requirements_registration', 'test_all_c08_tech_node_setup_requirements_input_evidence_is_exact', 'test_tech_node_setup_requirements_state', 'test_reference_graph_and_actual_c08_tech_node_setup_requirements']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2727']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_node_setup_requirements_state'))
        self.assertTrue(ledger['N2727']['deferred_exprs'])

    def test_all_c08_tech_node_setup_requirements_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_node_setup_requirements_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2727']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_node_setup_requirements_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_tech_node_add_planet_state('), state_text.index('static func source_tech_node_setup_requirements_state('))
        self.assertLess(state_text.index('static func source_tech_node_setup_requirements_state('), state_text.index('static func source_tech_node_reset_state('))
        self.assertIn('static func source_tech_node_setup_requirements_state(requirements: Variant, content_name: String, settings_present: bool, finished_amounts: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_node_setup_requirements(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechNodeSetupRequirementsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_NODE_SETUP_REQUIREMENTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
