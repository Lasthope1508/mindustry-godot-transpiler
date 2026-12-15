import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapLocalesReadProof.gd'

PROOF_KEYS = ['map_locales_read_basic', 'map_locales_read_empty', 'map_locales_read_no_children', 'map_locales_read_child_overwrite', 'map_locales_read_locale_overwrite', 'map_locales_read_null_value', 'map_locales_read_count', 'map_locales_read_fresh_maps']

EXPECTED_EXPRS = ['    public void read(Json json, JsonValue jsonData){', '        for(JsonValue value : jsonData){', '            StringMap map = new StringMap();', '            for(JsonValue child = value.child; child != null; child = child.next){', '                map.put(child.name, json.readValue(String.class, null, child));', '            }', '            put(value.name, map);', '        }', '    }']

INPUT_SYMBOLS = ['source_map_locales_read_state_input.values', 'source_map_locales_read_state_result.locales', 'source_map_locales_read_state_result.count']


class C08MapLocalesReadTests(unittest.TestCase):
    def test_c08_map_locales_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapLocales.read(Json,JsonValue)', ledger['N2799']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2799']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_map_locales_read_state', ledger['N2799']['godot_owner'])
        self.assertIn('/root/C08MapLocalesReadProof', ledger['N2799']['runtime_proof'])
        for name in ['test_c08_map_locales_read_registration', 'test_all_c08_map_locales_read_input_evidence_is_exact', 'test_map_locales_read_state', 'test_reference_graph_and_actual_c08_map_locales_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2799']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_read_state'))
        self.assertTrue(ledger['N2799']['deferred_exprs'])

    def test_all_c08_map_locales_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_map_locales_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/MapLocales.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2799']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_locales_read_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_locales_read_state(values: Array) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_map_locales_write_state('),
            state.index('static func source_map_locales_read_state('),
        )
        self.assertLess(
            state.index('static func source_map_locales_read_state('),
            state.index('static func source_map_locales_copy_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_locales_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapLocalesReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_LOCALES_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
