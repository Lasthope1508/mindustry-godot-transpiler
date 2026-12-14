import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionWriteTeamBlocksProof.gd'

PROOF_KEYS = ['sharded_appended', 'sharded_not_duplicated', 'count_first', 'team_order', 'plan_shorts', 'config_write_object', 'empty_plans', 'input_not_mutated']

EXPECTED_EXPRS = ['    public void writeTeamBlocks(DataOutput stream) throws IOException{', '        //write team data with entities.', '        Seq<TeamData> data = state.teams.getActive().copy();', '        if(!data.contains(Team.sharded.data())) data.add(Team.sharded.data());', '        Writes writes = new Writes(stream);', '        stream.writeInt(data.size);', '        for(TeamData team : data){', '            stream.writeInt(team.team.id);', '            stream.writeInt(team.plans.size);', '            for(BlockPlan block : team.plans){', '                stream.writeShort(block.x);', '                stream.writeShort(block.y);', '                stream.writeShort(block.rotation);', '                stream.writeShort(block.block.id);', '                TypeIO.writeObject(writes, block.config);']

INPUT_SYMBOLS = ['source_save_version_write_team_blocks_state_input.active_teams', 'source_save_version_write_team_blocks_state_input.sharded_team', 'source_save_version_write_team_blocks_state_result.ops', 'source_save_version_write_team_blocks_state_result.team_ids', 'source_save_version_write_team_blocks_state_result.count']


class C08SaveVersionWriteTeamBlocksTests(unittest.TestCase):
    def test_c08_save_version_write_team_blocks_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.writeTeamBlocks(DataOutput)', ledger['N2779']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2779']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_write_team_blocks_state', ledger['N2779']['godot_owner'])
        self.assertIn('/root/C08SaveVersionWriteTeamBlocksProof', ledger['N2779']['runtime_proof'])
        for name in ['test_c08_save_version_write_team_blocks_registration', 'test_all_c08_save_version_write_team_blocks_input_evidence_is_exact', 'test_save_version_write_team_blocks_state', 'test_reference_graph_and_actual_c08_save_version_write_team_blocks']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2779']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_version_write_team_blocks_state'))
        self.assertTrue(ledger['N2779']['deferred_exprs'])

    def test_all_c08_save_version_write_team_blocks_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_write_team_blocks_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2779']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_write_team_blocks_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_version_write_team_blocks_state(', state)
        self.assertLess(state.index('static func source_save_version_read_custom_chunks_state('), state.index('static func source_save_version_write_team_blocks_state('))
        self.assertLess(state.index('static func source_save_version_write_team_blocks_state('), state.index('static func source_save_version_write_world_entities_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_write_team_blocks(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionWriteTeamBlocksProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_WRITE_TEAM_BLOCKS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
