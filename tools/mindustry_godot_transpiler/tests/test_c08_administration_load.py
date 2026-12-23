import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationLoadProof.gd'

PROOF_KEYS = ['loaded_true_and_defaults', 'fields_overwritten', 'ops_order_pinned', 'bad_regex_swallowed', 'appends_without_clearing', 'modified_untouched', 'empty_regex_list', 'returns_same_state']

EXPECTED_EXPRS = ['    @SuppressWarnings("unchecked")', '        loaded = true;', '        playerInfo = Core.settings.getJson("player-data", ObjectMap.class, ObjectMap::new);', '        kickedIPs = Core.settings.getJson("ip-kicks", ObjectMap.class, ObjectMap::new);', '        bannedIPs = Core.settings.getJson("ip-bans", Seq.class, Seq::new);', '        whitelist = Core.settings.getJson("whitelist-ids", Seq.class, Seq::new);', '        subnetBans = Core.settings.getJson("banned-subnets", Seq.class, Seq::new);', '        Seq<String> nameRegexes = Core.settings.getJson("banned-names", Seq.class, String.class, Seq::new);', '        for(var regex : nameRegexes){', '                bannedNames.add(Pattern.compile(regex, Pattern.CASE_INSENSITIVE));']

INPUT_SYMBOLS = ['source_administration_load_state_input.state', 'source_administration_load_state_input.settings', 'source_administration_load_state_input.compile_results', 'source_administration_load_state_result.state', 'source_administration_load_state_result.loaded', 'source_administration_load_state_result.player_info', 'source_administration_load_state_result.kicked_ips', 'source_administration_load_state_result.banned_ips', 'source_administration_load_state_result.whitelist', 'source_administration_load_state_result.subnet_bans', 'source_administration_load_state_result.banned_names', 'source_administration_load_state_result.ops', 'source_administration_load_state_result.modified']


class C08AdministrationLoadTests(unittest.TestCase):
    def test_c08_administration_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.load()', ledger['N2888']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2888']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_load_state', ledger['N2888']['godot_owner'])
        self.assertIn('/root/C08AdministrationLoadProof', ledger['N2888']['runtime_proof'])
        for name in ['test_c08_administration_load_registration', 'test_all_c08_administration_load_input_evidence_is_exact', 'test_administration_load_state', 'test_reference_graph_and_actual_c08_administration_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2888']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceAdministrationState.source_administration_load_state'))
        self.assertTrue(ledger['N2888']['deferred_exprs'])

    def test_all_c08_administration_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2888']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_administration_load_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
