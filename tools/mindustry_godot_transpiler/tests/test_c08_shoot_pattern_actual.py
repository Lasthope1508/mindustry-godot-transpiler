"""N3021 actual source receivers, preserving the historical projection ABI."""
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
JAVA = ROOT / 'mindustry-upstream/core/src/mindustry/entities/pattern/ShootPattern.java'
RELATIVE = Path('mindustry/entities/pattern/ShootPattern.gd')
FLAGS = set('source_defaults source_fields_mutable same_handler default_chain zero_offsets null_mover '
            'normal_void unused_totalshots ignored_incrementer virtual_base3 virtual_null_handler same_throwable '
            'same_completion stop_on_throw partial_effects null_zero_iterations null_positive_throw live_bound_shrink '
            'live_bound_grow live_delay_fields legacy_projection float32_rows intermediate_float_rounding '
            'override4_normal override4_throw'.split())


class C08ShootPatternActualTests(unittest.TestCase):
    def test_actual_overloads_have_registered_source_ownership(self):
        ledger = json.loads((PROJECT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        self.assertIn('N3021', ledger)
        self.assertEqual(ledger['N3021']['source_method_credit'], 0)
        self.assertEqual(ledger['N3021']['integration_of'], 'N734')
        self.assertEqual(ledger['N3021']['planned_source_method_credit'], 1)

    def test_actual_fields_and_canonical_overloads_emit_without_changing_legacy(self):
        tracked = (PROJECT / 'src/generated/classes' / RELATIVE).read_text(encoding='utf8')
        for declaration in ['var shots: int = 1', 'var firstShotDelay: float = 0.0', 'var shotDelay: float = 0.0',
                            'func java_invoke_shoot__int_BulletHandler(',
                            'func java_invoke_shoot__int_BulletHandler_Runnable(']:
            self.assertIn(declaration, tracked)
        legacy = tracked[tracked.index('func java_method_shoot_0'):].split('\nfunc java_invoke_', 1)[0]
        self.assertEqual(hashlib.sha256(legacy.encode()).hexdigest(), '0d5afca244a461f40fb15e6b4eb768a197892d612cd92a3ad68927521dec2ced')
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / 'source/mindustry/entities/pattern/ShootPattern.java'
            source.parent.mkdir(parents=True)
            source.write_bytes(JAVA.read_bytes())
            emitted = emit_gdscript_classes(root / 'source', root / 'classes')
            self.assertEqual(emitted['failures'], [])
            self.assertEqual((root / 'classes' / RELATIVE).read_bytes(),
                             (PROJECT / 'src/generated/classes' / RELATIVE).read_bytes())

    def test_native_actual_virtual_loop_and_completion(self):
        scene = 'tools/runtime_proofs/C08ShootPatternActualProof.tscn'
        self.assertTrue((PROJECT / scene).exists(), 'missing actual receiver native proof')
        engine = os.environ.get('GODOT_BIN') or shutil.which('godot')
        self.assertTrue(engine, 'Godot required')
        with socket.socket() as probe:
            self.assertNotEqual(probe.connect_ex(('127.0.0.1', 7777)), 0, 'TCP7777 busy')
        files = ['src/generated/classes/' + RELATIVE.as_posix(),
            'src/generated/classes/mindustry/entities/pattern/ShootPattern/BulletHandler.gd',
            'src/game/SourceShootPatternDefaults.gd', 'src/runtime/JavaCompletion.gd',
            'src/runtime/JavaReferenceOperations.gd', 'src/runtime/JavaExceptionIdentity.gd',
            *['src/runtime/java_lang/' + name + '.gd' for name in
              ['Throwable', 'Exception', 'RuntimeException', 'NullPointerException']],
            scene, 'tools/runtime_proofs/C08ShootPatternActualProof.gd',
            'tools/runtime_proofs/C08ShootPatternActualHandler.gd',
            'tools/runtime_proofs/C08ShootPatternActualOverride.gd',
            'tools/runtime_proofs/C08ShootPatternActualFourOverride.gd']
        with tempfile.TemporaryDirectory(prefix='shoot-pattern-actual-') as temporary:
            project = Path(temporary)
            for relative in files:
                target = project / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(PROJECT / relative, target)
            (project / 'project.godot').write_text('config_version=5\n', encoding='utf8')
            result = subprocess.run([engine, '--headless', '--path', str(project), '--quit-after', '120',
                '--scene', scene, '--', '--proof-cli'], capture_output=True, text=True, encoding='utf8', timeout=30)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            receiver = project / 'src/generated/classes' / RELATIVE
            original_receiver = receiver.read_text(encoding='utf8')
            # These deliberately wrong copies prove the runtime assertions
            # discriminate both Java rounding boundaries and virtual arity.
            mutants = [
                ('PackedFloat32Array([_java_shot_delay * PackedFloat32Array([i])[0]])[0]',
                 '_java_shot_delay * PackedFloat32Array([i])[0]', 'intermediate_float_rounding'),
                ('handler.java_invoke_shoot__float_float_float_float([0.0, 0.0, 0.0, _java_delay])',
                 'handler.java_invoke_shoot__float_float_float_float_Mover([0.0, 0.0, 0.0, _java_delay, null])', 'override4_normal')]
            for old, new, flag in mutants:
                with self.subTest(mutant=flag):
                    self.assertIn(old, original_receiver)
                    receiver.write_text(original_receiver.replace(old, new, 1), encoding='utf8')
                    mutant = subprocess.run([engine, '--headless', '--path', str(project), '--quit-after', '120',
                        '--scene', scene, '--', '--proof-cli'], capture_output=True, text=True, encoding='utf8', timeout=30)
                    self.assertEqual(mutant.returncode, 1, mutant.stdout + mutant.stderr)
                    self.assertNotIn('ERROR:', mutant.stdout + mutant.stderr)
                    observations = [json.loads(line.split(' ', 1)[1]) for line in mutant.stdout.splitlines()
                                    if line.startswith('C08_SHOOT_PATTERN_ACTUAL ')]
                    self.assertEqual(len(observations), 1, mutant.stdout + mutant.stderr)
                    self.assertIs(observations[0]['matches'][flag], False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn('ERROR:', result.stdout + result.stderr)
        payloads = [json.loads(line.split(' ', 1)[1]) for line in result.stdout.splitlines()
                    if line.startswith('C08_SHOOT_PATTERN_ACTUAL ')]
        self.assertEqual(len(payloads), 1, result.stdout + result.stderr)
        payload = payloads[0]
        self.assertEqual(payload['version'], '4.6.2.stable.official.71f334935')
        self.assertEqual(payload['cases'], 128)
        self.assertEqual(len(payload['rows']), 384)
        self.assertEqual(len(payload['rounding_rows']), 2)
        self.assertEqual(set(payload['matches']), FLAGS)
        self.assertTrue(all(value is True for value in payload['matches'].values()), payload)

    def test_exact_source_loop_forwarding_and_defaults_are_guarded(self):
        original = JAVA.read_text(encoding='utf8')
        for old, new in [('i < shots', 'i <= shots'), ('shoot(totalShots, handler);', 'shoot(0, handler);'),
                         ('public int shots = 1;', 'public int shots = 2;')]:
            with self.subTest(change=new), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                source = root / 'source/mindustry/entities/pattern/ShootPattern.java'
                source.parent.mkdir(parents=True)
                self.assertIn(old, original)
                source.write_text(original.replace(old, new, 1), encoding='utf8')
                with self.assertRaisesRegex(ValueError, 'BulletHandler route|ShootPattern actual route'):
                    emit_gdscript_classes(root / 'source', root / 'classes')
                self.assertFalse((root / 'classes' / RELATIVE).exists())


if __name__ == '__main__':
    unittest.main()
