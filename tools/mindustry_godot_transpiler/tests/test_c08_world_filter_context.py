import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORLD_STATE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldFilterContextProof.gd'

PROOF_KEYS = [
    'filter_context_kind_is_filter',
    'filter_context_carries_map_id',
    'filter_context_is_dictionary',
    'filter_context_has_exactly_two_keys',
    'filter_context_returns_one_key_envelope',
    'filter_context_result_has_context_key',
    'filter_context_deterministic',
    'filter_context_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public Context filterContext(Map map){',
    '        return new FilterContext(map);',
    'public class World{',
]


class C08WorldFilterContextTests(unittest.TestCase):
    def test_c08_world_filter_context_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # World.filterContext(Map) (World.java:337-338) is one of
        # the eleven bundled methods of N2613
        # (batch C8-27 SLOT-A3, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'World.filterContext(Map)',
            ledger['N2613']['java_method'],
        )
        for symbol_name in [
            'source_world_filter_context_state_input.map_id',
            'source_world_filter_context_state_result.context',
]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2613']['source_symbols'],
                )
        self.assertIn(
            'SourceWorldState.source_world_filter_context_state',
            ledger['N2613']['godot_owner'],
        )
        self.assertIn(
            '/root/C08WorldFilterContextProof',
            ledger['N2613']['runtime_proof'],
        )
        for name in [
            'test_c08_world_filter_context_registration',
            'test_all_c08_world_filter_context_input_evidence_is_exact',
            'test_world_filter_context_state',
            'test_reference_graph_and_actual_c08_world_filter_context',
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2613']['tests'])
        for symbol_name in [
            'source_world_filter_context_state_input.map_id',
            'source_world_filter_context_state_result.context',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_filter_context_state'))
        self.assertTrue(ledger['N2613']['deferred_exprs'])

    def test_all_c08_world_filter_context_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_world_filter_context_state_input.map_id',
            'source_world_filter_context_state_result.context',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_filter_context_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2613']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_filter_context_state(self):
        gd_state = WORLD_STATE.read_text(encoding='utf-8')
        # World.filterContext(Map) (World.java:337-338):
        # the GD function follows the frame of the
        # C8-27 SLOT-A3 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_world_filter_context_state(map_id: int) -> Dictionary:', gd_state)
        self.assertIn('return {"context": {"kind": "filter", "map": map_id}}', gd_state)
        self.assertLess(gd_state.index('static func source_world_is_generating_state('), gd_state.index('static func source_world_filter_context_state('))
        self.assertLess(gd_state.index('static func source_world_filter_context_state('), gd_state.index('static func source_world_make_sector_context_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_filter_context(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldFilterContextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_FILTER_CONTEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
