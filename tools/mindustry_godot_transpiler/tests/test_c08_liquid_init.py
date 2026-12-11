import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidInitProof.gd'

PROOF_KEYS = ['liquid_init_gas_boil_minus_one', 'liquid_init_gas_alpha', 'liquid_init_gas_color_alias', 'liquid_init_bar_created', 'liquid_init_bar_kept', 'liquid_init_non_gas_unchanged', 'liquid_init_non_gas_bar_null', 'liquid_init_result_keys']

EXPECTED_EXPRS = ['    public void init(){', '        super.init();', '        if(gas){', '            boilPoint = -1;', '            color = color.cpy();', '            color.a = 0.6f;', '            gasColor = color;', '            if(barColor == null){', '                barColor = color.cpy().a(1f);', 'public class Liquid extends UnlockableContent implements Senseable{']

INPUT_SYMBOLS = ['source_liquid_init_input.gas', 'source_liquid_init_input.boil_point', 'source_liquid_init_input.color', 'source_liquid_init_input.gas_color', 'source_liquid_init_input.bar_color', 'source_liquid_init_result.boil_point', 'source_liquid_init_result.color', 'source_liquid_init_result.gas_color', 'source_liquid_init_result.bar_color', 'source_liquid_init_result.gas_color_is_color']


class C08LiquidInitTests(unittest.TestCase):
    def test_c08_liquid_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Liquid.init()', ledger['N2688']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2688']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_liquid_init_state', ledger['N2688']['godot_owner'])
        self.assertIn('/root/C08LiquidInitProof', ledger['N2688']['runtime_proof'])
        for name in ['test_c08_liquid_init_registration', 'test_all_c08_liquid_init_input_evidence_is_exact', 'test_liquid_init_state', 'test_reference_graph_and_actual_c08_liquid_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2688']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_init_state'))
        self.assertTrue(ledger['N2688']['deferred_exprs'])

    def test_all_c08_liquid_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Liquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2688']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_init_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_preset_init_state('), state_text.index('static func source_liquid_init_state('))
        self.assertLess(state_text.index('static func source_liquid_init_state('), state_text.index('static func source_status_effect_init_state('))
        self.assertIn('static func source_liquid_init_state(gas: bool, boil_point: float, color: Color, gas_color: Color, bar_color: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
