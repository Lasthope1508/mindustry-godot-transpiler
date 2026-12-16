import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsFindMetaProof.gd'

PROOF_KEYS = ['find_meta_first_existing_wins', 'find_meta_none_returns_null', 'find_meta_empty_list_npe', 'find_meta_ops_order', 'find_meta_parse_throw', 'find_meta_null_meta_cleanup_npe', 'find_meta_read_string_passed', 'find_meta_returns_parsed']

EXPECTED_EXPRS = ['    public @Nullable ModMeta findMeta(Fi file){', '        for(String name : metaFiles){', '        if(!metaFile.exists()){', '        ModMeta meta = json.fromJson(ModMeta.class, Jval.read(metaFile.readString()).toString(Jformat.plain));', '        meta.cleanup();']

INPUT_SYMBOLS = ['source_mods_find_meta_state_input.meta_files', 'source_mods_find_meta_state_input.existing_children', 'source_mods_find_meta_state_input.read_string', 'source_mods_find_meta_state_input.plain_text', 'source_mods_find_meta_state_input.parsed_meta', 'source_mods_find_meta_state_input.parse_throws', 'source_mods_find_meta_state_result.ops', 'source_mods_find_meta_state_result.meta', 'source_mods_find_meta_state_result.error']


class C08ModsFindMetaTests(unittest.TestCase):
    def test_c08_mods_find_meta_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.findMeta(Fi)', ledger['N2809']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2809']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_find_meta_state', ledger['N2809']['godot_owner'])
        self.assertIn('/root/C08ModsFindMetaProof', ledger['N2809']['runtime_proof'])
        for name in ['test_c08_mods_find_meta_registration', 'test_all_c08_mods_find_meta_input_evidence_is_exact', 'test_mods_find_meta_state', 'test_reference_graph_and_actual_c08_mods_find_meta']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2809']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_find_meta_state'))
        self.assertTrue(ledger['N2809']['deferred_exprs'])

    def test_all_c08_mods_find_meta_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_find_meta_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2809']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_find_meta_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_context_run_state('), state_text.index('static func source_mods_find_meta_state('))
        self.assertLess(state_text.index('static func source_mods_find_meta_state('), state_text.index('static func source_mods_resolve_dependencies_state('))
        self.assertIn('static func source_mods_find_meta_state(meta_files: Array, existing_children: Array, read_string: String, plain_text: String, parsed_meta: Variant, parse_throws: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_find_meta(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsFindMetaProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_FIND_META_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
