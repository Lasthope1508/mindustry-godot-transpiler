import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlUpdateProof.gd'

PROOF_KEYS = ['assets_null_early_return', 'saves_assets_exception_error_fullscreen', 'nan_player_camera', 'game_branch_unlock_rpc_indicators', 'background_cutscene_pause_key', 'after_game_over_menu_screenshot', 'menu_branch_back_chain', 'stage_throws_cut_rest']

EXPECTED_EXPRS = ['        //this happens on Android and nobody knows why', '        if(assets == null) return;', '        saves.update();', '        //update and load any requested assets', '            assets.update();', '        }catch(Exception ignored){', '        input.updateState();', '        sound.update();', '        if(Core.input.keyTap(Binding.fullscreen)){', '            boolean full = settings.getBool("fullscreen");', '            graphics.setFullscreen(!full);', '            settings.put("fullscreen", !full);', '        if(Float.isNaN(Vars.player.x) || Float.isNaN(Vars.player.y)){', '            player.set(0, 0);', '            if(!player.dead()) player.unit().kill();', '        if(Float.isNaN(camera.position.x)) camera.position.x = world.unitWidth()/2f;', '        if(Float.isNaN(camera.position.y)) camera.position.y = world.unitHeight()/2f;', '            input.update();', '            input.updateSelectQuadtree();', '            if(!state.isPaused()){', '                indicators.update();', '            //auto-update rpc every 5 seconds', '            if(timer.get(0, 60 * 5)){', '                platform.updateRPC();', '            //unlock core items', '            var core = state.rules.defaultTeam.core();', '            if(!net.client() && core != null && state.isCampaign()){', '                core.items.each((i, a) -> i.unlock());', '            if(backgroundPaused && settings.getBool("backgroundpause") && !net.active() && !state.rules.pauseDisabled){', '                state.set(State.paused);', '            //cannot launch while paused', '            if(state.isPaused() && renderer.isCutscene()){', '                state.set(State.playing);', '            if(!net.client() && Core.input.keyTap(Binding.pause) && !(state.isCampaign() && state.afterGameOver) && !renderer.isCutscene() && !scene.hasDialog() && !scene.hasKeyboard() && !ui.restart.isShown() && (state.is(State.paused) || state.is(State.playing))){', '                if(state.rules.pauseDisabled){', '                    ui.hudfrag.showPauseDisabled();', '                    state.set(state.isPaused() ? State.playing : State.paused);', '            if(state.isCampaign() && state.afterGameOver){', '                state.set(State.paused);', '            if(Core.input.keyTap(Binding.menu) && !ui.restart.isShown() && !ui.minimapfrag.shown()){', '                if(ui.chatfrag.shown()){', '                    ui.chatfrag.hide();', '                }else if(!ui.paused.isShown() && !scene.hasDialog()){', '                    ui.paused.show();', '                    if(!net.active() && !state.rules.pauseDisabled){', '                        state.set(State.paused);', '            if(!mobile && Core.input.keyTap(Binding.screenshot) && !scene.hasField() && !scene.hasKeyboard()){', '                renderer.takeMapScreenshot();', '            //this runs in the menu', '            if(!state.isPaused()){', '                Time.update();', '            if(!scene.hasDialog() && !scene.root.getChildren().isEmpty() && !(scene.root.getChildren().peek() instanceof Dialog) && Core.input.keyTap(KeyCode.back)){', '                platform.hide();']

DEFERRED_EXPRS = ['    @Override', '    public void update(){', '        try{', '        if(state.isGame()){', '                }else{', '                    }', '        }else{', '    }']

