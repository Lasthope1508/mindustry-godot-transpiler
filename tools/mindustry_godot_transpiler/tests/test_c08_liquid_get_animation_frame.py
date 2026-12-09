import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidGetAnimationFrameProof.gd'

PROOF_KEYS = ['animation_frame_value', 'animation_frame_is_int', 'animation_frame_idempotent', 'animation_frame_returns_int', 'animation_frame_result_has_key', 'animation_frame_result_size_one', 'animation_frame_gas', 'animation_frame_id_offset']

EXPECTED_EXPRS = ['    public int getAnimationFrame(){', '        return (int)(Time.time / (gas ? animationScaleGas : animationScaleLiquid) * animationFrames + id*5) % animationFrames;', 'public class Liquid extends UnlockableContent implements Senseable{']

INPUT_SYMBOLS = ['source_liquid_get_animation_frame_input.time', 'source_liquid_get_animation_frame_input.gas', 'source_liquid_get_animation_frame_input.scale_gas', 'source_liquid_get_animation_frame_input.scale_liquid', 'source_liquid_get_animation_frame_input.frames', 'source_liquid_get_animation_frame_input.id', 'source_liquid_get_animation_frame_result.frame']


class C08LiquidGetAnimationFrameTests(unittest.TestCase):
    def test_c08_liquid_get_animation_frame_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Liquid.getAnimationFrame() (core/src/mindustry/type/Liquid.java) is one of the six
        # bundled methods of N2645 (batch C8-33,
        # C8-29 SLOT-B12, Tier B,
        # the mixed singles x6 bundle
        # bundles into one slice number: same frame style,
        # MIRROR java_source; N2645 ports GenerateFilter.GenerateInput.tile(float, float), SectorDamage.cost(Tile), SerpuloPlanetGenerator.allowNumberedLaunch(Sector), Item.getAllOres(), ContentAsset.hashData(), Liquid.getAnimationFrame()):
        #     public int getAnimationFrame(){
        #         return (int)(Time.time / (gas ? animationScaleGas : animationScaleLiquid) * animationFrames + id*5) % animationFrames;
        #     }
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
            'Liquid.getAnimationFrame()',
            ledger['N2645']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2645']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_liquid_get_animation_frame_state',
            ledger['N2645']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LiquidGetAnimationFrameProof',
            ledger['N2645']['runtime_proof'],
        )
        for name in ['test_c08_liquid_get_animation_frame_registration', 'test_all_c08_liquid_get_animation_frame_input_evidence_is_exact', 'test_liquid_get_animation_frame_state', 'test_reference_graph_and_actual_c08_liquid_get_animation_frame']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2645']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_get_animation_frame_state'))
        self.assertTrue(ledger['N2645']['deferred_exprs'])

    def test_all_c08_liquid_get_animation_frame_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_get_animation_frame_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Liquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2645']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_get_animation_frame_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        # Liquid.getAnimationFrame() (Liquid.java:106-107):
        #     public int getAnimationFrame(){
        #         return (int)(Time.time / (gas ? animationScaleGas : animationScaleLiquid) * animationFrames + id*5) % animationFrames;
        #     }
        # Frame: Time.time arrives precomputed (pure
        # arithmetic on the given time -- GD never reads
        # a live clock); (int) truncates toward zero
        # BEFORE the % (Java and GD int() agree, and
        # int % int keeps the dividend sign on both
        # sides); no clamping, so a negative time can
        # yield a negative frame.
        for line in [
'static func source_liquid_get_animation_frame_state(time: float, gas: bool, scale_gas: float, scale_liquid: float, frames: int, id: int) -> Dictionary:',
'\treturn {"frame": int(time / (scale_gas if gas else scale_liquid) * frames + id * 5) % frames}',
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: getAnimationFrame (Liquid.java:106) sits after
        # isHidden (Java 102) and before toString (Java 184)
        # in the Liquid family.
        self.assertLess(
            state.index('static func source_liquid_is_hidden_state('),
            state.index('static func source_liquid_get_animation_frame_state('),
        )
        self.assertLess(
            state.index('static func source_liquid_get_animation_frame_state('),
            state.index('static func source_liquid_to_string_state('),
        )

        # The proof drives the pure function with
        # synthetic frames (no live game state).
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_get_animation_frame(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidGetAnimationFrameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_GET_ANIMATION_FRAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
