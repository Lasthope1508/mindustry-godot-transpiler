import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnlockableContentQuietUnlockProof.gd'

PROOF_KEYS = ['quiet_fires_put', 'quiet_sets_field', 'quiet_already_noop', 'quiet_always_field_stays', 'quiet_key_shape', 'quiet_no_event_keys', 'quiet_empty_name', 'quiet_op_shape']

EXPECTED_EXPRS = ['    public void quietUnlock(){', '        if(!unlocked()){']

INPUT_SYMBOLS = ['source_unlockable_content_quiet_unlock_input.name', 'source_unlockable_content_quiet_unlock_input.unlocked', 'source_unlockable_content_quiet_unlock_input.unlocked_now', 'source_unlockable_content_quiet_unlock_result.unlocked', 'source_unlockable_content_quiet_unlock_result.settings_ops']


class C08UnlockableContentQuietUnlockTests(unittest.TestCase):
    def test_c08_unlockable_content_quiet_unlock_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnlockableContent.quietUnlock()', ledger['N2747']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2747']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_unlockable_content_quiet_unlock_state', ledger['N2747']['godot_owner'])
        self.assertIn('/root/C08UnlockableContentQuietUnlockProof', ledger['N2747']['runtime_proof'])
        for name in ['test_c08_unlockable_content_quiet_unlock_registration', 'test_all_c08_unlockable_content_quiet_unlock_input_evidence_is_exact', 'test_unlockable_content_quiet_unlock_state', 'test_reference_graph_and_actual_c08_unlockable_content_quiet_unlock']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2747']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_quiet_unlock_state'))
        self.assertTrue(ledger['N2747']['deferred_exprs'])

    def test_all_c08_unlockable_content_quiet_unlock_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_quiet_unlock_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/UnlockableContent.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2747']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unlockable_content_quiet_unlock_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_unlockable_content_unlock_state('), state_text.index('static func source_unlockable_content_quiet_unlock_state('))
        self.assertLess(state_text.index('static func source_unlockable_content_quiet_unlock_state('), state_text.index('static func source_unlockable_content_unlocked_host_state('))
        self.assertIn('static func source_unlockable_content_quiet_unlock_state(name: String, unlocked: bool, unlocked_now: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unlockable_content_quiet_unlock(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnlockableContentQuietUnlockProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNLOCKABLE_CONTENT_QUIET_UNLOCK_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
