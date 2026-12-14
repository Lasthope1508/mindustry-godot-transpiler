import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionWriteProof.gd'

PROOF_KEYS = ['meta_extra_tags', 'patches_embed_assets', 'region_order', 'custom_net_false', 'throw_stops', 'identity_extra_tags', 'completed_no_throw', 'error_passthrough']

EXPECTED_EXPRS = ['    public void write(DataOutputStream stream, SaveOptions options) throws IOException{', '        writeRegion("meta", stream, out -> writeMeta(out, options.extraTags));', '        writeRegion("patches", stream, out -> writeDataPatches(out, options.embedAssets));', '        writeRegion("content", stream, this::writeContentHeader);', '        writeRegion("map", stream, this::writeMap);', '        writeRegion("entities", stream, this::writeEntities);', '        writeRegion("markers", stream, this::writeMarkers);', '        writeRegion("custom", stream, s -> writeCustomChunks(s, false));']

INPUT_SYMBOLS = ['source_save_version_write_state_input.extra_tags', 'source_save_version_write_state_input.embed_assets', 'source_save_version_write_state_input.throws_at', 'source_save_version_write_state_input.error', 'source_save_version_write_state_result.ops', 'source_save_version_write_state_result.error', 'source_save_version_write_state_result.completed']


class C08SaveVersionWriteTests(unittest.TestCase):
    def test_c08_save_version_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.write(DataOutputStream, SaveOptions)', ledger['N2778']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2778']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_write_state', ledger['N2778']['godot_owner'])
        self.assertIn('/root/C08SaveVersionWriteProof', ledger['N2778']['runtime_proof'])
        for name in ['test_c08_save_version_write_registration', 'test_all_c08_save_version_write_input_evidence_is_exact', 'test_save_version_write_state', 'test_reference_graph_and_actual_c08_save_version_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2778']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_version_write_state'))
        self.assertTrue(ledger['N2778']['deferred_exprs'])

    def test_all_c08_save_version_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2778']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_write_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_version_write_state(', state)
        self.assertLess(state.index('static func source_save_version_read_state('), state.index('static func source_save_version_write_state('))
        self.assertLess(state.index('static func source_save_version_write_state('), state.index('static func source_save_version_write_custom_chunks_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
