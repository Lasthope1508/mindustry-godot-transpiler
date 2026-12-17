import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorDamageApplyProof.gd'

PROOF_KEYS = ['sector_damage_frontier', 'sector_damage_no_core_no_path', 'sector_damage_removal_target', 'sector_damage_full_kills_cores', 'sector_damage_propagation_damage', 'sector_damage_core_clamp', 'sector_damage_low_fraction_no_phase2', 'sector_damage_keys']

EXPECTED_EXPRS = ['    public static void apply(float fraction){', '                frontier.add(tile);', '                float targetHealth = totalHealth * fraction;', '        if(fraction >= 1){', '        float falloff = (fraction) / (Math.max(tiles.width, tiles.height) * Mathf.sqrt2);', '        if(fraction > 0.15f){']

INPUT_SYMBOLS = ['source_sector_damage_apply_state_input.fraction', 'source_sector_damage_apply_state_input.width', 'source_sector_damage_apply_state_input.height', 'source_sector_damage_apply_state_input.tiles', 'source_sector_damage_apply_state_input.core_present', 'source_sector_damage_apply_state_input.core_key', 'source_sector_damage_apply_state_input.paths', 'source_sector_damage_apply_state_input.chance_results', 'source_sector_damage_apply_state_result.frontier', 'source_sector_damage_apply_state_result.values', 'source_sector_damage_apply_state_result.ops', 'source_sector_damage_apply_state_result.peak', 'source_sector_damage_apply_state_result.final_health', 'source_sector_damage_apply_state_result.falloff']


class C08SectorDamageApplyTests(unittest.TestCase):
    def test_c08_sector_damage_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorDamage.apply(float)', ledger['N2831']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2831']['source_symbols'])
        self.assertIn('SourceMapsState.source_sector_damage_apply_state', ledger['N2831']['godot_owner'])
        self.assertIn('/root/C08SectorDamageApplyProof', ledger['N2831']['runtime_proof'])
        for name in ['test_c08_sector_damage_apply_registration', 'test_all_c08_sector_damage_apply_input_evidence_is_exact', 'test_sector_damage_apply_state', 'test_reference_graph_and_actual_c08_sector_damage_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2831']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_sector_damage_apply_state'))
        self.assertTrue(ledger['N2831']['deferred_exprs'])

    def test_all_c08_sector_damage_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_sector_damage_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/SectorDamage.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2831']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_damage_apply_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_sector_damage_apply_state(fraction: float, width: int, height: int, tiles: Array, core_present: bool, core_key: String, paths: Dictionary, chance_results: Dictionary) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_sector_damage_apply_state('),
            state.index('static func source_sector_damage_cost_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_damage_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorDamageApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_DAMAGE_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
