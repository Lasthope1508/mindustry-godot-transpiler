import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapPreviewLoaderSetupLoadersProof.gd'

PROOF_KEYS = ['setup_loaders_registered', 'setup_loaders_field_names', 'setup_loaders_events_order', 'setup_loaders_preview_loaded_init', 'setup_loaders_check_present', 'setup_loaders_throw_prints', 'setup_loaders_throw_not_registered', 'setup_loaders_keys']

EXPECTED_EXPRS = ['    public static void setupLoaders(){', '            boolean[] previewLoaded = {false, false, false};', '            Events.on(WorldLoadEvent.class, e -> {', '            Events.on(ResetEvent.class, e -> {', '            Events.run(Trigger.update, check = () -> {', '            Events.run(Trigger.update, () -> check = inst);']

INPUT_SYMBOLS = ['source_map_preview_loader_setup_loaders_state_input.setup_throws', 'source_map_preview_loader_setup_loaders_state_result.ops', 'source_map_preview_loader_setup_loaders_state_result.registered', 'source_map_preview_loader_setup_loaders_state_result.preview_loaded', 'source_map_preview_loader_setup_loaders_state_result.check_present', 'source_map_preview_loader_setup_loaders_state_result.field_names']


class C08MapPreviewLoaderSetupLoadersTests(unittest.TestCase):
    def test_c08_map_preview_loader_setup_loaders_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapPreviewLoader.setupLoaders()', ledger['N2831']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2831']['source_symbols'])
        self.assertIn('SourceMapsState.source_map_preview_loader_setup_loaders_state', ledger['N2831']['godot_owner'])
        self.assertIn('/root/C08MapPreviewLoaderSetupLoadersProof', ledger['N2831']['runtime_proof'])
        for name in ['test_c08_map_preview_loader_setup_loaders_registration', 'test_all_c08_map_preview_loader_setup_loaders_input_evidence_is_exact', 'test_map_preview_loader_setup_loaders_state', 'test_reference_graph_and_actual_c08_map_preview_loader_setup_loaders']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2831']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_map_preview_loader_setup_loaders_state'))
        self.assertTrue(ledger['N2831']['deferred_exprs'])

    def test_all_c08_map_preview_loader_setup_loaders_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_map_preview_loader_setup_loaders_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/MapPreviewLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2831']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_preview_loader_setup_loaders_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_preview_loader_setup_loaders_state(setup_throws: bool) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_map_preview_loader_get_dependencies_state('),
            state.index('static func source_map_preview_loader_setup_loaders_state('),
        )
        self.assertLess(
            state.index('static func source_map_preview_loader_setup_loaders_state('),
            state.index('static func source_map_preview_loader_check_previews_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_preview_loader_setup_loaders(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapPreviewLoaderSetupLoadersProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_PREVIEW_LOADER_SETUP_LOADERS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
