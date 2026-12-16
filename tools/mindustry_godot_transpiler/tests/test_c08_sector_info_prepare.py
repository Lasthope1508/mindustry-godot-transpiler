import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSectorInfoState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorInfoPrepareProof.gd'

PROOF_KEYS = ['prep_items_from_entity', 'prep_spawn_position_once', 'prep_no_entity_air_core', 'prep_best_core_max_size', 'prep_light_coverage_sum', 'prep_production_capped_raw_inserted', 'prep_export_cleared_no_active_pad', 'prep_save_info_and_generator_ops']

EXPECTED_EXPRS = ['    public void prepare(Sector sector){', '        items.clear();', '            if(spawnPosition == 0){', '        bestCoreType = !hasCore ? Blocks.air : state.rules.defaultTeam.cores().max(e -> e.block.size).block;', '        lightCoverage += state.rules.defaultTeam.data().units.sumf(u -> u.type.lightRadius/2f);', '        if(pads.size == 0 || !pads.contains(t -> t.efficiency > 0)){', '        sector.saveInfo();', '            sector.planet.generator.beforeSaveWrite(sector);']

INPUT_SYMBOLS = ['source_sector_info_prepare_state_input.entity_present', 'source_sector_info_prepare_state_input.entity_items', 'source_sector_info_prepare_state_input.entity_pos', 'source_sector_info_prepare_state_input.spawn_position', 'source_sector_info_prepare_state_input.wave_spacing', 'source_sector_info_prepare_state_input.wave', 'source_sector_info_prepare_state_input.win_wave', 'source_sector_info_prepare_state_input.waves', 'source_sector_info_prepare_state_input.attack', 'source_sector_info_prepare_state_input.cores', 'source_sector_info_prepare_state_input.entity_storage_capacity', 'source_sector_info_prepare_state_input.spawn_count', 'source_sector_info_prepare_state_input.preset_name', 'source_sector_info_prepare_state_input.world_width', 'source_sector_info_prepare_state_input.world_height', 'source_sector_info_prepare_state_input.buildings', 'source_sector_info_prepare_state_input.unit_light_radii', 'source_sector_info_prepare_state_input.production', 'source_sector_info_prepare_state_input.raw_production', 'source_sector_info_prepare_state_input.pads', 'source_sector_info_prepare_state_input.export', 'source_sector_info_prepare_state_input.generator_present', 'source_sector_info_prepare_state_result.items', 'source_sector_info_prepare_state_result.spawn_position', 'source_sector_info_prepare_state_result.wave_spacing', 'source_sector_info_prepare_state_result.wave', 'source_sector_info_prepare_state_result.win_wave', 'source_sector_info_prepare_state_result.waves', 'source_sector_info_prepare_state_result.attack', 'source_sector_info_prepare_state_result.has_core', 'source_sector_info_prepare_state_result.best_core_type', 'source_sector_info_prepare_state_result.storage_capacity', 'source_sector_info_prepare_state_result.has_spawns', 'source_sector_info_prepare_state_result.last_preset_name', 'source_sector_info_prepare_state_result.last_width', 'source_sector_info_prepare_state_result.last_height', 'source_sector_info_prepare_state_result.light_coverage', 'source_sector_info_prepare_state_result.production', 'source_sector_info_prepare_state_result.raw_production', 'source_sector_info_prepare_state_result.export', 'source_sector_info_prepare_state_result.ops']


class C08SectorInfoPrepareTests(unittest.TestCase):
    def test_c08_sector_info_prepare_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorInfo.prepare(Sector)', ledger['N2811']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2811']['source_symbols'])
        self.assertIn('SourceSectorInfoState.source_sector_info_prepare_state', ledger['N2811']['godot_owner'])
        self.assertIn('/root/C08SectorInfoPrepareProof', ledger['N2811']['runtime_proof'])
        for name in ['test_c08_sector_info_prepare_registration', 'test_all_c08_sector_info_prepare_input_evidence_is_exact', 'test_sector_info_prepare_state', 'test_reference_graph_and_actual_c08_sector_info_prepare']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2811']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_prepare_state'))
        self.assertTrue(ledger['N2811']['deferred_exprs'])

    def test_all_c08_sector_info_prepare_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_prepare_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/SectorInfo.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2811']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_info_prepare_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_info_write_state('), state_text.index('static func source_sector_info_prepare_state('))
        self.assertLess(state_text.index('static func source_sector_info_prepare_state('), state_text.index('static func source_sector_info_update_state('))
        self.assertIn('static func source_sector_info_prepare_state(entity_present: bool, entity_items: Array, entity_pos: int, spawn_position: int, wave_spacing: float, wave: int, win_wave: int, waves: bool, attack: bool, cores: Array, entity_storage_capacity: int, spawn_count: int, preset_name: Variant, world_width: int, world_height: int, buildings: Array, unit_light_radii: Array, production: Array, raw_production: Array, pads: Array, export: Array, generator_present: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_info_prepare(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorInfoPrepareProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_INFO_PREPARE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
