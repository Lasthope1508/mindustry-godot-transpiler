import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnlockableContentCreateIconsProof.gd'

PROOF_KEYS = ['unlockable_content_create_icons_no_ops', 'unlockable_content_create_icons_identity', 'unlockable_content_create_icons_unchanged', 'unlockable_content_create_icons_null', 'unlockable_content_create_icons_repeat', 'unlockable_content_create_icons_string', 'unlockable_content_create_icons_fresh_ops', 'unlockable_content_create_icons_result_shape']

EXPECTED_EXPRS = ['    @CallSuper', '    public void createIcons(MultiPacker packer){', '    }']

INPUT_SYMBOLS = ['source_unlockable_content_create_icons_state_input.packer', 'source_unlockable_content_create_icons_state_result.packer', 'source_unlockable_content_create_icons_state_result.ops']


class C08UnlockableContentCreateIconsTests(unittest.TestCase):
    def test_c08_unlockable_content_create_icons_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnlockableContent.createIcons(MultiPacker)', ledger['N2799']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2799']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_unlockable_content_create_icons_state', ledger['N2799']['godot_owner'])
        self.assertIn('/root/C08UnlockableContentCreateIconsProof', ledger['N2799']['runtime_proof'])
        for name in ['test_c08_unlockable_content_create_icons_registration', 'test_all_c08_unlockable_content_create_icons_input_evidence_is_exact', 'test_unlockable_content_create_icons_state', 'test_reference_graph_and_actual_c08_unlockable_content_create_icons']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2799']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_create_icons_state'))
        self.assertTrue(ledger['N2799']['deferred_exprs'])

    def test_all_c08_unlockable_content_create_icons_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_create_icons_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/UnlockableContent.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2799']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unlockable_content_create_icons_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unlockable_content_create_icons_state(packer: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_unlockable_content_set_stats_state('),
            state.index('static func source_unlockable_content_create_icons_state('),
        )
        self.assertLess(
            state.index('static func source_unlockable_content_create_icons_state('),
            state.index('static func source_unlockable_content_post_init_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unlockable_content_create_icons(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnlockableContentCreateIconsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNLOCKABLE_CONTENT_CREATE_ICONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
