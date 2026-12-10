import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsOrderedModsProof.gd'

PROOF_KEYS = ['ordered_mods_dependency_order', 'ordered_mods_disabled_excluded', 'ordered_mods_cache_hit', 'ordered_mods_empty_cache_hit', 'ordered_mods_cache_state_set', 'ordered_mods_missing_dependency_included', 'ordered_mods_empty', 'ordered_mods_two_key_envelope']

EXPECTED_EXPRS = ['    public Seq<LoadedMod> orderedMods(){', '        if(lastOrderedMods == null){', '            Seq<LoadedMod> enabled = mods.select(LoadedMod::enabled);', '            var mapping = enabled.asMap(m -> m.meta.internalName);', '            lastOrderedMods = resolveDependencies(enabled.map(m -> m.meta)).orderedKeys().map(mapping::get);', '        return lastOrderedMods;', 'public class Mods implements Loadable{']

INPUT_SYMBOLS = ['source_mods_ordered_mods_input.last_ordered_mods', 'source_mods_ordered_mods_input.mods', 'source_mods_ordered_mods_input.keys', 'source_mods_ordered_mods_input.settings_enabled', 'source_mods_ordered_mods_result.ordered_mods', 'source_mods_ordered_mods_result.last_ordered_mods']


class C08ModsOrderedModsTests(unittest.TestCase):
    def test_c08_mods_ordered_mods_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.orderedMods()', ledger['N2679']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2679']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_ordered_mods_state', ledger['N2679']['godot_owner'])
        self.assertIn('/root/C08ModsOrderedModsProof', ledger['N2679']['runtime_proof'])
        for name in ['test_c08_mods_ordered_mods_registration', 'test_all_c08_mods_ordered_mods_input_evidence_is_exact', 'test_mods_ordered_mods_state', 'test_reference_graph_and_actual_c08_mods_ordered_mods']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2679']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_ordered_mods_state'))
        self.assertTrue(ledger['N2679']['deferred_exprs'])

    def test_all_c08_mods_ordered_mods_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_ordered_mods_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2679']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_ordered_mods_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_skip_mod_loading_state('), state_text.index('static func source_mods_ordered_mods_state('))
        self.assertLess(state_text.index('static func source_mods_ordered_mods_state('), state_text.index('static func source_mods_locate_mod_state('))
        self.assertIn('static func source_mods_ordered_mods_state(last_ordered_mods: Variant, mods: Array, keys: Array, settings_enabled: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_ordered_mods(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsOrderedModsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_ORDERED_MODS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
