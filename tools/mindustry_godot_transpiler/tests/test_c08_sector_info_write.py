import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSectorInfoState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorInfoWriteProof.gd'

PROOF_KEYS = ['write_core_no_waves_forces_attack_zero', 'write_core_allow_waves_keeps_win', 'write_infinite_waves_adds_win_30', 'write_attack_no_win_unchanged', 'write_preset_capture_wave_overrides', 'write_preset_ignored_when_waves_allowed', 'write_entity_items_clamped_zero_skipped', 'write_no_entity_state_echo']

EXPECTED_EXPRS = ['    public void write(){', '        if(state.rules.waveTeam.core() != null){', '            attack = true;', '            if(!state.rules.sector.planet.allowWaves){', '                winWave = 0;', '        if(winWave <= 0 && !attack && state.rules.sector.planet.allowWaves){', '            winWave = 30;', '        if(state.rules.sector != null && state.rules.sector.preset != null && state.rules.sector.preset.captureWave > 0 && !state.rules.sector.planet.allowWaves){', '            winWave = state.rules.sector.preset.captureWave;', '        state.wave = wave;', '        state.rules.waves = waves;', '        state.rules.waveSpacing = waveSpacing;', '        state.rules.winWave = winWave;', '        state.rules.attackMode = attack;', '        CoreBuild entity = state.rules.defaultTeam.core();', '            entity.items.clear();', '            entity.items.add(items);', '            entity.items.each((i, a) -> entity.items.set(i, Mathf.clamp(a, 0, entity.storageCapacity)));', 'public class SectorInfo{']

INPUT_SYMBOLS = ['source_sector_info_write_input.attack', 'source_sector_info_write_input.win_wave', 'source_sector_info_write_input.wave', 'source_sector_info_write_input.waves', 'source_sector_info_write_input.wave_spacing', 'source_sector_info_write_input.wave_team_core_present', 'source_sector_info_write_input.allow_waves', 'source_sector_info_write_input.sector_present', 'source_sector_info_write_input.preset_present', 'source_sector_info_write_input.capture_wave', 'source_sector_info_write_input.entity_present', 'source_sector_info_write_input.items', 'source_sector_info_write_input.storage_capacity', 'source_sector_info_write_result.attack', 'source_sector_info_write_result.win_wave', 'source_sector_info_write_result.state_wave', 'source_sector_info_write_result.rules_waves', 'source_sector_info_write_result.rules_wave_spacing', 'source_sector_info_write_result.rules_win_wave', 'source_sector_info_write_result.rules_attack_mode', 'source_sector_info_write_result.entity_present', 'source_sector_info_write_result.entity_items', 'source_sector_info_write_result.throws']


class C08SectorInfoWriteTests(unittest.TestCase):
    def test_c08_sector_info_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorInfo.write()', ledger['N2726']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2726']['source_symbols'])
        self.assertIn('SourceSectorInfoState.source_sector_info_write_state', ledger['N2726']['godot_owner'])
        self.assertIn('/root/C08SectorInfoWriteProof', ledger['N2726']['runtime_proof'])
        for name in ['test_c08_sector_info_write_registration', 'test_all_c08_sector_info_write_input_evidence_is_exact', 'test_sector_info_write_state', 'test_reference_graph_and_actual_c08_sector_info_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2726']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_write_state'))
        self.assertTrue(ledger['N2726']['deferred_exprs'])

    def test_all_c08_sector_info_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSectorInfoState.source_sector_info_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/SectorInfo.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2726']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_info_write_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_info_get_import_rate_state('), state_text.index('static func source_sector_info_write_state('))
        self.assertLess(state_text.index('static func source_sector_info_write_state('), state_text.index('static func source_sector_info_update_stats_state('))
        self.assertIn('static func source_sector_info_write_state(attack: bool, win_wave: int, wave: int, waves: bool, wave_spacing: float, wave_team_core_present: bool, allow_waves: bool, sector_present: bool, preset_present: bool, capture_wave: int, entity_present: bool, items: Array, storage_capacity: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_info_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorInfoWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_INFO_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
