import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameServiceState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GameServiceCheckUpdateProof.gd'

PROOF_KEYS = ['non_campaign_noop', 'max_unit_and_poly', 'poly_threshold_10', 'fill_core_break', 'fill_core_empty_items', 'power_thresholds_strict', 'graph_short_circuit', 'balance_times_60']

EXPECTED_EXPRS = ['    private void checkUpdate(){', '        if(campaign()){', '            SStat.maxUnitActive.max(Groups.unit.count(t -> t.team == player.team()));', '            if(Groups.unit.count(u -> u.type == UnitTypes.poly && u.team == player.team()) >= 10){', '                active10Polys.complete();', '            for(Building entity : player.team().cores()){', '                if(!content.items().contains(i -> i.isOnPlanet(state.getPlanet()) && entity.items.get(i) < entity.block.itemCapacity)){', '                    fillCoreAllCampaign.complete();', '            for(var up : Groups.powerGraph){', '                var graph = up.graph();', '                if(graph.all.size > 1 && graph.all.first().team == player.team() && graph.hasPowerBalanceSamples()){', '                    float balance = graph.getPowerBalance() * 60f;', '                    if(balance < -10_000) negative10kPower.complete();', '                    if(balance > 100_000) positive100kPower.complete();', '                    if(graph.getBatteryStored() > 1_000_000) store1milPower.complete();']

INPUT_SYMBOLS = ['source_game_service_check_update_state_input.context', 'source_game_service_check_update_state_result.completed', 'source_game_service_check_update_state_result.ops', 'source_game_service_check_update_state_result.cores_checked', 'source_game_service_check_update_state_result.graphs_checked']


class C08GameServiceCheckUpdateTests(unittest.TestCase):
    def test_c08_game_service_check_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('GameService.checkUpdate()', ledger['N2839']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2839']['source_symbols'])
        self.assertIn('SourceGameServiceState.source_game_service_check_update_state', ledger['N2839']['godot_owner'])
        self.assertIn('/root/C08GameServiceCheckUpdateProof', ledger['N2839']['runtime_proof'])
        for name in ['test_c08_game_service_check_update_registration', 'test_all_c08_game_service_check_update_input_evidence_is_exact', 'test_game_service_check_update_state', 'test_reference_graph_and_actual_c08_game_service_check_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2839']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameServiceState.source_game_service_check_update_state'))
        self.assertTrue(ledger['N2839']['deferred_exprs'])

    def test_all_c08_game_service_check_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameServiceState.source_game_service_check_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/service/GameService.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2839']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_game_service_check_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_game_service_check_update_state(context: Dictionary) -> Dictionary:', state)
        self.assertLess(state.index('static func source_game_service_check_all_blocks_state('), state.index('static func source_game_service_check_update_state('))
        self.assertLess(state.index('static func source_game_service_check_update_state('), state.index('static func source_game_service_save_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_game_service_check_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GameServiceCheckUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GAME_SERVICE_CHECK_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
