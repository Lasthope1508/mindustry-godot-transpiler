import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetUpdateBaseCoverageProof.gd'

PROOF_KEYS = ['planet_update_base_coverage_floor', 'planet_update_base_coverage_neighbours', 'planet_update_base_coverage_own_base', 'planet_update_base_coverage_cap', 'planet_update_base_coverage_preset_difficulty', 'planet_update_base_coverage_preset_zero_difficulty', 'planet_update_base_coverage_result_keys', 'planet_update_base_coverage_deterministic']

EXPECTED_EXPRS = ['    public void updateBaseCoverage(){', '        for(Sector sector : sectors){', '            float sum = 1f;', '            for(Sector other : sector.near()){', '                if(other.generateEnemyBase){', '                    sum += 0.9f;', '            if(sector.hasEnemyBase()){', '                sum += 0.88f;', '            sector.threat = sector.preset == null || (!sector.preset.requireUnlock && sector.preset.difficulty == 0f) ?', '                Math.max(Math.min(sum / 5f, 1.2f), 0.3f) : //low threat sectors are pointless', '                Mathf.clamp(sector.preset.difficulty / 10f);']

INPUT_SYMBOLS = ['source_planet_update_base_coverage_input.sectors', 'source_planet_update_base_coverage_result.threats']


class C08PlanetUpdateBaseCoverageTests(unittest.TestCase):
    def test_c08_planet_update_base_coverage_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.updateBaseCoverage()', ledger['N2704']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2704']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_update_base_coverage_state', ledger['N2704']['godot_owner'])
        self.assertIn('/root/C08PlanetUpdateBaseCoverageProof', ledger['N2704']['runtime_proof'])
        for name in ['test_c08_planet_update_base_coverage_registration', 'test_all_c08_planet_update_base_coverage_input_evidence_is_exact', 'test_planet_update_base_coverage_state', 'test_reference_graph_and_actual_c08_planet_update_base_coverage']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2704']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_update_base_coverage_state'))
        self.assertTrue(ledger['N2704']['deferred_exprs'])

    def test_all_c08_planet_update_base_coverage_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_update_base_coverage_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2704']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_update_base_coverage_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_remove_content_state('), state_text.index('static func source_planet_update_base_coverage_state('))
        self.assertLess(state_text.index('static func source_planet_update_base_coverage_state('), state_text.index('static func source_planets_make_asteroid_state('))
        self.assertIn('static func source_planet_update_base_coverage_state(sectors: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_update_base_coverage(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetUpdateBaseCoverageProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_UPDATE_BASE_COVERAGE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
