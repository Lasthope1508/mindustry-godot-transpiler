import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08CellLiquidUpdateProof.gd'

PROOF_KEYS = ['cell_liquid_update_fire_off_no_op', 'cell_liquid_update_no_spread_target', 'cell_liquid_update_corner_remove_deposit', 'cell_liquid_update_threshold_strict', 'cell_liquid_update_center_spread_damage', 'cell_liquid_update_nearby_puddle_transfer', 'cell_liquid_update_nearby_puddle_remove_deposit', 'cell_liquid_update_neoplasm_event']

EXPECTED_EXPRS = ['    public void update(Puddle puddle){', '        if(!Vars.state.rules.fire) return;', '            float scaling = Mathf.pow(Mathf.clamp(puddle.amount / maxLiquid), 2f);', '                    tile.build.liquids.remove(spreadTarget, amount * removeScaling);', '                float amountSpread = Math.min(puddle.tile.build.liquids.get(spreadTarget) * spreadConversion, maxSpread * Time.delta) / 2f;', '            if(reacted && this == Liquids.neoplasm){']

INPUT_SYMBOLS = ['source_cell_liquid_update_state_input.fire', 'source_cell_liquid_update_state_input.spread_target_present', 'source_cell_liquid_update_state_input.max_spread', 'source_cell_liquid_update_state_input.spread_conversion', 'source_cell_liquid_update_state_input.spread_damage', 'source_cell_liquid_update_state_input.remove_scaling', 'source_cell_liquid_update_state_input.max_liquid', 'source_cell_liquid_update_state_input.delta', 'source_cell_liquid_update_state_input.puddle_amount', 'source_cell_liquid_update_state_input.is_neoplasm', 'source_cell_liquid_update_state_input.corner_neighbors', 'source_cell_liquid_update_state_input.center_build', 'source_cell_liquid_update_state_input.cardinal_neighbors', 'source_cell_liquid_update_state_input.nearby_puddles', 'source_cell_liquid_update_state_result.ops', 'source_cell_liquid_update_state_result.puddle_amount', 'source_cell_liquid_update_state_result.reacted', 'source_cell_liquid_update_state_result.scaling']


class C08CellLiquidUpdateTests(unittest.TestCase):
    def test_c08_cell_liquid_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('CellLiquid.update(Puddle)', ledger['N2802']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2802']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_cell_liquid_update_state', ledger['N2802']['godot_owner'])
        self.assertIn('/root/C08CellLiquidUpdateProof', ledger['N2802']['runtime_proof'])
        for name in ['test_c08_cell_liquid_update_registration', 'test_all_c08_cell_liquid_update_input_evidence_is_exact', 'test_cell_liquid_update_state', 'test_reference_graph_and_actual_c08_cell_liquid_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2802']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_cell_liquid_update_state'))
        self.assertTrue(ledger['N2802']['deferred_exprs'])

    def test_all_c08_cell_liquid_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_cell_liquid_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/CellLiquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2802']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_cell_liquid_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_cell_liquid_update_state(fire: bool, spread_target_present: bool, max_spread: float, spread_conversion: float, spread_damage: float, remove_scaling: float, max_liquid: float, delta: float, puddle_amount: float, is_neoplasm: bool, corner_neighbors: Array, center_build: Dictionary, cardinal_neighbors: Array, nearby_puddles: Array) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_liquid_react_state('),
            state.index('static func source_cell_liquid_update_state('),
        )
        self.assertLess(
            state.index('static func source_cell_liquid_update_state('),
            state.index('static func source_cell_liquid_react_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_cell_liquid_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08CellLiquidUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CELL_LIQUID_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
