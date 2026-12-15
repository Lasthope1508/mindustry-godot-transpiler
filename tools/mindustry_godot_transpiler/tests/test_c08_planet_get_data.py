import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGetDataProof.gd'

PROOF_KEYS = ['planet_get_data_loads', 'planet_get_data_cached', 'planet_get_data_no_load', 'planet_get_data_missing_file', 'planet_get_data_bounds', 'planet_get_data_duplicates', 'planet_get_data_empty_attack', 'planet_get_data_path']

EXPECTED_EXPRS = ['    public @Nullable PlanetData getData(){', '        if(loadPlanetData && data == null){', '            Fi file = tree.get("planets/" + name + ".json");', '            if(file.exists()){', '                data = JsonIO.read(PlanetData.class, file.readString());', '                for(int i : data.attackSectors){', '                    if(i >= 0 && i < sectors.size){', '                        sectors.get(i).generateEnemyBase = true;', '                    }', '                }', '            }', '        }', '        return data;', '    }']

INPUT_SYMBOLS = ['source_planet_get_data_state_input.load_planet_data', 'source_planet_get_data_state_input.data', 'source_planet_get_data_state_input.planet_name', 'source_planet_get_data_state_input.file_exists', 'source_planet_get_data_state_input.parsed_data', 'source_planet_get_data_state_input.sectors_size', 'source_planet_get_data_state_result.data', 'source_planet_get_data_state_result.ops', 'source_planet_get_data_state_result.file_path', 'source_planet_get_data_state_result.enemy_base_sectors']


class C08PlanetGetDataTests(unittest.TestCase):
    def test_c08_planet_get_data_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.getData()', ledger['N2800']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2800']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_get_data_state', ledger['N2800']['godot_owner'])
        self.assertIn('/root/C08PlanetGetDataProof', ledger['N2800']['runtime_proof'])
        for name in ['test_c08_planet_get_data_registration', 'test_all_c08_planet_get_data_input_evidence_is_exact', 'test_planet_get_data_state', 'test_reference_graph_and_actual_c08_planet_get_data']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2800']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_data_state'))
        self.assertTrue(ledger['N2800']['deferred_exprs'])

    def test_all_c08_planet_get_data_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_data_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2800']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_get_data_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_get_data_state(load_planet_data: bool, data: Variant, planet_name: String, file_exists: bool, parsed_data: Variant, sectors_size: int) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_planet_init_state('),
            state.index('static func source_planet_get_data_state('),
        )
        self.assertLess(
            state.index('static func source_planet_get_data_state('),
            state.index('static func source_planet_get_sector_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_get_data(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGetDataProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GET_DATA_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
