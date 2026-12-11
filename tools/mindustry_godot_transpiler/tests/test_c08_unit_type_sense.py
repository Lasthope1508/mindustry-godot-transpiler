import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeSenseProof.gd'

PROOF_KEYS = ['unit_type_sense_health', 'unit_type_sense_armor', 'unit_type_sense_range', 'unit_type_sense_size', 'unit_type_sense_item_capacity', 'unit_type_sense_speed', 'unit_type_sense_payload_capacity', 'unit_type_sense_id_and_default_nan']

EXPECTED_EXPRS = ['    public double sense(LAccess sensor){', '        return switch(sensor){', '            case health, maxHealth -> health;', '            case armor -> armor;', '            case range -> World.conv(maxRange);', '            case size -> hitSize / tilesize;', '            case itemCapacity -> itemCapacity;', '            case speed -> speed * 60f / tilesize;', '            case payloadCapacity -> sample instanceof Payloadc ? payloadCapacity / tilePayload : 0f;', '            case id -> getLogicId();', '            default -> Double.NaN;', 'public class UnitType extends UnlockableContent implements Senseable{']

INPUT_SYMBOLS = ['source_unit_type_sense_input.sensor', 'source_unit_type_sense_input.health', 'source_unit_type_sense_input.armor', 'source_unit_type_sense_input.max_range_tiles', 'source_unit_type_sense_input.hit_size', 'source_unit_type_sense_input.tilesize', 'source_unit_type_sense_input.item_capacity', 'source_unit_type_sense_input.speed', 'source_unit_type_sense_input.sample_is_payloadc', 'source_unit_type_sense_input.payload_capacity', 'source_unit_type_sense_input.tile_payload', 'source_unit_type_sense_input.logic_id', 'source_unit_type_sense_result.sense']


class C08UnitTypeSenseTests(unittest.TestCase):
    def test_c08_unit_type_sense_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.sense(LAccess)', ledger['N2674']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2674']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_sense_state', ledger['N2674']['godot_owner'])
        self.assertIn('/root/C08UnitTypeSenseProof', ledger['N2674']['runtime_proof'])
        for name in ['test_c08_unit_type_sense_registration', 'test_all_c08_unit_type_sense_input_evidence_is_exact', 'test_unit_type_sense_state', 'test_reference_graph_and_actual_c08_unit_type_sense']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2674']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_sense_state'))
        self.assertTrue(ledger['N2674']['deferred_exprs'])

    def test_all_c08_unit_type_sense_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_sense_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2674']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_sense_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_unit_type_research_requirements_state'), state_text.index('static func source_unit_type_sense_state'))
        self.assertLess(state_text.index('static func source_unit_type_sense_state'), state_text.index('static func source_unit_engine_copy_state'))
        self.assertIn('static func source_unit_type_sense_state(sensor: String, health: float, armor: float, max_range_tiles: float, hit_size: float, tilesize: float, item_capacity: int, speed: float, sample_is_payloadc: bool, payload_capacity: float, tile_payload: float, logic_id: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_sense(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeSenseProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_SENSE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
