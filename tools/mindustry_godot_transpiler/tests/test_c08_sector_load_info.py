import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorLoadInfoProof.gd'

PROOF_KEYS = ['sector_load_info_key', 'sector_load_info_water_fix', 'sector_load_info_null_filtered', 'sector_load_info_no_water_unchanged', 'sector_load_info_duplicate_water_first_only', 'sector_load_info_input_not_mutated', 'sector_load_info_entry_identity', 'sector_load_info_default_marker']

EXPECTED_EXPRS = ['public class Sector{', '    public void loadInfo(){', '        info = Core.settings.getJson(planet.name + "-s-" + id + "-info", SectorInfo.class, SectorInfo::new);', '        if(info.resources.contains(Blocks.water)){', '            info.resources.remove(Blocks.water);', '            info.resources.add(Liquids.water);', '        }', '        if(info.resources.contains(u -> u == null)){', '            info.resources = info.resources.select(u -> u != null);', '        }', '    }']

INPUT_SYMBOLS = ['source_sector_load_info_input.planet_name', 'source_sector_load_info_input.sector_id', 'source_sector_load_info_input.loaded_info', 'source_sector_load_info_result.info', 'source_sector_load_info_result.settings_ops']


class C08SectorLoadInfoTests(unittest.TestCase):
    def test_c08_sector_load_info_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Sector.loadInfo()', ledger['N2757']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2757']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_sector_load_info_state', ledger['N2757']['godot_owner'])
        self.assertIn('/root/C08SectorLoadInfoProof', ledger['N2757']['runtime_proof'])
        for name in ['test_c08_sector_load_info_registration', 'test_all_c08_sector_load_info_input_evidence_is_exact', 'test_sector_load_info_state', 'test_reference_graph_and_actual_c08_sector_load_info']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2757']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_load_info_state'))
        self.assertTrue(ledger['N2757']['deferred_exprs'])

    def test_all_c08_sector_load_info_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_load_info_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2757']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_load_info_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_sector_save_info_state('), state_text.index('static func source_sector_load_info_state('))
        self.assertLess(state_text.index('static func source_sector_load_info_state('), state_text.index('static func source_sector_clear_info_state('))
        self.assertIn('static func source_sector_load_info_state(planet_name: String, sector_id: int, loaded_info: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_load_info(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorLoadInfoProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_LOAD_INFO_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
