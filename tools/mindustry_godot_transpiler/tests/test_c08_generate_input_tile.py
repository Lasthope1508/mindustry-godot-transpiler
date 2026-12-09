import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GenerateInputTileProof.gd'

PROOF_KEYS = ['tile_value', 'tile_is_int', 'tile_idempotent', 'tile_returns_int', 'tile_result_has_key', 'tile_result_size_one', 'tile_clamps_negative', 'tile_clamps_overflow']

EXPECTED_EXPRS = ['        Tile tile(float x, float y){', '            return buffer.get(Mathf.clamp((int)x, 0, width - 1), Mathf.clamp((int)y, 0, height - 1));', '    public static class GenerateInput{']

INPUT_SYMBOLS = ['source_generate_input_tile_input.buffer', 'source_generate_input_tile_input.width', 'source_generate_input_tile_input.height', 'source_generate_input_tile_input.x', 'source_generate_input_tile_input.y', 'source_generate_input_tile_result.tile']


class C08GenerateInputTileTests(unittest.TestCase):
    def test_c08_generate_input_tile_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # GenerateFilter.GenerateInput.tile(float, float) (core/src/mindustry/maps/filters/GenerateFilter.java) is one of the six
        # bundled methods of N2645 (batch C8-33,
        # C8-29 SLOT-B12, Tier B,
        # the mixed singles x6 bundle
        # bundles into one slice number: same frame style,
        # MIRROR java_source; N2645 ports GenerateFilter.GenerateInput.tile(float, float), SectorDamage.cost(Tile), SerpuloPlanetGenerator.allowNumberedLaunch(Sector), Item.getAllOres(), ContentAsset.hashData(), Liquid.getAnimationFrame()):
        #         Tile tile(float x, float y){
        #             return buffer.get(Mathf.clamp((int)x, 0, width - 1), Mathf.clamp((int)y, 0, height - 1));
        #         }
        # The N2645 ledger entry is shared by all six bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630/N2631/N2632/N2633/N2634/N2635/N2636/N2637/N2638/N2639/N2640/N2641/N2642/N2643/N2644).
        self.assertIn(
            'GenerateFilter.GenerateInput.tile(float, float)',
            ledger['N2645']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2645']['source_symbols'])
        self.assertIn(
            'SourceGenerateFilterState.source_generate_input_tile_state',
            ledger['N2645']['godot_owner'],
        )
        self.assertIn(
            '/root/C08GenerateInputTileProof',
            ledger['N2645']['runtime_proof'],
        )
        for name in ['test_c08_generate_input_tile_registration', 'test_all_c08_generate_input_tile_input_evidence_is_exact', 'test_generate_input_tile_state', 'test_reference_graph_and_actual_c08_generate_input_tile']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2645']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_input_tile_state'))
        self.assertTrue(ledger['N2645']['deferred_exprs'])

    def test_all_c08_generate_input_tile_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_input_tile_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/GenerateFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2645']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_generate_input_tile_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # GenerateFilter.GenerateInput.tile(float, float) (GenerateFilter.java:175-176):
        #         Tile tile(float x, float y){
        #             return buffer.get(Mathf.clamp((int)x, 0, width - 1), Mathf.clamp((int)y, 0, height - 1));
        #         }
        # Frame: buffer is the generation buffer (local generator data, NOT the
        # live world -- the C8-27 section 0.1 tier rule); tiles arrive as ids
        # in a flat row-major Array, so GD indexes buffer[y * width + x].
        # (int)x is a Java truncate-toward-zero cast and GD int() truncates
        # the same way; negative coords clamp to 0 AFTER the cast.
        for line in [
'static func source_generate_input_tile_state(buffer: Array, width: int, height: int, x: float, y: float) -> Dictionary:',
'\treturn {"tile": buffer[clampi(int(y), 0, height - 1) * width + clampi(int(x), 0, width - 1)]}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_noise_filter_options_state("),
            state.index("static func source_generate_input_tile_state("),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_generate_input_tile(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GenerateInputTileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GENERATE_INPUT_TILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
