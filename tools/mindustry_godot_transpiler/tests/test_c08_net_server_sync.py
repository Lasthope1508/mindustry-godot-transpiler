import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerSyncProof.gd'

PROOF_KEYS = ['sync_disconnect', 'sync_interval_boundary', 'sync_snapshot_throws_continues', 'sync_block_gate', 'sync_health_chunks', 'sync_plan_chunks', 'sync_block_throws_stops', 'sync_polls_off']

EXPECTED_EXPRS = ['            int interval = Config.snapshotInterval.num();', '            Groups.player.each(p -> !p.isLocal(), player -> {', '                if(player.con == null || !player.con.isConnected()){', '                    onDisconnect(player, "disappeared");', '                var connection = player.con;', '                if(Time.timeSinceMillis(connection.syncTime) < interval || !connection.hasConnected) return;', '                connection.syncTime = Time.millis();', '                    writeEntitySnapshot(player);', '                }catch(IOException e){', '                    Log.err(e);', '                writeBlockSnapshots();', '                healthSeq.clear();', '                var iter = buildHealthChanged.iterator();', '                    int next = iter.next();', '                    var build = world.build(next);', '                    //pack pos + health into update list', '                    if(build != null){', '                        healthSeq.add(next, Float.floatToRawIntBits(build.health));', '                    //if size exceeds snapshot limit, send it out and begin building it up again', '                    if(healthSeq.size * 4 >= maxSnapshotSize){', '                        Call.buildHealthUpdate(healthSeq);', '                        healthSeq.clear();', '                //send any residual health updates', '                if(healthSeq.size > 0){', '            if(Groups.player.size() > 0 && planPreviewSyncTime.poll()){', "                if(!headless){ //update local player's plans so that clients see it", '                    player.previewPlansCurrent.clear();', '                    control.input.getSyncedPlans(player.previewPlansCurrent);', '                    player.previewPlansCurrent.truncate(maxPlayerPreviewPlans);', '                Groups.player.each(player -> {', '                    int id = ++player.lastPreviewPlanGroupServer;', '                    plansOut.clear();', '                    if(plans.isEmpty()){', '                        clientPlanSnapshotSend(player, id, null);', '                    }else{', '                        BuildPlan[] items = plans.items;', '                        int size = plans.size;', '                        //max snapshot size = 800', '                        //divide the two to get the size of plan batches', '                        final int chunkSize = 900 / 12;', '                        if(size < chunkSize){', '                            plansOut.set(plans);', '                            clientPlanSnapshotSend(player, id, plansOut);', '                        }else{', '                            for(int i = 0; i < size; i += chunkSize){', '                                int len = Math.min(i + chunkSize, size) - i;', '                                plansOut.ensureCapacity(len);', '                                System.arraycopy(items, i, plansOut.items, 0, len);', '                                plansOut.size = len;', '                                clientPlanSnapshotSend(player, id, plansOut);', '                            }']

INPUT_SYMBOLS = ['source_net_server_sync_state_input.interval', 'source_net_server_sync_state_input.players', 'source_net_server_sync_state_input.now_millis', 'source_net_server_sync_state_input.block_sync_enabled', 'source_net_server_sync_state_input.block_sync_poll', 'source_net_server_sync_state_input.block_snapshot_throws', 'source_net_server_sync_state_input.health_poll', 'source_net_server_sync_state_input.build_health_changed', 'source_net_server_sync_state_input.plan_poll', 'source_net_server_sync_state_input.headless', 'source_net_server_sync_state_input.local_preview_plans', 'source_net_server_sync_state_result.ops', 'source_net_server_sync_state_result.players', 'source_net_server_sync_state_result.block_sync_checked', 'source_net_server_sync_state_result.block_poll_checked', 'source_net_server_sync_state_result.health_poll_checked', 'source_net_server_sync_state_result.plan_poll_checked', 'source_net_server_sync_state_result.build_health_cleared']


class C08NetServerSyncTests(unittest.TestCase):
    def test_c08_net_server_sync_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.sync()', ledger['N2836']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2836']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_sync_state', ledger['N2836']['godot_owner'])
        self.assertIn('/root/C08NetServerSyncProof', ledger['N2836']['runtime_proof'])
        for name in ['test_c08_net_server_sync_registration', 'test_all_c08_net_server_sync_input_evidence_is_exact', 'test_net_server_sync_state', 'test_reference_graph_and_actual_c08_net_server_sync']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2836']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_server_sync_state'))
        self.assertTrue(ledger['N2836']['deferred_exprs'])

    def test_all_c08_net_server_sync_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_sync_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2836']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_sync_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_server_sync_state(interval: int, players: Array, now_millis: int, block_sync_enabled: bool, block_sync_poll: bool, block_snapshot_throws: bool, health_poll: bool, build_health_changed: Array, plan_poll: bool, headless: bool, local_preview_plans: Array) -> Dictionary:', state)
        self.assertLess(state.index('static func source_net_server_write_entity_snapshot_state('), state.index('static func source_net_server_sync_state('))
        self.assertLess(state.index('static func source_net_server_sync_state('), state.index('static func source_net_server_vote_session_vote_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_sync(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerSyncProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_SYNC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
