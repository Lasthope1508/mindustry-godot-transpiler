import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08Save11ReadDataPatchesProof.gd'

PROOF_KEYS = ['two_patches_fire_load_order', 'zero_amount_fires_empty', 'amount_unsigned_byte_wrap', 'negative_len_negative_array_size', 'short_bytes_eof', 'missing_entry_eof', 'utf8_decode_and_replacement', 'extra_bytes_ignored_and_len_zero']

EXPECTED_EXPRS = ['    //old, simplified string-only data patches', '        int amount = stream.readUnsignedByte();', '            assets.add(new PatchAsset(new String(bytes, Strings.utf8)));']

INPUT_SYMBOLS = ['source_save11_read_data_patches_state_input.amount', 'source_save11_read_data_patches_state_input.entries', 'source_save11_read_data_patches_state_result.ops', 'source_save11_read_data_patches_state_result.assets', 'source_save11_read_data_patches_state_result.count', 'source_save11_read_data_patches_state_result.error', 'source_save11_read_data_patches_state_result.thrown', 'source_save11_read_data_patches_state_result.completed']


class C08Save11ReadDataPatchesTests(unittest.TestCase):
    def test_c08_save11_read_data_patches_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2878']['java_method'], 'Save11.readDataPatches(DataInput)')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2878']['source_symbols'])
        self.assertEqual(ledger['N2878']['godot_owner'], 'SourceSaveIOState.source_save11_read_data_patches_state')
        self.assertEqual(ledger['N2878']['runtime_proof'], '/root/C08Save11ReadDataPatchesProof')
        for name in ['test_c08_save11_read_data_patches_registration', 'test_all_c08_save11_read_data_patches_input_evidence_is_exact', 'test_save11_read_data_patches_state', 'test_reference_graph_and_actual_c08_save11_read_data_patches']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2878']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save11_read_data_patches_state'))
        self.assertTrue(any('twin-register' in d and 'N2791' in d for d in ledger['N2878']['deferred_exprs']))

    def test_all_c08_save11_read_data_patches_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save11_read_data_patches_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/versions/Save11.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2878']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        # twin-register: lines already owned by N2791/N2792/N2790 are not re-claimed
        for owned in ['    public void readDataPatches(DataInput stream) throws IOException{', '        Seq<DataAsset> assets = new Seq<>();', '            int len = stream.readInt();', '            byte[] bytes = new byte[len];', '            stream.readFully(bytes);', '        Events.fire(new DataPatchLoadEvent(assets));', '        state.data.load(assets);']:
            with self.subTest(owned=owned):
                self.assertNotIn(owned, ledger['N2878']['exact_exprs'])

    def test_save11_read_data_patches_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_save11_read_state('), state_text.index('static func source_save11_read_data_patches_state('))
        self.assertLess(state_text.index('static func source_save11_read_data_patches_state('), state_text.index('static func source_legacy_save_version_read_map_state('))
        self.assertIn('static func source_save11_read_data_patches_state(amount: int, entries: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save11_read_data_patches(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08Save11ReadDataPatchesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_11_READ_DATA_PATCHES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
