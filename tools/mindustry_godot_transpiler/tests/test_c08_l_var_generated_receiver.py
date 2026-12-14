"""N3014: constructor-backed LVar object/number state machine, not projections."""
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
from lvar_value_compatibility_fixture import without_lvar_value_abi

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
RELATIVE = Path('mindustry/logic/LVar.gd')
JAVA = ROOT / 'mindustry-upstream/core/src/mindustry/logic/LVar.java'
BASELINE = 'e01dc2f6734affcd32543922a229fa7efafc1665389dc34d84f88af24a41522a'
METHODS = {'obj': 1, 'bool': 3, 'num': 4, 'numOrNan': 5, 'setbool': 10,
           'setnum': 11, 'setobj': 12, 'setconst': 13, 'invalid': 15}
FIELDS = ['name', 'id', 'isobj', 'constant', 'objval', 'numval', 'syncTime']
FLAGS = set('receiver_constructor_present constructors_exact_defaults constructors_explicit_values '
            'nullable_name no_noarg_constructor final_name_metadata seven_source_fields '
            'fresh_instances_independent constructor_abi getter_abi setter_abi static_invalid_abi '
            'object_reference_identity object_null_mode stale_object_ignored false_like_nonnull '
            'setconst_nonconstant setconst_constant setconst_preserves_constant '
            'setobj_constant_noop setnum_constant_noop setbool_constant_noop '
            'finite_roundtrip signed_zero subnormal binary64_not_binary32 invalid_static '
            'invalid_setnum_stale_numeric numeric_invalid_zero numeric_invalid_bool '
            'object_null_nan object_nonnull_one threshold_binary64_neighbors '
            'getters_preserve_all_fields setters_preserve_unrelated independent_mutations '
            'setbool_virtual_same_receiver setbool_virtual_exactly_once setbool_virtual_arguments '
            'setbool_override_no_base_mutation static_binding_ignores_hidden_static '
            'mixed_transition_sequence sync_time_int64 id_int32_extremes '
            'inspection_constructor_required_name inspection_method_bridge '
            'registry_valid one_headquarter_per_ssot matches'.split())


def emit(root, source=None, relative='mindustry/logic/LVar.java'):
    target = root / 'source' / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(JAVA.read_text(encoding='utf8') if source is None else source, encoding='utf8')
    output = root / 'classes'
    return output, emit_gdscript_classes(root / 'source', output)


