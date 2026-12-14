import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesSaveSectorProof.gd'

PROOF_KEYS = ['saves_save_sector_creates_slot', 'saves_save_sector_name_from_file', 'saves_save_sector_appends', 'saves_save_sector_ops_created', 'saves_save_sector_settings_ops', 'saves_save_sector_existing_kept', 'saves_save_sector_existing_ops', 'saves_save_sector_last_is_slot']

EXPECTED_EXPRS = ['    public void saveSector(Sector sector){', '        if(sector.save == null){', '            sector.save = new SaveSlot(getSectorFile(sector));', '            sector.save.setName(sector.save.file.nameWithoutExtension());', '            saves.add(sector.save);', '        sector.save.setAutosave(true);', '        sector.save.save();', '        lastSectorSave = sector.save;', '        Core.settings.put("last-sector-save", sector.save.getName());']

INPUT_SYMBOLS = ['source_saves_save_sector_state_input.sector_save', 'source_saves_save_sector_state_input.save_dir', 'source_saves_save_sector_state_input.planet_name', 'source_saves_save_sector_state_input.sector_id', 'source_saves_save_sector_state_input.extension', 'source_saves_save_sector_state_input.saves', 'source_saves_save_sector_state_result.sector_save', 'source_saves_save_sector_state_result.saves', 'source_saves_save_sector_state_result.last_sector_save', 'source_saves_save_sector_state_result.settings_ops', 'source_saves_save_sector_state_result.ops']


class C08SavesSaveSectorTests(unittest.TestCase):
    def test_c08_saves_save_sector_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.saveSector(Sector)', ledger['N2766']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2766']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_save_sector_state', ledger['N2766']['godot_owner'])
        self.assertIn('/root/C08SavesSaveSectorProof', ledger['N2766']['runtime_proof'])
        for name in ['test_c08_saves_save_sector_registration', 'test_all_c08_saves_save_sector_input_evidence_is_exact', 'test_saves_save_sector_state', 'test_reference_graph_and_actual_c08_saves_save_sector']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2766']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSavesState.source_saves_save_sector_state'))
        self.assertTrue(ledger['N2766']['deferred_exprs'])

    def test_all_c08_saves_save_sector_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_save_sector_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2766']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_save_sector_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_saves_save_sector_state(', state)
        self.assertLess(
            state.index("static func source_saves_get_sector_file_state("),
            state.index("static func source_saves_save_sector_state("),
        )
        self.assertLess(
            state.index("static func source_saves_save_sector_state("),
            state.index("static func source_saves_add_save_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_save_sector(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesSaveSectorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_SAVE_SECTOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
