"""N3015: actual source-qualified Damage.Collided.set receiver binding."""
import hashlib
import json
import re
import shutil
import socket
import subprocess
import tempfile
import unittest
from pathlib import Path
from mindustry_port.emitter import emit_gdscript_classes

ROOT=Path(__file__).resolve().parents[3]
GENERATED=ROOT/'godot-mindustry/src/generated'
JAVA=ROOT/'mindustry-upstream/core/src/mindustry/entities/Damage.java'
RELATIVE='mindustry/entities/Damage/Collided.gd'
FLAGS=set(['asymmetric_finite_vs_infinity', 'asymmetric_nan_vs_finite', 'asymmetric_overflow_vs_subnormal', 'asymmetric_round_vs_signedzero', 'fresh_defaults', 'fresh_independent', 'matches', 'no_outer_resource_dependency', 'nullable_target', 'other_receiver_unchanged', 'repeated_replace', 'resource_present', 'same_receiver_above_tie', 'same_receiver_decimal', 'same_receiver_finite_overflow', 'same_receiver_integer_round', 'same_receiver_minimum_normal', 'same_receiver_minimum_subnormal', 'same_receiver_nan', 'same_receiver_negative', 'same_receiver_negative_infinity', 'same_receiver_negative_zero', 'same_receiver_one', 'same_receiver_positive_infinity', 'same_receiver_positive_zero', 'same_receiver_tie_even', 'set_abi', 'set_returns_receiver', 'source_fields', 'source_nested_identity', 'target_preserved_above_tie', 'target_preserved_decimal', 'target_preserved_finite_overflow', 'target_preserved_integer_round', 'target_preserved_minimum_normal', 'target_preserved_minimum_subnormal', 'target_preserved_nan', 'target_preserved_negative', 'target_preserved_negative_infinity', 'target_preserved_negative_zero', 'target_preserved_one', 'target_preserved_positive_infinity', 'target_preserved_positive_zero', 'target_preserved_tie_even', 'target_reference_identity', 'x_above_tie', 'x_decimal', 'x_finite_overflow', 'x_integer_round', 'x_minimum_normal', 'x_minimum_subnormal', 'x_nan', 'x_negative', 'x_negative_infinity', 'x_negative_zero', 'x_one', 'x_positive_infinity', 'x_positive_zero', 'x_tie_even', 'y_above_tie', 'y_decimal', 'y_finite_overflow', 'y_integer_round', 'y_minimum_normal', 'y_minimum_subnormal', 'y_nan', 'y_negative', 'y_negative_infinity', 'y_negative_zero', 'y_one', 'y_positive_infinity', 'y_positive_zero', 'y_tie_even'])
OUTER_SHA='23d78203297e3dc17f8f8cadbb71120fb40c0ceaa7c821bd9cb918de277562c7'

def emit(root, text=None):
    source=root/'source/mindustry/entities/Damage.java'
    source.parent.mkdir(parents=True)
    source.write_text(JAVA.read_text(encoding='utf8') if text is None else text,encoding='utf8')
    output=root/'generated/classes'
    result=emit_gdscript_classes(root/'source',output)
    return output,result

