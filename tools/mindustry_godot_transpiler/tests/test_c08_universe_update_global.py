import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUniverseState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UniverseUpdateGlobalProof.gd'

PROOF_KEYS = ['universe_update_global_roots_only', 'universe_update_global_ops', 'universe_update_global_no_roots', 'universe_update_global_empty', 'universe_update_global_duplicates_kept', 'universe_update_global_visited_order', 'universe_update_global_child_skipped', 'universe_update_global_single_root']

EXPECTED_EXPRS = ['    public void updateGlobal(){', '        for(Planet planet : content.planets()){', '            if(planet.parent == null) updatePlanet(planet);']

INPUT_SYMBOLS = ['source_universe_update_global_state_input.planets', 'source_universe_update_global_state_result.updated', 'source_universe_update_global_state_result.ops']


class C08UniverseUpdateGlobalTests(unittest.TestCase):
    def test_c08_universe_update_global_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Universe.updateGlobal()', ledger['N2774']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2774']['source_symbols'])
        self.assertIn('SourceUniverseState.source_universe_update_global_state', ledger['N2774']['godot_owner'])
        self.assertIn('/root/C08UniverseUpdateGlobalProof', ledger['N2774']['runtime_proof'])
        for name in ['test_c08_universe_update_global_registration', 'test_all_c08_universe_update_global_input_evidence_is_exact', 'test_universe_update_global_state', 'test_reference_graph_and_actual_c08_universe_update_global']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2774']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUniverseState.source_universe_update_global_state'))
        self.assertTrue(ledger['N2774']['deferred_exprs'])

    def test_all_c08_universe_update_global_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_update_global_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Universe.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2774']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_universe_update_global_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_universe_update_global_state(planets: Array) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_universe_update_global_state("),
            state.index("static func source_universe_turn_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_universe_update_global(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UniverseUpdateGlobalProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIVERSE_UPDATE_GLOBAL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
