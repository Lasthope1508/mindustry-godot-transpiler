import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUniverseState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UniverseUpdateLoadoutSchematicProof.gd'

PROOF_KEYS = ['universe_update_loadout_schematic_ops', 'universe_update_loadout_schematic_key', 'universe_update_loadout_schematic_value', 'universe_update_loadout_schematic_null_file', 'universe_update_loadout_schematic_identity', 'universe_update_loadout_schematic_keys', 'universe_update_loadout_schematic_repeatable', 'universe_update_loadout_schematic_not_empty']

EXPECTED_EXPRS = ['    public void updateLoadout(CoreBlock block, Schematic schem){', '        Core.settings.put("lastloadout-" + block.name, schem.file == null ? "" : schem.file.nameWithoutExtension());', '        lastLoadout = schem;']

INPUT_SYMBOLS = ['source_universe_update_loadout_schematic_state_input.block_name', 'source_universe_update_loadout_schematic_state_input.schem', 'source_universe_update_loadout_schematic_state_result.ops', 'source_universe_update_loadout_schematic_state_result.key', 'source_universe_update_loadout_schematic_state_result.value', 'source_universe_update_loadout_schematic_state_result.last_loadout']


class C08UniverseUpdateLoadoutSchematicTests(unittest.TestCase):
    def test_c08_universe_update_loadout_schematic_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Universe.updateLoadout(CoreBlock, Schematic)', ledger['N2777']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2777']['source_symbols'])
        self.assertIn('SourceUniverseState.source_universe_update_loadout_schematic_state', ledger['N2777']['godot_owner'])
        self.assertIn('/root/C08UniverseUpdateLoadoutSchematicProof', ledger['N2777']['runtime_proof'])
        for name in ['test_c08_universe_update_loadout_schematic_registration', 'test_all_c08_universe_update_loadout_schematic_input_evidence_is_exact', 'test_universe_update_loadout_schematic_state', 'test_reference_graph_and_actual_c08_universe_update_loadout_schematic']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2777']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUniverseState.source_universe_update_loadout_schematic_state'))
        self.assertTrue(ledger['N2777']['deferred_exprs'])

    def test_all_c08_universe_update_loadout_schematic_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUniverseState.source_universe_update_loadout_schematic_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Universe.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2777']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_universe_update_loadout_schematic_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_universe_update_loadout_schematic_state(block_name: String, schem: Dictionary) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_universe_update_loadout_state("),
            state.index("static func source_universe_update_loadout_schematic_state("),
        )
        self.assertLess(
            state.index("static func source_universe_update_loadout_schematic_state("),
            state.index("static func source_universe_get_last_loadout_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_universe_update_loadout_schematic(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UniverseUpdateLoadoutSchematicProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIVERSE_UPDATE_LOADOUT_SCHEMATIC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
