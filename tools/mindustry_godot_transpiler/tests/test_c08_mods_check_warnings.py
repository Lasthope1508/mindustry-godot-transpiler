import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsCheckWarningsProof.gd'

PROOF_KEYS = ['check_warnings_scripts_error_message', 'check_warnings_scripts_null_short_circuit', 'check_warnings_error_dialog_pane', 'check_warnings_disabled_mod_not_in_pane', 'check_warnings_details_button_descriptor', 'check_warnings_missing_deps_check', 'check_warnings_no_deps_no_check', 'check_warnings_loadfrag_hide_twice']

EXPECTED_EXPRS = ['    private void checkWarnings(){', '        if(scripts != null && scripts.hasErrored()){', '           ui.showErrorMessage("@mod.scripts.disable");', '        if(mods.contains(LoadedMod::hasContentErrors)){', '            new Dialog(""){{', '                setFillParent(true);', '                cont.margin(15);', '                cont.add("@error.title");', '                cont.image().width(300f).pad(2).colspan(2).height(4f).color(Color.scarlet);', '                cont.add("@mod.errors").wrap().growX().center().labelAlign(Align.center);', '                cont.pane(p -> {', '                    mods.each(m -> m.enabled() && m.hasContentErrors(), m -> {', '                        p.add(m.name).color(Pal.accent).left();', '                        p.image().fillX().pad(4).color(Pal.accent);', '                        p.table(d -> {', '                            d.left().marginLeft(15f);', '                            for(Content c : m.erroredContent){', '                                d.add(c.minfo.sourceFile.nameWithoutExtension()).left().padRight(10);', '                                d.button("@details", Icon.downOpen, Styles.cleart, () -> {', '                                        cont.pane(e -> e.add(c.minfo.error).wrap().grow().labelAlign(Align.center, Align.left)).grow();', '                                        cont.button("@ok", Icon.left, this::hide).size(240f, 60f);', '                                }).size(190f, 50f).left().marginLeft(6);', '                        }).left();', '                cont.button("@ok", this::hide).size(300, 50);', '            }}.show();', '        Seq<LoadedMod> toCheck = mods.select(mod -> mod.shouldBeEnabled() && mod.hasUnmetDependencies());', '        if(!toCheck.isEmpty()){', '            checkDependencies(toCheck, false);']

INPUT_SYMBOLS = ['source_mods_check_warnings_state_input.scripts_present', 'source_mods_check_warnings_state_input.scripts_errored', 'source_mods_check_warnings_state_input.mods', 'source_mods_check_warnings_state_result.ops', 'source_mods_check_warnings_state_result.to_check', 'source_mods_check_warnings_state_result.scripts_errored_checked', 'source_mods_check_warnings_state_result.error_dialog_shown']


class C08ModsCheckWarningsTests(unittest.TestCase):
    def test_c08_mods_check_warnings_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.checkWarnings()', ledger['N2824']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2824']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_check_warnings_state', ledger['N2824']['godot_owner'])
        self.assertIn('/root/C08ModsCheckWarningsProof', ledger['N2824']['runtime_proof'])
        for name in ['test_c08_mods_check_warnings_registration', 'test_all_c08_mods_check_warnings_input_evidence_is_exact', 'test_mods_check_warnings_state', 'test_reference_graph_and_actual_c08_mods_check_warnings']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2824']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_check_warnings_state'))
        self.assertTrue(ledger['N2824']['deferred_exprs'])

    def test_all_c08_mods_check_warnings_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_check_warnings_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2824']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_check_warnings_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_build_files_state('), state_text.index('static func source_mods_check_warnings_state('))
        self.assertLess(state_text.index('static func source_mods_check_warnings_state('), state_text.index('static func source_mods_check_dependencies_state('))
        self.assertIn('static func source_mods_check_warnings_state(scripts_present: bool, scripts_errored: bool, mods: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_check_warnings(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsCheckWarningsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_CHECK_WARNINGS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
