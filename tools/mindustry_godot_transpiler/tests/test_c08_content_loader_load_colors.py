import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderLoadColorsProof.gd'

PROOF_KEYS = ['lc_assigns_rgba', 'lc_skip_zero_and_255', 'lc_square_alpha_strict', 'lc_alpha_forced_one', 'lc_beyond_blocks_skipped', 'lc_dispose_and_mapper_ops', 'lc_negative_color_bits', 'lc_short_pixels_zero']

EXPECTED_EXPRS = ['    public void loadColors(){', '        Pixmap pixmap = new Pixmap(files.internal("sprites/block_colors.png"));', '        for(int i = 0; i < pixmap.width; i++){', '            if(blocks().size > i){', '                int color = pixmap.get(i, 0);', '                if(color == 0 || color == 255) continue;', '                Block block = block(i);', '                block.mapColor.rgba8888(color);', '                block.squareSprite = block.mapColor.a > 0.5f;', '                block.mapColor.a = 1f;', '                block.hasColor = true;', '        pixmap.dispose();', '        ColorMapper.load();']

INPUT_SYMBOLS = ['source_content_loader_load_colors_state_input.pixmap_width', 'source_content_loader_load_colors_state_input.pixels', 'source_content_loader_load_colors_state_input.blocks_size', 'source_content_loader_load_colors_state_result.ops', 'source_content_loader_load_colors_state_result.colors', 'source_content_loader_load_colors_state_result.skipped']


class ContentLoaderLoadColorsTests(unittest.TestCase):
    def test_c08_content_loader_load_colors_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.loadColors()', ledger['N2812']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2812']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_load_colors_state', ledger['N2812']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderLoadColorsProof', ledger['N2812']['runtime_proof'])
        for name in ['test_c08_content_loader_load_colors_registration', 'test_all_c08_content_loader_load_colors_input_evidence_is_exact', 'test_content_loader_load_colors_state', 'test_reference_graph_and_actual_c08_content_loader_load_colors']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2812']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_load_colors_state'))
        self.assertTrue(ledger['N2812']['deferred_exprs'])

    def test_all_c08_content_loader_load_colors_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_load_colors_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2812']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_load_colors_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_loader_initialize_state('), state_text.index('static func source_content_loader_load_colors_state('))
        self.assertLess(state_text.index('static func source_content_loader_load_colors_state('), state_text.index('static func source_content_loader_get_last_added_state('))
        self.assertIn('static func source_content_loader_load_colors_state(pixmap_width: int, pixels: Array, blocks_size: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_load_colors(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderLoadColorsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_LOAD_COLORS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
