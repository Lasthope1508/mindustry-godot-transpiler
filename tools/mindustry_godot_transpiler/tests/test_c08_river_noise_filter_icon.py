import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RiverNoiseFilterIconProof.gd'

PROOF_KEYS = [
    "river_noise_filter_icon_returns_iconc_char",
    "river_noise_filter_icon_returns_one_key_envelope",
    "river_noise_filter_icon_returns_string",
    "river_noise_filter_icon_code_matches",
    "river_noise_filter_icon_deterministic",
    "river_noise_filter_icon_stateless_across_calls",
    "river_noise_filter_icon_result_has_icon_key",
    "river_noise_filter_icon_hex_matches_decimal"
]

EXPECTED_EXPRS = [
    "    public char icon(){",
    "        return Iconc.blockShallowWater;",
    "public class RiverNoiseFilter extends GenerateFilter{"
]

INPUT_SYMBOLS = [
    "source_river_noise_filter_icon_result.icon"
]


class C08RiverNoiseFilterIconTests(unittest.TestCase):
    def test_c08_river_noise_filter_icon_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # RiverNoiseFilter.icon() (core/src/mindustry/maps/filters/RiverNoiseFilter.java)
        # is one of the thirteen bundled methods of N2668 (batch C8-38, C8-31 SLOT-A2, Tier A):
        #         public char icon(){
        # return Iconc.blockShallowWater;
        self.assertIn(
            'RiverNoiseFilter.icon()',
            ledger['N2668']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2668']['source_symbols'],
                )
        self.assertIn(
            'SourceGenerateFilterState.source_river_noise_filter_icon_state',
            ledger['N2668']['godot_owner'],
        )
        self.assertIn(
            '/root/C08RiverNoiseFilterIconProof',
            ledger['N2668']['runtime_proof'],
        )
        for name in [
        "test_c08_river_noise_filter_icon_registration",
        "test_all_c08_river_noise_filter_icon_input_evidence_is_exact",
        "test_river_noise_filter_icon_state",
        "test_reference_graph_and_actual_c08_river_noise_filter_icon"
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2668']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_river_noise_filter_icon_state'))
        self.assertTrue(ledger['N2668']['deferred_exprs'])

    def test_all_c08_river_noise_filter_icon_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_river_noise_filter_icon_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/RiverNoiseFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2668']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_river_noise_filter_icon_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_ore_median_filter_icon_state'), state_text.index('static func source_river_noise_filter_icon_state'))
        self.assertLess(state_text.index('static func source_river_noise_filter_icon_state'), state_text.index('static func source_scatter_filter_icon_state'))
        self.assertIn('static func source_river_noise_filter_icon_state() -> Dictionary:', state_text)
        self.assertIn('return {"icon": char(63741)}', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_river_noise_filter_icon(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RiverNoiseFilterIconProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RIVER_NOISE_FILTER_ICON_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
