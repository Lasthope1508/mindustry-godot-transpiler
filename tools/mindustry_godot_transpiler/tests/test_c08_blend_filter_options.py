import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BlendFilterOptionsProof.gd'

PROOF_KEYS = ['options_size', 'options_radius_name', 'options_radius_range', 'options_radius_value', 'options_radius_step', 'options_block_filter', 'options_block_value', 'options_ignore_name']

EXPECTED_EXPRS = ['public class BlendFilter extends GenerateFilter{', '    public FilterOption[] options(){', '        return new FilterOption[]{', '            new SliderOption("radius", () -> radius, f -> radius = f, 1f, 10f),', '            new BlockOption("block", () -> block, b -> block = b, anyOptional),']

INPUT_SYMBOLS = ['source_blend_filter_options_input.radius', 'source_blend_filter_options_input.block_name', 'source_blend_filter_options_input.floor_name', 'source_blend_filter_options_input.ignore_name', 'source_blend_filter_options_result.options']


class C08BlendFilterOptionsTests(unittest.TestCase):
    def test_c08_blend_filter_options_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # BlendFilter.options() (core/src/mindustry/maps/filters/BlendFilter.java) is one of the seven
        # bundled methods of N2642 (batch C8-33,
        # C8-29 SLOT-B9, Tier B,
        # the Filter options x7 bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2642 ports BlendFilter.options(), ClearFilter.options(), DistortFilter.options(), EnemySpawnFilter.options(), MedianFilter.options(), MirrorFilter.options(), NoiseFilter.options()):
        #         public FilterOption[] options(){
        # The N2642 ledger entry is shared by all seven bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640/N2641).
        self.assertIn(
            'BlendFilter.options()',
            ledger['N2642']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2642']['source_symbols'])
        self.assertIn(
            'SourceGenerateFilterState.source_blend_filter_options_state',
            ledger['N2642']['godot_owner'],
        )
        self.assertIn(
            '/root/C08BlendFilterOptionsProof',
            ledger['N2642']['runtime_proof'],
        )
        for name in ['test_c08_blend_filter_options_registration', 'test_all_c08_blend_filter_options_input_evidence_is_exact', 'test_blend_filter_options_state', 'test_reference_graph_and_actual_c08_blend_filter_options']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2642']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_blend_filter_options_state'))
        self.assertTrue(ledger['N2642']['deferred_exprs'])

    def test_all_c08_blend_filter_options_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_blend_filter_options_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/BlendFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2642']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_blend_filter_options_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # BlendFilter.options() (core/src/mindustry/maps/filters/BlendFilter.java)
        #         public FilterOption[] options(){
        for line in [
'static func source_blend_filter_options_state(radius: float, block_name: String, floor_name: String, ignore_name: String) -> Dictionary:',
'\treturn {"options": [',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_mirror_filter_left_state("),
            state.index("static func source_blend_filter_options_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_blend_filter_options(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BlendFilterOptionsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BLEND_FILTER_OPTIONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
