import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
OWNERS = ['SourceColorMapperState.source_color_mapper_get_state', 'SourceColorMapperState.source_color_mapper_load_state']
PROOF_KEYS = [
    'get_present_block_identity', 'get_absent_uses_air_identity',
    'get_present_null_preserved', 'get_zero_key_present_null_preserved',
    'get_signed_color_key', 'get_does_not_mutate_map',
    'load_clears_previous_entries', 'load_retains_map_identity',
    'load_retains_block_identity', 'load_duplicate_last_block_wins',
    'load_forces_opaque_black_air_after_rows', 'load_empty_blocks_only_black_air',
    'load_replaces_contents_on_reload', 'load_zero_and_signed_color_keys',
    'load_does_not_mutate_input_rows', 'loaded_missing_lookup_uses_air',
]


def read(name, key):
    return json.loads((GENERATED / name).read_text(encoding='utf-8'))[key]


def source_text(source):
    upstream = 'arc-upstream' if source.startswith('arc-core/') else 'mindustry-upstream'
    return (ROOT / upstream / source).read_text(encoding='utf-8')


class C08ColorMapperTests(unittest.TestCase):
    def test_c08_color_mapper_registration(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3001' in ledger, 'N3001 ColorMapper bundle has not been registered')
        entry = ledger['N3001']
        self.assertEqual(entry['java_source'], 'core/src/mindustry/world/ColorMapper.java')
        self.assertEqual(entry['java_method'], 'ColorMapper.get(int color)/ColorMapper.load()')
        self.assertEqual(entry['godot_owner'], OWNERS[0])
        self.assertEqual(entry['runtime_proof'], '/root/C08ColorMapperProof')
        symbols = read('source_symbol_registry.json', 'symbols')
        self.assertEqual({symbols[k]['godot_owner'] for k in entry['source_symbols']}, set(OWNERS))
        self.assertTrue(entry['deferred_exprs'])
        self.assertTrue((ROOT / 'godot-mindustry/src/game/SourceColorMapperState.gd').is_file())

    def test_all_c08_color_mapper_evidence_is_exact(self):
        ledger = read('source_slice_ledger.json', 'slices')
        self.assertTrue('N3001' in ledger, 'N3001 source evidence is absent')
        entry = ledger['N3001']
        for expr in entry['exact_exprs']:
            with self.subTest(expr=expr):
                self.assertIn(expr, source_text(entry['java_source']))
        symbols = read('source_symbol_registry.json', 'symbols')
        for name in entry['source_symbols']:
            with self.subTest(symbol=name):
                symbol = symbols[name]
                self.assertIn(symbol['java_expr'], source_text(symbol['java_source']))

    def test_color_mapper_contract_projection_and_constant_evidence(self):
        contracts = read('source_api_contracts.json', 'contracts')
        schemas = read('source_state_schema.json', 'schemas')
        self.assertTrue(all(owner in contracts for owner in OWNERS), 'ColorMapper contracts are absent')
        self.assertEqual([p['name'] for p in contracts[OWNERS[0]]['params']], ['color2block', 'color', 'air'])
        self.assertEqual([p['name'] for p in contracts[OWNERS[1]]['params']], ['color2block', 'blocks', 'air'])
        self.assertEqual(contracts[OWNERS[0]]['return_keys'], ['block'])
        self.assertEqual(contracts[OWNERS[1]]['return_keys'], ['color2block'])
        inputs = schemas['source_color_mapper_load_state_input']['keys']
        self.assertEqual(inputs['blocks']['type'], 'Array')
        self.assertEqual(inputs['blocks']['schema'], 'source_color_mapper_block_color')
        rows = schemas[inputs['blocks']['schema']]['keys']
        self.assertEqual(set(rows), {'block', 'rgba'})
        self.assertEqual(rows['block']['type'], 'Variant')
        self.assertEqual(rows['rgba']['type'], 'int')
        self.assertIn('precomputed', rows['rgba']['rule'])
        constants = schemas['source_color_mapper_constants']['keys']
        self.assertEqual(set(constants), {'opaque_black_rgba'})
        self.assertEqual(constants['opaque_black_rgba']['java_source'], 'arc-core/src/arc/graphics/Color.java')
        self.assertIn('255', constants['opaque_black_rgba']['rule'])
        self.assertIn('void', contracts[OWNERS[1]]['rule'])
        proof = (ROOT / 'godot-mindustry/tools/runtime_proofs/C08ColorMapperProof.gd').read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(proof_key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_color_mapper(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot, 'Actual Godot executable required')
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ColorMapperProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_COLOR_MAPPER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(proof_key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
