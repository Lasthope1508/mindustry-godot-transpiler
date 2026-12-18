import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataImagePackerPrintStatsProof.gd'

PROOF_KEYS = ['non_debug_early_return', 'null_packers_skipped', 'main_env_labels_and_plural', 'page_percent_truncation', 'zero_pages_singular', 'same_packer_identity_main_twice', 'total_sprites_sum', 'log_format_verbatim']

EXPECTED_EXPRS = ['    public void printStats(PixmapPacker mainPacker, PixmapPacker envPacker){', '        if(Log.level != LogLevel.debug) return;', '        for(PixmapPacker packer : new PixmapPacker[]{mainPacker, envPacker}){', '            if(packer == null) continue;', '            int total = packer.getPages().sum(p -> p.rects.size);', '            Log.debug("[Patch Atlas] " + (packer == mainPacker ? "Main: " : "Env: ") + (packer.getPages().size > 1 ? "&fb&lr" : "&lg") + "@ page@&lc (" + total + " sprites)", packer.getPages().size, packer.getPages().size > 1 ? "s" : "");', '            int i = 0;', '            for(var page : packer.getPages()){', '                float totalArea = 0;', '                for(var region : page.getRects().values()){', '                    totalArea += region.area();', '                Log.debug("[Patch Atlas] - [@] @x@ (&lk@% used&fr)", i, page.getPixmap().width, page.getPixmap().height, (int)(totalArea / (page.getPixmap().width * page.getPixmap().height) * 100f));', '                i ++;']

INPUT_SYMBOLS = ['source_data_image_packer_print_stats_state_input.context', 'source_data_image_packer_print_stats_state_result.ops', 'source_data_image_packer_print_stats_state_result.logs', 'source_data_image_packer_print_stats_state_result.early_return', 'source_data_image_packer_print_stats_state_result.packers_checked']


class C08DataImagePackerPrintStatsTests(unittest.TestCase):
    def test_c08_data_image_packer_print_stats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataImagePacker.printStats(PixmapPacker,PixmapPacker)', ledger['N2842']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2842']['source_symbols'])
        self.assertIn('SourceDataManagerState.source_data_image_packer_print_stats_state', ledger['N2842']['godot_owner'])
        self.assertIn('/root/C08DataImagePackerPrintStatsProof', ledger['N2842']['runtime_proof'])
        for name in ['test_c08_data_image_packer_print_stats_registration', 'test_all_c08_data_image_packer_print_stats_input_evidence_is_exact', 'test_data_image_packer_print_stats_state', 'test_reference_graph_and_actual_c08_data_image_packer_print_stats']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2842']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceDataManagerState.source_data_image_packer_print_stats_state'))
        self.assertTrue(ledger['N2842']['deferred_exprs'])

    def test_all_c08_data_image_packer_print_stats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_image_packer_print_stats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataImagePacker.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2842']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_image_packer_print_stats_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_data_image_packer_print_stats_state(', state)
        self.assertLess(state.index('static func source_data_image_packer_unload_state('), state.index('static func source_data_image_packer_print_stats_state('))
        self.assertLess(state.index('static func source_data_image_packer_print_stats_state('), state.index('static func source_data_audio_loader_load_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_image_packer_print_stats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataImagePackerPrintStatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_IMAGE_PACKER_PRINT_STATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
