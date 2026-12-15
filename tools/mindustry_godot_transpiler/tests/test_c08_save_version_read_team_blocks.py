import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSaveIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SaveVersionReadTeamBlocksProof.gd'

PROOF_KEYS = ['team_count_first', 'team_id_wrapped', 'capacity_capped', 'shorts_and_object_ops', 'duplicate_position_skipped', 'first_plan_wins', 'negative_blocks_noop', 'order_preserved']

EXPECTED_EXPRS = ['    public void readTeamBlocks(DataInput stream) throws IOException{', '        int teamc = stream.readInt();', '        var reads = new Reads(stream);', '            Team team = Team.get(stream.readInt());', '            data.plans.ensureCapacity(Math.min(blocks, 1000));', '                short x = stream.readShort(), y = stream.readShort(), rot = stream.readShort(), bid = stream.readShort();', '                var obj = TypeIO.readObject(reads);', '                if(set.add(Point2.pack(x, y))){', '                    data.plans.addLast(new BlockPlan(x, y, rot, content.block(bid), obj));']

INPUT_SYMBOLS = ['source_save_version_read_team_blocks_state_input.teams', 'source_save_version_read_team_blocks_state_result.ops', 'source_save_version_read_team_blocks_state_result.teams', 'source_save_version_read_team_blocks_state_result.count']


class C08SaveVersionReadTeamBlocksTests(unittest.TestCase):
    def test_c08_save_version_read_team_blocks_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SaveVersion.readTeamBlocks(DataInput)', ledger['N2798']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2798']['source_symbols'])
        self.assertIn('SourceSaveIOState.source_save_version_read_team_blocks_state', ledger['N2798']['godot_owner'])
        self.assertIn('/root/C08SaveVersionReadTeamBlocksProof', ledger['N2798']['runtime_proof'])
        for name in ['test_c08_save_version_read_team_blocks_registration', 'test_all_c08_save_version_read_team_blocks_input_evidence_is_exact', 'test_save_version_read_team_blocks_state', 'test_reference_graph_and_actual_c08_save_version_read_team_blocks']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2798']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_team_blocks_state'))
        self.assertTrue(ledger['N2798']['deferred_exprs'])

    def test_all_c08_save_version_read_team_blocks_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSaveIOState.source_save_version_read_team_blocks_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/SaveVersion.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2798']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_save_version_read_team_blocks_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_save_version_read_team_blocks_state(', state)
        self.assertLess(state.index('static func source_save_version_read_markers_state('), state.index('static func source_save_version_read_team_blocks_state('))
        self.assertLess(state.index('static func source_save_version_read_team_blocks_state('), state.index('static func source_save_version_read_world_entities_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_save_version_read_team_blocks(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SaveVersionReadTeamBlocksProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SAVE_VERSION_READ_TEAM_BLOCKS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
