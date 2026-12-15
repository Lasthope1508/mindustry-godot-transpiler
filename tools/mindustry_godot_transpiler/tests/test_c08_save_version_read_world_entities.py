import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionReadWorldEntitiesProof.gd'

PROOF_KEYS = ['amount_first', 'unmapped_skipped', 'mapped_entity_added', 'duplicate_warns_reassigns', 'reassign_next_id', 'after_read_all_last', 'negative_amount_noop', 'check_next_id_before_read']

EXPECTED_EXPRS = ['    public void readWorldEntities(DataInput stream, Prov[] mapping) throws IOException{', '        IntSet used = new IntSet();', '        Seq<Entityc> reassign = new Seq<>();', '        for(int j = 0; j < amount; j++){', '            readChunkReads(stream, (in, len) -> {', '                int typeid = in.ub();', '                if(mapping[typeid] == null){', '                    in.skip(len - 1);', '                int id = in.i();', '                Entityc entity = (Entityc)mapping[typeid].get();', '                EntityGroup.checkNextId(id);', '                entity.id(id);', '                entity.read(in);', '                if(used.add(id)){', '                    Log.warn("Duplicate entity ID in save: @ (@)", id, entity);', '                    reassign.add(entity);', '            ent.id(EntityGroup.nextId());', '        Groups.all.each(Entityc::afterReadAll);']

INPUT_SYMBOLS = ['source_save_version_read_world_entities_state_input.amount', 'source_save_version_read_world_entities_state_input.entries', 'source_save_version_read_world_entities_state_input.next_ids', 'source_save_version_read_world_entities_state_result.ops', 'source_save_version_read_world_entities_state_result.added', 'source_save_version_read_world_entities_state_result.used_ids', 'source_save_version_read_world_entities_state_result.reassigned', 'source_save_version_read_world_entities_state_result.count']


class C08SaveVersionReadWorldEntitiesTests(unittest.TestCase):
    def test_c08_save_version_read_world_entities_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.readWorldEntities(DataInput, Prov[])', ledger['N2798']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2798']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_read_world_entities_state', ledger['N2798']['godot_owner'])
        self.assertIn('/root/C08SaveVersionReadWorldEntitiesProof', ledger['N2798']['runtime_proof'])
        for name in ['test_c08_save_version_read_world_entities_registration', 'test_all_c08_save_version_read_world_entities_input_evidence_is_exact', 'test_save_version_read_world_entities_state', 'test_reference_graph_and_actual_c08_save_version_read_world_entities']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2798']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_world_entities_state'))
        self.assertTrue(ledger['N2798']['deferred_exprs'])

    def test_all_c08_save_version_read_world_entities_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_world_entities_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2798']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_read_world_entities_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_version_read_world_entities_state(', state)
        self.assertLess(state.index('static func source_save_version_read_team_blocks_state('), state.index('static func source_save_version_read_world_entities_state('))
        self.assertLess(state.index('static func source_save_version_read_world_entities_state('), state.index('static func source_save_version_read_entity_mapping_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_read_world_entities(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionReadWorldEntitiesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_READ_WORLD_ENTITIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
