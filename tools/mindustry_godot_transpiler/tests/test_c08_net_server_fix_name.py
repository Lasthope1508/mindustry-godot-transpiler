import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerFixNameProof.gd'

PROOF_KEYS = [
    'fix_name_strips_transparent_tag',
    'fix_name_keeps_opaque_tag',
    'fix_name_double_bracket_escape',
    'fix_name_lone_bracket_returns_empty',
    'fix_name_trims_and_strips_tabs',
    'fix_name_truncates_to_max_name_length',
    'fix_name_returns_one_key_envelope',
    'fix_name_deterministic',
]

EXPECTED_EXPRS = [
    '    public String fixName(String name){',
    '        name = name.trim().replace("\\n", "").replace("\\t", "");',
    '        if(name.equals("[") || name.equals("]")){',
    '            return "";',
    '        for(int i = 0; i < name.length(); i++){',
    "            if(name.charAt(i) == '[' && i != name.length() - 1 && name.charAt(i + 1) != '[' && (i == 0 || name.charAt(i - 1) != '[')){",
    '                String prev = name.substring(0, i);',
    '                String next = name.substring(i);',
    '                String result = checkColor(next);',
    '                name = prev + result;',
    '        StringBuilder result = new StringBuilder();',
    '        int curChar = 0;',
    '        while(curChar < name.length() && result.toString().getBytes(Strings.utf8).length < maxNameLength){',
    '            result.append(name.charAt(curChar++));',
    '        return result.toString();',
    'public class NetServer implements ApplicationListener{',
]


class C08NetServerFixNameTests(unittest.TestCase):
    def test_c08_net_server_fix_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # NetServer.fixName(String) (NetServer.java:1145-1166) is one of
        # the two bundled methods of N2669
        # (batch C8-38, C8-31 SLOT-B1, Tier B). Frame: the arc Colors table
        # is live world state and maxNameLength is a Vars constant; the
        # frame supplies the name -> alpha map (colors) and the limit
        # already read -- GD only applies the trim/strip/truncate steps.
        self.assertIn(
            'NetServer.fixName(String)',
            ledger['N2669']['java_method'],
        )
        for symbol_name in [
            'source_net_server_fix_name_state_input.name',
            'source_net_server_fix_name_state_input.colors',
            'source_net_server_fix_name_state_input.max_name_length',
            'source_net_server_fix_name_state_result.result',
        ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2669']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_net_server_fix_name_state',
            ledger['N2669']['godot_owner'],
        )
        self.assertIn(
            '/root/C08NetServerFixNameProof',
            ledger['N2669']['runtime_proof'],
        )
        for name in [
            'test_c08_net_server_fix_name_registration',
            'test_all_c08_net_server_fix_name_input_evidence_is_exact',
            'test_net_server_fix_name_state',
            'test_reference_graph_and_actual_c08_net_server_fix_name',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2669']['tests'])
        for symbol_name in [
            'source_net_server_fix_name_state_input.name',
            'source_net_server_fix_name_state_input.colors',
            'source_net_server_fix_name_state_input.max_name_length',
            'source_net_server_fix_name_state_result.result',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_fix_name_state'))
        self.assertTrue(ledger['N2669']['deferred_exprs'])

    def test_all_c08_net_server_fix_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_net_server_fix_name_state_input.name',
            'source_net_server_fix_name_state_input.colors',
            'source_net_server_fix_name_state_input.max_name_length',
            'source_net_server_fix_name_state_result.result',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_fix_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2669']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_fix_name_state(self):
        gd_state = NET_STATE.read_text(encoding='utf-8')
        # NetServer.fixName(String) (NetServer.java:1145-1166):
        # the GD function follows the frame of the
        # C8-31 SLOT-B1 draft: precomputed Colors
        # name -> alpha map + maxNameLength in,
        # cleaned name out. Function order in the
        # GD file follows the Java order: fixName
        # (1145) before checkColor (1169), both
        # after invalid (667).
        self.assertIn('static func source_net_server_fix_name_state(name: String, colors: Dictionary, max_name_length: int) -> Dictionary:', gd_state)
        self.assertIn('return {"result": result}', gd_state)
        self.assertLess(gd_state.index('static func source_net_server_invalid_state'), gd_state.index('static func source_net_server_fix_name_state'))
        self.assertLess(gd_state.index('static func source_net_server_fix_name_state'), gd_state.index('static func source_net_server_check_color_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_fix_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerFixNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_FIX_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
