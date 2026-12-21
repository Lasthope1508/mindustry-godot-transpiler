import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceJsonIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08JsonIOSerializerSectorWriteProof.gd'

PROOF_KEYS = ['planet_dash_id', 'op_shape', 'completed', 'zero_id', 'negative_id', 'null_object_throws', 'null_planet_throws', 'hyphen_name_kept']

EXPECTED_EXPRS = ['            public void write(Json json, Sector object, Class knownType){', '                json.writeValue(object.planet.name + "-" + object.id);']

INPUT_SYMBOLS = ['source_json_io_serializer_sector_write_state_input.object_present', 'source_json_io_serializer_sector_write_state_input.planet_present', 'source_json_io_serializer_sector_write_state_input.planet_name', 'source_json_io_serializer_sector_write_state_input.sector_id', 'source_json_io_serializer_sector_write_state_input.known_type', 'source_json_io_serializer_sector_write_state_result.ops', 'source_json_io_serializer_sector_write_state_result.written', 'source_json_io_serializer_sector_write_state_result.error', 'source_json_io_serializer_sector_write_state_result.completed']


class C08JsonIoSerializerSectorWriteTests(unittest.TestCase):
    def test_c08_json_io_serializer_sector_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('JsonIO.write(Json,Sector,Class)', ledger['N2862']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2862']['source_symbols'])
        self.assertIn('SourceJsonIOState.source_json_io_serializer_sector_write_state', ledger['N2862']['godot_owner'])
        self.assertIn('/root/C08JsonIOSerializerSectorWriteProof', ledger['N2862']['runtime_proof'])
        for name in ['test_c08_json_io_serializer_sector_write_registration', 'test_all_c08_json_io_serializer_sector_write_input_evidence_is_exact', 'test_json_io_serializer_sector_write_state', 'test_reference_graph_and_actual_c08_json_io_serializer_sector_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2862']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceJsonIOState.source_json_io_serializer_sector_write_state'))
        self.assertTrue(ledger['N2862']['deferred_exprs'])

    def test_all_c08_json_io_serializer_sector_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceJsonIOState.source_json_io_serializer_sector_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/JsonIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2862']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_json_io_serializer_sector_write_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_json_io_serializer_color_write_state('), state_text.index('static func source_json_io_serializer_sector_write_state('))
        self.assertLess(state_text.index('static func source_json_io_serializer_sector_write_state('), state_text.index('static func source_json_io_serializer_sector_preset_write_state('))
        self.assertIn('static func source_json_io_serializer_sector_write_state(object_present: bool, planet_present: bool, planet_name: Variant, sector_id: int, known_type: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_json_io_serializer_sector_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08JsonIOSerializerSectorWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_JSON_IO_SERIALIZER_SECTOR_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
