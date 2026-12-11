"""Selected source Double/Float construction, equals and reference transport."""
import importlib.util
import hashlib
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import unittest

# Repository root for the actual selected reference tests.
ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / 'godot-mindustry'
FLAGS = {
    'double_fresh_identity', 'float_fresh_identity', 'double_exact_finite_bits',
    'double_all_nan_equal', 'double_signed_zero_distinct', 'double_infinity_sign',
    'double_adjacent_subnormal_distinct', 'float_all_nan_equal',
    'float_signed_zero_distinct', 'float_float_descriptor', 'float_double_descriptor',
    'float_double_ties_even_lower', 'float_double_ties_even_upper',
    'float_double_underflow_positive_zero', 'float_double_underflow_negative_zero',
    'float_double_min_subnormal', 'float_double_overflow_infinity',
    'cross_type_both_directions_false', 'null_argument_false',
    'uninitialized_exact_script_refused', 'repeat_construction_refused',
    'unsupported_primitive_refused', 'host_final_subclass_refused',
    'admitted_values_survive_lvar_transport',
    'all_21_vector_results', 'base_object_cross_type_false',
    'constructor_host_arity_type_descriptor_refused',
    'non_binary32_float_route_refused', 'null_receiver_precedence',
    'payload_copy_cannot_mutate_value', 'uninitialized_argument_refused',
    'unknown_reference_refused_both_positions', 'vector_census_21',
}


