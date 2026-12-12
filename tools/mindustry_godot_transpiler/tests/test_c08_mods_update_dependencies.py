import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsUpdateDependenciesProof.gd'

PROOF_KEYS = ['all_found', 'missing_hard', 'missing_soft', 'order_preserved', 'empty_meta', 'all_missing', 'duplicates_kept', 'inputs_not_mutated']

EXPECTED_EXPRS = ['    private void updateDependencies(LoadedMod mod){', '        mod.dependencies.clear();', '        mod.missingDependencies.clear();', '        mod.missingSoftDependencies.clear();', '        mod.dependencies = mod.meta.dependencies.map(this::locateMod);', '        mod.softDependencies = mod.meta.softDependencies.map(this::locateMod);', '        for(int i = 0; i < mod.dependencies.size; i++){', '            if(mod.dependencies.get(i) == null){', '                mod.missingDependencies.add(mod.meta.dependencies.get(i));', '            }', '        }', '        for(int i = 0; i < mod.softDependencies.size; i++){', '            if(mod.softDependencies.get(i) == null){', '                mod.missingSoftDependencies.add(mod.meta.softDependencies.get(i));', '            }', '        }', '    }']

INPUT_SYMBOLS = ['source_mods_update_dependencies_input.meta_dependencies', 'source_mods_update_dependencies_input.meta_soft_dependencies', 'source_mods_update_dependencies_input.located_dependencies', 'source_mods_update_dependencies_input.located_soft_dependencies', 'source_mods_update_dependencies_result.dependencies', 'source_mods_update_dependencies_result.soft_dependencies', 'source_mods_update_dependencies_result.missing_dependencies', 'source_mods_update_dependencies_result.missing_soft_dependencies']


class C08ModsUpdateDependenciesTests(unittest.TestCase):
    def test_c08_mods_update_dependencies_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.updateDependencies(LoadedMod)', ledger['N2723']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2723']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_update_dependencies_state', ledger['N2723']['godot_owner'])
        self.assertIn('/root/C08ModsUpdateDependenciesProof', ledger['N2723']['runtime_proof'])
        for name in ['test_c08_mods_update_dependencies_registration', 'test_all_c08_mods_update_dependencies_input_evidence_is_exact', 'test_mods_update_dependencies_state', 'test_reference_graph_and_actual_c08_mods_update_dependencies']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2723']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_update_dependencies_state'))
        self.assertTrue(ledger['N2723']['deferred_exprs'])

    def test_all_c08_mods_update_dependencies_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_update_dependencies_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2723']['exact_exprs'], expr)

    def test_mods_update_dependencies_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_sort_mods_state('), state_text.index('static func source_mods_update_dependencies_state('))
        self.assertLess(state_text.index('static func source_mods_update_dependencies_state('), state_text.index('static func source_mods_ordered_mods_state('))
        self.assertIn('static func source_mods_update_dependencies_state(meta_dependencies: Array, meta_soft_dependencies: Array, located_dependencies: Array, located_soft_dependencies: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_update_dependencies(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsUpdateDependenciesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_UPDATE_DEPENDENCIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
