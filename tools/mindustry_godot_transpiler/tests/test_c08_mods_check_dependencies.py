import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsCheckDependenciesProof.gd'

PROOF_KEYS = ['check_deps_span_soft', 'check_deps_span_hard', 'check_deps_name_and_dep_lines', 'check_deps_soft_lines_suffix', 'check_deps_download_unique_order', 'check_deps_download_all_soft_union', 'check_deps_portrait_row_soft_only', 'check_deps_button_labels']

EXPECTED_EXPRS = ['    private void checkDependencies(Seq<LoadedMod> toCheck, boolean soft){', '        new Dialog(""){{', '            setFillParent(true);', '            cont.margin(15);', '            int span = soft ? 3 : 2;', '            cont.add("@mod.dependencies.error").colspan(span);', '            cont.image().width(300f).colspan(span).pad(2).height(4f).color(Color.scarlet);', '            cont.pane(p -> {', '                toCheck.each(mod -> {', '                    p.add(Core.bundle.get("mods.name") + " [accent]" + mod.meta.displayName).wrap().growX().left().labelAlign(Align.left);', '                    p.table(d -> {', '                        mod.missingDependencies.each(dep -> {', '                            d.add("[lightgray] > []" + dep).wrap().growX().left().labelAlign(Align.left);', '                        if(soft){', '                            mod.missingSoftDependencies.each(dep -> {', '                                d.add("[lightgray] > []" + dep + " [lightgray]" + Core.bundle.get("mod.dependencies.soft")).wrap().growX().left().labelAlign(Align.left);', '                    }).growX().padBottom(8f).padLeft(8f);', '            }).fillX().colspan(span);', '            cont.button("@cancel", Icon.cancel, this::hide).size(160, 50);', '            cont.button(soft ? "@mod.dependencies.downloadreq" : "@mod.dependencies.download", Icon.download, () -> {', '                Seq<String> toImport = new Seq<>();', '                toCheck.each(mod -> mod.missingDependencies.each(toImport::addUnique));', '                downloadDependencies(toImport);', '            if(soft){', '                if(Core.graphics.isPortrait()){', '                cont.button("@mod.dependencies.downloadall", Icon.download, () -> {', '                    toCheck.each(mod -> mod.missingDependencies.each(toImport::addUnique));', '                    toCheck.each(mod -> mod.missingSoftDependencies.each(toImport::addUnique));', '                    downloadDependencies(toImport);', '        }}.show();']

INPUT_SYMBOLS = ['source_mods_check_dependencies_state_input.mods', 'source_mods_check_dependencies_state_input.soft', 'source_mods_check_dependencies_state_input.portrait', 'source_mods_check_dependencies_state_input.mods_name_text', 'source_mods_check_dependencies_state_input.soft_text', 'source_mods_check_dependencies_state_result.ops', 'source_mods_check_dependencies_state_result.span', 'source_mods_check_dependencies_state_result.download', 'source_mods_check_dependencies_state_result.download_all', 'source_mods_check_dependencies_state_result.portrait_checked', 'source_mods_check_dependencies_state_result.soft_text_evaluated']


class C08ModsCheckDependenciesTests(unittest.TestCase):
    def test_c08_mods_check_dependencies_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.checkDependencies(Seq<LoadedMod>, boolean)', ledger['N2824']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2824']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_check_dependencies_state', ledger['N2824']['godot_owner'])
        self.assertIn('/root/C08ModsCheckDependenciesProof', ledger['N2824']['runtime_proof'])
        for name in ['test_c08_mods_check_dependencies_registration', 'test_all_c08_mods_check_dependencies_input_evidence_is_exact', 'test_mods_check_dependencies_state', 'test_reference_graph_and_actual_c08_mods_check_dependencies']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2824']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_check_dependencies_state'))
        self.assertTrue(ledger['N2824']['deferred_exprs'])

    def test_all_c08_mods_check_dependencies_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_check_dependencies_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2824']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_check_dependencies_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_check_warnings_state('), state_text.index('static func source_mods_check_dependencies_state('))
        self.assertLess(state_text.index('static func source_mods_check_dependencies_state('), state_text.index('static func source_mods_download_dependencies_state('))
        self.assertIn('static func source_mods_check_dependencies_state(mods: Array, soft: bool, portrait: bool, mods_name_text: String, soft_text: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_check_dependencies(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsCheckDependenciesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_CHECK_DEPENDENCIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
