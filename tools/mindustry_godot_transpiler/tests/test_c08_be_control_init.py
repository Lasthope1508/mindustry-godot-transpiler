import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BeControlInitProof.gd'

PROOF_KEYS = ['inactive_no_timer_becopy_still_runs', 'active_schedules_60_60_fire_condition', 'becopy_absent_no_file_ops', 'delete_filter_excludes_self_order', 'dest_directory_copy_child_target', 'setup_error_no_deletes_swallowed', 'delete_throw_partial_no_copy', 'delete_false_ignored_copy_error_swallowed']

EXPECTED_EXPRS = ['        if(active()){', '            Timer.schedule(() -> {', '                if((Vars.clientLoaded || headless) && checkUpdates && !mobile){', '                    checkUpdate(t -> {});', '            }, updateInterval, updateInterval);', '        if(OS.hasProp("becopy")){', '                Fi dest = Fi.get(OS.prop("becopy"));', '                Fi self = Fi.get(BeControl.class.getProtectionDomain().getCodeSource().getLocation().toURI().getPath());', '                for(Fi file : self.parent().findAll(f -> !f.equals(self))) file.delete();', '                self.copyTo(dest);']

INPUT_SYMBOLS = ['source_be_control_init_state_input.active', 'source_be_control_init_state_input.client_loaded', 'source_be_control_init_state_input.headless', 'source_be_control_init_state_input.check_updates', 'source_be_control_init_state_input.mobile', 'source_be_control_init_state_input.has_becopy', 'source_be_control_init_state_input.becopy_dest', 'source_be_control_init_state_input.dest_is_directory', 'source_be_control_init_state_input.self_path', 'source_be_control_init_state_input.parent_files', 'source_be_control_init_state_input.becopy_setup_stage', 'source_be_control_init_state_input.becopy_setup_error', 'source_be_control_init_state_input.delete_throw_index', 'source_be_control_init_state_input.delete_throw_error', 'source_be_control_init_state_input.delete_false_indexes', 'source_be_control_init_state_input.copy_error', 'source_be_control_init_state_result.timer_scheduled', 'source_be_control_init_state_result.timer_delay', 'source_be_control_init_state_result.timer_interval', 'source_be_control_init_state_result.fire_condition_met', 'source_be_control_init_state_result.fire_check_update_called', 'source_be_control_init_state_result.fire_done_callback', 'source_be_control_init_state_result.ops', 'source_be_control_init_state_result.delete_attempted', 'source_be_control_init_state_result.deleted_files', 'source_be_control_init_state_result.remaining_files', 'source_be_control_init_state_result.copy_attempted', 'source_be_control_init_state_result.copy_target', 'source_be_control_init_state_result.copy_done', 'source_be_control_init_state_result.swallowed_error', 'source_be_control_init_state_result.print_stack_trace']


class C08BeControlInitTests(unittest.TestCase):
    def test_c08_be_control_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BeControl.init()', ledger['N2909']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2909']['source_symbols'])
        self.assertIn('SourceNetState.source_be_control_init_state', ledger['N2909']['godot_owner'])
        self.assertIn('/root/C08BeControlInitProof', ledger['N2909']['runtime_proof'])
        for name in ['test_c08_be_control_init_registration', 'test_all_c08_be_control_init_input_evidence_is_exact', 'test_be_control_init_state', 'test_reference_graph_and_actual_c08_be_control_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2909']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_be_control_init_state'))
        self.assertTrue(ledger['N2909']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d for d in ledger['N2909']['deferred_exprs']))

    def test_all_c08_be_control_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_be_control_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/BeControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2909']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_be_control_init_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_be_control_init_state(', state)
        self.assertLess(state.index('static func source_be_control_active_state('), state.index('static func source_be_control_init_state('))
        self.assertLess(state.index('static func source_be_control_init_state('), state.index('static func source_be_control_check_update_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_be_control_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BeControlInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BE_CONTROL_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
