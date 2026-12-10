import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerCheckColorProof.gd'

PROOF_KEYS = [
    'check_color_named_transparent_stripped',
    'check_color_named_opaque_kept',
    'check_color_hex_transparent_stripped',
    'check_color_hex_opaque_kept',
    'check_color_short_hex_returns_input',
    'check_color_lowercase_name_preferred',
    'check_color_no_closing_bracket_kept',
    'check_color_deterministic',
]

EXPECTED_EXPRS = [
    '    public String checkColor(String str){',
    '        for(int i = 1; i < str.length(); i++){',
    "            if(str.charAt(i) == ']'){",
    '                String color = str.substring(1, i);',
    '                if(Colors.get(color.toUpperCase()) != null || Colors.get(color.toLowerCase()) != null){',
    '                    Color result = (Colors.get(color.toLowerCase()) == null ? Colors.get(color.toUpperCase()) : Colors.get(color.toLowerCase()));',
    '                    if(result.a < 1f){',
    '                        return str.substring(i + 1);',
    '                    try{',
    '                        Color result = Color.valueOf(color);',
    '                    }catch(Exception e){',
    '                        return str;',
    '        return str;',
    'public class NetServer implements ApplicationListener{',
]


class C08NetServerCheckColorTests(unittest.TestCase):
    def test_c08_net_server_check_color_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # NetServer.checkColor(String) (NetServer.java:1169-1192) is one of
        # the two bundled methods of N2669
        # (batch C8-38, C8-31 SLOT-B1, Tier B). Frame: the arc Colors table
        # is live world state; the frame supplies the name -> alpha map
        # (colors) already read -- GD only applies the strip decision.
        self.assertIn(
            'NetServer.checkColor(String)',
            ledger['N2669']['java_method'],
        )
        for symbol_name in [
            'source_net_server_check_color_state_input.str',
            'source_net_server_check_color_state_input.colors',
            'source_net_server_check_color_state_result.result',
        ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2669']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_net_server_check_color_state',
            ledger['N2669']['godot_owner'],
        )
        self.assertIn(
            '/root/C08NetServerCheckColorProof',
            ledger['N2669']['runtime_proof'],
        )
        for name in [
            'test_c08_net_server_check_color_registration',
            'test_all_c08_net_server_check_color_input_evidence_is_exact',
            'test_net_server_check_color_state',
            'test_reference_graph_and_actual_c08_net_server_check_color',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2669']['tests'])
        for symbol_name in [
            'source_net_server_check_color_state_input.str',
            'source_net_server_check_color_state_input.colors',
            'source_net_server_check_color_state_result.result',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_check_color_state'))
        self.assertTrue(ledger['N2669']['deferred_exprs'])

    def test_all_c08_net_server_check_color_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_net_server_check_color_state_input.str',
            'source_net_server_check_color_state_input.colors',
            'source_net_server_check_color_state_result.result',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_check_color_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2669']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_check_color_state(self):
        gd_state = NET_STATE.read_text(encoding='utf-8')
        # NetServer.checkColor(String) (NetServer.java:1169-1192):
        # the GD function follows the frame of the
        # C8-31 SLOT-B1 draft: precomputed Colors
        # name -> alpha map in, stripped string out.
        # Function order in the GD file follows the
        # Java order: fixName (1145) before checkColor
        # (1169), both after invalid (667).
        self.assertIn('static func source_net_server_check_color_state(str: String, colors: Dictionary) -> Dictionary:', gd_state)
        self.assertIn('return {"result": str.substr(i + 1)}', gd_state)
        self.assertLess(gd_state.index('static func source_net_server_invalid_state'), gd_state.index('static func source_net_server_check_color_state'))
        self.assertLess(gd_state.index('static func source_net_server_check_color_state'), gd_state.index('static func source_net_connection_is_connected_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_check_color(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerCheckColorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_CHECK_COLOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
