import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsLoadSyncProof.gd'

PROOF_KEYS = ['mods_load_sync_ops', 'mods_load_sync_single_op', 'mods_load_sync_op_name', 'mods_load_sync_repeatable', 'mods_load_sync_no_extra_keys', 'mods_load_sync_op_is_array', 'mods_load_sync_op_len', 'mods_load_sync_not_empty']

EXPECTED_EXPRS = ['    public void loadSync(){', '        loadIcons();']

INPUT_SYMBOLS = ['source_mods_load_sync_state_result.ops']


class C08ModsLoadSyncTests(unittest.TestCase):
    def test_c08_mods_load_sync_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.loadSync()', ledger['N2774']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2774']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_load_sync_state', ledger['N2774']['godot_owner'])
        self.assertIn('/root/C08ModsLoadSyncProof', ledger['N2774']['runtime_proof'])
        for name in ['test_c08_mods_load_sync_registration', 'test_all_c08_mods_load_sync_input_evidence_is_exact', 'test_mods_load_sync_state', 'test_reference_graph_and_actual_c08_mods_load_sync']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2774']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceModsState.source_mods_load_sync_state'))
        self.assertTrue(ledger['N2774']['deferred_exprs'])

    def test_all_c08_mods_load_sync_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_load_sync_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2774']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_load_sync_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_mods_load_sync_state() -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_mods_load_sync_state("),
            state.index("static func source_mods_get_page_state("),
        )
        self.assertLess(
            state.index("static func source_mods_wait_for_main_state("),
            state.index("static func source_mods_load_sync_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_load_sync(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsLoadSyncProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_LOAD_SYNC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
