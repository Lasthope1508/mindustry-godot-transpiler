import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloGetEmissiveColorProof.gd'

PROOF_KEYS = ['emissive_crux_near', 'emissive_freq_leg_blocks', 'emissive_far_branch', 'emissive_capture_branch', 'emissive_light_cap', 'emissive_captured_enemy_capture', 'emissive_light_tie_first', 'emissive_preset_offset']

EXPECTED_EXPRS = ['    public void getEmissiveColor(Vec3 position, Color out){', '        float dst = 999f, captureDst = 999f, lightScl = 0f;', '            if(sector.hasEnemyBase() && !sector.isCaptured()){', '                dst = Math.min(dst, position.dst(sector.tile.v) - (sector.preset != null ? sector.preset.difficulty/10f * 0.03f - 0.03f : 0f));', '            }else if(sector.hasBase()){', '        lightScl = Math.min(lightScl / 50000f, 1.3f);', '        if(lightScl < 1f) lightScl = Interp.pow5Out.apply(lightScl);', '        }else if(captureDst*metalDstScl + Simplex.noise3d(seed, 3, 0.4, 9f, position.x, position.y + 600f, position.z)*0.07f < 0.05 * lightScl){']

INPUT_SYMBOLS = ['source_serpulo_get_emissive_color_state_input.position', 'source_serpulo_get_emissive_color_state_input.seed', 'source_serpulo_get_emissive_color_state_input.sectors', 'source_serpulo_get_emissive_color_state_input.crux_color', 'source_serpulo_get_emissive_color_state_input.sharded_color', 'source_serpulo_get_emissive_color_state_input.out_color', 'source_serpulo_get_emissive_color_state_input.near_noise', 'source_serpulo_get_emissive_color_state_input.far_noise', 'source_serpulo_get_emissive_color_state_input.capture_noise', 'source_serpulo_get_emissive_color_state_input.mul_noise', 'source_serpulo_get_emissive_color_state_input.lerp_noise', 'source_serpulo_get_emissive_color_state_result.out_color', 'source_serpulo_get_emissive_color_state_result.branch', 'source_serpulo_get_emissive_color_state_result.dst', 'source_serpulo_get_emissive_color_state_result.capture_dst', 'source_serpulo_get_emissive_color_state_result.light_scl', 'source_serpulo_get_emissive_color_state_result.near_base', 'source_serpulo_get_emissive_color_state_result.capture_checked', 'source_serpulo_get_emissive_color_state_result.ops']


class C08SerpuloGetEmissiveColorTests(unittest.TestCase):
    def test_c08_serpulo_get_emissive_color_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.getEmissiveColor(Vec3, Color)', ledger['N2833']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2833']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_get_emissive_color_state', ledger['N2833']['godot_owner'])
        self.assertIn('/root/C08SerpuloGetEmissiveColorProof', ledger['N2833']['runtime_proof'])
        for name in ['test_c08_serpulo_get_emissive_color_registration', 'test_all_c08_serpulo_get_emissive_color_input_evidence_is_exact', 'test_serpulo_get_emissive_color_state', 'test_reference_graph_and_actual_c08_serpulo_get_emissive_color']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2833']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_get_emissive_color_state'))
        self.assertTrue(ledger['N2833']['deferred_exprs'])

    def test_all_c08_serpulo_get_emissive_color_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_get_emissive_color_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2833']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_get_emissive_color_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_serpulo_get_emissive_color_state(position: Vector3, seed: int, sectors: Array, crux_color: Color, sharded_color: Color, out_color: Color, near_noise: float, far_noise: float, capture_noise: float, mul_noise: float, lerp_noise: float) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_serpulo_get_emissive_color_state('),
            state.index('static func source_serpulo_planet_generator_gen_tile_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_get_emissive_color(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloGetEmissiveColorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_GET_EMISSIVE_COLOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
