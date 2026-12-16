import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameLoopRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LogicUpdateEntitiesProof.gd'

PROOF_KEYS = ['ue_default_65_update', 'ue_61_update', 'ue_60_fixed', 'ue_negative_fixed', 'ue_ops_order', 'ue_building_begin_twice', 'ue_collide_before_entity_end', 'ue_physics_before_all']

EXPECTED_EXPRS = ['    protected void updateEntities(){', '        int timestep = Core.settings.getInt("buildingtimestep", 65);', '        PerfCounter.entityUpdate.begin();', '        Groups.updatePooling();', '        Groups.bullet.updatePhysics();', '        Groups.unit.updatePhysics();', '        Groups.all.update();', '        PerfCounter.buildingUpdate.begin();', '        if(timestep > 60){', '            Groups.build.update();', '            Groups.build.fixedUpdate(timestep);', '        Groups.bullet.collide();', '        PerfCounter.entityUpdate.end();']

INPUT_SYMBOLS = ['source_logic_update_entities_state_input.timestep', 'source_logic_update_entities_state_result.ops', 'source_logic_update_entities_state_result.build_mode', 'source_logic_update_entities_state_result.timestep']


class LogicUpdateEntitiesTests(unittest.TestCase):
    def test_c08_logic_update_entities_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Logic.updateEntities()', ledger['N2813']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2813']['source_symbols'])
        self.assertIn('SourceGameLoopRuntimeState.source_logic_update_entities_state', ledger['N2813']['godot_owner'])
        self.assertIn('/root/C08LogicUpdateEntitiesProof', ledger['N2813']['runtime_proof'])
        for name in ['test_c08_logic_update_entities_registration', 'test_all_c08_logic_update_entities_input_evidence_is_exact', 'test_logic_update_entities_state', 'test_reference_graph_and_actual_c08_logic_update_entities']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2813']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_update_entities_state'))
        self.assertTrue(ledger['N2813']['deferred_exprs'])

    def test_all_c08_logic_update_entities_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_update_entities_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Logic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2813']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_logic_update_entities_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_logic_dispose_state('), state_text.index('static func source_logic_update_entities_state('))
        self.assertLess(state_text.index('static func source_logic_update_entities_state('), state_text.index('static func ready('))
        self.assertIn('static func source_logic_update_entities_state(timestep: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_logic_update_entities(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LogicUpdateEntitiesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOGIC_UPDATE_ENTITIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
