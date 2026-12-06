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

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
BLOCK = Path('mindustry/world/Block.gd')
PLAN = Path('mindustry/entities/units/BuildPlan.gd')
JAVA_BLOCK = ROOT / 'mindustry-upstream/core/src/mindustry/world/Block.java'
JAVA_PLAN = ROOT / 'mindustry-upstream/core/src/mindustry/entities/units/BuildPlan.java'
OLD_BLOCK = 'eb1f29efe8f5bdfea84cf6604f72c7828ef8f53e6955453ffe6e9c40288e5a2b'
OLD_PLAN = 'e756636a325f7eef82e2108bf0b24800fb43a31b476861d8692e960503e1bdbc'
FIELD_FLAGS = {'property_exists_float', 'initial_zero_a', 'initial_zero_b', 'instances_distinct', 'write_a_observed', 'b_preserved_after_a', 'write_b_observed', 'a_preserved_after_b', 'alias_same_receiver', 'alias_mutation_observed', 'derived_inherits_offset', 'derived_mutation_observed', 'base_preserved_after_derived', 'fresh_zero_after_mutation', 'java_ctor_metadata_preserved', 'registry_valid', 'one_headquarter_per_ssot', 'matches'}
ROWS = ['null_normal', 'offset_normal', 'negative', 'max', 'min', 'positive_wrap', 'negative_wrap', 'cancellation', 'fractional_round', 'nan', 'positive_inf', 'negative_inf', 'signed_zero', 'negative_subnormal']
SHARED_FLAGS = {'axes_independent', 'coordinate_mutations_observed', 'offset_mutations_observed', 'block_reference_swaps_observed', 'distinct_plan_receivers', 'distinct_block_receivers', 'context_fields_ignored', 'exact_zeroarg_float_abi', 'receiver_state_unchanged'}
FLAGS = FIELD_FLAGS | SHARED_FLAGS | {'field_special_values_preserved'} | {axis + '_' + row for axis in ('x', 'y') for row in ROWS}


def emit(root, block=None, plan=None, block_path='mindustry/world/Block.java', plan_path='mindustry/entities/units/BuildPlan.java'):
    for path, source, text in [(block_path, JAVA_BLOCK, block), (plan_path, JAVA_PLAN, plan)]:
        target = root / 'source' / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(source.read_text(encoding='utf8') if text is None else text, encoding='utf8')
    output = root / 'classes'
    return output, emit_gdscript_classes(root / 'source', output)


