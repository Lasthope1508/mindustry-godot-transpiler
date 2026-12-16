import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentLoaderCreateBaseContentProof.gd'

PROOF_KEYS = ['cbc_all_fifteen_order', 'cbc_first_unit_command', 'cbc_blocks_ninth', 'cbc_throw_skips_rest', 'cbc_throw_first', 'cbc_throw_last', 'cbc_completed_count', 'cbc_error_passthrough']

EXPECTED_EXPRS = ['    public void createBaseContent(){', '        UnitCommand.loadAll();', '        TeamEntries.load();', '        Items.load();', '        UnitStance.loadAll(); //needs to access items', '        StatusEffects.load();', '        Liquids.load();', '        Bullets.load();', '        UnitTypes.load();', '        Blocks.load();', '        Loadouts.load();', '        Weathers.load();', '        Planets.load();', '        SectorPresets.load();', '        SerpuloTechTree.load();', '        ErekirTechTree.load();']

INPUT_SYMBOLS = ['source_content_loader_create_base_content_state_input.throw_at', 'source_content_loader_create_base_content_state_input.error', 'source_content_loader_create_base_content_state_result.ops', 'source_content_loader_create_base_content_state_result.throws', 'source_content_loader_create_base_content_state_result.error', 'source_content_loader_create_base_content_state_result.completed']


class ContentLoaderCreateBaseContentTests(unittest.TestCase):
    def test_c08_content_loader_create_base_content_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentLoader.createBaseContent()', ledger['N2812']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2812']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_content_loader_create_base_content_state', ledger['N2812']['godot_owner'])
        self.assertIn('/root/C08ContentLoaderCreateBaseContentProof', ledger['N2812']['runtime_proof'])
        for name in ['test_c08_content_loader_create_base_content_registration', 'test_all_c08_content_loader_create_base_content_input_evidence_is_exact', 'test_content_loader_create_base_content_state', 'test_reference_graph_and_actual_c08_content_loader_create_base_content']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2812']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_create_base_content_state'))
        self.assertTrue(ledger['N2812']['deferred_exprs'])

    def test_all_c08_content_loader_create_base_content_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_content_loader_create_base_content_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/ContentLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2812']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_loader_create_base_content_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_loader_copy_state('), state_text.index('static func source_content_loader_create_base_content_state('))
        self.assertLess(state_text.index('static func source_content_loader_create_base_content_state('), state_text.index('static func source_content_loader_create_mod_content_state('))
        self.assertIn('static func source_content_loader_create_base_content_state(throw_at: int, error: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_loader_create_base_content(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentLoaderCreateBaseContentProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_LOADER_CREATE_BASE_CONTENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
