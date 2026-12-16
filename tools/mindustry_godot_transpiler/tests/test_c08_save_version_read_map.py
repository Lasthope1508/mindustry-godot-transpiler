import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionReadMapProof.gd'

PROOF_KEYS = ['floor_runs_and_air_stone', 'generating_skips_begin_end', 'begin_throw_no_end', 'entity_data_center_path', 'null_block_and_consecutives', 'data_without_entity_no_consecutives', 'noncenter_entity_no_chunk_no_consecutives', 'read_all_throw_wrapped_end_called']

EXPECTED_EXPRS = ['    public void readMap(DataInput stream, WorldContext context) throws IOException{', '        int width = stream.readUnsignedShort();', '        int height = stream.readUnsignedShort();', '        boolean generating = context.isGenerating();', '        if(!generating) context.begin();', '            for(int i = 0; i < width * height; i++){', '                short floorid = stream.readShort();', '                short oreid = stream.readShort();', '                int consecutives = stream.readUnsignedByte();', '                Block block = content.block(stream.readShort());', '                Tile tile = context.tile(i);', '                if(block == null) block = Blocks.air;', '                byte packedCheck = stream.readByte();', '                boolean hadEntity = (packedCheck & 1) != 0;', '                boolean hadData = (packedCheck & 4) != 0;', '                    isCenter = stream.readBoolean();', '                    if(tile.build != null) tile.build.enabled = true;', '                    tile.data = data;', '                    tile.extraData = extraData;', '                    context.onReadTileData();', '                                    byte revision = in.b();', '                                    tile.build.readAll(in, revision);', '                        context.onReadBuilding();', "                }else if(!hadData){ //never read consecutive blocks if there's data", '                        context.tile(j).setBlock(block);', '            if(!generating) context.end();']

INPUT_SYMBOLS = ['source_save_version_read_map_state_input.width', 'source_save_version_read_map_state_input.height', 'source_save_version_read_map_state_input.generating', 'source_save_version_read_map_state_input.air_id', 'source_save_version_read_map_state_input.stone_id', 'source_save_version_read_map_state_input.floor_runs', 'source_save_version_read_map_state_input.block_entries', 'source_save_version_read_map_state_input.throws_at', 'source_save_version_read_map_state_input.error', 'source_save_version_read_map_state_result.ops', 'source_save_version_read_map_state_result.creates', 'source_save_version_read_map_state_result.set_blocks', 'source_save_version_read_map_state_result.begun', 'source_save_version_read_map_state_result.ended', 'source_save_version_read_map_state_result.error', 'source_save_version_read_map_state_result.completed']


class C08SaveVersionReadMapTests(unittest.TestCase):
    def test_c08_save_version_read_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.readMap(DataInput,WorldContext)', ledger['N2821']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2821']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_read_map_state', ledger['N2821']['godot_owner'])
        self.assertIn('/root/C08SaveVersionReadMapProof', ledger['N2821']['runtime_proof'])
        for name in ['test_c08_save_version_read_map_registration', 'test_all_c08_save_version_read_map_input_evidence_is_exact', 'test_save_version_read_map_state', 'test_reference_graph_and_actual_c08_save_version_read_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2821']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_map_state'))
        self.assertTrue(ledger['N2821']['deferred_exprs'])

    def test_all_c08_save_version_read_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2821']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_read_map_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_version_read_map_state(', state)
        self.assertLess(state.index('static func source_save_version_write_map_state('), state.index('static func source_save_version_read_map_state('))
        self.assertLess(state.index('static func source_save_version_read_map_state('), state.index('static func source_save_version_write_team_blocks_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_read_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionReadMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_READ_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
