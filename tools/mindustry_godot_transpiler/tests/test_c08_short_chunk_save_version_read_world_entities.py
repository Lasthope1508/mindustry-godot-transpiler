import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ShortChunkSaveVersionReadWorldEntitiesProof.gd'

PROOF_KEYS = ['mapped_unmapped_duplicate_add_order', 'negative_and_zero_amount_after_read_all', 'type_id_out_of_bounds', 'missing_entry_eof', 'entity_read_throw', 'skip_length_minus_one', 'ub_and_length_wrap', 'extra_entries_ignored']

EXPECTED_EXPRS = ['                entity.add();']

INPUT_SYMBOLS = ['source_short_chunk_save_version_read_world_entities_state_input.amount', 'source_short_chunk_save_version_read_world_entities_state_input.entries', 'source_short_chunk_save_version_read_world_entities_state_input.mapping_size', 'source_short_chunk_save_version_read_world_entities_state_input.throws_at', 'source_short_chunk_save_version_read_world_entities_state_input.error', 'source_short_chunk_save_version_read_world_entities_state_result.ops', 'source_short_chunk_save_version_read_world_entities_state_result.added', 'source_short_chunk_save_version_read_world_entities_state_result.count', 'source_short_chunk_save_version_read_world_entities_state_result.error', 'source_short_chunk_save_version_read_world_entities_state_result.completed']


class C08ShortChunkSaveVersionReadWorldEntitiesTests(unittest.TestCase):
    def test_c08_short_chunk_save_version_read_world_entities_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertEqual(ledger['N2880']['java_method'], 'ShortChunkSaveVersion.readWorldEntities(DataInput,Prov[])')
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2880']['source_symbols'])
        self.assertEqual(ledger['N2880']['godot_owner'], 'SourceSaveIOState.source_short_chunk_save_version_read_world_entities_state')
        self.assertEqual(ledger['N2880']['runtime_proof'], '/root/C08ShortChunkSaveVersionReadWorldEntitiesProof')
        for name in ['test_c08_short_chunk_save_version_read_world_entities_registration', 'test_all_c08_short_chunk_save_version_read_world_entities_input_evidence_is_exact', 'test_short_chunk_save_version_read_world_entities_state', 'test_reference_graph_and_actual_c08_short_chunk_save_version_read_world_entities']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2880']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_short_chunk_save_version_read_world_entities_state'))
        self.assertTrue(any('twin-register' in d and 'N2798' in d for d in ledger['N2880']['deferred_exprs']))

    def test_all_c08_short_chunk_save_version_read_world_entities_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_short_chunk_save_version_read_world_entities_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/versions/ShortChunkSaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2880']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)
        # twin-register: lines already owned by N2798/N2778/N2821 are not re-claimed
        for owned in ['    public void readWorldEntities(DataInput stream, Prov[] mapping) throws IOException{', '        int amount = stream.readInt();', '        for(int j = 0; j < amount; j++){', '            readLegacyShortChunk(stream, (in, len) -> {', '                int typeid = in.ub();', '                if(mapping[typeid] == null){', '                    in.skip(len - 1);', '                int id = in.i();', '                Entityc entity = (Entityc)mapping[typeid].get();', '                EntityGroup.checkNextId(id);', '                entity.id(id);', '                entity.read(in);', '        Groups.all.each(Entityc::afterReadAll);']:
            with self.subTest(owned=owned):
                self.assertNotIn(owned, ledger['N2880']['exact_exprs'])

    def test_short_chunk_save_version_read_world_entities_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_legacy_save_version_read_map_state('), state_text.index('static func source_short_chunk_save_version_read_world_entities_state('))
        self.assertLess(state_text.index('static func source_short_chunk_save_version_read_world_entities_state('), state_text.index('static func source_short_chunk_save_version_read_map_state('))
        self.assertIn('static func source_short_chunk_save_version_read_world_entities_state(amount: int, entries: Array, mapping_size: int, throws_at: String, error: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_short_chunk_save_version_read_world_entities(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ShortChunkSaveVersionReadWorldEntitiesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SHORT_CHUNK_SAVE_VERSION_READ_WORLD_ENTITIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
