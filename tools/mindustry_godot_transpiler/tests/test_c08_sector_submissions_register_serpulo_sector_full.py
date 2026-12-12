import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorSubmissionsRegisterSerpuloSectorFullProof.gd'

PROOF_KEYS = ['existing_thread_link_preserved', 'author_and_link_overwritten', 'bundle_credit_kept', 'empty_credit_kept', 'positive_difficulty_set', 'nonpositive_difficulty_default', 'positive_capture_wave_set', 'nonpositive_capture_sets_generate']

EXPECTED_EXPRS = ['    static SectorPreset registerSerpuloSector(int id, String author, String mapFileLink, int captureWave, float difficulty){', '        Planet planet = Planets.serpulo;', '        Sector sector = planet.sectors.get(id);', '        MapSubmission sub = threadMap.get(sector, MapSubmission::new);', '        sub.author = author;', '        sub.mapFileLink = mapFileLink;', '        var preset = new SectorPreset("sector-" + planet.name + "-" + id, "hidden/" + id, planet, id);', '        if(preset.credit == null) preset.credit = author;', '        preset.requireUnlock = false;', '        if(difficulty > 0f) preset.difficulty = difficulty;', '        if(captureWave > 0){', '            preset.captureWave = captureWave;', '        }else{', '            sector.generateEnemyBase = true;', '        }', '        return preset;', '    }']

INPUT_SYMBOLS = ['source_sector_submissions_register_serpulo_sector_full_input.sector_id', 'source_sector_submissions_register_serpulo_sector_full_input.author', 'source_sector_submissions_register_serpulo_sector_full_input.map_file_link', 'source_sector_submissions_register_serpulo_sector_full_input.capture_wave', 'source_sector_submissions_register_serpulo_sector_full_input.difficulty', 'source_sector_submissions_register_serpulo_sector_full_input.planet_name', 'source_sector_submissions_register_serpulo_sector_full_input.preset_credit', 'source_sector_submissions_register_serpulo_sector_full_input.sector_generate_enemy_base', 'source_sector_submissions_register_serpulo_sector_full_input.thread_map', 'source_sector_submissions_register_serpulo_sector_full_result.thread_map', 'source_sector_submissions_register_serpulo_sector_full_result.preset', 'source_sector_submissions_register_serpulo_sector_full_result.generate_enemy_base']


class C08SectorSubmissionsRegisterSerpuloSectorFullTests(unittest.TestCase):
    def test_c08_sector_submissions_register_serpulo_sector_full_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorSubmissions.registerSerpuloSector(int, String, String, int, float)', ledger['N2722']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2722']['source_symbols'])
        self.assertIn('SourceMapsState.source_sector_submissions_register_serpulo_sector_full_state', ledger['N2722']['godot_owner'])
        self.assertIn('/root/C08SectorSubmissionsRegisterSerpuloSectorFullProof', ledger['N2722']['runtime_proof'])
        for name in ['test_c08_sector_submissions_register_serpulo_sector_full_registration', 'test_all_c08_sector_submissions_register_serpulo_sector_full_input_evidence_is_exact', 'test_sector_submissions_register_serpulo_sector_full_state', 'test_reference_graph_and_actual_c08_sector_submissions_register_serpulo_sector_full']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2722']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_sector_submissions_register_serpulo_sector_full_state'))
        self.assertTrue(ledger['N2722']['deferred_exprs'])

    def test_all_c08_sector_submissions_register_serpulo_sector_full_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_sector_submissions_register_serpulo_sector_full_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2722']['exact_exprs'], expr)

    def test_sector_submissions_register_serpulo_sector_full_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_submissions_register_serpulo_sector_state('), state_text.index('static func source_sector_submissions_register_serpulo_sector_full_state('))
        self.assertLess(state_text.index('static func source_sector_submissions_register_serpulo_sector_full_state('), state_text.index('static func source_sector_submissions_register_thread_state('))
        self.assertIn('static func source_sector_submissions_register_serpulo_sector_full_state(sector_id: int, author: String, map_file_link: String, capture_wave: int, difficulty: float, planet_name: String, preset_credit: Variant, sector_generate_enemy_base: bool, thread_map: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_submissions_register_serpulo_sector_full(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorSubmissionsRegisterSerpuloSectorFullProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_SUBMISSIONS_REGISTER_SERPULO_SECTOR_FULL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
