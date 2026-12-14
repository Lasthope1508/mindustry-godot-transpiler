import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsLoadIconProof.gd'

PROOF_KEYS = ['mods_load_icon_icon_png', 'mods_load_icon_preview_fallback', 'mods_load_icon_neither_exists', 'mods_load_icon_headless_noop', 'mods_load_icon_throw_caught', 'mods_load_icon_keys', 'mods_load_icon_repeatable', 'mods_load_icon_not_empty']

EXPECTED_EXPRS = ['    private void loadIcon(LoadedMod mod){', '        Fi icon = mod.root.child("icon.png");', '        if(!icon.exists()) icon = mod.root.child("preview.png");', '        if(!icon.exists()) return;', '            mod.iconTexture = new Texture(icon);', '            mod.iconTexture.setFilter(TextureFilter.linear);', '            Log.err("Failed to load icon for mod \'@\'.", mod.name, t);']

INPUT_SYMBOLS = ['source_mods_load_icon_state_input.mod_name', 'source_mods_load_icon_state_input.headless', 'source_mods_load_icon_state_input.icon_exists', 'source_mods_load_icon_state_input.preview_exists', 'source_mods_load_icon_state_input.texture_throws', 'source_mods_load_icon_state_result.ops', 'source_mods_load_icon_state_result.icon_texture', 'source_mods_load_icon_state_result.error']


class C08ModsLoadIconTests(unittest.TestCase):
    def test_c08_mods_load_icon_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.loadIcon(LoadedMod)', ledger['N2776']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2776']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_load_icon_state', ledger['N2776']['godot_owner'])
        self.assertIn('/root/C08ModsLoadIconProof', ledger['N2776']['runtime_proof'])
        for name in ['test_c08_mods_load_icon_registration', 'test_all_c08_mods_load_icon_input_evidence_is_exact', 'test_mods_load_icon_state', 'test_reference_graph_and_actual_c08_mods_load_icon']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2776']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceModsState.source_mods_load_icon_state'))
        self.assertTrue(ledger['N2776']['deferred_exprs'])

    def test_all_c08_mods_load_icon_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_load_icon_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2776']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_load_icon_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_mods_load_icon_state(mod_name: String, headless: bool, icon_exists: bool, preview_exists: bool, texture_throws: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_mods_load_icon_state("),
            state.index("static func source_mods_load_sync_state("),
        )
        self.assertLess(
            state.index("static func source_mods_load_icons_state("),
            state.index("static func source_mods_load_icon_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_load_icon(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsLoadIconProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_LOAD_ICON_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
