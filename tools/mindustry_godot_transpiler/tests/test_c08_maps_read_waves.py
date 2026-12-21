import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsReadWavesProof.gd'

PROOF_KEYS = ['key_1', 'key_2', 'key_3', 'key_4', 'key_5', 'key_6', 'key_7', 'key_8']

EXPECTED_EXPRS = ['    public Seq<SpawnGroup> readWaves(String str){', '        return str == null ? null : str.equals("[]") ? new Seq<>() : Seq.with(JsonIO.json.fromJson(SpawnGroup[].class, str));']

INPUT_SYMBOLS = ['source_maps_read_waves_state_input.str_present', 'source_maps_read_waves_state_input.str_value', 'source_maps_read_waves_state_input.json_result', 'source_maps_read_waves_state_result.waves', 'source_maps_read_waves_state_result.equals_checked', 'source_maps_read_waves_state_result.json_checked']


class C08MapsReadWavesTests(unittest.TestCase):
    def test_c08_maps_read_waves_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.readWaves(String)', ledger['N2866']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2866']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_read_waves_state', ledger['N2866']['godot_owner'])
        self.assertIn('/root/C08MapsReadWavesProof', ledger['N2866']['runtime_proof'])
        for name in ['test_c08_maps_read_waves_registration', 'test_all_c08_maps_read_waves_input_evidence_is_exact', 'test_maps_read_waves_state', 'test_reference_graph_and_actual_c08_maps_read_waves']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2866']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_read_waves_state'))
        self.assertTrue(ledger['N2866']['deferred_exprs'])

    def test_all_c08_maps_read_waves_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_read_waves_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2866']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_read_waves_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_maps_read_waves_state(', state)
        self.assertLess(state.index('static func source_maps_read_filters_state('), state.index('static func source_maps_read_waves_state('))
        self.assertLess(state.index('static func source_maps_read_waves_state('), state.index('static func source_maps_add_default_ores_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_read_waves(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsReadWavesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_READ_WAVES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
