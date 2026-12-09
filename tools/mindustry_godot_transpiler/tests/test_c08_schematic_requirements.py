import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCHEMATIC_STATE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicRequirementsProof.gd'

PROOF_KEYS = ['req_single_stack', 'req_sums_same_item', 'req_multiple_items', 'req_empty_tiles', 'req_empty_tile_ignored', 'req_returns_one_key_envelope', 'req_deterministic', 'req_stateless_across_calls']

EXPECTED_EXPRS = ['    public ItemSeq requirements(){', '        ItemSeq requirements = new ItemSeq();', '                requirements.add(stack.item, stack.amount);', '        return requirements;', 'public class Schematic implements Publishable, Comparable<Schematic>{']


class C08SchematicRequirementsTests(unittest.TestCase):
    def test_c08_schematic_requirements_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Schematic.requirements() (Schematic.java:41-51)
        # is one of the six bundled game/objectives
        # methods of N2658 (batch C8-36 SLOT-B7,
        # Tier B, canonical-only). ItemSeq
        # accumulation over precomputed per-tile
        # requirements; GD returns the accumulated
        # item->amount dictionary.
        self.assertIn(
            'Schematic.requirements()',
            ledger['N2658']['java_method'],
        )
        for symbol_name in ['source_schematic_requirements_state_input.tile_requirements', 'source_schematic_requirements_state_result.requirements']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2658']['source_symbols'],
                )
        self.assertIn(
            'SourceSchematicState.source_schematic_requirements_state',
            ledger['N2658']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SchematicRequirementsProof',
            ledger['N2658']['runtime_proof'],
        )
        for name in ['test_c08_schematic_requirements_registration', 'test_all_c08_schematic_requirements_input_evidence_is_exact', 'test_schematic_requirements_state', 'test_reference_graph_and_actual_c08_schematic_requirements']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2658']['tests'])
        for symbol_name in ['source_schematic_requirements_state_input.tile_requirements', 'source_schematic_requirements_state_result.requirements']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_requirements_state'))
        self.assertTrue(ledger['N2658']['deferred_exprs'])

    def test_all_c08_schematic_requirements_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_schematic_requirements_state_input.tile_requirements', 'source_schematic_requirements_state_result.requirements']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_requirements_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2658']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematic_requirements_state(self):
        schematic_state = SCHEMATIC_STATE.read_text(encoding='utf-8')
        # Schematic.requirements() (Schematic.java:41-51):
        # every tile's block requirements are added
        # into one ItemSeq; GD accumulates the same
        # amounts into a dictionary. After
        # powerConsumption (Java 37) and before
        # hasCore (Java 53) in Java order.
        for line in ['static func source_schematic_requirements_state(tile_requirements: Array) -> Dictionary:', 'return {"requirements": accumulated}']:
            with self.subTest(line=line):
                self.assertIn(line, schematic_state)
        # Placement: requirements sits after
        # powerConsumption and before hasCore.
        self.assertLess(
            schematic_state.index('static func source_schematic_power_consumption_state('),
            schematic_state.index('static func source_schematic_requirements_state('),
        )
        self.assertLess(
            schematic_state.index('static func source_schematic_requirements_state('),
            schematic_state.index('static func source_schematic_has_core_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematic_requirements(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicRequirementsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATIC_REQUIREMENTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