class C08BuildPlanGeneratedPositionTests(unittest.TestCase):
    def test_selective_regeneration_is_deterministic_and_checked_in(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            first, result = emit(Path(a))
            second, again = emit(Path(b))
            self.assertEqual(result['failures'], [])
            self.assertEqual(set(result['files']), {BLOCK.as_posix(), PLAN.as_posix()})
            self.assertEqual(result['files'], again['files'])
            for relative in (BLOCK, PLAN):
                self.assertEqual((first / relative).read_bytes(), (second / relative).read_bytes())
                self.assertEqual((first / relative).read_text(encoding='utf8'), (GENERATED / 'classes' / relative).read_text(encoding='utf8'))
            self.assertIn('var offset: float = 0.0', (first / BLOCK).read_text(encoding='utf8'))
            self.assertIn('-> float:', (first / PLAN).read_text(encoding='utf8'))

    def test_actual_receiver_field_and_typed_zero_source_arg_methods(self):
        block = (GENERATED / 'classes' / BLOCK).read_text(encoding='utf8')
        plan = (GENERATED / 'classes' / PLAN).read_text(encoding='utf8')
        self.assertEqual(block.count('\nvar offset: float = 0.0'), 1)
        self.assertNotIn('static var offset', block)
        self.assertNotIn('func _init(', block)
        for axis, index in [('x', 9), ('y', 10)]:
            signature = 'func java_method_draw' + axis + '_' + str(index) + '(_args: Array = []) -> float:'
            self.assertIn(signature, plan)
            body = re.search(r'(?ms)^' + re.escape(signature) + r'\n(.*?)(?=^func |\Z)', plan).group(1)
            self.assertIn('assert(_args.size() == 0', body)
            self.assertIn(axis + ' * int(source_world_defaults.TILESIZE)', body)
            self.assertIn('block.offset', body)
            self.assertIn('0.0 if block == null', body)
            self.assertNotIn('Dictionary', body)
            self.assertNotIn('.new(', body)

    def test_every_unrelated_generated_byte_is_preserved(self):
        block = (GENERATED / 'classes' / BLOCK).read_text(encoding='utf8')
        insertion = '\n\nvar offset: float = 0.0'
        self.assertEqual(block.count(insertion), 1)
        self.assertEqual(hashlib.sha256(block.replace(insertion, '', 1).encode()).hexdigest(), OLD_BLOCK)
        self.assertEqual(len(re.findall(r'^func ', block, re.M)), 135)
        plan = (GENERATED / 'classes' / PLAN).read_text(encoding='utf8')
        preload = 'const source_world_defaults := preload("res://src/game/SourceWorldDefaults.gd")\n'
        self.assertEqual(plan.count(preload), 1)
        plan = plan.replace(preload, '', 1)
        # Later generated getters delegate to these methods. Reconstruct this
        # slice's historical baseline without changing its hash assertion.
        for axis, index in [('X', 15), ('Y', 16)]:
            name = 'java_method_get' + axis + '_' + str(index)
            plan, count = re.subn(r'(?ms)^func ' + name + r'\([^\n]*\n.*?(?=^func |\Z)', 'func ' + name + '(_args: Array = []) -> Variant:\n\treturn null\n\n', plan, count=1)
            self.assertEqual(count, 1)
        for axis, index in [('x', 9), ('y', 10)]:
            name = 'java_method_draw' + axis + '_' + str(index)
            plan, count = re.subn(r'(?ms)^func ' + name + r'\([^\n]*\n.*?(?=^func |\Z)', 'func ' + name + '(_args: Array = []) -> Variant:\n\treturn null\n\n', plan, count=1)
            self.assertEqual(count, 1)
        self.assertEqual(hashlib.sha256(plan.encode()).hexdigest(), OLD_PLAN)

    def test_source_drift_is_rejected_before_selected_file_is_written(self):
        block = JAVA_BLOCK.read_text(encoding='utf8')
        plan = JAVA_PLAN.read_text(encoding='utf8')
        cases = [('block', 'public float offset = 0f;', 'public float offset = 1f;'), ('block', 'public float offset = 0f;', 'public static float offset = 0f;'), ('block', 'public float offset = 0f;', 'public double offset = 0f;'), ('block', 'public float offset = 0f;', 'public float differentOffset = 0f;'), ('block', 'super(name);', 'super(name); offset = 7f;'), ('plan', 'return x*tilesize + (block == null ? 0 : block.offset);', 'return x*tilesize;'), ('plan', 'return y*tilesize + (block == null ? 0 : block.offset);', 'return x*tilesize + (block == null ? 0 : block.offset);'), ('plan', 'public float drawx()', 'public static float drawx()'), ('plan', 'public float drawy()', 'public double drawy()'), ('plan', 'public float drawx()', 'public float drawx(int value)')]
        for kind, old, new in cases:
            with self.subTest(kind=kind, replacement=new), tempfile.TemporaryDirectory() as temporary:
                source = block if kind == 'block' else plan
                self.assertIn(old, source)
                with self.assertRaisesRegex(ValueError, 'Block offset receiver|BuildPlan receiver route'):
                    emit(Path(temporary), **{kind: source.replace(old, new, 1)})
                target = BLOCK if kind == 'block' else PLAN
                self.assertFalse((Path(temporary) / 'classes' / target).exists())

    def test_comments_whitespace_and_exact_source_selection(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            first, _ = emit(Path(a))
            second, _ = emit(Path(b), block=JAVA_BLOCK.read_text(encoding='utf8').replace('public float offset = 0f;', 'public /* } offset = 7f; */ float offset = 0f;'), plan=JAVA_PLAN.read_text(encoding='utf8').replace('x*tilesize', 'x /* harmless */ * tilesize'))
            for target in (BLOCK, PLAN):
                self.assertEqual((first / target).read_bytes(), (second / target).read_bytes())
        with tempfile.TemporaryDirectory() as temporary:
            output, _ = emit(Path(temporary), block_path='other/Block.java', plan_path='other/BuildPlan.java')
            self.assertNotIn('var offset:', (output / BLOCK).read_text(encoding='utf8'))
            self.assertNotIn('source_world_defaults', (output / PLAN).read_text(encoding='utf8'))
        # An unrelated standalone-method fixture requests the historical helper
        # projection, not the new actual receiver/field integration.
        legacy = 'package mindustry.world; public class Block{ public boolean outputsItems(){ return hasItems; } }'
        with tempfile.TemporaryDirectory() as temporary:
            output, result = emit(Path(temporary), block=legacy)
            self.assertEqual(result['failures'], [])
            text = (output / BLOCK).read_text(encoding='utf8')
            self.assertNotIn('var offset:', text)
            self.assertIn('func java_method_outputsItems_0(_args: Array = []) -> Variant:', text)
        # An explicit field OR any receiver ancestry still selects the strict
        # complete-class guard; partial candidates must never emit new storage.
        for declaration in ['public class Block{ public float offset = 0f; }', 'public class Block extends UnlockableContent{}', 'public class Block implements Senseable{}']:
            with self.subTest(declaration=declaration), tempfile.TemporaryDirectory() as temporary:
                with self.assertRaisesRegex(ValueError, 'Block offset receiver'):
                    emit(Path(temporary), block='package mindustry.world; ' + declaration)
                self.assertFalse((Path(temporary) / 'classes' / BLOCK).exists())

    def test_registration_has_two_methods_zero_field_credit_and_explicit_twin(self):
        ledger = json.loads((GENERATED / 'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        self.assertIn('N3012', ledger)
        row = ledger['N3012']
        self.assertEqual(row['source_method_credit'], 2)
        self.assertEqual(row['generated_fields'], ['Block.offset'])
        self.assertEqual(row['generated_owners'], ['BuildPlan.java_method_drawx_9', 'BuildPlan.java_method_drawy_10'])
        self.assertTrue(any('N2330' in x and 'twin' in x.lower() for x in row['deferred_exprs']))
        registry = json.loads((GENERATED / 'source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
        for key in ['source_block_offset.generated_receiver', 'source_build_plan_drawx.generated_receiver', 'source_build_plan_drawy.generated_receiver', 'source_build_plan_position.tilesize_integer_adapter']:
            self.assertEqual(registry[key]['source_slice'], 'N3012')
        self.assertEqual(registry['source_block_offset.generated_receiver']['field_method_credit'], 0)

    def test_pinned_integer_tile_constant_and_independent_native_oracle_matrix(self):
        self.assertIn('public static final int tilesize = 8;', (ROOT / 'mindustry-upstream/core/src/mindustry/Vars.java').read_text(encoding='utf8'))
        self.assertIn('const TILESIZE := 8.0', (ROOT / 'godot-mindustry/src/game/SourceWorldDefaults.gd').read_text(encoding='utf8'))
        proof = (ROOT / 'godot-mindustry/tools/runtime_proofs/C08BuildPlanGeneratedPositionProof.gd').read_text(encoding='utf8')
        for value in ['2147483647', '-2147483648', '268435456', '-268435457', '16777217', '0x4101999a', '0x80000001']:
            self.assertIn(value, proof)
        self.assertNotIn('is_equal_approx', proof)
        self.assertEqual(len(FLAGS), 56)

    def test_reference_graph_and_actual_generated_position(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 7777))
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BuildPlanGeneratedPositionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        rows = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BUILD_PLAN_GENERATED_POSITION_PROOF ')]
        self.assertEqual(len(rows), 1, output)
        self.assertEqual(set(rows[0]), FLAGS)
        self.assertTrue(all(value is True for value in rows[0].values()), rows[0])


if __name__ == '__main__':
    unittest.main()
