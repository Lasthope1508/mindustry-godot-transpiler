import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MAP_STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapGetHightScoreProof.gd'

PROOF_KEYS = [
    'hight_score_returns_stored_value',
    'hight_score_zero_default',
    'hight_score_is_int',
    'hight_score_large_value',
    'hight_score_returns_one_key_envelope',
    'hight_score_result_has_hight_score_key',
    'hight_score_deterministic',
    'hight_score_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public int getHightScore(){',
    '        return Core.settings.getInt("hiscore" + file.nameWithoutExtension() + tags.get("steamid", ""), 0);',
    'public class Map implements Comparable<Map>, Publishable{',
]


class C08MapGetHightScoreTests(unittest.TestCase):
    def test_c08_map_get_hight_score_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Map.getHightScore() (Map.java:66-67) is one of
        # the eleven bundled methods of N2613
        # (batch C8-27 SLOT-A3, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Map.getHightScore()',
            ledger['N2613']['java_method'],
        )
        for symbol_name in [
            'source_map_get_hight_score_state_input.settings_key',
            'source_map_get_hight_score_state_input.value',
            'source_map_get_hight_score_state_result.hight_score',
]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2613']['source_symbols'],
                )
        self.assertIn(
            'SourceMapState.source_map_get_hight_score_state',
            ledger['N2613']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapGetHightScoreProof',
            ledger['N2613']['runtime_proof'],
        )
        for name in [
            'test_c08_map_get_hight_score_registration',
            'test_all_c08_map_get_hight_score_input_evidence_is_exact',
            'test_map_get_hight_score_state',
            'test_reference_graph_and_actual_c08_map_get_hight_score',
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2613']['tests'])
        for symbol_name in [
            'source_map_get_hight_score_state_input.settings_key',
            'source_map_get_hight_score_state_input.value',
            'source_map_get_hight_score_state_result.hight_score',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_get_hight_score_state'))
        self.assertTrue(ledger['N2613']['deferred_exprs'])

    def test_all_c08_map_get_hight_score_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_map_get_hight_score_state_input.settings_key',
            'source_map_get_hight_score_state_input.value',
            'source_map_get_hight_score_state_result.hight_score',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_get_hight_score_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2613']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_get_hight_score_state(self):
        gd_state = MAP_STATE.read_text(encoding='utf-8')
        # Map.getHightScore() (Map.java:66-67):
        # the GD function follows the frame of the
        # C8-27 SLOT-A3 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_map_get_hight_score_state(settings_key: String, value: int) -> Dictionary:', gd_state)
        self.assertIn('return {"hight_score": value}', gd_state)
        self.assertLess(gd_state.index('static func source_map_get_hight_score_state('), gd_state.index('static func source_map_name_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_get_hight_score(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapGetHightScoreProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_GET_HIGHT_SCORE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
