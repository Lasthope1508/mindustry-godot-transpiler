import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FileMapGeneratorGenerateProof.gd'

PROOF_KEYS = ['file_map_null_throws', 'file_map_load_sequence', 'file_map_center_core', 'file_map_no_core_throws', 'file_map_override_places_core', 'file_map_override_removes_other', 'file_map_items_short_circuit', 'file_map_keys']

EXPECTED_EXPRS = ['        if(map == null) throw new RuntimeException("Generator has null map, cannot be used.");', '        world.setGenerating(false);', '        world.setGenerating(true);', '        Block coreTypeToUse = state.rules.defaultTeam.cores().isEmpty() ? sector.planet.defaultCore : state.rules.defaultTeam.core().block;', '            throw new IllegalArgumentException("All maps must have a core.");', '        state.map = map;']

INPUT_SYMBOLS = ['source_file_map_generator_generate_state_input.map_present', 'source_file_map_generator_generate_state_input.map_file', 'source_file_map_generator_generate_state_input.sector_present', 'source_file_map_generator_generate_state_input.core_position_override', 'source_file_map_generator_generate_state_input.tiles', 'source_file_map_generator_generate_state_input.cores_empty', 'source_file_map_generator_generate_state_input.default_core', 'source_file_map_generator_generate_state_input.current_core_block', 'source_file_map_generator_generate_state_input.add_starting_items', 'source_file_map_generator_generate_state_input.planet_allow_launch_loadout', 'source_file_map_generator_generate_state_input.sector_allow_launch_loadout', 'source_file_map_generator_generate_state_result.ops', 'source_file_map_generator_generate_state_result.any_cores', 'source_file_map_generator_generate_state_result.core_type_to_use', 'source_file_map_generator_generate_state_result.threw', 'source_file_map_generator_generate_state_result.state_map_set', 'source_file_map_generator_generate_state_result.planet_evaluated']


class C08FileMapGeneratorGenerateTests(unittest.TestCase):
    def test_c08_file_map_generator_generate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FileMapGenerator.generate(Tiles, WorldParams)', ledger['N2831']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2831']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_file_map_generator_generate_state', ledger['N2831']['godot_owner'])
        self.assertIn('/root/C08FileMapGeneratorGenerateProof', ledger['N2831']['runtime_proof'])
        for name in ['test_c08_file_map_generator_generate_registration', 'test_all_c08_file_map_generator_generate_input_evidence_is_exact', 'test_file_map_generator_generate_state', 'test_reference_graph_and_actual_c08_file_map_generator_generate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2831']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_file_map_generator_generate_state'))
        self.assertTrue(ledger['N2831']['deferred_exprs'])

    def test_all_c08_file_map_generator_generate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_file_map_generator_generate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/FileMapGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2831']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_file_map_generator_generate_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_file_map_generator_generate_state(map_present: bool, map_file: String, sector_present: bool, core_position_override: int, tiles: Array, cores_empty: bool, default_core: String, current_core_block: String, add_starting_items: bool, planet_allow_launch_loadout: bool, sector_allow_launch_loadout: bool) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_world_generator_post_generate_state('),
            state.index('static func source_file_map_generator_generate_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_file_map_generator_generate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FileMapGeneratorGenerateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FILE_MAP_GENERATOR_GENERATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
