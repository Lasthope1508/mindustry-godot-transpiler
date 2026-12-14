import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsRemoveModProof.gd'

PROOF_KEYS = ['mods_remove_mod_ops', 'mods_remove_mod_removed_identity', 'mods_remove_mod_reload_set', 'mods_remove_mod_android_cache_fail', 'mods_remove_mod_disabled_no_reload', 'mods_remove_mod_keys', 'mods_remove_mod_repeatable', 'mods_remove_mod_not_empty']

EXPECTED_EXPRS = ['    public void removeMod(LoadedMod mod){', '        boolean deleted = true;', '        if(mod.loader != null){', '            if(android){', '                Fi modCacheDir = cacheDir.child(mod.file.nameWithoutExtension());', '                    deleted = modCacheDir.deleteDirectory();', '                    ClassLoaderCloser.close(mod.loader);', '        if(mod.root instanceof ZipFi){', '        deleted &= mod.file.isDirectory() ? mod.file.deleteDirectory() : mod.file.delete();', '        if(!deleted){', '            ui.showErrorMessage("@mod.delete.error");', '        mods.remove(mod);', '        newImports.remove(mod);', '        mod.dispose();', '        if(mod.state != ModState.disabled){', '            requiresReload = true;']

INPUT_SYMBOLS = ['source_mods_remove_mod_state_input.mod', 'source_mods_remove_mod_state_input.mods', 'source_mods_remove_mod_state_input.new_imports', 'source_mods_remove_mod_state_input.requires_reload', 'source_mods_remove_mod_state_result.ops', 'source_mods_remove_mod_state_result.deleted', 'source_mods_remove_mod_state_result.error_message', 'source_mods_remove_mod_state_result.mods', 'source_mods_remove_mod_state_result.new_imports', 'source_mods_remove_mod_state_result.requires_reload']


class C08ModsRemoveModTests(unittest.TestCase):
    def test_c08_mods_remove_mod_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.removeMod(LoadedMod)', ledger['N2776']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2776']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_remove_mod_state', ledger['N2776']['godot_owner'])
        self.assertIn('/root/C08ModsRemoveModProof', ledger['N2776']['runtime_proof'])
        for name in ['test_c08_mods_remove_mod_registration', 'test_all_c08_mods_remove_mod_input_evidence_is_exact', 'test_mods_remove_mod_state', 'test_reference_graph_and_actual_c08_mods_remove_mod']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2776']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceModsState.source_mods_remove_mod_state'))
        self.assertTrue(ledger['N2776']['deferred_exprs'])

    def test_all_c08_mods_remove_mod_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_remove_mod_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2776']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_remove_mod_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_mods_remove_mod_state(mod: Dictionary, mods: Array, new_imports: Array, requires_reload: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_mods_remove_mod_state("),
            state.index("static func source_mods_get_scripts_state("),
        )
        self.assertLess(
            state.index("static func source_mods_get_page_state("),
            state.index("static func source_mods_remove_mod_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_remove_mod(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsRemoveModProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_REMOVE_MOD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
