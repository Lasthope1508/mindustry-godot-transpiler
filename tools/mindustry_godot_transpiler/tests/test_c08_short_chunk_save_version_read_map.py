import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ShortChunkSaveVersionReadMapProof.gd'

PROOF_KEYS = ['floor_runs_and_air_stone', 'generating_skips_begin_end', 'begin_throw_no_end_resize_throw_end', 'new_data_assign_after_set_block', 'old_data_second_set_block', 'entity_center_legacy_chunk', 'entity_skip_and_throw_wrapped', 'null_block_and_consecutive_runs']

EXPECTED_EXPRS = ['                boolean isCenter = true;', '                //old data format (bit 2): 1 byte only if no building is present', '                //new data format (bit 3): 7 bytes (3x block-specific bytes + 1x 4-byte extra data int)', '                boolean hadDataOld = (packedCheck & 2) != 0, hadDataNew = (packedCheck & 4) != 0;', '                byte data = 0, floorData = 0, overlayData = 0;', '                int extraData = 0;', '                if(hadDataNew){', '                    data = stream.readByte();', '                    floorData = stream.readByte();', '                    overlayData = stream.readByte();', '                    extraData = stream.readInt();', '                if(hadEntity){', "                //set block only if this is the center; otherwise, it's handled elsewhere", '                if(isCenter){', '                //must be assigned after setBlock, because that can reset data', '                    tile.floorData = floorData;', '                    tile.overlayData = overlayData;', '                    if(isCenter){ //only read entity for center blocks', '                        if(block.hasBuilding()){', '                                readLegacyShortChunk(stream, (in, len) -> {', '                                });', '                            }catch(Throwable e){', '                                throw new IOException("Failed to read tile entity of block: " + block, e);', '                            //skip the entity region, as the entity and its IO code are now gone', '                            skipLegacyShortChunk(stream);', "                }else if(hadDataOld || hadDataNew){ //never read consecutive blocks if there's any kind of data", '                    if(hadDataOld){', '                        tile.setBlock(block);', '                        //the old data format was only read in the case where there is no building, and only contained a single byte', '                        tile.data = stream.readByte();', '                    for(int j = i + 1; j < i + 1 + consecutives; j++){']

INPUT_SYMBOLS = ['source_short_chunk_save_version_read_map_state_input.width', 'source_short_chunk_save_version_read_map_state_input.height', 'source_short_chunk_save_version_read_map_state_input.generating', 'source_short_chunk_save_version_read_map_state_input.air_id', 'source_short_chunk_save_version_read_map_state_input.stone_id', 'source_short_chunk_save_version_read_map_state_input.floor_runs', 'source_short_chunk_save_version_read_map_state_input.block_entries', 'source_short_chunk_save_version_read_map_state_input.throws_at', 'source_short_chunk_save_version_read_map_state_input.error', 'source_short_chunk_save_version_read_map_state_result.ops', 'source_short_chunk_save_version_read_map_state_result.creates', 'source_short_chunk_save_version_read_map_state_result.set_blocks', 'source_short_chunk_save_version_read_map_state_result.begun', 'source_short_chunk_save_version_read_map_state_result.ended', 'source_short_chunk_save_version_read_map_state_result.error', 'source_short_chunk_save_version_read_map_state_result.completed']


class C08ShortChunkSaveVersionReadMapTests(unittest.TestCase):
    def test_c08_short_chunk_save_version_read_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2860']['java_method'], 'ShortChunkSaveVersion.readMap(DataInput,WorldContext)')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2860']['source_symbols'])
        self.assertEqual(ledger['N2860']['godot_owner'], 'SourceSaveIOState.source_short_chunk_save_version_read_map_state')
        self.assertEqual(ledger['N2860']['runtime_proof'], '/root/C08ShortChunkSaveVersionReadMapProof')
        for name in ['test_c08_short_chunk_save_version_read_map_registration', 'test_all_c08_short_chunk_save_version_read_map_input_evidence_is_exact', 'test_short_chunk_save_version_read_map_state', 'test_reference_graph_and_actual_c08_short_chunk_save_version_read_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2860']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_short_chunk_save_version_read_map_state'))
        self.assertTrue(any('twin-register' in d and 'N2821' in d for d in ledger['N2860']['deferred_exprs']))

    def test_all_c08_short_chunk_save_version_read_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_short_chunk_save_version_read_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/versions/ShortChunkSaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2860']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        # twin-register: lines already owned by N2821/N2859 are not re-claimed
        for owned in ['    public void readMap(DataInput stream, WorldContext context) throws IOException{', '        int width = stream.readUnsignedShort();', '            context.resize(width, height);', '            if(!generating) context.end();']:
            with self.subTest(owned=owned):
                self.assertNotIn(owned, ledger['N2860']['exact_exprs'])

    def test_short_chunk_save_version_read_map_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_legacy_save_version_read_map_state('), state_text.index('static func source_short_chunk_save_version_read_map_state('))
        self.assertLess(state_text.index('static func source_short_chunk_save_version_read_map_state('), state_text.index('static func source_legacy_save_version_read_legacy_entities_state('))
        self.assertIn('static func source_short_chunk_save_version_read_map_state(width: int, height: int, generating: bool, air_id: int, stone_id: int, floor_runs: Array, block_entries: Array, throws_at: String, error: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_short_chunk_save_version_read_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ShortChunkSaveVersionReadMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SHORT_CHUNK_SAVE_VERSION_READ_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
