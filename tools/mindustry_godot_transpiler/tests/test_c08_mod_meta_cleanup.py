import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModMetaCleanupProof.gd'

PROOF_KEYS = ['cleanup_strips_color_from_name', 'cleanup_display_name_falls_back_to_name', 'cleanup_null_version_becomes_zero', 'cleanup_strips_color_from_author_description', 'cleanup_subtitle_newlines_removed', 'cleanup_internal_name_lowercase_dashed', 'cleanup_returns_seven_key_envelope', 'cleanup_deterministic']

EXPECTED_EXPRS = ['        public void cleanup(){', '            if(name != null) name = Strings.stripColors(name);', '            if(displayName != null) displayName = Strings.stripColors(displayName);', '            if(displayName == null) displayName = name;', '            if(version == null) version = "0";', '            if(author != null) author = Strings.stripColors(author);', '            if(description != null) description = Strings.stripColors(description);', '            if(subtitle != null) subtitle = Strings.stripColors(subtitle).replace("\\n", "");', '            if(name != null) internalName = name.toLowerCase(Locale.ROOT).replace(" ", "-");', '    public static class ModMeta{']


class C08ModMetaCleanupTests(unittest.TestCase):
    def test_c08_mod_meta_cleanup_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ModMeta.cleanup() (Mods.java:1455-1464)
        # is one of the five bundled
        # schematics/mod methods of N2659 (batch
        # C8-36 SLOT-B8, Tier B, canonical-only).
        # VOID in Java -- GD returns the cleaned
        # dict of the 7 mutated fields. Uses
        # Strings.stripColors (ported N2626 as a
        # per-home helper); rl=1463 is the last
        # statement line.
        self.assertIn(
            'ModMeta.cleanup()',
            ledger['N2659']['java_method'],
        )
        for symbol_name in ['source_mod_meta_cleanup_state_input.name', 'source_mod_meta_cleanup_state_input.display_name', 'source_mod_meta_cleanup_state_input.version', 'source_mod_meta_cleanup_state_input.author', 'source_mod_meta_cleanup_state_input.description', 'source_mod_meta_cleanup_state_input.subtitle', 'source_mod_meta_cleanup_state_result.name', 'source_mod_meta_cleanup_state_result.display_name', 'source_mod_meta_cleanup_state_result.version', 'source_mod_meta_cleanup_state_result.author', 'source_mod_meta_cleanup_state_result.description', 'source_mod_meta_cleanup_state_result.subtitle', 'source_mod_meta_cleanup_state_result.internal_name']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2659']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_mod_meta_cleanup_state',
            ledger['N2659']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModMetaCleanupProof',
            ledger['N2659']['runtime_proof'],
        )
        for name in ['test_c08_mod_meta_cleanup_registration', 'test_all_c08_mod_meta_cleanup_input_evidence_is_exact', 'test_mod_meta_cleanup_state', 'test_reference_graph_and_actual_c08_mod_meta_cleanup']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2659']['tests'])
        for symbol_name in ['source_mod_meta_cleanup_state_input.name', 'source_mod_meta_cleanup_state_input.display_name', 'source_mod_meta_cleanup_state_input.version', 'source_mod_meta_cleanup_state_input.author', 'source_mod_meta_cleanup_state_input.description', 'source_mod_meta_cleanup_state_input.subtitle', 'source_mod_meta_cleanup_state_result.name', 'source_mod_meta_cleanup_state_result.display_name', 'source_mod_meta_cleanup_state_result.version', 'source_mod_meta_cleanup_state_result.author', 'source_mod_meta_cleanup_state_result.description', 'source_mod_meta_cleanup_state_result.subtitle', 'source_mod_meta_cleanup_state_result.internal_name']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_meta_cleanup_state'))
        self.assertTrue(ledger['N2659']['deferred_exprs'])

    def test_all_c08_mod_meta_cleanup_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_mod_meta_cleanup_state_input.name', 'source_mod_meta_cleanup_state_input.display_name', 'source_mod_meta_cleanup_state_input.version', 'source_mod_meta_cleanup_state_input.author', 'source_mod_meta_cleanup_state_input.description', 'source_mod_meta_cleanup_state_input.subtitle', 'source_mod_meta_cleanup_state_result.name', 'source_mod_meta_cleanup_state_result.display_name', 'source_mod_meta_cleanup_state_result.version', 'source_mod_meta_cleanup_state_result.author', 'source_mod_meta_cleanup_state_result.description', 'source_mod_meta_cleanup_state_result.subtitle', 'source_mod_meta_cleanup_state_result.internal_name']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_meta_cleanup_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2659']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mod_meta_cleanup_state(self):
        mods_state = MODS_STATE.read_text(encoding='utf-8')
        # ModMeta.cleanup() (Mods.java:1455-1464):
        # strip colors from name/displayName/author/
        # description/subtitle, displayName falls
        # back to name, null version becomes "0",
        # internalName is the lowercased dashed
        # name. After shortDescription (Java 1450),
        # before getMinMajor (Java 1466) in Java
        # order. The strip-colors helper is the
        # N2626 per-home copy.
        for line in ['static func source_mod_meta_cleanup_state(name, display_name, version, author, description, subtitle) -> Dictionary:', 'static func _strip_colors(text: String) -> String:', '"internal_name": internal_name']:
            with self.subTest(line=line):
                self.assertIn(line, mods_state)
        # Placement: shortDescription < cleanup < getMinMajor.
        self.assertLess(
            mods_state.index('static func source_mod_meta_short_description_state('),
            mods_state.index('static func source_mod_meta_cleanup_state('),
        )
        self.assertLess(
            mods_state.index('static func source_mod_meta_cleanup_state('),
            mods_state.index('static func source_mod_meta_get_min_major_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mod_meta_cleanup(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModMetaCleanupProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MOD_META_CLEANUP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
