import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapIOColorForProof.gd'

PROOF_KEYS = ['color_synthetic_uses_team', 'color_wall_ore_uses_overlay', 'color_solid_wall_uses_wall', 'color_no_use_color_uses_floor', 'color_use_color_uses_overlay', 'color_returns_one_key_envelope', 'color_deterministic', 'color_stateless_across_calls']

EXPECTED_EXPRS = ['    public static int colorFor(Block wall, Block floor, Block overlay, Team team){', '        if(wall.synthetic()){', '            return team.color.rgba();', '        return (((Floor)overlay).wallOre ? overlay.mapColor : wall.solid ? wall.mapColor : !overlay.useColor ? floor.mapColor : overlay.mapColor).rgba();', 'public class MapIO{']


class C08MapIoColorForTests(unittest.TestCase):
    def test_c08_map_io_color_for_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapIO.colorFor(Block, Block, Block, Team)
        # (MapIO.java:208-213) is one of the four bundled
        # io misc decodes of N2655 (batch C8-35 SLOT-B4,
        # Tier B). Frame: every block property the
        # ternary chain reads is precomputed -- the wall
        # synthetic flag, the team color rgba, the overlay
        # wallOre/useColor flags and map color, the wall
        # solid flag and map color, the floor map color.
        # GD only applies the Java ternary chain to those
        # precomputed rgba ints; no live Block/Team is read.
        self.assertIn(
            'MapIO.colorFor(Block, Block, Block, Team)',
            ledger['N2655']['java_method'],
        )
        for symbol_name in ['source_map_io_color_for_state_input.wall_synthetic', 'source_map_io_color_for_state_input.team_color_rgba', 'source_map_io_color_for_state_input.overlay_wall_ore', 'source_map_io_color_for_state_input.overlay_map_color', 'source_map_io_color_for_state_input.wall_solid', 'source_map_io_color_for_state_input.wall_map_color', 'source_map_io_color_for_state_input.overlay_use_color', 'source_map_io_color_for_state_input.floor_map_color', 'source_map_io_color_for_state_result.color']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2655']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_map_io_color_for_state',
            ledger['N2655']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapIOColorForProof',
            ledger['N2655']['runtime_proof'],
        )
        for name in ['test_c08_map_io_color_for_registration', 'test_all_c08_map_io_color_for_input_evidence_is_exact', 'test_map_io_color_for_state', 'test_reference_graph_and_actual_c08_map_io_color_for']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2655']['tests'])
        for symbol_name in ['source_map_io_color_for_state_input.wall_synthetic', 'source_map_io_color_for_state_input.team_color_rgba', 'source_map_io_color_for_state_input.overlay_wall_ore', 'source_map_io_color_for_state_input.overlay_map_color', 'source_map_io_color_for_state_input.wall_solid', 'source_map_io_color_for_state_input.wall_map_color', 'source_map_io_color_for_state_input.overlay_use_color', 'source_map_io_color_for_state_input.floor_map_color', 'source_map_io_color_for_state_result.color']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_color_for_state'))
        self.assertTrue(ledger['N2655']['deferred_exprs'])

    def test_all_c08_map_io_color_for_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_io_color_for_state_input.wall_synthetic', 'source_map_io_color_for_state_input.team_color_rgba', 'source_map_io_color_for_state_input.overlay_wall_ore', 'source_map_io_color_for_state_input.overlay_map_color', 'source_map_io_color_for_state_input.wall_solid', 'source_map_io_color_for_state_input.wall_map_color', 'source_map_io_color_for_state_input.overlay_use_color', 'source_map_io_color_for_state_input.floor_map_color', 'source_map_io_color_for_state_result.color']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_color_for_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/MapIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2655']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_io_color_for_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # MapIO.colorFor(Block, Block, Block, Team)
        # (MapIO.java:208-213): the GD function follows
        # the frame of the C8-30 SLOT-B4 draft -- the
        # first MapIO function in the io home
        # (SourceTypeIOState.gd holds no other MapIO
        # function yet), so it sits after the last
        # TypeIO function (UnitBox) at the end of the
        # file. GD replicates the Java ternary chain
        # exactly, right-associative.
        self.assertIn('static func source_map_io_color_for_state(wall_synthetic: bool, team_color_rgba: int, overlay_wall_ore: bool, overlay_map_color: int, wall_solid: bool, wall_map_color: int, overlay_use_color: bool, floor_map_color: int) -> Dictionary:', type_io_state)
        self.assertIn('if wall_synthetic:', type_io_state)
        self.assertLess(type_io_state.index('static func source_unit_box_to_string_state'), type_io_state.index('static func source_map_io_color_for_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_io_color_for(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapIOColorForProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_IO_COLOR_FOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
