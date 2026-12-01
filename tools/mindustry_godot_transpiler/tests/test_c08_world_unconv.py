import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORLD_STATE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
UNCONV_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldUnconvProof.gd'

PROOF_KEYS = [
    'unconv_zero_returns_positive_zero',
    'unconv_negative_zero_keeps_sign',
    'unconv_positive_coord_scales',
    'unconv_negative_coord_scales',
    'unconv_fractional_coord_exact',
    'unconv_inexact_value_approx',
    'unconv_tilesize_input_scales',
    'unconv_returns_one_key_envelope',
]


class C08WorldUnconvTests(unittest.TestCase):
    def test_c08_world_unconv_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2556']['godot_owner'], 'SourceWorldState.source_world_unconv_state')
        # World.unconv(float) (World.java:170-172)
        # is one pure multiplication -- `return
        # coord * tilesize;` -- tile coordinates
        # to world coordinates, the multiply
        # direction of the conv/unconv pair.
        # tilesize is the Vars constant
        # (Vars.java:135, `public static final int
        # tilesize = 8`, via `import static
        # mindustry.Vars.*` in World.java:28) and
        # is passed in as a precomputed float
        # input, not hard-coded. This method is
        # CLEAN -- its body is 0-hit in the
        # ledger, no twin-register: World.conv
        # (World.java:165-167, the divide
        # direction) is a twin of
        # N638/N1078/N2284/N2293 and is NOT
        # ported here; the single 'unconv' hit in
        # the ledger is N2264's call-site
        # exact_expr (a consumer), not this
        # definition.
        self.assertEqual(
            ledger['N2556']['java_method'],
            'World.unconv(float)',
        )
        self.assertEqual(
            ledger['N2556']['source_symbols'],
            [
                'source_world_unconv_state_input.coord',
                'source_world_unconv_state_input.tilesize',
                'source_world_unconv_state_result.world_coord',
            ],
        )
        for name in ledger['N2556']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_unconv_state'))
        self.assertEqual(ledger['N2556']['runtime_proof'], '/root/C08WorldUnconvProof')
        self.assertEqual(
            ledger['N2556']['tests'],
            [
                'test_c08_world_unconv_registration',
                'test_all_c08_world_unconv_input_evidence_is_exact',
                'test_world_unconv_state',
                'test_reference_graph_and_actual_c08_world_unconv',
            ],
        )
        self.assertTrue(ledger['N2556']['deferred_exprs'])

    def test_all_c08_world_unconv_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2556']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_unconv_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in ledger['N2556']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_world_unconv_state(self):
        world_state = WORLD_STATE.read_text(encoding='utf-8')
        # World.unconv(float) (World.java:170-172):
        # a single multiplication -- `return coord
        # * tilesize;` -- with tilesize as a
        # precomputed float input (Vars.java:135).
        # The first function of the new file
        # SourceWorldState.gd (World has no GD
        # home of its own yet).
        self.assertIn('static func source_world_unconv_state(coord: float, tilesize: float) -> Dictionary:', world_state)
        self.assertIn('return {"world_coord": float(coord * tilesize)}', world_state)
        proof = UNCONV_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_unconv(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldUnconvProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_UNCONV_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
