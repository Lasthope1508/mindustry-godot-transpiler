import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapFiltersProof.gd'

PROOF_KEYS = ['legacy_empty', 'build_83_reads', 'build_missing_reads', 'genfilters_present_reads', 'result_identity', 'ops_genfilters', 'build_82_with_genfilters', 'tags_not_mutated']
EXPECTED_EXPRS = ['    public Seq<GenerateFilter> filters(){', '        if(tags.getInt("build", -1) < 83 && tags.getInt("build", -1) != -1 && tags.get("genfilters", "").isEmpty()){', '            return Seq.with();', '        return maps.readFilters(tags.get("genfilters", ""));']
SYMBOLS = ['source_map_filters_state_input.tags', 'source_map_filters_state_input.read_filters_result', 'source_map_filters_state_result.filters', 'source_map_filters_state_result.legacy_empty', 'source_map_filters_state_result.ops']


class C08MapFiltersTests(unittest.TestCase):
    def test_c08_map_filters_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Map.filters()', ledger['N2744']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2744']['source_symbols'])
        self.assertIn('SourceMapState.source_map_filters_state', ledger['N2744']['godot_owner'])
        self.assertIn('/root/C08MapFiltersProof', ledger['N2744']['runtime_proof'])
        for name in ['test_c08_map_filters_registration', 'test_all_c08_map_filters_input_evidence_is_exact', 'test_map_filters_state', 'test_reference_graph_and_actual_c08_map_filters']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2744']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapState.source_map_filters_state'))
        self.assertTrue(ledger['N2744']['deferred_exprs'])

    def test_all_c08_map_filters_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_filters_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2744']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_filters_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_map_filters_state(', state)
        self.assertLess(state.index('static func source_map_apply_rules_state('), state.index('static func source_map_filters_state('))
        self.assertLess(state.index('static func source_map_filters_state('), state.index('static func source_map_name_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_filters(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapFiltersProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_FILTERS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
