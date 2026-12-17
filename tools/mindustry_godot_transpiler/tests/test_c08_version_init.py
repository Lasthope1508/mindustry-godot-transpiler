import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceVersionState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08VersionInitProof.gd'

PROOF_KEYS = ['disabled_noop', 'desktop_properties', 'android_ios_file', 'defaults_and_steam', 'dotted_build_revision', 'dotted_build_throws_minus_one', 'plain_build_can_parse', 'missing_modifier_or_build_throws']

EXPECTED_EXPRS = ['    public static void init(){', '        if(!enabled) return;', '        Fi file = OS.isAndroid || OS.isIos ? Core.files.internal("version.properties") : new Fi("version.properties", FileType.internal);', '        ObjectMap<String, String> map = new ObjectMap<>();', '        PropertiesUtils.load(map, file.reader());', '        type = map.get("type");', '        number = Integer.parseInt(map.get("number", "4"));', '        modifier = map.get("modifier");', '        commitHash = map.get("commitHash", "unknown");', '        buildDate = map.get("buildDate", "unknown");', '        isSteam = modifier.contains("steam");', '                e.printStackTrace();']

INPUT_SYMBOLS = ['source_version_init_state_input.context', 'source_version_init_state_result.type', 'source_version_init_state_result.number', 'source_version_init_state_result.modifier', 'source_version_init_state_result.commit_hash', 'source_version_init_state_result.build_date', 'source_version_init_state_result.is_steam', 'source_version_init_state_result.build', 'source_version_init_state_result.revision', 'source_version_init_state_result.throws', 'source_version_init_state_result.ops']


class C08VersionInitTests(unittest.TestCase):
    def test_c08_version_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Version.init()', ledger['N2839']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2839']['source_symbols'])
        self.assertIn('SourceVersionState.source_version_init_state', ledger['N2839']['godot_owner'])
        self.assertIn('/root/C08VersionInitProof', ledger['N2839']['runtime_proof'])
        for name in ['test_c08_version_init_registration', 'test_all_c08_version_init_input_evidence_is_exact', 'test_version_init_state', 'test_reference_graph_and_actual_c08_version_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2839']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceVersionState.source_version_init_state'))
        self.assertTrue(ledger['N2839']['deferred_exprs'])

    def test_all_c08_version_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceVersionState.source_version_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Version.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2839']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_version_init_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_version_init_state(context: Dictionary) -> Dictionary:', state)
        self.assertLess(state.index('_strings_parse_int'), state.index('static func source_version_init_state('))
        self.assertLess(state.index('static func source_version_init_state('), state.index('static func source_version_is_at_least_string_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_version_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08VersionInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_VERSION_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
