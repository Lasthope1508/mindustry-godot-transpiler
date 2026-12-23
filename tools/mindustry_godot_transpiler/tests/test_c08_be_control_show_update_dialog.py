import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BeControlShowUpdateDialogProof.gd'

PROOF_KEYS = ['early_return_keeps_check_updates', 'nonheadless_confirm_text_and_ignore_sets_false', 'ok_download_dialog_bar_cancel', 'ok_done_exec_mac_exit0', 'ok_done_exec_io_show_exception_no_exit', 'ok_error_callback_hide_show_exception_and_setup_throws', 'headless_auto_update_done_sequence', 'headless_no_auto_setup_throw_done_stage_throw']

EXPECTED_EXPRS = ['    public void showUpdateDialog(){', '        if(!updateAvailable) return;', '            checkUpdates = false;', '            ui.showCustomConfirm(Core.bundle.format("be.update", "") + " " + updateBuild, "@be.update.confirm", "@ok", "@be.ignore", () -> {', '                    boolean[] cancel = {false};', '                    float[] progress = {0};', '                    int[] length = {0};', '                    Fi file = bebuildDirectory.child("client-be-" + updateBuild + ".jar");', '                    Fi fileDest = OS.hasProp("becopy") ?', '                        Fi.get(OS.prop("becopy")) :', '                        Fi.get(BeControl.class.getProtectionDomain().getCodeSource().getLocation().toURI().getPath());', '                    BaseDialog dialog = new BaseDialog("@be.updating");', '                    download(updateUrl, file, i -> length[0] = i, v -> progress[0] = v, () -> cancel[0], () -> {', '                            Runtime.getRuntime().exec(OS.isMac ?', '                                new String[]{javaPath, "-XstartOnFirstThread", "-DlastBuild=" + Version.build, "-Dberestart", "-Dbecopy=" + fileDest.absolutePath(), "-jar", file.absolutePath()} :', '                                new String[]{javaPath, "-DlastBuild=" + Version.build, "-Dberestart", "-Dbecopy=" + fileDest.absolutePath(), "-jar", file.absolutePath()}', '                            System.exit(0);', '                            ui.showException(e);', '                        dialog.hide();', '                        ui.showException(e);', '                    dialog.cont.add(new Bar(() -> length[0] == 0 ? Core.bundle.get("be.updating") : (int)(progress[0] * length[0]) / 1024/ 1024 + "/" + length[0]/1024/1024 + " MB", () -> Pal.accent, () -> progress[0])).width(400f).height(70f);', '                    dialog.buttons.button("@cancel", Icon.cancel, () -> {', '                        cancel[0] = true;', '                    dialog.setFillParent(false);', '                    dialog.show();', '                    ui.showException(e);', '            }, () -> checkUpdates = false);', '            Log.info("&lcA new update is available: &lyBleeding Edge build @", updateBuild);', '            if(Config.autoUpdate.bool()){', '                Log.info("&lcAuto-downloading next version...");', '                    Fi source = Fi.get(BeControl.class.getProtectionDomain().getCodeSource().getLocation().toURI().getPath());', '                    Fi dest = source.sibling("server-be-" + updateBuild + ".jar");', '                    download(updateUrl, dest,', '                    len -> Core.app.post(() -> Log.info("&ly| Size: @ MB.", Strings.fixed((float)len / 1024 / 1024, 2))),', '                    progress -> {},', '                    () -> false,', '                    () -> Core.app.post(() -> {', '                        Log.info("&lcSaving...");', '                        SaveIO.save(saveDirectory.child("autosavebe." + saveExtension));', '                        Log.info("&lcAutosaved.");', '                        netServer.kickAll(KickReason.serverRestarting);', '                        Threads.sleep(500);', '                        Log.info("&lcVersion downloaded, exiting. Note that if you are not using a auto-restart script, the server will not restart automatically.");', '                        dest.copyTo(source);', '                        dest.delete();', '                        System.exit(2); //this will cause a restart if using the script', '                    Throwable::printStackTrace);']

