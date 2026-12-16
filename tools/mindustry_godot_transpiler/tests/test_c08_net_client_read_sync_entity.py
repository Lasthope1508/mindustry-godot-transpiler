import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientReadSyncEntityProof.gd'

PROOF_KEYS = ['rse_existing_no_snap_no_add', 'rse_player_self_adds', 'rse_created_maps_type_mask', 'rse_created_removed_no_add', 'rse_created_snap_before_add', 'rse_read_error_throws_no_add', 'rse_player_self_ignores_removed', 'rse_ops_order']

EXPECTED_EXPRS = ['    public static void readSyncEntity(DataInputStream input, Reads read) throws IOException{', '        Syncc entity = Groups.sync.getByID(id);', '        if(entity == null && id == player.id()){', '            entity = (Syncc)EntityMapping.map(typeID & 0xFF).get();', '            if(!netClient.isEntityUsed(entity.id())){', '        entity.readSync(read);', '            entity.snapSync();', '            entity.add();', '            netClient.addRemovedEntity(entity.id());']

INPUT_SYMBOLS = ['source_net_client_read_sync_entity_state_input.id', 'source_net_client_read_sync_entity_state_input.type_id', 'source_net_client_read_sync_entity_state_input.entity', 'source_net_client_read_sync_entity_state_input.player_id', 'source_net_client_read_sync_entity_state_input.player', 'source_net_client_read_sync_entity_state_input.mapped_entity', 'source_net_client_read_sync_entity_state_input.removed_ids', 'source_net_client_read_sync_entity_state_input.read_error', 'source_net_client_read_sync_entity_state_result.ops', 'source_net_client_read_sync_entity_state_result.entity', 'source_net_client_read_sync_entity_state_result.add', 'source_net_client_read_sync_entity_state_result.created', 'source_net_client_read_sync_entity_state_result.removed_ids', 'source_net_client_read_sync_entity_state_result.throws', 'source_net_client_read_sync_entity_state_result.error']


class NetClientReadSyncEntityTests(unittest.TestCase):
    def test_c08_net_client_read_sync_entity_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.readSyncEntity(DataInputStream,Reads)', ledger['N2814']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2814']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_read_sync_entity_state', ledger['N2814']['godot_owner'])
        self.assertIn('/root/C08NetClientReadSyncEntityProof', ledger['N2814']['runtime_proof'])
        for name in ['test_c08_net_client_read_sync_entity_registration', 'test_all_c08_net_client_read_sync_entity_input_evidence_is_exact', 'test_net_client_read_sync_entity_state', 'test_reference_graph_and_actual_c08_net_client_read_sync_entity']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2814']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_read_sync_entity_state'))
        self.assertTrue(ledger['N2814']['deferred_exprs'])

    def test_all_c08_net_client_read_sync_entity_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_read_sync_entity_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2814']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_read_sync_entity_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_client_player_disconnect_state('), state_text.index('static func source_net_client_read_sync_entity_state('))
        self.assertLess(state_text.index('static func source_net_client_read_sync_entity_state('), state_text.index('static func source_net_client_entity_snapshot_state('))
        self.assertIn('static func source_net_client_read_sync_entity_state(id: int, type_id: int, entity: Variant, player_id: int, player: Variant, mapped_entity: Variant, removed_ids: Array, read_error: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_read_sync_entity(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientReadSyncEntityProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_READ_SYNC_ENTITY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
