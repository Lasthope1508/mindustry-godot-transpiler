import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOWriteControllerProof.gd'

PROOF_KEYS = ['type_io_write_controller_case_a', 'type_io_write_controller_case_b', 'type_io_write_controller_case_c', 'type_io_write_controller_case_d', 'type_io_write_controller_envelope', 'type_io_write_controller_deterministic', 'type_io_write_controller_stateless', 'type_io_write_controller_case_e']

EXPECTED_EXPRS = ['    public static void writeController(Writes write, UnitController control){', '        if(control instanceof Player p){', '            write.b(0);', '            write.i(p.id);', '        }else if(control instanceof LogicAI logic && logic.controller != null){', '            write.b(3);', '            write.i(logic.controller.pos());', '        }else if(control instanceof CommandAI ai){', '            write.b(9);', '            write.bool(ai.attackTarget != null);', '            write.bool(ai.targetPos != null);', '            write.b(ai.command == null ? -1 : ai.command.id);', '            write.b(ai.commandQueue.size);', '            int count = content.unitStances().count(ai::hasStance);', '            write.b(count);', '                    writeStance(write, stance);', '        }else if(control instanceof AssemblerAI){  //hate', '            write.b(5);', '            write.b(2);', 'public class TypeIO{']

INPUT_SYMBOLS = ['source_type_io_write_controller_state_input.kind', 'source_type_io_write_controller_state_input.player_id', 'source_type_io_write_controller_state_input.logic_controller_is_null', 'source_type_io_write_controller_state_input.logic_controller_pos', 'source_type_io_write_controller_state_input.attack_target_is_null', 'source_type_io_write_controller_state_input.target_pos_is_null', 'source_type_io_write_controller_state_input.target_x', 'source_type_io_write_controller_state_input.target_y', 'source_type_io_write_controller_state_input.attack_is_building', 'source_type_io_write_controller_state_input.attack_pos', 'source_type_io_write_controller_state_input.attack_unit_id', 'source_type_io_write_controller_state_input.command_is_null', 'source_type_io_write_controller_state_input.command_id', 'source_type_io_write_controller_state_input.command_queue', 'source_type_io_write_controller_state_input.stance_ids', 'source_type_io_write_controller_state_result.ops']


class C08TypeIoWriteControllerTests(unittest.TestCase):
    def test_c08_type_io_write_controller_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.writeController(Writes, UnitController)', ledger['N2714']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2714']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_write_controller_state', ledger['N2714']['godot_owner'])
        self.assertIn('/root/C08TypeIOWriteControllerProof', ledger['N2714']['runtime_proof'])
        for name in ['test_c08_type_io_write_controller_registration', 'test_all_c08_type_io_write_controller_input_evidence_is_exact', 'test_type_io_write_controller_state', 'test_reference_graph_and_actual_c08_type_io_write_controller']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2714']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_controller_state'))
        self.assertTrue(ledger['N2714']['deferred_exprs'])

    def test_all_c08_type_io_write_controller_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_controller_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2714']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_write_controller_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_type_io_valid_client_plan_config_state('), state_text.index('static func source_type_io_write_controller_state('))
        self.assertLess(state_text.index('static func source_type_io_write_controller_state('), state_text.index('static func source_type_io_write_kick_state('))
        self.assertIn('static func source_type_io_write_controller_state(kind: String, player_id: int, logic_controller_is_null: bool, logic_controller_pos: int, attack_target_is_null: bool, target_pos_is_null: bool, target_x: float, target_y: float, attack_is_building: bool, attack_pos: int, attack_unit_id: int, command_is_null: bool, command_id: int, command_queue: Array, stance_ids: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_write_controller(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOWriteControllerProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_WRITE_CONTROLLER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
