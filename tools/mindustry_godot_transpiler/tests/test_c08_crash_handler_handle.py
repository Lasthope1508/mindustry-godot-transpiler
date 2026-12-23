import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08CrashHandlerHandleProof.gd'

PROOF_KEYS = ['anuke_early_exit', 'anuke_steam_modifier_continues', 'username_null_death_exit', 'version_load_dot_build', 'version_load_plain_and_unparseable_build', 'version_parse_error_keeps_partial', 'report_write_listener_and_dispose_order', 'save_failure_legs']

EXPECTED_EXPRS = ['    public static void handle(Throwable exception, Cons<File> writeListener){', '                Log.err(exception);', '                exception.printStackTrace();', '                settings.manualSave();', '            if(OS.username.equals("anuke") && !"steam".equals(Version.modifier)){', '                System.exit(1);', '            if(Version.number == 0){', '                    ObjectMap<String, String> map = new ObjectMap<>();', '                    PropertiesUtils.load(map, new InputStreamReader(CrashHandler.class.getResourceAsStream("/version.properties")));', '                    Version.type = map.get("type");', '                    Version.number = Integer.parseInt(map.get("number"));', '                    Version.modifier = map.get("modifier");', '                    if(map.get("build").contains(".")){', '                        String[] split = map.get("build").split("\\\\.");', '                        Version.build = Integer.parseInt(split[0]);', '                        Version.revision = Integer.parseInt(split[1]);', '                        Version.build = Strings.canParseInt(map.get("build")) ? Integer.parseInt(map.get("build")) : -1;', '                    Log.err("Failed to parse version.");', '                File file = new File(OS.getAppDataDirectoryString(Vars.appName), "crashes/crash-report-" + new SimpleDateFormat("MM_dd_yyyy_HH_mm_ss").format(new Date()) + ".txt");', '                new Fi(OS.getAppDataDirectoryString(Vars.appName)).child("crashes").mkdirs();', '                new Fi(file).writeString(createReport(exception));', '                writeListener.get(file);', '                Log.err("Failed to save local crash report.", e);', '                net.dispose();', '            death.printStackTrace();', '        System.exit(1);']

INPUT_SYMBOLS = ['source_crash_handler_handle_state_input.log_err_throws', 'source_crash_handler_handle_state_input.manual_save_throws', 'source_crash_handler_handle_state_input.username', 'source_crash_handler_handle_state_input.version_modifier', 'source_crash_handler_handle_state_input.version_type', 'source_crash_handler_handle_state_input.version_number', 'source_crash_handler_handle_state_input.version_build', 'source_crash_handler_handle_state_input.version_revision', 'source_crash_handler_handle_state_input.version_properties', 'source_crash_handler_handle_state_input.properties_load_throws', 'source_crash_handler_handle_state_input.app_data_directory', 'source_crash_handler_handle_state_input.app_name', 'source_crash_handler_handle_state_input.date_string', 'source_crash_handler_handle_state_input.report', 'source_crash_handler_handle_state_input.write_failure_stage', 'source_crash_handler_handle_state_input.net_dispose_throws', 'source_crash_handler_handle_state_result.ops', 'source_crash_handler_handle_state_result.version_type', 'source_crash_handler_handle_state_result.version_number', 'source_crash_handler_handle_state_result.version_modifier', 'source_crash_handler_handle_state_result.version_build', 'source_crash_handler_handle_state_result.version_revision', 'source_crash_handler_handle_state_result.report_path', 'source_crash_handler_handle_state_result.exited_early']


class C08CrashHandlerHandleTests(unittest.TestCase):
    def test_c08_crash_handler_handle_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('CrashHandler.handle(Throwable,Cons<File>)', ledger['N2907']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2907']['source_symbols'])
        self.assertIn('SourceNetState.source_crash_handler_handle_state', ledger['N2907']['godot_owner'])
        self.assertIn('/root/C08CrashHandlerHandleProof', ledger['N2907']['runtime_proof'])
        for name in ['test_c08_crash_handler_handle_registration', 'test_all_c08_crash_handler_handle_input_evidence_is_exact', 'test_crash_handler_handle_state', 'test_reference_graph_and_actual_c08_crash_handler_handle']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2907']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_crash_handler_handle_state'))
        self.assertTrue(ledger['N2907']['deferred_exprs'])
        self.assertTrue(any('System.exit' in d for d in ledger['N2907']['deferred_exprs']))

    def test_all_c08_crash_handler_handle_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_crash_handler_handle_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/CrashHandler.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2907']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_crash_handler_handle_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_crash_handler_handle_state(', state)
        self.assertLess(state.index('static func source_crash_handler_log_state('), state.index('static func source_crash_handler_handle_state('))
        self.assertLess(state.index('static func source_crash_handler_handle_state('), state.index('static func source_crash_handler_get_mod_cause_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_crash_handler_handle(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08CrashHandlerHandleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CRASH_HANDLER_HANDLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
