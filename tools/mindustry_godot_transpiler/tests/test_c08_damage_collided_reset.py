"""N3015: actual source-qualified Damage.Collided.reset receiver binding."""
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
FLAGS=set(['clears_target_finite', 'clears_target_infinity', 'clears_target_maximum', 'clears_target_nan', 'clears_target_negative', 'clears_target_negative_infinity', 'clears_target_negative_zero', 'clears_target_positive_zero', 'clears_target_subnormal', 'external_reference_retained', 'fresh_defaults', 'idempotent_finite', 'idempotent_infinity', 'idempotent_maximum', 'idempotent_nan', 'idempotent_negative', 'idempotent_negative_infinity', 'idempotent_negative_zero', 'idempotent_positive_zero', 'idempotent_subnormal', 'matches', 'preserves_x_finite', 'preserves_x_infinity', 'preserves_x_maximum', 'preserves_x_nan', 'preserves_x_negative', 'preserves_x_negative_infinity', 'preserves_x_negative_zero', 'preserves_x_positive_zero', 'preserves_x_subnormal', 'preserves_y_finite', 'preserves_y_infinity', 'preserves_y_maximum', 'preserves_y_nan', 'preserves_y_negative', 'preserves_y_negative_infinity', 'preserves_y_negative_zero', 'preserves_y_positive_zero', 'preserves_y_subnormal', 'reset_abi_void', 'reset_null_default', 'resource_present', 'second_receiver_unchanged', 'source_nested_identity'])
OUTER_SHA='23d78203297e3dc17f8f8cadbb71120fb40c0ceaa7c821bd9cb918de277562c7'

def emit(root, text=None):
    source=root/'source/mindustry/entities/Damage.java'
    source.parent.mkdir(parents=True)
    source.write_text(JAVA.read_text(encoding='utf8') if text is None else text,encoding='utf8')
    output=root/'generated/classes'
    result=emit_gdscript_classes(root/'source',output)
    return output,result

class DamageCollidedResetTests(unittest.TestCase):
    def test_registration_and_bound_receiver(self):
        ledger=json.loads((GENERATED/'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        self.assertTrue('N3015' in ledger,'RED: N3015 source-backed receiver slice is not registered')
        entry=ledger['N3015']
        self.assertEqual(entry['source_method_credit'],2)
        symbols=json.loads((GENERATED/'source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
        row=symbols['source_damage_collided_reset.generated_receiver']
        self.assertEqual(row['source_method_credit'],1)
        binding=row['generated_binding']
        self.assertEqual(binding['resource'],'res://src/generated/classes/'+RELATIVE)
        self.assertEqual(binding['java_qualified_name'],'mindustry.entities.Damage.Collided')
        self.assertEqual(binding['method'],'java_method_reset_1')

    def test_selected_emission_and_outer_preservation(self):
        with tempfile.TemporaryDirectory() as temporary:
            output,result=emit(Path(temporary))
            self.assertEqual(result['failures'],[])
            self.assertIn(RELATIVE,result['files'])
            self.assertEqual(result['emitted_file_count'],2)
            self.assertEqual(hashlib.sha256((output/'mindustry/entities/Damage.gd').read_text(encoding='utf8').encode()).hexdigest(),OUTER_SHA)
            selected=(output/RELATIVE).read_text(encoding='utf8')
            self.assertIn('func java_method_reset_1(_args: Array = []) -> void:',selected)
            self.assertIn('JAVA_QUALIFIED_NAME',selected)
            self.assertNotIn('preload(',selected)
            self.assertNotIn('Damage.gd',selected)
            registry=(output.parent/'GeneratedClassRegistry.gd').read_text(encoding='utf8')
            self.assertIn('mindustry.entities.Damage.Collided',registry)
            self.assertIn(RELATIVE,registry)

    def test_exact_source_drift_rejected_before_selected_write(self):
        source=JAVA.read_text(encoding='utf8')
        for old,new in [('public Teamc target;', 'public Object target;'), ('public void reset(){\n            target = null;', 'public void reset(){\n            target = null; x = 0;'), ('public void reset(){\n            target = null;', 'public void reset(){\n            target = null; y = 0;')]:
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
            'tools/runtime_proofs/C08DamageCollidedResetProof.tscn','--quit-after','300'],capture_output=True,text=True,encoding='utf8',errors='replace',timeout=180)
        output=run.stdout+run.stderr
        self.assertNotIn('ERROR:',output)
        rows=[json.loads(line.split(' ',1)[1]) for line in output.splitlines() if line.startswith('C_08_DAMAGE_COLLIDED_RESET_PROOF ')]
        self.assertEqual(len(rows),1,output)
        self.assertEqual(set(rows[0]),FLAGS)
        self.assertEqual(run.returncode,0,output)
        self.assertTrue(all(v is True for v in rows[0].values()),rows[0])

if __name__=='__main__':unittest.main()
