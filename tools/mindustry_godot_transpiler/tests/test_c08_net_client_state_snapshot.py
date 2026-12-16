import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientStateSnapshotProof.gd'

PROOF_KEYS = ['ss_wave_up_fires_event', 'ss_wave_down_no_event_overwrites', 'ss_menu_skips_set_state', 'ss_tps_unsigned', 'ss_seeds_and_seconds', 'ss_core_items_read', 'ss_empty_cores_throwaway_read', 'ss_io_error_wrapped_state_kept']

EXPECTED_EXPRS = ['    public static void stateSnapshot(float waveTime, int wave, int enemies, boolean paused, boolean gameOver, int timeData, byte tps, long rand0, long rand1, byte[] coreData){', '            if(wave > state.wave){', '                Events.fire(new WaveEvent());', '            state.serverTps = tps & 0xff;', '            GlobalVars.rand.seed0 = rand0;', '            GlobalVars.rand.seed1 = rand1;', '            universe.updateNetSeconds(timeData);', '                if(data.cores.any()){', '                    new ItemModule().read(dataReads);']

INPUT_SYMBOLS = ['source_net_client_state_snapshot_state_input.state', 'source_net_client_state_snapshot_state_input.wave_time', 'source_net_client_state_snapshot_state_input.wave', 'source_net_client_state_snapshot_state_input.enemies', 'source_net_client_state_snapshot_state_input.paused', 'source_net_client_state_snapshot_state_input.game_over', 'source_net_client_state_snapshot_state_input.time_data', 'source_net_client_state_snapshot_state_input.tps', 'source_net_client_state_snapshot_state_input.rand0', 'source_net_client_state_snapshot_state_input.rand1', 'source_net_client_state_snapshot_state_input.core_data', 'source_net_client_state_snapshot_state_input.teams', 'source_net_client_state_snapshot_state_input.read_error', 'source_net_client_state_snapshot_state_result.ops', 'source_net_client_state_snapshot_state_result.state', 'source_net_client_state_snapshot_state_result.throws', 'source_net_client_state_snapshot_state_result.error']


class NetClientStateSnapshotTests(unittest.TestCase):
    def test_c08_net_client_state_snapshot_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.stateSnapshot(float,int,int,boolean,boolean,int,byte,long,long,byte[])', ledger['N2814']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2814']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_state_snapshot_state', ledger['N2814']['godot_owner'])
        self.assertIn('/root/C08NetClientStateSnapshotProof', ledger['N2814']['runtime_proof'])
        for name in ['test_c08_net_client_state_snapshot_registration', 'test_all_c08_net_client_state_snapshot_input_evidence_is_exact', 'test_net_client_state_snapshot_state', 'test_reference_graph_and_actual_c08_net_client_state_snapshot']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2814']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_state_snapshot_state'))
        self.assertTrue(ledger['N2814']['deferred_exprs'])

    def test_all_c08_net_client_state_snapshot_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_state_snapshot_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2814']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_state_snapshot_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_client_block_snapshot_state('), state_text.index('static func source_net_client_state_snapshot_state('))
        self.assertLess(state_text.index('static func source_net_client_state_snapshot_state('), state_text.index('static func source_net_client_update_state('))
        self.assertIn('static func source_net_client_state_snapshot_state(state: Dictionary, wave_time: float, wave: int, enemies: int, paused: bool, game_over: bool, time_data: int, tps: int, rand0: int, rand1: int, core_data: PackedByteArray, teams: Array, read_error: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_state_snapshot(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientStateSnapshotProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_STATE_SNAPSHOT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
