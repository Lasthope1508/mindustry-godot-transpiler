import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameLoopRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LogicResearchedProof.gd'

PROOF_KEYS = ['new_unlock_fires', 'already_unlocked_no_event', 'non_unlockable_noop', 'null_content_noop', 'duplicate_set_kept', 'input_not_mutated', 'event_content_name', 'order_preserved']

EXPECTED_EXPRS = ['    public static void researched(Content content){', '        if(!(content instanceof UnlockableContent u)) return;', '        boolean was = u.unlockedNowHost();', '        state.rules.researched.add(u);', '            Events.fire(new UnlockEvent(u));']

INPUT_SYMBOLS = ['source_logic_researched_input.content', 'source_logic_researched_input.unlocked_now_host', 'source_logic_researched_input.researched', 'source_logic_researched_result.researched', 'source_logic_researched_result.added', 'source_logic_researched_result.unlock_event_fired', 'source_logic_researched_result.event_content']


class C08LogicResearchedTests(unittest.TestCase):
    def test_c08_logic_researched_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Logic.researched(Content)', ledger['N2730']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2730']['source_symbols'])
        self.assertIn('SourceGameLoopRuntimeState.source_logic_researched_state', ledger['N2730']['godot_owner'])
        self.assertIn('/root/C08LogicResearchedProof', ledger['N2730']['runtime_proof'])
        for name in ['test_c08_logic_researched_registration', 'test_all_c08_logic_researched_input_evidence_is_exact', 'test_logic_researched_state', 'test_reference_graph_and_actual_c08_logic_researched']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2730']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_researched_state'))
        self.assertTrue(ledger['N2730']['deferred_exprs'])

    def test_all_c08_logic_researched_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_researched_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Logic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2730']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_logic_researched_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_game_loop_state_accessors_state('), state_text.index('static func source_logic_researched_state('))
        self.assertLess(state_text.index('static func source_logic_researched_state('), state_text.index('static func ready('))
        self.assertIn('static func source_logic_researched_state(content: Variant, unlocked_now_host: bool, researched: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_logic_researched(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LogicResearchedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOGIC_RESEARCHED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
