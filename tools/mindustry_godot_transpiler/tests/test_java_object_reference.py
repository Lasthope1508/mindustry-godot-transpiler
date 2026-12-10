"""Default Object identity equals only; no general virtual dispatch acceptance."""
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import unittest
import importlib.util

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / 'godot-mindustry'


class JavaObjectReferenceTests(unittest.TestCase):
    def test_source_authority_rejects_changed_body_and_forged_pin(self):
        spec = importlib.util.spec_from_file_location('object_registration', ROOT / 'tools/mindustry_godot_transpiler/register_java_object_reference.py')
        registration = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(registration)
        self.assertTrue(hasattr(registration, 'validate_source_authority'), 'independent source guard missing')
        pin = registration.record()['source_pin']
        for raw, changed_pin in [(b'public boolean equals(Object obj) { return true; }', pin),
                                 (b'return (this == obj);', dict(pin, sha256='forged'))]:
            with self.subTest(pin=changed_pin['sha256']):
                with self.assertRaises(ValueError):
                    registration.validate_source_authority(raw, changed_pin)

    def test_registered_source_pin_and_zero_credit_scope(self):
        symbols = json.loads((PROJECT / 'src/generated/source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
        key = 'java_object_reference.generated_identity_prerequisite'
        self.assertTrue(key in symbols, 'Object identity prerequisite registration missing')
        record = symbols[key]
        self.assertEqual(record['source_method_credit'], 0)
        self.assertEqual(record['source_pin']['sha256'], '4fb9d1f78f3d6dcdd8b206580d7bdeec30cb3560cc0c4c97690bbc09c99887f6')
        self.assertEqual(record['source_pin']['expression'], 'return (this == obj);')
        self.assertTrue(record['pending_domains'])

    def test_real_references_use_identity_and_completion_instead_of_value_equality(self):
        relative = 'src/runtime/JavaObjectReference.gd'
        proof = 'tools/runtime_proofs/JavaObjectReferenceProof.gd'
        self.assertTrue((PROJECT / relative).is_file(), 'source-pinned Object identity operation missing')
        self.assertTrue((PROJECT / proof).is_file(), 'Object reference native proof missing')
        engine = os.environ.get('GODOT_BIN') or shutil.which('godot')
        self.assertTrue(engine, 'actual engine required; do not skip')
        with socket.socket() as connection:
            self.assertNotEqual(connection.connect_ex(('127.0.0.1', 7777)), 0, 'TCP 7777 owned')
        with tempfile.TemporaryDirectory(prefix='java-object-reference-') as temporary:
            target = Path(temporary)
            shutil.copytree(PROJECT / 'src/runtime', target / 'src/runtime')
            source = target / proof
            source.parent.mkdir(parents=True)
            shutil.copyfile(PROJECT / proof, source)
            (target / 'project.godot').write_text('config_version=5\n', encoding='utf8')
            result = subprocess.run([engine, '--headless', '--path', str(target), '--script', proof],
                                    capture_output=True, text=True, encoding='utf8', timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn('ERROR:', result.stdout + result.stderr)
        print(result.stdout, end='')
        payloads = [json.loads(line.split(' ', 1)[1]) for line in result.stdout.splitlines()
                    if line.startswith('JAVA_OBJECT_REFERENCE ')]
        self.assertEqual(len(payloads), 1)
        self.assertEqual(payloads[0]['version'], '4.6.2.stable.official.71f334935')
        self.assertEqual(set(payloads[0]['matches']), {
            'normal_boolean', 'same_reference_true', 'different_allocation_false',
            'null_false', 'equal_fields_do_not_make_identity', 'inherited_identity_same_receiver',
            'inherited_distinct_false', 'canonical_override_same_receiver',
            'canonical_throw_same_carrier', 'canonical_throw_same_throwable',
            'scalar_argument_refused', 'dictionary_argument_refused', 'wrong_arity_refused',
            'source_object_argument_unchanged'})
        self.assertTrue(all(flag is True for flag in payloads[0]['matches'].values()), payloads)


if __name__ == '__main__':
    unittest.main()
