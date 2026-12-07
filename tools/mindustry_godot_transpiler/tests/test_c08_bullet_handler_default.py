"""N3020 source interface/default method, zero duplicate N734 credit."""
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
JAVA = ROOT / 'mindustry-upstream/core/src/mindustry/entities/pattern/ShootPattern.java'
RELATIVE = Path('mindustry/entities/pattern/ShootPattern/BulletHandler.gd')
FLAGS = set('abstract_interface source_identity default_is_instance same_receiver exactly_once float_bits '
            'null_mover normal_void same_throwable same_completion partial_side_effect two_callers_stop '
            'normal_callers_continue no_post_throw interleaved_handlers abstract_registry_loading'.split())

class C08BulletHandlerDefaultTests(unittest.TestCase):
    def test_source_registration_has_no_duplicate_credit(self):
        ledger = json.loads((PROJECT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        self.assertTrue('N3020' in ledger, 'missing actual BulletHandler default binding')
        self.assertEqual(ledger['N3020']['source_method_credit'], 0)
        self.assertEqual(ledger['N3020']['integration_of'], 'N734')

    def test_actual_interface_emitted_without_touching_legacy_outer(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / 'source/mindustry/entities/pattern/ShootPattern.java'
            source.parent.mkdir(parents=True)
            source.write_bytes(JAVA.read_bytes())
            result = emit_gdscript_classes(root / 'source', root / 'classes')
            self.assertEqual(result['failures'], [])
            self.assertIn(RELATIVE.as_posix(), result['files'])
            self.assertEqual((root / 'classes' / RELATIVE).read_bytes(),
                             (PROJECT / 'src/generated/classes' / RELATIVE).read_bytes())
            outer = Path('mindustry/entities/pattern/ShootPattern.gd')
            self.assertEqual((root / 'classes' / outer).read_bytes(),
                             (PROJECT / 'src/generated/classes' / outer).read_bytes())
            def registry_entries(path):
                return json.loads(next(line.split(' := ', 1)[1] for line in path.read_text(encoding='utf8').splitlines()
                                       if line.startswith('const CLASSES := ')))
            emitted = registry_entries(root / 'GeneratedClassRegistry.gd')
            tracked = registry_entries(PROJECT / 'src/generated/GeneratedClassRegistry.gd')
            selected_path = 'res://src/generated/classes/' + RELATIVE.as_posix()
            expected = next(entry for entry in emitted if entry['gdscript_path'] == selected_path)
            self.assertTrue(expected['java_abstract'])
            self.assertEqual([entry for entry in tracked if entry['gdscript_path'] == selected_path], [expected])

    def test_source_interface_signature_and_default_body_guard(self):
        original = JAVA.read_text(encoding='utf8')
        for old, new in [('shoot(x, y, rotation, delay, null);', 'shoot(x, y, rotation, delay, move);'),
                         ('float delay, Mover move', 'float delay, Object move'),
                         ('default void shoot(float x', 'static void shoot(float x')]:
            with self.subTest(change=new), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                source = root / 'source/mindustry/entities/pattern/ShootPattern.java'
                source.parent.mkdir(parents=True)
                self.assertIn(old, original)
                source.write_text(original.replace(old, new, 1), encoding='utf8')
                with self.assertRaisesRegex(ValueError, 'BulletHandler route'):
                    emit_gdscript_classes(root / 'source', root / 'classes')
                self.assertFalse((root / 'classes' / RELATIVE).exists())

    def test_native_default_dispatch_and_abrupt_completion(self):
        proof = PROJECT / 'tools/runtime_proofs/C08BulletHandlerDefaultProof.tscn'
        self.assertTrue(proof.exists(), 'missing real default callback proof')
        engine = os.environ.get('GODOT_BIN') or shutil.which('godot')
        self.assertTrue(engine, 'Godot required')
        with socket.socket() as probe:
            self.assertNotEqual(probe.connect_ex(('127.0.0.1', 7777)), 0, 'TCP7777 busy')
        files = ['src/generated/classes/' + RELATIVE.as_posix(),
                 'src/game/SourceGeneratedClassRuntime.gd',
                 'src/runtime/JavaCompletion.gd', 'src/runtime/JavaExceptionIdentity.gd',
                 *['src/runtime/java_lang/' + name + '.gd' for name in
                   ['Throwable', 'Exception', 'RuntimeException', 'NullPointerException']],
                 'tools/runtime_proofs/C08BulletHandlerDefaultProof.gd',
                 'tools/runtime_proofs/C08BulletHandlerDefaultProof.tscn',
                 'tools/runtime_proofs/C08BulletHandlerFixture.gd']
        with tempfile.TemporaryDirectory(prefix='bullet-handler-proof-') as temporary:
            project = Path(temporary)
            for relative in files:
                target = project / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(PROJECT / relative, target)
            (project / 'project.godot').write_text('config_version=5\n', encoding='utf8')
            result = subprocess.run([engine, '--headless', '--path', str(project), '--quit-after', '120',
                '--scene', 'tools/runtime_proofs/C08BulletHandlerDefaultProof.tscn', '--', '--proof-cli'],
                capture_output=True, text=True, encoding='utf8', timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn('ERROR:', result.stdout + result.stderr)
        payloads = [json.loads(line.split(' ', 1)[1]) for line in result.stdout.splitlines()
                    if line.startswith('C08_BULLET_HANDLER_DEFAULT ')]
        self.assertEqual(len(payloads), 1, result.stdout + result.stderr)
        payload = payloads[0]
        self.assertEqual(payload['cases'], 32)
        self.assertEqual(payload['version'], '4.6.2.stable.official.71f334935')
        self.assertEqual(set(payload['matches']), FLAGS)
        self.assertTrue(all(value is True for value in payload['matches'].values()), payload)

if __name__ == '__main__':
    unittest.main()
