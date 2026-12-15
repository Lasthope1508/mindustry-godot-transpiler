import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionReadDataPatchesProof.gd'

PROOF_KEYS = ['version_ignored_first', 'total_second', 'embedded_read', 'hash_branch_warn', 'cached_no_warn', 'invalid_type_throws', 'negative_total_throws', 'fire_then_load']

EXPECTED_EXPRS = ['    public void readDataPatches(DataInput stream) throws IOException{', '        stream.readInt(); //version - ignored for now', '        int total = stream.readInt();', '        Seq<DataAsset> assets = new Seq<>(total);', '        for(int i = 0; i < total; i++){', '            byte typeId = stream.readByte();', '            if(typeId < 0 || typeId >= DataAssetType.all.length) throw new IOException("Invalid asset type ID: " + typeId);', '            String path = stream.readUTF();', '            boolean embedded = stream.readBoolean();', '            var type = DataAssetType.all[typeId];', '            var asset = type.create();', '            asset.setPath(path);', '            if(embedded){', '                asset.read(stream);', '                byte[] hash = new byte[32];', '                stream.readFully(hash);', '                asset.setHash(hash);', '                if(!asset.isCached()){', '                    Log.warn("Asset @: cache file not found.", asset.path);', '            assets.add(asset);', '        Events.fire(new DataPatchLoadEvent(assets));', '        state.data.load(assets);']

INPUT_SYMBOLS = ['source_save_version_read_data_patches_state_input.version', 'source_save_version_read_data_patches_state_input.total', 'source_save_version_read_data_patches_state_input.entries', 'source_save_version_read_data_patches_state_result.ops', 'source_save_version_read_data_patches_state_result.assets', 'source_save_version_read_data_patches_state_result.count', 'source_save_version_read_data_patches_state_result.error', 'source_save_version_read_data_patches_state_result.thrown', 'source_save_version_read_data_patches_state_result.completed']


class C08SaveVersionReadDataPatchesTests(unittest.TestCase):
    def test_c08_save_version_read_data_patches_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.readDataPatches(DataInput)', ledger['N2791']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2791']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_read_data_patches_state', ledger['N2791']['godot_owner'])
        self.assertIn('/root/C08SaveVersionReadDataPatchesProof', ledger['N2791']['runtime_proof'])
        for name in ['test_c08_save_version_read_data_patches_registration', 'test_all_c08_save_version_read_data_patches_input_evidence_is_exact', 'test_save_version_read_data_patches_state', 'test_reference_graph_and_actual_c08_save_version_read_data_patches']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2791']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_data_patches_state'))
        self.assertTrue(ledger['N2791']['deferred_exprs'])

    def test_all_c08_save_version_read_data_patches_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_data_patches_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2791']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_read_data_patches_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_version_read_data_patches_state(', state)
        self.assertLess(state.index('static func source_save_version_read_entities_state('), state.index('static func source_save_version_read_data_patches_state('))
        self.assertLess(state.index('static func source_save_version_read_data_patches_state('), state.index('static func source_save_version_write_data_patches_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_read_data_patches(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionReadDataPatchesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_READ_DATA_PATCHES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
