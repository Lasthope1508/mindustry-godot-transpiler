import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadControllerProof.gd'

PROOF_KEYS = ['type_io_read_controller_case_a', 'type_io_read_controller_case_b', 'type_io_read_controller_case_c', 'type_io_read_controller_case_d', 'type_io_read_controller_envelope', 'type_io_read_controller_deterministic', 'type_io_read_controller_stateless', 'type_io_read_controller_case_e']

EXPECTED_EXPRS = ['    public static UnitController readController(Reads read, UnitController prev){', '        byte type = read.b();', '            Player player = Groups.player.getByID(id);', '            if(player == null) return prev;', '            if(prev instanceof LogicAI pai){', '                out.controlTimer = LogicAI.logicControlTimeout;', '            CommandAI ai = prev instanceof CommandAI pai ? pai : new CommandAI();', '            boolean hasAttack = read.bool(), hasPos = read.bool();', '                ai.targetPos.set(read.f(), read.f());', '            ai.setupLastPos();', '            ai.readAttackTarget = -1;', '                    ai.attackTarget = world.build(read.i());', '                    ai.attackTarget = Groups.unit.getByID(ai.readAttackTarget = read.i());', '                ai.command = id < 0 ? null : content.unitCommand(id);', '                if(ai.command == null) ai.command = UnitCommand.moveCommand;', '                ai.commandQueue.clear();', '                int length = read.ub();', '                    int commandType = read.b();', '                            if(build != null) ai.commandQueue.add(build);', '                            if(unit != null) ai.commandQueue.add(unit);', '                            ai.commandQueue.add(new Vec2(read.f(), read.f()));', '                ai.setStance(readStance(read));', '                int stances = read.ub();', '            return prev instanceof AssemblerAI ? prev : new AssemblerAI();', '            return (!(prev instanceof AIController) || (prev instanceof LogicAI)) ? new GroundAI() : prev;', 'public class TypeIO{']

INPUT_SYMBOLS = ['source_type_io_read_controller_state_input.type_byte', 'source_type_io_read_controller_state_input.prev_kind', 'source_type_io_read_controller_state_input.id_or_pos', 'source_type_io_read_controller_state_input.player', 'source_type_io_read_controller_state_input.building', 'source_type_io_read_controller_state_input.has_attack', 'source_type_io_read_controller_state_input.has_pos', 'source_type_io_read_controller_state_input.prev_target_pos_is_null', 'source_type_io_read_controller_state_input.target_x', 'source_type_io_read_controller_state_input.target_y', 'source_type_io_read_controller_state_input.attack_entity_type', 'source_type_io_read_controller_state_input.attack_id_or_pos', 'source_type_io_read_controller_state_input.attack_building', 'source_type_io_read_controller_state_input.attack_unit', 'source_type_io_read_controller_state_input.command_id_byte', 'source_type_io_read_controller_state_input.command_name', 'source_type_io_read_controller_state_input.queue_length', 'source_type_io_read_controller_state_input.queue_entries', 'source_type_io_read_controller_state_input.stance_count', 'source_type_io_read_controller_state_input.stance_ids', 'source_type_io_read_controller_state_result.ops', 'source_type_io_read_controller_state_result.result_kind', 'source_type_io_read_controller_state_result.result_is_prev', 'source_type_io_read_controller_state_result.controller', 'source_type_io_read_controller_state_result.control_timer', 'source_type_io_read_controller_state_result.control_timer_set', 'source_type_io_read_controller_state_result.target_pos', 'source_type_io_read_controller_state_result.target_pos_created', 'source_type_io_read_controller_state_result.setup_last_pos', 'source_type_io_read_controller_state_result.read_attack_target', 'source_type_io_read_controller_state_result.attack_target', 'source_type_io_read_controller_state_result.command', 'source_type_io_read_controller_state_result.command_changed', 'source_type_io_read_controller_state_result.command_lookup_checked', 'source_type_io_read_controller_state_result.command_queue', 'source_type_io_read_controller_state_result.queue_cleared', 'source_type_io_read_controller_state_result.stances', 'source_type_io_read_controller_state_result.stances_changed', 'source_type_io_read_controller_state_result.player_lookup_checked', 'source_type_io_read_controller_state_result.building_checked', 'source_type_io_read_controller_state_result.throws']


class C08TypeIoReadControllerTests(unittest.TestCase):
    def test_c08_type_io_read_controller_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.readController(Reads, UnitController)', ledger['N2849']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2849']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_read_controller_state', ledger['N2849']['godot_owner'])
        self.assertIn('/root/C08TypeIOReadControllerProof', ledger['N2849']['runtime_proof'])
        for name in ['test_c08_type_io_read_controller_registration', 'test_all_c08_type_io_read_controller_input_evidence_is_exact', 'test_type_io_read_controller_state', 'test_reference_graph_and_actual_c08_type_io_read_controller']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2849']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_controller_state'))
        self.assertTrue(ledger['N2849']['deferred_exprs'])

    def test_all_c08_type_io_read_controller_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_controller_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2849']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_controller_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_type_io_read_controller_state(type_byte: int, prev_kind: String, id_or_pos: int, player: Variant, building: Variant, has_attack: bool, has_pos: bool, prev_target_pos_is_null: bool, target_x: float, target_y: float, attack_entity_type: int, attack_id_or_pos: int, attack_building: Variant, attack_unit: Variant, command_id_byte: int, command_name: Variant, queue_length: int, queue_entries: Array, stance_count: int, stance_ids: Array) -> Dictionary:', state)
        self.assertLess(state.index('static func source_type_io_write_controller_state('), state.index('static func source_type_io_read_controller_state('))
        self.assertLess(state.index('static func source_type_io_read_controller_state('), state.index('static func source_type_io_write_kick_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_controller(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadControllerProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_CONTROLLER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
