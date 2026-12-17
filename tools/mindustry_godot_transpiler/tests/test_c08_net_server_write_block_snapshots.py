import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerWriteBlockSnapshotsProof.gd'

PROOF_KEYS = ['block_snapshots_empty', 'block_snapshots_single_flush', 'block_snapshots_size_boundary', 'block_snapshots_split', 'block_snapshots_last_flush_no_tail', 'block_snapshots_team_order', 'block_snapshots_no_builds', 'block_snapshots_sent_short_wrap']

EXPECTED_EXPRS = ['    public void writeBlockSnapshots() throws IOException{', '        short sent = 0;', '            for(var build : indexer.getFlagged(team.team, BlockFlag.synced)){', '                sent++;', '                dataStream.writeInt(build.pos());', '                dataStream.writeShort(build.block.id);', '                build.writeSync(dataStreamWrites);', '                if(syncStream.size() > maxSnapshotSize){', '                    dataStream.close();', '                    Call.blockSnapshot(sent, syncStream.toByteArray());', '                    sent = 0;', '                    syncStream.reset();', '        if(sent > 0){', '            dataStream.close();', '            Call.blockSnapshot(sent, syncStream.toByteArray());']

INPUT_SYMBOLS = ['source_net_server_write_block_snapshots_state_input.teams', 'source_net_server_write_block_snapshots_state_result.ops', 'source_net_server_write_block_snapshots_state_result.snapshots', 'source_net_server_write_block_snapshots_state_result.builds_written', 'source_net_server_write_block_snapshots_state_result.sent']


class C08NetServerWriteBlockSnapshotsTests(unittest.TestCase):
    def test_c08_net_server_write_block_snapshots_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.writeBlockSnapshots()', ledger['N2836']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2836']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_write_block_snapshots_state', ledger['N2836']['godot_owner'])
        self.assertIn('/root/C08NetServerWriteBlockSnapshotsProof', ledger['N2836']['runtime_proof'])
        for name in ['test_c08_net_server_write_block_snapshots_registration', 'test_all_c08_net_server_write_block_snapshots_input_evidence_is_exact', 'test_net_server_write_block_snapshots_state', 'test_reference_graph_and_actual_c08_net_server_write_block_snapshots']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2836']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_server_write_block_snapshots_state'))
        self.assertTrue(ledger['N2836']['deferred_exprs'])

    def test_all_c08_net_server_write_block_snapshots_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_write_block_snapshots_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2836']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_write_block_snapshots_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_server_write_block_snapshots_state(teams: Array) -> Dictionary:', state)
        self.assertLess(state.index('static func source_net_server_kick_all_state('), state.index('static func source_net_server_write_block_snapshots_state('))
        self.assertLess(state.index('static func source_net_server_write_block_snapshots_state('), state.index('static func source_net_server_write_entity_snapshot_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_write_block_snapshots(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerWriteBlockSnapshotsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_WRITE_BLOCK_SNAPSHOTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
