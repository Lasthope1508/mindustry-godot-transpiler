import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameLoopRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LogicPlayProof.gd'

PROOF_KEYS = ['lp_wavetime_double_spacing', 'lp_wavetime_initial_campaign_mult', 'lp_items_non_campaign', 'lp_items_blocked_campaign_loadout', 'lp_items_preset_allows', 'lp_cap_storage', 'lp_clear_before_add', 'lp_heal_all_cores']

EXPECTED_EXPRS = ['    public void play(){', '        state.wavetime = (state.rules.initialWaveSpacing <= 0 ? state.rules.waveSpacing * 2 : state.rules.initialWaveSpacing) * (state.isCampaign() ? state.getPlanet().campaignRules.difficulty.waveTimeMultiplier : 1f);', '        state.stats = new GameStats();', '        Events.fire(new PlayEvent());', '        if(!state.isCampaign() || !state.rules.sector.planet.allowLaunchLoadout || (state.rules.sector.preset != null && state.rules.sector.preset.addStartingItems)){', '            for(TeamData team : state.teams.getActive()){', '                if(team.hasCore()){', '                    CoreBuild entity = team.core();', '                    entity.items.clear();', '                    for(ItemStack stack : state.rules.loadout){', '                        entity.items.add(stack.item, Math.min(stack.amount, entity.storageCapacity - entity.items.get(stack.item)));', '        //heal all cores on game start', '                entity.heal();']

INPUT_SYMBOLS = ['source_logic_play_state_input.initial_wave_spacing', 'source_logic_play_state_input.wave_spacing', 'source_logic_play_state_input.is_campaign', 'source_logic_play_state_input.difficulty_wave_time_multiplier', 'source_logic_play_state_input.allow_launch_loadout', 'source_logic_play_state_input.preset_present', 'source_logic_play_state_input.preset_add_starting_items', 'source_logic_play_state_input.loadout', 'source_logic_play_state_input.teams', 'source_logic_play_state_result.ops', 'source_logic_play_state_result.wavetime', 'source_logic_play_state_result.starting_items_applied', 'source_logic_play_state_result.allow_launch_checked', 'source_logic_play_state_result.preset_checked', 'source_logic_play_state_result.teams']


class LogicPlayTests(unittest.TestCase):
    def test_c08_logic_play_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Logic.play()', ledger['N2813']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2813']['source_symbols'])
        self.assertIn('SourceGameLoopRuntimeState.source_logic_play_state', ledger['N2813']['godot_owner'])
        self.assertIn('/root/C08LogicPlayProof', ledger['N2813']['runtime_proof'])
        for name in ['test_c08_logic_play_registration', 'test_all_c08_logic_play_input_evidence_is_exact', 'test_logic_play_state', 'test_reference_graph_and_actual_c08_logic_play']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2813']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_play_state'))
        self.assertTrue(ledger['N2813']['deferred_exprs'])

    def test_all_c08_logic_play_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_play_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Logic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2813']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_logic_play_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_game_loop_state_accessors_state('), state_text.index('static func source_logic_play_state('))
        self.assertLess(state_text.index('static func source_logic_play_state('), state_text.index('static func source_logic_reset_state('))
        self.assertIn('static func source_logic_play_state(initial_wave_spacing: float, wave_spacing: float, is_campaign: bool, difficulty_wave_time_multiplier: float, allow_launch_loadout: bool, preset_present: bool, preset_add_starting_items: bool, loadout: Array, teams: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_logic_play(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LogicPlayProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOGIC_PLAY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
