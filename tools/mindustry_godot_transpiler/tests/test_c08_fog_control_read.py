import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FogControlReadProof.gd'

PROOF_KEYS = ['read_roundtrip_basic', 'read_creates_fog_and_dims', 'read_replaces_existing_team', 'read_negative_dims_no_loop', 'read_overshoot_grows', 'read_consec_zero_then_eof_throws', 'read_eof_mid_header_throws', 'read_unsigned_team_255']

EXPECTED_EXPRS = ['    public void read(DataInput stream) throws IOException{', '        if(fog == null) fog = new FogData[256];', '        int teams = stream.readUnsignedByte();', '        int w = stream.readShort(), h = stream.readShort();', '        int len = w * h;', '        ww = w;', '        wh = h;', '        for(int ti = 0; ti < teams; ti++){', '            int team = stream.readUnsignedByte();', '            fog[team] = new FogData();', '            Bits bools = fog[team].staticData;', '            while(pos < len){', '                int data = stream.readByte() & 0xff;', '                boolean sign = (data & 0b1000_0000) != 0;', '                int consec = data & 0b0111_1111;', '                    bools.set(pos, pos + consec);']

INPUT_SYMBOLS = ['source_fog_control_read_state_input.fog', 'source_fog_control_read_state_input.fog_present', 'source_fog_control_read_state_input.bytes', 'source_fog_control_read_state_result.fog', 'source_fog_control_read_state_result.fog_present', 'source_fog_control_read_state_result.ww', 'source_fog_control_read_state_result.wh', 'source_fog_control_read_state_result.teams', 'source_fog_control_read_state_result.throws', 'source_fog_control_read_state_result.throw_kind', 'source_fog_control_read_state_result.consumed']


class C08FogControlReadTests(unittest.TestCase):
    def test_c08_fog_control_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FogControl.read(DataInput)', ledger['N2810']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2810']['source_symbols'])
        self.assertIn('SourceGameState.source_fog_control_read_state', ledger['N2810']['godot_owner'])
        self.assertIn('/root/C08FogControlReadProof', ledger['N2810']['runtime_proof'])
        for name in ['test_c08_fog_control_read_registration', 'test_all_c08_fog_control_read_input_evidence_is_exact', 'test_fog_control_read_state', 'test_reference_graph_and_actual_c08_fog_control_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2810']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_read_state'))
        self.assertTrue(ledger['N2810']['deferred_exprs'])

    def test_all_c08_fog_control_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/FogControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2810']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_fog_control_read_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_fog_control_write_state('), state_text.index('static func source_fog_control_read_state('))
        self.assertLess(state_text.index('static func source_fog_control_read_state('), state_text.index('static func source_fog_control_should_write_state('))
        self.assertIn('static func source_fog_control_read_state(fog: Dictionary, fog_present: bool, bytes: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_fog_control_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FogControlReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FOG_CONTROL_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
