import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnlockableContentMakeOutlineDelegateProof.gd'

PROOF_KEYS = ['unlockable_content_make_outline_delegate_radius_four', 'unlockable_content_make_outline_delegate_op_first', 'unlockable_content_make_outline_delegate_named_ops', 'unlockable_content_make_outline_delegate_not_found', 'unlockable_content_make_outline_delegate_register_false', 'unlockable_content_make_outline_delegate_identity', 'unlockable_content_make_outline_delegate_repeat', 'unlockable_content_make_outline_delegate_result_shape']

EXPECTED_EXPRS = ['    protected void makeOutline(MultiPacker packer, TextureRegion region, String name, Color outlineColor){', '        makeOutline(packer, region, name, outlineColor, 4);']

INPUT_SYMBOLS = ['source_unlockable_content_make_outline_delegate_state_input.region', 'source_unlockable_content_make_outline_delegate_state_input.outline_name', 'source_unlockable_content_make_outline_delegate_state_input.outline_color', 'source_unlockable_content_make_outline_delegate_state_input.register_outlined', 'source_unlockable_content_make_outline_delegate_state_input.base', 'source_unlockable_content_make_outline_delegate_state_input.result', 'source_unlockable_content_make_outline_delegate_state_result.ops', 'source_unlockable_content_make_outline_delegate_state_result.outlined', 'source_unlockable_content_make_outline_delegate_state_result.register_called', 'source_unlockable_content_make_outline_delegate_state_result.outline_radius']


class C08UnlockableContentMakeOutlineDelegateTests(unittest.TestCase):
    def test_c08_unlockable_content_make_outline_delegate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnlockableContent.makeOutline(MultiPacker,TextureRegion,String,Color)', ledger['N2801']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2801']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_unlockable_content_make_outline_delegate_state', ledger['N2801']['godot_owner'])
        self.assertIn('/root/C08UnlockableContentMakeOutlineDelegateProof', ledger['N2801']['runtime_proof'])
        for name in ['test_c08_unlockable_content_make_outline_delegate_registration', 'test_all_c08_unlockable_content_make_outline_delegate_input_evidence_is_exact', 'test_unlockable_content_make_outline_delegate_state', 'test_reference_graph_and_actual_c08_unlockable_content_make_outline_delegate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2801']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_make_outline_delegate_state'))
        self.assertTrue(ledger['N2801']['deferred_exprs'])

    def test_all_c08_unlockable_content_make_outline_delegate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_make_outline_delegate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/UnlockableContent.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2801']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unlockable_content_make_outline_delegate_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unlockable_content_make_outline_delegate_state(region: Dictionary, outline_name: String, outline_color: Variant, register_outlined: bool, base: Variant, result: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_unlockable_content_make_outline_named_state('),
            state.index('static func source_unlockable_content_make_outline_delegate_state('),
        )
        self.assertLess(
            state.index('static func source_unlockable_content_make_outline_delegate_state('),
            state.index('static func source_unlockable_content_post_init_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unlockable_content_make_outline_delegate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnlockableContentMakeOutlineDelegateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNLOCKABLE_CONTENT_MAKE_OUTLINE_DELEGATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
