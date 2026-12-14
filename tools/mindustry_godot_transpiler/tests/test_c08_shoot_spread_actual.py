"""N3022 actual inherited receiver, static allocation and source arithmetic."""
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
JAVA = ROOT / 'mindustry-upstream/core/src/mindustry/entities/pattern/ShootSpread.java'
RELATIVE = Path('mindustry/entities/pattern/ShootSpread.gd')
FLAGS = set('source_metadata actual_inheritance default_constructor source_constructor inherited_defaults '
    'circle_fresh circle_lexical circle_zero_inf circle_float32 matrix_normal base_typed_virtual zero_xy '
    'null_mover unused_totalshots ignored_incrementer inherited_twoarg legacy_projection same_throwable '
    'same_completion stop_on_throw null_empty null_positive live_shrink live_grow live_delays live_spread '
    'fourarg_normal fourarg_throw float32_rows'.split())


class C08ShootSpreadActualTests(unittest.TestCase):
    def test_source_registration(self):
        ledger = json.loads((PROJECT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        self.assertTrue('N3022' in ledger, 'missing actual ShootSpread registration')
        self.assertEqual(ledger['N3022']['source_method_credit'], 2)
        self.assertEqual(ledger['N3022']['planned_source_method_credit'], 2)

    def test_regenerated_source_identity_inheritance_and_no_legacy_stub(self):
        tracked = (PROJECT / 'src/generated/classes' / RELATIVE).read_text(encoding='utf8')
        self.assertIn('extends "res://src/generated/classes/mindustry/entities/pattern/ShootPattern.gd"', tracked)
        self.assertIn('const JAVA_METADATA_mindustry_entities_pattern_ShootSpread := ', tracked)
        self.assertIn('func java_invoke_shoot__int_BulletHandler_Runnable(', tracked)
        self.assertNotIn('func java_method_shoot_1(', tracked)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / 'source/mindustry/entities/pattern/ShootSpread.java'
            source.parent.mkdir(parents=True)
            source.write_bytes(JAVA.read_bytes())
            result = emit_gdscript_classes(root / 'source', root / 'classes')
            self.assertEqual(result['failures'], [])
            self.assertEqual((root / 'classes' / RELATIVE).read_bytes(),
                             (PROJECT / 'src/generated/classes' / RELATIVE).read_bytes())

    def test_source_formulas_and_constructors_are_guarded(self):
        original = JAVA.read_text(encoding='utf8')
        for old,new in [('360f / points','180f / points'),('spread = 5f','spread = 0f'),
                        ('(shots - 1) * spread / 2f','(shots - 1) * spread'),('this.shots = shots;','this.shots = 1;')]:
            with self.subTest(change=new), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary);source = root / 'source/mindustry/entities/pattern/ShootSpread.java'
                source.parent.mkdir(parents=True);self.assertIn(old,original)
                source.write_text(original.replace(old,new,1),encoding='utf8')
                with self.assertRaisesRegex(ValueError,'ShootSpread actual route'):
                    emit_gdscript_classes(root/'source',root/'classes')
                self.assertFalse((root/'classes'/RELATIVE).exists())

    def test_native_actual_inheritance_circle_and_virtual_shoot(self):
        scene='tools/runtime_proofs/C08ShootSpreadActualProof.tscn'
        self.assertTrue((PROJECT/scene).exists(),'missing actual inherited receiver proof')
        engine=os.environ.get('GODOT_BIN') or shutil.which('godot');self.assertTrue(engine,'Godot required')
        with socket.socket() as probe:self.assertNotEqual(probe.connect_ex(('127.0.0.1',7777)),0,'TCP7777 busy')
        files=['src/generated/classes/'+RELATIVE.as_posix(),
            'src/generated/classes/mindustry/entities/pattern/ShootPattern.gd',
            'src/generated/classes/mindustry/entities/pattern/ShootPattern/BulletHandler.gd',
            'src/game/SourceShootPatternDefaults.gd','src/runtime/JavaCompletion.gd',
            'src/runtime/JavaReferenceOperations.gd','src/runtime/JavaExceptionIdentity.gd',
            *['src/runtime/java_lang/'+name+'.gd' for name in ['Throwable','Exception','RuntimeException','NullPointerException']],
            'tools/runtime_proofs/C08ShootPatternActualHandler.gd','tools/runtime_proofs/C08ShootPatternActualFourOverride.gd',
            scene,'tools/runtime_proofs/C08ShootSpreadActualProof.gd','tools/runtime_proofs/C08ShootSpreadActualDerived.gd']
        files.append('tools/runtime_proofs/C08ShootSpreadActualHandler.gd')
        with tempfile.TemporaryDirectory(prefix='shoot-spread-actual-') as temporary:
            project=Path(temporary)
            for relative in files:
                target=project/relative;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(PROJECT/relative,target)
            (project/'project.godot').write_text('config_version=5\n',encoding='utf8')
            result=subprocess.run([engine,'--headless','--path',str(project),'--quit-after','120','--scene',scene,'--','--proof-cli'],capture_output=True,text=True,encoding='utf8',timeout=30)
            self.assertEqual(result.returncode,0,result.stdout+result.stderr)
            receiver=project/'src/generated/classes'/RELATIVE
            original_receiver=receiver.read_text(encoding='utf8')
            mutants=[
                ('PackedFloat32Array([PackedFloat32Array([_java_shots_minus_one])[0] * PackedFloat32Array([spread])[0]])[0]',
                 'PackedFloat32Array([_java_shots_minus_one])[0] * PackedFloat32Array([spread])[0]', 'float32_rows'),
                ('360.0 / _java_points_float','360.0 / points','circle_float32'),
                ('handler.java_invoke_shoot__float_float_float_float([0.0, 0.0, angleOffset, _java_delay])',
                 'handler.java_invoke_shoot__float_float_float_float_Mover([0.0, 0.0, angleOffset, _java_delay, null])','fourarg_normal')]
            for old,new,flag in mutants:
                with self.subTest(mutant=flag):
                    self.assertIn(old,original_receiver)
                    receiver.write_text(original_receiver.replace(old,new,1),encoding='utf8')
                    mutant=subprocess.run([engine,'--headless','--path',str(project),'--quit-after','120','--scene',scene,'--','--proof-cli'],capture_output=True,text=True,encoding='utf8',timeout=30)
                    self.assertEqual(mutant.returncode,1,mutant.stdout+mutant.stderr)
                    self.assertNotIn('ERROR:',mutant.stdout+mutant.stderr)
                    observations=[json.loads(line.split(' ',1)[1]) for line in mutant.stdout.splitlines() if line.startswith('C08_SHOOT_SPREAD_ACTUAL ')]
                    self.assertEqual(len(observations),1,mutant.stdout+mutant.stderr)
                    self.assertIs(observations[0]['matches'][flag],False)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        self.assertNotIn('ERROR:',result.stdout+result.stderr)
        payloads=[json.loads(line.split(' ',1)[1]) for line in result.stdout.splitlines() if line.startswith('C08_SHOOT_SPREAD_ACTUAL ')]
        self.assertEqual(len(payloads),1,result.stdout+result.stderr)
        payload=payloads[0];self.assertEqual(payload['version'],'4.6.2.stable.official.71f334935')
        self.assertEqual(set(payload['matches']),FLAGS)
        self.assertEqual(payload['cases'],108)
        self.assertEqual(len(payload['rows']),306)
        self.assertEqual(len(payload['circle_rows']),10)
        self.assertTrue(all(v is True for v in payload['matches'].values()),payload)


if __name__=='__main__':unittest.main()
