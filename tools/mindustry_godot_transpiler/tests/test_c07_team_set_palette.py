import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TEAMS_STATE = ROOT / 'godot-mindustry/src/game/SourceTeamsRuntimeState.gd'
SET_PALETTE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C07TeamSetPaletteProof.gd'

PROOF_KEYS = [
    'set_palette_sharded_values',
    'set_palette_crux_values',
    'set_palette_zero_alpha_passthrough',
    'set_palette_black_white_extremes',
    'set_palette_six_char_hex_defaults_alpha_ff',
    'set_palette_uppercase_hash_normalized',
    'set_palette_first_color_is_team_color',
    'set_palette_returns_four_keys',
]


class C07TeamSetPaletteTests(unittest.TestCase):
    def test_c07_team_set_palette_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2497']['godot_owner'], 'SourceTeamsRuntimeState.source_team_set_palette_state')
        # Team.setPalette (Team.java:148-157):
        #     public void setPalette(Color pal1, Color pal2, Color pal3){
        #         color.set(pal1);
        #         palette[0].set(pal1);
        #         palette[1].set(pal2);
        #         palette[2].set(pal3);
        #         for(int i = 0; i < 3; i++){
        #             palettei[i] = palette[i].rgba();
        #         }
        #         hasPalette = true;
        #     }
        # A mutator, ported as a state transform: the GD
        # function takes the three palette colors as
        # RRGGBBAA hex strings (the N2488 precedent) and
        # returns the whole post-call team color state
        # (color, palette, palettei, has_palette). It
        # reads no previous state -- every field it
        # touches is overwritten unconditionally. The
        # palettei packing is computed by the GD function
        # itself from the hex inputs (arc Color.rgba8888,
        # Color.java:211-213), never taken as a
        # precomputed input.
        self.assertEqual(
            ledger['N2497']['java_method'],
            'Team.setPalette(Color, Color, Color)',
        )
        self.assertEqual(
            ledger['N2497']['source_symbols'],
            [
                'source_team_set_palette_state_input.pal1_hex',
                'source_team_set_palette_state_input.pal2_hex',
                'source_team_set_palette_state_input.pal3_hex',
                'source_team_set_palette_state_result.color',
                'source_team_set_palette_state_result.palette',
                'source_team_set_palette_state_result.palettei',
                'source_team_set_palette_state_result.has_palette',
            ],
        )
        for name in ledger['N2497']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/game/Team.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourceTeamsRuntimeState.source_team_set_palette_state'))
        self.assertEqual(ledger['N2497']['runtime_proof'], '/root/C07TeamSetPaletteProof')
        self.assertEqual(
            ledger['N2497']['tests'],
            [
                'test_c07_team_set_palette_registration',
                'test_all_c07_team_set_palette_input_evidence_is_exact',
                'test_team_set_palette_state',
                'test_reference_graph_and_actual_c07_team_set_palette',
            ],
        )
        self.assertTrue(ledger['N2497']['deferred_exprs'])

    def test_all_c07_team_set_palette_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for name in ledger['N2497']['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTeamsRuntimeState.source_team_set_palette_state'))
        slice_sources = {
            'core/src/mindustry/game/Team.java',
        }
        upstream = {source: (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8') for source in slice_sources}
        for expr in ledger['N2497']['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertTrue(any(expr in text for text in upstream.values()), expr)

    def test_team_set_palette_state(self):
        teams = TEAMS_STATE.read_text(encoding='utf-8')
        # Team.setPalette (Team.java:148-157) overwrites
        # color, palette[0..2], palettei[0..2] and sets
        # hasPalette = true. Colors arrive as RRGGBBAA
        # hex strings (N2488 precedent); palettei is the
        # arc Color.rgba8888 pack of each palette color
        # (Color.java:211-213), computed here from the
        # hex bytes -- the float32 round-trip byte ->
        # byte/255f -> (int)(f*255) is exact for all 256
        # byte values (verified by an independent Python
        # float32 reference), so direct byte packing IS
        # the Java result, with the top bit giving the
        # signed int32 (0xffd37fff -> -2916353).
        self.assertIn('static func source_team_set_palette_state(pal1_hex: String, pal2_hex: String, pal3_hex: String) -> Dictionary:', teams)
        self.assertIn('return {"color": color_hex, "palette": palette_hex, "palettei": palettei_packed, "has_palette": true}', teams)
        # Function order follows Java order: coloredName()
        # (:139-141) comes before setPalette() (:148-157),
        # which comes before compareTo() (:159-162), so
        # source_team_set_palette_state sits between
        # source_team_colored_name_state and
        # source_team_compare_to_state in this file.
        self.assertLess(
            teams.index('static func source_team_colored_name_state('),
            teams.index('static func source_team_set_palette_state('),
        )
        self.assertLess(
            teams.index('static func source_team_set_palette_state('),
            teams.index('static func source_team_compare_to_state('),
        )
        # The proof drives the pure function with synthetic
        # inputs (no live tick, no game state): the
        # sharded and crux stock palettes with exact
        # signed-int32 palettei values, a fully
        # transparent palette, black/white extremes, a
        # 6-char hex defaulting alpha to ff, an uppercase
        # #-prefixed hex normalized, the team color
        # always being pal1, and exactly four result keys.
        proof = SET_PALETTE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c07_team_set_palette(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C07TeamSetPaletteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_07_TEAM_SET_PALETTE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
