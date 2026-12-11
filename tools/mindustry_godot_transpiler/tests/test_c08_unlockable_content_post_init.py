import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnlockableContentPostInitProof.gd'

PROOF_KEYS = ['unlockable_content_post_init_defaults_both', 'unlockable_content_post_init_category_kept', 'unlockable_content_post_init_tag_kept', 'unlockable_content_post_init_empty_strings_default', 'unlockable_content_post_init_tabs_union', 'unlockable_content_post_init_tabs_dedupe', 'unlockable_content_post_init_shown_empty_tabs_kept', 'unlockable_content_post_init_input_tabs_unmutated']

EXPECTED_EXPRS = ['    public void postInit(){', '        super.postInit();', '        if(databaseCategory == null || databaseCategory.isEmpty()) databaseCategory = getContentType().name();', '        if(databaseTag == null || databaseTag.isEmpty()) databaseTag = "default";', '        databaseTabs.addAll(shownPlanets);', 'public abstract class UnlockableContent extends MappableContent{']

INPUT_SYMBOLS = ['source_unlockable_content_post_init_input.database_category', 'source_unlockable_content_post_init_input.database_tag', 'source_unlockable_content_post_init_input.content_type_name', 'source_unlockable_content_post_init_input.shown_planets', 'source_unlockable_content_post_init_input.database_tabs', 'source_unlockable_content_post_init_result.database_category', 'source_unlockable_content_post_init_result.database_tag', 'source_unlockable_content_post_init_result.database_tabs']


class C08UnlockableContentPostInitTests(unittest.TestCase):
    def test_c08_unlockable_content_post_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnlockableContent.postInit()', ledger['N2687']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2687']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_unlockable_content_post_init_state', ledger['N2687']['godot_owner'])
        self.assertIn('/root/C08UnlockableContentPostInitProof', ledger['N2687']['runtime_proof'])
        for name in ['test_c08_unlockable_content_post_init_registration', 'test_all_c08_unlockable_content_post_init_input_evidence_is_exact', 'test_unlockable_content_post_init_state', 'test_reference_graph_and_actual_c08_unlockable_content_post_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2687']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_post_init_state'))
        self.assertTrue(ledger['N2687']['deferred_exprs'])

    def test_all_c08_unlockable_content_post_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unlockable_content_post_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/ctype/UnlockableContent.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2687']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unlockable_content_post_init_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_unlockable_content_check_stats_state('), state_text.index('static func source_unlockable_content_post_init_state('))
        self.assertLess(state_text.index('static func source_unlockable_content_post_init_state('), state_text.index('static func source_unlockable_content_after_patch_state('))
        self.assertIn('static func source_unlockable_content_post_init_state(database_category: Variant, database_tag: Variant, content_type_name: String, shown_planets: Array, database_tabs: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unlockable_content_post_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnlockableContentPostInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNLOCKABLE_CONTENT_POST_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
