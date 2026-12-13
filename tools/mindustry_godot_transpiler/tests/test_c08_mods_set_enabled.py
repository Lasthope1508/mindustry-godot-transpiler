import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsSetEnabledProof.gd'

PROOF_KEYS = ['set_enabled_enable_change', 'set_enabled_disable_change', 'set_enabled_no_change_no_ops', 'set_enabled_content_errors_counts_enabled', 'set_enabled_settings_key_built', 'set_enabled_update_ops_all_mods', 'set_enabled_sorted_after_state', 'set_enabled_no_change_sorted_null']

EXPECTED_EXPRS = ['', '    public void setEnabled(LoadedMod mod, boolean enabled){', '        if(mod.enabled() != enabled){', '            Core.settings.put("mod-" + mod.name + "-enabled", enabled);', '            requiresReload = true;', '            mod.state = enabled ? ModState.enabled : ModState.disabled;', '            mods.each(this::updateDependencies);', '            sortMods();']

INPUT_SYMBOLS = ['source_mods_set_enabled_state_input.mod_name', 'source_mods_set_enabled_state_input.mod_state', 'source_mods_set_enabled_state_input.enabled', 'source_mods_set_enabled_state_input.mods', 'source_mods_set_enabled_state_result.changed', 'source_mods_set_enabled_state_result.ops', 'source_mods_set_enabled_state_result.state', 'source_mods_set_enabled_state_result.requires_reload', 'source_mods_set_enabled_state_result.sorted_mods']


class C08ModsSetEnabledTests(unittest.TestCase):
    def test_c08_mods_set_enabled_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.setEnabled(LoadedMod, boolean)', ledger['N2754']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2754']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_set_enabled_state', ledger['N2754']['godot_owner'])
        self.assertIn('/root/C08ModsSetEnabledProof', ledger['N2754']['runtime_proof'])
        for name in ['test_c08_mods_set_enabled_registration', 'test_all_c08_mods_set_enabled_input_evidence_is_exact', 'test_mods_set_enabled_state', 'test_reference_graph_and_actual_c08_mods_set_enabled']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2754']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_set_enabled_state'))
        self.assertTrue(ledger['N2754']['deferred_exprs'])

    def test_all_c08_mods_set_enabled_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_set_enabled_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2754']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_set_enabled_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_get_mod_strings_state('), state_text.index('static func source_mods_set_enabled_state('))
        self.assertLess(state_text.index('static func source_mods_set_enabled_state('), state_text.index('static func source_mods_get_incompatibility_state('))
        self.assertIn('static func source_mods_set_enabled_state(mod_name: String, mod_state: String, enabled: bool, mods: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_set_enabled(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsSetEnabledProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_SET_ENABLED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
