import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsReadFiltersProof.gd'

PROOF_KEYS = ['read_filters_default_scatter', 'read_filters_short_circuit', 'read_filters_empty_string_default', 'read_filters_json_result', 'read_filters_json_throw_default', 'read_filters_null_skips_json', 'read_filters_ores_appended', 'read_filters_keys']

EXPECTED_EXPRS = ['    public Seq<GenerateFilter> readFilters(String str){', '        if(str == null || str.isEmpty()){', '                if(block.isFloor() && block.inEditor && block.asFloor().decoration != Blocks.air){', '            addDefaultOres(filters);', '                return JsonIO.read(Seq.class, str);', '                return readFilters("");']

INPUT_SYMBOLS = ['source_maps_read_filters_state_input.str_present', 'source_maps_read_filters_state_input.str_value', 'source_maps_read_filters_state_input.blocks', 'source_maps_read_filters_state_input.json_result', 'source_maps_read_filters_state_input.json_throws', 'source_maps_read_filters_state_input.default_ores', 'source_maps_read_filters_state_result.filters', 'source_maps_read_filters_state_result.ops', 'source_maps_read_filters_state_result.source', 'source_maps_read_filters_state_result.floor_checked', 'source_maps_read_filters_state_result.editor_checked', 'source_maps_read_filters_state_result.decoration_checked']


class C08MapsReadFiltersTests(unittest.TestCase):
    def test_c08_maps_read_filters_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.readFilters(String)', ledger['N2831']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2831']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_read_filters_state', ledger['N2831']['godot_owner'])
        self.assertIn('/root/C08MapsReadFiltersProof', ledger['N2831']['runtime_proof'])
        for name in ['test_c08_maps_read_filters_registration', 'test_all_c08_maps_read_filters_input_evidence_is_exact', 'test_maps_read_filters_state', 'test_reference_graph_and_actual_c08_maps_read_filters']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2831']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_read_filters_state'))
        self.assertTrue(ledger['N2831']['deferred_exprs'])

    def test_all_c08_maps_read_filters_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_read_filters_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2831']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_read_filters_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_maps_read_filters_state(str_present: bool, str_value: String, blocks: Array, json_result: Variant, json_throws: bool, default_ores: Array) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_maps_read_filters_state('),
            state.index('static func source_maps_add_default_ores_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_read_filters(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsReadFiltersProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_READ_FILTERS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
