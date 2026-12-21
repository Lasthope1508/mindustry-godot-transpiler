import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LegacySaveVersionReadMapProof.gd'

PROOF_KEYS = ['floor_runs_and_air_stone', 'generating_skips_begin_end', 'begin_throw_no_end_resize_throw_end', 'occupied_multiblock_no_override', 'legacy_chunk_packed_team_rotation', 'legacy_chunk_team_extra_byte', 'chunk_throw_wrapped_end_called', 'null_block_and_consecutive_runs']

EXPECTED_EXPRS = ['            context.resize(width, height);', '            //read floor and create tiles first', '                int x = i % width, y = i / width;', '                if(content.block(floorid) == Blocks.air) floorid = Blocks.stone.id;', '                context.create(x, y, floorid, oreid, (short)0);', '                for(int j = i + 1; j < i + 1 + consecutives; j++){', '                    int newx = j % width, newy = j / width;', '                    context.create(newx, newy, floorid, oreid, (short)0);', '                i += consecutives;', '            //read blocks', '                //occupied by multiblock part', '                boolean occupied = tile.build != null && !tile.isCenter() && (tile.build.block == block || block == Blocks.air);', '                //do not override occupied cells', '                if(!occupied){', '                    tile.setBlock(block);', '                if(block.hasBuilding()){', '                        readLegacyShortChunk(stream, (in, len) -> {', '                            byte version = in.b();', '                            //legacy impl of Building#read()', '                            tile.build.health = stream.readUnsignedShort();', '                            byte packedrot = stream.readByte();', '                            byte team = Pack.leftByte(packedrot) == 8 ? stream.readByte() : Pack.leftByte(packedrot);', '                            byte rotation = Pack.rightByte(packedrot);', '                            tile.setTeam(Team.get(team));', '                            tile.build.rotation = rotation;', '                            if(tile.build.items != null) tile.build.items.read(in, true);', '                            if(tile.build.power != null) tile.build.power.read(in, true);', '                            if(tile.build.liquids != null) tile.build.liquids.read(in, true);', "                            //skip cons.valid boolean, it's not very important here", '                            stream.readByte();', '                            //read only from subclasses!', '                            tile.build.read(in, version);', '                        throw new IOException("Failed to read tile entity of block: " + block, e);', '                    context.onReadBuilding();', '                    int consecutives = stream.readUnsignedByte();', '                    //air is a waste of time and may mess up multiblocks', '                    if(block != Blocks.air){', '                        for(int j = i + 1; j < i + 1 + consecutives; j++){', '                            context.tile(j).setBlock(block);', '                    i += consecutives;']

INPUT_SYMBOLS = ['source_legacy_save_version_read_map_state_input.width', 'source_legacy_save_version_read_map_state_input.height', 'source_legacy_save_version_read_map_state_input.generating', 'source_legacy_save_version_read_map_state_input.air_id', 'source_legacy_save_version_read_map_state_input.stone_id', 'source_legacy_save_version_read_map_state_input.floor_runs', 'source_legacy_save_version_read_map_state_input.block_entries', 'source_legacy_save_version_read_map_state_input.throws_at', 'source_legacy_save_version_read_map_state_input.error', 'source_legacy_save_version_read_map_state_result.ops', 'source_legacy_save_version_read_map_state_result.creates', 'source_legacy_save_version_read_map_state_result.set_blocks', 'source_legacy_save_version_read_map_state_result.begun', 'source_legacy_save_version_read_map_state_result.ended', 'source_legacy_save_version_read_map_state_result.error', 'source_legacy_save_version_read_map_state_result.completed']


class C08LegacySaveVersionReadMapTests(unittest.TestCase):
    def test_c08_legacy_save_version_read_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2859']['java_method'], 'LegacySaveVersion.readMap(DataInput,WorldContext)')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2859']['source_symbols'])
        self.assertEqual(ledger['N2859']['godot_owner'], 'SourceSaveIOState.source_legacy_save_version_read_map_state')
        self.assertEqual(ledger['N2859']['runtime_proof'], '/root/C08LegacySaveVersionReadMapProof')
        for name in ['test_c08_legacy_save_version_read_map_registration', 'test_all_c08_legacy_save_version_read_map_input_evidence_is_exact', 'test_legacy_save_version_read_map_state', 'test_reference_graph_and_actual_c08_legacy_save_version_read_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2859']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_legacy_save_version_read_map_state'))
        self.assertTrue(any('twin-register' in d and 'N2821' in d for d in ledger['N2859']['deferred_exprs']))

    def test_all_c08_legacy_save_version_read_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_legacy_save_version_read_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/versions/LegacySaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2859']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        # twin-register: lines already owned by N2821 are not re-claimed
        for owned in ['    public void readMap(DataInput stream, WorldContext context) throws IOException{', '        int width = stream.readUnsignedShort();', '            if(!generating) context.end();']:
            with self.subTest(owned=owned):
                self.assertNotIn(owned, ledger['N2859']['exact_exprs'])

    def test_legacy_save_version_read_map_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_legacy_save_version_read_map_state('), state_text.index('static func source_legacy_save_version_read_legacy_entities_state('))
        self.assertIn('static func source_legacy_save_version_read_map_state(width: int, height: int, generating: bool, air_id: int, stone_id: int, floor_runs: Array, block_entries: Array, throws_at: String, error: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_legacy_save_version_read_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LegacySaveVersionReadMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LEGACY_SAVE_VERSION_READ_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
