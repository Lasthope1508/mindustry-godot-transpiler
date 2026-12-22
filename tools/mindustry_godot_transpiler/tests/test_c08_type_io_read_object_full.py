import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadObjectFullProof.gd'

PROOF_KEYS = ['type_io_read_object_full_case_a', 'type_io_read_object_full_case_b', 'type_io_read_object_full_case_c', 'type_io_read_object_full_case_d', 'type_io_read_object_full_envelope', 'type_io_read_object_full_deterministic', 'type_io_read_object_full_stateless', 'type_io_read_object_full_case_e']

EXPECTED_EXPRS = ['    public static @Nullable Object readObject(Reads read, boolean box, @Nullable ContentMapper mapper, boolean safe, boolean allowArrays){', '        //use a much lower array size limit for build plans', '        int maxArraySize = safe ? TypeIO.maxArraySize : 200;', '            case 4 -> {', '                byte exists = read.b();', '                if(exists != 0){', '                    //in a safe context, strings can only be 1200 chars', '                    yield read.str(safe ? 1200 : 0);', '                    yield null;', '            case 5 -> mapper == null ? content.getByID(ContentType.all[read.b()], read.s()) : mapper.get(ContentType.all[read.b()], read.s());', '            case 6 -> {', '                if(!allowArrays) throw new RuntimeException("Nested arrays are not allowed");', '                short len = read.s();', '                if(len > maxArraySize) throw new RuntimeException("Invalid array size: " + len);', '                IntSeq arr = new IntSeq(len);', '                for(int i = 0; i < len; i ++) arr.add(read.i());', '                yield arr;', '            case 7 -> new Point2(read.i(), read.i());', '            case 8 -> {', '                int len = read.ub();', '                Point2[] out = new Point2[len];', '                for(int i = 0; i < len; i ++) out[i] = Point2.unpack(read.i());', '                yield out;', '            case 9 -> content.<UnlockableContent>getByID(ContentType.all[read.b()], read.s()).techNode;', '            case 12 -> !box ? world.build(read.i()) : new BuildingBox(read.i());', '            case 13 -> LAccess.all[read.s()];', '            case 14 -> {', '                int len = read.i();', '                if(len > maxByteArraySize) throw new RuntimeException("Invalid array size: " + len);', '                byte[] bytes = new byte[len];', '                read.b(bytes);', '                yield bytes;', '            //unit command', '            case 15 -> {', '                read.b();', '                yield null;', '            case 16 -> {', '                boolean[] bools = new boolean[len];', '                for(int i = 0; i < len; i ++) bools[i] = read.bool();', '                yield bools;', '            case 17 -> !box ? Groups.unit.getByID(read.i()) : new UnitBox(read.i());', '            case 18 -> {', '                int len = read.s();', '                Vec2[] out = new Vec2[len];', '                for(int i = 0; i < len; i ++) out[i] = new Vec2(read.f(), read.f());', '            case 19 -> new Vec2(read.f(), read.f());', '            case 20 -> Team.all[read.ub()];', '            case 21 -> readInts(read);', '            case 22 -> {', '                Object[] objs = new Object[len];', '                for(int i = 0; i < len; i++){', '                    objs[i] = readObject(read, box, mapper, safe, false);', '                yield objs;', '            case 23 -> content.unitCommand(read.us());', '            default -> throw new IllegalArgumentException("Unknown object type: " + type);', 'public class TypeIO{']

INPUT_SYMBOLS = ['source_type_io_read_object_full_state_input.stream', 'source_type_io_read_object_full_state_result.result', 'source_type_io_read_object_full_state_result.reads_consumed', 'source_type_io_read_object_full_state_result.throws', 'source_type_io_read_object_full_state_result.error']


class C08TypeIoReadObjectFullTests(unittest.TestCase):
    def test_c08_type_io_read_object_full_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.readObject(Reads, boolean, ContentMapper, boolean, boolean)', ledger['N2877']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2877']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_read_object_full_state', ledger['N2877']['godot_owner'])
        self.assertIn('/root/C08TypeIOReadObjectFullProof', ledger['N2877']['runtime_proof'])
        for name in ['test_c08_type_io_read_object_full_registration', 'test_all_c08_type_io_read_object_full_input_evidence_is_exact', 'test_type_io_read_object_full_state', 'test_reference_graph_and_actual_c08_type_io_read_object_full']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2877']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_object_full_state'))
        self.assertTrue(ledger['N2877']['deferred_exprs'])

    def test_all_c08_type_io_read_object_full_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_object_full_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2877']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_object_full_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_type_io_read_object_safe_flag_state('), state_text.index('static func source_type_io_read_object_full_state('))
        self.assertIn('static func source_type_io_read_object_full_state(stream: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_object_full(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadObjectFullProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_OBJECT_FULL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
