import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetPresetProof.gd'

PROOF_KEYS = ['planet_preset_assigned', 'planet_preset_other_untouched', 'planet_preset_index_echo', 'planet_preset_preset_echo', 'planet_preset_input_not_mutated', 'planet_preset_null_clears', 'planet_preset_result_keys', 'planet_preset_deterministic']

EXPECTED_EXPRS = ['    public void preset(int index, SectorPreset preset){', '        sectors.get(index).preset = preset;']

INPUT_SYMBOLS = ['source_planet_preset_input.sectors', 'source_planet_preset_input.index', 'source_planet_preset_input.preset', 'source_planet_preset_result.sectors', 'source_planet_preset_result.index', 'source_planet_preset_result.preset']


class C08PlanetPresetTests(unittest.TestCase):
    def test_c08_planet_preset_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.preset(int, SectorPreset)', ledger['N2701']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2701']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_preset_state', ledger['N2701']['godot_owner'])
        self.assertIn('/root/C08PlanetPresetProof', ledger['N2701']['runtime_proof'])
        for name in ['test_c08_planet_preset_registration', 'test_all_c08_planet_preset_input_evidence_is_exact', 'test_planet_preset_state', 'test_reference_graph_and_actual_c08_planet_preset']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2701']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_preset_state'))
        self.assertTrue(ledger['N2701']['deferred_exprs'])

    def test_all_c08_planet_preset_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_preset_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2701']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_preset_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_apply_rules_state('), state_text.index('static func source_planet_preset_state('))
        self.assertLess(state_text.index('static func source_planet_preset_state('), state_text.index('static func source_planet_get_sector_ray_state('))
        self.assertIn('static func source_planet_preset_state(sectors: Array, index: int, preset: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_preset(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetPresetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_PRESET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
