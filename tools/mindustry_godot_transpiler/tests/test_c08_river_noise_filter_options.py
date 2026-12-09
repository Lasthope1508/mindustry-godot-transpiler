import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08RiverNoiseFilterOptionsProof.gd'

PROOF_KEYS = ["options_size", "options_scale_range", "options_threshold_range", "options_threshold2_range", "options_target_filter", "options_block_filter", "options_floor_filter", "options_floor2_filter"]

EXPECTED_EXPRS = ["public class RiverNoiseFilter extends GenerateFilter{", "    public FilterOption[] options(){", "        return new FilterOption[]{", "            new SliderOption(\"scale\", () -> scl, f -> scl = f, 1f, 500f),", "            new BlockOption(\"floor2\", () -> floor2, b -> floor2 = b, floorsOptional)"]

INPUT_SYMBOLS = ["source_river_noise_filter_options_input.scl", "source_river_noise_filter_options_input.threshold", "source_river_noise_filter_options_input.threshold2", "source_river_noise_filter_options_input.octaves", "source_river_noise_filter_options_input.falloff", "source_river_noise_filter_options_input.target_name", "source_river_noise_filter_options_input.block_name", "source_river_noise_filter_options_input.floor_name", "source_river_noise_filter_options_input.floor2_name", "source_river_noise_filter_options_result.options"]


class C08RiverNoiseFilterOptionsTests(unittest.TestCase):
    def test_c08_river_noise_filter_options_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # RiverNoiseFilter.options() (core/src/mindustry/maps/filters/RiverNoiseFilter.java) is one of the seven
        # bundled methods of N2643 (batch C8-33,
        # C8-29 SLOT-B10, Tier B,
        # the Filter options x7 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2643 ports OreFilter.options(), OreMedianFilter.options(), RandomItemFilter.options(), RiverNoiseFilter.options(), ScatterFilter.options(), SpawnPathFilter.options(), TerrainFilter.options()):
#         public FilterOption[] options(){
#             return new FilterOption[]{
#                 new SliderOption("scale", () -> scl, f -> scl = f, 1f, 500f),
#                 new BlockOption("target", () -> target, b -> target = b, anyOptional),
#                 new BlockOption("floor2", () -> floor2, b -> floor2 = b, floorsOptional)
#             };
        # The N2643 ledger entry is shared by all seven bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640/N2641/N2642).
        self.assertIn(
            'RiverNoiseFilter.options()',
            ledger['N2643']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2643']['source_symbols'])
        self.assertIn(
            'SourceGenerateFilterState.source_river_noise_filter_options_state',
            ledger['N2643']['godot_owner'],
        )
        self.assertIn(
            '/root/C08RiverNoiseFilterOptionsProof',
            ledger['N2643']['runtime_proof'],
        )
        for name in ['test_c08_river_noise_filter_options_registration', 'test_all_c08_river_noise_filter_options_input_evidence_is_exact', 'test_river_noise_filter_options_state', 'test_reference_graph_and_actual_c08_river_noise_filter_options']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2643']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_river_noise_filter_options_state'))
        self.assertTrue(ledger['N2643']['deferred_exprs'])

    def test_all_c08_river_noise_filter_options_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_river_noise_filter_options_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/RiverNoiseFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2643']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_river_noise_filter_options_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # RiverNoiseFilter.options() (core/src/mindustry/maps/filters/RiverNoiseFilter.java)
        #         public FilterOption[] options(){
        for line in [
'static func source_river_noise_filter_options_state(scl: float, threshold: float, threshold2: float, octaves: float, falloff: float, target_name: String, block_name: String, floor_name: String, floor2_name: String) -> Dictionary:',
'\treturn {"options": [',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_random_item_filter_options_state("),
            state.index("static func source_river_noise_filter_options_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_river_noise_filter_options(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08RiverNoiseFilterOptionsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_RIVER_NOISE_FILTER_OPTIONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
