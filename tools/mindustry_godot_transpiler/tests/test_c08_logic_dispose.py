import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameLoopRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LogicDisposeProof.gd'

PROOF_KEYS = ['logic_dispose_with_server_ops', 'logic_dispose_with_server_flag', 'logic_dispose_without_server_ops', 'logic_dispose_without_server_flag', 'logic_dispose_manual_save_last', 'logic_dispose_manual_save_always', 'logic_dispose_ops_count_with', 'logic_dispose_ops_count_without']

EXPECTED_EXPRS = ['    public void dispose(){', '        if(netServer != null){', '            netServer.admins.forceSave();', '        Core.settings.manualSave();']

INPUT_SYMBOLS = ['source_logic_dispose_state_input.net_server_present', 'source_logic_dispose_state_result.ops', 'source_logic_dispose_state_result.admins_saved']


class C08LogicDisposeTests(unittest.TestCase):
    def test_c08_logic_dispose_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Logic.dispose()', ledger['N2764']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2764']['source_symbols'])
        self.assertIn('SourceGameLoopRuntimeState.source_logic_dispose_state', ledger['N2764']['godot_owner'])
        self.assertIn('/root/C08LogicDisposeProof', ledger['N2764']['runtime_proof'])
        for name in ['test_c08_logic_dispose_registration', 'test_all_c08_logic_dispose_input_evidence_is_exact', 'test_logic_dispose_state', 'test_reference_graph_and_actual_c08_logic_dispose']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2764']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_dispose_state'))
        self.assertTrue(ledger['N2764']['deferred_exprs'])

    def test_all_c08_logic_dispose_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_dispose_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Logic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2764']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_logic_dispose_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_logic_dispose_state(net_server_present: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_logic_researched_state("),
            state.index("static func source_logic_dispose_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_logic_dispose(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LogicDisposeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOGIC_DISPOSE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
