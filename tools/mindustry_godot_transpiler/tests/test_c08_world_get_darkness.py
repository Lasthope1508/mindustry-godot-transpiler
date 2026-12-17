import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldGetDarknessProof.gd'

PROOF_KEYS = ['border_edge_blend', 'limit_area_edge', 'sector_circle', 'noise_and_truncate', 'tile_darkened_max', 'no_darkness_zero', 'short_circuit_flags', 'preset_sector_skips_circle']

EXPECTED_EXPRS = ['    public float getDarkness(int x, int y){', '        float dark = 0;', '        if(Vars.state.rules.borderDarkness){', '            int edgeBlend = 2;', '            if(!state.rules.limitMapArea){', '                edgeDst = Math.min(x, Math.min(y, Math.min(-(x - (tiles.width - 1)), -(y - (tiles.height - 1)))));', '                    Math.min(x - state.rules.limitX,', '                    Math.min(y - state.rules.limitY,', '                    Math.min(-(x - (state.rules.limitX + state.rules.limitWidth - 1)), -(y - (state.rules.limitY + state.rules.limitHeight - 1)))));', '            if(edgeDst <= edgeBlend){', '                dark = Math.max((edgeBlend - edgeDst) * (4f / edgeBlend), dark);', '        if(state.hasSector() && state.getSector().preset == null){', '            int circleBlend = 5;', '            float offset = state.getSector().rect.rotation + 90;', '            float angle = Angles.angle(x, y, tiles.width/2, tiles.height/2) + offset;', '            int sides = state.getSector().tile.corners.length;', '            float step = 360f / sides;', '            float prev = Mathf.round(angle, step);', '            float next = prev + step;', '            float length = state.getSector().getSize()/2f;', '            rawDst += Noise.noise(x, y, 11f, 7f) + Noise.noise(x, y, 22f, 15f);', '            int circleDst = (int)(rawDst - (length - circleBlend));', '            if(circleDst > 0){', '                dark = Math.max(circleDst, dark);', '        if(tile != null && tile.isDarkened()){', '            dark = Math.max(dark, tile.data);', '        return dark;']

INPUT_SYMBOLS = ['source_world_get_darkness_state_input.x', 'source_world_get_darkness_state_input.y', 'source_world_get_darkness_state_input.context', 'source_world_get_darkness_state_result.darkness', 'source_world_get_darkness_state_result.edge_dst', 'source_world_get_darkness_state_result.circle_dst', 'source_world_get_darkness_state_result.border_evaluated', 'source_world_get_darkness_state_result.sector_evaluated', 'source_world_get_darkness_state_result.tile_evaluated']


class C08WorldGetDarknessTests(unittest.TestCase):
    def test_c08_world_get_darkness_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.getDarkness(int,int)', ledger['N2838']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2838']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_get_darkness_state', ledger['N2838']['godot_owner'])
        self.assertIn('/root/C08WorldGetDarknessProof', ledger['N2838']['runtime_proof'])
        for name in ['test_c08_world_get_darkness_registration', 'test_all_c08_world_get_darkness_input_evidence_is_exact', 'test_world_get_darkness_state', 'test_reference_graph_and_actual_c08_world_get_darkness']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2838']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWorldState.source_world_get_darkness_state'))
        self.assertTrue(ledger['N2838']['deferred_exprs'])

    def test_all_c08_world_get_darkness_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_get_darkness_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2838']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_get_darkness_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_world_get_darkness_state(x: int, y: int, context: Dictionary) -> Dictionary:', state)
        self.assertLess(state.index('static func source_world_check_map_area_state('), state.index('source_world_get_darkness_state('))
        self.assertLess(state.index('source_world_get_darkness_state('), state.index('static func source_world_raycast_each_world_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_get_darkness(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldGetDarknessProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_GET_DARKNESS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
