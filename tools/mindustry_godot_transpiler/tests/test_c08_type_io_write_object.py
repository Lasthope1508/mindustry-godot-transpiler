import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOWriteObjectProof.gd'

PROOF_KEYS = ['type_io_write_object_case_a', 'type_io_write_object_case_b', 'type_io_write_object_case_c', 'type_io_write_object_case_d', 'type_io_write_object_envelope', 'type_io_write_object_deterministic', 'type_io_write_object_stateless', 'type_io_write_object_case_e']

EXPECTED_EXPRS = ['    public static void writeObject(Writes write, Object object){', '        if(object == null){', '            write.b((byte)0);', '        }else if(object instanceof Integer i){', '            write.b((byte)1);', '        }else if(object instanceof Long l){', '            write.b((byte)2);', '            write.l(l);', '        }else if(object instanceof Float f){', '            write.b((byte)3);', '            write.f(f);', '        }else if(object instanceof String s){', '            write.b((byte)4);', '        }else if(object instanceof Content map){', '            write.b((byte)5);', '            write.b((byte)map.getContentType().ordinal());', '            write.s(map.id);', '        }else if(object instanceof IntSeq arr){', '            if(arr.size > maxArraySize) throw new ArcRuntimeException("Array size too large: " + arr.size);', '            write.b((byte)6);', '            write.s((short)arr.size);', '            for(int i = 0; i < arr.size; i++){', '                write.i(arr.items[i]);', '        }else if(object instanceof Point2 p){', '            write.b((byte)7);', '            write.i(p.x);', '            write.i(p.y);', '        }else if(object instanceof Point2[] p){', "            //255 is the limit here, because it's a byte for some reason", '            if(p.length > 255) throw new ArcRuntimeException("Array size too large: " + p.length);', '            write.b((byte)8);', '            write.b(p.length);', '            for(Point2 point2 : p){', '                write.i(point2.pack());', '        }else if(object instanceof TechNode map){', '            write.b((byte)map.content.getContentType().ordinal());', '            write.s(map.content.id);', '        }else if(object instanceof Boolean b){', '            write.b((byte)10);', '            write.bool(b);', '        }else if(object instanceof Double d){', '            write.b((byte)11);', '            write.d(d);', '        }else if(object instanceof Building b){', '            write.b(12);', '            write.i(b.pos());', '        }else if(object instanceof BuildingBox b){', '            write.i(b.pos);', '        }else if(object instanceof LAccess l){', '            write.b((byte)13);', '            write.s(l.ordinal());', '        }else if(object instanceof byte[] b){', '            if(b.length > maxByteArraySize) throw new ArcRuntimeException("Array size too large: " + b.length);', '            write.b((byte)14);', '            write.i(b.length);', '            write.b(b);', '        }else if(object instanceof boolean[] b){', '            if(b.length > maxArraySize) throw new ArcRuntimeException("Array size too large: " + b.length);', '            write.b(16);', '            for(boolean bool : b){', '                write.bool(bool);', '        }else if(object instanceof Unit u){', '            write.b(17);', '            write.i(u.id);', '        }else if(object instanceof UnitBox u){', '        }else if(object instanceof Vec2[] vecs){', '            if(vecs.length > maxArraySize) throw new ArcRuntimeException("Array size too large: " + vecs.length);', '            write.b(18);', '            write.s(vecs.length);', '            for(Vec2 v : vecs){', '                write.f(v.x);', '                write.f(v.y);', '        }else if(object instanceof Vec2 v){', '            write.b((byte)19);', '        }else if(object instanceof Team t){', '            write.b((byte)20);', '            write.b(t.id);', '        }else if(object instanceof int[] i){', '            if(i.length > maxArraySize) throw new ArcRuntimeException("Array size too large: " + i.length);', '            write.b((byte)21);', '            writeInts(write, i);', '        }else if(object instanceof Object[] objs){', '            if(objs.length > maxArraySize) throw new ArcRuntimeException("Array size too large: " + objs.length);', '            write.b((byte)22);', '            write.i(objs.length);', '            for(Object obj : objs){', '                writeObject(write, obj);', '        }else if(object instanceof UnitCommand command){', '            write.b(23);', '            write.s(command.id);', '        }else if(object instanceof Bullet b || object instanceof Seq<?> s){ //write bullets as null', '            throw new IllegalArgumentException("Unknown object type: " + object.getClass());', 'public class TypeIO{']

INPUT_SYMBOLS = ['source_type_io_write_object_state_input.object', 'source_type_io_write_object_state_result.ops', 'source_type_io_write_object_state_result.throws', 'source_type_io_write_object_state_result.error']


class C08TypeIoWriteObjectTests(unittest.TestCase):
    def test_c08_type_io_write_object_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.writeObject(Writes, Object)', ledger['N2876']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2876']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_write_object_state', ledger['N2876']['godot_owner'])
        self.assertIn('/root/C08TypeIOWriteObjectProof', ledger['N2876']['runtime_proof'])
        for name in ['test_c08_type_io_write_object_registration', 'test_all_c08_type_io_write_object_input_evidence_is_exact', 'test_type_io_write_object_state', 'test_reference_graph_and_actual_c08_type_io_write_object']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2876']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_object_state'))
        self.assertTrue(ledger['N2876']['deferred_exprs'])

    def test_all_c08_type_io_write_object_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_object_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2876']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_write_object_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_type_io_write_object_state('), state_text.index('static func source_type_io_read_object_state('))
        self.assertIn('static func source_type_io_write_object_state(object: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_write_object(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOWriteObjectProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_WRITE_OBJECT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