class JavaBoxedFloatReferenceTests(unittest.TestCase):
    def compiler(self):
        self.assertIsNotNone(importlib.util.find_spec('mindustry_port.boxed_float_references'),
                             'selected Double/Float source adapter compiler missing')
        from mindustry_port import boxed_float_references
        return boxed_float_references

    def test_actual_resources_match_reviewed_source_authority(self):
        compiler = self.compiler()
        generated = compiler.render_adapters(PROJECT)
        self.assertEqual(set(generated), {
            'src/runtime/java_references/DoubleReference.gd',
            'src/runtime/java_references/FloatReference.gd',
        })
        for relative, text in generated.items():
            self.assertEqual((PROJECT / relative).read_text(encoding='utf8'), text)

    def test_overload_and_finality_authority_cannot_be_self_certified(self):
        compiler = self.compiler()
        # Compiler owns independent exact source/class/constructor/equals pins.
        # Mutating metadata and its recomputed hash cannot expand source scope.
        authority = compiler.source_authority()
        self.assertEqual(authority['Float']['constructors'], ['(float)', '(double)'])
        self.assertEqual(authority['Double']['constructors'], ['(double)'])
        for name in ['Float', 'Double']:
            self.assertEqual(authority[name]['java_superclass'], 'java.lang.Number')
            self.assertTrue(authority[name]['final'])
            self.assertFalse(authority[name]['claims_full_number_implementation'])
        mutated = json.loads(json.dumps(authority))
        mutated['Float']['constructors'].append('(java.lang.String)')
        with self.assertRaisesRegex(ValueError, 'reviewed source authority'):
            compiler.validate_authority(mutated)
        mutated = json.loads(json.dumps(authority))
        mutated['Double']['java_superclass'] = 'java.lang.Object'
        with self.assertRaisesRegex(ValueError, 'reviewed source authority'):
            compiler.validate_authority(mutated)

    def test_compiler_selects_source_constructor_before_host_numeric_transport(self):
        compiler = self.compiler()
        for java_type, primitive in [('Float', 'float'), ('Float', 'double'), ('Double', 'double')]:
            expression = 'new java.lang.' + java_type + '(value)'
            expected = ('load("res://src/runtime/java_references/' + java_type + 'Reference.gd")'
                        '.allocate_selected("java.lang.' + java_type + '.<init>(' + primitive + ')", [value])')
            self.assertEqual(compiler.render_allocation_call(expression, {'value': primitive}), expected)
        for primitive in ['int', 'boolean', 'java.lang.String', 'unknown']:
            with self.assertRaises(ValueError):
                compiler.render_allocation_call('new java.lang.Float(value)', {'value': primitive})
        with self.assertRaises(ValueError):
            compiler.render_allocation_call('new java.lang.String(value)', {'value': 'double'})
        for name in ['Double', 'Float']:
            with self.subTest(anonymous_final_class=name):
                with self.assertRaises(ValueError):
                    compiler.render_allocation_call('new java.lang.' + name + '(value) {}', {'value': 'double'})

    def sandbox(self, directory):
        root = Path(directory)
        project = root / 'godot-mindustry'
        fixture = 'tools/mindustry_godot_transpiler/fixtures/jdk17_selected_float_references'
        shutil.copytree(ROOT / fixture, root / fixture)
        scalar_fixture = 'tools/mindustry_godot_transpiler/fixtures/jdk17_selected_scalar_references'
        shutil.copytree(ROOT / scalar_fixture, root / scalar_fixture)
        string_fixture = 'tools/mindustry_godot_transpiler/fixtures/jdk17_selected_string_reference'
        shutil.copytree(ROOT / string_fixture, root / string_fixture)
        shutil.copytree(PROJECT / 'src/runtime/java_references', project / 'src/runtime/java_references')
        for relative, text in self.compiler().render_adapters(PROJECT).items():
            target = project / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding='utf8')
        shutil.copyfile(PROJECT / 'src/runtime/JavaObjectReference.gd', project / 'src/runtime/JavaObjectReference.gd')
        return project

    def test_source_narrowing_mutant_and_recomputed_metadata_are_rejected(self):
        compiler = self.compiler()
        with tempfile.TemporaryDirectory() as temporary:
            project = self.sandbox(temporary)
            compiler.validate_runtime_adapters(project)
            source = Path(temporary) / 'tools/mindustry_godot_transpiler/fixtures/jdk17_selected_float_references/Float.java'
            text = source.read_text(encoding='utf8')
            self.assertEqual(text.count('this.value = (float)value;'), 1)
            mutated = text.replace('this.value = (float)value;', 'this.value = value;')
            source.write_text(mutated, encoding='utf8')
            supplied = compiler.source_authority()
            supplied['Float']['source_sha256'] = hashlib.sha256(mutated.encode()).hexdigest()
            with self.assertRaisesRegex(ValueError, 'reviewed source authority'):
                compiler.validate_authority(supplied)
            with self.assertRaisesRegex(ValueError, 'reviewed source authority'):
                compiler.render_adapters(project)

    def test_changed_adapter_cannot_self_enroll_with_recomputed_cohort_hash(self):
        compiler = self.compiler()
        from mindustry_port.object_reference_cohorts import render_equals_cohort
        with tempfile.TemporaryDirectory() as temporary:
            project = self.sandbox(temporary)
            compiler.validate_runtime_adapters(project)
            render_equals_cohort(project)
            path = project / 'src/runtime/java_references/DoubleReference.gd'
            text = path.read_text(encoding='utf8')
            needle = 'Completion.normal_value(_canonical_bits() == obj._canonical_bits())'
            self.assertEqual(text.count(needle), 1)
            path.write_text(text.replace(needle, 'Completion.normal_value(true)'), encoding='utf8')
            with self.assertRaisesRegex(ValueError, 'independently reviewed source adapter'):
                render_equals_cohort(project)

    def test_selected_source_state_and_admission_are_registered_without_credit(self):
        symbols = json.loads((PROJECT / 'src/generated/source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
        for name in ['Double', 'Float']:
            key = 'java_boxed_' + name.lower() + '_reference.generated_prerequisite'
            self.assertIn(key, symbols)
            record = symbols[key]
            self.assertEqual(record['source_method_credit'], 0)
            self.assertEqual(record['source_pin']['java_superclass'], 'java.lang.Number')
            self.assertTrue(record['source_pin']['final'])
            self.assertFalse(record['source_pin']['claims_full_number_implementation'])
            self.assertTrue({'_constructed', '_value', '_selected_descriptor'} <= set(record['generated_adapter_state']))

    def test_native_selected_construction_equals_and_transport(self):
        proof = 'tools/runtime_proofs/JavaBoxedFloatReferencesProof.gd'
        self.assertTrue((PROJECT / proof).is_file(), 'native boxed reference proof missing')
        engine = os.environ.get('GODOT_BIN') or shutil.which('godot')
        self.assertTrue(engine, 'actual engine required; never skip')
        with socket.socket() as connection:
            self.assertNotEqual(connection.connect_ex(('127.0.0.1', 7777)), 0,
                                'TCP7777 owned; never touch another runtime')
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary)
            shutil.copytree(PROJECT / 'src/runtime', target / 'src/runtime')
            # Proof explicitly lists actual generated dependencies; no fake LVar.
            for relative in ['src/generated/classes/mindustry/logic/LVar.gd',
                             'src/generated/value_dispatch/LVarValueCohort.gd',
                             'src/generated/value_dispatch/JavaEqualsCohort.gd', proof]:
                destination = target / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(PROJECT / relative, destination)
            (target / 'project.godot').write_text('config_version=5\n', encoding='utf8')
            result = subprocess.run([engine, '--headless', '--path', str(target),
                                     '--script', proof], capture_output=True, text=True,
                                    encoding='utf8', timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn('ERROR:', result.stdout + result.stderr)
        print(result.stdout, end='')
        payloads = [json.loads(line.split(' ', 1)[1]) for line in result.stdout.splitlines()
                    if line.startswith('JAVA_BOXED_FLOAT_REFERENCES ')]
        self.assertEqual(len(payloads), 1)
        self.assertEqual(payloads[0]['version'], '4.6.2.stable.official.71f334935')
        self.assertEqual(set(payloads[0]['matches']), FLAGS)
        self.assertTrue(all(value is True for value in payloads[0]['matches'].values()), payloads)
        vectors = payloads[0]['vectors']
        self.assertEqual(len(vectors), 21)
        self.assertEqual([row['index'] for row in vectors], list(range(21)))
        self.assertEqual(len({row['input_hex'] for row in vectors}), 21)
        self.assertTrue(all(row['passed'] is True for row in vectors), vectors)


if __name__ == '__main__':
    unittest.main()
