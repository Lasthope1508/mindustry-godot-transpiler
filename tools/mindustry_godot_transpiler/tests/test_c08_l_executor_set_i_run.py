"""Actual static-nested SetI receiver and virtual completion propagation."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import unittest

from mindustry_port.emitter import emit_gdscript_classes

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / 'godot-mindustry'
GENERATED = PROJECT / 'src/generated'
JAVA = ROOT / 'mindustry-upstream/core/src/mindustry/logic/LExecutor.java'
RELATIVE = Path('mindustry/logic/LExecutor/SetI.gd')
FLAGS = set('qualified_identity source_field_defaults two_arg_constructor null_constructor_refs '
            'source_refs_preserved constant_short_circuit numeric_copy object_alias self_copy '
            'normal_void null_to_throws null_from_throws null_preserves_state virtual_exactly_once '
            'virtual_normal virtual_throw_identity partial_effects_preserved two_callers_stop '
            'normal_callers_continue current_fields repeated_calls source_eval_order unused_null_exec virtual_accepts_null_source'.split())


class C08LExecutorSetIRunTests(unittest.TestCase):
    def test_source_backed_registration(self):
        ledger = json.loads((GENERATED / 'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        self.assertTrue('N3019' in ledger, 'missing selected SetI.run source registration')
        self.assertEqual(ledger['N3019']['java_method'], 'LExecutor.SetI.run(LExecutor exec)')
        self.assertEqual(ledger['N3019']['source_method_credit'], 1)
        # Normalize line endings: Windows checkouts hash the CRLF form.
        self.assertEqual(hashlib.sha256(
            JAVA.read_bytes().replace(b'\r\n', b'\n')).hexdigest(),
            'dc274d04381cfc6255ce234f0efde996333212c53cc3f7ab6bb54ab557c3ba88')

    def test_actual_nested_generation_preserves_entire_outer(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            path = root / 'source/mindustry/logic/LExecutor.java'
            path.parent.mkdir(parents=True)
            path.write_bytes(JAVA.read_bytes())
            result = emit_gdscript_classes(root / 'source', root / 'classes')
            self.assertEqual(result['failures'], [])
            self.assertIn(RELATIVE.as_posix(), result['files'])
            self.assertEqual((root / 'classes' / RELATIVE).read_bytes(),
                             (GENERATED / 'classes' / RELATIVE).read_bytes())
            outer = Path('mindustry/logic/LExecutor.gd')
            self.assertEqual((root / 'classes' / outer).read_bytes(),
                             (GENERATED / 'classes' / outer).read_bytes())
            source = (root / 'classes' / RELATIVE).read_text(encoding='utf8')
            self.assertIn('var from: Object = null', source)
            self.assertIn('var to: Object = null', source)
            self.assertIn('require_receiver(to)', source)
            self.assertIn('to.java_method_set_14([from])', source)

    def test_selected_source_changes_fail_before_any_output(self):
        original = JAVA.read_text(encoding='utf8')
        for old, new in [('if(!to.constant) to.set(from);', 'to.set(from);'),
                         ('public LVar from, to;', 'public LVar from, to, extra;'),
                         ('this.from = from;', 'this.from = to;'),
                         ('public static class SetI implements LInstruction{', 'public static class SetI{')]:
            with self.subTest(change=new), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                path = root / 'source/mindustry/logic/LExecutor.java'
                path.parent.mkdir(parents=True)
                self.assertIn(old, original)
                path.write_text(original.replace(old, new, 1), encoding='utf8')
                with self.assertRaisesRegex(ValueError, 'SetI route'):
                    emit_gdscript_classes(root / 'source', root / 'classes')
                self.assertFalse((root / 'classes' / RELATIVE).exists())

    def test_native_actual_caller_and_virtual_callee(self):
        scene = PROJECT / 'tools/runtime_proofs/C08LExecutorSetIRunProof.tscn'
        self.assertTrue(scene.exists(), 'missing actual SetI.run proof')
        engine = os.environ.get('GODOT_BIN') or shutil.which('godot')
        self.assertTrue(engine, 'Godot required')
        with socket.socket() as probe:
            self.assertNotEqual(probe.connect_ex(('127.0.0.1', 7777)), 0, 'TCP7777 busy')
        paths = ['src/generated/classes/mindustry/logic/LVar.gd',
                 'src/generated/classes/mindustry/logic/LExecutor/SetI.gd',
                 'src/runtime/JavaCompletion.gd', 'src/runtime/JavaReferenceOperations.gd',
                 'src/runtime/JavaExceptionIdentity.gd',
                 *['src/runtime/java_lang/' + name + '.gd' for name in
                   ['Throwable', 'Exception', 'RuntimeException', 'NullPointerException']],
                 'tools/runtime_proofs/C08LExecutorSetIRunProof.gd',
                 'tools/runtime_proofs/C08LExecutorSetIRunProof.tscn',
                 'tools/runtime_proofs/C08SetIVirtualLVarFixture.gd']
        with tempfile.TemporaryDirectory(prefix='seti-proof-') as temporary:
            project = Path(temporary)
            for relative in paths:
                target = project / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(PROJECT / relative, target)
            (project / 'project.godot').write_text('config_version=5\n', encoding='utf8')
            result = subprocess.run([engine, '--headless', '--path', str(project), '--quit-after', '120',
                                     '--scene', 'tools/runtime_proofs/C08LExecutorSetIRunProof.tscn',
                                     '--', '--proof-cli'], capture_output=True, text=True, encoding='utf8', timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn('ERROR:', result.stdout + result.stderr)
        payloads = [json.loads(line.split(' ', 1)[1]) for line in result.stdout.splitlines()
                    if line.startswith('C08_SETI_RUN ')]
        self.assertEqual(len(payloads), 1, result.stdout + result.stderr)
        payload = payloads[0]
        self.assertEqual(payload['version'], '4.6.2.stable.official.71f334935')
        self.assertEqual(payload['cases'], 80)
        self.assertEqual(set(payload['matches']), FLAGS)
        self.assertTrue(all(value is True for value in payload['matches'].values()), payload)


if __name__ == '__main__':
    unittest.main()
