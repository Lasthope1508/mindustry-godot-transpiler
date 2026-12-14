import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientWorldDataBeginProof.gd'

PROOF_KEYS = ['world_data_begin_removed_cleared', 'world_data_begin_removed_identity', 'world_data_begin_connecting_true', 'world_data_begin_ops_order', 'world_data_begin_client_loaded_false', 'world_data_begin_loadfrag_key', 'world_data_begin_button_action', 'world_data_begin_empty_removed']

EXPECTED_EXPRS = ['    public static void worldDataBegin(){', '        netClient.removed.clear();', '        logic.reset();', '        netClient.connecting = true;', '        net.setClientLoaded(false);', '        ui.loadfrag.show("@connecting.establish");', '        ui.loadfrag.setButton(() -> {', '            ui.loadfrag.hide();', '            netClient.disconnectQuietly();']

INPUT_SYMBOLS = ['source_net_client_world_data_begin_state_input.removed_ids', 'source_net_client_world_data_begin_state_input.connecting', 'source_net_client_world_data_begin_state_result.removed_ids', 'source_net_client_world_data_begin_state_result.connecting', 'source_net_client_world_data_begin_state_result.ops', 'source_net_client_world_data_begin_state_result.button_action']


class C08NetClientWorldDataBeginTests(unittest.TestCase):
    def test_c08_net_client_world_data_begin_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.worldDataBegin()', ledger['N2764']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2764']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_world_data_begin_state', ledger['N2764']['godot_owner'])
        self.assertIn('/root/C08NetClientWorldDataBeginProof', ledger['N2764']['runtime_proof'])
        for name in ['test_c08_net_client_world_data_begin_registration', 'test_all_c08_net_client_world_data_begin_input_evidence_is_exact', 'test_net_client_world_data_begin_state', 'test_reference_graph_and_actual_c08_net_client_world_data_begin']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2764']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_client_world_data_begin_state'))
        self.assertTrue(ledger['N2764']['deferred_exprs'])

    def test_all_c08_net_client_world_data_begin_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_world_data_begin_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2764']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_world_data_begin_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_client_world_data_begin_state(removed_ids: Array, connecting: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_net_client_world_data_begin_state("),
            state.index("static func source_net_client_set_position_state("),
        )
        self.assertLess(
            state.index("static func source_net_client_complete_objective_state("),
            state.index("static func source_net_client_world_data_begin_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_world_data_begin(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientWorldDataBeginProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_WORLD_DATA_BEGIN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
