import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionGetMetaProof.gd'

PROOF_KEYS = ['length_skipped', 'string_map_second', 'fields_parsed', 'defaults_zero', 'invalid_zero', 'mapname_and_rules_text', 'identity_tags_rules_map', 'mods_default_text']

EXPECTED_EXPRS = ['    public SaveMeta getMeta(DataInput stream) throws IOException{', "        stream.readInt(); //length of data, doesn't matter here", '        StringMap map = readStringMap(stream);', '        return new SaveMeta(', '            map.getInt("version"),', '            map.getLong("saved"),', '            map.getLong("playtime"),', '            map.getInt("build"),', '            map.get("mapname"),', '            map.getInt("wave"),', '            JsonIO.read(Rules.class, map.get("rules", "{}")),', '            map', '        );']

INPUT_SYMBOLS = ['source_save_version_get_meta_state_input.length_value', 'source_save_version_get_meta_state_input.tags', 'source_save_version_get_meta_state_input.rules', 'source_save_version_get_meta_state_input.matched_map', 'source_save_version_get_meta_state_input.mods', 'source_save_version_get_meta_state_result.ops', 'source_save_version_get_meta_state_result.meta', 'source_save_version_get_meta_state_result.rules_text', 'source_save_version_get_meta_state_result.mods_text']


class C08SaveVersionGetMetaTests(unittest.TestCase):
    def test_c08_save_version_get_meta_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.getMeta(DataInput)', ledger['N2771']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2771']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_get_meta_state', ledger['N2771']['godot_owner'])
        self.assertIn('/root/C08SaveVersionGetMetaProof', ledger['N2771']['runtime_proof'])
        for name in ['test_c08_save_version_get_meta_registration', 'test_all_c08_save_version_get_meta_input_evidence_is_exact', 'test_save_version_get_meta_state', 'test_reference_graph_and_actual_c08_save_version_get_meta']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2771']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_version_get_meta_state'))
        self.assertTrue(ledger['N2771']['deferred_exprs'])

    def test_all_c08_save_version_get_meta_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_get_meta_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2771']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_get_meta_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_version_get_meta_state(', state)
        self.assertLess(state.index('static func source_save_version_add_custom_chunk_state('), state.index('static func source_save_version_get_meta_state('))
        if '':
            self.assertLess(state.index('static func source_save_version_get_meta_state('), state.index(''))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_get_meta(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionGetMetaProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_GET_META_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
