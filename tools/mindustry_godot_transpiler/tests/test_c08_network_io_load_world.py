import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetworkIOLoadWorldProof.gd'

PROOF_KEYS = ['ops_order', 'finally_clears_mapper', 'throw_still_finally', 'player_id_assigned_after_read', 'state_fields', 'read_map_world_context', 'throw_before_assign_keeps_null_id', 'wavetime_float32']

EXPECTED_EXPRS = ['    public static void loadWorld(InputStream is){', '        try(DataInputStream stream = new DataInputStream(is)){', '            state.rules = JsonIO.read(Rules.class, stream.readUTF());', '            state.mapLocales = JsonIO.read(MapLocales.class, stream.readUTF());', '            state.map = new Map(SaveIO.getSaveWriter().readStringMap(stream));', '            state.wave = stream.readInt();', '            state.wavetime = stream.readFloat();', '            state.tick = stream.readDouble();', '            GlobalVars.rand.seed0 = stream.readLong();', '            GlobalVars.rand.seed1 = stream.readLong();', '            Reads read = new Reads(stream);', '            int id = stream.readInt();', '            player.reset();', '            player.read(read);', '            player.id = id;', '            SaveIO.getSaveWriter().readDataPatches(stream);', '            SaveIO.getSaveWriter().readContentHeader(stream);', '            SaveIO.getSaveWriter().readMap(stream, world.context);', '            SaveIO.getSaveWriter().readTeamBlocks(stream);', '            SaveIO.getSaveWriter().readMarkers(stream);', '            SaveIO.getSaveWriter().readCustomChunks(stream);']

INPUT_SYMBOLS = ['source_network_io_load_world_state_input.rules_utf', 'source_network_io_load_world_state_input.map_locales_utf', 'source_network_io_load_world_state_input.map_tags', 'source_network_io_load_world_state_input.wave', 'source_network_io_load_world_state_input.wavetime', 'source_network_io_load_world_state_input.tick', 'source_network_io_load_world_state_input.seed0', 'source_network_io_load_world_state_input.seed1', 'source_network_io_load_world_state_input.player_id', 'source_network_io_load_world_state_input.throw_at', 'source_network_io_load_world_state_result.ops', 'source_network_io_load_world_state_result.state', 'source_network_io_load_world_state_result.error', 'source_network_io_load_world_state_result.temporary_mapper_cleared']


class C08NetworkIoLoadWorldTests(unittest.TestCase):
    def test_c08_network_io_load_world_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetworkIO.loadWorld(InputStream)', ledger['N2890']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2890']['source_symbols'])
        self.assertIn('SourceNetState.source_network_io_load_world_state', ledger['N2890']['godot_owner'])
        self.assertIn('/root/C08NetworkIOLoadWorldProof', ledger['N2890']['runtime_proof'])
        for name in ['test_c08_network_io_load_world_registration', 'test_all_c08_network_io_load_world_input_evidence_is_exact', 'test_network_io_load_world_state', 'test_reference_graph_and_actual_c08_network_io_load_world']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2890']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_network_io_load_world_state'))
        self.assertTrue(ledger['N2890']['deferred_exprs'])

    def test_all_c08_network_io_load_world_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_network_io_load_world_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/NetworkIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2890']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_network_io_load_world_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_network_io_load_world_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_network_io_load_world(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetworkIOLoadWorldProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NETWORK_IO_LOAD_WORLD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
