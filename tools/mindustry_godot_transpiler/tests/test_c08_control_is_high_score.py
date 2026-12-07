import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GAME_HEADLESS_STATE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
IS_HIGH_SCORE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlIsHighScoreProof.gd'

PROOF_KEYS = [
    'is_high_score_returns_true_when_hiscore',
    'is_high_score_returns_false_when_not_hiscore',
    'is_high_score_result_is_bool',
    'is_high_score_is_bool_not_int',
    'is_high_score_returns_one_key_envelope',
    'is_high_score_result_has_is_high_score_key',
    'is_high_score_deterministic',
    'is_high_score_not_null',
]

EXPECTED_EXPRS = [
    '    public boolean isHighScore(){',
    '        return hiscore;',
    'public class Control implements ApplicationListener, Loadable{',
]


class C08ControlIsHighScoreTests(unittest.TestCase):
    def test_c08_control_is_high_score_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Control.isHighScore() (Control.java:589-591)
        # is the second of the three bundled Tier A
        # singles of N2610 (C8-26 SLOT-A5):
        #     public boolean isHighScore(){
        #         return hiscore;
        #     }
        # The frame carries the precomputed hiscore
        # field (Control.java:58, `private boolean
        # hiscore = false;`) and returns it in a
        # one-key envelope.
        self.assertIn(
            'Control.isHighScore()',
            ledger['N2610']['java_method'],
        )
        self.assertIn(
            'source_control_is_high_score_state_result.is_high_score',
            ledger['N2610']['source_symbols'],
        )
        self.assertIn(
            'SourceGameHeadlessState.source_control_is_high_score_state',
            ledger['N2610']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ControlIsHighScoreProof',
            ledger['N2610']['runtime_proof'],
        )
        for name in [
            'test_c08_control_is_high_score_registration',
            'test_all_c08_control_is_high_score_input_evidence_is_exact',
            'test_control_is_high_score_state',
            'test_reference_graph_and_actual_c08_control_is_high_score',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2610']['tests'])
        for symbol_name in [
            'source_control_is_high_score_state_result.is_high_score',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_is_high_score_state'))
        self.assertTrue(ledger['N2610']['deferred_exprs'])

    def test_all_c08_control_is_high_score_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_control_is_high_score_state_input.hiscore',
            'source_control_is_high_score_state_result.is_high_score',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_is_high_score_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2610']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_is_high_score_state(self):
        game_headless_state = GAME_HEADLESS_STATE.read_text(encoding='utf-8')
        # Control.isHighScore() (Control.java:589-591)
        # returns the hiscore field -- the frame
        # carries it precomputed and the GD function
        # returns it in a one-key envelope.
        self.assertIn('static func source_control_is_high_score_state(hiscore: bool) -> Dictionary:', game_headless_state)
        self.assertIn('return {"is_high_score": hiscore}', game_headless_state)
        # Placement: the function is appended AFTER
        # the existing source_game_headless_state
        # (N2300) in SourceGameHeadlessState.gd.
        self.assertLess(
            game_headless_state.index('static func source_game_headless_state('),
            game_headless_state.index('static func source_control_is_high_score_state('),
        )
        # The proof drives both branches of the
        # hiscore bool and pins a real bool result.
        proof = IS_HIGH_SCORE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_is_high_score(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlIsHighScoreProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_IS_HIGH_SCORE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
