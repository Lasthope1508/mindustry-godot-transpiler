import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloTechTreeLoadProof.gd'

PROOF_KEYS = ['full_count_order', 'root_and_children', 'objectives_pinned', 'parents_pinned', 'kind_counts', 'produce_tail', 'throw_first_leg', 'throw_last_leg']

EXPECTED_EXPRS = ['    public static void load(){', '        Planets.serpulo.techTree = nodeRoot("serpulo", coreShard, () -> {', '            node(conveyor, () -> {', '                        node(advancedLaunchPad, Seq.with(new SectorComplete(extractionOutpost)), () -> {', '            node(coreFoundation, () -> {', '            node(mechanicalDrill, () -> {', '            node(duo, () -> {', '            node(groundFactory, () -> {', '            node(groundZero, () -> {', '            nodeProduce(Items.copper, () -> {']

INPUT_SYMBOLS = ['source_serpulo_tech_tree_load_state_input.throw_at', 'source_serpulo_tech_tree_load_state_input.error', 'source_serpulo_tech_tree_load_state_result.assignments', 'source_serpulo_tech_tree_load_state_result.kinds', 'source_serpulo_tech_tree_load_state_result.parents', 'source_serpulo_tech_tree_load_state_result.objectives', 'source_serpulo_tech_tree_load_state_result.root_name', 'source_serpulo_tech_tree_load_state_result.root_content', 'source_serpulo_tech_tree_load_state_result.tech_tree_assigned', 'source_serpulo_tech_tree_load_state_result.throws', 'source_serpulo_tech_tree_load_state_result.completed']


class C08SerpuloTechTreeLoadTests(unittest.TestCase):
    def test_c08_serpulo_tech_tree_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloTechTree.load()', ledger['N2846']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2846']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_serpulo_tech_tree_load_state', ledger['N2846']['godot_owner'])
        self.assertIn('/root/C08SerpuloTechTreeLoadProof', ledger['N2846']['runtime_proof'])
        for name in ['test_c08_serpulo_tech_tree_load_registration', 'test_all_c08_serpulo_tech_tree_load_input_evidence_is_exact', 'test_serpulo_tech_tree_load_state', 'test_reference_graph_and_actual_c08_serpulo_tech_tree_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2846']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTechTreeState.source_serpulo_tech_tree_load_state'))
        self.assertTrue(ledger['N2846']['deferred_exprs'])

    def test_all_c08_serpulo_tech_tree_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_serpulo_tech_tree_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/SerpuloTechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2846']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_tech_tree_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_serpulo_tech_tree_load_state(', state)
        self.assertLess(state.index('static func source_erekir_tech_tree_load_state('), state.index('static func source_serpulo_tech_tree_load_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_tech_tree_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloTechTreeLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_TECH_TREE_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
