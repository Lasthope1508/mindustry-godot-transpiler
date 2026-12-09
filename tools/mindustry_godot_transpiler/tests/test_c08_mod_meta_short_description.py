import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModMetaShortDescriptionProof.gd'

PROOF_KEYS = [
    'short_description_subtitle_used_when_present',
    'short_description_long_subtitle_truncated_with_ellipsis',
    'short_description_subtitle_at_max_unchanged',
    'short_description_null_subtitle_falls_back_to_description',
    'short_description_null_subtitle_and_description_gives_empty',
    'short_description_null_subtitle_long_description_gives_empty',
    'short_description_description_at_max_kept',
    'short_description_empty_subtitle_not_treated_as_null',
]

EXPECTED_EXPRS = [
    '        public String shortDescription(){',
    '            return Strings.truncate(subtitle == null ? (description == null || description.length() > maxModSubtitleLength ? "" : description) : subtitle, maxModSubtitleLength, "...");',
    '    public static final int maxModSubtitleLength = 40;',
]


class C08ModMetaShortDescriptionTests(unittest.TestCase):
    def test_c08_mod_meta_short_description_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ModMeta.shortDescription() (Mods.java:1450-1451)
        # is one of the four bundled methods of N2615
        # (batch C8-27 SLOT-B1, Tier B). Frame: the GD
        # function receives the subtitle / description
        # fields (either may be null) and max_len --
        # the proof passes the real Vars constant
        # maxModSubtitleLength = 40 (Vars.java:177).
        # arc Strings.truncate is reproduced as a
        # local helper in the GD file.
        self.assertIn(
            'ModMeta.shortDescription()',
            ledger['N2615']['java_method'],
        )
        for symbol_name in [
                'source_mod_meta_short_description_state_input.subtitle',
                'source_mod_meta_short_description_state_input.description',
                'source_mod_meta_short_description_state_input.max_len',
                'source_mod_meta_short_description_state_result.short_description',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2615']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_mod_meta_short_description_state',
            ledger['N2615']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModMetaShortDescriptionProof',
            ledger['N2615']['runtime_proof'],
        )
        for name in [
                'test_c08_mod_meta_short_description_registration',
                'test_all_c08_mod_meta_short_description_input_evidence_is_exact',
                'test_mod_meta_short_description_state',
                'test_reference_graph_and_actual_c08_mod_meta_short_description',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2615']['tests'])
        for symbol_name in [
                'source_mod_meta_short_description_state_input.subtitle',
                'source_mod_meta_short_description_state_input.description',
                'source_mod_meta_short_description_state_input.max_len',
                'source_mod_meta_short_description_state_result.short_description',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_meta_short_description_state'))
        self.assertTrue(ledger['N2615']['deferred_exprs'])

    def test_all_c08_mod_meta_short_description_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_mod_meta_short_description_state_input.subtitle',
                'source_mod_meta_short_description_state_input.description',
                'source_mod_meta_short_description_state_input.max_len',
                'source_mod_meta_short_description_state_result.short_description',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_meta_short_description_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        vars_upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/Vars.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2615']['exact_exprs'], expr)
                self.assertTrue(expr in upstream or expr in vars_upstream, expr)

    def test_mod_meta_short_description_state(self):
        gd_state = MODS_STATE.read_text(encoding='utf-8')
        # ModMeta.shortDescription() (Mods.java:1450-1451):
        # subtitle wins when non-null; a null subtitle
        # falls back to the description only when it is
        # non-null and within max length, else the
        # empty string; the chosen string then goes
        # through arc Strings.truncate (local helper).
        # Function order in the GD file follows the
        # Java order (shortDescription 1450 is last of
        # the four N2615 functions).
        self.assertIn('static func source_mod_meta_short_description_state(subtitle, description, max_len: int) -> Dictionary:', gd_state)
        self.assertIn('const MAX_MOD_SUBTITLE_LENGTH: int = 40', gd_state)
        self.assertLess(gd_state.index('static func source_loaded_mod_is_outdated_state'), gd_state.index('static func source_mod_meta_short_description_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mod_meta_short_description(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModMetaShortDescriptionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MOD_META_SHORT_DESCRIPTION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
