import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeSpawnXyDefaultProof.gd'

PROOF_KEYS = ['unit_type_spawn_xy_default_team', 'unit_type_spawn_xy_default_rotation_zero', 'unit_type_spawn_xy_default_xy', 'unit_type_spawn_xy_default_cons_null', 'unit_type_spawn_xy_default_chain_order', 'unit_type_spawn_xy_default_chain_length', 'unit_type_spawn_xy_default_delegate_team', 'unit_type_spawn_xy_default_negative_coords']

EXPECTED_EXPRS = ['    public Unit spawn(float x, float y){', '        return spawn(state.rules.defaultTeam, x, y);', '    }']

INPUT_SYMBOLS = ['source_unit_type_spawn_xy_default_state_input.default_team', 'source_unit_type_spawn_xy_default_state_input.x', 'source_unit_type_spawn_xy_default_state_input.y', 'source_unit_type_spawn_xy_default_state_result.team', 'source_unit_type_spawn_xy_default_state_result.x', 'source_unit_type_spawn_xy_default_state_result.y', 'source_unit_type_spawn_xy_default_state_result.rotation', 'source_unit_type_spawn_xy_default_state_result.cons', 'source_unit_type_spawn_xy_default_state_result.chain', 'source_unit_type_spawn_xy_default_state_result.delegate_op']


class C08UnitTypeSpawnXyDefaultTests(unittest.TestCase):
    def test_c08_unit_type_spawn_xy_default_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.spawn(float, float)', ledger['N2783']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2783']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_spawn_xy_default_state', ledger['N2783']['godot_owner'])
        self.assertIn('/root/C08UnitTypeSpawnXyDefaultProof', ledger['N2783']['runtime_proof'])
        for name in ['test_c08_unit_type_spawn_xy_default_registration', 'test_all_c08_unit_type_spawn_xy_default_input_evidence_is_exact', 'test_unit_type_spawn_xy_default_state', 'test_reference_graph_and_actual_c08_unit_type_spawn_xy_default']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2783']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_spawn_xy_default_state'))
        self.assertTrue(ledger['N2783']['deferred_exprs'])

    def test_all_c08_unit_type_spawn_xy_default_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_spawn_xy_default_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2783']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_spawn_xy_default_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_spawn_xy_default_state(default_team: Variant, x: float, y: float) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_unit_type_spawn_xy_state('),
            state.index('static func source_unit_type_spawn_xy_default_state('),
        )
        self.assertLess(
            state.index('static func source_unit_type_spawn_xy_default_state('),
            state.index('static func source_unit_type_spawn_team_position_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_spawn_xy_default(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeSpawnXyDefaultProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_SPAWN_XY_DEFAULT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
