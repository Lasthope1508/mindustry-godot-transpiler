import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionWriteMapProof.gd'

PROOF_KEYS = ['size_shorts_first', 'floor_overlay_rle', 'block_rle', 'packed_bits', 'savedata_bytes', 'center_chunk', 'noncenter_boolean', 'consecutive_cap_255']

EXPECTED_EXPRS = ['    public void writeMap(DataOutput stream) throws IOException{', '        stream.writeShort(world.width());', '        stream.writeShort(world.height());', '            stream.writeShort(tile.floorID());', '            stream.writeShort(tile.overlayID());', '            int consecutives = 0;', '                if(nextTile.floorID() != tile.floorID() || nextTile.overlayID() != tile.overlayID()){', '            stream.writeByte(consecutives);', '            i += consecutives;', '            stream.writeShort(tile.blockID());', '            boolean savedata = tile.shouldSaveData();', '            byte packed = (byte)((tile.build != null ? 1 : 0) | (savedata ? 4 : 0));', '            stream.writeByte(packed);']

INPUT_SYMBOLS = ['source_save_version_write_map_state_input.width', 'source_save_version_write_map_state_input.height', 'source_save_version_write_map_state_input.tiles', 'source_save_version_write_map_state_result.ops', 'source_save_version_write_map_state_result.count', 'source_save_version_write_map_state_result.width', 'source_save_version_write_map_state_result.height']


class C08SaveVersionWriteMapTests(unittest.TestCase):
    def test_c08_save_version_write_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.writeMap(DataOutput)', ledger['N2797']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2797']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_write_map_state', ledger['N2797']['godot_owner'])
        self.assertIn('/root/C08SaveVersionWriteMapProof', ledger['N2797']['runtime_proof'])
        for name in ['test_c08_save_version_write_map_registration', 'test_all_c08_save_version_write_map_input_evidence_is_exact', 'test_save_version_write_map_state', 'test_reference_graph_and_actual_c08_save_version_write_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2797']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_version_write_map_state'))
        self.assertTrue(ledger['N2797']['deferred_exprs'])

    def test_all_c08_save_version_write_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_write_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2797']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_write_map_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_version_write_map_state(', state)
        self.assertLess(state.index('static func source_save_version_read_meta_state('), state.index('static func source_save_version_write_map_state('))
        self.assertLess(state.index('static func source_save_version_write_map_state('), state.index('static func source_save_version_write_team_blocks_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_write_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionWriteMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_WRITE_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
