import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FILTER_STATE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
IS_POST_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08EnemySpawnFilterIsPostProof.gd'

PROOF_KEYS = [
    'enemy_spawn_filter_is_post_returns_true',
    'enemy_spawn_filter_is_post_returns_one_key_envelope',
    'enemy_spawn_filter_is_post_returns_bool',
    'enemy_spawn_filter_is_post_deterministic',
    'enemy_spawn_filter_is_post_stateless_across_calls',
    'enemy_spawn_filter_is_post_result_has_is_post_key',
    'enemy_spawn_filter_is_post_is_bool_not_int',
    'enemy_spawn_filter_is_post_not_null',
]

EXPECTED_EXPRS = [
    '    public boolean isPost(){',
    '        return true;',
    'public class EnemySpawnFilter extends GenerateFilter{',
]


class C08EnemySpawnFilterIsPostTests(unittest.TestCase):
    def test_c08_enemy_spawn_filter_is_post_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # EnemySpawnFilter.isPost() (EnemySpawnFilter.java:44-46) is the
        # third of the six bundled methods of
        # N2592 (C8-23 SLOT-B, the GenerateFilter
        # isPost family):
        #     public boolean isPost(){
        #         return true;
        #     }
        # A trivial-default constant: the base
        # returns false, the five overrides return
        # true. It takes no params, so no input
        # schema is upserted (the N2486/N2422
        # zero-param contract precedent). One new
        # result symbol: is_post. The N2592
        # ledger entry is shared by all six bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591).
        self.assertIn(
            'EnemySpawnFilter.isPost()',
            ledger['N2592']['java_method'],
        )
        self.assertIn(
            'source_enemy_spawn_filter_is_post_state_result.is_post',
            ledger['N2592']['source_symbols'],
        )
        self.assertIn(
            'SourceGenerateFilterState.source_enemy_spawn_filter_is_post_state',
            ledger['N2592']['godot_owner'],
        )
        self.assertIn(
            '/root/C08EnemySpawnFilterIsPostProof',
            ledger['N2592']['runtime_proof'],
        )
        for name in [
            'test_c08_enemy_spawn_filter_is_post_registration',
            'test_all_c08_enemy_spawn_filter_is_post_input_evidence_is_exact',
            'test_enemy_spawn_filter_is_post_state',
            'test_reference_graph_and_actual_c08_enemy_spawn_filter_is_post',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2592']['tests'])
        for symbol_name in [
            'source_enemy_spawn_filter_is_post_state_result.is_post',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_enemy_spawn_filter_is_post_state'))
        self.assertTrue(ledger['N2592']['deferred_exprs'])

    def test_all_c08_enemy_spawn_filter_is_post_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_enemy_spawn_filter_is_post_state_result.is_post',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_enemy_spawn_filter_is_post_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/EnemySpawnFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2592']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_enemy_spawn_filter_is_post_state(self):
        filter_state = FILTER_STATE.read_text(encoding='utf-8')
        # EnemySpawnFilter.isPost() (EnemySpawnFilter.java:44-46) returns
        # the CONSTANT true (a trivial-default).
        # It takes no params (the N2486/N2422
        # zero-param precedent). This slice ports
        # ONLY isPost(): it does NOT touch
        # isBuffered() (the C8-23 SLOT-A family, N2591) or
        # icon() (C11 presentation).
        self.assertIn('static func source_enemy_spawn_filter_is_post_state() -> Dictionary:', filter_state)
        self.assertIn('return {"is_post": true}', filter_state)
        # Placement: the isPost family comes AFTER
        # the whole isBuffered family, base first,
        # then subclasses alphabetically --
        # GenerateFilter -> CoreSpawnFilter ->
        # EnemySpawnFilter -> LogicFilter ->
        # RandomItemFilter -> SpawnPathFilter.
        self.assertLess(
            filter_state.index('static func source_ore_median_filter_is_buffered_state('),
            filter_state.index('static func source_generate_filter_is_post_state('),
        )
        self.assertLess(
            filter_state.index('static func source_generate_filter_is_post_state('),
            filter_state.index('static func source_core_spawn_filter_is_post_state('),
        )
        self.assertLess(
            filter_state.index('static func source_core_spawn_filter_is_post_state('),
            filter_state.index('static func source_enemy_spawn_filter_is_post_state('),
        )
        self.assertLess(
            filter_state.index('static func source_enemy_spawn_filter_is_post_state('),
            filter_state.index('static func source_logic_filter_is_post_state('),
        )
        self.assertLess(
            filter_state.index('static func source_logic_filter_is_post_state('),
            filter_state.index('static func source_random_item_filter_is_post_state('),
        )
        self.assertLess(
            filter_state.index('static func source_random_item_filter_is_post_state('),
            filter_state.index('static func source_spawn_path_filter_is_post_state('),
        )
        # The proof calls the pure function with no
        # inputs (no live tick, no game state) and
        # pins the constant true as a real bool.
        proof = IS_POST_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_enemy_spawn_filter_is_post(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08EnemySpawnFilterIsPostProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ENEMY_SPAWN_FILTER_IS_POST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
