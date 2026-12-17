import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerWriteEntitySnapshotProof.gd'

PROOF_KEYS = ['entity_snapshot_tps_active', 'entity_snapshot_tps_byte', 'entity_snapshot_team_items', 'entity_snapshot_state_call', 'entity_snapshot_hidden', 'entity_snapshot_entity_write', 'entity_snapshot_split', 'entity_snapshot_empty']

EXPECTED_EXPRS = ['    public void writeEntitySnapshot(Player player) throws IOException{', '        byte tps = (byte)Math.min(Core.graphics.getFramesPerSecond(), 255);', '        int activeTeams = (byte)state.teams.present.count(t -> t.cores.size > 0);', '        dataStream.writeByte(activeTeams);', '        for(TeamData data : state.teams.present){', '            if(data.cores.size > 0){', '                dataStream.writeByte(data.team.id);', '                data.cores.first().items.write(dataWrites);', '        dataStream.close();', '        Call.stateSnapshot(player.con, state.wavetime, state.wave, state.enemies, state.isPaused(), state.gameOver,', '        universe.seconds(), tps, GlobalVars.rand.seed0, GlobalVars.rand.seed1, syncStream.toByteArray());', '        for(Syncc entity : Groups.sync){', '            //TODO write to special list', '            if(entity.isSyncHidden(player)){', '            //write all entities now', '            dataStream.writeInt(entity.id()); //write id', '            dataStream.writeByte(entity.classId() & 0xFF); //write type ID', '            entity.writeSync(dataStreamWrites); //write entity itself', '            if(syncStream.size() > maxSnapshotSize){', '                dataStream.close();', '                Call.entitySnapshot(player.con, (short)sent, syncStream.toByteArray());', '                sent = 0;', '        if(sent > 0){', '        if(hiddenIds.size > 0){']

INPUT_SYMBOLS = ['source_net_server_write_entity_snapshot_state_input.player', 'source_net_server_write_entity_snapshot_state_input.fps', 'source_net_server_write_entity_snapshot_state_input.teams', 'source_net_server_write_entity_snapshot_state_input.wavetime', 'source_net_server_write_entity_snapshot_state_input.wave', 'source_net_server_write_entity_snapshot_state_input.enemies', 'source_net_server_write_entity_snapshot_state_input.paused', 'source_net_server_write_entity_snapshot_state_input.game_over', 'source_net_server_write_entity_snapshot_state_input.universe_seconds', 'source_net_server_write_entity_snapshot_state_input.seed0', 'source_net_server_write_entity_snapshot_state_input.seed1', 'source_net_server_write_entity_snapshot_state_input.state_stream_size', 'source_net_server_write_entity_snapshot_state_input.entities', 'source_net_server_write_entity_snapshot_state_input.snapshots_sent', 'source_net_server_write_entity_snapshot_state_result.ops', 'source_net_server_write_entity_snapshot_state_result.tps', 'source_net_server_write_entity_snapshot_state_result.active_teams', 'source_net_server_write_entity_snapshot_state_result.hidden_ids', 'source_net_server_write_entity_snapshot_state_result.snapshots_sent', 'source_net_server_write_entity_snapshot_state_result.sent']


class C08NetServerWriteEntitySnapshotTests(unittest.TestCase):
    def test_c08_net_server_write_entity_snapshot_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.writeEntitySnapshot(Player)', ledger['N2836']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2836']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_write_entity_snapshot_state', ledger['N2836']['godot_owner'])
        self.assertIn('/root/C08NetServerWriteEntitySnapshotProof', ledger['N2836']['runtime_proof'])
        for name in ['test_c08_net_server_write_entity_snapshot_registration', 'test_all_c08_net_server_write_entity_snapshot_input_evidence_is_exact', 'test_net_server_write_entity_snapshot_state', 'test_reference_graph_and_actual_c08_net_server_write_entity_snapshot']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2836']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_server_write_entity_snapshot_state'))
        self.assertTrue(ledger['N2836']['deferred_exprs'])

    def test_all_c08_net_server_write_entity_snapshot_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_write_entity_snapshot_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2836']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_write_entity_snapshot_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_server_write_entity_snapshot_state(player: Variant, fps: int, teams: Array, wavetime: float, wave: int, enemies: int, paused: bool, game_over: bool, universe_seconds: int, seed0: int, seed1: int, state_stream_size: int, entities: Array, snapshots_sent: int) -> Dictionary:', state)
        self.assertLess(state.index('static func source_net_server_write_block_snapshots_state('), state.index('static func source_net_server_write_entity_snapshot_state('))
        self.assertLess(state.index('static func source_net_server_write_entity_snapshot_state('), state.index('static func source_net_server_sync_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_write_entity_snapshot(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerWriteEntitySnapshotProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_WRITE_ENTITY_SNAPSHOT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
