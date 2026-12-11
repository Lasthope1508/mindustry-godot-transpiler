import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechNodeAddPlanetProof.gd'

PROOF_KEYS = ['tech_node_add_planet_all_nodes', 'tech_node_add_planet_self', 'tech_node_add_planet_visited', 'tech_node_add_planet_subtree_only', 'tech_node_add_planet_duplicate_kept', 'tech_node_add_planet_tabs_untouched', 'tech_node_add_planet_input_untouched', 'tech_node_add_planet_deterministic']

EXPECTED_EXPRS = ['        public void addPlanet(Planet planet){', '            each(node -> node.content.shownPlanets.add(planet));']

INPUT_SYMBOLS = ['source_tech_node_add_planet_input.nodes', 'source_tech_node_add_planet_input.root_index', 'source_tech_node_add_planet_input.planet', 'source_tech_node_add_planet_result.nodes', 'source_tech_node_add_planet_result.visited']


class C08TechNodeAddPlanetTests(unittest.TestCase):
    def test_c08_tech_node_add_planet_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TechTree.TechNode.addPlanet(Planet)', ledger['N2705']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2705']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_tech_node_add_planet_state', ledger['N2705']['godot_owner'])
        self.assertIn('/root/C08TechNodeAddPlanetProof', ledger['N2705']['runtime_proof'])
        for name in ['test_c08_tech_node_add_planet_registration', 'test_all_c08_tech_node_add_planet_input_evidence_is_exact', 'test_tech_node_add_planet_state', 'test_reference_graph_and_actual_c08_tech_node_add_planet']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2705']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_node_add_planet_state'))
        self.assertTrue(ledger['N2705']['deferred_exprs'])

    def test_all_c08_tech_node_add_planet_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_node_add_planet_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2705']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_node_add_planet_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_tech_node_add_database_tab_state('), state_text.index('static func source_tech_node_add_planet_state('))
        self.assertLess(state_text.index('static func source_tech_node_add_planet_state('), state_text.index('static func source_tech_node_remove_state('))
        self.assertIn('static func source_tech_node_add_planet_state(nodes: Array, root_index: int, planet: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_node_add_planet(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechNodeAddPlanetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_NODE_ADD_PLANET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