INPUT_SYMBOLS = ['source_control_update_state_input.assets_present', 'source_control_update_state_input.saves_update_throws', 'source_control_update_state_input.assets_update_throw_kind', 'source_control_update_state_input.input_update_state_throws', 'source_control_update_state_input.sound_update_throws', 'source_control_update_state_input.key_fullscreen', 'source_control_update_state_input.settings_fullscreen', 'source_control_update_state_input.settings_get_fullscreen_throws', 'source_control_update_state_input.set_fullscreen_throws', 'source_control_update_state_input.settings_put_fullscreen_throws', 'source_control_update_state_input.player_x', 'source_control_update_state_input.player_y', 'source_control_update_state_input.player_set_throws', 'source_control_update_state_input.player_dead', 'source_control_update_state_input.player_unit_present', 'source_control_update_state_input.unit_kill_throws', 'source_control_update_state_input.camera_x', 'source_control_update_state_input.camera_y', 'source_control_update_state_input.unit_width', 'source_control_update_state_input.unit_height', 'source_control_update_state_input.unit_width_throws', 'source_control_update_state_input.unit_height_throws', 'source_control_update_state_input.state_name', 'source_control_update_state_input.input_update_throws', 'source_control_update_state_input.input_update_select_throws', 'source_control_update_state_input.indicators_update_throws', 'source_control_update_state_input.timer_get', 'source_control_update_state_input.timer_get_throws', 'source_control_update_state_input.update_rpc_throws', 'source_control_update_state_input.core_present', 'source_control_update_state_input.core_lookup_throws', 'source_control_update_state_input.net_client', 'source_control_update_state_input.is_campaign', 'source_control_update_state_input.core_items', 'source_control_update_state_input.core_items_each_throw_index', 'source_control_update_state_input.background_paused', 'source_control_update_state_input.settings_backgroundpause', 'source_control_update_state_input.settings_get_backgroundpause_throws', 'source_control_update_state_input.net_active', 'source_control_update_state_input.pause_disabled', 'source_control_update_state_input.renderer_cutscene', 'source_control_update_state_input.key_pause', 'source_control_update_state_input.after_game_over', 'source_control_update_state_input.scene_has_dialog', 'source_control_update_state_input.scene_has_keyboard', 'source_control_update_state_input.restart_shown', 'source_control_update_state_input.show_pause_disabled_throws', 'source_control_update_state_input.state_set_throws', 'source_control_update_state_input.key_menu', 'source_control_update_state_input.minimap_shown', 'source_control_update_state_input.chat_shown', 'source_control_update_state_input.chat_hide_throws', 'source_control_update_state_input.paused_shown', 'source_control_update_state_input.paused_show_throws', 'source_control_update_state_input.mobile', 'source_control_update_state_input.key_screenshot', 'source_control_update_state_input.scene_has_field', 'source_control_update_state_input.take_screenshot_throws', 'source_control_update_state_input.time_update_throws', 'source_control_update_state_input.root_children', 'source_control_update_state_input.key_back', 'source_control_update_state_input.platform_hide_throws', 'source_control_update_state_result.ops', 'source_control_update_state_result.evaluated', 'source_control_update_state_result.returned_early', 'source_control_update_state_result.assets_exception_ignored', 'source_control_update_state_result.settings_fullscreen', 'source_control_update_state_result.player_x', 'source_control_update_state_result.player_y', 'source_control_update_state_result.camera_x', 'source_control_update_state_result.camera_y', 'source_control_update_state_result.state_name', 'source_control_update_state_result.unlocked', 'source_control_update_state_result.thrown_error', 'source_control_update_state_result.thrown_stage']


class C08ControlUpdateTests(unittest.TestCase):
    def test_c08_control_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.update()', ledger['N2947']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2947']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_update_state', ledger['N2947']['godot_owner'])
        self.assertIn('/root/C08ControlUpdateProof', ledger['N2947']['runtime_proof'])
        for name in ['test_c08_control_update_registration', 'test_all_c08_control_update_input_evidence_is_exact', 'test_control_update_state', 'test_reference_graph_and_actual_c08_control_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2947']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameHeadlessState.source_control_update_state'))
        self.assertTrue(ledger['N2947']['deferred_exprs'])

    def test_all_c08_control_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2947']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2947']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_control_update_state(', state)
        self.assertLess(state.index('static func source_control_init_state('), state.index('static func source_control_update_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08CONTROL_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