INPUT_SYMBOLS = ['source_be_control_show_update_dialog_state_input.update_available', 'source_be_control_show_update_dialog_state_input.check_updates', 'source_be_control_show_update_dialog_state_input.headless', 'source_be_control_show_update_dialog_state_input.update_build', 'source_be_control_show_update_dialog_state_input.update_url', 'source_be_control_show_update_dialog_state_input.bundle_be_update_text', 'source_be_control_show_update_dialog_state_input.bundle_be_updating_text', 'source_be_control_show_update_dialog_state_input.bundle_format_error', 'source_be_control_show_update_dialog_state_input.confirm_throw_error', 'source_be_control_show_update_dialog_state_input.confirm_outcome', 'source_be_control_show_update_dialog_state_input.bebuild_directory', 'source_be_control_show_update_dialog_state_input.becopy_present', 'source_be_control_show_update_dialog_state_input.becopy_path', 'source_be_control_show_update_dialog_state_input.code_source_path', 'source_be_control_show_update_dialog_state_input.ok_setup_error_stage', 'source_be_control_show_update_dialog_state_input.ok_setup_error', 'source_be_control_show_update_dialog_state_input.download_outcome', 'source_be_control_show_update_dialog_state_input.download_error', 'source_be_control_show_update_dialog_state_input.download_length_value', 'source_be_control_show_update_dialog_state_input.progress_value', 'source_be_control_show_update_dialog_state_input.cancel_clicked', 'source_be_control_show_update_dialog_state_input.is_mac', 'source_be_control_show_update_dialog_state_input.java_path', 'source_be_control_show_update_dialog_state_input.version_build', 'source_be_control_show_update_dialog_state_input.exec_error', 'source_be_control_show_update_dialog_state_input.exec_error_is_io', 'source_be_control_show_update_dialog_state_input.auto_update', 'source_be_control_show_update_dialog_state_input.source_path', 'source_be_control_show_update_dialog_state_input.save_directory', 'source_be_control_show_update_dialog_state_input.save_extension', 'source_be_control_show_update_dialog_state_input.headless_setup_error', 'source_be_control_show_update_dialog_state_input.headless_done_error_stage', 'source_be_control_show_update_dialog_state_input.headless_done_error', 'source_be_control_show_update_dialog_state_result.ops', 'source_be_control_show_update_dialog_state_result.early_return', 'source_be_control_show_update_dialog_state_result.check_updates', 'source_be_control_show_update_dialog_state_result.confirm_shown', 'source_be_control_show_update_dialog_state_result.confirm_text', 'source_be_control_show_update_dialog_state_result.confirm_title', 'source_be_control_show_update_dialog_state_result.confirm_ok_text', 'source_be_control_show_update_dialog_state_result.confirm_ignore_text', 'source_be_control_show_update_dialog_state_result.file_path', 'source_be_control_show_update_dialog_state_result.file_dest', 'source_be_control_show_update_dialog_state_result.dialog_created', 'source_be_control_show_update_dialog_state_result.download_submitted', 'source_be_control_show_update_dialog_state_result.download_url', 'source_be_control_show_update_dialog_state_result.download_dest', 'source_be_control_show_update_dialog_state_result.bar_text', 'source_be_control_show_update_dialog_state_result.bar_color', 'source_be_control_show_update_dialog_state_result.bar_width', 'source_be_control_show_update_dialog_state_result.bar_height', 'source_be_control_show_update_dialog_state_result.bar_progress', 'source_be_control_show_update_dialog_state_result.cancel_button_text', 'source_be_control_show_update_dialog_state_result.cancel_button_size', 'source_be_control_show_update_dialog_state_result.dialog_fill_parent', 'source_be_control_show_update_dialog_state_result.dialog_shown', 'source_be_control_show_update_dialog_state_result.dialog_hidden', 'source_be_control_show_update_dialog_state_result.cancel_flag', 'source_be_control_show_update_dialog_state_result.length_value', 'source_be_control_show_update_dialog_state_result.progress_value', 'source_be_control_show_update_dialog_state_result.exec_args', 'source_be_control_show_update_dialog_state_result.exit_code', 'source_be_control_show_update_dialog_state_result.show_exception_error', 'source_be_control_show_update_dialog_state_result.print_stack_trace_error', 'source_be_control_show_update_dialog_state_result.headless_dest', 'source_be_control_show_update_dialog_state_result.size_log_text', 'source_be_control_show_update_dialog_state_result.save_path', 'source_be_control_show_update_dialog_state_result.error']


class C08BeControlShowUpdateDialogTests(unittest.TestCase):
    def test_c08_be_control_show_update_dialog_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BeControl.showUpdateDialog()', ledger['N2910']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2910']['source_symbols'])
        self.assertIn('SourceNetState.source_be_control_show_update_dialog_state', ledger['N2910']['godot_owner'])
        self.assertIn('/root/C08BeControlShowUpdateDialogProof', ledger['N2910']['runtime_proof'])
        for name in ['test_c08_be_control_show_update_dialog_registration', 'test_all_c08_be_control_show_update_dialog_input_evidence_is_exact', 'test_be_control_show_update_dialog_state', 'test_reference_graph_and_actual_c08_be_control_show_update_dialog']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2910']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_be_control_show_update_dialog_state'))
        self.assertTrue(ledger['N2910']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d for d in ledger['N2910']['deferred_exprs']))

    def test_all_c08_be_control_show_update_dialog_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_be_control_show_update_dialog_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/BeControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2910']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_be_control_show_update_dialog_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_be_control_show_update_dialog_state(', state)
        self.assertLess(state.index('static func source_be_control_is_update_available_state('), state.index('static func source_be_control_show_update_dialog_state('))
        self.assertLess(state.index('static func source_be_control_show_update_dialog_state('), state.index('static func source_be_control_download_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_be_control_show_update_dialog(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BeControlShowUpdateDialogProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BE_CONTROL_SHOW_UPDATE_DIALOG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
