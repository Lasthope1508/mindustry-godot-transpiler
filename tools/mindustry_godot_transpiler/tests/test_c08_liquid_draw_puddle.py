import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidDrawPuddleProof.gd'

PROOF_KEYS = ['main_and_loop_circles', 'f_clamp_smag', 'rand_seed_sequence', 'light_gate_strict', 'puddle_null_explodes', 'tile_null_explodes', 'color_shift_value', 'loop_throw_keeps_ops']

EXPECTED_EXPRS = ['    public void drawPuddle(Puddle puddle){', '        float amount = puddle.amount, x = puddle.x, y = puddle.y;', '        float f = Mathf.clamp(amount / (maxLiquid / 1.5f));', '        float smag = puddle.tile.floor().isLiquid ? 0.8f : 0f, sscl = 25f;', '        Draw.color(Tmp.c1.set(color).shiftValue(-0.05f));', '        Fill.circle(x + Mathf.sin(Time.time + id * 532, sscl, smag), y + Mathf.sin(Time.time + id * 53, sscl, smag), f * 8f);', '        float length = f * 6f;', '        rand.setSeed(id);', '            Tmp.v1.trns(rand.random(360f), rand.random(length));', '            float vx = x + Tmp.v1.x, vy = y + Tmp.v1.y;', '            vx + Mathf.sin(Time.time + i * 532, sscl, smag),', '            vy + Mathf.sin(Time.time + i * 53, sscl, smag),', '        if(lightColor.a > 0.001f && f > 0){', '            Drawf.light(x, y, 30f * f, lightColor, color.a * f * 0.8f);']

INPUT_SYMBOLS = ['source_liquid_draw_puddle_state_input.puddle_null', 'source_liquid_draw_puddle_state_input.amount', 'source_liquid_draw_puddle_state_input.x', 'source_liquid_draw_puddle_state_input.y', 'source_liquid_draw_puddle_state_input.content_id', 'source_liquid_draw_puddle_state_input.color', 'source_liquid_draw_puddle_state_input.light_color', 'source_liquid_draw_puddle_state_input.tile_null', 'source_liquid_draw_puddle_state_input.floor_null', 'source_liquid_draw_puddle_state_input.floor_is_liquid', 'source_liquid_draw_puddle_state_input.time', 'source_liquid_draw_puddle_state_input.throw_at', 'source_liquid_draw_puddle_state_result.ops', 'source_liquid_draw_puddle_state_result.f', 'source_liquid_draw_puddle_state_result.smag', 'source_liquid_draw_puddle_state_result.light_drawn', 'source_liquid_draw_puddle_state_result.thrown_error', 'source_liquid_draw_puddle_state_result.thrown_stage']


class C08LiquidDrawPuddleTests(unittest.TestCase):
    def test_c08_liquid_draw_puddle_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Liquid.drawPuddle(Puddle)', ledger['N2952']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2952']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_liquid_draw_puddle_state', ledger['N2952']['godot_owner'])
        self.assertIn('/root/C08LiquidDrawPuddleProof', ledger['N2952']['runtime_proof'])
        for name in ['test_c08_liquid_draw_puddle_registration', 'test_all_c08_liquid_draw_puddle_input_evidence_is_exact', 'test_liquid_draw_puddle_state', 'test_reference_graph_and_actual_c08_liquid_draw_puddle']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2952']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_draw_puddle_state'))
        self.assertTrue(ledger['N2952']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2952']['deferred_exprs']))

    def test_all_c08_liquid_draw_puddle_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_draw_puddle_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Liquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2952']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_draw_puddle_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_liquid_draw_puddle_state(', state)
        self.assertLess(state.index('static func source_liquid_bar_color_state('), state.index('static func source_liquid_draw_puddle_state('))
        self.assertLess(state.index('static func source_liquid_draw_puddle_state('), state.index('static func source_liquid_react_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_draw_puddle(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidDrawPuddleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_DRAW_PUDDLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
