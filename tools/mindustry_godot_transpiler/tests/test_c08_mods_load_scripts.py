import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsLoadScriptsProof.gd'

PROOF_KEYS = ['mods_load_scripts_ops', 'mods_load_scripts_created_and_cleared', 'mods_load_scripts_skip_no_finally', 'mods_load_scripts_throw_posted', 'mods_load_scripts_no_recreate', 'mods_load_scripts_keys', 'mods_load_scripts_repeatable', 'mods_load_scripts_not_empty']

EXPECTED_EXPRS = ['    public void loadScripts(){', '        if(skipModCode) return;', '            eachEnabled(mod -> {', '                if(mod.root.child("scripts").exists()){', '                    content.setCurrentMod(mod);', '                    Seq<Fi> allScripts = mod.root.child("scripts").findAll(f -> f.extEquals("js"));', '                    Fi main = allScripts.size == 1 ? allScripts.first() : mod.root.child("scripts").child("main.js");', '                    if(main.exists() && !main.isDirectory()){', '                                scripts = platform.createScripts();', '                            scripts.run(mod, main);', '                                Log.err("Error loading main script @ for mod @.", main.name(), mod.meta.name);', '                        Core.app.post(() -> Log.err("No main.js found for mod @.", mod.meta.name));', '            content.setCurrentMod(null);']

INPUT_SYMBOLS = ['source_mods_load_scripts_state_input.skip_mod_code', 'source_mods_load_scripts_state_input.mods', 'source_mods_load_scripts_state_input.scripts_present', 'source_mods_load_scripts_state_result.ops', 'source_mods_load_scripts_state_result.scripts_present', 'source_mods_load_scripts_state_result.current_mod_cleared']


class C08ModsLoadScriptsTests(unittest.TestCase):
    def test_c08_mods_load_scripts_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.loadScripts()', ledger['N2776']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2776']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_load_scripts_state', ledger['N2776']['godot_owner'])
        self.assertIn('/root/C08ModsLoadScriptsProof', ledger['N2776']['runtime_proof'])
        for name in ['test_c08_mods_load_scripts_registration', 'test_all_c08_mods_load_scripts_input_evidence_is_exact', 'test_mods_load_scripts_state', 'test_reference_graph_and_actual_c08_mods_load_scripts']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2776']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceModsState.source_mods_load_scripts_state'))
        self.assertTrue(ledger['N2776']['deferred_exprs'])

    def test_all_c08_mods_load_scripts_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_load_scripts_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2776']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_load_scripts_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_mods_load_scripts_state(skip_mod_code: bool, mods: Array, scripts_present: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_mods_load_scripts_state("),
            state.index("static func source_mods_handle_content_error_state("),
        )
        self.assertLess(
            state.index("static func source_mods_has_content_errors_state("),
            state.index("static func source_mods_load_scripts_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_load_scripts(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsLoadScriptsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_LOAD_SCRIPTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
