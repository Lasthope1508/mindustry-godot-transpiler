import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LegacyRegionSaveVersionReadProof.gd'

PROOF_KEYS = ['all_regions_in_order', 'no_patches_markers_custom', 'meta_throw_no_mapper_clear', 'content_throw_no_mapper_clear', 'map_throw_clears_mapper', 'entities_throw_clears_mapper', 'completed_clears_mapper', 'context_passed_to_meta_and_map']

EXPECTED_EXPRS = ['public class LegacyRegionSaveVersion extends ShortChunkSaveVersion{']

INPUT_SYMBOLS = ['source_legacy_region_save_version_read_state_input.context', 'source_legacy_region_save_version_read_state_input.throws_at', 'source_legacy_region_save_version_read_state_input.error', 'source_legacy_region_save_version_read_state_result.ops', 'source_legacy_region_save_version_read_state_result.mapper_cleared', 'source_legacy_region_save_version_read_state_result.error', 'source_legacy_region_save_version_read_state_result.completed']


class C08LegacyRegionSaveVersionReadTests(unittest.TestCase):
    def test_c08_legacy_region_save_version_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('LegacyRegionSaveVersion.read(DataInputStream,CounterInputStream,WorldContext)', ledger['N2819']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2819']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_legacy_region_save_version_read_state', ledger['N2819']['godot_owner'])
        self.assertIn('/root/C08LegacyRegionSaveVersionReadProof', ledger['N2819']['runtime_proof'])
        for name in ['test_c08_legacy_region_save_version_read_registration', 'test_all_c08_legacy_region_save_version_read_input_evidence_is_exact', 'test_legacy_region_save_version_read_state', 'test_reference_graph_and_actual_c08_legacy_region_save_version_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2819']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_legacy_region_save_version_read_state'))
        self.assertTrue(ledger['N2819']['deferred_exprs'])

    def test_all_c08_legacy_region_save_version_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_legacy_region_save_version_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/versions/LegacyRegionSaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2819']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_legacy_region_save_version_read_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_legacy_region_save_version_read_state(', state)
        self.assertLess(state.index('static func source_legacy_io_read_servers_state('), state.index('static func source_legacy_region_save_version_read_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_legacy_region_save_version_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LegacyRegionSaveVersionReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LEGACY_REGION_SAVE_VERSION_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
