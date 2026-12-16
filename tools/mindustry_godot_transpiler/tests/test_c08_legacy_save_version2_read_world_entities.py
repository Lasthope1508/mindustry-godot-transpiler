import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LegacySaveVersion2ReadWorldEntitiesProof.gd'

PROOF_KEYS = ['chunk_order_mapped', 'unmapped_skip_length_minus_one', 'no_id_no_after_read_all', 'negative_amount_zero', 'ub_narrowing', 'throw_entity_read_stops', 'skip_negative_length', 'added_collected']

EXPECTED_EXPRS = ['/** This version did not read/write entity IDs to the save. */', 'public class LegacySaveVersion2 extends LegacyRegionSaveVersion{', '    public void readWorldEntities(DataInput stream, Prov[] mapping) throws IOException{', '            readLegacyShortChunk(stream, (in, len) -> {']

INPUT_SYMBOLS = ['source_legacy_save_version2_read_world_entities_state_input.amount', 'source_legacy_save_version2_read_world_entities_state_input.entries', 'source_legacy_save_version2_read_world_entities_state_input.throws_at', 'source_legacy_save_version2_read_world_entities_state_input.error', 'source_legacy_save_version2_read_world_entities_state_result.ops', 'source_legacy_save_version2_read_world_entities_state_result.added', 'source_legacy_save_version2_read_world_entities_state_result.count', 'source_legacy_save_version2_read_world_entities_state_result.error', 'source_legacy_save_version2_read_world_entities_state_result.completed']


class C08LegacySaveVersion2ReadWorldEntitiesTests(unittest.TestCase):
    def test_c08_legacy_save_version2_read_world_entities_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('LegacySaveVersion2.readWorldEntities(DataInput,Prov[])', ledger['N2821']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2821']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_legacy_save_version2_read_world_entities_state', ledger['N2821']['godot_owner'])
        self.assertIn('/root/C08LegacySaveVersion2ReadWorldEntitiesProof', ledger['N2821']['runtime_proof'])
        for name in ['test_c08_legacy_save_version2_read_world_entities_registration', 'test_all_c08_legacy_save_version2_read_world_entities_input_evidence_is_exact', 'test_legacy_save_version2_read_world_entities_state', 'test_reference_graph_and_actual_c08_legacy_save_version2_read_world_entities']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2821']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_legacy_save_version2_read_world_entities_state'))
        self.assertTrue(ledger['N2821']['deferred_exprs'])

    def test_all_c08_legacy_save_version2_read_world_entities_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_legacy_save_version2_read_world_entities_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/versions/LegacySaveVersion2.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2821']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_legacy_save_version2_read_world_entities_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_legacy_save_version2_read_world_entities_state(', state)
        self.assertLess(state.index('static func source_legacy_save_version_read_legacy_entities_state('), state.index('static func source_legacy_save_version2_read_world_entities_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_legacy_save_version2_read_world_entities(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LegacySaveVersion2ReadWorldEntitiesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LEGACY_SAVE_VERSION_2_READ_WORLD_ENTITIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
