import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnlockableContentUnlockedHostProof.gd'

PROOF_KEYS = ['host_client_researched_true', 'host_client_unlocked_field_ignored', 'host_client_none_false', 'host_local_unlocked_true', 'host_local_always_true', 'host_local_researched_ignored', 'host_returns_bool', 'host_returns_one_key_envelope']

EXPECTED_EXPRS = ['    public boolean unlockedHost(){', '        return net != null && net.client() ?', '            alwaysUnlocked || state.rules.researched.contains(this) :', '            unlocked || alwaysUnlocked;', 'public abstract class UnlockableContent extends MappableContent{']

INPUT_SYMBOLS = ['source_unlockable_content_unlocked_host_input.net_is_client', 'source_unlockable_content_unlocked_host_input.researched_contains', 'source_unlockable_content_unlocked_host_input.unlocked', 'source_unlockable_content_unlocked_host_input.always_unlocked', 'source_unlockable_content_unlocked_host_result.unlocked_host']


class C08UnlockableContentUnlockedHostTests(unittest.TestCase):
    def test_c08_unlockable_content_unlocked_host_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnlockableContent.unlockedHost()', ledger['N2678']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2678']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_unlockable_content_unlocked_host_state', ledger['N2678']['godot_owner'])
        self.assertIn('/root/C08UnlockableContentUnlockedHostProof', ledger['N2678']['runtime_proof'])
        for name in ['test_c08_unlockable_content_unlocked_host_registration', 'test_all_c08_unlockable_content_unlocked_host_input_evidence_is_exact', 'test_unlockable_content_unlocked_host_state', 'test_reference_graph_and_actual_c08_unlockable_content_unlocked_host']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2678']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_unlocked_host_state'))
        self.assertTrue(ledger['N2678']['deferred_exprs'])

    def test_all_c08_unlockable_content_unlocked_host_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_unlocked_host_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/UnlockableContent.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2678']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unlockable_content_unlocked_host_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_unlockable_content_logic_visible_state('), state_text.index('static func source_unlockable_content_unlocked_host_state('))
        self.assertLess(state_text.index('static func source_unlockable_content_unlocked_host_state('), state_text.index('static func source_unlockable_content_unlocked_now_state('))
        self.assertIn('static func source_unlockable_content_unlocked_host_state(net_is_client: bool, researched_contains: bool, unlocked: bool, always_unlocked: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unlockable_content_unlocked_host(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnlockableContentUnlockedHostProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNLOCKABLE_CONTENT_UNLOCKED_HOST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
