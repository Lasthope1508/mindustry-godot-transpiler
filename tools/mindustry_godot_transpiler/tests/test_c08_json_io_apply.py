import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceJsonIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08JsonIOApplyProof.gd'

PROOF_KEYS = ['element_types_first', 'serializers_order', 'class_tags_builtin', 'camelize_replace_all', 'null_json_throws', 'empty_filters', 'ops_order', 'completed_true']

EXPECTED_EXPRS = ['    static void apply(Json json){', '        json.setElementType(Rules.class, "spawns", SpawnGroup.class);', '        json.setElementType(Rules.class, "loadout", ItemStack.class);', '        json.setSerializer(MusicContainer.class, new Serializer<>(){', '        json.setSerializer(Color.class, new Serializer<>(){', '        json.setSerializer(Sector.class, new Serializer<>(){', '        json.setSerializer(SectorPreset.class, new Serializer<>(){', '        json.setSerializer(Liquid.class, new Serializer<>(){', '        json.setSerializer(Attribute.class, new Serializer<>(){', '        json.setSerializer(Item.class, new Serializer<>(){', '        json.setSerializer(Team.class, new Serializer<>(){', '        json.setSerializer(Block.class, new Serializer<>(){', '        json.setSerializer(Planet.class, new Serializer<>(){', '        json.setSerializer(Weather.class, new Serializer<>(){', '        json.setSerializer(UnitType.class, new Serializer<>(){', '        json.setSerializer(ItemStack.class, new Serializer<>(){', '        json.setSerializer(UnlockableContent.class, new Serializer<>(){', '        json.setSerializer(MapObjectives.class, new Serializer<>(){', '        //use short names for all filter types', '        for(var filter : Maps.allFilterTypes){', '            var i = filter.get();', '            json.addClassTag(Strings.camelize(i.getClass().getSimpleName().replace("Filter", "")), i.getClass());']

INPUT_SYMBOLS = ['source_json_io_apply_state_input.json_present', 'source_json_io_apply_state_input.filter_simple_names', 'source_json_io_apply_state_result.ops', 'source_json_io_apply_state_result.element_types', 'source_json_io_apply_state_result.serializers', 'source_json_io_apply_state_result.class_tags', 'source_json_io_apply_state_result.error', 'source_json_io_apply_state_result.completed']


class C08JsonIoApplyTests(unittest.TestCase):
    def test_c08_json_io_apply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('JsonIO.apply(Json)', ledger['N2874']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2874']['source_symbols'])
        self.assertIn('SourceJsonIOState.source_json_io_apply_state', ledger['N2874']['godot_owner'])
        self.assertIn('/root/C08JsonIOApplyProof', ledger['N2874']['runtime_proof'])
        for name in ['test_c08_json_io_apply_registration', 'test_all_c08_json_io_apply_input_evidence_is_exact', 'test_json_io_apply_state', 'test_reference_graph_and_actual_c08_json_io_apply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2874']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceJsonIOState.source_json_io_apply_state'))
        self.assertTrue(ledger['N2874']['deferred_exprs'])

    def test_all_c08_json_io_apply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceJsonIOState.source_json_io_apply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/JsonIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2874']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_json_io_apply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_json_io_class_tag_state('), state_text.index('static func source_json_io_apply_state('))
        self.assertLess(state_text.index('static func source_json_io_apply_state('), state_text.index('static func source_json_io_serializer_music_container_write_state('))
        self.assertIn('static func source_json_io_apply_state(json_present: bool, filter_simple_names: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_json_io_apply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08JsonIOApplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_JSON_IO_APPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
