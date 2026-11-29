import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TEAMS_STATE = ROOT / 'godot-mindustry/src/game/SourceTeamsRuntimeState.gd'
SET_PALETTE_1ARG_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07TeamSetPalette1ArgProof.gd'

PROOF_KEYS = [
    'set_palette_1arg_sharded_values',
    'set_palette_1arg_crux_values',
    'set_palette_1arg_has_palette_false_after_delegate',
    'set_palette_1arg_alpha_preserved_in_derived',
    'set_palette_1arg_zero_alpha_passthrough',
    'set_palette_1arg_black_white_extremes',
    'set_palette_1arg_six_char_hex_defaults_alpha_ff',
    'set_palette_1arg_uppercase_hash_normalized',
]


class C07TeamSetPalette1ArgTests(unittest.TestCase):
    def test_c07_team_set_palette_1arg_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2502']['godot_owner'], 'SourceTeamsRuntimeState.source_team_set_palette_1arg_state')
        # Team.setPalette (Team.java:143-146):
        #     public void setPalette(Color color){
        #         setPalette(color, color.cpy().mul(0.75f), color.cpy().mul(0.5f));
        #         hasPalette = false;
        #     }
        # A mutator, ported as a state transform: the GD
        # function takes the one palette color as an
        # RRGGBBAA hex string (the N2497 precedent), derives
        # pal2 = color.cpy().mul(0.75f) and pal3 =
        # color.cpy().mul(0.5f) in float32 (arc
        # Color.mul only touches r, g, b -- never alpha --
        # then clamps to [0, 1]), delegates to the 3-arg
        # setPalette (N2497), and then overrides
        # has_palette to false -- the final state has
        # hasPalette=false despite the delegate setting
        # true. It reads no previous state: color,
        # palette[0..2], palettei[0..2] and hasPalette are
        # all overwritten by the delegate + override.
        self.assertEqual(
            ledger['N2502']['java_method'],
            'Team.setPalette(Color)',
        )
        self.assertEqual(
            ledger['N2502']['source_symbols'],
            [
                'source_team_set_palette_1arg_state_input.color_hex',
                'source_team_set_palette_1arg_state_result.color',
                'source_team_set_palette_1arg_state_result.palette',
                'source_team_set_palette_1arg_state_result.palettei',
                'source_team_set_palette_1arg_state_result.has_palette',
            ],
        )
        for name in ledger['N2502']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/game/Team.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceTeamsRuntimeState.source_team_set_palette_1arg_state'))
        self.assertEqual(ledger['N2502']['runtime_proof'], '/root/C07TeamSetPalette1ArgProof')
        self.assertEqual(
            ledger['N2502']['tests'],
            [
                'test_c07_team_set_palette_1arg_registration',
                'test_all_c07_team_set_palette_1arg_input_evidence_is_exact',
                'test_team_set_palette_1arg_state',
                'test_reference_graph_and_actual_c07_team_set_palette_1arg',
            ],
        )
        self.assertTrue(ledger['N2502']['deferred_exprs'])

    def test_all_c07_team_set_palette_1arg_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2502']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTeamsRuntimeState.source_team_set_palette_1arg_state'))
        slice_sources = {
            'core/src/mindustry/game/Team.java',
        }
        upstream = {source: (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8') for source in slice_sources}
        for expr in ledger['N2502']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertTrue(any(expr in text for text in upstream.values()), expr)

    def test_team_set_palette_1arg_state(self):
        teams = TEAMS_STATE.read_text(encoding='utf-8')
        # Team.setPalette (Team.java:143-146) delegates to
        # the 3-arg form (N2497) with pal2/pal3 derived by
        # arc Color.mul (Color.java:403-408: r, g, b only,
        # never alpha, then clamp to [0, 1]) and then sets
        # hasPalette = false. The GD function derives the
        # two colors in float32 -- byte -> byte/255f
        # (Color.valueOf) -> * 0.75f / 0.5f -> (int)(f *
        # 255) (Color.rgba8888) -- through PackedFloat32Array
        # round-trips, delegates to
        # source_team_set_palette_state, and overrides
        # has_palette to false in the returned dict. The
        # float32 chain was verified against an independent
        # Python float32 reference for all 256 byte values
        # x both factors (0 mismatches); it happens to
        # coincide with naive byte scaling for these two
        # factors, so the proof pins the exact derived
        # hexes and palettei packs, not the coincidence.
        self.assertIn('static func source_team_set_palette_1arg_state(color_hex: String) -> Dictionary:', teams)
        self.assertIn('result["has_palette"] = false', teams)
        # Function order follows Java order: the 1-arg
        # setPalette() (:143-146) comes after coloredName()
        # (:139-141) and before the 3-arg setPalette()
        # (:148-157), so source_team_set_palette_1arg_state
        # sits between source_team_colored_name_state and
        # source_team_set_palette_state in this file.
        self.assertLess(
            teams.index('static func source_team_colored_name_state('),
            teams.index('static func source_team_set_palette_1arg_state('),
        )
        self.assertLess(
            teams.index('static func source_team_set_palette_1arg_state('),
            teams.index('static func source_team_set_palette_state('),
        )
        # The proof drives the pure function with synthetic
        # inputs (no live tick, no game state): the sharded
        # and crux stock palettes with exact derived hexes
        # and signed-int32 palettei values, the
        # has_palette=false override against the delegate
        # (which sets true), alpha preserved in the derived
        # colors, a fully transparent palette, black/white
        # extremes, a 6-char hex defaulting alpha to ff,
        # and an uppercase #-prefixed hex normalized.
        proof = SET_PALETTE_1ARG_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_team_set_palette_1arg(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07TeamSetPalette1ArgProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_TEAM_SET_PALETTE_1_ARG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
