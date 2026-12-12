import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetSetLastSectorProof.gd'

PROOF_KEYS = ['planet_set_last_sector_key', 'planet_set_last_sector_value', 'planet_set_last_sector_null_throws', 'planet_set_last_sector_null_no_ops', 'planet_set_last_sector_zero', 'planet_set_last_sector_op_shape', 'planet_set_last_sector_suffix', 'planet_set_last_sector_no_throw']

EXPECTED_EXPRS = ['    public void setLastSector(Sector sector){', '        Core.settings.put(name + "-last-sector", sector.id);']

INPUT_SYMBOLS = ['source_planet_set_last_sector_input.planet_name', 'source_planet_set_last_sector_input.sector', 'source_planet_set_last_sector_result.settings_ops', 'source_planet_set_last_sector_result.throws']


class C08PlanetSetLastSectorTests(unittest.TestCase):
    def test_c08_planet_set_last_sector_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.setLastSector(Sector)', ledger['N2736']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2736']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_set_last_sector_state', ledger['N2736']['godot_owner'])
        self.assertIn('/root/C08PlanetSetLastSectorProof', ledger['N2736']['runtime_proof'])
        for name in ['test_c08_planet_set_last_sector_registration', 'test_all_c08_planet_set_last_sector_input_evidence_is_exact', 'test_planet_set_last_sector_state', 'test_reference_graph_and_actual_c08_planet_set_last_sector']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2736']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_set_last_sector_state'))
        self.assertTrue(ledger['N2736']['deferred_exprs'])

    def test_all_c08_planet_set_last_sector_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_set_last_sector_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2736']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_set_last_sector_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_get_last_sector_state('), state_text.index('static func source_planet_set_last_sector_state('))
        self.assertLess(state_text.index('static func source_planet_set_last_sector_state('), state_text.index('static func source_planet_has_grid_state('))
        self.assertIn('static func source_planet_set_last_sector_state(planet_name: String, sector: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_set_last_sector(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetSetLastSectorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_SET_LAST_SECTOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
