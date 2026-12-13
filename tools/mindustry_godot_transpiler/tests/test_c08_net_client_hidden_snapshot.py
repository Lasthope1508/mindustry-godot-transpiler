import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientHiddenSnapshotProof.gd'

PROOF_KEYS = ['ops_visited_order', 'misses_skipped', 'empty_ids', 'all_miss', 'duplicates_kept', 'identity_kept', 'visited_all', 'handled_subset']

EXPECTED_EXPRS = ['    public static void hiddenSnapshot(IntSeq ids){', '        for(int i = 0; i < ids.size; i++){', '            int id = ids.items[i];', '            var entity = Groups.sync.getByID(id);', '            if(entity != null){', '                entity.handleSyncHidden();']

INPUT_SYMBOLS = ['source_net_client_hidden_snapshot_input.ids', 'source_net_client_hidden_snapshot_input.entities', 'source_net_client_hidden_snapshot_result.ops', 'source_net_client_hidden_snapshot_result.visited_ids', 'source_net_client_hidden_snapshot_result.handled_ids']


class C08NetClientHiddenSnapshotTests(unittest.TestCase):
    def test_c08_net_client_hidden_snapshot_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.hiddenSnapshot(IntSeq)', ledger['N2755']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2755']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_hidden_snapshot_state', ledger['N2755']['godot_owner'])
        self.assertIn('/root/C08NetClientHiddenSnapshotProof', ledger['N2755']['runtime_proof'])
        for name in ['test_c08_net_client_hidden_snapshot_registration', 'test_all_c08_net_client_hidden_snapshot_input_evidence_is_exact', 'test_net_client_hidden_snapshot_state', 'test_reference_graph_and_actual_c08_net_client_hidden_snapshot']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2755']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_hidden_snapshot_state'))
        self.assertTrue(ledger['N2755']['deferred_exprs'])

    def test_all_c08_net_client_hidden_snapshot_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_hidden_snapshot_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2755']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_hidden_snapshot_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_client_player_disconnect_state('), state_text.index('static func source_net_client_hidden_snapshot_state('))
        self.assertLess(state_text.index('static func source_net_client_hidden_snapshot_state('), state_text.index('static func source_net_client_reset_timeout_state('))
        self.assertIn('static func source_net_client_hidden_snapshot_state(ids: Array, entities: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_hidden_snapshot(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientHiddenSnapshotProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_HIDDEN_SNAPSHOT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
