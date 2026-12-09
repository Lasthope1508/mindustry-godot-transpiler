import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCEWORLDSTATE_STATE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
C08WORLDCONTEXTISGENERATINGPROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldContextIsGeneratingProof.gd'

PROOF_KEYS = [
    "is_generating_true_passthrough",
    "is_generating_false_passthrough",
    "is_generating_result_is_bool",
    "is_generating_is_bool_not_int",
    "is_generating_returns_one_key_envelope",
    "is_generating_result_has_is_generating_key",
    "is_generating_deterministic",
    "is_generating_not_null",
]

EXPECTED_EXPRS = [
    "        public boolean isGenerating(){",
    "            return World.this.isGenerating();",
    "    private class Context implements WorldContext{",
]

INPUT_SYMBOLS = [
    "source_world_context_is_generating_state_input.generating",
    "source_world_context_is_generating_state_result.is_generating",
]


class C08WorldContextIsGeneratingTests(unittest.TestCase):
    def test_c08_world_context_is_generating_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # World.Context.isGenerating() is one of the thirteen bundled methods of
        # N2628 (batch C8-30, C8-28 SLOT-A10, Tier A).
        self.assertIn(
            'World.Context.isGenerating()',
            ledger['N2628']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2628']['source_symbols'])
        self.assertIn(
            'SourceWorldState.source_world_context_is_generating_state',
            ledger['N2628']['godot_owner'],
        )
        self.assertIn(
            '/root/C08WorldContextIsGeneratingProof',
            ledger['N2628']['runtime_proof'],
        )
        for name in [
            'test_c08_world_context_is_generating_registration',
            'test_all_c08_world_context_is_generating_input_evidence_is_exact',
            'test_world_context_is_generating_state',
            'test_reference_graph_and_actual_c08_world_context_is_generating',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2628']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_context_is_generating_state'))
        self.assertTrue(ledger['N2628']['deferred_exprs'])

    def test_all_c08_world_context_is_generating_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_context_is_generating_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2628']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_context_is_generating_state(self):
        state = SOURCEWORLDSTATE_STATE.read_text(encoding='utf-8')
        #         public boolean isGenerating(){
        #             return World.this.isGenerating();
        #         }
        self.assertIn('static func source_world_context_is_generating_state(generating: bool) -> Dictionary:', state)
        self.assertIn('return {"is_generating": generating}', state)
        self.assertLess(
            state.index('static func source_world_make_sector_context_state('),
            state.index('static func source_world_context_is_generating_state('),
        )
        self.assertLess(
            state.index('static func source_world_context_is_generating_state('),
            state.index('static func source_world_context_get_sector_state('),
        )
        proof = C08WORLDCONTEXTISGENERATINGPROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_context_is_generating(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldContextIsGeneratingProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_CONTEXT_IS_GENERATING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
