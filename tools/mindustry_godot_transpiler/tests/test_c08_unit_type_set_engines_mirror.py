import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeSetEnginesMirrorProof.gd'

PROOF_KEYS = ['unit_type_set_engines_mirror_pair_appended', 'unit_type_set_engines_mirror_base_aliased', 'unit_type_set_engines_mirror_copy_distinct', 'unit_type_set_engines_mirror_x_negated', 'unit_type_set_engines_mirror_x_neg_zero_sign', 'unit_type_set_engines_mirror_rotation_mirror', 'unit_type_set_engines_mirror_rotation_wrap', 'unit_type_set_engines_mirror_existing_prefix_kept']

EXPECTED_EXPRS = ['    public void setEnginesMirror(UnitEngine... array){', '        for(var base : array){', '            engines.add(base);', '            var engine = base.copy();', '            engine.x *= -1;', '            engine.rotation = 180f - engine.rotation;', '            if(engine.rotation < 0) engine.rotation += 360f;', '            engines.add(engine);', 'public class UnitType extends UnlockableContent implements Senseable{']

INPUT_SYMBOLS = ['source_unit_type_set_engines_mirror_input.engines', 'source_unit_type_set_engines_mirror_input.array', 'source_unit_type_set_engines_mirror_result.engines']


class C08UnitTypeSetEnginesMirrorTests(unittest.TestCase):
    def test_c08_unit_type_set_engines_mirror_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.setEnginesMirror(UnitEngine...)', ledger['N2687']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2687']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_set_engines_mirror_state', ledger['N2687']['godot_owner'])
        self.assertIn('/root/C08UnitTypeSetEnginesMirrorProof', ledger['N2687']['runtime_proof'])
        for name in ['test_c08_unit_type_set_engines_mirror_registration', 'test_all_c08_unit_type_set_engines_mirror_input_evidence_is_exact', 'test_unit_type_set_engines_mirror_state', 'test_reference_graph_and_actual_c08_unit_type_set_engines_mirror']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2687']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_set_engines_mirror_state'))
        self.assertTrue(ledger['N2687']['deferred_exprs'])

    def test_all_c08_unit_type_set_engines_mirror_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_set_engines_mirror_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2687']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_set_engines_mirror_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_unit_type_sense_state('), state_text.index('static func source_unit_type_set_engines_mirror_state('))
        self.assertLess(state_text.index('static func source_unit_type_set_engines_mirror_state('), state_text.index('static func source_unit_engine_copy_state('))
        self.assertIn('static func source_unit_type_set_engines_mirror_state(engines: Array, array: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_set_engines_mirror(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeSetEnginesMirrorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_SET_ENGINES_MIRROR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
