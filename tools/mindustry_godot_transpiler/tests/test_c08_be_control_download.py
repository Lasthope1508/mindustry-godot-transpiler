import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BeControlDownloadProof.gd'

PROOF_KEYS = ['basic_chunks_progress_done_close_order', 'cancel_after_read_chunk_dropped', 'eof_immediate_zero_chunk_negative_size_blocked', 'length_callback_throw_and_null_no_close', 'read_error_progressor_write_throws_no_close', 'open_stage_throws', 'close_throws_skip_done', 'done_throw_error_after_done_and_callback_throws']

EXPECTED_EXPRS = ['    private void download(String furl, Fi dest, Intc length, Floatc progressor, Boolp canceled, Runnable done, Cons<Throwable> error){', '                HttpURLConnection con = (HttpURLConnection)new URL(furl).openConnection();', '                BufferedInputStream in = new BufferedInputStream(con.getInputStream());', '                OutputStream out = dest.write(false, 4096);', '                byte[] data = new byte[4096];', '                long size = con.getContentLength();', '                long counter = 0;', '                length.get((int)size);', '                while((x = in.read(data, 0, data.length)) >= 0 && !canceled.get()){', '                    counter += x;', '                    progressor.get((float)counter / (float)size);', '                    out.write(data, 0, x);', '                out.close();', '                in.close();', '                if(!canceled.get()) done.run();', '                error.get(e);']

INPUT_SYMBOLS = ['source_be_control_download_state_input.furl', 'source_be_control_download_state_input.dest_path', 'source_be_control_download_state_input.open_error_stage', 'source_be_control_download_state_input.open_error', 'source_be_control_download_state_input.content_length', 'source_be_control_download_state_input.length_present', 'source_be_control_download_state_input.length_throw_error', 'source_be_control_download_state_input.read_results', 'source_be_control_download_state_input.read_error_index', 'source_be_control_download_state_input.read_error', 'source_be_control_download_state_input.canceled_present', 'source_be_control_download_state_input.canceled_values', 'source_be_control_download_state_input.canceled_throw_check_index', 'source_be_control_download_state_input.canceled_throw_error', 'source_be_control_download_state_input.progressor_present', 'source_be_control_download_state_input.progressor_throw_index', 'source_be_control_download_state_input.progressor_throw_error', 'source_be_control_download_state_input.write_throw_index', 'source_be_control_download_state_input.write_throw_error', 'source_be_control_download_state_input.out_close_error', 'source_be_control_download_state_input.in_close_error', 'source_be_control_download_state_input.done_present', 'source_be_control_download_state_input.done_throw_error', 'source_be_control_download_state_input.error_present', 'source_be_control_download_state_input.error_callback_throw_error', 'source_be_control_download_state_result.ops', 'source_be_control_download_state_result.submitted', 'source_be_control_download_state_result.size', 'source_be_control_download_state_result.length_value', 'source_be_control_download_state_result.counter', 'source_be_control_download_state_result.progress_values', 'source_be_control_download_state_result.written_chunks', 'source_be_control_download_state_result.total_written', 'source_be_control_download_state_result.reads_consumed', 'source_be_control_download_state_result.canceled_checks', 'source_be_control_download_state_result.out_closed', 'source_be_control_download_state_result.in_closed', 'source_be_control_download_state_result.done_called', 'source_be_control_download_state_result.error_called', 'source_be_control_download_state_result.error', 'source_be_control_download_state_result.error_callback_error', 'source_be_control_download_state_result.blocked']


class C08BeControlDownloadTests(unittest.TestCase):
    def test_c08_be_control_download_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BeControl.download(String,Fi,Intc,Floatc,Boolp,Runnable,Cons<Throwable>)', ledger['N2910']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2910']['source_symbols'])
        self.assertIn('SourceNetState.source_be_control_download_state', ledger['N2910']['godot_owner'])
        self.assertIn('/root/C08BeControlDownloadProof', ledger['N2910']['runtime_proof'])
        for name in ['test_c08_be_control_download_registration', 'test_all_c08_be_control_download_input_evidence_is_exact', 'test_be_control_download_state', 'test_reference_graph_and_actual_c08_be_control_download']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2910']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_be_control_download_state'))
        self.assertTrue(ledger['N2910']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d for d in ledger['N2910']['deferred_exprs']))

    def test_all_c08_be_control_download_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_be_control_download_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/BeControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2910']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_be_control_download_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_be_control_download_state(', state)
        self.assertLess(state.index('static func source_be_control_show_update_dialog_state('), state.index('static func source_be_control_download_state('))
        self.assertLess(state.index('static func source_be_control_download_state('), state.index('static func source_server_group_hidden_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_be_control_download(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BeControlDownloadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BE_CONTROL_DOWNLOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
