import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorSubmissionsGetSectorThreadProof.gd'

PROOF_KEYS = ['not_generate_returns_null', 'generate_absent_returns_null', 'empty_map_link_returns_thread', 'map_link_wins', 'both_empty_returns_empty', 'other_sector_not_matched', 'empty_map_empty_thread_not_null', 'thread_link_preserved_exact']

EXPECTED_EXPRS = ['    public static @Nullable String getSectorThread(Sector sector){', '        if(sector.generateEnemyBase){', '            var sub = threadMap.get(sector);', '            if(sub == null){', '                return null;', '            }', '            return sub.mapFileLink.isEmpty() ? sub.threadLink : sub.mapFileLink;', '        }', '        return null;', '    }']

INPUT_SYMBOLS = ['source_sector_submissions_get_sector_thread_input.sector_id', 'source_sector_submissions_get_sector_thread_input.generate_enemy_base', 'source_sector_submissions_get_sector_thread_input.thread_map', 'source_sector_submissions_get_sector_thread_result.thread']


class C08SectorSubmissionsGetSectorThreadTests(unittest.TestCase):
    def test_c08_sector_submissions_get_sector_thread_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SectorSubmissions.getSectorThread(Sector)', ledger['N2722']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2722']['source_symbols'])
        self.assertIn('SourceMapsState.source_sector_submissions_get_sector_thread_state', ledger['N2722']['godot_owner'])
        self.assertIn('/root/C08SectorSubmissionsGetSectorThreadProof', ledger['N2722']['runtime_proof'])
        for name in ['test_c08_sector_submissions_get_sector_thread_registration', 'test_all_c08_sector_submissions_get_sector_thread_input_evidence_is_exact', 'test_sector_submissions_get_sector_thread_state', 'test_reference_graph_and_actual_c08_sector_submissions_get_sector_thread']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2722']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_sector_submissions_get_sector_thread_state'))
        self.assertTrue(ledger['N2722']['deferred_exprs'])

    def test_all_c08_sector_submissions_get_sector_thread_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_sector_submissions_get_sector_thread_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2722']['exact_exprs'], expr)

    def test_sector_submissions_get_sector_thread_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_damage_cost_state('), state_text.index('static func source_sector_submissions_get_sector_thread_state('))
        self.assertLess(state_text.index('static func source_sector_submissions_get_sector_thread_state('), state_text.index('static func source_sector_submissions_register_serpulo_sector_state('))
        self.assertIn('static func source_sector_submissions_get_sector_thread_state(sector_id: int, generate_enemy_base: bool, thread_map: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_submissions_get_sector_thread(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorSubmissionsGetSectorThreadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_SUBMISSIONS_GET_SECTOR_THREAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
