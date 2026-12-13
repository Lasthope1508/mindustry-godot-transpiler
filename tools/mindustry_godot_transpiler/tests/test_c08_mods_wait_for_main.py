import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsWaitForMainProof.gd'

PROOF_KEYS = ['wait_for_main_posts_and_counts_down', 'wait_for_main_normal_no_throw', 'wait_for_main_interrupted_throws', 'wait_for_main_run_throws_blocked', 'wait_for_main_run_throws_no_count_down', 'wait_for_main_blocked_beats_interrupt', 'wait_for_main_ops_order', 'wait_for_main_not_blocked_normal']

EXPECTED_EXPRS = ['', '    void waitForMain(Runnable run){', '        CountDownLatch latch = new CountDownLatch(1);', '        Core.app.post(() -> {', '            run.run();', '            latch.countDown();', '            latch.await();', '        }catch(InterruptedException e){', '            throw new RuntimeException(e);']

INPUT_SYMBOLS = ['source_mods_wait_for_main_state_input.run_throws', 'source_mods_wait_for_main_state_input.interrupted', 'source_mods_wait_for_main_state_result.ops', 'source_mods_wait_for_main_state_result.throws', 'source_mods_wait_for_main_state_result.blocked']


class C08ModsWaitForMainTests(unittest.TestCase):
    def test_c08_mods_wait_for_main_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.waitForMain(Runnable)', ledger['N2754']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2754']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_wait_for_main_state', ledger['N2754']['godot_owner'])
        self.assertIn('/root/C08ModsWaitForMainProof', ledger['N2754']['runtime_proof'])
        for name in ['test_c08_mods_wait_for_main_registration', 'test_all_c08_mods_wait_for_main_input_evidence_is_exact', 'test_mods_wait_for_main_state', 'test_reference_graph_and_actual_c08_mods_wait_for_main']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2754']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_wait_for_main_state'))
        self.assertTrue(ledger['N2754']['deferred_exprs'])

    def test_all_c08_mods_wait_for_main_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_wait_for_main_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2754']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_wait_for_main_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_get_mod_by_class_state('), state_text.index('static func source_mods_wait_for_main_state('))
        self.assertLess(state_text.index('static func source_mods_wait_for_main_state('), state_text.index('static func source_mods_get_page_state('))
        self.assertIn('static func source_mods_wait_for_main_state(run_throws: bool, interrupted: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_wait_for_main(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsWaitForMainProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_WAIT_FOR_MAIN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
