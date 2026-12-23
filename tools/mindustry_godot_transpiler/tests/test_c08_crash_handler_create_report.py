import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08CrashHandlerCreateReportProof.gd'

PROOF_KEYS = ['vanilla_report_exact', 'cause_report_and_likely_cause', 'report_issue_line_conditions', 'mods_null_no_mod_init', 'enabled_mods_filter_join', 'unknown_build_date_and_headless', 'gl_and_android_legs', 'memory_cores_patches']

EXPECTED_EXPRS = ['    public static String createReport(Throwable exception){', '        String error = writeException(exception);', '        LoadedMod cause = getModCause(exception);', '        String report = cause == null ? "Mindustry has crashed. How unfortunate.\\n" : "The mod \'" +  cause.meta.displayName + "\' (" + cause.name + ")" + " has caused Mindustry to crash.\\n";', '        if(mods != null && mods.list().size == 0 && Version.build != -1){', '            report += "Report this at " + Vars.reportIssueURL + "\\n\\n";', '        var enabledMods = mods == null ? null : mods.list().select(m -> m.shouldBeEnabled() && m.isSupported());', '        + "Version: " + Version.combined() + (Version.buildDate.equals("unknown") ? "" : " (Built " + Version.buildDate + ")") + (Vars.headless ? " (Server)" : "") + "\\n"', '        + "Date: " + new SimpleDateFormat("MMMM d, yyyy HH:mm:ss a", Locale.getDefault()).format(new Date()) + "\\n"', '        + "OS: " + OS.osName + (OS.osArchBits != null ? " x" + (OS.osArchBits) : "") + " (" + OS.osArch + ")\\n" +', '        (graphics == null || graphics.getGLVersion() == null ? "" : "GL Version: " + graphics.getGLVersion() + "\\n")', '        + ((OS.isAndroid || OS.isIos) && app != null ? "Android API level: " + Core.app.getVersion() + "\\n" : "")', '        + "Java Version: " + OS.javaVersion + "\\n"', '        + "Runtime Available Memory: " + (Runtime.getRuntime().maxMemory() / 1024 / 1024) + "mb\\n"', '        + "Cores: " + OS.cores + "\\n"', '        + (cause == null ? "" : "Likely Cause: " + cause.meta.displayName + " (" + cause.name + " v" + cause.meta.version + ")\\n")', '        + (enabledMods == null ? "<no mod init>" : "Mods: " + (enabledMods.isEmpty() ? "none (vanilla)" : enabledMods.toString(", ", mod -> mod.name + ":" + mod.meta.version))) + "\\n"', '        + (state != null && state.data != null && state.data.getPatches().size > 0 ? "Patches: \\n" + state.data.getPatches().toString("\\n---\\n", p -> p.patch) + "\\n" : "")', '        + "\\n\\n" + error;']

INPUT_SYMBOLS = ['source_crash_handler_create_report_state_input.error', 'source_crash_handler_create_report_state_input.cause', 'source_crash_handler_create_report_state_input.mods', 'source_crash_handler_create_report_state_input.version_build', 'source_crash_handler_create_report_state_input.report_issue_url', 'source_crash_handler_create_report_state_input.version_combined', 'source_crash_handler_create_report_state_input.build_date', 'source_crash_handler_create_report_state_input.headless', 'source_crash_handler_create_report_state_input.date_string', 'source_crash_handler_create_report_state_input.os_name', 'source_crash_handler_create_report_state_input.os_arch_bits', 'source_crash_handler_create_report_state_input.os_arch', 'source_crash_handler_create_report_state_input.graphics_present', 'source_crash_handler_create_report_state_input.gl_version', 'source_crash_handler_create_report_state_input.is_android', 'source_crash_handler_create_report_state_input.is_ios', 'source_crash_handler_create_report_state_input.app_present', 'source_crash_handler_create_report_state_input.app_version', 'source_crash_handler_create_report_state_input.java_version', 'source_crash_handler_create_report_state_input.max_memory', 'source_crash_handler_create_report_state_input.cores', 'source_crash_handler_create_report_state_input.state_present', 'source_crash_handler_create_report_state_input.state_data_present', 'source_crash_handler_create_report_state_input.patches', 'source_crash_handler_create_report_state_result.report', 'source_crash_handler_create_report_state_result.report_issue_included', 'source_crash_handler_create_report_state_result.mods_size_evaluated', 'source_crash_handler_create_report_state_result.build_evaluated', 'source_crash_handler_create_report_state_result.gl_evaluated', 'source_crash_handler_create_report_state_result.patches_evaluated']


class C08CrashHandlerCreateReportTests(unittest.TestCase):
    def test_c08_crash_handler_create_report_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('CrashHandler.createReport(Throwable)', ledger['N2907']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2907']['source_symbols'])
        self.assertIn('SourceNetState.source_crash_handler_create_report_state', ledger['N2907']['godot_owner'])
        self.assertIn('/root/C08CrashHandlerCreateReportProof', ledger['N2907']['runtime_proof'])
        for name in ['test_c08_crash_handler_create_report_registration', 'test_all_c08_crash_handler_create_report_input_evidence_is_exact', 'test_crash_handler_create_report_state', 'test_reference_graph_and_actual_c08_crash_handler_create_report']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2907']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_crash_handler_create_report_state'))
        self.assertTrue(ledger['N2907']['deferred_exprs'])
        self.assertTrue(any('Locale.getDefault' in d for d in ledger['N2907']['deferred_exprs']))

    def test_all_c08_crash_handler_create_report_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_crash_handler_create_report_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/CrashHandler.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2907']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_crash_handler_create_report_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_crash_handler_create_report_state(', state)
        self.assertLess(state.index('static func source_network_io_read_string_state('), state.index('static func source_crash_handler_create_report_state('))
        self.assertLess(state.index('static func source_crash_handler_create_report_state('), state.index('static func source_crash_handler_log_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_crash_handler_create_report(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08CrashHandlerCreateReportProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CRASH_HANDLER_CREATE_REPORT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
