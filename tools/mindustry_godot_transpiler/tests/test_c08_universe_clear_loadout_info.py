import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUniverseState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UniverseClearLoadoutInfoProof.gd'

PROOF_KEYS = ['clear_loadout_null', 'clear_launch_resources_empty', 'clear_settings_removed_order', 'clear_already_null', 'clear_input_untouched', 'clear_removed_count', 'clear_keys_exact', 'clear_result_size']

EXPECTED_EXPRS = ['    public void clearLoadoutInfo(){', '        lastLoadout = null;', '        lastLaunchResources = new ItemSeq();', '        Core.settings.remove("launch-resources-seq");', '        Core.settings.remove("lastloadout-core-shard");', '        Core.settings.remove("lastloadout-core-nucleus");', '        Core.settings.remove("lastloadout-core-foundation");']

INPUT_SYMBOLS = ['source_universe_clear_loadout_info_input.last_loadout', 'source_universe_clear_loadout_info_input.last_launch_resources', 'source_universe_clear_loadout_info_result.last_loadout', 'source_universe_clear_loadout_info_result.last_launch_resources', 'source_universe_clear_loadout_info_result.settings_removed']


class C08UniverseClearLoadoutInfoTests(unittest.TestCase):
    def test_c08_universe_clear_loadout_info_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Universe.clearLoadoutInfo()', ledger['N2727']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2727']['source_symbols'])
        self.assertIn('SourceUniverseState.source_universe_clear_loadout_info_state', ledger['N2727']['godot_owner'])
        self.assertIn('/root/C08UniverseClearLoadoutInfoProof', ledger['N2727']['runtime_proof'])
        for name in ['test_c08_universe_clear_loadout_info_registration', 'test_all_c08_universe_clear_loadout_info_input_evidence_is_exact', 'test_universe_clear_loadout_info_state', 'test_reference_graph_and_actual_c08_universe_clear_loadout_info']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2727']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_clear_loadout_info_state'))
        self.assertTrue(ledger['N2727']['deferred_exprs'])

    def test_all_c08_universe_clear_loadout_info_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_clear_loadout_info_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Universe.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2727']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_universe_clear_loadout_info_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_universe_turn_state('), state_text.index('static func source_universe_clear_loadout_info_state('))
        self.assertLess(state_text.index('static func source_universe_clear_loadout_info_state('), state_text.index('static func source_universe_get_launch_resources_state('))
        self.assertIn('static func source_universe_clear_loadout_info_state(last_loadout: Variant, last_launch_resources: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_universe_clear_loadout_info(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UniverseClearLoadoutInfoProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIVERSE_CLEAR_LOADOUT_INFO_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
