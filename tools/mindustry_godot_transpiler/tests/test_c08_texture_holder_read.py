import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TextureHolderReadProof.gd'

PROOF_KEYS = ['string_branch_wins', 'content_branch', 'building_branch', 'default_white', 'content_null_value', 'building_null_value', 'short_circuit_flags', 'json_param_ignored']

EXPECTED_EXPRS = ['        @Override', '        public void read(Json json, JsonValue jsonData){', '            if(jsonData.has("string")){', '                value = jsonData.get("string").asString();', '            }else if(jsonData.has("content")){', '                value = content.byName(jsonData.get("content").asString());', '            }else if(jsonData.has("building")){', '                value = world.build(jsonData.get("building").asInt());', '            }else{', '                value = "white";']

INPUT_SYMBOLS = ['source_map_objectives_texture_holder_read_state_input.json_data', 'source_map_objectives_texture_holder_read_state_input.content_result', 'source_map_objectives_texture_holder_read_state_input.building_result', 'source_map_objectives_texture_holder_read_state_result.value', 'source_map_objectives_texture_holder_read_state_result.branch', 'source_map_objectives_texture_holder_read_state_result.content_checked', 'source_map_objectives_texture_holder_read_state_result.building_checked']


class C08TextureHolderReadTests(unittest.TestCase):
    def test_c08_texture_holder_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.TextureHolder.read(Json,JsonValue)', ledger['N2842']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2842']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_texture_holder_read_state', ledger['N2842']['godot_owner'])
        self.assertIn('/root/C08TextureHolderReadProof', ledger['N2842']['runtime_proof'])
        for name in ['test_c08_texture_holder_read_registration', 'test_all_c08_texture_holder_read_input_evidence_is_exact', 'test_texture_holder_read_state', 'test_reference_graph_and_actual_c08_texture_holder_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2842']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_texture_holder_read_state'))
        self.assertTrue(ledger['N2842']['deferred_exprs'])

    def test_all_c08_texture_holder_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_texture_holder_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2842']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_texture_holder_read_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_objectives_texture_holder_read_state(', state)
        self.assertLess(state.index('static func source_map_objectives_texture_holder_write_state('), state.index('static func source_map_objectives_texture_holder_read_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_texture_holder_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TextureHolderReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TEXTURE_HOLDER_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
