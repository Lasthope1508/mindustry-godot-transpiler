import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionReadContentHeaderProof.gd'

PROOF_KEYS = ['mapped_unsigned_first', 'block_fallback_applied', 'non_block_no_fallback', 'mapper_set', 'old_version_fires', 'new_version_no_fire', 'bad_type_throws', 'negative_total_throws']

EXPECTED_EXPRS = ['    public void readContentHeader(DataInput stream) throws IOException{', '        int mapped = stream.readUnsignedByte();', '        MappableContent[][] map = new MappableContent[ContentType.all.length][0];', '        for(int i = 0; i < mapped; i++){', '            ContentType type = ContentType.all[stream.readByte()];', '            short total = stream.readShort();', '            map[type.ordinal()] = new MappableContent[total];', '            for(int j = 0; j < total; j++){', '                String name = stream.readUTF();', '                map[type.ordinal()][j] = content.getByName(type, type == ContentType.block ? fallback.get(name, name) : name);', '        content.setTemporaryMapper(map);', '        if(version < 11){', '            Seq<DataAsset> assets = new Seq<>();', '            Events.fire(new DataPatchLoadEvent(assets));', '            state.data.load(assets);']

INPUT_SYMBOLS = ['source_save_version_read_content_header_state_input.version', 'source_save_version_read_content_header_state_input.mapped', 'source_save_version_read_content_header_state_input.entries', 'source_save_version_read_content_header_state_input.fallback', 'source_save_version_read_content_header_state_result.ops', 'source_save_version_read_content_header_state_result.map', 'source_save_version_read_content_header_state_result.mapped', 'source_save_version_read_content_header_state_result.thrown', 'source_save_version_read_content_header_state_result.error', 'source_save_version_read_content_header_state_result.completed']


class C08SaveVersionReadContentHeaderTests(unittest.TestCase):
    def test_c08_save_version_read_content_header_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.readContentHeader(DataInput)', ledger['N2792']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2792']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_read_content_header_state', ledger['N2792']['godot_owner'])
        self.assertIn('/root/C08SaveVersionReadContentHeaderProof', ledger['N2792']['runtime_proof'])
        for name in ['test_c08_save_version_read_content_header_registration', 'test_all_c08_save_version_read_content_header_input_evidence_is_exact', 'test_save_version_read_content_header_state', 'test_reference_graph_and_actual_c08_save_version_read_content_header']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2792']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_content_header_state'))
        self.assertTrue(ledger['N2792']['deferred_exprs'])

    def test_all_c08_save_version_read_content_header_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_content_header_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2792']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_read_content_header_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_version_read_content_header_state(', state)
        self.assertLess(state.index('static func source_save_version_write_data_patches_state('), state.index('static func source_save_version_read_content_header_state('))
        self.assertLess(state.index('static func source_save_version_read_content_header_state('), state.index('static func source_save_version_write_content_header_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_read_content_header(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionReadContentHeaderProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_READ_CONTENT_HEADER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
