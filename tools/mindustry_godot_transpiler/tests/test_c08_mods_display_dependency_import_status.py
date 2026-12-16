import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsDisplayDependencyImportStatusProof.gd'

PROOF_KEYS = ['display_status_success_section', 'display_status_failure_section', 'display_status_both_sections_order', 'display_status_empty_no_sections', 'display_status_hidden_handler_success_only', 'display_status_reload_exit_text', 'display_status_ok_and_close_on_back', 'display_status_accent_scarlet_colors']

EXPECTED_EXPRS = ['    private void displayDependencyImportStatus(Seq<String> failed, Seq<String> success){', '        new Dialog(""){{', '            setFillParent(true);', '            cont.margin(15);', '            cont.add("@mod.dependencies.status").color(Pal.accent).center();', '            cont.image().width(300f).pad(2).height(4f).color(Pal.accent);', '            cont.pane(p -> {', '                if(success.any()){', '                    p.add("@mod.dependencies.success").color(Pal.accent).wrap().fillX().left().labelAlign(Align.left);', '                    p.table(t -> {', '                        success.each(d -> {', '                            t.add("[accent] > []" + d).wrap().growX().left().labelAlign(Align.left);', '                    }).growX().padBottom(8f).padLeft(8f);', '                if(failed.any()){', '                    p.add("@mod.dependencies.failure").color(Color.scarlet).wrap().fillX().left().labelAlign(Align.left);', '                    p.table(t -> {', '                        failed.each(d -> {', '                            t.add("[scarlet] > []" + d).wrap().growX().left().labelAlign(Align.left);', '                    }).growX().padBottom(8f).padLeft(8f);', '            }).fillX();', '            if(success.any()){', '                cont.image().width(300f).pad(2).height(4f).color(Pal.accent);', '                cont.add("@mods.reloadexit").center();', '                hidden(() -> {', '                    Log.info("Exiting to reload mods after dependency auto-import.");', '                    Core.app.exit();', '            cont.button("@ok", this::hide).size(300, 50);', '            closeOnBack();', '        }}.show();']

INPUT_SYMBOLS = ['source_mods_display_dependency_import_status_state_input.failed', 'source_mods_display_dependency_import_status_state_input.success', 'source_mods_display_dependency_import_status_state_result.ops', 'source_mods_display_dependency_import_status_state_result.hidden_handler_registered', 'source_mods_display_dependency_import_status_state_result.close_on_back']


class C08ModsDisplayDependencyImportStatusTests(unittest.TestCase):
    def test_c08_mods_display_dependency_import_status_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.displayDependencyImportStatus(Seq<String>, Seq<String>)', ledger['N2824']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2824']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_display_dependency_import_status_state', ledger['N2824']['godot_owner'])
        self.assertIn('/root/C08ModsDisplayDependencyImportStatusProof', ledger['N2824']['runtime_proof'])
        for name in ['test_c08_mods_display_dependency_import_status_registration', 'test_all_c08_mods_display_dependency_import_status_input_evidence_is_exact', 'test_mods_display_dependency_import_status_state', 'test_reference_graph_and_actual_c08_mods_display_dependency_import_status']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2824']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_display_dependency_import_status_state'))
        self.assertTrue(ledger['N2824']['deferred_exprs'])

    def test_all_c08_mods_display_dependency_import_status_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_display_dependency_import_status_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2824']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_display_dependency_import_status_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_download_dependencies_state('), state_text.index('static func source_mods_display_dependency_import_status_state('))
        self.assertLess(state_text.index('static func source_mods_display_dependency_import_status_state('), state_text.index('static func source_mods_reload_state('))
        self.assertIn('static func source_mods_display_dependency_import_status_state(failed: Array, success: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_display_dependency_import_status(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsDisplayDependencyImportStatusProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_DISPLAY_DEPENDENCY_IMPORT_STATUS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
