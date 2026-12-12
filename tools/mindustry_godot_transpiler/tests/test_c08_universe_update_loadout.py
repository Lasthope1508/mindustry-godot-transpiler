import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUniverseState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UniverseUpdateLoadoutProof.gd'

PROOF_KEYS = ['delegate_block_named', 'single_tile', 'tile_at_origin', 'tile_config_null_rotation_0', 'tags_empty', 'width_height_equal_size', 'size_1_core', 'size_4_core']

EXPECTED_EXPRS = ['    public void updateLoadout(CoreBlock block){', '        updateLoadout(block, new Schematic(Seq.with(new Stile(block, 0, 0, null, (byte)0)), new StringMap(), block.size, block.size));']

INPUT_SYMBOLS = ['source_universe_update_loadout_input.block_name', 'source_universe_update_loadout_input.block_size', 'source_universe_update_loadout_result.block', 'source_universe_update_loadout_result.schematic']


class C08UniverseUpdateLoadoutTests(unittest.TestCase):
    def test_c08_universe_update_loadout_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Universe.updateLoadout(CoreBlock)', ledger['N2720']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2720']['source_symbols'])
        self.assertIn('SourceUniverseState.source_universe_update_loadout_state', ledger['N2720']['godot_owner'])
        self.assertIn('/root/C08UniverseUpdateLoadoutProof', ledger['N2720']['runtime_proof'])
        for name in ['test_c08_universe_update_loadout_registration', 'test_all_c08_universe_update_loadout_input_evidence_is_exact', 'test_universe_update_loadout_state', 'test_reference_graph_and_actual_c08_universe_update_loadout']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2720']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_update_loadout_state'))
        self.assertTrue(ledger['N2720']['deferred_exprs'])

    def test_all_c08_universe_update_loadout_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_update_loadout_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2720']['exact_exprs'], expr)

    def test_universe_update_loadout_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_universe_turn_state('), state_text.index('static func source_universe_update_loadout_state('))
        self.assertLess(state_text.index('static func source_universe_update_loadout_state('), state_text.index('static func source_universe_get_last_loadout_state('))
        self.assertIn('static func source_universe_update_loadout_state(block_name: String, block_size: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_universe_update_loadout(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UniverseUpdateLoadoutProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIVERSE_UPDATE_LOADOUT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
