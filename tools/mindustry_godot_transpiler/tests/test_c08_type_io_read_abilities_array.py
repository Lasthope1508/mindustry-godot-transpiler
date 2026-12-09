import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadAbilitiesArrayProof.gd'

PROOF_KEYS = ['abilities_realloc_is_empty_data', 'abilities_same_length_keeps_kind', 'abilities_data_is_set', 'abilities_empty_is_empty', 'abilities_returns_one_key_envelope', 'abilities_result_has_abilities_key', 'abilities_deterministic', 'abilities_stateless_across_calls']

EXPECTED_EXPRS = ['    public static Ability[] readAbilities(Reads read, Ability[] abilities){', '        byte len = read.b();', '        if(len != abilities.length){', '            abilities = new Ability[len];', '            for(int i = 0; i < len; i++) abilities[i] = new EmptyDataAbility();', '            float data = read.f();', '            if(abilities.length > i){', '                abilities[i].data = data;', '        return abilities;', 'public class TypeIO{']


class C08TypeIoReadAbilitiesArrayTests(unittest.TestCase):
    def test_c08_type_io_read_abilities_array_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readAbilities(Reads, Ability[])
        # (TypeIO.java:315-330) is one of the six
        # bundled TypeIO plan/mount decodes of N2654
        # (batch C8-35 SLOT-B3, Tier B). Frame: the GD
        # function receives the already-read byte length,
        # the precomputed ability array and the already-read
        # data floats -- there is no stream in GD. When the
        # length differs from the array size the result is
        # a fresh array of EmptyDataAbility entries (kind
        # "EmptyDataAbility"); otherwise the existing
        # entries keep their kind and only their data is
        # overwritten.
        self.assertIn(
            'TypeIO.readAbilities(Reads, Ability[])',
            ledger['N2654']['java_method'],
        )
        for symbol_name in ['source_type_io_read_abilities_array_state_input.length', 'source_type_io_read_abilities_array_state_input.abilities', 'source_type_io_read_abilities_array_state_input.data_values', 'source_type_io_read_abilities_array_state_result.abilities']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2654']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_abilities_array_state',
            ledger['N2654']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadAbilitiesArrayProof',
            ledger['N2654']['runtime_proof'],
        )
        for name in ['test_c08_type_io_read_abilities_array_registration', 'test_all_c08_type_io_read_abilities_array_input_evidence_is_exact', 'test_type_io_read_abilities_array_state', 'test_reference_graph_and_actual_c08_type_io_read_abilities_array']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2654']['tests'])
        for symbol_name in ['source_type_io_read_abilities_array_state_input.length', 'source_type_io_read_abilities_array_state_input.abilities', 'source_type_io_read_abilities_array_state_input.data_values', 'source_type_io_read_abilities_array_state_result.abilities']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_abilities_array_state'))
        self.assertTrue(ledger['N2654']['deferred_exprs'])

    def test_all_c08_type_io_read_abilities_array_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_type_io_read_abilities_array_state_input.length', 'source_type_io_read_abilities_array_state_input.abilities', 'source_type_io_read_abilities_array_state_input.data_values', 'source_type_io_read_abilities_array_state_result.abilities']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_abilities_array_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2654']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_abilities_array_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readAbilities(Reads, Ability[])
        # (TypeIO.java:315-330): the GD function follows
        # the frame of the C8-30 SLOT-B3 draft:
        # precomputed length + abilities + data floats
        # in, abilities envelope out. Function order in
        # the GD file follows the Java order (309
        # readMounts -> 315 readAbilities array -> 341
        # readAbilities).
        self.assertIn('static func source_type_io_read_abilities_array_state(length: int, abilities: Array, data_values: Array) -> Dictionary:', type_io_state)
        self.assertIn('result.append({"kind": "EmptyDataAbility", "data": data_values[i]})', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_mounts_state'), type_io_state.index('static func source_type_io_read_abilities_array_state'))
        self.assertLess(type_io_state.index('static func source_type_io_read_abilities_array_state'), type_io_state.index('static func source_type_io_read_abilities_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_abilities_array(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadAbilitiesArrayProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_ABILITIES_ARRAY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
