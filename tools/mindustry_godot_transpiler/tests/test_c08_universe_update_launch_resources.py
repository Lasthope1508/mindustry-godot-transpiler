import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUniverseState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UniverseUpdateLaunchResourcesProof.gd'

PROOF_KEYS = ['universe_update_launch_resources_identity', 'universe_update_launch_resources_key', 'universe_update_launch_resources_ops', 'universe_update_launch_resources_empty', 'universe_update_launch_resources_null_stacks', 'universe_update_launch_resources_single_op', 'universe_update_launch_resources_op_name', 'universe_update_launch_resources_op_stacks']

EXPECTED_EXPRS = ['    public void updateLaunchResources(ItemSeq stacks){', '        this.lastLaunchResources = stacks;', '        Core.settings.putJson("launch-resources-seq", lastLaunchResources);']

INPUT_SYMBOLS = ['source_universe_update_launch_resources_state_input.stacks', 'source_universe_update_launch_resources_state_result.last_launch_resources', 'source_universe_update_launch_resources_state_result.settings_key', 'source_universe_update_launch_resources_state_result.ops']


class C08UniverseUpdateLaunchResourcesTests(unittest.TestCase):
    def test_c08_universe_update_launch_resources_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Universe.updateLaunchResources(ItemSeq)', ledger['N2774']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2774']['source_symbols'])
        self.assertIn('SourceUniverseState.source_universe_update_launch_resources_state', ledger['N2774']['godot_owner'])
        self.assertIn('/root/C08UniverseUpdateLaunchResourcesProof', ledger['N2774']['runtime_proof'])
        for name in ['test_c08_universe_update_launch_resources_registration', 'test_all_c08_universe_update_launch_resources_input_evidence_is_exact', 'test_universe_update_launch_resources_state', 'test_reference_graph_and_actual_c08_universe_update_launch_resources']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2774']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUniverseState.source_universe_update_launch_resources_state'))
        self.assertTrue(ledger['N2774']['deferred_exprs'])

    def test_all_c08_universe_update_launch_resources_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_update_launch_resources_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Universe.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2774']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_universe_update_launch_resources_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_universe_update_launch_resources_state(stacks: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_universe_update_launch_resources_state("),
            state.index("static func source_universe_update_loadout_state("),
        )
        self.assertLess(
            state.index("static func source_universe_get_launch_resources_state("),
            state.index("static func source_universe_update_launch_resources_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_universe_update_launch_resources(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UniverseUpdateLaunchResourcesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIVERSE_UPDATE_LAUNCH_RESOURCES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
