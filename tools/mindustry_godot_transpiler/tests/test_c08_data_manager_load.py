import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataManagerLoadProof.gd'

PROOF_KEYS = ['unload_first', 'empty_early_return', 'grouped_by_type', 'sound_load_args', 'headless_skips_bundle_packer', 'patcher_apply_args', 'ordered_ordinal', 'external_excludes_embedded']

EXPECTED_EXPRS = ['    public void load(Seq<DataAsset> newAssets){', '        unload(); //if already loaded', '        if(newAssets.isEmpty()) return;', '            assets.get(asset.getType(), Seq::new).add(asset);', '        if(!Vars.headless){', '            bundleLoader.load(getBundles());', '        patcher.apply(getPatches(), getContent());']

INPUT_SYMBOLS = ['source_data_manager_load_state_input.new_assets', 'source_data_manager_load_state_input.headless', 'source_data_manager_load_state_result.ops', 'source_data_manager_load_state_result.grouped', 'source_data_manager_load_state_result.ordered_assets', 'source_data_manager_load_state_result.ordered_external_assets', 'source_data_manager_load_state_result.early_return']


class C08DataManagerLoadTests(unittest.TestCase):
    def test_c08_data_manager_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataManager.load(Seq<DataAsset>)', ledger['N2772']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2772']['source_symbols'])
        self.assertIn('SourceDataManagerState.source_data_manager_load_state', ledger['N2772']['godot_owner'])
        self.assertIn('/root/C08DataManagerLoadProof', ledger['N2772']['runtime_proof'])
        for name in ['test_c08_data_manager_load_registration', 'test_all_c08_data_manager_load_input_evidence_is_exact', 'test_data_manager_load_state', 'test_reference_graph_and_actual_c08_data_manager_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2772']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceDataManagerState.source_data_manager_load_state'))
        self.assertTrue(ledger['N2772']['deferred_exprs'])

    def test_all_c08_data_manager_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_manager_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataManager.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2772']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_manager_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_data_manager_load_state(', state)
        self.assertLess(state.index('static func source_data_manager_reload_audio_state('), state.index('static func source_data_manager_load_state('))
        self.assertLess(state.index('static func source_data_manager_load_state('), state.index('static func source_data_manager_unload_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_manager_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataManagerLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_MANAGER_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
