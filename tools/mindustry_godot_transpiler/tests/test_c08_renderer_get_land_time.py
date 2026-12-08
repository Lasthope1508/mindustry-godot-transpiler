import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RENDERER_STATE = ROOT / 'godot-mindustry/src/game/SourceRendererState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RendererGetLandTimeProof.gd'

PROOF_KEYS = [
    'land_time_is_input',
    'land_time_is_float',
    'land_time_zero',
    'land_time_negative_passes_through',
    'land_time_returns_one_key_envelope',
    'land_time_result_has_land_time_key',
    'land_time_deterministic',
    'land_time_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public float getLandTime(){',
    '        return landTime;',
    'public class Renderer implements ApplicationListener{',
]


class C08RendererGetLandTimeTests(unittest.TestCase):
    def test_c08_renderer_get_land_time_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Renderer.getLandTime() (Renderer.java:544-545) is one of
        # the thirteen bundled methods of N2612
        # (batch C8-27 SLOT-A2, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Renderer.getLandTime()',
            ledger['N2612']['java_method'],
        )
        for symbol_name in [
            'source_renderer_get_land_time_state_input.land_time',
            'source_renderer_get_land_time_state_result.land_time',
        ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2612']['source_symbols'],
                )
        self.assertIn(
            'SourceRendererState.source_renderer_get_land_time_state',
            ledger['N2612']['godot_owner'],
        )
        self.assertIn(
            '/root/C08RendererGetLandTimeProof',
            ledger['N2612']['runtime_proof'],
        )
        for name in [
            'test_c08_renderer_get_land_time_registration',
            'test_all_c08_renderer_get_land_time_input_evidence_is_exact',
            'test_renderer_get_land_time_state',
            'test_reference_graph_and_actual_c08_renderer_get_land_time',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2612']['tests'])
        for symbol_name in [
            'source_renderer_get_land_time_state_input.land_time',
            'source_renderer_get_land_time_state_result.land_time',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_get_land_time_state'))
        self.assertTrue(ledger['N2612']['deferred_exprs'])

    def test_all_c08_renderer_get_land_time_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_renderer_get_land_time_state_input.land_time',
            'source_renderer_get_land_time_state_result.land_time',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceRendererState.source_renderer_get_land_time_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Renderer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2612']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_renderer_get_land_time_state(self):
        gd_state = RENDERER_STATE.read_text(encoding='utf-8')
        # Renderer.getLandTime() (Renderer.java:544-545):
        # the GD function follows the frame of the
        # C8-27 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_renderer_get_land_time_state(land_time: float) -> Dictionary:', gd_state)
        self.assertIn('return {"land_time": land_time}', gd_state)
        self.assertLess(gd_state.index('static func source_renderer_is_launching_state'), gd_state.index('static func source_renderer_get_land_time_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_renderer_get_land_time(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RendererGetLandTimeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RENDERER_GET_LAND_TIME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