class DamageCollidedSetTests(unittest.TestCase):
    def test_source_binding_context_and_comments(self):
        source=JAVA.read_text(encoding='utf8')
        for old,new in [('package mindustry.entities;', 'package other.entities;'),
                        ('import mindustry.gen.*;', 'import other.gen.*;'),
                        ('public static class Collided', 'final public static class Collided')]:
            with self.subTest(context=new),tempfile.TemporaryDirectory() as temporary:
                self.assertIn(old,source)
                with self.assertRaisesRegex(ValueError,'Collided'):
                    emit(Path(temporary),source.replace(old,new,1))
        with tempfile.TemporaryDirectory() as a,tempfile.TemporaryDirectory() as b:
            normal,_=emit(Path(a))
            spaced,_=emit(Path(b),'// source comment\n'+source.replace('this.x = x;', 'this.x /* source */ = x;'))
            self.assertEqual((normal/RELATIVE).read_bytes(),(spaced/RELATIVE).read_bytes())

    def test_registration_and_bound_receiver(self):
        ledger=json.loads((GENERATED/'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        self.assertTrue('N3015' in ledger,'RED: N3015 source-backed receiver slice is not registered')
        entry=ledger['N3015']
        self.assertEqual(entry['source_method_credit'],2)
        symbols=json.loads((GENERATED/'source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
        row=symbols['source_damage_collided_set.generated_receiver']
        self.assertEqual(row['source_method_credit'],1)
        binding=row['generated_binding']
        self.assertEqual(binding['resource'],'res://src/generated/classes/'+RELATIVE)
        self.assertEqual(binding['java_qualified_name'],'mindustry.entities.Damage.Collided')
        self.assertEqual(binding['method'],'java_method_set_0')

    def test_selected_emission_and_outer_preservation(self):
        with tempfile.TemporaryDirectory() as temporary:
            output,result=emit(Path(temporary))
            self.assertEqual(result['failures'],[])
            self.assertIn(RELATIVE,result['files'])
            self.assertEqual(result['emitted_file_count'],2)
            self.assertEqual(hashlib.sha256((output/'mindustry/entities/Damage.gd').read_text(encoding='utf8').encode()).hexdigest(),OUTER_SHA)
            selected=(output/RELATIVE).read_text(encoding='utf8')
            self.assertIn('func java_method_set_0(_args: Array = []) -> Variant:',selected)
            self.assertIn('JAVA_QUALIFIED_NAME',selected)
            self.assertIn('const JAVA_IMPLEMENTS := ["Pool.Poolable"]',selected)
            self.assertNotIn('preload(',selected)
            self.assertNotIn('Damage.gd',selected)
            registry=(output.parent/'GeneratedClassRegistry.gd').read_text(encoding='utf8')
            self.assertIn('mindustry.entities.Damage.Collided',registry)
            self.assertIn(RELATIVE,registry)

    def test_exact_source_drift_rejected_before_selected_write(self):
        source=JAVA.read_text(encoding='utf8')
        for old,new in [('public static class Collided implements Pool.Poolable{', 'public class Collided implements Pool.Poolable{'), ('public float x, y;', 'public double x, y;'), ('public Collided set(float x, float y, Teamc target){', 'public Collided set(double x, float y, Teamc target){'), ('this.x = x;', 'this.x = y;'), ('this.y = y;', 'this.y = x;'), ('this.target = target;', 'this.target = null;'), ('return this;\n        }\n\n        @Override\n        public void reset(){', 'return null;\n        }\n\n        @Override\n        public void reset(){')]:
            with self.subTest(new=new),tempfile.TemporaryDirectory() as temporary:
                self.assertIn(old,source)
                with self.assertRaisesRegex(ValueError,'Collided'):
                    emit(Path(temporary),source.replace(old,new,1))
                self.assertFalse((Path(temporary)/'generated/classes'/RELATIVE).exists())

    def test_native_exact_complete_flags(self):
        engine=shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(engine)
        with socket.socket() as sock:sock.bind(('127.0.0.1',7777))
        run=subprocess.run([engine,'--headless','--path',str(ROOT/'godot-mindustry'),'--scene',
            'tools/runtime_proofs/C08DamageCollidedSetProof.tscn','--quit-after','300'],capture_output=True,text=True,encoding='utf8',errors='replace',timeout=180)
        output=run.stdout+run.stderr
        self.assertNotIn('ERROR:',output)
        rows=[json.loads(line.split(' ',1)[1]) for line in output.splitlines() if line.startswith('C_08_DAMAGE_COLLIDED_SET_PROOF ')]
        self.assertEqual(len(rows),1,output)
        self.assertEqual(set(rows[0]),FLAGS)
        self.assertEqual(run.returncode,0,output)
        self.assertTrue(all(v is True for v in rows[0].values()),rows[0])

if __name__=='__main__':unittest.main()
