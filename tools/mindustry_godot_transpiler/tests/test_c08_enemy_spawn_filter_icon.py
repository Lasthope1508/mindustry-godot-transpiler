import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08EnemySpawnFilterIconProof.gd'

PROOF_KEYS = ['enemy_spawn_filter_icon_returns_iconc_char', 'enemy_spawn_filter_icon_returns_one_key_envelope', 'enemy_spawn_filter_icon_returns_string', 'enemy_spawn_filter_icon_code_matches', 'enemy_spawn_filter_icon_deterministic', 'enemy_spawn_filter_icon_stateless_across_calls', 'enemy_spawn_filter_icon_result_has_icon_key', 'enemy_spawn_filter_icon_hex_matches_decimal']

EXPECTED_EXPRS = ['    public char icon(){', '        return Iconc.blockSpawn;', 'public class EnemySpawnFilter extends GenerateFilter{']

INPUT_SYMBOLS = ['source_enemy_spawn_filter_icon_state_result.icon']


class C08EnemySpawnFilterIconTests(unittest.TestCase):
    def test_c08_enemy_spawn_filter_icon_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # EnemySpawnFilter.icon() (maps/filters/EnemySpawnFilter.java)
        # is one of the ten bundled methods of N2667 (batch C8-38, C8-31 SLOT-A1, Tier A):
        #     public char icon(){
        # return Iconc.blockSpawn;
        #     }
        self.assertIn(
            'EnemySpawnFilter.icon()',
            ledger['N2667']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2667']['source_symbols'],
                )
        self.assertIn(
            'SourceGenerateFilterState.source_enemy_spawn_filter_icon_state',
            ledger['N2667']['godot_owner'],
        )
        self.assertIn(
            '/root/C08EnemySpawnFilterIconProof',
            ledger['N2667']['runtime_proof'],
        )
        for name in ['test_c08_enemy_spawn_filter_icon_registration', 'test_all_c08_enemy_spawn_filter_icon_input_evidence_is_exact', 'test_enemy_spawn_filter_icon_state', 'test_reference_graph_and_actual_c08_enemy_spawn_filter_icon']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2667']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_enemy_spawn_filter_icon_state'))
        self.assertTrue(ledger['N2667']['deferred_exprs'])

    def test_all_c08_enemy_spawn_filter_icon_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_enemy_spawn_filter_icon_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/EnemySpawnFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2667']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_enemy_spawn_filter_icon_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        # EnemySpawnFilter.icon() (maps/filters/EnemySpawnFilter.java):
        # a trivial-default constant -- the GD function
        # takes no params (the N2486 zero-param precedent)
        # and returns the one-char String for the Iconc
        # constant (or the empty String for the base
        # GenerateFilter sentinel). Function order in
        # the GD file follows the N2667 draft order: the
        # icon() family appends at the end of the file.
        self.assertLess(state_text.index('static func source_distort_filter_icon_state'), state_text.index('static func source_enemy_spawn_filter_icon_state'))
        self.assertIn('static func source_enemy_spawn_filter_icon_state() -> Dictionary:', state_text)
        self.assertIn('return {"icon": char(63743)}', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_enemy_spawn_filter_icon(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08EnemySpawnFilterIconProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ENEMY_SPAWN_FILTER_ICON_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
