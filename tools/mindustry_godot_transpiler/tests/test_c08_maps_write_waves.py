import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsWriteWavesProof.gd'

PROOF_KEYS = ['null_groups', 'empty_groups', 'single_group', 'multi_group', 'ops_order', 'throw_partial', 'null_group_npe', 'object_class_args']

EXPECTED_EXPRS = ['    public String writeWaves(Seq<SpawnGroup> groups){', '        if(groups == null) return "[]";', '        StringWriter buffer = new StringWriter();', '        JsonIO.json.setWriter(new JsonWriter(buffer));', '        JsonIO.json.writeArrayStart();', '        for(int i = 0; i < groups.size; i++){', '            JsonIO.json.writeObjectStart(SpawnGroup.class, SpawnGroup.class);', '            groups.get(i).write(JsonIO.json);', '            JsonIO.json.writeObjectEnd();', '        JsonIO.json.writeArrayEnd();', '        return buffer.toString();']

INPUT_SYMBOLS = ['source_maps_write_waves_state_input.groups_present', 'source_maps_write_waves_state_input.groups', 'source_maps_write_waves_state_input.throw_at', 'source_maps_write_waves_state_input.error', 'source_maps_write_waves_state_result.waves', 'source_maps_write_waves_state_result.ops', 'source_maps_write_waves_state_result.completed', 'source_maps_write_waves_state_result.error']


class C08MapsWriteWavesTests(unittest.TestCase):
    def test_c08_maps_write_waves_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.writeWaves(Seq<SpawnGroup>)', ledger['N2873']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2873']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_write_waves_state', ledger['N2873']['godot_owner'])
        self.assertIn('/root/C08MapsWriteWavesProof', ledger['N2873']['runtime_proof'])
        for name in ['test_c08_maps_write_waves_registration', 'test_all_c08_maps_write_waves_input_evidence_is_exact', 'test_maps_write_waves_state', 'test_reference_graph_and_actual_c08_maps_write_waves']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2873']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_write_waves_state'))
        self.assertTrue(ledger['N2873']['deferred_exprs'])

    def test_all_c08_maps_write_waves_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_write_waves_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2873']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_write_waves_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_maps_write_waves_state(', state)
        self.assertLess(state.index('static func source_maps_write_waves_state('), state.index('static func source_maps_read_waves_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_write_waves(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsWriteWavesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_WRITE_WAVES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
