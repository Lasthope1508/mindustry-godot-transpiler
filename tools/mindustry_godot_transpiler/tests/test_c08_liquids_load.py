import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidsLoadProof.gd'

PROOF_KEYS = ['full_count_order', 'neoplasm_before_arkycite', 'can_stay_on_oil', 'can_stay_on_neoplasm', 'gases_last_four', 'throw_first_leg', 'throw_last_leg', 'no_throw_past_end']

EXPECTED_EXPRS = ['    public static void load(){', '        water = new Liquid("water", Color.valueOf("596ab8")){{', '        slag = new Liquid("slag", Color.valueOf("ffa166")){{', '        oil = new Liquid("oil", Color.valueOf("313131")){{', '        cryofluid = new Liquid("cryofluid", Color.valueOf("6ecdec")){{', '        neoplasm = new CellLiquid("neoplasm", Color.valueOf("c33e2b")){{', '        arkycite = new Liquid("arkycite", Color.valueOf("84a94b")){{', '        gallium = new Liquid("gallium", Color.valueOf("9a9dbf")){{', '        ozone = new Liquid("ozone", Color.valueOf("fc81dd")){{', '        hydrogen = new Liquid("hydrogen", Color.valueOf("9eabf7")){{', '        nitrogen = new Liquid("nitrogen", Color.valueOf("efe3ff")){{', '        cyanogen = new Liquid("cyanogen", Color.valueOf("89e8b6")){{']

INPUT_SYMBOLS = ['source_liquids_load_state_input.throw_at', 'source_liquids_load_state_input.error', 'source_liquids_load_state_result.assignments', 'source_liquids_load_state_result.content_names', 'source_liquids_load_state_result.can_stay_on', 'source_liquids_load_state_result.throws', 'source_liquids_load_state_result.completed']


class C08LiquidsLoadTests(unittest.TestCase):
    def test_c08_liquids_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Liquids.load()', ledger['N2843']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2843']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_liquids_load_state', ledger['N2843']['godot_owner'])
        self.assertIn('/root/C08LiquidsLoadProof', ledger['N2843']['runtime_proof'])
        for name in ['test_c08_liquids_load_registration', 'test_all_c08_liquids_load_input_evidence_is_exact', 'test_liquids_load_state', 'test_reference_graph_and_actual_c08_liquids_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2843']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquids_load_state'))
        self.assertTrue(ledger['N2843']['deferred_exprs'])

    def test_all_c08_liquids_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquids_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/Liquids.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2843']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquids_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_liquids_load_state(', state)
        self.assertLess(state.index('static func source_items_load_state('), state.index('static func source_liquids_load_state('))
        self.assertLess(state.index('static func source_liquids_load_state('), state.index('static func source_weathers_load_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquids_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidsLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUIDS_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
