import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldLoadSectorParamsProof.gd'

PROOF_KEYS = ['lsp_preset_ops', 'lsp_planet_ops_postgenerate', 'lsp_no_generator_throws_exact', 'lsp_info_waves_gate', 'lsp_spawn_position_core', 'lsp_no_core_no_spawn', 'lsp_generator_throw_skips_rest', 'lsp_rules_reset_second_call']

EXPECTED_EXPRS = ['    public void loadSector(Sector sector, WorldParams params){', '        setSectorRules(sector, params.saveInfo);', '        int size = sector.getSize();', '        loadGenerator(size, size, tiles -> {', '            if(sector.preset != null){', '                sector.preset.generator.generate(tiles, params);', '                sector.preset.rules.get(state.rules); //apply extra rules', '            }else if(sector.planet.generator != null){', '                sector.planet.generator.generate(tiles, sector, params);', '                throw new RuntimeException("Sector " + sector.id + " on planet " + sector.planet.name + " has no generator or preset defined. Provide a planet generator or preset map.");', '            state.rules.sector = sector;', '        if(params.saveInfo && state.rules.waves){', '            sector.info.waves = state.rules.waves;', '            sector.planet.generator.postGenerate(tiles);', '            sector.info.spawnPosition = state.rules.defaultTeam.core().pos();']

INPUT_SYMBOLS = ['source_world_load_sector_params_state_input.sector', 'source_world_load_sector_params_state_input.sector_id', 'source_world_load_sector_params_state_input.planet_name', 'source_world_load_sector_params_state_input.save_info', 'source_world_load_sector_params_state_input.size', 'source_world_load_sector_params_state_input.preset_present', 'source_world_load_sector_params_state_input.planet_generator_present', 'source_world_load_sector_params_state_input.rules_waves', 'source_world_load_sector_params_state_input.core_present', 'source_world_load_sector_params_state_input.core_pos', 'source_world_load_sector_params_state_input.generator_throws', 'source_world_load_sector_params_state_input.error', 'source_world_load_sector_params_state_result.ops', 'source_world_load_sector_params_state_result.throws', 'source_world_load_sector_params_state_result.error', 'source_world_load_sector_params_state_result.info_waves', 'source_world_load_sector_params_state_result.spawn_position', 'source_world_load_sector_params_state_result.rules_sector_set']


class WorldLoadSectorParamsTests(unittest.TestCase):
    def test_c08_world_load_sector_params_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.loadSector(Sector,WorldParams)', ledger['N2812']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2812']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_load_sector_params_state', ledger['N2812']['godot_owner'])
        self.assertIn('/root/C08WorldLoadSectorParamsProof', ledger['N2812']['runtime_proof'])
        for name in ['test_c08_world_load_sector_params_registration', 'test_all_c08_world_load_sector_params_input_evidence_is_exact', 'test_world_load_sector_params_state', 'test_reference_graph_and_actual_c08_world_load_sector_params']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2812']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_load_sector_params_state'))
        self.assertTrue(ledger['N2812']['deferred_exprs'])

    def test_all_c08_world_load_sector_params_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_load_sector_params_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2812']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_load_sector_params_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_world_load_sector_state('), state_text.index('static func source_world_load_sector_params_state('))
        self.assertLess(state_text.index('static func source_world_load_sector_params_state('), state_text.index('static func source_world_filter_context_state('))
        self.assertIn('static func source_world_load_sector_params_state(sector: Variant, sector_id: int, planet_name: String, save_info: bool, size: int, preset_present: bool, planet_generator_present: bool, rules_waves: bool, core_present: bool, core_pos: Variant, generator_throws: bool, error: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_load_sector_params(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldLoadSectorParamsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_LOAD_SECTOR_PARAMS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
