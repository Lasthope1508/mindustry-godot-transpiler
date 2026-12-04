import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORLD_STATE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
IS_GENERATING_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldIsGeneratingProof.gd'

PROOF_KEYS = [
    'is_generating_true_returns_true',
    'is_generating_false_returns_false',
    'is_generating_returns_bool_not_int',
    'is_generating_different_inputs_differ',
    'is_generating_stateless_across_calls',
    'is_generating_input_not_hardcoded',
    'is_generating_returns_one_key_envelope',
    'is_generating_matches_input_exactly',
]


class C08WorldIsGeneratingTests(unittest.TestCase):
    def test_c08_world_is_generating_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2580']['godot_owner'], 'SourceWorldState.source_world_is_generating_state')
        # World.isGenerating() (World.java:248-250) is
        # a pure field accessor -- `return
        # generating;` -- into the private boolean
        # field `generating` (World.java:37,
        # `private boolean generating, invalidMap;`).
        # The decl `isGenerating()` appears TWICE
        # in World.java -- the outer method at 248
        # (this slot) and the inner `Context`
        # override at 612 (`return
        # World.this.isGenerating();`, a delegate
        # back to the outer method, a different
        # method of the inner class, NOT this
        # slot). Only the outer body `return
        # generating;` is ported here. This method
        # is CLEAN -- its body is 0-hit in the
        # ledger, no twin-register: World.conv
        # (World.java:165-167) is a twin of
        # N638/N1078/N2284/N2293 and World.toTile
        # (World.java:174-176) is a twin of
        # N918/N1401-N1404, neither is ported
        # here. World.isInvalidMap()
        # (World.java:60-62) is the pair of this
        # method (same field line) and is NOT
        # ported here -- it is a later slice.
        self.assertEqual(
            ledger['N2580']['java_method'],
            'World.isGenerating()',
        )
        self.assertEqual(
            ledger['N2580']['source_symbols'],
            [
                'source_world_is_generating_state_input.generating',
                'source_world_is_generating_state_result.is_generating',
            ],
        )
        for name in ledger['N2580']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_is_generating_state'))
        self.assertEqual(ledger['N2580']['runtime_proof'], '/root/C08WorldIsGeneratingProof')
        self.assertEqual(
            ledger['N2580']['tests'],
            [
                'test_c08_world_is_generating_registration',
                'test_all_c08_world_is_generating_input_evidence_is_exact',
                'test_world_is_generating_state',
                'test_reference_graph_and_actual_c08_world_is_generating',
            ],
        )
        self.assertTrue(ledger['N2580']['deferred_exprs'])

    def test_all_c08_world_is_generating_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2580']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_is_generating_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in ledger['N2580']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, upstream, expr)

    def test_world_is_generating_state(self):
        world_state = WORLD_STATE.read_text(encoding='utf-8')
        # World.isGenerating() (World.java:248-250):
        # a pure field accessor -- the GD function
        # takes the precomputed bool `generating`
        # input and returns it unchanged in the
        # one-key envelope. After packArray per
        # Java order (178 < 248), the last function
        # of the file; the inner Context override
        # (612) is NOT ported.
        self.assertIn('static func source_world_is_generating_state(generating: bool) -> Dictionary:', world_state)
        self.assertIn('return {"is_generating": generating}', world_state)
        self.assertLess(
            world_state.index('static func source_world_pack_array_state('),
            world_state.index('static func source_world_is_generating_state('),
        )
        proof = IS_GENERATING_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_is_generating(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldIsGeneratingProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_IS_GENERATING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
