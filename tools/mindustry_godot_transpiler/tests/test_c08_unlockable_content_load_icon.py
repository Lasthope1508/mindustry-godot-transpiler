import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnlockableContentLoadIconProof.gd'

PROOF_KEYS = ['unlockable_content_load_icon_override_wins', 'unlockable_content_load_icon_full_fallback', 'unlockable_content_load_icon_name_fallback', 'unlockable_content_load_icon_numbered_last', 'unlockable_content_load_icon_ui_fallback_full', 'unlockable_content_load_icon_ui_present', 'unlockable_content_load_icon_find_order', 'unlockable_content_load_icon_result_shape']

EXPECTED_EXPRS = ['    public void loadIcon(){', '        fullIcon =', '            Core.atlas.find(fullOverride == null ? "" : fullOverride,', '            Core.atlas.find(getContentType().name() + "-" + name + "-full",', '            Core.atlas.find(name + "-full",', '            Core.atlas.find(name,', '            Core.atlas.find(getContentType().name() + "-" + name,', '            Core.atlas.find(name + "1"))))));', '        uiIcon = Core.atlas.find(getContentType().name() + "-" + name + "-ui", fullIcon);']

INPUT_SYMBOLS = ['source_unlockable_content_load_icon_state_input.name', 'source_unlockable_content_load_icon_state_input.content_type_name', 'source_unlockable_content_load_icon_state_input.full_override', 'source_unlockable_content_load_icon_state_input.atlas', 'source_unlockable_content_load_icon_state_result.ops', 'source_unlockable_content_load_icon_state_result.full_icon', 'source_unlockable_content_load_icon_state_result.ui_icon']


class C08UnlockableContentLoadIconTests(unittest.TestCase):
    def test_c08_unlockable_content_load_icon_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnlockableContent.loadIcon()', ledger['N2801']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2801']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_unlockable_content_load_icon_state', ledger['N2801']['godot_owner'])
        self.assertIn('/root/C08UnlockableContentLoadIconProof', ledger['N2801']['runtime_proof'])
        for name in ['test_c08_unlockable_content_load_icon_registration', 'test_all_c08_unlockable_content_load_icon_input_evidence_is_exact', 'test_unlockable_content_load_icon_state', 'test_reference_graph_and_actual_c08_unlockable_content_load_icon']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2801']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_load_icon_state'))
        self.assertTrue(ledger['N2801']['deferred_exprs'])

    def test_all_c08_unlockable_content_load_icon_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_load_icon_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/UnlockableContent.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2801']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unlockable_content_load_icon_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unlockable_content_load_icon_state(name: String, content_type_name: String, full_override: Variant, atlas: Dictionary) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_planet_is_hidden_state('),
            state.index('static func source_unlockable_content_load_icon_state('),
        )
        self.assertLess(
            state.index('static func source_unlockable_content_load_icon_state('),
            state.index('static func source_unlockable_content_is_banned_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unlockable_content_load_icon(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnlockableContentLoadIconProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNLOCKABLE_CONTENT_LOAD_ICON_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
