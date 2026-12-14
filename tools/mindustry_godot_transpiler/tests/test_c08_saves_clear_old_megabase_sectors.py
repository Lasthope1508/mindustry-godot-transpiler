import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSavesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SavesClearOldMegabaseSectorsProof.gd'

PROOF_KEYS = ['saves_clear_old_removes_match', 'saves_clear_old_window_strict', 'saves_clear_old_id_set', 'saves_clear_old_planet_and_null_guard', 'saves_clear_old_ops_order', 'saves_clear_old_remaining_order', 'saves_clear_old_input_not_mutated', 'saves_clear_old_empty']

EXPECTED_EXPRS = ['    private void clearOldMegabaseSectors(){', '        IntSet serpuloRemoval = IntSet.with(27, 245, 244, 243, 242, 247, 246, 237, 150, 157, 138, 251, 103);', '        saves.removeAll(s -> {', '            if(s.getSector() != null && s.getSector().planet == Planets.serpulo && serpuloRemoval.contains(s.getSector().id) && s.meta.build < 157 && s.meta.build > 146){', '                s.getSector().clearInfo();', '                s.file.delete();']

INPUT_SYMBOLS = ['source_saves_clear_old_megabase_sectors_state_input.slots', 'source_saves_clear_old_megabase_sectors_state_result.saves', 'source_saves_clear_old_megabase_sectors_state_result.removed', 'source_saves_clear_old_megabase_sectors_state_result.ops']


class C08SavesClearOldMegabaseSectorsTests(unittest.TestCase):
    def test_c08_saves_clear_old_megabase_sectors_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Saves.clearOldMegabaseSectors()', ledger['N2766']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2766']['source_symbols'])
        self.assertIn('SourceSavesState.source_saves_clear_old_megabase_sectors_state', ledger['N2766']['godot_owner'])
        self.assertIn('/root/C08SavesClearOldMegabaseSectorsProof', ledger['N2766']['runtime_proof'])
        for name in ['test_c08_saves_clear_old_megabase_sectors_registration', 'test_all_c08_saves_clear_old_megabase_sectors_input_evidence_is_exact', 'test_saves_clear_old_megabase_sectors_state', 'test_reference_graph_and_actual_c08_saves_clear_old_megabase_sectors']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2766']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSavesState.source_saves_clear_old_megabase_sectors_state'))
        self.assertTrue(ledger['N2766']['deferred_exprs'])

    def test_all_c08_saves_clear_old_megabase_sectors_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSavesState.source_saves_clear_old_megabase_sectors_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Saves.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2766']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_saves_clear_old_megabase_sectors_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_saves_clear_old_megabase_sectors_state(', state)
        self.assertLess(
            state.index("static func source_saves_clear_old_megabase_sectors_state("),
            state.index("static func source_saves_get_last_sector_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_saves_clear_old_megabase_sectors(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SavesClearOldMegabaseSectorsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVES_CLEAR_OLD_MEGABASE_SECTORS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
