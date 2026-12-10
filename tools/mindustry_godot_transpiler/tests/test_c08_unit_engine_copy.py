import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitEngineCopyProof.gd'

PROOF_KEYS = [
    "copy_returns_same_x",
    "copy_returns_same_y",
    "copy_returns_same_radius",
    "copy_returns_same_rotation",
    "copy_returns_four_keys",
    "copy_deterministic",
    "copy_stateless_across_calls",
    "copy_result_has_all_fields"
]

EXPECTED_EXPRS = [
    "        public UnitEngine copy(){",
    "                return (UnitEngine)clone();",
    "    public static class UnitEngine implements Cloneable{",
    "        public float x, y, radius, rotation;"
]

INPUT_SYMBOLS = [
    "source_unit_engine_copy_input.x",
    "source_unit_engine_copy_input.y",
    "source_unit_engine_copy_input.radius",
    "source_unit_engine_copy_input.rotation",
    "source_unit_engine_copy_result.x",
    "source_unit_engine_copy_result.y",
    "source_unit_engine_copy_result.radius",
    "source_unit_engine_copy_result.rotation"
]


class C08UnitEngineCopyTests(unittest.TestCase):
    def test_c08_unit_engine_copy_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UnitType.UnitEngine.copy() (core/src/mindustry/type/UnitType.java)
        # is one of the thirteen bundled methods of N2668 (batch C8-38, C8-31 SLOT-A2, Tier A):
        #             public UnitEngine copy(){
        # return (UnitEngine)clone();
        self.assertIn(
            'UnitType.UnitEngine.copy()',
            ledger['N2668']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2668']['source_symbols'],
                )
        self.assertIn(
            'SourceUnitTypeState.source_unit_engine_copy_state',
            ledger['N2668']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UnitEngineCopyProof',
            ledger['N2668']['runtime_proof'],
        )
        for name in [
        "test_c08_unit_engine_copy_registration",
        "test_all_c08_unit_engine_copy_input_evidence_is_exact",
        "test_unit_engine_copy_state",
        "test_reference_graph_and_actual_c08_unit_engine_copy"
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2668']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_engine_copy_state'))
        self.assertTrue(ledger['N2668']['deferred_exprs'])

    def test_all_c08_unit_engine_copy_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_engine_copy_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2668']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_engine_copy_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_unit_type_research_requirements_state'), state_text.index('static func source_unit_engine_copy_state'))
        self.assertLess(state_text.index('static func source_unit_engine_copy_state'), state_text.index('static func generated_create_controller_bridge_state'))
        self.assertIn('static func source_unit_engine_copy_state(x: float, y: float, radius: float, rotation: float) -> Dictionary:', state_text)
        self.assertIn('return {"x": x, "y": y, "radius": radius, "rotation": rotation}', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_engine_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitEngineCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_ENGINE_COPY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
