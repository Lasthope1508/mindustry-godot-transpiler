import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEffectCreateIconsProof.gd'

PROOF_KEYS = ['status_icons_super_first', 'status_icons_outline_op', 'status_icons_no_outline', 'status_icons_page_ui', 'status_icons_make_new_true', 'status_icons_gray_radius', 'status_icons_packer_identity', 'status_icons_region_kept']

EXPECTED_EXPRS = ['    public void createIcons(MultiPacker packer){', '        super.createIcons(packer);', '        if(outline){', '            makeOutline(PageType.ui, packer, uiIcon, true, Pal.gray, 3);', '    }']

INPUT_SYMBOLS = ['source_status_effect_create_icons_state_input.effect', 'source_status_effect_create_icons_state_input.packer', 'source_status_effect_create_icons_state_result.ops']


class C08StatusEffectCreateIconsTests(unittest.TestCase):
    def test_c08_status_effect_create_icons_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('StatusEffect.createIcons(MultiPacker)', ledger['N2782']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2782']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_status_effect_create_icons_state', ledger['N2782']['godot_owner'])
        self.assertIn('/root/C08StatusEffectCreateIconsProof', ledger['N2782']['runtime_proof'])
        for name in ['test_c08_status_effect_create_icons_registration', 'test_all_c08_status_effect_create_icons_input_evidence_is_exact', 'test_status_effect_create_icons_state', 'test_reference_graph_and_actual_c08_status_effect_create_icons']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2782']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_create_icons_state'))
        self.assertTrue(ledger['N2782']['deferred_exprs'])

    def test_all_c08_status_effect_create_icons_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_create_icons_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/StatusEffect.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2782']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_status_effect_create_icons_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_status_effect_create_icons_state(effect: Dictionary, packer: Dictionary) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_status_effect_applied_state('),
            state.index('static func source_status_effect_create_icons_state('),
        )
        self.assertLess(
            state.index('static func source_status_effect_create_icons_state('),
            state.index('static func source_status_effect_to_string_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_effect_create_icons(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEffectCreateIconsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_EFFECT_CREATE_ICONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
