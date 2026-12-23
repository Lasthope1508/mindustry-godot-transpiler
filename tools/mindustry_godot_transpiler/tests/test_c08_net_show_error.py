import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetShowErrorProof.gd'

PROOF_KEYS = ['headless_only_log_err', 'null_nonheadless_npe_no_log', 'io_buffer_and_direct_eof_cause', 'mismatch_equals_lz4_ioobe_stack', 'invalidaddress_legs_and_neat_error', 'unreachable_timedout_alreadyconnected_order', 'any_is_error_show_exception_and_final_message_chain', 'empty_error_connectfail_format_and_client_disconnect']

EXPECTED_EXPRS = ['    public void showError(Throwable e){', '            Throwable t = e;', '            while(t.getCause() != null){', '                t = t.getCause();', '            String baseError = Strings.getFinalMessage(e);', '            String error = baseError == null ? "" : baseError.toLowerCase();', '            String type = t.getClass().toString().toLowerCase();', '            boolean isError = false;', '            if(e instanceof BufferUnderflowException || e instanceof BufferOverflowException || e.getCause() instanceof EOFException){', '                error = Core.bundle.get("error.io");', '            }else if(error.equals("mismatch") || e instanceof LZ4Exception || (e instanceof IndexOutOfBoundsException && e.getStackTrace().length > 0 && e.getStackTrace()[0].getClassName().contains("java.nio"))){', '                error = Core.bundle.get("error.mismatch");', '            }else if(error.contains("port out of range") || error.contains("invalid argument") || (error.contains("invalid") && error.contains("address")) || Strings.neatError(e).contains("address associated")){', '                error = Core.bundle.get("error.invalidaddress");', '            }else if(error.contains("connection refused") || error.contains("route to host") || type.contains("unknownhost")){', '                error = Core.bundle.get("error.unreachable");', '            }else if(type.contains("timeout")){', '                error = Core.bundle.get("error.timedout");', '            }else if(error.equals("alreadyconnected") || error.contains("connection is closed")){', '                error = Core.bundle.get("error.alreadyconnected");', '            }else if(!error.isEmpty()){', '                error = Core.bundle.get("error.any");', '                isError = true;', '            if(isError){', '                ui.showException("@error.any", e);', '                ui.showText("", Core.bundle.format("connectfail", error));', '            if(client()){', '                netClient.disconnectQuietly();']

INPUT_SYMBOLS = ['source_net_show_error_state_input.headless', 'source_net_show_error_state_input.exception', 'source_net_show_error_state_input.bundle_texts', 'source_net_show_error_state_input.client', 'source_net_show_error_state_result.ops', 'source_net_show_error_state_result.branch', 'source_net_show_error_state_result.error_key', 'source_net_show_error_state_result.base_error', 'source_net_show_error_state_result.initial_error', 'source_net_show_error_state_result.error', 'source_net_show_error_state_result.type', 'source_net_show_error_state_result.is_error', 'source_net_show_error_state_result.deepest_class_name', 'source_net_show_error_state_result.neat_error', 'source_net_show_error_state_result.neat_error_evaluated', 'source_net_show_error_state_result.stack_trace_checked', 'source_net_show_error_state_result.shown', 'source_net_show_error_state_result.show_exception_title', 'source_net_show_error_state_result.show_text_title', 'source_net_show_error_state_result.show_text_body', 'source_net_show_error_state_result.loadfrag_hidden', 'source_net_show_error_state_result.disconnected', 'source_net_show_error_state_result.log_err', 'source_net_show_error_state_result.thrown_error']


class C08NetShowErrorTests(unittest.TestCase):
    def test_c08_net_show_error_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Net.showError(Throwable)', ledger['N2911']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2911']['source_symbols'])
        self.assertIn('SourceNetState.source_net_show_error_state', ledger['N2911']['godot_owner'])
        self.assertIn('/root/C08NetShowErrorProof', ledger['N2911']['runtime_proof'])
        for name in ['test_c08_net_show_error_registration', 'test_all_c08_net_show_error_input_evidence_is_exact', 'test_net_show_error_state', 'test_reference_graph_and_actual_c08_net_show_error']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2911']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_show_error_state'))
        self.assertTrue(ledger['N2911']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d for d in ledger['N2911']['deferred_exprs']))

    def test_all_c08_net_show_error_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_show_error_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2911']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_show_error_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_show_error_state(', state)
        self.assertLess(state.index('static func source_net_handle_exception_state('), state.index('static func source_net_show_error_state('))
        self.assertLess(state.index('static func source_net_show_error_state('), state.index('static func source_net_set_client_loaded_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_show_error(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetShowErrorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SHOW_ERROR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
