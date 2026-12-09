import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadStatusProof.gd'

PROOF_KEYS = ['status_effect_is_name', 'status_time_is_time', 'status_non_dynamic_defaults', 'status_dynamic_flag_applies', 'status_dynamic_flag_absent_defaults', 'status_returns_nine_key_envelope', 'status_deterministic', 'status_stateless_across_calls']

EXPECTED_EXPRS = ['    public static StatusEntry readStatus(Reads read){', '        short id = read.s();', '        float time = read.f();', '            if((flags & (1 << 0)) != 0) result.damageMultiplier = read.f();', '        return result;', 'public class TypeIO{']


class C08TypeIoReadStatusTests(unittest.TestCase):
    def test_c08_type_io_read_status_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readStatus(Reads) (TypeIO.java:944-964)
        # is one of the six bundled TypeIO composite
        # decodes of N2653 (batch C8-35 SLOT-B2, Tier B).
        # Frame: the GD function receives the resolved
        # status name (the A1 readContent callee), the
        # time, the dynamic flag, the flags byte, and
        # the seven multiplier values the stream would
        # have produced in flag order, all precomputed
        # -- there is no stream in GD. GD applies a
        # multiplier only when the effect is dynamic
        # AND its flag bit is set; otherwise the
        # StatusEntry default (1.0, armor -1.0).
        self.assertIn(
            'TypeIO.readStatus(Reads)',
            ledger['N2653']['java_method'],
        )
        for symbol_name in ['source_type_io_read_status_state_input.effect_name', 'source_type_io_read_status_state_input.time', 'source_type_io_read_status_state_input.dynamic', 'source_type_io_read_status_state_input.flags', 'source_type_io_read_status_state_input.damage_multiplier', 'source_type_io_read_status_state_input.health_multiplier', 'source_type_io_read_status_state_input.speed_multiplier', 'source_type_io_read_status_state_input.reload_multiplier', 'source_type_io_read_status_state_input.build_speed_multiplier', 'source_type_io_read_status_state_input.drag_multiplier', 'source_type_io_read_status_state_input.armor_override', 'source_type_io_read_status_state_result.effect', 'source_type_io_read_status_state_result.time', 'source_type_io_read_status_state_result.damage_multiplier', 'source_type_io_read_status_state_result.health_multiplier', 'source_type_io_read_status_state_result.speed_multiplier', 'source_type_io_read_status_state_result.reload_multiplier', 'source_type_io_read_status_state_result.build_speed_multiplier', 'source_type_io_read_status_state_result.drag_multiplier', 'source_type_io_read_status_state_result.armor_override']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2653']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_status_state',
            ledger['N2653']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadStatusProof',
            ledger['N2653']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_status_registration', 'test_all_c08_type_io_read_status_input_evidence_is_exact', 'test_type_io_read_status_state', 'test_reference_graph_and_actual_c08_type_io_read_status']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2653']['tests'])
        for symbol_name in ['source_type_io_read_status_state_input.effect_name', 'source_type_io_read_status_state_input.time', 'source_type_io_read_status_state_input.dynamic', 'source_type_io_read_status_state_input.flags', 'source_type_io_read_status_state_input.damage_multiplier', 'source_type_io_read_status_state_input.health_multiplier', 'source_type_io_read_status_state_input.speed_multiplier', 'source_type_io_read_status_state_input.reload_multiplier', 'source_type_io_read_status_state_input.build_speed_multiplier', 'source_type_io_read_status_state_input.drag_multiplier', 'source_type_io_read_status_state_input.armor_override', 'source_type_io_read_status_state_result.effect', 'source_type_io_read_status_state_result.time', 'source_type_io_read_status_state_result.damage_multiplier', 'source_type_io_read_status_state_result.health_multiplier', 'source_type_io_read_status_state_result.speed_multiplier', 'source_type_io_read_status_state_result.reload_multiplier', 'source_type_io_read_status_state_result.build_speed_multiplier', 'source_type_io_read_status_state_result.drag_multiplier', 'source_type_io_read_status_state_result.armor_override']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_status_state'))
        self.assertTrue(ledger['N2653']['deferred_exprs'])

    def test_all_c08_type_io_read_status_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_status_state_input.effect_name', 'source_type_io_read_status_state_input.time', 'source_type_io_read_status_state_input.dynamic', 'source_type_io_read_status_state_input.flags', 'source_type_io_read_status_state_input.damage_multiplier', 'source_type_io_read_status_state_input.health_multiplier', 'source_type_io_read_status_state_input.speed_multiplier', 'source_type_io_read_status_state_input.reload_multiplier', 'source_type_io_read_status_state_input.build_speed_multiplier', 'source_type_io_read_status_state_input.drag_multiplier', 'source_type_io_read_status_state_input.armor_override', 'source_type_io_read_status_state_result.effect', 'source_type_io_read_status_state_result.time', 'source_type_io_read_status_state_result.damage_multiplier', 'source_type_io_read_status_state_result.health_multiplier', 'source_type_io_read_status_state_result.speed_multiplier', 'source_type_io_read_status_state_result.reload_multiplier', 'source_type_io_read_status_state_result.build_speed_multiplier', 'source_type_io_read_status_state_result.drag_multiplier', 'source_type_io_read_status_state_result.armor_override']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_status_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2653']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_status_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readStatus(Reads) (TypeIO.java:944-964):
        # the GD function follows the frame of the
        # C8-30 SLOT-B2 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (913 readVec2 -> 944 readStatus
        # -> 971 readItems).
        self.assertIn('static func source_type_io_read_status_state(effect_name: Variant, time: float, dynamic: bool, flags: int, damage_multiplier: float, health_multiplier: float, speed_multiplier: float, reload_multiplier: float, build_speed_multiplier: float, drag_multiplier: float, armor_override: float) -> Dictionary:', type_io_state)
        self.assertIn('"effect": effect_name', type_io_state)
        self.assertIn('"armor_override": armor_override if dynamic and (flags & 64) != 0 else -1.0', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_vec2_state'), type_io_state.index('static func source_type_io_read_status_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_status_state'), type_io_state.index('static func source_type_io_read_items_item_stack_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_status(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadStatusProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_STATUS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
