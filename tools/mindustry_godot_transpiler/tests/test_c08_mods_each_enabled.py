import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsEachEnabledProof.gd'

PROOF_KEYS = ['each_enabled_visits_enabled', 'each_enabled_content_errors_included', 'each_enabled_skips_others', 'each_enabled_order_preserved', 'each_enabled_empty_mods', 'each_enabled_none_enabled', 'each_enabled_all_enabled', 'each_enabled_duplicates_kept']

EXPECTED_EXPRS = ['', '    public void eachEnabled(Cons<LoadedMod> cons){', '        orderedMods().each(LoadedMod::enabled, cons);']

INPUT_SYMBOLS = ['source_mods_each_enabled_state_input.mods', 'source_mods_each_enabled_state_result.visited']


class C08ModsEachEnabledTests(unittest.TestCase):
    def test_c08_mods_each_enabled_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.eachEnabled(Cons<LoadedMod>)', ledger['N2754']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2754']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_each_enabled_state', ledger['N2754']['godot_owner'])
        self.assertIn('/root/C08ModsEachEnabledProof', ledger['N2754']['runtime_proof'])
        for name in ['test_c08_mods_each_enabled_registration', 'test_all_c08_mods_each_enabled_input_evidence_is_exact', 'test_mods_each_enabled_state', 'test_reference_graph_and_actual_c08_mods_each_enabled']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2754']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_each_enabled_state'))
        self.assertTrue(ledger['N2754']['deferred_exprs'])

    def test_all_c08_mods_each_enabled_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_each_enabled_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2754']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_each_enabled_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_each_class_state('), state_text.index('static func source_mods_each_enabled_state('))
        self.assertLess(state_text.index('static func source_mods_each_enabled_state('), state_text.index('static func source_mods_context_run_state('))
        self.assertIn('static func source_mods_each_enabled_state(mods: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_each_enabled(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsEachEnabledProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_EACH_ENABLED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
