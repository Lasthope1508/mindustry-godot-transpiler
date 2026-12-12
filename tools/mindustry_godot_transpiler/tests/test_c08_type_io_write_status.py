import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOWriteStatusProof.gd'

PROOF_KEYS = ['type_io_write_status_case_a', 'type_io_write_status_case_b', 'type_io_write_status_case_c', 'type_io_write_status_case_d', 'type_io_write_status_envelope', 'type_io_write_status_deterministic', 'type_io_write_status_stateless', 'type_io_write_status_case_e']

EXPECTED_EXPRS = ['    public static void writeStatus(Writes write, StatusEntry entry){', '        write.s(entry.effect.id);', '        write.f(entry.time);', '        if(entry.effect.dynamic){', '            write.b(', '            (entry.damageMultiplier != 1f ?     (1 << 0) : 0) |', '            (entry.healthMultiplier != 1f ?     (1 << 1) : 0) |', '            (entry.speedMultiplier != 1f ?      (1 << 2) : 0) |', '            (entry.reloadMultiplier != 1f ?     (1 << 3) : 0) |', '            (entry.buildSpeedMultiplier != 1f ? (1 << 4) : 0) |', '            (entry.dragMultiplier != 1f ?       (1 << 5) : 0) |', '            (entry.armorOverride >= 0f ?        (1 << 6) : 0)', '            if(entry.damageMultiplier != 1f) write.f(entry.damageMultiplier);', '            if(entry.healthMultiplier != 1f) write.f(entry.healthMultiplier);', '            if(entry.speedMultiplier != 1f) write.f(entry.speedMultiplier);', '            if(entry.reloadMultiplier != 1f) write.f(entry.reloadMultiplier);', '            if(entry.buildSpeedMultiplier != 1f) write.f(entry.buildSpeedMultiplier);', '            if(entry.dragMultiplier != 1f) write.f(entry.dragMultiplier);', '            if(entry.armorOverride >= 0f) write.f(entry.armorOverride);', 'public class TypeIO{']

INPUT_SYMBOLS = ['source_type_io_write_status_state_input.is_null', 'source_type_io_write_status_state_input.effect_is_null', 'source_type_io_write_status_state_input.effect_id', 'source_type_io_write_status_state_input.time', 'source_type_io_write_status_state_input.dynamic', 'source_type_io_write_status_state_input.damage_multiplier', 'source_type_io_write_status_state_input.health_multiplier', 'source_type_io_write_status_state_input.speed_multiplier', 'source_type_io_write_status_state_input.reload_multiplier', 'source_type_io_write_status_state_input.build_speed_multiplier', 'source_type_io_write_status_state_input.drag_multiplier', 'source_type_io_write_status_state_input.armor_override', 'source_type_io_write_status_state_result.ops', 'source_type_io_write_status_state_result.throws']


class C08TypeIoWriteStatusTests(unittest.TestCase):
    def test_c08_type_io_write_status_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.writeStatus(Writes, StatusEntry)', ledger['N2713']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2713']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_write_status_state', ledger['N2713']['godot_owner'])
        self.assertIn('/root/C08TypeIOWriteStatusProof', ledger['N2713']['runtime_proof'])
        for name in ['test_c08_type_io_write_status_registration', 'test_all_c08_type_io_write_status_input_evidence_is_exact', 'test_type_io_write_status_state', 'test_reference_graph_and_actual_c08_type_io_write_status']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2713']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_status_state'))
        self.assertTrue(ledger['N2713']['deferred_exprs'])

    def test_all_c08_type_io_write_status_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_status_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2713']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_write_status_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_type_io_read_vec2_state('), state_text.index('static func source_type_io_write_status_state('))
        self.assertLess(state_text.index('static func source_type_io_write_status_state('), state_text.index('static func source_type_io_read_status_state('))
        self.assertIn('static func source_type_io_write_status_state(is_null: bool, effect_is_null: bool, effect_id: int, time: float, dynamic: bool, damage_multiplier: float, health_multiplier: float, speed_multiplier: float, reload_multiplier: float, build_speed_multiplier: float, drag_multiplier: float, armor_override: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_write_status(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOWriteStatusProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_WRITE_STATUS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