class C08LVarGeneratedReceiverTests(unittest.TestCase):
    def test_source_named_fields_and_required_constructor(self):
        with tempfile.TemporaryDirectory() as temporary:
            output, result = emit(Path(temporary))
            self.assertEqual(result['failures'], [])
            source = (output / RELATIVE).read_text(encoding='utf8')
        self.assertEqual(re.findall(r'^var (\w+):', source, re.M), FIELDS)
        self.assertIn('func _init(name: Variant, id: int = -1, constant: bool = false):', source)
        self.assertIn('self.name = name', source)
        self.assertIn('var numval: float = 0.0', source)
        self.assertNotIn('static var ', source)
        self.assertNotIn('Dictionary', source)

    def test_method_abi_and_real_receiver_binding(self):
        with tempfile.TemporaryDirectory() as temporary:
            output, _ = emit(Path(temporary))
            source = (output / RELATIVE).read_text(encoding='utf8')
        for name, index in METHODS.items():
            result = 'Variant' if name == 'obj' else 'bool' if name in ('bool', 'invalid') else 'float' if name in ('num', 'numOrNan') else 'void'
            prefix = 'static ' if name == 'invalid' else ''
            self.assertIn(f'{prefix}func java_method_{name}_{index}(_args: Array = []) -> {result}:', source)
        self.assertIn('self.java_method_setnum_11([1.0 if _args[0] else 0.0])', source)
        self.assertIn('load("res://src/generated/classes/mindustry/logic/LVar.gd").java_method_invalid_15([numval])', source)
        self.assertNotIn('self.java_method_invalid_15', source)

    def test_entire_source_drift_is_rejected(self):
        source = JAVA.read_text(encoding='utf8')
        mutations = [('public final String name;', 'public String name;'),
                     ('public double numval;', 'public float numval;'),
                     ('this(name, -1);', 'this(name, 0);'),
                     ('this(name, id, false);', 'this(name, id, true);'),
                     ('this.constant = constant;', 'this.constant = false;'),
                     ('return isobj ? objval : null;', 'return objval;'),
                     ('Math.abs(numval) >= 0.00001', 'Math.abs(numval) >= 0.0001'),
                     ('setnum(value ? 1 : 0);', 'setnum(value ? 0 : 1);'),
                     ('if(constant) return;', 'if(!constant) return;'),
                     ('objval = null;', 'numval = 0;'),
                     ('public static boolean invalid(double d)', 'public boolean invalid(double d)'),
                     ('Double.isNaN(d) || Double.isInfinite(d)', 'Double.isNaN(d)'),
                     ('public double numOrNan()', 'public float numOrNan()')]
        for old, new in mutations:
            with self.subTest(new=new), tempfile.TemporaryDirectory() as temporary:
                self.assertIn(old, source)
                with self.assertRaisesRegex(ValueError, 'LVar receiver route'):
                    emit(Path(temporary), source.replace(old, new, 1))
                self.assertFalse((Path(temporary) / 'classes' / RELATIVE).exists())

    def test_comments_and_whitespace_allow_same_source(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            left, _ = emit(Path(a))
            right, _ = emit(Path(b), '// harmless comment\n' + JAVA.read_text(encoding='utf8').replace('return isobj', 'return  /* source */ isobj'))
            self.assertEqual((left / RELATIVE).read_bytes(), (right / RELATIVE).read_bytes())

    def test_regeneration_and_unselected_stubs_preserved(self):
        current = (GENERATED / 'classes' / RELATIVE).read_text(encoding='utf8')
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            left, result = emit(Path(a))
            right, again = emit(Path(b))
            self.assertEqual(result['files'], [RELATIVE.as_posix()])
            self.assertEqual(result['files'], again['files'])
            self.assertEqual(result['failures'], again['failures'])
            self.assertEqual((left / RELATIVE).read_bytes(), (right / RELATIVE).read_bytes())
            self.assertEqual((left / RELATIVE).read_text(encoding='utf8'), current)
        current = without_lvar_value_abi(self, current)
        # Later N3017/N3018 wrappers are independently pinned against this slice
        # by their numeric-accessor/set preservation tests. Normalize later bodies
        # before this unchanged historical hash/credit assertion.
        for name, index in {'numf': 6, 'numfOrNan': 8, 'numi': 9, 'set': 14}.items():
            current, count = re.subn(r'(?ms)^func java_method_' + name + '_' + str(index) + r'\([^\n]*\n.*?(?=^(?:static )?func |\Z)',
                                    f'func java_method_{name}_{index}(_args: Array = []) -> Variant:\n\treturn null\n\n', current, count=1)
            self.assertEqual(count, 1)
        # Strip only this slice's allocation and selected bodies; all remaining
        # deferred wrappers and ALL metadata must match the original bytes.
        current, count = re.subn(r'(?ms)^var name:.*?(?=^func java_method_building_0)', '', current, count=1)
        self.assertEqual(count, 1)
        for name, index in METHODS.items():
            current, count = re.subn(r'(?ms)^(?:static )?func java_method_' + name + '_' + str(index) + r'\([^\n]*\n.*?(?=^(?:static )?func |\Z)',
                                    f'func java_method_{name}_{index}(_args: Array = []) -> Variant:\n\treturn null\n\n', current, count=1)
            self.assertEqual(count, 1)
        self.assertEqual(hashlib.sha256(current.encode()).hexdigest(), BASELINE)

    def test_route_is_exact_source_class(self):
        with tempfile.TemporaryDirectory() as temporary:
            output, _ = emit(Path(temporary), relative='elsewhere/LVar.java')
            self.assertNotIn('func _init(', (output / RELATIVE).read_text(encoding='utf8'))

    def test_ssot_credits_nine_methods_and_constructor_prerequisites(self):
        ledger = json.loads((GENERATED / 'source_slice_ledger.json').read_text(encoding='utf8'))['slices']['N3014']
        self.assertEqual(ledger['source_method_credit'], 9)
        self.assertEqual(ledger['generated_fields'], FIELDS)
        self.assertEqual(ledger['constructor_overloads'], 3)
        self.assertEqual(set(ledger['generated_owners']), {f'LVar.java_method_{name}_{index}' for name, index in METHODS.items()})
        registry = json.loads((GENERATED / 'source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
        for field in FIELDS:
            self.assertEqual(registry['source_l_var_receiver.' + field]['source_slice'], 'N3014')

    def test_reference_graph_and_actual_lvar_state_machine(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 7777))
        run = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene',
                              'tools/runtime_proofs/C08LVarGeneratedReceiverProof.tscn', '--quit-after', '300'],
                             capture_output=True, text=True, encoding='utf8', errors='replace', timeout=180)
        output = run.stdout + run.stderr
        self.assertEqual(run.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        rows = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08L_VAR_GENERATED_RECEIVER_PROOF ')]
        self.assertEqual(len(rows), 1, output)
        self.assertEqual(set(rows[0]), FLAGS)
        self.assertTrue(all(value is True for value in rows[0].values()), rows[0])


if __name__ == '__main__':
    unittest.main()
