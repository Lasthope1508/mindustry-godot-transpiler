import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIInitProof.gd'

PROOF_KEYS = ['full_order_construction_and_builds', 'bundle_missing_and_throw', 'construction_throw_stops_later', 'scene_null_after_construction', 'group_config_and_scene_add_throws', 'build_throw_stops_later_hints_never', 'visible_lambdas_menu_game', 'visible_unregistered_never_fire']

EXPECTED_EXPRS = ['        billions = Core.bundle.get("unit.billions");', '        millions = Core.bundle.get("unit.millions");', '        thousands = Core.bundle.get("unit.thousands");', '        menuGroup = new WidgetGroup();', '        hudGroup = new WidgetGroup();', '        menufrag = new MenuFragment();', '        hudfrag = new HudFragment();', '        hints = new HintsFragment();', '        chatfrag = new ChatFragment();', '        minimapfrag = new MinimapFragment();', '        listfrag = new PlayerListFragment();', '        loadfrag = new LoadingFragment();', '        consolefrag = new ConsoleFragment();', '        picker = new ColorPicker();', '        effects = new EffectsDialog();', '        editor = new MapEditorDialog();', '        controls = new KeybindDialog();', '        restart = new GameOverDialog();', '        join = new JoinDialog();', '        discord = new DiscordDialog();', '        load = new LoadDialog();', '        custom = new CustomGameDialog();', '        language = new LanguageDialog();', '        database = new DatabaseDialog();', '        settings = new SettingsMenuDialog();', '        host = new HostDialog();', '        paused = new PausedDialog();', '        about = new AboutDialog();', '        bans = new BansDialog();', '        admins = new AdminsDialog();', '        traces = new TraceDialog();', '        maps = new EditorMapsDialog();', '        content = new ContentInfoDialog();', '        planet = new PlanetDialog();', '        research = new ResearchDialog();', '        mods = new ModsDialog();', '        schematics = new SchematicsDialog();', '        logic = new LogicDialog();', '        fullText = new FullTextDialog();', '        campaignComplete = new CampaignCompleteDialog();', '        campaignRules = new CampaignRulesDialog();', '        followUpMenus = new IntMap<>();', '        Group group = Core.scene.root;', '        menuGroup.setFillParent(true);', '        menuGroup.touchable = Touchable.childrenOnly;', '        menuGroup.visible(() -> state.isMenu());', '        hudGroup.setFillParent(true);', '        hudGroup.touchable = Touchable.childrenOnly;', '        hudGroup.visible(() -> state.isGame());', '        Core.scene.add(menuGroup);', '        Core.scene.add(hudGroup);', '        hudfrag.build(hudGroup);', '        menufrag.build(menuGroup);', '        chatfrag.build(hudGroup);', '        minimapfrag.build(hudGroup);', '        listfrag.build(hudGroup);', '        consolefrag.build(hudGroup);', '        loadfrag.build(group);', '        new FadeInFragment().build(group);']

DEFERRED_EXPRS = ['    @Override', '    public void init(){', '    }']

INPUT_SYMBOLS = ['source_ui_init_state_input.bundle_values', 'source_ui_init_state_input.bundle_throws_at', 'source_ui_init_state_input.construction_throws_at', 'source_ui_init_state_input.prior_follow_up_menu_ids', 'source_ui_init_state_input.scene_present', 'source_ui_init_state_input.group_config_throws_at', 'source_ui_init_state_input.scene_add_throws_at', 'source_ui_init_state_input.build_throws_at', 'source_ui_init_state_input.invoke_visible', 'source_ui_init_state_input.is_menu', 'source_ui_init_state_input.is_game', 'source_ui_init_state_result.ops', 'source_ui_init_state_result.billions', 'source_ui_init_state_result.millions', 'source_ui_init_state_result.thousands', 'source_ui_init_state_result.constructed', 'source_ui_init_state_result.follow_up_menus_overwritten', 'source_ui_init_state_result.follow_up_menu_ids', 'source_ui_init_state_result.scene_root_read', 'source_ui_init_state_result.menu_group', 'source_ui_init_state_result.hud_group', 'source_ui_init_state_result.scene_added', 'source_ui_init_state_result.builds', 'source_ui_init_state_result.hints_built', 'source_ui_init_state_result.menu_visible', 'source_ui_init_state_result.hud_visible', 'source_ui_init_state_result.thrown_error', 'source_ui_init_state_result.thrown_stage']


class C08UIInitTests(unittest.TestCase):
    def test_c08_ui_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UI.init()', ledger['N2944']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2944']['source_symbols'])
        self.assertIn('SourceUIState.source_ui_init_state', ledger['N2944']['godot_owner'])
        self.assertIn('/root/C08UIInitProof', ledger['N2944']['runtime_proof'])
        for name in ['test_c08_ui_init_registration', 'test_all_c08_ui_init_input_evidence_is_exact', 'test_ui_init_state', 'test_reference_graph_and_actual_c08_ui_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2944']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUIState.source_ui_init_state'))
        self.assertTrue(ledger['N2944']['deferred_exprs'])

    def test_all_c08_ui_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2944']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        for expr in DEFERRED_EXPRS:
            with self.subTest(expr=expr):
                self.assertNotIn(expr, ledger['N2944']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_init_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_ui_init_state(', state)
        self.assertLess(state.index('static func source_ui_update_state('), state.index('static func source_ui_init_state('))
        self.assertLess(state.index('static func source_ui_init_state('), state.index('static func source_ui_update_margins_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
