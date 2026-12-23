import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BeControlCheckUpdateProof.gd'

PROOF_KEYS = ['error_leg_done_false_no_post_no_log', 'newer_build_assigns_then_dialog_done_true', 'not_newer_post_done_false_stale_kept', 'tag_default_and_parse_int_min_value', 'asset_missing_or_assets_null_npe_done_never', 'parse_and_shape_throws_done_never', 'dialog_throw_after_assign_done_not_called', 'url_default_and_done_throw']

EXPECTED_EXPRS = ['    public void checkUpdate(Boolc done){', '        Http.get("https://api.github.com/repos/Anuken/MindustryBuilds/releases/latest")', '        .error(e -> {', "            //don't log the error, as it would clog output if there is no internet. make sure it's handled to prevent infinite loading.", '            done.get(false);', '        .submit(res -> {', '            Jval val = Jval.read(res.getResultAsString());', '            int newBuild = Strings.parseInt(val.getString("tag_name", "0"));', '            if(newBuild > Version.build){', '                Jval asset = val.get("assets").asArray().find(v -> v.getString("name", "").startsWith(headless ? "Mindustry-BE-Server" : "Mindustry-BE-Desktop"));', '                String url = asset.getString("browser_download_url", "");', '                updateAvailable = true;', '                updateBuild = newBuild;', '                updateUrl = url;', '                Core.app.post(() -> {', '                    showUpdateDialog();', '                    done.get(true);', '                Core.app.post(() -> done.get(false));']

INPUT_SYMBOLS = ['source_be_control_check_update_state_input.outcome', 'source_be_control_check_update_state_input.http_error', 'source_be_control_check_update_state_input.result_text', 'source_be_control_check_update_state_input.parse_error', 'source_be_control_check_update_state_input.val_is_object', 'source_be_control_check_update_state_input.tag_name', 'source_be_control_check_update_state_input.version_build', 'source_be_control_check_update_state_input.headless', 'source_be_control_check_update_state_input.assets', 'source_be_control_check_update_state_input.update_available', 'source_be_control_check_update_state_input.update_build', 'source_be_control_check_update_state_input.update_url', 'source_be_control_check_update_state_input.show_dialog_error', 'source_be_control_check_update_state_input.done_present', 'source_be_control_check_update_state_input.done_throw_error', 'source_be_control_check_update_state_result.ops', 'source_be_control_check_update_state_result.done_called', 'source_be_control_check_update_state_result.done_value', 'source_be_control_check_update_state_result.done_via', 'source_be_control_check_update_state_result.post_scheduled', 'source_be_control_check_update_state_result.show_dialog_called', 'source_be_control_check_update_state_result.error', 'source_be_control_check_update_state_result.new_build', 'source_be_control_check_update_state_result.tag_string', 'source_be_control_check_update_state_result.asset_prefix', 'source_be_control_check_update_state_result.matched_asset_name', 'source_be_control_check_update_state_result.update_available', 'source_be_control_check_update_state_result.update_build', 'source_be_control_check_update_state_result.update_url', 'source_be_control_check_update_state_result.http_error']


class C08BeControlCheckUpdateTests(unittest.TestCase):
    def test_c08_be_control_check_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BeControl.checkUpdate(Boolc)', ledger['N2909']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2909']['source_symbols'])
        self.assertIn('SourceNetState.source_be_control_check_update_state', ledger['N2909']['godot_owner'])
        self.assertIn('/root/C08BeControlCheckUpdateProof', ledger['N2909']['runtime_proof'])
        for name in ['test_c08_be_control_check_update_registration', 'test_all_c08_be_control_check_update_input_evidence_is_exact', 'test_be_control_check_update_state', 'test_reference_graph_and_actual_c08_be_control_check_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2909']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_be_control_check_update_state'))
        self.assertTrue(ledger['N2909']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d for d in ledger['N2909']['deferred_exprs']))

    def test_all_c08_be_control_check_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_be_control_check_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/BeControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2909']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_be_control_check_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_be_control_check_update_state(', state)
        self.assertLess(state.index('static func source_be_control_init_state('), state.index('static func source_be_control_check_update_state('))
        self.assertLess(state.index('static func source_be_control_check_update_state('), state.index('static func source_be_control_is_update_available_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_be_control_check_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BeControlCheckUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BE_CONTROL_CHECK_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
