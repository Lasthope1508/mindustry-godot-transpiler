import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataBundleLoaderLoadProof.gd'

PROOF_KEYS = ['empty_assets_early_return', 'null_cache_skipped', 'locale_grouping', 'root_bundle_target', 'locale_suffix_target', 'original_saved_before_load', 'load_throw_logged_continues', 'unmatched_locale_untouched']

EXPECTED_EXPRS = ['    public void load(Seq<BundleAsset> assets){', '        if(assets.isEmpty()) return;', '        ObjectMap<String, Seq<BundleAsset>> localeToBundles = new ObjectMap<>();', '            if(asset.getCacheFile() == null) continue;', '            localeToBundles.get(asset.name, Seq::new).add(asset);', '        I18NBundle bundle = Core.bundle;', '        while(bundle != null){', '            String localeName = bundle.getLocale().toString();', '            String targetFileName = "bundle" + (localeName.isEmpty() ? "" : "_" + localeName);', '            var replacements = localeToBundles.get(targetFileName);', '            if(replacements != null){', '                originalProperties.put(bundle, bundle.getProperties().copy());', '                for(var asset : replacements){', '                        PropertiesUtils.load(bundle.getProperties(), asset.getCacheFileNoNull().reader());', '                        Log.err("Error loading bundles", e);', '            bundle = bundle.getParent();']

INPUT_SYMBOLS = ['source_data_bundle_loader_load_state_input.assets', 'source_data_bundle_loader_load_state_input.bundles', 'source_data_bundle_loader_load_state_result.ops', 'source_data_bundle_loader_load_state_result.locale_to_bundles', 'source_data_bundle_loader_load_state_result.original_properties', 'source_data_bundle_loader_load_state_result.properties']


class C08DataBundleLoaderLoadTests(unittest.TestCase):
    def test_c08_data_bundle_loader_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataBundleLoader.load(Seq<BundleAsset>)', ledger['N2793']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2793']['source_symbols'])
        self.assertIn('SourceDataManagerState.source_data_bundle_loader_load_state', ledger['N2793']['godot_owner'])
        self.assertIn('/root/C08DataBundleLoaderLoadProof', ledger['N2793']['runtime_proof'])
        for name in ['test_c08_data_bundle_loader_load_registration', 'test_all_c08_data_bundle_loader_load_input_evidence_is_exact', 'test_data_bundle_loader_load_state', 'test_reference_graph_and_actual_c08_data_bundle_loader_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2793']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceDataManagerState.source_data_bundle_loader_load_state'))
        self.assertTrue(ledger['N2793']['deferred_exprs'])

    def test_all_c08_data_bundle_loader_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_bundle_loader_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataBundleLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2793']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_bundle_loader_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_data_bundle_loader_load_state(', state)
        self.assertLess(state.index('static func source_data_audio_loader_load_state('), state.index('static func source_data_bundle_loader_load_state('))
        self.assertGreater(state.index('static func source_data_bundle_loader_load_state('), state.index('static func source_data_image_packer_unload_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_bundle_loader_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataBundleLoaderLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_BUNDLE_LOADER_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
